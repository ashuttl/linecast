#!/usr/bin/env python3
"""Maps — a street map and a terrain map in the terminal.

`--view street` (the default) is in maps.streets and friends: vector
tiles rasterised into fills, braille strokes and labels.  Only a handful
of things on it can afford a label, so the pointer is the other half of
reading it: hover names whatever owns the ink under it and lights that
whole feature up (maps.hover).

`--view terrain` lives here, drawn in a schematic register: colour is
categorical (flat land-cover fields, flat hypsometric bands climbing
green through straw and ochre into mauve, lavender and summit white)
while a multidirectional hillshade underneath carries everything
physical — the grammar of a geologic map rather than a photograph.
The sea is the one smooth gradient, falling to a near-black navy
abyss.  Lakes and rivers are the one thing elevation cannot tell you —
a terrarium sample over a lake is just the height of its surface — so
the inland water comes from the street tiles and joins the shoreline
the elevation already draws.
Geography keeps the radar view's braille identity: the coastline is the
sea-level contour of the elevation data itself (so it always matches
the fill), borders are Natural Earth braille strokes, cities are
labelled dots.  Drag to pan, +/- to zoom, and hover to read the
elevation under the pointer.  The inks, the palette and the composers
are in maps.paint; the loaders and their caches are in maps.loaders;
the live loop and its keys are in maps.live.

Either flat view is built a margin wider than the window and the frame
is a crop of it (maps.overscan), so a pan inside that margin is the
real map at the new centre and costs nothing: no fetch, no reprojection,
the same data cut at another offset.  `--print` builds the window's own
bbox and nothing beyond it.

Usage: maps [--location LAT,LNG | PLACE] [--zoom DEG] [--view MODE]
            [--print] [--search CITY]
"""

import functools
import math
import sys
from typing import NamedTuple

from linecast.maps import builtup as _builtup
from linecast.maps import climate as _climate
from linecast.maps import night_lights as _night_lights
from linecast.maps import globe as _globe
from linecast.maps import globe_now
from linecast.maps import globe_texture
from linecast.maps import hover as _hover
from linecast.maps import lake_depth as _lake_depth
from linecast.maps import overscan as _overscan
from linecast.maps import places as _places
from linecast.maps import style
from linecast.maps import ui
from linecast.maps import underlay as _underlay
from linecast.terminal.color import fg, RESET, color_mode, BG_PRIMARY
from linecast.maps import elevation as _elevation
from linecast.terminal.framebuffer import cell_aspect, get_terminal_size
from linecast.terminal.textwidth import fit, pad, visible_len
from linecast.terminal.live import overlay
from linecast.maps.i18n import ms
from linecast.maps.paint import (
    BORDER_STROKE, MARKER, compact_frame, compose_map, compose_terrain,
)
from linecast.maps.loaders import (
    SHORE_LAND, SHORE_WATER, TerrainView, _EMPTY_TERRAIN, _get_clouds, _get_elevation,
    _get_globe, _get_street_tiles, _sphere, _terrain_buffer, _terrain_cache, _view_key,
    fetch_destination, take_street, take_terrain,
)
from linecast.radar.basemap import DotLayer
from linecast.terminal.braille import edge_dots
from linecast.terminal import theme as _theme
from linecast.radar.i18n import rs
from linecast._xyz import bbox_for
from linecast.radar.ui import (
    CROSSHAIR, DIM, MUTED, panned_place, shift_grid,
)
from linecast._geo import angle_delta, wrap_lon
from linecast._log import exits_on_user_error, log_failure
from linecast.terminal.scenes import Memo

# Zoom is degrees of latitude top to bottom.  The floor used to be 0.1
# (about band 3); street mode's deepest classes — buildings, POI text —
# need 0.0012, which is roughly two metres per braille dot.
MIN_ZOOM_DEG = 0.0012
# past _globe.is_globe the view is an orthographic globe; at
# the ceiling the whole planet fits the screen's height with a margin
# (the disk's diameter is 2·(180/π) ≈ 114.6 zoom-degrees).  A narrow
# terminal needs more room than that: see max_zoom.
MAX_ZOOM_DEG = 130.0
ZOOM_STEP = style.ZOOM_STEP


_route_layer_cache = Memo(keep=1)   # one slot: (route id, view key) -> DotLayer


def map_cells(size=None, show_text=True):
    """The map's size in cells: the terminal's columns, at least 20, by
    its rows less the visible header and footer, at least 8. `size` is a
    (cols, rows) already read; None reads the terminal."""
    cols, rows = size if size is not None else get_terminal_size()
    return max(20, cols), max(8, rows - (2 if show_text else 0))


def max_zoom(gw, hc):
    """The zoom-out ceiling for a gw by hc map: the whole disk on screen.

    MAX_ZOOM_DEG frames the planet against the map's height, which is
    the binding edge on a terminal at least twice as wide as it is
    tall.  Narrower than that and the disk runs off both sides at the
    same zoom, so the ceiling rises in proportion: the planet ends up
    smaller than the height alone would make it, and whole.
    """
    # The map's height in cell widths: hc*2 sub-pixels, each cell_aspect/2.
    return MAX_ZOOM_DEG * max(1.0, hc * 2 * (cell_aspect() / 2.0) / gw)


def wide_source(lat, zoom, gw, hc):
    """Whether a window is drawn from the world's sources.

    Both registers are one camera from the street to the planet, so
    what is left to ask is only where the ground comes from: the
    Mercator sources — the terrarium tiles, the vector polygons —
    while the window is a patch of Mercator, and the baked planet
    beyond (`_globe.local_tiles`).  One question, asked the same way of
    both, because there is no projection left for either to cross —
    so the register is no longer a parameter.
    """
    return not _globe.local_tiles(lat, zoom, gw, hc)


def fit_view(points, gw, hc, margin=0.15):
    """The view that frames `points` on a gw by hc map: (lat, lon, zoom).

    `points` are (lat, lon).  The centre is the middle of their box;
    the zoom is whichever of the box's height and its width, taken at
    the map's aspect, asks for more, with `margin` of the window left
    clear on every side so an endpoint's pin and label sit inside the
    frame rather than on it.  Clamped to the same range the keys walk.
    """
    lats = [p[0] for p in points]
    # each longitude the short way round from the first, so two ends
    # either side of the antimeridian are a few degrees apart and not
    # the width of the planet
    first = points[0][1]
    lons = [first + angle_delta(first, p[1]) for p in points]
    lat_c = max(-80.0, min(80.0, (min(lats) + max(lats)) / 2))
    lon_c = wrap_lon((min(lons) + max(lons)) / 2)
    lat_span = max(lats) - min(lats)
    # The width in the zoom's own unit, degrees of latitude down the
    # screen: hc*2 sub-pixels tall, each cell_aspect/2 cell widths.
    lon_span = ((max(lons) - min(lons)) * math.cos(math.radians(lat_c))
                * (hc * 2) * (cell_aspect() / 2.0) / gw)
    zoom = max(lat_span, lon_span) / (1 - 2 * margin)
    return lat_c, lon_c, max(MIN_ZOOM_DEG, min(max_zoom(gw, hc), zoom))


def _get_route_layer(route, bbox, gw, hc, project=None):
    """The route as its own ranked braille layer, memoized per view.

    Cool cyan, deliberately not the marker's yellow and never the
    motorway's amber: two UI accents in total, yellow for your points
    and cyan for your route, so a route can never read as a road.

    `project` is the view's own placement of a (lon, lat) on the dot
    grid, for a terrain view the camera draws: the line has to run
    along the valley the hillshade puts under it, not the one the bbox
    would.
    """
    if route is None:
        return None

    def build():
        layer = DotLayer(bbox, gw, hc)
        ink = style.palette().get("route",
                                        style.PALETTE_DARK["route"])
        rank = style.LINE_STYLES["route"][3]
        # measured the short way round from the view's middle, so a
        # route across the antimeridian stays on the view it crosses
        mid = (bbox[0] + bbox[2]) / 2
        coords = [(mid + angle_delta(mid, lon), lat)
                  for lon, lat in route.coords]
        layer._draw_lines([coords], ink, width=2, rank=rank,
                          project=project)
        return layer

    return _route_layer_cache.get((id(route), _view_key(bbox, gw, hc)), build)


def _scale_bar(bbox, graph_w):
    """`├────────┤ 500 m`, or "" when no nice distance fits the view.

    Lives at the left of the footer, ahead of the attribution: it is the
    one piece of furniture that tells you what the map *means*, and it
    is cheaper than a grid.
    """
    best = style.scale_bar(bbox, graph_w,
                                 style.use_metric())
    if best is None:
        return ""
    cells, label = best
    return (f"{fg(*DIM)}├{'─' * cells}┤{RESET} "
            f"{fg(*MUTED)}{label}{RESET}  ")


def _credits(view, globe, sun, clouds, lakes=False, lang="en"):
    """Who the ground on screen is drawn from, as the footer's rungs.

    The longest comes first, and each after it is what a narrower
    footer keeps; the last is the least that is owed.  `lakes` is
    whether a lake with sounded depths is on screen.  A credit's label
    ("Terrain:") is in `lang`; the names after it are the sources' own.
    """
    terrain = _elevation.attribution(lang)
    # the Köppen credit is owed only where the climate grid is
    # colouring the ground: the terrain register, flat or globe
    kg = (_climate.ATTRIBUTION
          if view != "street" and _climate.available() else None)
    if globe:
        # either register's globe draws from the elevation tiles
        # (borders and cities are vendored Natural Earth); terrain's
        # adds the climate grid, this hour's clouds add theirs
        base = f"{terrain} · {kg}" if kg else terrain
        attribs = ((f"{base} · {globe_now.attribution(lang)}",
                    base, terrain) if clouds
                   else (base, terrain))
    elif view == "street":
        from linecast.maps.vtiles import attribution_long
        tiles_long = attribution_long()
        if _builtup.enabled():
            # the settlement raster tints street ground too, and its
            # CC-BY credit rides the long rung as it does on terrain
            tiles_long = f"{tiles_long} · {_builtup.ATTRIBUTION}"
        attribs = ((f"{tiles_long} · {globe_now.attribution(lang)}",
                    tiles_long,
                    style.ATTRIB_TILES_SHORT) if clouds
                   else (tiles_long, style.ATTRIB_TILES_SHORT))
    else:
        # terrain's lakes and rivers come from the tiles too, so the
        # first rung credits both sources and the fallbacks shorten;
        # the settlement raster earns its CC-BY credit when in use
        both = f"{terrain} · {style.ATTRIB_TILES_SHORT}"
        long = f"{both} · {kg}" if kg else both
        if _builtup.enabled():
            long = f"{long} · {_builtup.ATTRIBUTION}"
        if clouds:
            long = f"{long} · {globe_now.attribution(lang)}"
        attribs = (long, both, terrain)
    # the night lights are terrain's, flat or globe, and only the
    # sun puts them on screen; the rung above the ladder credits
    # them and every shorter rung stays as it was
    if sun and view != "street" and _night_lights.load():
        attribs = (f"{attribs[0]} · {_night_lights.attribution(lang)}",
                   *attribs)
    # the lake beds are terrain's too, and owed only where one is on
    # screen; the same rung above the ladder
    if lakes and view != "street":
        attribs = (f"{attribs[0]} · {_lake_depth.attribution(lang)}",
                   *attribs)
    return attribs


