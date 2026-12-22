"""Braille geography layer for the radar view.

Coastlines and borders are drawn in braille at 2x4-dot-per-cell resolution;
the sea is a solid block-colour fill at half-block (sub-pixel) resolution so
the weather radar can blend over it at full resolution.  This module loads
the vendored Natural Earth data, rasterises a land/sea mask, and produces
per-cell braille dot masks + colours, a sub-pixel sea mask, and city label
overlays for a given geographic window.

Data: Natural Earth (public domain; land, lakes, and places at 1:10m,
borders at 1:50m), simplified globally by
scripts/build_basemap_data.py → data/basemap.json.gz.  Per view we clip to
the visible bounding box so a whole-world dataset stays cheap to rasterise.
"""

import gzip
import json
import math
import os
from array import array

from linecast.terminal import bidi as _bidi
from linecast.terminal import theme as _theme
from linecast._paths import data_path
from linecast._log import log_failure
from linecast.terminal.braille import (
    CODE_CELL, DOT_BITS, fill_spans, line_dots, pack_dots,
)
from linecast.terminal.textwidth import glyphs
from linecast.terminal.theme import is_light_theme, lerp_rgb
from linecast._i18n import base_language

# geography palette (dim, so radar reads on top)
COAST = (120, 150, 178)
BORDER = (108, 110, 130)
CITY = (225, 225, 235)
CITY_LABEL = (155, 160, 175)

# State and province lines are drawn only while the view is close enough
# to tell one from the next.  Wider than this they close up into a
# stipple over the nine large countries Natural Earth has them for
# (Russia, the United States, China, India, Brazil and four more) and
# bury the country borders.
STATES_MIN_ROWS_PER_DEGREE = 1.0

# The tolerance, in radians of arc, under which a rough build is not
# worth thinning the data for: the vendored coast's own vertices are
# about this far apart.
ROUGH_MIN = math.radians(0.02)

# The cosine past which a thinned feature's nearest point is taken to
# be over the limb: three degrees round the far side.
_BEHIND = -0.05

# The sea is a solid block-colour fill (not a braille stipple), so the radar
# echo keeps its full half-block resolution over water and glyphs drawn on
# top don't have to knock a hole in a stipple to stay legible.  Derived from
# the terminal theme so it reads as water on dark and light backgrounds.
def _rebuild():
    global SEA_FILL
    if is_light_theme(_theme.theme_bg):
        SEA_FILL = lerp_rgb(_theme.theme_bg, (120, 155, 205), 0.35)
    else:
        SEA_FILL = lerp_rgb(_theme.theme_bg, (70, 100, 150), 0.42)


_rebuild()
_theme.on_reload(_rebuild)

_DATA = None


# The vendored names are keyed by Natural Earth's suffixes; its traditional
# Chinese is "zht", kept only where it differs from the simplified "zh".
_NAME_KEYS = {"zh-Hant": ("zht", "zh"), "zh-HK": ("zht", "zh")}


def _local_name(default, names, lang):
    """``default`` as ``lang`` writes it, where ``names`` ({key: name},
    holding only the names that differ) has one."""
    if names:
        for key in _NAME_KEYS.get(lang, (base_language(lang),)):
            localized = names.get(key)
            if localized:
                return localized
    return default


def city_name(entry, lang):
    """Resolve a city entry's display name for ``lang``, falling back to the
    default Latin name when no translation is stored."""
    return _local_name(entry[3], entry[4] if len(entry) > 4 else None, lang)


_VENDORED_DATA = None  # what load_data read from disk, as distinct from
                       # a test's injected _DATA — derived-grid caching
                       # (Basemap._load_built) engages only on the real data


def load_data():
    global _DATA, _VENDORED_DATA
    if _DATA is None:
        path = str(data_path("basemap.json.gz"))
        _DATA = _VENDORED_DATA = _load_marshalled(path)
    return _DATA


def _load_marshalled(path):
    """The parsed basemap, through a marshal cache in the cache dir.

    gzip+json costs ~0.3s of every radar and maps launch; marshal.load
    of the already-parsed structure costs ~0.08s.  The cache file is
    keyed by the interpreter's cache tag (marshal is version-specific)
    and the source's mtime, so a wheel upgrade or a rebuilt basemap
    invalidates it by name.
    """
    import marshal
    import sys
    from linecast import _cache
    from linecast._paths import cache_dir

    st = os.stat(path)
    cached = cache_dir(
        f"basemap_{sys.implementation.cache_tag}_{st.st_mtime_ns}.marshal")
    try:
        with open(cached, "rb") as fh:
            # loads(read()): load(fh) pulls the file in tiny reads, ~5x slower
            return marshal.loads(fh.read())
    except FileNotFoundError:
        pass  # first run: not marshalled yet
    except Exception as exc:
        log_failure("cache", f"read of {cached.name}", exc, fallback="parsing basemap.json.gz")
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        data = json.load(fh)
    try:
        cached.parent.mkdir(parents=True, exist_ok=True)
        # Only this interpreter's older copies: marshal's format is the
        # Python version's, and another Python on the machine (the .pyz
        # under the system's, say) keeps a copy of its own.
        for old in cached.parent.glob(f"basemap_{sys.implementation.cache_tag}_*.marshal"):
            old.unlink(missing_ok=True)
        _cache.write_bytes_atomic(cached, marshal.dumps(data))
    except Exception as exc:
        log_failure("cache", f"write of {cached.name}", exc, fallback="not cached")
    return data


