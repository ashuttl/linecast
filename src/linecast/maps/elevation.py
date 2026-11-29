"""Elevation data from the AWS Open Data Terrain Tiles (Mapzen terrarium).

Free, keyless XYZ tiles encoding elevation in RGB:

    meters = (R * 256 + G + B / 256) - 32768

Land comes from SRTM/GMTED and friends; bathymetry from ETOPO1, which is
only composited in at the lower zooms — deep zooms over open ocean read as
0 m.  Tiles are immutable, so the disk cache never expires.

https://registry.opendata.aws/terrain-tiles/
"""

import os

from linecast._paths import cache_dir
from linecast._http import fetch_bytes_cached
from linecast.maps.tile_cache import note_tile_use
from linecast._png import DecodeMemo, decode_rgba
from linecast._xyz import lonlat_to_world, pick_zoom, stitch_xyz
from linecast._log import log_failure
from linecast.maps.i18n import ms

DEFAULT_URL = "https://s3.amazonaws.com/elevation-tiles-prod"
# SRTM's ~30 m native grid runs out around z13; beyond it the tiles are
# upsampled and add nothing.
MAX_ZOOM = 13
# ETOPO1 bathymetry drops out of the composite above this zoom; views
# tight enough to pick z11+ merge their sea back in from here.
BATHY_ZOOM = 10

# The terrain's credit: the sources by their own names, after the
# display language's label (MAPS credit_terrain, "Terrain: {source}").
SOURCE = "Mapzen/AWS (SRTM, GMTED, ETOPO1)"


def attribution(lang="en"):
    """The terrain credit in `lang`: "Terrain: Mapzen/AWS (SRTM, …)"."""
    return ms("credit_terrain", lang, source=SOURCE)


# decoded tiles, so a pan re-decodes only the column it uncovered: a
# view is built with a margin around the window and is at most a 5x4
# stitch, with a few z10 tiles more where the bathymetry is merged
# in, and twenty-four 256 KB decodes is 6 MB
_decoded = DecodeMemo(cap=24)


def tile_url(z, x, y):
    """URL for one tile, honouring LINECAST_ELEVATION_URL.

    The override is a bucket root by default; one carrying {z} is a full
    template, which is how a keyed host with its own path shape (Nextzen,
    say) can stand in — no public keyless mirror of these tiles exists
    to be a built-in second source (issue #34).
    """
    base = os.environ.get("LINECAST_ELEVATION_URL", DEFAULT_URL)
    if "{z}" in base:
        return (base.replace("{z}", str(z))
                .replace("{x}", str(x)).replace("{y}", str(y)))
    return f"{base.rstrip('/')}/terrarium/{z}/{x}/{y}.png"


def _fetch_tile(z, x, y, timeout=15):
    """One terrarium tile as PNG bytes, disk-cached forever (immutable)."""
    cpath = cache_dir("maps", f"terrarium_{z}_{x}_{y}.png")
    data = fetch_bytes_cached(cpath, None, tile_url(z, x, y), timeout=timeout)
    note_tile_use(cpath)  # so the sweep sees a tile still in use
    return data


def _decoded_tile(z, x, y, timeout):
    """One tile as (w, h, rgba), or None when unreadable."""
    data = _fetch_tile(z, x, y, timeout)
    if data is None:
        return None
    try:
        return _decoded.get((z, x, y), data, decode_rgba)
    except Exception as exc:
        log_failure("maps/elevation", f"tile {z}/{x}/{y} decode", exc,
                    fallback="tile left empty")
        return None


def decode_meters(r: int, g: int, b: int) -> float:
    return (r * 256 + g + b / 256.0) - 32768.0


