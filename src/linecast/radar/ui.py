"""Radar view helpers: the basemap cache, the drag preview, the panned-view
placename, and the overlays and footer pieces the live view draws.

These are the radar's screen-side helpers, shared with the maps view: a
_ShiftedBasemap stands in for a Basemap while a drag preview slides the
already-composed layers, panned_place names a view centre from the
offline basemap data, and the theme picker, hover chip and timeline
scrubber are the chrome the live loop draws around the map.  ThemePicker
is the picker's state; live routes the keys to it.
"""

import threading

from linecast.terminal import live as _live
from linecast.terminal import theme as _theme
from linecast.terminal.color import fg, bg, RESET
from linecast._timefmt import fmt_time_dt
from linecast.terminal.theme import ensure_contrast
from linecast.terminal.glyphs import arrow_toward
from linecast.weather.i18n import fmt_gusts, fmt_wind
from linecast.weather.style import TOOLTIP_BG_RGB, TOOLTIP_TEXT_RGB
from linecast.radar.layers import CALM_KMH
from linecast.radar.basemap import (
    Basemap, _point_in_rings, marine_region, nearest_city,
)
from linecast.radar.i18n import compass_point, rs
from linecast.radar.render import _bbox_key
from linecast.radar.sources import THEMES, is_local
from linecast._runtime import use_metric
from linecast._log import log_failure
from linecast.terminal.scenes import Memo
from linecast._timefmt import from_iso

MUTED = _live.MUTED
DIM = (110, 114, 130)
FAINT = (70, 74, 88)
MARKER = (255, 240, 120)
CROSSHAIR = (215, 220, 232)

_basemap_cache = Memo(keep=3)  # the current view and one being left
_basemap_lock = threading.Lock()  # the render thread and the frame
                                  # prefetch workers both ask for it


def _get_basemap(bbox, graph_w, height_cells, camera=None):
    key = (_bbox_key(bbox), graph_w, height_cells, camera is not None)
    with _basemap_lock:
        bm = _basemap_cache.get(key)
    if bm is None:
        bm = Basemap(bbox, graph_w, height_cells, camera)
        with _basemap_lock:
            _basemap_cache.put(key, bm)
    return bm


# The radar buffer the live view last drew, with the window it was
# made for.  A window whose own frame is not ready is drawn from it,
# turned on the sphere to where the camera now is (`standin`), so a
# pan or a zoom shows the weather moving rather than an empty map.
_held = {}
_building = [None]   # the basemap key a background build is making
_rough = [None]      # (key, the rough basemap last drawn)


def hold(name, bbox, graph_w, height_cells, grid):
    """Keep `grid` as the picture in hand for `name`."""
    from linecast.maps.overscan import Frame
    held = _held.get(name)
    if held is None or held[1] is not grid:
        _held[name] = (Frame(tuple(bbox), graph_w, height_cells), grid)


def standin(name, bbox, graph_w, height_cells, fill=None):
    """The sub-pixel grid in hand for `name`, as this window sees it,
    or None with nothing in hand."""
    held = _held.get(name)
    if held is None:
        return None
    from linecast.maps import overscan
    return overscan.resample(held[0], bbox, graph_w, height_cells).grid(
        held[1], fill)