def nearest_city(lat, lon, lang="en"):
    """(name, dist_km, bearing_deg) of the closest known city, or None.

    bearing_deg is the direction *from the city to the point*, so a result of
    ("Boston", 23, 45) reads "23 km NE of Boston".  Works off the vendored
    Natural Earth populated-places list, so it needs no network.  ``lang``
    localizes the returned name when a translation is available.
    """
    from linecast._geo import angle_delta, haversine_nm
    best = None
    coslat = math.cos(math.radians(lat))
    for entry in load_data()["cities"]:
        clon, clat = entry[0], entry[1]
        # equirectangular approximation is plenty for ranking candidates
        dx = angle_delta(clon, lon) * coslat
        dy = lat - clat
        d2 = dx * dx + dy * dy
        if best is None or d2 < best[0]:
            best = (d2, city_name(entry, lang), clat, clon)
    if best is None:
        return None
    _, name, clat, clon = best
    dist_km = haversine_nm(clat, clon, lat, lon) * 1.852
    dlon = math.radians(lon - clon)
    y = math.sin(dlon) * math.cos(math.radians(lat))
    x = (math.cos(math.radians(clat)) * math.sin(math.radians(lat))
         - math.sin(math.radians(clat)) * math.cos(math.radians(lat))
         * math.cos(dlon))
    bearing = math.degrees(math.atan2(y, x)) % 360.0
    return name, dist_km, bearing


_MARINE_BBOXES = (None, None)  # (marine list identity, its bboxes)


def _marine_bboxes():
    """Per-feature lon/lat bounds for the marine list, computed once.

    Ray casting every ring of every ocean to answer one probe point is
    most of a street map's label pass; a point outside a feature's box
    cannot be inside the feature, and the box test is all most features
    ever get.  Keyed to the list object itself so a test swapping _DATA
    gets fresh boxes."""
    global _MARINE_BBOXES
    marine = load_data().get("marine", ())
    if _MARINE_BBOXES[0] is not marine:
        boxes = []
        for entry in marine:
            rings = entry[2]
            xs = [x for ring in rings for x, _ in ring]
            ys = [y for ring in rings for _, y in ring]
            boxes.append((min(xs), min(ys), max(xs), max(ys)))
        _MARINE_BBOXES = (marine, boxes)
    return _MARINE_BBOXES[1]


def marine_region(lat, lon, lang="en"):
    """Name of the most specific vendored water body containing the point.

    The vendored list is sorted smallest-area-first at build time, so the
    first containing feature is the most specific ("Gulf of Maine" wins over
    "North Atlantic Ocean").  Even-odd ray casting across all of a feature's
    rings (exteriors and holes alike) decides containment.  Returns None on
    land or in unnamed water.  ``lang`` localizes the name as `city_name`
    does a city's, from the entry's optional 4th element.
    """
    bboxes = _marine_bboxes()
    for idx, entry in enumerate(load_data().get("marine", ())):
        x0, y0, x1, y1 = bboxes[idx]
        if not (x0 <= lon <= x1 and y0 <= lat <= y1):
            continue
        if _point_in_rings(lon, lat, entry[2]):
            return _local_name(entry[0], entry[3] if len(entry) > 3 else None,
                               lang)
    return None


def in_lake(lon, lat):
    """Whether the point is on one of the basemap's lakes, which its
    sea fill paints as it does the sea."""
    return any(lo_lon <= lon <= hi_lon and lo_lat <= lat <= hi_lat
               and _point_in_rings(lon, lat, lake.rings)
               for lake in _geometry().lakes
               for lo_lon, lo_lat, hi_lon, hi_lat in (lake.box,))


def _point_in_rings(lon, lat, rings):
    """Even-odd ray cast across all of a feature's rings (exteriors and
    holes alike). True if the point falls inside."""
    inside = False
    for ring in rings:
        for i in range(len(ring) - 1):
            (x0, y0), (x1, y1) = ring[i], ring[i + 1]
            if (y0 <= lat < y1) or (y1 <= lat < y0):
                if lon < x0 + (lat - y0) / (y1 - y0) * (x1 - x0):
                    inside = not inside
    return inside


def _project(lon, lat, bbox, w, h):
    minlon, minlat, maxlon, maxlat = bbox
    x = (lon - minlon) / (maxlon - minlon) * w
    y = (maxlat - lat) / (maxlat - minlat) * h
    return x, y


def _off_the_cut(rings):
    """Rings as runs of coast, less their edges along the antimeridian.

    The data cuts land at ±180 (Chukotka, Wrangel Island, Taveuni), and
    in a view that crosses it the cut is no shore.
    """
    runs = []
    for ring in rings:
        run = []
        for p in ring:
            if run and abs(p[0]) == 180 and abs(run[-1][0]) == 180:
                if len(run) > 1:
                    runs.append(run)
                run = []
            run.append(p)
        if len(run) > 1:
            runs.append(run)
    return runs


