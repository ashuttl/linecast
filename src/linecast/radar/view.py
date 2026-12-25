#!/usr/bin/env python3
"""Radar — terminal weather radar over a braille basemap.

Renders live base-reflectivity over a braille basemap: the sea is a solid
colour fill, coastlines and state/national borders are braille strokes, and
the radar echoes blend over it all as a half-block colour fill (labels and
braille keep the blended echo colour as their background).  In live mode,
scroll (or arrow keys) to rewind through the last few hours and watch a storm
approach.

Optional condition layers ride along: a temperature tint painted beneath the
geography, and neutral wind arrows whose contrast rises with speed (calm air
draws nothing) — both sampled from Open-Meteo and time-synced to the
displayed frame, so rewinding rewinds them too.

Data: LibreWXR everywhere (radar composites where a public network has
one, model precipitation elsewhere, 60-min forecast frames, selectable
colour themes); falls back to NEXRAD via Iowa Environmental Mesonet (IEM)
in the continental US and RainViewer elsewhere. Basemap from Natural Earth.
Condition layers from Open-Meteo.

Everything drawn is here: render_radar composes one frame.  What runs
when you type `radar` — the arguments, the source, the keys and the live
loop — is in radar.live.

Usage: radar [--location LAT,LNG | PLACE] [--zoom DEG] [--theme NAME]
             [--layer radar|satellite] [--layers temp,wind] [--source NAME]
             [--print] [--search CITY]
"""

import time as _time
from datetime import datetime, timezone

from linecast.terminal.color import fg, RESET
from linecast.terminal.framebuffer import get_terminal_size
from linecast.terminal import theme as _theme
from linecast.radar import frames as _frames
from linecast.radar import layers as _layers
from linecast.radar import warnings as _warnings
from linecast.radar import window as _window
from linecast.terminal.live import overlay
from linecast.radar.basemap import DotLayer, in_lake
from linecast.radar.i18n import rs
from linecast._xyz import bbox_for
from linecast.radar.render import _bbox_key, compose
from linecast.radar.frames import (
    _cached_frame, _ensure_prefetch, _load_frame, _nearest_cached, _play_gate, _sat_timeline,
)
from linecast.radar.sources import has_radar
from linecast.terminal.scenes import Memo, SceneCache
from linecast.radar.ui import (
    CROSSHAIR, DIM, MARKER, MUTED, _ShiftedBasemap, _build_hover_chip, _fmt_local,
    _get_basemap, conditions_at, hold, live_basemap, over_water, standin, panned_place,
    shift_grid, water_reading, _theme_menu_overlay, _timeline_bar,
)
from linecast._runtime import current_runtime
from linecast._log import exits_on_user_error, log_failure
from linecast.terminal.textwidth import fit, pad, visible_len
from linecast.terminal.spinner import SPINNER_FRAMES

# display layers, toggled by the s key: precipitation (5-min frames) or
# the satellite cloud mosaic alone (hourly, deeper timeline)
LAYERS = ("radar", "sat")

# condition-layer state: fetched fields and rendered temp tints, both small
_field_cache = SceneCache(keep=5, max_age=1800, name="condition field")  # field_key -> Field
_temp_cache = Memo(keep=7)  # (bbox, w, h, field id, hour) -> sub-pixel tint buffer
# field_key -> SeaField, for the chip under the pointer (see _reading)
_sea_cache = SceneCache(keep=5, max_age=_layers._SEA_TTL, name="sea temperature")

_last_field = None  # the condition field last drawn, for a window in motion

LAYER_NAMES = {"temp": "temp", "temperature": "temp", "t": "temp",
               "wind": "wind", "w": "wind"}
# One field carries every condition, whichever layer asked for it.
CONDITION_LAYERS = frozenset(LAYER_NAMES.values())


def parse_layers(value):
    """'temp,wind' (any aliases) -> frozenset, or None on an unknown name."""
    layers = set()
    for part in value.replace(";", ",").split(","):
        part = part.strip().lower()
        if not part:
            continue
        name = LAYER_NAMES.get(part)
        if name is None:
            return None
        layers.add(name)
    return frozenset(layers)


def _get_field(bbox, block):
    """The condition Field covering `bbox`; may spawn a background fetch.

    Static mode (block=True) fetches synchronously; live mode returns None
    on a miss and nudges a repaint when the background fetch lands, same as
    radar frames.
    """
    key = _layers.field_key(bbox)
    try:
        return _field_cache.get(key, block,
                                lambda: _layers.fetch_field(bbox))
    except Exception as exc:
        log_failure("radar/layers", "condition field", exc, fallback="temp/wind layers off")
        return None