def _footer(credits, scale, hint_key, width, lang):
    """The footer's line within `width`: the scale bar, the credits and
    the keys' hint, as much of them as fits."""
    hint = (f"{fg(*DIM)}{ms(hint_key, lang).split(' · ?')[0]}{RESET}"
            if sys.stdout.isatty() else "")
    # first rung that fits wins: long+hint, short+hint, short, bare
    ladder = [f"{scale}{fg(*DIM)}{a}{RESET}  {hint}" for a in credits]
    ladder += [f"{scale}{fg(*DIM)}{credits[-1]}{RESET}",
               f"{fg(*DIM)}{credits[-1]}{RESET}", ""]
    for foot in ladder:
        if visible_len(foot) <= width:
            break
    return foot


class _ShiftedLayer:
    """Duck-typed stand-in for a ranked DotLayer during a drag preview."""
    __slots__ = ("dots", "color", "ribbon")

    def __init__(self, dots, color, ribbon=()):
        self.dots = dots
        self.color = color
        self.ribbon = set(ribbon)


# The newest real view in each register, and the ground every frame is
# cut from: street as (bbox, graph_w, height_cells, fills, layer,
# labels), terrain as (bbox, graph_w, height_cells, fill buffer, coast,
# rivers, elevation, borders, the land and water bits, and from
# style.ROADS_BAND the street map's layer and labels, or None until
# they land).  The bbox and
# the size are the *overscan's* — a view is built a margin wider than
# the window that asked for it — so a frame whose window falls inside
# one of these needs nothing fetched at all: at the built view's own
# centre it is a crop of it, and off that centre a resample of it.
#
# A window that has moved past the margin is still drawn from here,
# moved and scaled, while the next view builds: a flat view at a new
# window is a network fetch, and between a gesture and the data there
# is nothing else to draw.
#
# Newest, not last drawn: a view fetched while the camera was moving is
# never drawn by the frame that asked for it, which had moved on by the
# time it arrived.  It is still the truer picture of where the reader
# now is, so each frame takes what has landed since the last one
# (_take_landing) before deciding what it is cutting from.
_last_street = [None]
_last_terrain = [None]

# The axis maps and the carriage itself live in maps.reproject, built
# for the frame budget; these are the names the rest of this module and
# the tests have always used for them.
from linecast.maps import reproject as _reproject  # noqa: E402

_axis_map = _reproject.axis_map
_Reprojection = _reproject.Reprojection
_reprojection = _reproject.reprojection


def _translation(prev, bbox, graph_w, height_cells):
    """(dx, dy) of the window inside `prev`'s grid, or None.

    A pan is taken as a translation: the two windows are the same
    scale and differ in where they start, so a stand-in is `prev`
    sliced and padded rather than resampled sub-cell by sub-cell.
    Only a zoom, a resize or a rounding that does not line up needs
    the axis maps.  The very same window at the very same size is
    nobody's stand-in and comes back None, as it always has.

    A translation is what the flat register's ground *is*, and only
    what the camera's ground looks like from nearby: two orthographic
    views at different centres turn against one another
    (`_globe.crop_dots`).  This is a stand-in, drawn while the real
    view is on its way, and a slice is what it can afford; the frame
    that replaces it is the one that has to be right.
    """
    at = _overscan.locate(_overscan.Frame(prev[0], prev[1],
                                          prev[2]),
                          bbox, graph_w, height_cells, inside=False)
    if at == (0, 0) and (prev[1], prev[2]) == (graph_w, height_cells):
        return None
    return at


def _placed(prev, bbox, graph_w, height_cells, eye=None):
    """`bbox` as `prev` should read it, so that `prev` lands where the
    window's camera puts it.

    The axis maps are linear in longitude and latitude, and the camera
    is so only near its centre: at the top of a flight a view carried
    by them alone would sit several dots off the ground drawn round it
    (`_planet_under`).  So `prev`'s centre goes to the cell the camera
    gives it, and its columns to the width they have at its latitude.
    A window about the same centre needs neither.
    """
    pbbox, pgw, phc = prev[:3]
    lat, lon = (pbbox[1] + pbbox[3]) / 2.0, (pbbox[0] + pbbox[2]) / 2.0
    if (abs(lat - (bbox[1] + bbox[3]) / 2.0) < 1e-9
            and abs(wrap_lon(lon - (bbox[0] + bbox[2]) / 2.0)) < 1e-9):
        return bbox
    cam = _globe.Camera.for_bbox(bbox, graph_w, height_cells, eye)
    if _globe.forward(lat, lon, cam.lat0, cam.lon0)[2] <= 0.0:
        return bbox
    col, row = cam.cell(lon, lat)
    cell_h = (bbox[3] - bbox[1]) / height_cells
    cell_w = ((pbbox[2] - pbbox[0]) / pgw
              * cell_h / ((pbbox[3] - pbbox[1]) / phc))
    west, north = lon - col * cell_w, lat + row * cell_h
    return (west, north - height_cells * cell_h, west + graph_w * cell_w, north)


def _cells_of(prev, bbox, graph_w, height_cells, eye=None):
    """(left, right, top, bottom): the window's cells that `prev`, carried
    into it, fills to their edges."""
    at = _translation(prev, bbox, graph_w, height_cells)
    if at is not None:
        left, top = -at[0], -at[1]
        right, bottom = left + prev[1], top + prev[2]
    else:
        pbbox = prev[0]
        minlon, minlat, maxlon, maxlat = _overscan.unwrap(
            _placed(prev, bbox, graph_w, height_cells, eye), pbbox)
        kx = graph_w / (maxlon - minlon)
        ky = height_cells / (maxlat - minlat)
        # a hair in from the edge, so a view that ends on a cell's
        # boundary by its bbox does so by this arithmetic too
        left = math.ceil((pbbox[0] - minlon) * kx - 1e-6)
        right = math.floor((pbbox[2] - minlon) * kx + 1e-6)
        top = math.ceil((maxlat - pbbox[3]) * ky - 1e-6)
        bottom = math.floor((maxlat - pbbox[1]) * ky + 1e-6)
    return (min(graph_w, max(0, left)), max(0, min(graph_w, right)),
            min(height_cells, max(0, top)), max(0, min(height_cells, bottom)))


def _reproject_street(prev, bbox, graph_w, height_cells, ground, eye=None):
    """(fills, layer) of `prev` redrawn into `bbox`, or None.

    Labels and hover stay behind — they belong to the old view, and a
    name under the wrong street is worse than no name at all.
    """
    at = _translation(prev, bbox, graph_w, height_cells)
    if at is not None:
        dx, dy = at
        player = prev[4]
        cut = _overscan.shift_crop
        return (cut(prev[3], dx, dy * 2, graph_w, height_cells * 2, ground),
                _ShiftedLayer(
                    cut(player.dots, dx, dy, graph_w, height_cells, 0),
                    cut(player.color, dx, dy, graph_w, height_cells, None)))
    m = _reprojection(prev, _placed(prev, bbox, graph_w, height_cells, eye),
                      graph_w, height_cells)
    if m is None:
        return None
    player = prev[4]
    dots, color = m.dots(player.dots, player.color)
    return m.fills(prev[3], ground), _ShiftedLayer(dots, color)


def _shift_cut(layer, dx, dy, graph_w, height_cells):
    """A braille layer sliced into a window that has outrun the margin."""
    if layer is None:
        return None
    cut = _overscan.shift_crop
    return _ShiftedLayer(
        cut(layer.dots, dx, dy, graph_w, height_cells, 0),
        cut(layer.color, dx, dy, graph_w, height_cells, None))


def _reproject_terrain(prev, bbox, graph_w, height_cells, eye=None):
    """(fill, coast, rivers, borders) of `prev` in `bbox`, or None.

    Terrain's stand-in is the street one's twin: the shaded ground
    moves and scales, the shoreline, the rivers and the borders go with
    it, and the elevation readout waits — a probe answered from the old
    grid would name the height of somewhere else.  The fill carried
    across is the bare terrain, before the sun and the clouds, so the
    stand-in is shaded where it now is rather than dragging an old
    terminator across the screen.

    Twin in its arithmetic and not in its claim.  The street register
    is drawn on a box that is linear in longitude and latitude, where
    a pan really is a translation; terrain is drawn by the camera,
    where it is one only near the centre.  So this picture is put where
    the camera has its own centre (`_placed`), is out of register away
    from there by `_globe.crop_dots`, and is only ever the one on
    screen while the view it stands in for is being fetched.
    """
    pfill, pcoast, privers = prev[3], prev[4], prev[5]
    pborders = prev[7]
    at = _translation(prev, bbox, graph_w, height_cells)
    if at is not None:
        dx, dy = at
        cut = _overscan.shift_crop
        return (cut(pfill, dx, dy * 2, graph_w, height_cells * 2,
                    BG_PRIMARY),
                cut(pcoast, dx, dy, graph_w, height_cells, 0),
                _shift_cut(privers, dx, dy, graph_w, height_cells),
                _shift_cut(pborders, dx, dy, graph_w, height_cells))
    m = _reprojection(prev, _placed(prev, bbox, graph_w, height_cells, eye),
                      graph_w, height_cells)
    if m is None:
        return None
    coast = m.dots(pcoast)[0] if pcoast is not None else None
    rivers = None
    if privers is not None:
        rivers = _ShiftedLayer(*m.dots(privers.dots, privers.color))
    borders = None
    if pborders is not None:
        borders = _ShiftedLayer(*m.dots(pborders.dots, pborders.color))
    return m.fills(pfill, BG_PRIMARY), coast, rivers, borders