def live_basemap(bbox, graph_w, height_cells, camera, moving=False):
    """The basemap for a live frame on the camera.

    The window's own when it is built.  A window in motion gets a
    rough one, drawn for this frame from the data thinned to what a
    wide view can show (`Basemap`'s `rough`): the geography is where
    the camera is on every frame of a drag, and nothing is built
    behind a window that has already moved on.  A window that has
    come to rest is drawn rough once and built in full behind that
    frame, unless the thinned data is still to be made, when the full
    build is the quicker of the two and the frame waits for it.
    """
    from linecast.radar import basemap as _basemap
    key = (_bbox_key(bbox), graph_w, height_cells, True)
    with _basemap_lock:
        bm = _basemap_cache.get(key)
    if bm is not None:
        return bm
    ready = _basemap.rough_ready(camera, height_cells)
    if not moving and not ready:
        bm = _get_basemap(bbox, graph_w, height_cells, camera)
        threading.Thread(
            target=_basemap.rough_ready, args=(camera, height_cells, True),
            daemon=True, name="radar-basemap-thin").start()
        return bm

    def build():
        try:
            built = Basemap(bbox, graph_w, height_cells, camera)
            with _basemap_lock:
                _basemap_cache.put(key, built)
        except Exception as exc:
            log_failure("radar", "basemap build", exc, fallback="rough one kept")
        finally:
            _building[0] = None
            _live.nudge()

    if not moving:
        with _basemap_lock:
            if _building[0] is None:
                _building[0] = key
                threading.Thread(target=build, daemon=True,
                                 name="radar-basemap").start()
    rough = _rough[0]
    if rough is None or rough[0] != key:
        rough = _rough[0] = (key, Basemap(bbox, graph_w, height_cells, camera,
                                          store=False, rough=True))
    return rough[1]


# The zone radar tells the time in: the place's, when it is pinned
# (sky, sunshine and moon tell its time too), else the machine's.
_zone = None


def use_zone(tz):
    """Tell radar's times in *tz*, or None for the machine's zone."""
    global _zone
    _zone = tz


def _fmt_local(dt_utc, use_24h=False):
    return fmt_time_dt(dt_utc.astimezone(_zone), use_24h=use_24h)


_place_cache = Memo(keep=64)


def panned_place(lat, lon, lang):
    """Friendly name for a panned view centre, from the offline basemap data.

    Layered: "23 km NE of Boston" while a city is close (localized); the
    water body ("Gulf of Maine") once offshore; a distant city again where
    the water is unnamed; bare coordinates in the middle of nowhere.
    """
    key = (round(lat, 3), round(lon, 3), lang)
    hit = _place_cache.get(key)
    if hit is not None:
        return hit

    def city_phrase(name, km, bearing):
        metric = use_metric()
        dist = km if metric else km * 0.621371
        if dist < 2:
            return name
        return rs("near", lang, dist=round(dist),
                  unit=rs("unit_km" if metric else "unit_mi", lang),
                  dir=compass_point(bearing, lang), name=name)

    city = nearest_city(lat, lon, lang)
    if city and city[1] < 100:  # coastal waters still read by the city
        place = city_phrase(*city)
    else:
        water = marine_region(lat, lon, lang)
        if water:
            place = water
        elif city and city[1] <= 1000:
            place = city_phrase(*city)
        else:
            place = f"{lat:.2f}, {lon:.2f}"

    _place_cache.put(key, place)
    return place


class _ShiftedBasemap:
    """Duck-typed stand-in for Basemap during a drag preview."""
    __slots__ = ("dots", "color", "sea")

    def __init__(self, dots, color, sea=None):
        self.dots = dots
        self.color = color
        self.sea = sea


def shift_grid(rows, dx, dy, fill):
    """Shift a 2D grid's content by (dx right, dy down), backfilling `fill`."""
    h = len(rows)
    w = len(rows[0]) if h else 0
    blank = [fill] * w
    out = []
    for y in range(h):
        sy = y - dy
        if 0 <= sy < h:
            src = rows[sy]
            if dx >= 0:
                out.append(([fill] * min(dx, w) + src[:max(0, w - dx)]))
            else:
                out.append((src[-dx:] + [fill] * min(-dx, w))[:w])
        else:
            out.append(blank[:])
    return out