def _reading(field, t_idx, lon, lat, units, ground, wet):
    """What the chip under the pointer reads of the conditions: the
    whole field, and over water the sea's temperature when it is in
    hand.  The sea is asked for only here, with a pointer on water and
    a condition layer on: it is a second request the size of the field's."""
    parts = conditions_at(field, t_idx, CONDITION_LAYERS, lon, lat, units)
    # the model has no lakes, and the sea beside one is not its reading
    sea = _get_sea(ground) if wet and not in_lake(lon, lat) else None
    water = None if sea is None else sea.sample(lon, lat)
    if water is not None:
        parts.append(water_reading(water, units))
    return parts


def _get_sea(bbox):
    """The SeaField covering `bbox`, or None until its fetch lands: the
    chip under the pointer is redrawn when it does.  Never waited for."""
    key = _layers.field_key(bbox)
    try:
        return _sea_cache.get(key, False, lambda: _layers.fetch_sea(bbox))
    except Exception as exc:
        log_failure("radar/layers", "sea temperature", exc, fallback="no water reading")
        return None


def _temp_buffer(field, t_idx, bbox, graph_w, height_cells):
    """Memoised temperature tint; rebuilt only when view or hour changes."""
    key = (_bbox_key(bbox), graph_w, height_cells, id(field), t_idx,
           _theme.generation)
    return _temp_cache.get(
        key, lambda: _layers.build_temp_buffer(field, t_idx, bbox,
                                               graph_w, height_cells))


def credit_rungs(source, lang, radar=True):
    """(credit, owed): the footer's credit for *source* in *lang*, and
    the least of it a narrow footer keeps, cut to fit if it must be.

    A source with a `credit` name gets the forecast credit's phrase in
    the reader's language, "Weather data by RainViewer", or where it
    draws a model rather than radar (`models`, and *radar* false),
    radar's own, "Precipitation model by LibreWXR (no radar here)".
    Its licence follows, and what is owed is the name and the licence.
    A source without one (IEM's, a test's) shows its attribution as it
    is."""
    name = getattr(source, "credit", None)
    if name is None:
        return source.attribution, source.attribution
    if radar or not getattr(source, "models", False):
        from linecast.weather.credits import data_attribution
        text = data_attribution(name, lang)
    else:
        text = rs("credit_model", lang, source=name)
    licence = getattr(source, "licence", "")
    if not licence:
        return text, name
    return f"{text} · {licence}", f"{name} · {licence}"


# How wide the place in the header is: the cells a click opens the
# location menu from
_place_width = 0


def place_width():
    return _place_width


# How far behind the clock the newest frame may be and still be called
# now. A radar composite is a few minutes old when it is listed; the
# cloud mosaic is made hourly, and listed up to an hour after that.
_NOW_REACH_MIN = {"radar": 30, "sat": 180}


def _now():
    return datetime.now(timezone.utc)


def frame_age(when, present, layer="radar", clock=None):
    """How far a frame is from now, "-20m" or "+1h", or "" for the
    newest one. The newest stands for now, and the others count from it,
    as long as it is about now: a source that has stopped goes on
    listing its last frames, and those count from the clock instead."""
    clock = clock or _now()
    reach = _NOW_REACH_MIN["sat" if layer == "sat" else "radar"]
    late = (clock - present).total_seconds() / 60 > reach
    delta = round((when - (clock if late else present)).total_seconds() / 60)
    if delta == 0:
        return ""
    mag, sign = abs(delta), "-" if delta < 0 else "+"
    if late and mag >= 120:
        mag = round(mag / 60) * 60  # hours are near enough
    # sat-mode frames sit whole hours back; "-9h" reads, "-540m" doesn't
    return (f"{sign}{mag // 60}h" if mag >= 60 and mag % 60 == 0
            else f"{sign}{mag}m")