def _disk_centre(bbox):
    """The globe centre a bbox stands for, at the globe loader's own
    rounding: two windows that share a view key share a centre."""
    return (round((bbox[1] + bbox[3]) / 2, 2),
            round((bbox[0] + bbox[2]) / 2, 2))


def _limb_in(prev):
    """Whether the last view had the planet's limb in its picture.

    What decides if it can stand in for a window about another centre.
    A view whose corners are on the disk is a patch of the sphere like
    any other, and a window a few columns over is that patch
    translated, to within the shear a slice already accepts
    (`_overscan.MAX_SHEAR`): the case is a pan inside the margin
    and then a zoom out past the tiles, whose overscan is centred where
    the window was built and not where it now is, and a frame of bare
    ground there is the cut this camera was made to remove.  A view
    with the limb in it is the one no translation is honest about — a
    moved centre turns the geography under a disk that stays where it
    is — and that view gets no stand-in.
    """
    pbbox, pgw, phc = prev[0], prev[1], prev[2]
    return _globe.cap_sine(pbbox[3] - pbbox[1], pgw, phc) >= 1.0


def _usable_landing(landed, graph_w, height_cells):
    """Whether a view that landed between frames was built for this window.

    A landing is either a window build — `--print`, a destination
    fetched blocking — or an overscan for a window this size.  Anything
    else came from a terminal that has since been resized, and taking it
    would fit the old shape of the window inside the new one.
    """
    pw, ph = _overscan.padding(graph_w, height_cells)
    return tuple(landed[1:3]) in ((graph_w, height_cells),
                                  (graph_w + 2 * pw, height_cells + 2 * ph))


def _take_landing(view, graph_w, height_cells):
    """Take whatever has landed since the last frame as this frame's source.

    Once per frame and before anything else, because what has landed
    decides the rest: a window inside the new view is a crop of it and
    asks for nothing, where a moment ago it would have been reprojected
    from the view before.
    """
    if view == "street":
        landed = take_street()
        if landed is not None and _usable_landing(landed, graph_w,
                                                  height_cells):
            _last_street[0] = landed
        return
    landed = take_terrain()
    if landed is None or not _usable_landing(landed, graph_w, height_cells):
        return
    # the shaded buffer it stands in through is the one its own frame
    # would have built, and the memo hands that frame back this very grid
    lbbox, lgw, lhc, lview = landed[:4]
    leye = landed[4] if len(landed) > 4 else None
    _last_terrain[0] = (
        lbbox, lgw, lhc, _terrain_buffer(lview, lbbox, lgw, lhc, **_eyed(leye)),
        lview.coast, lview.rivers, lview.elev, lview.borders, lview.shore,
        None, None, leye)


# Where each register's view in hand keeps the eye it was projected
# about (globe.Camera.eye): the last slot of _last_terrain's tuple and
# of _last_street's, after the layers.  Older tuples, and the ones the
# tests build by hand, stop short of it and mean a view looking down.
_TERRAIN_EYE, _STREET_EYE = 11, 6


def _eye_of(view, last):
    """The eye a register's view in hand was projected about, or None."""
    i = _STREET_EYE if view == "street" else _TERRAIN_EYE
    return last[i] if len(last) > i else None


def _eyed(eye):
    """The keyword a loader is handed for its eye: nothing for a view
    looking straight down, which asks as it always has."""
    return {} if eye is None else {"eye": eye}


def _kept(keep):
    """The keyword a street loader is handed for the names to keep:
    nothing when there are none."""
    return {"keep": keep} if keep else {}


def _names_in_hand(view):
    """The names the register's view in hand had written, with the
    ground each stood on (`streets.build_street_view`), for the next
    build to keep where they still fit — a street view's own, or the
    street lines a terrain view carries."""
    if view == "street":
        last = _last_street[0]
        layer = last[4] if last is not None and len(last) > 4 else None
    else:
        last = _last_terrain[0]
        layer = last[9] if last is not None and len(last) > 9 else None
    return getattr(layer, "labels_placed", ()) or ()


def _flat_frame(view, bbox, graph_w, height_cells, block, motion, cap=None,
                eye=None):
    """(the view to build, where the window sits in it, what is in hand).

    A blocking frame — `--print` — builds the window's own bbox and
    nothing beyond it, so a printed map is the bytes it has always been.
    Live, the window is a crop: of the view already in hand when that
    one reaches this far, and otherwise of a fresh overscan.  The third
    value is the built view itself when it is the one in hand, which is
    what keeps a pan inside the margin from asking the loader anything
    at all.

    Terrain's margin sits evenly on every side and its `motion` is
    ignored: under one camera an overscan is the same centre with more
    cells, so a window at that centre samples the very same plane
    points and its crop is exact.  A window that has since panned off
    it is a crop of the same *ground*, which is not the same thing:
    the built view has turned with the meridians, and the samples are
    there at somewhere other than the offset.  A frame at rest goes
    and gets them (_overscan.Resample); a frame in motion slices,
    and `cap` is what stops the slice being taken so far off the built
    view's centre that a reader can see it swim
    (_overscan.locate).
    """
    if block:
        return (_overscan.window_frame(bbox, graph_w, height_cells, eye),
                (0, 0), None)
    last = (_last_street if view == "street" else _last_terrain)[0]
    if last is not None:
        frame = _overscan.Frame(last[0], last[1], last[2],
                                _eye_of(view, last))
        at = _overscan.locate(frame, bbox, graph_w, height_cells,
                              cap=cap, eye=eye)
        if at is not None:
            return frame, at, last
    frame, at = _overscan.plan(bbox, graph_w, height_cells, motion, eye=eye)
    if cap is not None and not _margin_is_local(frame):
        return (_overscan.window_frame(bbox, graph_w, height_cells, eye),
                (0, 0), None)
    return frame, at, None


def _margin_is_local(frame):
    """Whether an overscan can be drawn from the Mercator sources.

    Asked of a margin round a window already within their reach, so
    the hand-off itself is not the question (`_globe.local_tiles`);
    what is left is whether the margin's corners stay on the disk and
    off the Mercator edge.  Where they do not — a window a degree or
    two short of the hand-off on a wide terminal — the window is
    built alone and does without its margin.
    """
    cam = _globe.Camera.for_bbox(frame.bbox, frame.gw, frame.hc, frame.eye)
    return _globe.local_tiles(cam.lat, cam.zoom, frame.gw, frame.hc,
                              margin=True)


def _get_terrain(bbox, gw, hc, block, window=None, eye=None):
    """The terrain register's one loader, whatever the zoom.

    The footprint picks the source and nothing else does: within the
    Mercator sources' reach the view is stitched from terrarium tiles
    and vector polygons, and beyond it from the planet baked once into
    a texture.  Both arrive through the same camera, so the two meet
    without a seam — the detail changes at the hand-off, the shape does
    not.

    The footprint is the *window's*, when `window` says the bbox is
    its overscan: the margin is a quarter again as wide, and a crop
    has to be the map the window itself would draw.
    """
    cam = _globe.Camera.for_bbox(bbox, gw, hc, eye)
    if window is not None:
        wcam = _globe.Camera.for_bbox(window[0], gw, window[1], eye)
        local = wcam.local_tiles
    else:
        local = cam.local_tiles
    if local:
        return _get_elevation(bbox, gw, hc, block, window, **_eyed(eye))
    view = _get_globe(cam.lat, cam.lon, cam.zoom, gw, hc, block)
    if view is None:
        return _EMPTY_TERRAIN
    return TerrainView(
        view.elev, view.coast,
        view.water if view.water is not None else view.wet,
        None, view.cover, view.borders, view.fill, view.shade, view.atmo,
        view.lls, view.glow_lls)


def _get_street(bbox, gw, hc, block, lang="en", reserved=(), window=None,
                eye=None, keep=()):
    """The street register's one loader, whatever the zoom.

    `_get_terrain`'s twin.  The footprint picks the source and nothing
    else does: within the Mercator sources' reach the view is
    rasterised from the vector tiles, and beyond it the planet's own
    baked texture fills it.  Both arrive through the same camera, so
    the two meet without a seam — the detail changes at the hand-off,
    the shape does not.

    The footprint is the *window's*, when `window` says the bbox is its
    overscan: the margin is a quarter again as wide, and a crop has to
    be the map the window itself would draw.
    """
    cam = _globe.Camera.for_bbox(bbox, gw, hc, eye)
    if window is not None:
        local = _globe.Camera.for_bbox(window[0], gw, window[1],
                                       eye).local_tiles
    else:
        local = cam.local_tiles
    if local:
        return _get_street_tiles(bbox, gw, hc, block, lang, reserved, window,
                                 **_eyed(eye), **_kept(keep))
    view = _get_globe(cam.lat, cam.lon, cam.zoom, gw, hc, block, street=True)
    if view is None or view.elev is None:
        return None, None, None
    # the band the tiled view would have been cut at, read the way
    # `streets.view_tiles` reads it — off the window a crop is for,
    # never off the margin around it
    wbbox, whc = window if window is not None else (bbox, hc)
    band = style.band_for(style.z_eff(wbbox, whc))
    return _street_planet(view, cam, gw, hc, lang, band)


def _street_planet(view, cam, gw, hc, lang, band):
    """(fills, layer, overlays) for the street register past the tiles.

    The street map's idiom — two quiet fills and a braille coastline —
    bent onto the sphere, in the same water, ground and coast ink the
    flat map paints, so the hand-off changes the curvature and nothing
    else.  A palette that paints no fills (the 16-colour line map) gets
    background, and the coastline carries the geography alone, exactly
    as it does on the flat map.

    No borders, because the flat street map draws none, and no city
    lights, because those belong to terrain in either projection.  The
    names are the vendored gazetteer's, placed and inked by exactly the
    call the tiled view makes below `style.GAZETTEER_BAND`
    (`maps.places.street_overlays`) — so crossing the hand-off changes
    what the ground is drawn from and leaves the cities where they
    were, spelled and emphasised as they were.  The tiles' own country
    and water names stop here, as the roads and the POIs do, because
    nothing out here carries them.
    """
    palette = style.palette()
    # the theme generation rides along, as it does on the flat views: a
    # terminal that changes theme must miss a buffer with the old inks
    key = (round(cam.lat, 2), round(cam.lon, 2), round(cam.zoom, 1),
           gw, hc, "street", view.fill is not None, _theme.generation)

    def build():
        fills = _globe.fill_buffer(
            view.elev, palette.get("water"), palette.get("ground"),
            BG_PRIMARY, view.wet if view.wet is not None else view.water)
        _globe.shade_buffer(fills, view.shade, view.atmo, BG_PRIMARY)
        return fills

    fills = _terrain_cache.get(key, build)
    ink = palette.get("coast", style._PALETTE_16_DEFAULT)
    # the shore is the whole of this register's line work out here, and
    # it is a layer rather than a mask because that is what the street
    # composer reads: one ranked layer, ink and all
    coast = (view.coast if view.coast is not None
             else [[0] * gw for _ in range(hc)])
    layer = _ShiftedLayer(coast, [[ink] * gw for _ in range(hc)])
    overlays = _places.street_overlays(cam, band, palette, lang)
    return fills, layer, overlays