class _Feature:
    """One feature of the basemap, with what every build asks of it.

    `rings` are its rings (or its one line) as the data has them, and
    `box` their lon/lat bounds, which is the whole of the in-view test
    and was once a pass over every vertex for every build.  `vecs` is
    the same rings as unit vectors, three arrays a ring, made the first
    time a camera asks: a vertex is then placed on any view of the
    sphere with six multiplies and no trigonometry.
    """
    __slots__ = ("rings", "box", "_vecs", "cap")

    def __init__(self, rings):
        self.rings = rings
        lons = [p[0] for ring in rings for p in ring]
        lats = [p[1] for ring in rings for p in ring]
        self.box = (min(lons), min(lats), max(lons), max(lats))
        self._vecs = None
        self.cap = None   # a thinned feature's: see `thinned`

    def vecs(self):
        if self._vecs is None:
            radians, sin, cos = math.radians, math.sin, math.cos
            out = []
            for ring in self.rings:
                xs, ys, zs = array("d"), array("d"), array("d")
                for lon, lat in ring:
                    phi, lam = radians(lat), radians(lon)
                    cos_p = cos(phi)
                    xs.append(cos_p * cos(lam))
                    ys.append(cos_p * sin(lam))
                    zs.append(sin(phi))
                out.append((xs, ys, zs))
            self._vecs = out
        return self._vecs

    def thinned(self, tol2, closed):
        """This feature with its vertices no nearer one another than
        a chord whose square is `tol2`, or None with nothing left.

        A ring keeps its first and last vertex whatever the rest come
        to.  A ring that never leaves its first vertex by half the
        tolerance is dropped, and so is a polygon's (`closed`) thinned
        to less than a triangle: an island too small to see.

        What is kept carries its `cap`, the unit vector of its middle
        and the cosine and sine of the angle that reaches its farthest
        vertex, as the globe's borders do (`maps.globe._border_trig`):
        one dot product against the view then says that none of it
        faces the camera.
        """
        out = []
        for xs, ys, zs in self.vecs():
            n = len(xs)
            x0, y0, z0 = kx, ky, kz = xs[0], ys[0], zs[0]
            keep = [0]
            reach = 0.0
            for i in range(1, n - 1):
                x, y, z = xs[i], ys[i], zs[i]
                dx, dy, dz = x - kx, y - ky, z - kz
                if dx * dx + dy * dy + dz * dz > tol2:
                    keep.append(i)
                    kx, ky, kz = x, y, z
                    dx, dy, dz = x - x0, y - y0, z - z0
                    d2 = dx * dx + dy * dy + dz * dz
                    if d2 > reach:
                        reach = d2
            if n > 1:
                keep.append(n - 1)
                dx, dy, dz = xs[-1] - x0, ys[-1] - y0, zs[-1] - z0
                reach = max(reach, dx * dx + dy * dy + dz * dz)
            if reach * 4.0 < tol2 or (closed and len(keep) < 4):
                continue
            out.append((array("d", [xs[i] for i in keep]),
                        array("d", [ys[i] for i in keep]),
                        array("d", [zs[i] for i in keep])))
        if not out:
            return None
        thin = _Feature.__new__(_Feature)
        thin.rings, thin.box, thin._vecs = self.rings, self.box, out
        n = sum(len(xs) for xs, _ys, _zs in out)
        cx = sum(sum(xs) for xs, _ys, _zs in out) / n
        cy = sum(sum(ys) for _xs, ys, _zs in out) / n
        cz = sum(sum(zs) for _xs, _ys, zs in out) / n
        norm = math.sqrt(cx * cx + cy * cy + cz * cz)
        thin.cap = None
        if norm > 1e-9:   # else its vertices are all round the sphere
            cx, cy, cz = cx / norm, cy / norm, cz / norm
            cos_r = min(x * cx + y * cy + z * cz
                        for xs, ys, zs in out for x, y, z in zip(xs, ys, zs))
            if cos_r > 0.0:
                thin.cap = (cx, cy, cz, cos_r,
                            math.sqrt(max(0.0, 1.0 - cos_r * cos_r)))
        return thin


class _Geometry:
    """The data's features, prepared once for every build after.

    `coast` is the land's rings and `coast_cut` the same less their
    edges along the antimeridian (`_off_the_cut`), for a view that
    crosses it; `shores` are the lakes' rings.  `borders` keeps the
    data's order, the state lines first, `states` of them.
    """

    def __init__(self, data):
        def features(groups):
            return [_Feature(rings) for rings in groups
                    if any(ring for ring in rings)]

        def lines(coords):
            return [_Feature([line]) for line in coords if line]

        land = data["land"]
        lakes = data.get("lakes", ())
        self.land = features(land)
        self.lakes = features(lakes)
        coast = [ring for rings in land for ring in rings]
        self.coast = lines(coast)
        self.coast_cut = lines(_off_the_cut(coast))
        self.shores = lines([ring for rings in lakes for ring in rings])
        self.states = data.get("states", 0)
        self.borders = lines(data["borders"])
        self.country_borders = lines(data["borders"][self.states:])
        self._thinned = {}

    def has_thinned(self, tol):
        return math.floor(math.log2(tol)) in self._thinned

    def thinned(self, tol):
        """The features for a picture that need be right only to
        `tol` radians of arc: a frame of a view in motion, at a zoom
        where the data is many times finer than a dot.  The tolerance
        is taken down to a power of two, and a level is kept."""
        level = math.floor(math.log2(tol))
        held = self._thinned.get(level)
        if held is None:
            tol2 = (2.0 ** level) ** 2

            def thin(features, closed):
                made = (f.thinned(tol2, closed) for f in features)
                return [f for f in made if f is not None]

            held = _Geometry.__new__(_Geometry)
            held.land = thin(self.land, True)
            held.lakes = thin(self.lakes, True)
            held.coast = thin(self.coast, False)
            held.coast_cut = thin(self.coast_cut, False)
            held.shores = thin(self.shores, False)
            held.states = self.states
            held.borders = thin(self.borders, False)
            held.country_borders = thin(self.country_borders, False)
            held._thinned = {}
            if len(self._thinned) >= 3:
                self._thinned.clear()
            self._thinned[level] = held
        return held


