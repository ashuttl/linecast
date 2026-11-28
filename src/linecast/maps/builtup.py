"""Built-up surface tiles for terrain's urban tint (GHSL-derived).

An optional raster companion to the street-density proxy: grayscale XYZ
tiles where pixel value 0-255 is the fraction of the cell that is
built, generated from the JRC Global Human Settlement Layer by
scripts/build_builtup_tiles.py.  Measured settlement instead of
inferred — it knows the town whose streets nobody has mapped, and it
is immune to the zoom-dependent street thinning that makes the proxy
wobble.

Enabled by LINECAST_BUILTUP_URL (an XYZ base; file:// works for a
local tile directory).  A missing tile means "nothing built here" by
construction, so misses are cached as empty files and read as zero —
the sparse tileset is the compression.
"""

import os

from linecast._cache import write_bytes_atomic
from linecast.maps.elevation import _mercator_table
from linecast._http import fetch_bytes
from linecast.maps.tile_cache import note_tile_use
from linecast._paths import cache_dir
from linecast._png import DecodeMemo, decode_rgba
from linecast._xyz import pick_zoom, reproject_xyz, stitch_xyz
from linecast._log import log_failure

MAX_ZOOM = 9  # the published pyramid's floor: ~300 m per pixel, plenty for a tint

# CC-BY credit for the built-up layer, kept terse so the footer's
# widest rung still fits an 80-column terminal
ATTRIBUTION = "GHSL © EC JRC"

# The published tileset (the linecast-tiles R2 bucket, behind its own
# domain and Cloudflare's cache); the environment variable always wins
# — point it elsewhere or set it empty to turn the layer off.
DEFAULT_URL = "https://linecast-tiles.ashuttleworth.com"

# decoded tiles, as maps.elevation keeps them: a pan decodes only what is new
_decoded = DecodeMemo(cap=16)


def enabled() -> bool:
    return bool(os.environ.get("LINECAST_BUILTUP_URL", DEFAULT_URL))


def _tile_url(z, x, y):
    base = os.environ.get("LINECAST_BUILTUP_URL", DEFAULT_URL).rstrip("/")
    return f"{base}/{z}/{x}/{y}.png"


def _fetch_tile(z, x, y, timeout=15):
    """Tile PNG bytes, disk-cached; a cached miss reads as None.

    Real tiles cache forever (the pyramid is content-stable), but empty
    misses expire after a month: a 404 usually means "nothing built
    here", yet it is also what a still-uploading or updated tileset
    says, and that kind of wrong answer shouldn't be permanent.
    """
    cpath = cache_dir("maps", f"builtup_{z}_{x}_{y}.png")
    try:
        if cpath.exists():
            data = cpath.read_bytes()
            if data:
                note_tile_use(cpath)  # so the sweep sees a tile still in use
                return data
            from linecast._cache import is_fresh
            if is_fresh(cpath.stat().st_mtime, 30 * 86400):
                return None  # zero bytes = cached "nothing built here"
    except OSError as exc:
        log_failure("cache", f"read of {cpath.name}", exc, fallback="refetching")
    url = _tile_url(z, x, y)
    try:
        data = fetch_bytes(url, timeout=timeout)
    except Exception as exc:
        miss = getattr(exc, "code", None) == 404 or isinstance(
            exc, FileNotFoundError) or "No such file" in str(exc)
        if not miss:
            log_failure("maps/builtup", f"tile {z}/{x}/{y} fetch", exc, url=url,
                        fallback="no tile")
            return None
        data = b""  # absence means zero; remember it
    try:
        cpath.parent.mkdir(parents=True, exist_ok=True)
        write_bytes_atomic(cpath, data)
    except OSError as exc:
        log_failure("cache", f"write of {cpath.name}", exc, fallback="not cached")
    return data or None


def builtup_grid(bbox: tuple[float, float, float, float], w: int, h: int,
                 timeout: float = 15, camera=None) -> list[list[int]]:
    """Built fraction 0-255 resampled to a w×h grid over `bbox`.

    Rows of ints; 0 where nothing is built or no tile answered.
    Nearest-neighbour is right here: the value is a fraction for a
    tint threshold, not a field to differentiate.

    A `camera` supplies the source bounds and the sample points, as it
    does for the elevation: the tint has to land on the same ground the
    hillshade under it does.
    """
    detail = bbox if camera is None else camera.scale_bbox
    z = pick_zoom(detail, w, MAX_ZOOM)

    def fetch(z_, x, y):
        data = _fetch_tile(z_, x, y, timeout)
        if data is None:
            return None
        try:
            return _decoded.get((z_, x, y), data, decode_rgba)
        except Exception as exc:
            log_failure("maps/builtup", f"tile {z_}/{x}/{y} decode", exc,
                        fallback="tile left empty")
            return None

    base = None
    if camera is None:
        _, _, rgba = reproject_xyz(fetch, bbox, w, h, z)
        grid = [[rgba[(row * w + col) * 4] if rgba[(row * w + col) * 4 + 3]
                 else 0 for col in range(w)] for row in range(h)]
    else:
        coverage = camera.bounds
        canvas, cw, ch, org_x, org_y, world = stitch_xyz(fetch, coverage, z)
        lo, inv, vals = _mercator_table(coverage[1], coverage[3])
        last = len(vals) - 2
        kx = world / 360.0
        x_off = (camera.lon0 + 180.0) * kx - org_x
        base = camera.base(w, h)
        grid = []
        for b_row in base:
            row = []
            for b in b_row:
                value = 0
                if b is not None:
                    t = (b[0] - lo) * inv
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
                    if 0.0 <= px < cw and 0.0 <= py < ch:
                        at = (int(py) * cw + int(px)) * 4
                        if canvas[at + 3]:
                            value = canvas[at]
                row.append(value)
            grid.append(row)
    # a light 3x3 mean before anyone thresholds it: the raw cells grade-
    # dither at settlement edges, and the smoothed field breaks into the
    # chunkier bounded regions a schematic map wants
    out = []
    for y in range(h):
        y0, y1 = max(0, y - 1), min(h - 1, y + 1) + 1
        row = []
        for x in range(w):
            if base is not None and base[y][x] is None:
                row.append(0)   # space: nothing is built there
                continue
            x0, x1 = max(0, x - 1), min(w - 1, x + 1) + 1
            n = s = 0
            for yy in range(y0, y1):
                for xx in range(x0, x1):
                    s += grid[yy][xx]
                    n += 1
            row.append(s // n)
        out.append(row)
    return out