# How far out of register a slice may be before the resample is worth
# taking, in braille dots: a quarter of one, which is the same drift
# _overscan.SLACK already lets a crop's own cell boundaries have
# and is well under the width of anything drawn.
_SLICE_DOTS = 0.25


def _exact_crop(frame, bbox, graph_w, height_cells, at, moving, eye=None):
    """The resample to take a resting window out of `frame` with, or None.

    None while the view is moving: at 160x45 a slice is under a
    millisecond and a resample is ten, or thirty-five the first time
    at a new offset, and thirty frames a second against a build
    holding the interpreter lock is not where that goes.  The frames
    under a hand are a preview of the one about to land anyway.

    None, too, wherever the slice already *is* the resample — a window
    at the built view's own centre, a window whose shear is under a
    quarter of a dot, and the whole of street scale, where the ground
    was rasterised onto a box linear in longitude and latitude and a
    crop of that box is the window's own picture (`_globe.affine_ok`).
    """
    if moving:
        return None
    if frame.eye is not None or eye is not None:
        # two crops of one plane are a translation of one another, and
        # the slice is the resample (`globe.Camera.eye`)
        weye = eye if eye is not None else ((bbox[1] + bbox[3]) / 2.0,
                                            (bbox[0] + bbox[2]) / 2.0)
        if _overscan.same_eye(frame.eye_point, weye):
            return None
    cam = _globe.Camera.for_bbox(frame.bbox, frame.gw, frame.hc, frame.eye)
    if cam.affine:
        return None
    zoom = height_cells * frame.cell[1]
    shear = _globe.crop_dots(
        cam.lat, _globe.cap(zoom, graph_w, height_cells),
        graph_w, height_cells,
        at[0] + graph_w / 2 - frame.gw / 2,
        at[1] + height_cells / 2 - frame.hc / 2)
    if shear < _SLICE_DOTS:
        return None
    return _overscan.resample(frame, bbox, graph_w, height_cells, eye)


class _Window(NamedTuple):
    """One frame's window on the map, and the view it is cut from.

    The bbox and the size in cells are the window's own, and the centre
    and the zoom are the camera they stand for.  `wide` is a window past
    the tiles' reach, where the planet's baked texture is the ground.
    `frame` is the view built for the window, an overscan or the window
    itself, and `at` is where the window sits in it; `cropping` is
    whether the two differ in size.
    """
    bbox: tuple
    graph_w: int
    height_cells: int
    lat0: float
    lon0: float
    zoom: float
    wide: bool
    frame: _overscan.Frame
    at: tuple
    cropping: bool
    eye: tuple | None = None   # the point it is projected about (Camera.eye)

    @classmethod
    def of(cls, bbox, graph_w, height_cells, frame=None, at=(0, 0), eye=None):
        """The window over `bbox`, cut from `frame` at `at`; with no
        frame, the window is its own view, as `--print` builds it."""
        lat0 = (bbox[1] + bbox[3]) / 2
        lon0 = (bbox[0] + bbox[2]) / 2
        zoom = bbox[3] - bbox[1]
        if frame is None:
            frame = _overscan.window_frame(bbox, graph_w, height_cells, eye)
            at = (0, 0)
        return cls(bbox, graph_w, height_cells, lat0, lon0, zoom,
                   not _globe.local_tiles(lat0, zoom, graph_w, height_cells),
                   frame, at, (frame.gw, frame.hc) != (graph_w, height_cells),
                   eye)

    def camera(self):
        """The window's own camera."""
        return _globe.Camera.for_bbox(self.bbox, self.graph_w,
                                      self.height_cells, self.eye)


class _Marks(NamedTuple):
    """The reader's own marks, each the window cell it falls in or None:
    home, and a route's destination and origin."""
    marker: tuple | None = None
    dest: tuple | None = None
    origin: tuple | None = None


# Each register's loader, as _load_register reports on it: the view it
# hands back with nothing in it, and how a blocking load that failed is
# logged (the area, what failed, and what is drawn instead).
_TERRAIN_LOAD = (_EMPTY_TERRAIN, "maps/elevation", "terrain load", "empty terrain")
_STREET_LOAD = ((None, None, None), "maps/vtiles", "street load", "empty street map")


def _load_register(loader, win, block, source, what):
    """(view, loading, err): the view `win` is cut from, from `loader`.

    `loader` is a register's own, called for the window's frame, and
    `what` is that register's line above.  When `source`, the view this
    window is a crop of, is already in hand, the loader is not asked and
    nothing goes to the network.  A blocking load that fails is logged
    and drawn empty, with the error for the footer; a live one answers
    at once, and is loading while its view's first field (the
    elevation, or the fills) is still None.
    """
    empty, area, task, fallback = what
    if source is not None:
        return empty, False, None
    frame = win.frame
    hint = _overscan.window_hint(frame, win.graph_w, win.height_cells)
    if not block:
        view = loader(frame.bbox, frame.gw, frame.hc, False, window=hint,
                      **_eyed(frame.eye))
        return view, view[0] is None, None
    try:
        return (loader(frame.bbox, frame.gw, frame.hc, True, window=hint,
                       **_eyed(frame.eye)), False, None)
    except Exception as exc:
        log_failure(area, task, exc, fallback=fallback)
        return empty, False, str(exc)


def _roads(win):
    """Whether this window carries the street map's lines over the
    ground (style.ROADS_BAND): close in, and drawn from the tiles."""
    return (not win.wide and style.band_for(style.z_eff(win.bbox, win.height_cells))
            >= style.ROADS_BAND)


def _street_lines(win, block, lang, reserved, source):
    """(layer, labels) of the street map over `win`'s frame, or (None, None)
    while they are on their way.

    The same build the street register makes for the frame, under the
    same key, so switching registers over one window asks for nothing
    twice.  Live, a view not yet built starts building and answers
    None; when it lands, the view in hand (`source`) is given it, so
    every crop after that carries it without asking again.
    """
    if source is not None and len(source) > 10 and source[9] is not None:
        return source[9], source[10]
    frame = win.frame
    hint = _overscan.window_hint(frame, win.graph_w, win.height_cells)
    try:
        _fills, layer, labels = _get_street(frame.bbox, frame.gw, frame.hc, block,
                                            lang, reserved or (), window=hint,
                                            **_eyed(frame.eye),
                                            **_kept(_names_in_hand("terrain")))
    except Exception as exc:
        log_failure("maps/vtiles", "street lines over terrain", exc,
                    fallback="the ground alone")
        return None, None
    if layer is None:
        return None, None
    if source is not None and _last_terrain[0] is source:
        _last_terrain[0] = source[:9] + (layer, labels) + source[11:]
    return layer, labels


def _ground_inks(labels):
    """The street map's labels re-inked for the shaded ground.

    Their inks were chosen against the street map's dark fills: greys
    at a few brightnesses that read as a ladder of emphasis there and
    as mist on a lavender town.  Over terrain a grey takes the
    contrast ink the composer picks per cell, as the gazetteer's names
    do; a coloured ink -- a shield's, a water name's -- is the thing's
    own and stays.
    """
    out = {}
    for cell, ov in labels.items():
        ink = ov[1]
        if ink is not None and max(ink) - min(ink) < 40:
            ov = (ov[0], None, *ov[2:])
        out[cell] = ov
    return out


def _stand_in_layer(prev, layer, bbox, graph_w, height_cells, eye=None):
    """A braille layer of the last view carried into this window the
    way its ground is (`_reproject_terrain`), or None."""
    if layer is None:
        return None
    at = _translation(prev, bbox, graph_w, height_cells)
    if at is not None:
        return _shift_cut(layer, at[0], at[1], graph_w, height_cells)
    m = _reprojection(prev, _placed(prev, bbox, graph_w, height_cells, eye),
                      graph_w, height_cells)
    if m is None:
        return None
    return _ShiftedLayer(*m.dots(layer.dots, layer.color))