def elevation_grid(bbox: tuple[float, float, float, float], w: int, h: int,
                   timeout: float = 15, camera=None,
                   missing: list | None = None) -> list[list[float | None]]:
    """Elevation in meters resampled to a w×h grid over `bbox`.

    Returns rows of floats; None where no tile data arrived.  Samples are
    decoded to meters at the tile pixels and interpolated bilinearly
    between them: elevation is a continuous field (the terrarium RGB
    channels are not — G wraps — which is why decoding comes first), and
    the nearest-neighbor duplication this replaced stepped the hillshade
    into visible axis-aligned combs wherever the view outresolved a tile.

    With a `camera` the grid is the camera's own: its bounds choose the
    tiles, its scale chooses the zoom, and each sample is taken at the
    (lat, lon) its inverse projection puts under it, so the elevation
    lands on the sphere the rest of the view is drawn on.  Without one
    the bbox is the grid, exactly as it has always been.

    `missing`, a list, collects the tiles that could not be read.
    """
    # one step past the width-matched zoom: the caller's 2x supersample
    # then box-averages real detail down instead of interpolated guesses
    detail = bbox if camera is None else camera.scale_bbox
    z = min(MAX_ZOOM, pick_zoom(detail, w, MAX_ZOOM) + 1)
    grid = _resample(bbox, w, h, z, timeout, camera, missing)
    if z <= BATHY_ZOOM:
        return grid

    # Above z10 the composite carries no ETOPO1, and what it reports near
    # the sea is not trustworthy below the waterline: open water decodes
    # as metre-scale noise around 0 that flickers across the sea-level
    # test and chews the coast.  So above z10 the fine grid is treated as
    # authoritative *above* sea level only — wherever the z10 grid
    # confidently says sea (< -1 m) and the fine grid does not clearly
    # say dry land (>= 1 m), the z10 value wins.  Land keeps its ~30 m
    # SRTM; the sea keeps its bathymetry; below-sea-level land (a polder,
    # Death Valley) falls back to the z10 data it always rendered from.
    if not any(v is None or v < 1.0 for row in grid for v in row):
        return grid  # nothing near or below sea level: skip the fetch
    coarse = _resample(bbox, w, h, BATHY_ZOOM, timeout, camera, missing)
    for row, crow in zip(grid, coarse):
        for x, (v, c) in enumerate(zip(row, crow)):
            if c is not None and (v is None or (c < -1.0 and v < 1.0)):
                row[x] = c
    return grid


def _resample(bbox, w, h, z, timeout, camera=None, missing=None):
    """One zoom level's tiles, bilinearly sampled to a w×h meters grid."""

    def fetch(z_, x, y):
        tile = _decoded_tile(z_, x, y, timeout)
        if tile is None and missing is not None:
            missing.append((z_, x, y))
        return tile

    coverage = bbox if camera is None else camera.bounds
    stitched = stitch_xyz(fetch, coverage, z)
    if camera is not None:
        return _resample_camera(stitched, camera.base(w, h), camera.lon0,
                                coverage)
    canvas, cw, ch, org_x, org_y, world = stitched
    minlon, minlat, maxlon, maxlat = bbox

    # x depends only on lon, y only on lat, so the resample is separable:
    # precompute each output column's canvas span, interpolate the canvas
    # rows the output needs horizontally, then blend pairs vertically.
    cols = []
    for ox in range(w):
        lon = minlon + (ox + 0.5) / w * (maxlon - minlon)
        wx, _ = lonlat_to_world(lon, minlat)
        fx = min(max(wx * world - org_x - 0.5, 0.0), cw - 1.0)
        x0 = int(fx)
        cols.append((x0 * 4, min(x0 + 1, cw - 1) * 4, fx - x0))

    rows, need = [], set()
    for oy in range(h):
        lat = maxlat - (oy + 0.5) / h * (maxlat - minlat)
        _, wy = lonlat_to_world(minlon, lat)
        fy = min(max(wy * world - org_y - 0.5, 0.0), ch - 1.0)
        y0 = int(fy)
        y1 = min(y0 + 1, ch - 1)
        rows.append((y0, y1, fy - y0))
        need.add(y0)
        need.add(y1)

    # decode_meters, written out: this runs for every sample of every
    # canvas row the output touches, and the call was most of its cost
    hrows = {}
    for cy in need:
        base = cy * cw * 4
        out = []
        app = out.append
        for i0, i1, t in cols:
            a = b = None
            j = base + i0
            if canvas[j + 3]:  # alpha 0 = tile missing
                a = canvas[j] * 256 + canvas[j + 1] + canvas[j + 2] / 256.0 - 32768.0
            j = base + i1
            if canvas[j + 3]:
                b = canvas[j] * 256 + canvas[j + 1] + canvas[j + 2] / 256.0 - 32768.0
            if a is None:
                app(b)
            elif b is None:
                app(a)
            else:
                app(a + (b - a) * t)
        hrows[cy] = out

    grid = []
    for y0, y1, t in rows:
        row = []
        app = row.append
        for a, b in zip(hrows[y0], hrows[y1]):
            if a is None:
                app(b)
            elif b is None:
                app(a)
            else:
                app(a + (b - a) * t)
        grid.append(row)
    return grid