class ThemePicker:
    """The theme picker's state: closed, or open on a highlighted row.

    `handle(action, themes, current)` consumes one key.  `themes` is the
    source's name -> id mapping (None or empty when it has none) and
    `current` its active theme id; both come fresh with each key, since
    a fallback can swap the source under an open picker.  Enter on a
    theme other than the current one leaves its id in `chosen` for the
    caller to drain with take_chosen() and apply.
    """

    def __init__(self):
        self.sel = None      # None = closed, else highlighted row
        self.chosen = None   # a picked theme id, drained by the caller

    @property
    def is_open(self):
        return self.sel is not None

    def open(self, themes, current):
        """Open on the current theme's row (the first, when unknown)."""
        ids = list(themes.values())
        self.sel = ids.index(current) if current in ids else 0

    def close(self):
        self.sel = None

    def take_chosen(self):
        """Hand the picked theme id to the caller, once."""
        hit, self.chosen = self.chosen, None
        return hit

    def handle(self, action, themes, current):
        """Route keys to the theme picker; everything else passes through."""
        names = list(themes) if themes else []
        if self.sel is None:
            if action == 'key:t' and names:
                self.open(themes, current)
                return True
            return False
        if not names:  # source lost its themes (fallback) — just close
            self.close()
            return True
        if action == 'fwd':
            self.sel = (self.sel - 1) % len(names)
        elif action == 'back':
            self.sel = (self.sel + 1) % len(names)
        elif action == 'key:enter':
            choice = themes[names[self.sel]]
            self.close()
            if choice != current:
                self.chosen = choice
        elif action in ('escape', 'key:t', 'quit'):
            self.close()
        return True  # while the menu is open, no key reaches the map


def _theme_menu_overlay(names, sel, current, lang, cols, rows):
    """The theme list, drawn over the map via live_loop's \\x00 overlay
    channel. `sel` is the highlighted row, `current` the active id.
    A rule separates the themes coloured here from the server's."""
    kinds = [is_local(THEMES.get(n)) for n in names]
    lines, rows_of = [], []
    for i, name in enumerate(names):
        if i and kinds[i - 1] and not kinds[i]:
            lines.append(None)
        mark = "●" if THEMES.get(name) == current else " "
        rows_of.append(len(lines))
        lines.append(f" {mark} {name}")
    return _live.menu_box(lines, cols, rows, title=rs('theme', lang),
                          sel=rows_of[sel], border=fg(*MUTED))


def _fmt_expire(iso, use_24h):
    """"2026-07-17T05:00:00Z" → localised time-of-day, or None."""
    if not iso:
        return None
    try:
        exp = from_iso(iso)
    except (ValueError, AttributeError) as exc:
        log_failure("radar/warnings", "expiry time", exc, fallback="time omitted")
        return None
    return _fmt_local(exp, use_24h)


def _degrees(celsius, runtime):
    return (f"{round(celsius)}°C" if runtime.metric
            else f"{round(celsius * 9 / 5 + 32)}°F")


def water_reading(celsius, runtime):
    """The sea's temperature under its word: "water 9°C", "水温 9°C"."""
    from linecast._i18n import lang_of
    return f"{rs('water', lang_of(runtime))} {_degrees(celsius, runtime)}"


def over_water(basemap, mouse_pos, graph_w, height_cells):
    """Whether the cell under the pointer has water in it, as the
    basemap fills it: either of its two sub-pixels."""
    sea = getattr(basemap, "sea", None)
    if not sea or not mouse_pos:
        return False
    cx, cy = mouse_pos[0] - 1, mouse_pos[1] - 2  # as _build_hover_chip
    if not (0 <= cx < graph_w and 0 <= cy < height_cells):
        return False
    return any(row < len(sea) and cx < len(sea[row]) and sea[row][cx]
               for row in (cy * 2, cy * 2 + 1))


def conditions_at(field, t_idx, layers, lon, lat, runtime):
    """The condition layers' reading at a place: ["14°C", "↗ 12km/h",
    "gusts 31km/h"].  The arrow points where the wind blows, as the
    map's do, and is left off where the map draws none.  The gusts
    come with the wind layer, where they blow harder than the wind.  A
    value the model does not have is left out."""
    parts = []
    if "temp" in layers:
        temp = field.sample_temp(t_idx, lon, lat)
        if temp is not None:
            parts.append(_degrees(temp, runtime))
    wind = field.sample_wind(t_idx, lon, lat) if "wind" in layers else None
    if wind is not None:
        speed, bearing = wind
        shown = fmt_wind(runtime.wind_from_kmh(speed), runtime)
        parts.append(f"{arrow_toward(bearing)} {shown}" if speed >= CALM_KMH
                     else shown)
        gust = field.sample_gust(t_idx, lon, lat)
        if gust is not None:
            # harder as shown, too: 36.3 over 36 is the same figure twice
            if gust > speed and fmt_wind(runtime.wind_from_kmh(gust), runtime) != shown:
                parts.append(fmt_gusts(runtime.wind_from_kmh(gust), runtime))
    return parts