def _render_terrain(win, block, pan_offset, mouse_pos, marks, lang,
                    route_layer, show_labels=True, sun=False, clouds=False,
                    source=None, moving=False, show_crosshairs=True,
                    rotation_labels=None, reserved=None):
    """(map lines, readout, hover, loading, err) for the hillshaded view.

    The terrain register at every zoom.  There is one geometry now —
    the orthographic camera `_globe.geometry` inverts, whose disk at a
    close zoom is thousands of rows across and whose window is a small
    patch of it — so a zoom out of a valley and on past the hand-off
    changes the scale of the picture and never its projection.  What
    the footprint still decides is where the ground comes from: the
    terrarium tiles and the vector polygons while they can be asked,
    the planet's own baked texture beyond them.

    Terrain's readout is its own probe — the elevation under the pointer
    — and it carries no hover slot: the braille here is geography rather
    than a network of named things, and "coastline" under the cursor
    would tell a reader less than the metres already there.
    """
    bbox, graph_w, height_cells = win.bbox, win.graph_w, win.height_cells
    view, loading, err = _load_register(_get_terrain, win, block, source,
                                        _TERRAIN_LOAD)
    elev, coast, rivers = view.elev, view.coast, view.rivers
    borders, shore = view.borders, view.shore
    # close in, the street map's lines and names ride over the ground
    # (style.ROADS_BAND); they are asked for alongside the ground, and
    # a frame draws whichever of the two has landed
    roads = _roads(win)
    streets = slabels = None
    if roads and (not moving or source is not None or elev is not None):
        # In passing the ground goes first.  The moving builds share
        # one slot and the newest request takes it
        # (loaders._motion_build), so a frame that asked for both
        # would hand it to the streets every time and the ground would
        # never be built again.  The streets are asked for once the
        # ground under them is in hand; at rest the two go to the
        # network side by side.
        streets, slabels = _street_lines(win, block, lang, reserved, source)
    terrain = None
    if source is not None:
        (_obbox, _ogw, _ohc, terrain, coast, rivers, elev, borders,
         shore) = source[:9]
    elif elev is not None:
        obbox, ogw, ohc = win.frame[:3]
        terrain = _terrain_buffer(view, obbox, ogw, ohc, win.wide,
                                  **_eyed(win.frame.eye))
        _last_terrain[0] = (tuple(obbox), ogw, ohc, terrain, coast, rivers,
                            elev, borders, shore, streets, slabels,
                            win.frame.eye)
    exact = None
    if win.cropping and (terrain is not None or streets is not None):
        # The window out of the margin.  At the built view's own centre
        # that is the sub-cells it already holds at the planned offset,
        # and nothing more is needed: an orthographic view about the
        # same centre with more cells around the same middle samples
        # the very same plane points.  Panned off that centre it is
        # the same ground somewhere other than the offset, because the
        # built view has turned with the meridians — so a frame at rest
        # gathers the samples the window would have taken, and a frame
        # in motion takes the slice and is briefly out of register.
        exact = _exact_crop(win.frame, bbox, graph_w, height_cells, win.at,
                            moving, win.eye)
    if terrain is not None and win.cropping:
        if exact is not None:
            terrain = exact.grid(terrain, BG_PRIMARY)
            elev = exact.grid(elev, None)
            if shore is not None:
                # the shore is cut again rather than carried: the flat
                # rule, that the coastline is the boundary of the fill,
                # holds for the window's fill as it did for the built
                # view's (maps.loaders.shore_bits)
                coast = edge_dots(exact.bits(shore, SHORE_LAND),
                                  exact.bits(shore, SHORE_WATER),
                                  graph_w, height_cells)
            else:
                coast = exact.dots(coast)
            rivers = exact.layer(rivers)
            borders = exact.layer(borders)
        else:
            dx0, dy0 = win.at
            terrain = _overscan.crop_grid(terrain, dx0, dy0 * 2, graph_w,
                                          height_cells * 2)
            elev = _overscan.crop_grid(elev, dx0, dy0 * 2, graph_w,
                                       height_cells * 2)
            coast = _overscan.crop_grid(coast, dx0, dy0, graph_w,
                                        height_cells)
            rivers = _overscan.crop_layer(rivers, dx0, dy0, graph_w,
                                          height_cells)
            borders = _overscan.crop_layer(borders, dx0, dy0, graph_w,
                                           height_cells)
    if streets is not None and win.cropping:
        # The street map's own crop, the same cut as the ground's,
        # whether or not that ground has landed yet: the lines are
        # built for the frame too, and drawn over a stand-in they
        # would otherwise sit a margin off the window.  Names moved by
        # where their ground now is, the hover index read through the
        # map.
        hover = getattr(streets, "hover", None)
        if exact is not None:
            slabels, moved = exact.overlays(slabels or {})
            ink_source = exact.ink_source(streets.dots)
            streets = exact.layer(streets)
            if hover is not None:
                streets.hover = _overscan.ResampledHover(
                    hover, exact, moved, ink_source, streets.dots)
        else:
            dx0, dy0 = win.at
            slabels = _overscan.crop_overlays(slabels or {}, dx0, dy0,
                                              graph_w, height_cells)
            streets = _overscan.crop_layer(
                streets, dx0, dy0, graph_w, height_cells,
                hover=(_overscan.CroppedHover(hover, dx0, dy0, graph_w,
                                              height_cells, slabels)
                       if hover is not None else None))
    if terrain is None and loading:
        prev = _last_terrain[0]
        stand_in = _terrain_stand_in(prev, bbox, graph_w, height_cells,
                                     win.wide, win.eye)
        if stand_in is not None:
            terrain, coast, rivers, borders = stand_in
            if roads and streets is None and prev is not None:
                # the lines go with the ground they were drawn on; the
                # names stay behind, as the street register's do
                reach = _reach(prev, bbox, graph_w, height_cells, win.eye)
                streets = (_trim(_stand_in_layer(
                    prev, prev[9] if len(prev) > 9 else None, bbox, graph_w,
                    height_cells, win.eye), reach) if reach else None)
                slabels = None
    # One list, one placement, at every zoom: the vendored gazetteer
    # through the window's own camera (`maps.places`).  It used to be
    # the flat basemap's rectangle of candidates below the hand-off and
    # the planet's walk of the world above it, which meant the set, the
    # count and even the language changed as a reader zoomed past a
    # line nothing else moved at.  Placing it costs a walk of a
    # population-sorted list that stops when the screen is full, so
    # there is nothing left to build for the overscan and crop out of:
    # the names are cut for the window, and a stand-in keeps them at
    # every zoom rather than only past the tiles.
    cities = {}
    if show_labels and slabels is None:
        # with the street map's names on the ground the gazetteer's
        # stand down, as they do in the street register past
        # style.GAZETTEER_BAND: the tiles name the towns and the roads
        cities = _places.terrain_overlays(
            win.camera(), style.band_for(style.z_eff(bbox, height_cells)),
            lang, rotation=rotation_labels)
    if terrain is None:
        terrain = [[BG_PRIMARY] * graph_w for _ in range(height_cells * 2)]
    sky = style.sky_weight(win.zoom) if (sun or clouds) else 0.0
    if sky > 0.0:
        # the ground as it is: same sun, same clouds, same city lights,
        # shaded through the same functions at every zoom, because
        # there is only one geometry left to shade.  The stand-in is
        # shaded where it now is, not where it was drawn.  Zoomed in
        # past the sky's fade there is no sky to shade it with.
        lat0, lon0, zoom = win.lat0, win.lon0, win.zoom
        atmo = glow_lls = None
        if not win.wide:
            lls = win.camera().geometry(graph_w, height_cells * 2)[0]
        elif view.lls is not None and source is None and not win.cropping:
            lls, atmo, glow_lls = view.lls, view.atmo, view.glow
        else:
            # a stand-in sits on a sphere of its own: the scaled ring
            # is the ring at the new radius, so the glow it gates is
            # worked out for the disk as it is this frame
            lls, _zs, atmo, glow_lls = _sphere(zoom, graph_w, height_cells,
                                               lat0, lon0)
        terrain = _shade_now(
            terrain, lls, sun,
            (_get_clouds(zoom, height_cells, block) if clouds else None),
            globe_now.city_lights_globe(lat0, lon0, zoom, graph_w,
                                        height_cells * 2) if sun else {},
            glow=(atmo, glow_lls) if glow_lls is not None else None,
            weight=sky)
    if not show_labels:
        coast = rivers = borders = streets = None
        slabels = None

    # the pointer over a road or a name answers as it does on the
    # street map; over bare ground the elevation answers below
    hover, _hot, _hot_glyphs = _hover_at(streets, mouse_pos, pan_offset, lang)
    overlays = _ground_inks(slabels) if slabels else {}
    overlays.update(cities)

    dx, dy = pan_offset
    if dx or dy:
        terrain = shift_grid(terrain, dx, dy * 2, None)
        if coast is not None:
            coast = shift_grid(coast, dx, dy, 0)
        rivers = _shift_layer(rivers, dx, dy)
        borders = _shift_layer(borders, dx, dy)
        streets = _shift_layer(streets, dx, dy)
        route_layer = _shift_layer(route_layer, dx, dy)
    overlays = _place_marks(overlays, marks, dx, dy, graph_w, height_cells,
                            False, show_crosshairs)
    readout = _elev_readout(elev, mouse_pos, dx, dy, graph_w, height_cells,
                            lang, centre=not (sky > 0.0 or win.wide))

    # rivers under the streets under the route, which is the order the
    # strokes list means: a route along a river valley owns the cells
    # it shares, and a road crossing a river owns the crossing.
    strokes = [s for s in (rivers, streets, route_layer) if s is not None] or None
    lines = compose_terrain(None, terrain, overlays, graph_w,
                            height_cells, coast=coast, strokes=strokes,
                            borders=borders)
    return lines, readout, hover, loading, err


# The least of a window's width the last view is worth drawing in, over
# the planet: scaled down past this it is noise, and hides good ground.
_LEAST_REACH = 1 / 8
# Texels of the planet a window has to be tall before it opens on them.
_PLANET_TEXELS = 2


def _reach(prev, bbox, graph_w, height_cells, eye=None):
    """The cells the last view is worth drawing in over the planet
    (`_cells_of`), or None.

    It is worth it only while it knows more.  One that was itself drawn
    from the texture, on a flight's way down off the planet, does not;
    nor does one shrunk to a patch on the way up.
    """
    if prev is None:
        return None
    if (tuple(prev[1:3]) == (graph_w, height_cells)
            and not _globe.local_tiles((prev[0][1] + prev[0][3]) / 2.0,
                                       prev[0][3] - prev[0][1],
                                       graph_w, height_cells)):
        return None
    pbbox = prev[0]
    if pbbox[2] - pbbox[0] < _LEAST_REACH * (bbox[2] - bbox[0]):
        return None
    cells = _cells_of(prev, bbox, graph_w, height_cells, eye)
    if cells[0] >= cells[1] or cells[2] >= cells[3]:
        return None
    return cells


def _planet_under(prev, register, bbox, graph_w, height_cells, eye):
    """(the planet's texture, the window's camera, the cells the last
    view fills over it) where that view leaves some of the window bare,
    or None where it does not or no texture is baked yet."""
    cells = _reach(prev, bbox, graph_w, height_cells, eye)
    if cells == (0, graph_w, 0, height_cells):
        return None
    tex = globe_texture.finest(register)
    if tex is None:
        return None
    # a map opening closer in than this has nothing to see but which
    # side of a shore one texel is on, and that may well be wrong
    if prev is None and bbox[3] - bbox[1] < _PLANET_TEXELS * 180.0 / tex.mask_h:
        return None
    return (tex, _globe.Camera.for_bbox(bbox, graph_w, height_cells, eye),
            cells)


def _trim(layer, cells):
    """`layer` with nothing outside `cells`: a line is carried by the
    dot and the ground by the cell, so it can run a cell past it."""
    if layer is None:
        return None
    dots = [[0] * len(row) for row in layer.dots]
    _lay_over(dots, layer.dots, cells)
    return _ShiftedLayer(dots, layer.color, layer.ribbon)


