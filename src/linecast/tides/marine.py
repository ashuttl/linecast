"""Open-Meteo Marine Weather API data source.

Fetches hourly wave/swell conditions for a given location.
The API is free and requires no API key, but coverage is limited
to coastal areas.
"""

from datetime import datetime
from typing import Any

from linecast._cache import location_cache_key
from linecast._i18n import fmt_decimal
from linecast._http import fetch_json_cached
from linecast._paths import cache_dir
from linecast._runtime import TidesRuntime
from linecast.terminal.textwidth import fit, visible_len

MARINE_CACHE_MAX_AGE = 3600  # 1 hour


# Languages that do not write the sixteen points by joining a cardinal to
# its neighbour ("N" + "NE"): their points are words, not initials.
_EIGHT_POINT_LANGS = ("fi", "th", "sw", "uk", "fa", "ur", "am")


def _compass_direction(degrees, lang="en"):
    """Convert degrees (0-360) to a compass abbreviation in *lang*.

    Sixteen points, built from the eight the radar and sky views share:
    a point between two of them is the cardinal followed by the
    intercardinal (NNE, ONO, 北北東).  Where a language has no such
    form, the nearest of the eight.
    """
    if degrees is None:
        return ""
    from linecast.radar.i18n import compass_point, rs
    if lang in _EIGHT_POINT_LANGS:
        return compass_point(degrees, lang)
    points = rs("compass", lang).split()
    idx = int((degrees + 11.25) / 22.5) % 16
    if idx % 2 == 0:
        return points[idx // 2]
    # The cardinal is the even one of the two neighbours in the eight.
    lo, hi = idx // 2, (idx // 2 + 1) % 8
    cardinal, inter = (lo, hi) if lo % 2 == 0 else (hi, lo)
    return points[cardinal] + points[inter]


def fetch_marine(lat: float, lng: float) -> dict[str, Any] | None:
    """Fetch hourly marine forecast from Open-Meteo. Cached 1h.

    Returns the raw JSON response dict or None on failure.
    """
    cache_file = cache_dir("marine") / f"marine_{location_cache_key(lat, lng)}.json"
    url = (
        "https://marine-api.open-meteo.com/v1/marine"
        f"?latitude={lat}&longitude={lng}"
        "&hourly=wave_height,wave_period,wave_direction,"
        "wind_wave_height,swell_wave_height,swell_wave_period,"
        "swell_wave_direction"
        "&timezone=auto&forecast_days=3"
    )
    return fetch_json_cached(
        cache_file,
        MARINE_CACHE_MAX_AGE,
        url,
        timeout=10,
        fallback=None,
    )


def parse_marine_current(data: dict[str, Any] | None, target_dt: datetime | None = None
                         ) -> dict[str, float | None] | None:
    """Extract current marine conditions from an Open-Meteo marine response.

    Returns a dict with wave/swell info for the hour nearest to target_dt,
    or None if data is unavailable.

    Keys returned (any may be None if unavailable):
        wave_height       — combined wave height in meters
        wave_period       — combined wave period in seconds
        wave_direction    — combined wave direction in degrees
        swell_height      — swell wave height in meters
        swell_period      — swell wave period in seconds
        swell_direction   — swell wave direction in degrees
        water_temperature — what the station's own sensor read, in °C
                            (see stations._fetch_station), not the model's
    """
    if not data or not isinstance(data, dict):
        return None
    water = data.get("water_temperature")
    waves = _waves_at(data, target_dt)
    if waves is None and water is None:
        return None
    return {**(waves or dict.fromkeys(_WAVE_KEYS)), "water_temperature": water}


_WAVE_KEYS = ("wave_height", "wave_period", "wave_direction",
              "swell_height", "swell_period", "swell_direction")


_WAVES_REACH_S = 2 * 3600


def _waves_at(data, target_dt):
    """The waves and swell of the hour nearest target_dt, or None."""
    hourly = data.get("hourly")
    if not hourly:
        return None

    times = hourly.get("time") or []
    if not times:
        return None

    # Find the hour index closest to target_dt
    if target_dt is None:
        target_dt = datetime.now()

    # Open-Meteo returns times like "2026-03-27T14:00"
    best_idx = 0
    best_diff = None
    for i, t_str in enumerate(times):
        try:
            t = datetime.strptime(t_str, "%Y-%m-%dT%H:%M")
        except (ValueError, TypeError):
            continue
        diff = abs((t - target_dt.replace(tzinfo=None)).total_seconds())
        if best_diff is None or diff < best_diff:
            best_diff = diff
            best_idx = i

    # A copy from days ago, kept while the network is down, can end before
    # now; its last hour is not the sea's state
    if best_diff is None or best_diff > _WAVES_REACH_S:
        return None

    def _val(key):
        arr = hourly.get(key) or []
        if best_idx < len(arr):
            return arr[best_idx]
        return None

    wave_height = _val("wave_height")
    swell_height = _val("swell_wave_height")

    # If all wave fields are None, the location likely has no marine data
    if wave_height is None and swell_height is None:
        return None

    return {
        "wave_height": wave_height,
        "wave_period": _val("wave_period"),
        "wave_direction": _val("wave_direction"),
        "swell_height": swell_height,
        "swell_period": _val("swell_wave_period"),
        "swell_direction": _val("swell_wave_direction"),
    }


def format_marine_line(marine: dict[str, Any] | None, runtime: TidesRuntime,
                       width: int = 80) -> str:
    """Format marine conditions as a compact display string.

    marine: dict from parse_marine_current()
    runtime: TidesRuntime instance (for metric/imperial, lang, emoji)
    width: available terminal width

    Returns a formatted string or "" if no useful data.
    """
    if not marine:
        return ""

    from linecast._i18n import lang_of
    from linecast.tides.i18n import ts

    lang = lang_of(runtime)
    parts = []

    # The water temperature first: it is short, and it is the one thing
    # here the station measured.
    water = marine.get("water_temperature")
    if water is not None:
        degrees = (f"{round(water)}°C" if runtime.metric
                   else f"{round(water * 9 / 5 + 32)}°F")
        parts.append(f"{ts('water', runtime)} {degrees}")

    # Wave info
    wh = marine.get("wave_height")
    wp = marine.get("wave_period")
    wd = marine.get("wave_direction")
    if wh is not None:
        h_str = _format_height(wh, runtime)
        segment = f"{ts('waves', runtime)} {h_str}"
        if wp is not None:
            segment += ts("period", runtime, s=f"{wp:.0f}")
        if wd is not None:
            segment += f" {_compass_direction(wd, lang)}"
        parts.append(segment)

    # Swell info
    sh = marine.get("swell_height")
    sp = marine.get("swell_period")
    sd = marine.get("swell_direction")
    if sh is not None and sh > 0:
        h_str = _format_height(sh, runtime)
        segment = f"{ts('swell', runtime)} {h_str}"
        if sp is not None:
            segment += ts("period", runtime, s=f"{sp:.0f}")
        if sd is not None:
            segment += f" {_compass_direction(sd, lang)}"
        parts.append(segment)

    if not parts:
        return ""

    # Each goes where it fits, as the swell will not beside Thai's compass
    # words at sixty columns; the first alone is cut short as a last resort.
    line = parts[0]
    for part in parts[1:]:
        if visible_len(f"{line} · {part}") > width:
            break
        line = f"{line} · {part}"
    return fit(line, width)


def _format_height(meters, runtime):
    """Format a wave height value respecting metric/imperial setting."""
    if runtime.metric:
        return f"{fmt_decimal(meters, 1, runtime)}m"
    else:
        feet = meters / 0.3048
        return f"{fmt_decimal(feet, 1, runtime)}′"
