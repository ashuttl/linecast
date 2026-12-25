"""Weather condition layers for the radar view (temperature fill, wind arrows).

Data: Open-Meteo multi-point sampling.  A coarse lattice of points is laid
over the view bbox and fetched as one hourly request (temperature, wind speed
and direction, yesterday through tomorrow), so the layers can follow the
radar scrubber through time.  Values between lattice points are interpolated
bilinearly; wind is interpolated as u/v vector components so directions
never take the long way around 0°/360°.

Rendering follows the radar view's layering principle: the temperature field
is a *background tint* (geography braille and radar echoes stay on top), and
wind is a lattice of arrow glyphs.  Wind speed is encoded as *contrast*, not
hue: arrows sit on the theme's background→foreground axis, fading to
invisible in near-calm and reaching full text contrast in storm-force wind —
so "how visible is the arrow" simply is "how windy is it", and the neutrals
never fight the radar echo colours for attention.
"""

import datetime
import math

from linecast.terminal import theme as _theme
from linecast._cache import read_cache, read_stale, write_cache
from linecast._geo import wrap_lon
from linecast.terminal.color import lerp, interp_stops, BG_PRIMARY
from linecast._http import fetch_json
from linecast._paths import cache_dir
from linecast._log import log_failure
from linecast.terminal.glyphs import arrow_toward

# lattice resolution: 10x6 keeps one fetch cheap while resolving synoptic
# gradients (~0.6° spacing at the default 6° zoom)
_NX, _NY = 10, 6
_FIELD_TTL = 1800  # seconds before a cached field is refetched
_QUANT = 0.25      # bbox snap so small pans reuse the cached lattice
# The sea warms and cools over days, and the model behind it is run
# once a day, so its lattice is kept far longer than the air's.
_SEA_TTL = 6 * 3600

# temperature ramp (°C), tinted toward the terminal background at render time
TEMP_STOPS = [
    (-35, (120, 70, 180)),
    (-20, (110, 90, 220)),
    (-10, (80, 120, 230)),
    (0, (70, 160, 220)),
    (8, (80, 190, 170)),
    (15, (110, 200, 110)),
    (22, (215, 210, 100)),
    (28, (235, 160, 80)),
    (34, (235, 100, 70)),
    (42, (200, 50, 120)),
]

# wind speed → contrast: hidden below CALM_KMH (Beaufort 0–1), then a
# faint-to-full ramp topping out at storm force
CALM_KMH = 5.0
_FULL_KMH = 80.0
_MIN_LEVEL = 0.25  # faintest visible arrow's position on the bg→fg axis



def wind_color(speed_kmh):
    """Neutral arrow colour for a wind speed, or None when too calm to draw.

    Contrast carries the meaning: the colour walks the terminal theme's
    background→foreground axis, so faster wind reads brighter on dark
    themes and darker on light themes — always *more visible*.
    """
    if speed_kmh < CALM_KMH:
        return None
    t = min(1.0, (speed_kmh - CALM_KMH) / (_FULL_KMH - CALM_KMH)) ** 0.8
    level = _MIN_LEVEL + (1.0 - _MIN_LEVEL) * t
    # read the theme at call time: the palette probe may refine fg/bg
    return _theme.lerp_rgb(_theme.theme_bg, _theme.theme_fg, level)


def field_key(bbox):
    """Cache key for the lattice covering `bbox` (snapped outward)."""
    minlon, minlat, maxlon, maxlat = bbox
    q = _QUANT
    return (math.floor(minlon / q) * q, math.floor(minlat / q) * q,
            math.ceil(maxlon / q) * q, math.ceil(maxlat / q) * q)