def _lay_over(under, over, cells, deep=1):
    """`over`'s rows written into `under`'s inside `cells`, in place.
    `deep` is how many rows of the grid a cell has."""
    left, right, top, bottom = cells
    for y in range(top * deep, bottom * deep):
        under[y][left:right] = over[y][left:right]


def _terrain_stand_in(prev, bbox, graph_w, height_cells, wide, eye=None):
    """(fill, coast, rivers, borders) to draw while a view is on its way,
    or None: the last view carried into the window (`_carry_terrain`),
    and the planet drawn under it wherever it does not reach."""
    planet = (None if wide else
              _planet_under(prev, "terrain", bbox, graph_w, height_cells, eye))
    carried = (_carry_terrain(prev, bbox, graph_w, height_cells, wide, eye)
               if prev is not None and (planet is None or planet[2]) else None)
    if planet is None:
        return carried
    tex, cam, cells = planet
    fill, coast = _underlay.draw(tex, cam)
    rivers = None
    if carried is not None:
        _lay_over(fill, carried[0], cells, 2)
        if carried[1] is not None:
            _lay_over(coast, carried[1], cells)
        rivers = _trim(carried[2], cells)
    # the borders are the camera's own all the way across: the last
    # view's were stroked for its own zoom, and scaled they would be
    # thicker inside it than out
    return fill, coast, rivers, cam.border_layer(BORDER_STROKE)


def _carry_terrain(prev, bbox, graph_w, height_cells, wide, eye=None):
    """The last terrain view carried into this window, or None.

    Which carriage the footprint decides.  A window the size of a
    valley is the one before it translated and scaled to well under a
    dot, so a pan or a zoom borrows the picture whole through the axis
    maps the flat views have always used.  A window the size of a
    planet has a limb in it, and no scaling of a disk is honest about
    a centre that has moved: there the stand-in answers a zoom and
    nothing else, which is exactly what it always did.  A zoom about
    the centre is a uniform scaling under this projection at *any*
    zoom, so the two paths agree about the one motion they share.
    """
    if not wide:
        return _reproject_terrain(prev, bbox, graph_w, height_cells, eye)
    # A resized terminal gets no stand-in: the disk's radius is set by
    # the window's own cells, so rescaling one grid into another of a
    # different shape would not be the planet it was.  An overscan is
    # not that — it is this window's own camera with a margin round it,
    # and a zoom out of the last close view is cut from exactly that.
    if not _usable_landing(prev, graph_w, height_cells):
        return None
    if _disk_centre(prev[0]) != _disk_centre(bbox) and _limb_in(prev):
        return None
    m = _reprojection(prev, bbox, graph_w, height_cells)
    if m is None:
        return None
    (_pbbox, _pgw, _phc, pfill, pcoast, privers, _pelev, pborders,
     _pshore) = prev[:9]
    coast = m.dots(pcoast)[0] if pcoast is not None else None
    borders = (_ShiftedLayer(*m.dots(pborders.dots, pborders.color))
               if pborders is not None else None)
    return m.fills(pfill, BG_PRIMARY), coast, None, borders


def _ink_dusk(lls, sun, graph_w, height_cells):
    """The street register's per-cell ink dimming, or None by day.

    The street map's strokes are its geography, and a coastline drawn
    at noon brightness across a darkened sea reads as a wire.  The
    inks fade by the fills' own night factor (see globe_now.ink_dusk).
    """
    if not sun or lls is None:
        return None
    return globe_now.ink_dusk(lls, globe_now.subsolar(),
                               globe_now.NIGHT_STREET, graph_w,
                               height_cells)


def _shade_now(buf, lls, sun, canvas, lights, glow=None, night=None,
               weight=1.0):
    """A copy of `buf` shaded into the present moment.

    The cached buffer stays pristine — daylight moves with the clock,
    so the moment is applied per repaint, never memoised.  `glow` is
    the globe's (atmo, limb lls) pair: the rim glow is scattered
    sunlight, so the terminator gates it too.  `night` is the caller's
    own night floor, where the default would leave nothing to see.
    `weight` is how much of the sky this view shows (style.sky_weight):
    below 1 the shaded picture is blended back toward the ground as it
    is, so a zoom through the fade dims and clears by degrees.
    """
    if weight <= 0.0:
        return buf
    pristine = buf
    buf = [row[:] for row in buf]
    sub = globe_now.subsolar() if sun else None
    day = globe_now.daylight(lls, sub) if sun else None
    cloud = globe_now.clouds(lls, canvas) if canvas is not None else None
    globe_now.apply(buf, day, cloud, lights if sun else {}, night)
    if sun and glow is not None:
        atmo, glow_lls = glow
        _globe.gate_glow(buf, atmo, globe_now.daylight(glow_lls, sub),
                         BG_PRIMARY)
    if weight < 1.0:
        w = weight
        for prow, row in zip(pristine, buf):
            for x, (p, c) in enumerate(zip(prow, row)):
                if c is not p and p is not None and c is not None:
                    row[x] = (int(p[0] + (c[0] - p[0]) * w),
                              int(p[1] + (c[1] - p[1]) * w),
                              int(p[2] + (c[2] - p[2]) * w))
    return buf


def _fade_dusk(dusk, weight):
    """The ink dimming faded with the sky: at weight 1 as it is, at 0
    none, between them each factor drawn toward 1."""
    if dusk is None or weight >= 1.0:
        return dusk
    return [[None if f is None else tuple(1.0 + (n - 1.0) * weight for n in f)
             for f in row] for row in dusk]


def _hover_at(layer, mouse_pos, pan_offset, lang):
    """(readout, lit ink cells, lit glyph cells), or ("", None, None).

    Nothing is resolved mid-drag: the index is built for the view as it
    was fetched, and during a pan preview what is on screen is that view
    shifted.  A pointer over a shifted map would be answered about the
    cell it used to be over, which is worse than not answering.
    """
    index = getattr(layer, "hover", None)
    if index is None or mouse_pos is None or pan_offset[0] or pan_offset[1]:
        return "", None, None
    # the same frame the elevation probe reads: terminal columns and rows
    # count from 1, and one header row sits above the map
    hit = index.at(mouse_pos[0] - 1, mouse_pos[1] - 2)
    if hit is None:
        return "", None, None
    text = _hover.readout(hit, lang)
    return ((f" · {text}" if text else ""),
            set(hit.cells) or None, set(hit.glyphs) or None)