_GEOMETRY = (None, None)


def _geometry():
    """The prepared features of the data in hand.

    Kept by the identity of the data and of its lists, so a test that
    swaps the data in, or one list of it, is rasterised from what it
    put there.
    """
    global _GEOMETRY
    data = load_data()
    key = (data, data["land"], data.get("lakes"), data["borders"],
           data.get("states", 0))
    held = _GEOMETRY[0]
    if held is None or len(held) != len(key) or any(
            a is not b for a, b in zip(held[:4], key[:4])) or held[4] != key[4]:
        _GEOMETRY = (key, _Geometry(data))
    return _GEOMETRY[1]


# A sub-pixel is sea when at least half of its four dots are water:
# the count of its land dots, 0 to 4, to whether it is sea.
_SEA_OF = bytes((1, 1, 1, 0, 0)) + bytes(251)


_CITIES_BY_SIZE = (None, None)


def _cities_by_size():
    """The cities, most populous first, in the data's order among
    equals.  Kept by the list's identity, as the geometry is."""
    global _CITIES_BY_SIZE
    cities = load_data()["cities"]
    if _CITIES_BY_SIZE[0] is not cities or len(_CITIES_BY_SIZE[1]) != len(cities):
        _CITIES_BY_SIZE = (cities, sorted(cities, key=lambda c: c[2],
                                          reverse=True))
    return _CITIES_BY_SIZE[1]


def rough_tolerance(camera, height_cells):
    """What a rough build of this view thins the data to, in radians
    of arc, or None where it does not: a dot, where the data is finer
    than that."""
    tol = math.radians(camera.zoom / (height_cells * 4))
    return tol if tol > ROUGH_MIN else None


def rough_ready(camera, height_cells, make=False):
    """Whether a rough build of this view has its features in hand.

    The first at a zoom thins the whole of the data, which costs more
    than the build it is there to spare; `make` does that now, for a
    caller with the time."""
    tol = rough_tolerance(camera, height_cells)
    if tol is None:
        return True
    geometry = _geometry()
    if make:
        geometry.thinned(tol)
    return geometry.has_thinned(tol)