class Field:
    """A time-indexed lattice of temperature, wind and gusts over one bbox."""

    def __init__(self, payload):
        self.lats = payload["lats"]    # descending (north edge first)
        self.lons = payload["lons"]
        self.times = [datetime.datetime.fromisoformat(t).replace(
            tzinfo=datetime.timezone.utc) for t in payload["times"]]
        self.temp = payload["temp"]    # [point][t] °C, point = j*NX + i
        # wind stored as vector components (km/h, toward-direction) so
        # interpolation is linear; direction recovered per sample
        self.u = payload["u"]
        self.v = payload["v"]
        # gusts are a speed alone (km/h); a field cached before they
        # were asked for has none
        self.gust = payload.get("gust")

    def nearest_time_idx(self, when):
        if when.tzinfo is None:
            when = when.replace(tzinfo=datetime.timezone.utc)
        return min(range(len(self.times)),
                   key=lambda i: abs((self.times[i] - when).total_seconds()))

    def _bilinear(self, arr, t, lon, lat):
        nx, ny = len(self.lons), len(self.lats)
        fx = (lon - self.lons[0]) / (self.lons[-1] - self.lons[0]) * (nx - 1)
        fy = (self.lats[0] - lat) / (self.lats[0] - self.lats[-1]) * (ny - 1)
        fx = max(0.0, min(nx - 1.001, fx))
        fy = max(0.0, min(ny - 1.001, fy))
        i, j = int(fx), int(fy)
        tx, ty = fx - i, fy - j
        p00 = arr[j * nx + i][t]
        p10 = arr[j * nx + i + 1][t]
        p01 = arr[(j + 1) * nx + i][t]
        p11 = arr[(j + 1) * nx + i + 1][t]
        if None in (p00, p10, p01, p11):
            return None
        top = p00 + (p10 - p00) * tx
        bot = p01 + (p11 - p01) * tx
        return top + (bot - top) * ty

    def sample_temp(self, t, lon, lat):
        """°C at a point, or None where the model has no value."""
        return self._bilinear(self.temp, t, lon, lat)

    def sample_wind(self, t, lon, lat):
        """(speed_kmh, bearing_toward_deg) at a point, or None where the
        model has no value."""
        u = self._bilinear(self.u, t, lon, lat)
        v = self._bilinear(self.v, t, lon, lat)
        if u is None or v is None:
            return None
        speed = math.hypot(u, v)
        bearing = math.degrees(math.atan2(u, v)) % 360.0
        return speed, bearing

    def sample_gust(self, t, lon, lat):
        """The gust speed in km/h at a point, or None in a field without
        gusts or where the model has no value."""
        if not self.gust:
            return None
        return self._bilinear(self.gust, t, lon, lat)


class SeaField:
    """The sea surface temperature now on the lattice over one bbox, as
    Open-Meteo's marine model has it: None on land, and on the lakes and
    rivers the model does not cover."""

    def __init__(self, payload):
        self.lats = payload["lats"]    # descending (north edge first)
        self.lons = payload["lons"]
        self.temp = payload["temp"]    # [point] °C or None, point = j*NX + i

    def sample(self, lon, lat):
        """The water temperature in °C at a point, or None where the
        lattice around it is land.  The corners with water speak for
        the ones without, so a reading holds up to the shore and into
        a bay narrower than the lattice."""
        nx, ny = len(self.lons), len(self.lats)
        fx = (lon - self.lons[0]) / (self.lons[-1] - self.lons[0]) * (nx - 1)
        fy = (self.lats[0] - lat) / (self.lats[0] - self.lats[-1]) * (ny - 1)
        fx = max(0.0, min(nx - 1.001, fx))
        fy = max(0.0, min(ny - 1.001, fy))
        i, j = int(fx), int(fy)
        tx, ty = fx - i, fy - j
        total = weight = 0.0
        for di, dj, w in ((0, 0, (1 - tx) * (1 - ty)), (1, 0, tx * (1 - ty)),
                          (0, 1, (1 - tx) * ty), (1, 1, tx * ty)):
            value = self.temp[(j + dj) * nx + i + di]
            if value is not None:
                total += value * w
                weight += w
        # a tenth of the weight is a corner at the far side of the cell
        return total / weight if weight >= 0.1 else None


def _lattice(key):
    """(lats, lons, latitude=, longitude=) of the lattice over `key`."""
    minlon, minlat, maxlon, maxlat = key
    lats = [maxlat - j * (maxlat - minlat) / (_NY - 1) for j in range(_NY)]
    lons = [minlon + i * (maxlon - minlon) / (_NX - 1) for i in range(_NX)]
    lat_q = ",".join(f"{lat:.3f}" for lat in lats for _ in lons)
    # A view across the antimeridian runs past ±180, which Open-Meteo
    # refuses; the lattice keeps the view's own longitudes.
    lon_q = ",".join(f"{wrap_lon(lon):.3f}" for _ in lats for lon in lons)
    return lats, lons, lat_q, lon_q


def _cache_path(name, key):
    return cache_dir("radar") / ("%s_%s_%s_%s_%s.json" % (name, *(
        str(round(v, 2)).replace("-", "m").replace(".", "p") for v in key)))


def fetch_sea(bbox, timeout=10):
    """Fetch (or load from cache) the SeaField for the lattice covering
    `bbox`: one request of the marine API, a point a call as Open-Meteo
    counts them, so it is made only when a reading is wanted."""
    key = field_key(bbox)
    cpath = _cache_path("sea", key)
    cached = read_cache(cpath, _SEA_TTL)
    if cached is not None:
        return SeaField(cached)
    lats, lons, lat_q, lon_q = _lattice(key)
    url = ("https://marine-api.open-meteo.com/v1/marine"
           f"?latitude={lat_q}&longitude={lon_q}"
           "&current=sea_surface_temperature")
    # No stale copy stands in when this fails, as one does for the
    # field: the copy could be days old, and no reading is better.
    results = fetch_json(url, timeout=timeout)
    if isinstance(results, dict):
        results = [results]
    payload = {"lats": lats, "lons": lons,
               "temp": [(point.get("current") or {}).get("sea_surface_temperature")
                        for point in results]}
    write_cache(cpath, payload)
    return SeaField(payload)