# The latitude table the camera sampler reads its Mercator row from.
# A sample's world y needs a logarithm, and a camera grid has a
# different latitude under every one of its fifty-odd thousand samples
# — where the separable path had one per row.  The function is smooth
# and the window is narrow, so a table across the coverage's own
# latitudes, read linearly, is accurate to far under a millionth of a
# tile pixel and costs a multiply.
_MERCATOR_BINS = 2048
# Mercator's own limit, where the world becomes square.  The table is
# clamped to it so a sample over a pole reads its last row rather than
# running off the end of the logarithm.
_MERCATOR_LAT = 85.051128779806604


def _mercator_table(minlat, maxlat, bins=_MERCATOR_BINS):
    """(lowest latitude, bins per degree, world-y fractions) for a span."""
    lo = max(-_MERCATOR_LAT, min(_MERCATOR_LAT, minlat))
    hi = max(-_MERCATOR_LAT, min(_MERCATOR_LAT, maxlat))
    if hi - lo < 1e-9:
        hi = lo + 1e-9
    step = (hi - lo) / bins
    vals = [lonlat_to_world(0.0, lo + i * step)[1] for i in range(bins + 1)]
    return lo, 1.0 / step, vals


def _resample_camera(stitched, base, lon0, coverage):
    """A stitched canvas sampled bilinearly through the camera's grid.

    `base` is `maps.globe.relative`'s grid — each sample's latitude and its
    longitude *east of the view centre* — rather than a grid of absolute
    (lat, lon).  Two reasons, and both are the difference between a
    camera a close view can afford and one it cannot: the grid is
    memoised and shared, so no fifty thousand tuples are allocated per
    build, and a longitude measured from the centre is already
    unwrapped for a stitch that crosses the dateline, where an absolute
    one would have to be folded back per sample.

    Everything inside the loop is written out: this runs for every
    braille dot of every terrain view, and the arithmetic was mostly
    call overhead.
    """
    canvas, cw, ch, org_x, org_y, world = stitched
    lo, inv, vals = _mercator_table(coverage[1], coverage[3])
    last = len(vals) - 2
    kx = world / 360.0
    x_off = (lon0 + 180.0) * kx - org_x
    lat_max = _MERCATOR_LAT
    cwm1, chm1 = cw - 1.0, ch - 1.0
    grid = []
    for b_row in base:
        row = []
        app = row.append
        for b in b_row:
            if b is None or cw <= 0 or ch <= 0:
                app(None)
                continue
            lat = b[0]
            if lat > lat_max:
                lat = lat_max
            elif lat < -lat_max:
                lat = -lat_max
            t = (lat - lo) * inv
            i = int(t)
            if i < 0:
                i, t = 0, 0.0
            elif i > last:
                i, t = last, 1.0
            else:
                t -= i
            v = vals[i]
            py = (v + (vals[i + 1] - v) * t) * world - org_y
            px = b[1] * kx + x_off
            if not (0.0 <= px <= cw and 0.0 <= py <= ch):
                app(None)
                continue
            fx = px - 0.5
            if fx < 0.0:
                fx = 0.0
            elif fx > cwm1:
                fx = cwm1
            fy = py - 0.5
            if fy < 0.0:
                fy = 0.0
            elif fy > chm1:
                fy = chm1
            x0, y0 = int(fx), int(fy)
            x1 = x0 + 1
            if x1 > cw - 1:
                x1 = cw - 1
            y1 = y0 + 1
            if y1 > ch - 1:
                y1 = ch - 1
            tx, ty = fx - x0, fy - y0
            b0, b1 = y0 * cw, y1 * cw
            j = (b0 + x0) * 4
            a = (canvas[j] * 256 + canvas[j + 1] + canvas[j + 2] / 256.0
                 - 32768.0) if canvas[j + 3] else None
            j = (b0 + x1) * 4
            bb = (canvas[j] * 256 + canvas[j + 1] + canvas[j + 2] / 256.0
                  - 32768.0) if canvas[j + 3] else None
            j = (b1 + x0) * 4
            c = (canvas[j] * 256 + canvas[j + 1] + canvas[j + 2] / 256.0
                 - 32768.0) if canvas[j + 3] else None
            j = (b1 + x1) * 4
            d = (canvas[j] * 256 + canvas[j + 1] + canvas[j + 2] / 256.0
                 - 32768.0) if canvas[j + 3] else None
            # the separable sampler's rule for a missing neighbour: use
            # what is there rather than blending a zero in
            top = bb if a is None else (a if bb is None else a + (bb - a) * tx)
            bot = d if c is None else (c if d is None else c + (d - c) * tx)
            app(bot if top is None
                else (top if bot is None else top + (bot - top) * ty))
        grid.append(row)
    return grid