class DotLayer:
    """A braille dot grid (2x4 dots per cell) with per-cell colour.

    The drawing primitives shared by the geography basemap and any other
    braille-stroke layer (e.g. warning polygon outlines).

    A cell holds exactly one ink, so who owns it is decided by `rank`:
    the highest rank drawn into a cell keeps its colour, and equal ranks
    fall back to last-writer-wins.  Radar draws in priority order and
    passes no rank at all, which is exactly the old behaviour; street
    mode walks features in arbitrary per-tile order and leans on the
    rank instead, so tile arrival order can never change the picture.

    `owner` rides along beside the colour: whoever wins a cell's ink also
    wins the cell's identity, which is what lets a pointer ask "what am I
    looking at here?" and get an answer that cannot disagree with what is
    drawn.  Callers that do not care (radar) pass nothing and the grid
    stays full of None.
    """

    def __init__(self, bbox, graph_w, height_cells, camera=None):
        # with a camera the picture is its orthographic view, and the
        # bbox is only the ground worth looking through for features
        self.camera = camera
        self.bbox = bbox if camera is None else camera.footprint
        self.graph_w = graph_w
        self.height_cells = height_cells
        self.dw = graph_w * 2      # dot columns
        self.dh = height_cells * 4  # dot rows
        # per-cell braille state
        self.dots = [[0] * graph_w for _ in range(height_cells)]
        self.color = [[None] * graph_w for _ in range(height_cells)]
        self.rank = [[-1] * graph_w for _ in range(height_cells)]
        self.owner = [[None] * graph_w for _ in range(height_cells)]
        self.ribbon = set()        # (cx, cy) cells claimed by w3 strokes

    # -- rasterisation helpers ------------------------------------------------
    def _set_dot(self, dx, dy, color, rank=0, owner=None):
        if dx < 0 or dx >= self.dw or dy < 0 or dy >= self.dh:
            return
        cx, cy = dx // 2, dy // 4
        self.dots[cy][cx] |= DOT_BITS[dx % 2][dy % 4]
        if rank >= self.rank[cy][cx]:   # ties: last writer wins, as before
            self.rank[cy][cx] = rank
            self.color[cy][cx] = color
            self.owner[cy][cx] = owner

    def or_mask(self, mask, color, rank=0, owner=None, owners=None):
        """Admit a cell-indexed dot bitmask (e.g. braille.edge_dots output).

        The mask's dots OR into the grid; the cells it touches follow the
        same rank contest as a stroke, so an edge mask and a line layer
        can share one DotLayer without either having to be drawn last.

        `owners` is a per-cell grid of owner ids, for a mask that is one
        shape to the rasteriser and several things to the reader: the
        coastline arrives as a single boundary of the whole water mask,
        but each stretch of it belongs to the lake or the bay it goes
        round.  It overrides `owner` cell by cell where given.
        """
        for cy, mrow in enumerate(mask):
            row = self.dots[cy]
            for cx, m in enumerate(mrow):
                if m:
                    row[cx] |= m
                    if rank >= self.rank[cy][cx]:
                        self.rank[cy][cx] = rank
                        self.color[cy][cx] = color
                        self.owner[cy][cx] = (owner if owners is None
                                              else owners[cy][cx])

    def _placer(self):
        """(lon, lat) -> dot-grid position, for the camera or the box.

        On the camera a point over the limb is put outside the disk,
        as far beyond the edge as its mirror image lies within it: a
        ring that goes round the far side then closes round the
        outside of the disk instead of folding back across the face.
        """
        cam = self.camera
        dw, dh = self.dw, self.dh
        if cam is None:
            bbox = self.bbox
            return lambda lon, lat: _project(lon, lat, bbox, dw, dh)
        rx, r, sin0, cos0, cx, cy = cam.plane(dw, dh)
        lam0 = math.radians(cam.lon0)
        radians, sin, cos, hypot = math.radians, math.sin, math.cos, math.hypot

        def place(lon, lat):
            phi, d = radians(lat), radians(lon) - lam0
            sin_p, cos_p, cos_d = sin(phi), cos(phi), cos(d)
            ux = cos_p * sin(d)
            uy = cos0 * sin_p - sin0 * cos_p * cos_d
            if sin0 * sin_p + cos0 * cos_p * cos_d < 0.0:
                rho = hypot(ux, uy)
                if rho < 1e-9:
                    ux, uy = 0.0, 2.0
                else:
                    k = (2.0 - rho) / rho
                    ux, uy = ux * k, uy * k
            return cx + ux * rx, cy - uy * r
        return place

    def _dot_line(self, x0, y0, x1, y1, color, rank=0):
        for x, y in line_dots(int(round(x0)), int(round(y0)),
                              int(round(x1)), int(round(y1))):
            self._set_dot(x, y, color, rank)

    def _turns(self):
        """The shifts in longitude that bring the data into the view.

        The data's longitudes stop at ±180, and a view can run past
        them: Fiji's reaches 184°E, where the Lau group, at -179°, is
        drawn a turn of the planet east, at 181°.
        """
        minlon, _, maxlon, _ = self.bbox
        return ((0.0,) + ((360.0,) if maxlon > 180 else ())
                + ((-360.0,) if minlon < -180 else ()))

    def _in_view(self, points, turn=0.0):
        """True if a feature's lon/lat bbox, moved `turn` degrees east,
        overlaps the view (cheap cull)."""
        minlon, minlat, maxlon, maxlat = self.bbox
        minlon, maxlon = minlon - turn, maxlon - turn
        lo_lon = lo_lat = float("inf")
        hi_lon = hi_lat = float("-inf")
        for lon, lat in points:
            if lon < lo_lon:
                lo_lon = lon
            if lon > hi_lon:
                hi_lon = lon
            if lat < lo_lat:
                lo_lat = lat
            if lat > hi_lat:
                hi_lat = lat
        return not (hi_lon < minlon or lo_lon > maxlon
                    or hi_lat < minlat or lo_lat > maxlat)

    def _draw_lines(self, lines, color, width=1, rank=0, project=None):
        # `project` places a (lon, lat) on the dot grid for a caller
        # whose map is not the bbox's own — the terrain camera
        offsets = ((0, 0),) if width <= 1 else ((0, 0), (1, 0), (0, 1))
        turns = self._turns() if project is None else (0.0,)
        place = self._placer()
        on_camera = project is None and self.camera is not None
        dw, dh = self.dw, self.dh
        for coords in lines:
            for turn in turns:
                if not self._in_view(coords, turn):
                    continue
                prev = None
                for lon, lat in coords:
                    p = (project(lon, lat) if project is not None
                         else place(lon + turn, lat))
                    if prev is not None and not (on_camera and (
                            (prev[0] < 0 and p[0] < 0)
                            or (prev[0] > dw and p[0] > dw)
                            or (prev[1] < 0 and p[1] < 0)
                            or (prev[1] > dh and p[1] > dh))):
                        for ox, oy in offsets:
                            self._dot_line(prev[0] + ox, prev[1] + oy,
                                           p[0] + ox, p[1] + oy, color, rank)
                    prev = p
                if on_camera:
                    break   # the sphere has the feature once


    # -- city labels ----------------------------------------------------------
    def city_overlays(self, max_cities=None, lang="en", project=None):
        """{(col,row): (char, color)} for the biggest cities in view + labels.

        The label budget scales with the visible area, and biggest-first
        greedy placement skips cities too close to an already-placed one, so
        wide views show the majors and close views fill in the local towns.
        ``lang`` selects localized placenames where the vendored data has
        them, falling back to the default Latin name.

        ``project`` places a (lon, lat) in cells, for a caller whose map is
        not linear in longitude and latitude — the terrain register's
        camera.  The bbox still chooses which cities are candidates; where
        they land is the caller's own geometry, so a dot and the ground it
        names cannot drift apart.

        Labels are placed one terminal *column* at a time: CJK and other
        double-width glyphs consume two columns, with the trailing column
        marked by an ``("", None)`` sentinel so the renderer emits nothing
        there (the wide glyph already covers it) and the row stays aligned.
        """
        if max_cities is None:
            max_cities = max(6, min(24, (self.graph_w * self.height_cells) // 400))
        minlon, minlat, maxlon, maxlat = self.bbox
        cam = self.camera if project is None else None
        if cam is not None:
            def project(lon, lat):
                return cam.screen_cell(lon, lat) or (-1, -1)
        turns = self._turns() if project is None or cam is not None else (0.0,)
        overlays = {}
        placed = []
        # biggest first, and only as far down the list as the budget
        # reaches: a wide view stops at a few dozen of five thousand
        for entry, turn in ((e, t) for e in _cities_by_size() for t in turns):
            if len(placed) >= max_cities:
                break
            lon, lat = entry[0] + turn, entry[1]
            if not (minlon <= lon <= maxlon and minlat <= lat <= maxlat):
                continue
            name = city_name(entry, lang)
            x, y = (project(lon, lat) if project is not None else
                    _project(lon, lat, self.bbox, self.graph_w,
                             self.height_cells))
            col, row = int(x), int(y)
            if not (0 <= col < self.graph_w and 0 <= row < self.height_cells):
                continue
            if (col, row) in overlays:
                continue
            # keep labels breathable: skip anything crowding a placed marker
            if any(abs(col - pc) < 16 and abs(row - pr) < 3 for pc, pr in placed):
                continue
            placed.append((col, row))
            # pinned to the city where the name reads from the right
            overlays[(col, row)] = (_bidi.anchor("•", name), CITY)
            # label to the right, unless it runs off the edge or collides
            for c, glyph, w in glyphs(name):
                c += col + 1
                if c + w > self.graph_w or any((c + k, row) in overlays for k in range(w)):
                    break
                overlays[(c, row)] = (glyph, CITY_LABEL)
                for k in range(1, w):
                    overlays[(c + k, row)] = ("", None)  # consumed by wide glyph
        return overlays


class Basemap(DotLayer):
    """Pre-rasterised braille geography for one (bbox, size). Reused per frame."""

    _CACHE_FMT = 4

    def __init__(self, bbox, graph_w, height_cells, camera=None, store=True,
                 rough=False):
        """`rough` asks for the picture a view in motion can afford:
        on the camera, the features thinned to a dot
        (`_Geometry.thinned`).  It is built every time and never kept
        on disk."""
        super().__init__(bbox, graph_w, height_cells, camera)
        self.rough = rough and camera is not None
        # the disk cache speaks only for the vendored data: a test (or
        # anything else) that swaps _DATA in must rasterise what it put
        # there, and must never bake its synthetic grids into the cache
        cacheable = ((_DATA is None or _DATA is _VENDORED_DATA)
                     and not self.rough)
        built = self._load_built() if cacheable else None
        if built is None:
            built = self._build()
            if cacheable and store:
                self._store_built(*built)
        if camera is not None:
            built = self._clear_space(*built)
        self._adopt(*built)

    # The rasterised geography is deterministic in (bbox, size, data):
    # COAST and BORDER are fixed constants, so no theme state is baked
    # in.  A user's radar opens on the same view every day — caching the
    # built grids turns ~0.6s of scanline fills into a ~5ms read.
    def _built_path(self):
        import hashlib
        from linecast._paths import cache_dir
        src = str(data_path("basemap.json.gz"))
        key = (self._CACHE_FMT, os.stat(src).st_mtime_ns,
               tuple(round(v, 6) for v in self.bbox),
               self.graph_w, self.height_cells,
               None if self.camera is None else
               ("camera", round(self.camera.lat, 6), round(self.camera.lon, 6),
                round(self.camera.zoom, 6), round(self.camera.aspect, 4)))
        digest = hashlib.md5(repr(key).encode()).hexdigest()[:16]
        return cache_dir("radar", f"basemap_cells_{digest}.marshal")

    def _load_built(self):
        """The grids `_build` made for this view on an earlier run, or
        None."""
        import marshal
        try:
            with open(self._built_path(), "rb") as fh:
                fmt, sea, dots, classes = marshal.loads(fh.read())
            if fmt != self._CACHE_FMT:
                return None
        except FileNotFoundError:
            return None  # this size not built yet
        except Exception as exc:
            log_failure("cache", "read of the built basemap", exc, fallback="rebuilding")
            return None
        gw, hc = self.graph_w, self.height_cells
        if len(sea) != hc * 2 * gw or len(dots) != hc * gw:
            return None
        return sea, dots, classes

    def _adopt(self, sea, dots, classes):
        """Take the built grids, each flat: a byte a sub-pixel of sea,
        a braille cell a cell, and whose ink each cell is (0 none,
        1 coast, 2 border)."""
        gw, hc = self.graph_w, self.height_cells
        self.sea = [[b == 1 for b in sea[y * gw:(y + 1) * gw]]
                    for y in range(hc * 2)]
        self.dots = [list(dots[y * gw:(y + 1) * gw]) for y in range(hc)]
        inks = (None, COAST, BORDER)
        self.color = [[inks[c] for c in classes[y * gw:(y + 1) * gw]]
                      for y in range(hc)]
        self.rank = [[0 if c else -1 for c in classes[y * gw:(y + 1) * gw]]
                     for y in range(hc)]

    def _store_built(self, sea, dots, classes):
        import marshal
        from linecast import _cache
        try:
            path = self._built_path()
            path.parent.mkdir(parents=True, exist_ok=True)
            _cache.write_bytes_atomic(
                path, marshal.dumps((self._CACHE_FMT, sea, dots, classes)))
            # resizes and travel accumulate views; keep the newest few
            old = sorted(path.parent.glob("basemap_cells_*.marshal"),
                         key=lambda p: p.stat().st_mtime, reverse=True)
            for stale in old[24:]:
                stale.unlink(missing_ok=True)
        except Exception as exc:
            log_failure("cache", "write of the built basemap", exc, fallback="not cached")

    # -- the build ----------------------------------------------------------
    # The land, the coast and the borders are each drawn on a grid a
    # byte a dot and packed to cells at the end (`braille.pack_dots`):
    # a dot is one store, a filled run one slice, and nothing is
    # decided a dot at a time.
    def _placed(self):
        """Each feature in view as its rings on the dot grid: a
        function from a list of features to (feature, rings of (x, y)).

        On the camera a point over the limb is put outside the disk,
        as far beyond the edge as its mirror image lies within it
        (`_placer`), and a feature is placed once however the view's
        longitudes run.  On the flat grid it is placed once for each
        turn of the planet that brings it into the view (`_turns`).
        """
        cam = self.camera
        dw, dh = self.dw, self.dh
        minlon, minlat, maxlon, maxlat = self.bbox
        turns = self._turns()

        def in_view(box, turn):
            return not (box[2] < minlon - turn or box[0] > maxlon - turn
                        or box[3] < minlat or box[1] > maxlat)

        if cam is None:
            kx, ky = maxlon - minlon, maxlat - minlat

            def placed(features):
                for feature in features:
                    for turn in turns:
                        if in_view(feature.box, turn):
                            yield feature, [
                                [((lon + turn - minlon) / kx * dw,
                                  (maxlat - lat) / ky * dh)
                                 for lon, lat in ring]
                                for ring in feature.rings]
            return placed

        rx, r, sin0, cos0, cx, cy = cam.plane(dw, dh)
        lam0 = math.radians(cam.lon0)
        sin_l, cos_l = math.sin(lam0), math.cos(lam0)
        # the view's east, north and outward axes, as the data's
        nx, ny, nz = -sin0 * cos_l, -sin0 * sin_l, cos0
        vx, vy, vz = cos0 * cos_l, cos0 * sin_l, sin0
        hypot, sqrt = math.hypot, math.sqrt

        def placed(features):
            for feature in features:
                if not any(in_view(feature.box, turn) for turn in turns):
                    continue
                cap = feature.cap
                if cap is not None:
                    # the cosine of the angle from the view's middle
                    # to the feature's nearest point: past the limb
                    # by a few degrees, none of it is on the disk
                    d = cap[0] * vx + cap[1] * vy + cap[2] * vz
                    if (d * cap[3] + sqrt(max(0.0, 1.0 - d * d)) * cap[4]
                            < _BEHIND):
                        continue
                rings = []
                for xs, ys, zs in feature.vecs():
                    ring = []
                    for x, y, z in zip(xs, ys, zs):
                        ux = y * cos_l - x * sin_l
                        uy = x * nx + y * ny + z * nz
                        if x * vx + y * vy + z * vz < 0.0:
                            rho = hypot(ux, uy)
                            if rho < 1e-9:
                                ux, uy = 0.0, 2.0
                            else:
                                k = (2.0 - rho) / rho
                                ux, uy = ux * k, uy * k
                        ring.append((cx + ux * rx, cy - uy * r))
                    rings.append(ring)
                yield feature, rings
        return placed

    def _behind(self):
        """(lon, lat) of the point of the planet farthest from the
        camera, or None on the flat grid."""
        cam = self.camera
        if cam is None:
            return None
        lon = cam.lon0 + 180.0
        return (lon - 360.0 if lon > 180.0 else lon), -cam.lat0

    def _fill(self, land, features, value):
        """Scanline-fill each polygon (a list of rings) into ``land`` at dot
        resolution, writing ``value`` inside.  Even-odd across a group's rings
        means interior rings (island holes) keep the opposite value, so filling
        land with 1 and then carving lakes with 0 both respect their holes.

        On the camera the far hemisphere is laid out round the outside
        of the disk, and the point farthest from the camera is its
        outer edge.  A polygon that holds that point therefore runs
        out to the edge on every side, and what its rings enclose is
        everything *but* it: its fill is the rows less the runs.
        """
        dw, dh = self.dw, self.dh
        run = bytes((value,)) * dw
        behind = self._behind()
        for feature, rings in self._placed()(features):
            spans = fill_spans(rings, dw, dh)
            if behind is not None and self._holds(feature, behind):
                at = [0] * dh
                for y, xa, xb in spans:
                    land[y][at[y]:xa] = run[:xa - at[y]]
                    at[y] = xb
                for y, xa in enumerate(at):
                    land[y][xa:] = run[:dw - xa]
            else:
                for y, xa, xb in spans:
                    land[y][xa:xb] = run[:xb - xa]

    @staticmethod
    def _holds(feature, at):
        """Whether a polygon holds the point `at`, (lon, lat)."""
        lon, lat = at
        lo_lon, lo_lat, hi_lon, hi_lat = feature.box
        return (lo_lat <= lat <= hi_lat and lo_lon <= lon <= hi_lon
                and _point_in_rings(lon, lat, feature.rings))

    def _stroke(self, grid, features):
        """Draw each line onto `grid`, a byte a dot.

        On the camera a segment with both ends off the same edge of
        the grid is not walked.  A segment shorter than a dot, which
        at a wide zoom is most of them, is the one dot its ends share,
        and is not drawn again when the segment before left it there.
        """
        dw, dh = self.dw, self.dh
        clip = self.camera is not None
        for _feature, rings in self._placed()(features):
            for ring in rings:
                px = py = ix = iy = None
                inked = False    # the dot (ix, iy) is drawn
                for x, y in ring:
                    jx, jy = int(round(x)), int(round(y))
                    if px is None or (clip and (
                            (px < 0 and x < 0) or (px > dw and x > dw)
                            or (py < 0 and y < 0) or (py > dh and y > dh))):
                        inked = False
                    elif jx == ix and jy == iy:
                        if not inked:
                            if 0 <= jx < dw and 0 <= jy < dh:
                                grid[jy][jx] = 1
                            inked = True
                    else:
                        for dx, dy in line_dots(ix, iy, jx, jy):
                            if 0 <= dx < dw and 0 <= dy < dh:
                                grid[dy][dx] = 1
                        inked = True
                    px, py, ix, iy = x, y, jx, jy

    def _sea_mask(self):
        """Land mask at dot resolution via scanline polygon fill: a
        bytearray a dot row, 1 on land.

        Lakes are carved back to water after the land fill: Natural Earth's
        land polygons have no lake holes cut out, so the Great Lakes (and every
        other inland water body) would otherwise fill solid as land."""
        land = [bytearray(self.dw) for _ in range(self.dh)]
        geometry = self._features()
        self._fill(land, geometry.land, 1)
        self._fill(land, geometry.lakes, 0)
        return land

    def _features(self):
        geometry = _geometry()
        if self.rough:
            tol = rough_tolerance(self.camera, self.height_cells)
            if tol is not None:
                return geometry.thinned(tol)
        return geometry

    def _build(self):
        """(sea, dots, classes), each flat: `_adopt`'s grids."""
        gw, hc = self.graph_w, self.height_cells
        dw, dh = self.dw, self.dh
        geometry = self._features()
        # 1) sea as a solid fill at half-block (sub-pixel) resolution: one
        # sub-pixel spans a 2x2 block of braille dots, and is sea when at
        # least half of them fall on water.  compose() paints these
        # sub-pixels SEA_FILL and blends the radar echo over them, so the
        # weather keeps its full resolution over the ocean (the block edge
        # is coarse, but the coastline braille re-adds the crisp boundary).
        land = self._sea_mask()
        sea = []
        for spy in range(hc * 2):
            top, bot = land[spy * 2], land[spy * 2 + 1]
            count = (int.from_bytes(top[0::2], "big")
                     + int.from_bytes(top[1::2], "big")
                     + int.from_bytes(bot[0::2], "big")
                     + int.from_bytes(bot[1::2], "big"))
            sea.append(count.to_bytes(gw, "big").translate(_SEA_OF))
        # 2) coastlines, then borders on top (priority order). Coast strokes
        # are the land polygons' own outlines, so the emphasized coastline and
        # the land/sea fill boundary can never disagree.
        coast = [bytearray(dw) for _ in range(dh)]
        cut = len(self._turns()) > 1 or self.camera is not None
        self._stroke(coast, geometry.coast_cut if cut else geometry.coast)
        # lake shorelines are coastlines too: draw them in COAST so the crisp
        # boundary is re-added over the coarse sub-pixel water fill, exactly as
        # for the ocean coast.
        self._stroke(coast, geometry.shores)
        border = [bytearray(dw) for _ in range(dh)]
        self._stroke(border,
                     geometry.country_borders
                     if self._rows_per_degree() < STATES_MIN_ROWS_PER_DEGREE
                     else geometry.borders)
        coast, border = pack_dots(coast, gw, hc), pack_dots(border, gw, hc)
        n = gw * hc
        dots = (int.from_bytes(coast, "big")
                | int.from_bytes(border, "big")).to_bytes(n, "big")
        # a cell holds one ink, and the borders were drawn last
        classes = bytes(2 if b else 1 if c else 0
                        for c, b in zip(coast, border))
        return b"".join(sea), dots.translate(CODE_CELL), classes

    def _rows_per_degree(self):
        """How many rows of the window a degree of latitude takes."""
        if self.camera is not None:
            return self.height_cells / self.camera.zoom
        return self.height_cells / (self.bbox[3] - self.bbox[1])

    def _clear_space(self, sea, dots, classes):
        """The built grids less whatever of the window is space."""
        from linecast.radar import window as _window
        masks = _window.space_masks(self.camera)
        if masks is None:
            return sea, dots, classes
        off_sub, off_cell = masks

        def less(grid, off):
            kept = int.from_bytes(grid, "big") & ~int.from_bytes(off, "big")
            return kept.to_bytes(len(grid), "big")

        return less(sea, off_sub), less(dots, off_cell), less(classes, off_cell)