def _render_street(win, block, pan_offset, mouse_pos, marks, lang,
                   route_layer, show_labels=True, sun=False, clouds=False,
                   source=None, reserved=None, moving=False, show_crosshairs=True,
                   rotation_labels=None):
    """(map lines, readout, hover, loading, err) for the vector view.

    The street register at every zoom.  There is one geometry now — the
    orthographic camera `_globe.geometry` inverts, whose disk at a close
    zoom is thousands of rows across and whose window is a small patch
    of it — so a zoom out of a street and on past the old hand-off
    changes the scale of the picture and never its projection.  What
    the footprint still decides is where the ground comes from: the
    vector tiles while they can be asked, the planet's own baked
    texture beyond them, where the register is two quiet fills and a
    coastline (`_street_planet`).
    """
    bbox, graph_w, height_cells = win.bbox, win.graph_w, win.height_cells
    obbox, ogw, ohc = win.frame[:3]
    if reserved is None:
        # the cells the page must route its labels around, in the built
        # view's own coordinates: the caller passes them for an overscan,
        # where the window's marks are not where the built view's are
        centre = (ogw // 2, ohc // 2)
        reserved = (marks.marker, centre) if marks.marker else (centre,)
        if not show_crosshairs:
            reserved = ()
    loader = functools.partial(_get_street, lang=lang, reserved=reserved,
                               **_kept(_names_in_hand("street")))
    view, loading, err = _load_register(loader, win, block, source,
                                        _STREET_LOAD)
    fills, layer, labels = view if source is None else source[3:6]

    palette = style.palette()
    ground = palette.get("ground")
    if fills is not None and source is None:
        _last_street[0] = (tuple(obbox), ogw, ohc, fills, layer, labels,
                           win.frame.eye)
    if fills is not None and win.cropping:
        # The window out of the margin.  At the built view's own centre
        # that is the sub-cells it already holds at the planned offset;
        # panned off it the built view has turned with the meridians,
        # so a frame at rest gathers the samples the window would have
        # taken and a frame in motion takes the slice.  Two crops of
        # one plane (the frame's eye) are a translation, and slice.
        exact = _exact_crop(win.frame, bbox, graph_w, height_cells, win.at,
                            moving, win.eye)
        hover = getattr(layer, "hover", None)
        if exact is not None:
            # the same names, moved by where their own ground now is
            # rather than by the crop's offset, and the index read
            # through the map the window was actually drawn by
            labels, moved = exact.overlays(labels)
            source = exact.ink_source(layer.dots)
            layer = exact.layer(layer)
            if hover is not None:
                layer.hover = _overscan.ResampledHover(
                    hover, exact, moved, source, layer.dots)
            fills = exact.grid(fills, ground)
        else:
            # labels come across as whole runs or not at all — half a
            # name straddling an edge is a different word — and the
            # hover index is read through the offset rather than
            # rebuilt for every crop.
            dx0, dy0 = win.at
            labels = _overscan.crop_overlays(labels, dx0, dy0, graph_w,
                                             height_cells)
            layer = _overscan.crop_layer(
                layer, dx0, dy0, graph_w, height_cells,
                hover=(_overscan.CroppedHover(hover, dx0, dy0, graph_w,
                                              height_cells, labels)
                       if hover is not None else None))
            fills = _overscan.crop_grid(fills, dx0, dy0 * 2, graph_w,
                                        height_cells * 2)
    if fills is None:
        stand_in = (_street_stand_in(_last_street[0], bbox, graph_w,
                                     height_cells, win.wide, ground, win.eye)
                    if loading else None)
        if stand_in is not None:
            fills, layer = stand_in
        else:
            fills = [[ground] * graph_w for _ in range(height_cells * 2)]
            layer = _ShiftedLayer(
                [[0] * graph_w for _ in range(height_cells)],
                [[None] * graph_w for _ in range(height_cells)])
        # The view's own names stay behind with it, but the gazetteer's
        # can be placed for any window, as terrain's are.
        labels = (_places.street_overlays(
            win.camera(), style.band_for(style.z_eff(bbox, height_cells)),
            palette, lang) if stand_in is not None and show_labels else {})
    dusk = None
    sky = style.sky_weight(win.zoom) if (sun or clouds) else 0.0
    if sky > 0.0:
        # the sky over the streets: the fills darken and cloud over,
        # the strokes dim with them and the glyphs stay ink.  No city
        # lights — they are terrain's, a picture of where the ground is
        # built up, and this map already draws the city itself.
        # Nothing burns back through the dark here, so the fills keep a
        # higher floor to stay a map at night (globe_now.NIGHT_STREET).
        # The geography under each sub-pixel is the camera's at every
        # zoom, so the terminator bends with the ground it crosses, and
        # past the tiles the rim glow is gated by the sun at the limb.
        lat0, lon0, zoom = win.lat0, win.lon0, win.zoom
        atmo = glow_lls = None
        if win.wide:
            lls, _zs, atmo, glow_lls = _sphere(zoom, graph_w, height_cells,
                                               lat0, lon0)
        else:
            lls = win.camera().geometry(graph_w, height_cells * 2)[0]
        fills = _shade_now(
            fills, lls, sun,
            (_get_clouds(zoom, height_cells, block) if clouds else None),
            {}, glow=(atmo, glow_lls) if glow_lls is not None else None,
            night=globe_now.NIGHT_STREET, weight=sky)
        dusk = _fade_dusk(_ink_dusk(lls, sun, graph_w, height_cells), sky)

    hover, hot, hot_glyphs = _hover_at(layer, mouse_pos, pan_offset, lang)

    if show_labels and rotation_labels is not None and win.wide:
        labels = _places.street_overlays(
            _globe.Camera.for_bbox(bbox, graph_w, height_cells),
            style.band_for(style.z_eff(bbox, height_cells)), palette, lang,
            rotation=rotation_labels)
    overlays = dict(labels) if show_labels else {}
    dx, dy = pan_offset
    if dx or dy:
        layer = _ShiftedLayer(
            shift_grid(layer.dots, dx, dy, 0),
            shift_grid(layer.color, dx, dy, None),
            {(c + dx, r + dy) for c, r in layer.ribbon})
        fills = shift_grid(fills, dx, dy * 2, None)
        if dusk is not None:
            dusk = shift_grid(dusk, dx, dy, None)
        route_layer = _shift_layer(route_layer, dx, dy)
    overlays = _place_marks(overlays, marks, dx, dy, graph_w, height_cells,
                            True, show_crosshairs)

    strokes = [route_layer] if route_layer is not None else None
    lines = compose_map(fills, layer, overlays, graph_w, height_cells,
                        strokes=strokes, hot=hot, hot_glyphs=hot_glyphs,
                        ink_dusk=dusk)
    return lines, "", hover, loading, err


def _street_stand_in(prev, bbox, graph_w, height_cells, wide, ground,
                     eye=None):
    """(fills, layer) to draw while a street view is on its way, or None:
    `_terrain_stand_in`'s twin, over the planet in the street map's own
    water, ground and coast ink."""
    planet = (None if wide else
              _planet_under(prev, "street", bbox, graph_w, height_cells, eye))
    carried = (_carry_street(prev, bbox, graph_w, height_cells, wide, ground,
                             eye)
               if prev is not None and (planet is None or planet[2]) else None)
    if planet is None:
        return carried
    tex, cam, cells = planet
    palette = style.palette()
    fills, dots = _underlay.draw(tex, cam, (palette.get("water"), ground))
    ink = palette.get("coast", style._PALETTE_16_DEFAULT)
    color = [[ink] * graph_w for _ in range(height_cells)]
    if carried is not None:
        _lay_over(fills, carried[0], cells, 2)
        _lay_over(dots, carried[1].dots, cells)
        _lay_over(color, carried[1].color, cells)
    return fills, _ShiftedLayer(dots, color)


def _carry_street(prev, bbox, graph_w, height_cells, wide, ground, eye=None):
    """The last street view carried into this window, or None.

    `_carry_terrain`'s twin, and the same rule decides which
    carriage.  A window the size of a town is the one before it
    translated and scaled to well under a dot, so a pan or a zoom
    borrows the picture whole through the axis maps the flat views have
    always used.  A window the size of a planet has a limb in it, and
    no scaling of a disk is honest about a centre that has moved: there
    the stand-in answers a zoom and nothing else.  A zoom about the
    centre is a uniform scaling under this projection at *any* zoom, so
    the two paths agree about the one motion they share.

    Labels and hover stay behind either way — they belong to the old
    view, and a name under the wrong street is worse than no name.
    """
    if not wide:
        return _reproject_street(prev, bbox, graph_w, height_cells, ground,
                                 eye)
    # A resized terminal gets no stand-in: the disk's radius is set by
    # the window's own cells, so rescaling one grid into another of a
    # different shape would not be the planet it was.
    if not _usable_landing(prev, graph_w, height_cells):
        return None
    if _disk_centre(prev[0]) != _disk_centre(bbox) and _limb_in(prev):
        return None
    m = _reprojection(prev, bbox, graph_w, height_cells)
    if m is None:
        return None
    player = prev[4]
    dots, color = m.dots(player.dots, player.color)
    return m.fills(prev[3], ground), _ShiftedLayer(dots, color)


def _shift_layer(layer, dx, dy):
    """A braille layer moved with the drag preview, or None."""
    if layer is None:
        return None
    return _ShiftedLayer(shift_grid(layer.dots, dx, dy, 0),
                         shift_grid(layer.color, dx, dy, None),
                         {(c + dx, r + dy) for c, r in layer.ribbon})


def _marker_cell(bbox, graph_w, height_cells, m_lat, m_lon):
    """The home marker's cell, or None when it is off view."""
    minlon, minlat, maxlon, maxlat = bbox
    # a bbox across the antimeridian runs past 180; so does the mark
    mid = (minlon + maxlon) / 2
    m_lon = mid + angle_delta(mid, m_lon)
    mcol = int((m_lon - minlon) / (maxlon - minlon) * graph_w)
    mrow = int((maxlat - m_lat) / (maxlat - minlat) * height_cells)
    if 0 <= mcol < graph_w and 0 <= mrow < height_cells:
        return mcol, mrow
    return None


def _marker_ink(ink, street):
    """Street mode's motorway takes ANSI 3, leaving bright yellow as the
    only yellow for the marker; terrain mode's inks are unchanged."""
    if street and color_mode() in ("16", "none"):
        return style.MARKER_16
    return ink


def _mark(glyph, ink, street):
    """A marker/crosshair/destination overlay tuple.  Street mode draws
    them bold: bold silver reads as bright white almost everywhere, so
    the user stays the brightest mark on screen even in a degraded
    palette."""
    if street:
        return (glyph, _marker_ink(ink, True), True)
    return (glyph, ink)


def _crosshair(overlays, cell, dx, dy, graph_w, height_cells, street):
    """Add the centre crosshair unless the marker already sits there."""
    centre = (graph_w // 2, height_cells // 2)
    at = (cell[0] + dx, cell[1] + dy) if cell else None
    if at != centre:
        overlays[centre] = _mark("+", CROSSHAIR, street)
    return overlays


def _place_marks(overlays, marks, dx, dy, graph_w, height_cells, street,
                 show_crosshairs=True):
    """The user's marks over a view's own overlays: home, the route's
    origin and destination, all carried along with the drag preview,
    and the centre crosshair on top of everything."""
    if show_crosshairs and marks.marker is not None:
        overlays[marks.marker] = _mark("+", MARKER, street)
    if marks.origin is not None:
        overlays[marks.origin] = _mark("○", MARKER, street)
    if marks.dest is not None:
        overlays[marks.dest] = _mark("●", MARKER, street)
    if dx or dy:
        overlays = {(c + dx, r + dy): v for (c, r), v in overlays.items()
                    if 0 <= c + dx < graph_w and 0 <= r + dy < height_cells}
    if show_crosshairs:
        overlays = _crosshair(overlays, marks.marker, dx, dy, graph_w, height_cells,
                              street)
    return overlays


def _elev_readout(elev, mouse_pos, dx, dy, graph_w, height_cells, lang,
                  centre=True):
    """The elevation under the pointer, or at the view centre — or ""
    when the view has no elevation yet.  `centre` off keeps the pointer
    probe but drops the standing centre one: pointing is a question,
    but a view wide enough to be a globe isn't asking about one spot."""
    if elev is None:
        return ""
    probe = None
    if mouse_pos is not None:
        # the same frame the hover index reads: terminal columns and rows
        # count from 1, and one header row sits above the map
        pcol, prow = mouse_pos[0] - 1 - dx, mouse_pos[1] - 2 - dy
        if 0 <= pcol < graph_w and 0 <= prow < height_cells:
            probe = elev[prow * 2][pcol]
    if probe is None:
        if not centre:
            return ""
        probe = elev[height_cells][graph_w // 2]  # centre sub-pixel row
    if probe is None:
        return ""
    return f" · {style.fmt_elev(probe, lang)}"


def prefetch_view(lat, lon, zoom, view, graph_w, height_cells, lang,
                  marker=None, eye=None):
    """Start loading the view a motion is heading for, off the frame's thread.

    The motion gate keeps every other fetch off the network while the
    camera moves, and rightly: those views are passed through.  The
    destination is not — it is the one the reader asked for, and it is
    known before they get there: a flight's from the descent, a
    flick's from the release.  Asked for early it has a second or so
    to land, so the motion often ends on the real map rather than on a
    stand-in waiting to be replaced.  The keys are composed exactly as
    the renderer will compose them, or the work would warm a view
    nobody asks for.  While it runs, no window the view is merely
    passing over is built (maps.loaders.fetch_destination).
    """
    def work():
        try:
            bbox = bbox_for(lat, lon, zoom, graph_w, height_cells)
            if wide_source(lat, zoom, graph_w, height_cells):
                _get_globe(lat, lon, zoom, graph_w, height_cells, True,
                           street=(view == "street"))
                return
            # the overscan *around* the resting centre, not ahead of it:
            # the motion ends here, so the margin the reader will pan
            # into next is as likely to be one way as the other — and
            # for terrain that is the only overscan there is, because a
            # margin off centre would not be an exact crop
            frame, _at = _overscan.plan(bbox, graph_w, height_cells, eye=eye)
            if not _margin_is_local(frame):
                frame = _overscan.window_frame(bbox, graph_w,
                                               height_cells, eye)
            hint = _overscan.window_hint(frame, graph_w, height_cells)
            m_lat, m_lon = marker if marker else (lat, lon)
            if view == "street":
                _get_street(frame.bbox, frame.gw, frame.hc, True, lang,
                            _street_reserved(frame, m_lat, m_lon), hint,
                            **_eyed(eye), **_kept(_names_in_hand("street")))
            else:
                _get_terrain(frame.bbox, frame.gw, frame.hc, True, hint,
                             **_eyed(eye))
                if _roads(_Window.of(bbox, graph_w, height_cells, frame, _at,
                                     eye)):
                    _get_street(frame.bbox, frame.gw, frame.hc, True, lang,
                                _street_reserved(frame, m_lat, m_lon), hint,
                                **_eyed(eye),
                                **_kept(_names_in_hand("terrain")))
        except Exception as exc:
            log_failure("maps/prefetch", "destination", exc,
                        fallback="the view loads on arrival")

    fetch_destination(work)


def _street_reserved(frame, m_lat, m_lon):
    """The cells a street build must route its labels around, in the
    built view's own coordinates: the reader's marker and the middle of
    the view.  Both follow from the frame alone, so every window cropped
    out of one built view asks for it under the same key.  The marker
    is placed by whichever projection the build draws with, as the mark
    itself is (`render_map`): past the bound the box would reserve a
    cell rows from where the mark is drawn."""
    centre = (frame.gw // 2, frame.hc // 2)
    cam = _globe.Camera.for_bbox(frame.bbox, frame.gw, frame.hc, frame.eye)
    if cam.affine:
        cell = _marker_cell(frame.bbox, frame.gw, frame.hc, m_lat, m_lon)
    else:
        cell = cam.screen_cell(m_lon, m_lat)
    return (cell, centre) if cell else (centre,)


def render_map(lat, lon, location_name, zoom, marker=None, runtime=None,
               block=True, pan_offset=(0, 0), mouse_pos=None,
               view="terrain", search=None, route=None, dest=None,
               origin=None, directions=None,
               note="", show_labels=True, show_text=True, sun=False,
               clouds=False, motion=(0, 0), moving=False, rotation_labels=None,
               eye=None, **_):
    lang = runtime.lang if runtime else "en"
    if not show_text and mouse_pos is not None:
        # The painters use coordinates with one header row above the map.
        mouse_pos = (mouse_pos[0], mouse_pos[1] + 1)
    cols, rows = get_terminal_size()
    graph_w, height_cells = map_cells((cols, rows), show_text=show_text)

    bbox = bbox_for(lat, lon, zoom, graph_w, height_cells)
    m_lat, m_lon = marker if marker else (lat, lon)
    globe = wide_source(lat, zoom, graph_w, height_cells)
    if globe:
        eye = None   # the planet is looked at straight on, and turns
    # the sky as this view shows it: a toggle left on past the fade is
    # on, and paints nothing, and nothing here speaks of it
    sky = style.sky_weight(zoom) > 0.0
    sun, clouds = sun and sky, clouds and sky
    # A mark is placed by whichever projection the ground under it was
    # drawn by.  Both registers are on the camera at every zoom, so it
    # is the camera's forward projection — except where the box
    # rasteriser is still the picture, and there the two are a
    # twentieth of a dot apart and the flat placement is the one the
    # caches were built with.
    wcam = _globe.Camera.for_bbox(bbox, graph_w, height_cells, eye)
    affine = wcam.affine
    if not affine:
        # markers live on a sphere: project them orthographically, and
        # let the far hemisphere hide what it hides
        def _cell_for(m):
            return wcam.screen_cell(m[1], m[0])
    else:
        def _cell_for(m):
            return _marker_cell(bbox, graph_w, height_cells, m[0], m[1])
    marks = _Marks(_cell_for((m_lat, m_lon)),
                   _cell_for(dest) if dest is not None else None,
                   _cell_for(origin) if origin is not None else None)
    paint = _render_street if view == "street" else _render_terrain
    if globe:
        # past the tiles: the same camera in either register, filled
        # from the planet's own texture.  No overscan — the window is
        # the view
        win = _Window.of(bbox, graph_w, height_cells)
        route_layer = source = None
        extra = {}
    else:
        # what landed between frames first, because it decides whether
        # this window is a crop of a view already built or the start of
        # another one (_flat_frame)
        _take_landing(view, graph_w, height_cells)
        # The margin goes ahead of the motion only where every slice
        # of it is still the window's own picture — where the box is
        # the picture, and past that while a window at the margin's
        # far side is under a quarter of a dot out of register, which
        # is the default street view on a wide terminal.  Beyond that a
        # view is a patch of the sphere that has turned against the
        # window, and only a margin about the window's own centre
        # crops exactly; a window off it resamples when it comes to
        # rest.
        # A window on a plane hung from an eye is a crop of it wherever
        # it sits, so under an eye the margin goes ahead in either
        # register.
        cap = _globe.cap(zoom, graph_w, height_cells)
        ahead = eye is not None or (view == "street" and (
            affine or _globe.crop_dots(
                lat, cap, graph_w, height_cells,
                *_overscan.padding(graph_w, height_cells)) < _SLICE_DOTS))
        frame, at, source = _flat_frame(
            view, bbox, graph_w, height_cells, block,
            motion if ahead else (0, 0), cap=cap, eye=eye)
        win = _Window.of(bbox, graph_w, height_cells, frame, at, eye)
        # the route is drawn into the built view and cropped with it: a
        # pan inside the margin is a new window every frame and the same
        # built view, and redrawing the whole line thirty times a second
        # for a picture that has not changed is work for nothing
        project = None
        if route is not None:
            fcam = _globe.Camera.for_bbox(frame.bbox, frame.gw, frame.hc,
                                          frame.eye)
            if not fcam.affine:
                def project(lon, lat, _cam=fcam, _dw=frame.gw * 2,
                            _dh=frame.hc * 4):
                    return _cam.project(lon, lat, _dw, _dh)
        route_layer = _get_route_layer(route, frame.bbox, frame.gw, frame.hc,
                                       project)
        if route_layer is not None and win.cropping:
            route_layer = _overscan.crop_layer(
                route_layer, at[0], at[1], graph_w, height_cells)
        # the cells the street build routes its names around, for
        # either register: terrain carries the street map's names too,
        # close in (style.ROADS_BAND)
        extra = {"reserved": _street_reserved(frame, m_lat, m_lon) if show_text else ()}
    map_lines, readout, hover, loading, err = paint(
        win, block, pan_offset, mouse_pos, marks, lang, route_layer,
        show_labels=show_labels, sun=sun, clouds=clouds, source=source,
        moving=moving, show_crosshairs=show_text,
        rotation_labels=rotation_labels if globe else None, **extra)

    # A note is a reply to something you asked for and outranks
    # everything; hover is what you are pointing at *now*, so it beats
    # the standing route summary, which beats the view's own probe.
    if note:
        readout = f" · {note}"
    elif hover:
        readout = hover
    elif route is not None:
        readout = f" · {ui.route_summary(route, lang)}"
    elif sun and not readout:
        # with daylight on the fact of interest is the sun, not the
        # centre pixel: name what it stands over, from the same offline
        # gazetteer that names a panned view
        s_lat, s_lon = globe_now.subsolar()
        under = panned_place(s_lat, s_lon, lang)
        readout = f" · {ms('sun_over', lang, place=under)}"

    panned = abs(lat - m_lat) > 1e-9 or abs(lon - m_lon) > 1e-9
    place = (panned_place(lat, lon, lang) if panned
             else location_name or f"{lat:.2f}, {lon:.2f}")
    tag = f" · {rs('loading', lang)}" if loading else ""
    # The mode word is the affordance that tells the reader modes exist;
    # the footer hint supplies the key.  The sky's words follow it while
    # the sky paints, so a darkened or clouded map says what is over it.
    mode = f" · {ms('mode_' + view, lang)}"
    if sun:
        mode += f" · {ms('sky_daylight', lang)}"
    if clouds:
        mode += f" · {ms('sky_clouds', lang)}"

    def _header(place_str):
        return (f"{fg(*MUTED)}{place_str}{RESET}"
                f"{fg(*DIM)}{mode}{readout}{tag}{RESET}")

    header = _header(place)
    over = visible_len(header) - cols
    room = visible_len(place) - over
    if over > 0 and room > 1:  # squeeze the place name first, by cells
        header = _header(fit(place, room))
    header = pad(header, cols)
    from linecast.terminal import help as _help
    live = bool(getattr(runtime, 'live', False))
    foot_width = cols - visible_len(_help.hint(lang, cols)) - 2 if live else cols

    if err:
        key = 'streets_unavailable' if view == "street" else 'unavailable'
        foot = f"{fg(*DIM)}{ms(key, lang, err=err[:40])}{RESET}"
    else:
        # once a route stands, the footer teaches the route keys instead
        foot = _footer(_credits(view, globe, sun, clouds,
                                view != "street"
                                and _lake_depth.in_view(bbox), lang),
                       (_scale_bar(bbox, graph_w)
                        if view == "street" and not globe else ""),
                       'hint_route' if route is not None else 'hint',
                       foot_width, lang)
    if live:
        foot = _help.footer(foot, cols, lang)
    foot = pad(foot, cols)

    # A cell's two halves each carry a colour, and neighbouring cells
    # are often the same colour.  The composers leave out the escapes
    # that ask for the colour already in effect; compact_frame does the
    # same for the header and the footer and joins the three.  It runs
    # here, before the overlay channel, so the body it reads is the
    # body and nothing else -- and so --print sends the shorter frame too.
    out = (compact_frame(header, map_lines, foot) if show_text
           else "\n".join(map_lines))
    # One floating thing at a time, through the one overlay channel;
    # Search sits above the steps panel; the live loop owns help.
    if search is not None and search.open:
        # Any-motion mouse reporting is what makes a torn escape
        # sequence likely, and a torn sequence looks like ESC — which is
        # exactly the key guarding a text buffer.  Turn 1003 off for as
        # long as the field is open, and back on when it closes.
        return overlay(out, ui.search_overlay(search, cols, rows, lang),
                       motion=False)
    if directions is not None and directions.panel:
        floating = ui.directions_overlay(directions, cols, rows, lang,
                                               home_label=location_name)
        if floating:
            return overlay(out, floating, motion=True)
    if not block:
        return overlay(out, motion=True)
    return out


@exits_on_user_error
def main():
    # the live loop draws through render_map, so maps.live imports this
    # module; importing it here, at the call, keeps that one-way at load
    from linecast.maps.live import main as live_main
    live_main()


_theme.track_imports(globals(), "linecast.terminal.color")
_theme.track_imports(globals(), "linecast.maps.paint")