def render_radar(lat, lon, location_name, zoom, play_frame=0, playing=True,
                 marker=None, runtime=None, block=True, pan_offset=(0, 0),
                 theme_menu=None, mouse_pos=None, layer="radar",
                 layers=frozenset(), alerts=True, moving=False,
                 location_menu=False, menu="", **_):
    """One frame of the radar, and whether its image failed to load.

    *location_menu* marks the place in the header as the control that
    opens the menu, and *menu* is the menu itself, or its note, drawn
    over everything else that floats.

    Returns (text, failed).  A blocking render (--print) fetches the
    displayed frame itself, and when it fails main() falls down the
    source chain and renders once more.  A live render never waits on
    the network; it shows the nearest frame it has, and says so when
    the prefetcher could not get the displayed one.  Either way the
    echo figure is given only for the displayed frame's own image: over
    an empty map it would read as a clear sky.
    """
    lang = runtime.lang if runtime else "en"
    use_24h = runtime.use_24h if runtime else False
    source = _frames.source()
    cols, rows = get_terminal_size()
    from linecast.terminal import help as _help
    live = bool(getattr(runtime, 'live', False))
    foot_width = cols - visible_len(_help.hint(lang, cols)) - 2 if live else cols
    graph_w = max(20, cols)
    height_cells = max(8, rows - 2)

    bbox = bbox_for(lat, lon, zoom, graph_w, height_cells)
    cam = _window.camera(bbox, graph_w, height_cells)
    # the ground the window shows, which on the camera is more than
    # its bbox: what the field and the warnings are asked about
    ground = bbox if cam is None else cam.bounds
    # a live frame on the camera is never held up: the geography not
    # yet built for this window is drawn rough, and the weather not
    # yet fetched for it is what is in hand, turned to it
    turning = cam is not None and not block
    if turning:
        basemap = live_basemap(bbox, graph_w, height_cells, cam, moving)
    else:
        basemap = _get_basemap(bbox, graph_w, height_cells, cam)

    if layer != "radar" and not _sat_timeline():
        layer = "radar"  # source has no cloud mosaic (IEM fallback)

    # oldest → newest (UTC). The cloud mosaic is hourly, so satellite-only
    # mode scrubs its own (deeper) timeline; radar frames may include future
    frames = (_sat_timeline() if layer == "sat"
              else source.current_frames())
    if not frames:
        msg = f"{fg(*DIM)}{rs('no_frames', lang)}{RESET}"
        foot = _help.footer('', cols, lang) if live else ''
        return "\n".join([msg] + [""] * height_cells + [foot]), False

    # play_frame counts from the "home" frame — the present (newest observed):
    # 0 = now, so pausing (which homes the counter) always lands on now
    present_idx = max((i for i, f in enumerate(frames) if not f.future),
                      default=len(frames) - 1)
    idx = (present_idx + play_frame) % len(frames)
    frame = frames[idx]
    when = frame.time
    present = frames[present_idx].time
    if not block and not moving:
        # live mode warms the window behind the displayed frame; a static
        # render shows one frame and exits, so the rest would only cost
        # the tile servers requests nobody looks at
        _ensure_prefetch(bbox, graph_w, height_cells, frames, start_idx=idx,
                         layer=layer)

    # whether the frame is drawn with warning outlines (see below)
    warned = alerts and _warnings.covers(ground) and not frame.future
    beside = {}
    if block:
        # A printed frame waits on its image, and on its warnings and
        # condition field as well: they are fetched beside the image
        # rather than after it.
        from linecast._fanout import Fanout
        fanout = Fanout()
        if layers:
            beside["field"] = fanout.submit(_get_field, ground, True)
        if warned:
            beside["warnings"] = fanout.submit(_warnings.warnings_at, when)

    err = None
    loading = False
    buffering = False
    mask = n_loaded = None
    if not block and not moving:
        mask, buffering = _play_gate(bbox, graph_w, height_cells, frames,
                                     layer, playing)
        n_loaded = sum(mask)
    if block:
        # static mode: fetch the displayed frame synchronously
        try:
            radar, echo = _load_frame(bbox, graph_w, height_cells, frame,
                                      layer)
        except Exception as exc:
            log_failure(_frames.source_tag(), "frame load", exc,
                        fallback="blank frame")
            radar = [[None] * graph_w for _ in range(height_cells * 2)]
            echo, err = None, str(exc)
    else:
        # live mode: never block a render on the network — show the nearest
        # cached frame (radar pops in as the prefetcher lands frames)
        hit = _cached_frame(bbox, graph_w, height_cells, frame, layer)
        if hit is not None:
            radar, echo = hit
            if turning:
                hold("echo", bbox, graph_w, height_cells, radar)
        else:
            err = _frames.failure(bbox, graph_w, height_cells, frame, layer)
            loading = err is None and not moving
            echo = None  # a stand-in's echo is another frame's
            hit = _nearest_cached(bbox, graph_w, height_cells, when, layer)
            radar = hit[0] if hit is not None else None
            if radar is None and turning:
                # nothing for this window yet: the weather last drawn,
                # carried round the sphere to it
                radar = standin("echo", bbox, graph_w, height_cells)
            if radar is None:
                radar = [[None] * graph_w for _ in range(height_cells * 2)]

    # condition layers (temperature tint, wind arrows) follow the scrubbed
    # frame's hour, so rewinding shows the field as it was
    field = t_idx = under = wind_ov = None
    if layers:
        units = runtime or current_runtime()  # what the readings are given in
        global _last_field
        field = (beside["field"].result() if block
                 else None if moving else _get_field(ground, block))
        if field is None:
            loading = loading or not (block or moving)
            if turning and _last_field is not None:
                # drawn afresh from the field in hand, where this
                # window is: past the field's edge it reads the edge,
                # which is nearer the truth than a tint that stops
                held_idx = _last_field.nearest_time_idx(when)
                if "temp" in layers:
                    under = _temp_buffer(_last_field, held_idx, bbox,
                                         graph_w, height_cells)
                if "wind" in layers:
                    wind_ov = _layers.wind_overlays(
                        _last_field, held_idx, bbox, graph_w, height_cells)
        else:
            _last_field = field
            t_idx = field.nearest_time_idx(when)
            if "temp" in layers:
                under = _temp_buffer(field, t_idx, bbox, graph_w,
                                     height_cells)
            if "wind" in layers:
                wind_ov = _layers.wind_overlays(
                    field, t_idx, bbox, graph_w, height_cells)

    # storm-based warning outlines valid at the displayed frame's time
    # (live mode: cache-only, the prefetcher warms them alongside frames;
    # A hides them, and the prefetch goes on so they return at once)
    warn_layer = None
    warns = None
    if warned:
        if block:
            try:
                warns = beside["warnings"].result()
            except Exception as exc:
                log_failure("radar/warnings", "fetch", exc, url=_warnings._URL,
                            fallback="no warning outlines")
                warns = None
        else:
            warns = _warnings.cached_at(when)
        if warns:
            warn_layer = DotLayer(bbox, graph_w, height_cells, cam)
            for _sev, color, rings, _info in warns:  # least-severe-first: TO wins
                warn_layer._draw_lines(rings, color, width=2)

    overlays = dict((basemap if hasattr(basemap, "city_overlays")
                     else DotLayer(bbox, graph_w, height_cells, cam)
                     ).city_overlays(lang=lang))
    if wind_ov:
        for pos, (ch, color) in wind_ov.items():  # city labels win the cell
            # third element marks the colour as fixed: arrow contrast IS the
            # wind-speed encoding, so compose() must not adjust it
            overlays.setdefault(pos, (ch, color, True))
    # "your location" marker, pinned geographically (panning can move it
    # off-centre or out of view entirely)
    m_lat, m_lon = marker if marker else (lat, lon)
    minlon, minlat, maxlon, maxlat = bbox
    if cam is None:
        mcol = int((m_lon - minlon) / (maxlon - minlon) * graph_w)
        mrow = int((maxlat - m_lat) / (maxlat - minlat) * height_cells)
    else:
        mcol, mrow = cam.screen_cell(m_lon, m_lat) or (-1, -1)
    if 0 <= mcol < graph_w and 0 <= mrow < height_cells:
        overlays[(mcol, mrow)] = ("+", MARKER)

    dx, dy = pan_offset
    if dx or dy:
        # mid-drag preview: slide the already-composed layers in screen space
        # (no re-projection, no fetches); the real re-render lands on release
        basemap = _ShiftedBasemap(shift_grid(basemap.dots, dx, dy, 0),
                                  shift_grid(basemap.color, dx, dy, None),
                                  shift_grid(basemap.sea, dx, dy * 2, False))
        radar = shift_grid(radar, dx, dy * 2, None)  # sub-pixel rows: 2/cell
        if under is not None:
            under = shift_grid(under, dx, dy * 2, None)
        if warn_layer is not None:
            warn_layer = _ShiftedBasemap(
                shift_grid(warn_layer.dots, dx, dy, 0),
                shift_grid(warn_layer.color, dx, dy, None))
        overlays = {(c + dx, r + dy): v for (c, r), v in overlays.items()
                    if 0 <= c + dx < graph_w and 0 <= r + dy < height_cells}

    # centre crosshair: marks where a pan release will centre the view;
    # omitted while the home marker itself sits on the centre cell
    ccol, crow = graph_w // 2, height_cells // 2
    if (mcol + dx, mrow + dy) != (ccol, crow):
        overlays[(ccol, crow)] = ("+", CROSSHAIR)

    map_lines = compose(basemap, radar, overlays, graph_w, height_cells,
                        warnings=warn_layer, under=under,
                        space=None if cam is None or dx or dy
                        else _window.space(cam))

    # header: play state, frame time, how old/ahead, echo coverage.
    # Both header and footer must never exceed the terminal width: a wrapped
    # line adds a row, scrolling the whole frame up by one.
    panned = abs(lat - m_lat) > 1e-9 or abs(lon - m_lon) > 1e-9
    place = (panned_place(lat, lon, lang) if panned
             else location_name or f"{lat:.2f}, {lon:.2f}")
    age = frame_age(when, present, layer) or rs("now", lang)
    tag = f" {rs('forecast', lang)}" if frame.future else ""
    if buffering:
        # spinner + frame-window progress while auto-play waits to start
        # (the loop re-renders every play_interval, animating the spinner)
        spin_ch = SPINNER_FRAMES[int(_time.monotonic() * 5)
                                 % len(SPINNER_FRAMES)]
        tag += f" · {spin_ch} {rs('loading', lang)} {n_loaded}/{len(frames)}"
    elif loading:
        tag += f" · {rs('loading', lang)}"
    if field is not None:
        # the temperature and wind at the view centre, in the units
        # panned_place uses; hovering reads them anywhere else
        for part in conditions_at(field, t_idx, layers, lon, lat, units):
            tag += f" · {part}"
    icon = "▶" if playing else "⏸"
    # with the cloud layer in, the coverage figure is cloud, not echo —
    # and its word is what tells the two layers apart up here
    if echo is not None:
        tag += " · " + rs("echo_pct" if layer == "radar" else "cloud_pct",
                          lang, pct=f"{echo:.0f}")

    mark = " \u25bc" if location_menu else ""

    def _header(place_str):
        return (f"{fg(*MUTED)}{place_str}{mark}"
                f"{RESET}  {fg(*DIM)}{icon} {_fmt_local(when, use_24h)} · {age}{tag}"
                f"{RESET}")

    header = _header(place)
    over = visible_len(header) - cols
    room = visible_len(place) - over
    if over > 0 and room > 1:  # squeeze the place name first, by cells
        place = fit(place, room)
        header = _header(place)
    header = pad(header, cols)
    global _place_width
    _place_width = min(cols, visible_len(place + mark))

    # footer: attribution + scrubber + controls, dropping pieces that don't fit
    if err:
        foot = f"{fg(*DIM)}{rs('radar_unavailable', lang, err=err[:40])}{RESET}"
    else:
        credit, owed = credit_rungs(source, lang, has_radar(lat, lon))
        left = f"{fg(*DIM)}{credit}{RESET}"
        bar = _timeline_bar(idx, len(frames), min(28, max(10, cols // 3)),
                            present=present_idx, loaded=mask)
        for foot in (f"{left}  {bar}", left):
            if visible_len(foot) <= foot_width:
                break
        else:
            foot = f"{fg(*DIM)}{fit(owed, foot_width)}{RESET}"
    if live:
        foot = _help.footer(foot, cols, lang)
    foot = pad(foot, cols)

    out = "\n".join([header, *map_lines, foot])
    # a single \x00 overlay channel: the theme picker (modal) wins it while
    # open; otherwise a hover chip names any warning under the cursor and
    # reads the conditions there: all of them with either layer drawn,
    # since the field in hand has them
    floating = ""
    if theme_menu is not None:
        names, sel = theme_menu
        floating = _theme_menu_overlay(
            names, sel, getattr(source, "theme", None), lang, cols,
            rows)
    elif mouse_pos and (warns or field is not None) and pan_offset == (0, 0):
        wet = over_water(basemap, mouse_pos, graph_w, height_cells)
        conditions = None if field is None else (
            lambda at_lon, at_lat: _reading(field, t_idx, at_lon, at_lat, units,
                                            ground, wet))
        floating = _build_hover_chip(
            warns, conditions, mouse_pos, bbox, graph_w, height_cells,
            cols, rows, use_24h, camera=cam)
    return overlay(out, floating + menu), err is not None


@exits_on_user_error
def main():
    # the live loop draws through render_radar, so radar.live imports this
    # module; importing it here, at the call, keeps that one-way at load
    from linecast.radar.live import main as live_main
    live_main()