def _reaches_now(payload):
    """Whether a kept field has hours up to the present."""
    if not payload:
        return False
    last = Field(payload).times[-1]
    return datetime.datetime.now(datetime.timezone.utc) - last <= datetime.timedelta(hours=1)


def fetch_field(bbox, timeout=10):
    """Fetch (or load from cache) the Field for the lattice covering `bbox`."""
    key = field_key(bbox)
    cpath = _cache_path("field", key)
    cached = read_cache(cpath, _FIELD_TTL)
    if cached is not None:
        return Field(cached)

    lats, lons, lat_q, lon_q = _lattice(key)
    url = ("https://api.open-meteo.com/v1/forecast"
           f"?latitude={lat_q}&longitude={lon_q}"
           "&hourly=temperature_2m,wind_speed_10m,wind_direction_10m,wind_gusts_10m"
           "&past_days=1&forecast_days=2&timezone=UTC&wind_speed_unit=kmh")
    try:
        results = fetch_json(url, timeout=timeout)
    except Exception as exc:
        stale = read_stale(cpath)  # network down: an old field beats none
        log_failure("radar/layers", "field fetch", exc, url=url,
                    fallback="stale field" if _reaches_now(stale) else "raised")
        # one that ends before now would be drawn as the wind it is
        if _reaches_now(stale):
            return Field(stale)
        raise
    if isinstance(results, dict):  # single point never happens, but be safe
        results = [results]

    temp, u, v, gust = [], [], [], []
    for point in results:
        h = point["hourly"]
        # a missing value stays None: 0 would be drawn as a frost or a calm
        temp.append(list(h["temperature_2m"]))
        pu, pv = [], []
        for spd, wdir in zip(h["wind_speed_10m"], h["wind_direction_10m"]):
            if spd is None or wdir is None:
                pu.append(None)
                pv.append(None)
                continue
            # meteorological direction is where wind comes *from*; the
            # vector (and our arrows) point where it is going
            rad = math.radians(wdir)
            pu.append(-spd * math.sin(rad))
            pv.append(-spd * math.cos(rad))
        u.append(pu)
        v.append(pv)
        gust.append(list(h["wind_gusts_10m"]))

    payload = {"lats": lats, "lons": lons,
               "times": results[0]["hourly"]["time"],
               "temp": temp, "u": u, "v": v, "gust": gust}
    write_cache(cpath, payload)
    return Field(payload)


def build_temp_buffer(field, t_idx, bbox, graph_w, height_cells, alpha=0.5):
    """Temperature tint as a sub-pixel RGB buffer (same shape as the radar's).

    Colors are blended toward the terminal background so braille geography
    and radar echoes stay legible on top.
    """
    minlon, minlat, maxlon, maxlat = bbox
    spy_h = height_cells * 2
    buf = []

    def tint(lon, lat):
        t = field.sample_temp(t_idx, lon, lat)
        return None if t is None else lerp(BG_PRIMARY, interp_stops(TEMP_STOPS, t), alpha)

    from linecast.radar import window
    cam = window.camera(bbox, graph_w, height_cells)
    if cam is not None:
        for row in window.grid(cam, graph_w, spy_h):
            buf.append([None if at is None else tint(at[1], at[0]) for at in row])
        return buf
    for spy in range(spy_h):
        lat = maxlat - (spy + 0.5) / spy_h * (maxlat - minlat)
        row = []
        for x in range(graph_w):
            lon = minlon + (x + 0.5) / graph_w * (maxlon - minlon)
            row.append(tint(lon, lat))
        buf.append(row)
    return buf


def wind_overlays(field, t_idx, bbox, graph_w, height_cells,
                  col_step=6, row_step=3):
    """{(col,row): (arrow_char, color)} on a staggered lattice.

    Arrows point where the wind is blowing toward; contrast encodes speed
    (see wind_color).  Near-calm cells draw nothing at all.
    """
    minlon, minlat, maxlon, maxlat = bbox
    overlays = {}
    from linecast.radar import window
    cam = window.camera(bbox, graph_w, height_cells)
    for row in range(row_step // 2, height_cells, row_step):
        offset = (row // row_step % 2) * (col_step // 2)
        for col in range(col_step // 2 + offset, graph_w, col_step):
            if cam is None:
                lat = maxlat - (row + 0.5) / height_cells * (maxlat - minlat)
                lon = minlon + (col + 0.5) / graph_w * (maxlon - minlon)
            else:
                at = window.ground(cam, col, row)
                if at is None:
                    continue
                lat, lon = at
            wind = field.sample_wind(t_idx, lon, lat)
            if wind is None:
                continue
            speed, bearing = wind
            color = wind_color(speed)
            if color is None:
                continue
            if cam is not None:
                # north is up only on the centre meridian
                bearing = (bearing + window.north(cam, lon, lat)) % 360.0
            arrow = arrow_toward(bearing)  # the way the wind blows toward
            overlays[(col, row)] = (arrow, color)
    return overlays

_theme.track_imports(globals(), "linecast.terminal.color")