def _build_hover_chip(warns, conditions, mouse_pos, bbox, graph_w,
                      height_cells, cols, rows, use_24h, camera=None):
    """A floating chip for the place under the cursor, drawn over the map
    via live_loop's \\x00 overlay channel: the warning(s) there, then
    `conditions(lon, lat)`, the condition layers' reading (see
    conditions_at).  Empty string off the map, or with nothing to say.

    The warned *area* is hoverable, not just its braille outline: we invert
    the cell → lon/lat projection and point-in-polygon test the raw rings, so
    the whole polygon interior surfaces its alert.
    """
    mcol, mrow = mouse_pos
    cx, cy = mcol - 1, mrow - 2  # 1-based terminal → 0-based cell (row 1 = header)
    if not (0 <= cx < graph_w and 0 <= cy < height_cells):
        return ""
    if camera is not None:
        from linecast.radar import window
        at = window.ground(camera, cx, cy)
        if at is None:
            return ""
        lat, lon = at
    else:
        minlon, minlat, maxlon, maxlat = bbox
        lon = minlon + (cx + 0.5) / graph_w * (maxlon - minlon)
        lat = maxlat - (cy + 0.5) / height_cells * (maxlat - minlat)

    # most-severe-first (warns is least-severe-first), so the deadliest
    # overlapping warning heads the list
    hits = [(color, info) for _sev, color, rings, info in warns or ()
            if _point_in_rings(lon, lat, rings)]
    hits.reverse()

    TBG = bg(*TOOLTIP_BG_RGB)
    lines = []
    for color, info in hits[:4]:
        name = info.get("name", "")
        if info.get("emergency"):
            name += " ‼"
        elif info.get("pds"):
            name += " (PDS)"
        until = _fmt_expire(info.get("expire"), use_24h)
        tail = f"  {fg(*MUTED)}→ {until}" if until else ""
        cfg = fg(*ensure_contrast(color, TOOLTIP_BG_RGB, 3.0))
        lines.append(f"{TBG} {cfg}{name}{tail} ")
    if len(hits) > 4:
        lines.append(f"{TBG} {fg(*MUTED)}+{len(hits) - 4} ")
    reading = conditions(lon, lat) if conditions else []
    if reading:
        lines.append(f"{TBG} {fg(*TOOLTIP_TEXT_RGB)}{'  '.join(reading)} ")
    if not lines:
        return ""

    # right of the pointer, or ending just left of it at the screen edge
    return _live.pointer_chip(lines, mcol + 1, mrow, cols, rows,
                              pad_bg=TBG, flip_at=mcol)


def _timeline_bar(idx, n, width, present=None, loaded=None):
    """A compact scrubber: ─ track, ┼ notch at the present frame, ● playhead.

    With `loaded` (per-frame booleans), track cells whose frames haven't
    buffered yet draw faint, so the bar visibly fills in as fetches land.
    """
    if n <= 1 or width < 3:
        return ""
    pos = round(idx / (n - 1) * (width - 1))
    now = (round(present / (n - 1) * (width - 1))
           if present is not None else None)

    def cell(i):
        if i == pos:
            return f"{fg(*MARKER)}●"
        ch, color = ("┼", MUTED) if i == now else ("─", DIM)
        if loaded is not None and not loaded[round(i / (width - 1) * (n - 1))]:
            color = FAINT
        return f"{fg(*color)}{ch}"

    return "".join(cell(i) for i in range(width)) + RESET


_theme.track_imports(globals(), "linecast.weather.style")
