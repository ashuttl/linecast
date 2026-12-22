"""Bake the globe's stitched world canvases for the wheel.

The orthographic globe samples a whole-world mosaic of terrarium
elevation tiles at zoom 1, 2 or 3 depending on terminal height.  The
tiles are immutable, so the stitched canvas is too — baking it at
release time means a fresh install draws its first globe with no
network and no PNG unfiltering at all.  Zoom 3 is left out on
purpose: its 7.5 MB would serve only very tall terminals, which
stitch and cache it locally on first use instead.

They are averaged here from the tiles of zoom 4, and not taken from
the source's own zoom 1 and 2.  Those are reduced with a filter that
overshoots at a cliff, and the edge of a continental shelf is the
tallest there is: the sea southeast of Cape Cod came out a hundred
meters above the water.

    uv run scripts/build_globe_canvas.py

Writes src/linecast/data/globe_canvas_{1,2}.bin (the same format
maps.globe._canvas_load reads from the user cache: zlib over a ">5I"
header — canvas w/h, world-pixel origin x/y, world size — followed
by raw RGBA).  Both files are committed; this script reruns only if
the terrarium source data ever does.
"""

import struct
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from linecast.maps.elevation import _fetch_tile
from linecast.maps.globe import _MERCATOR_LAT
from linecast._png import decode_rgba
from linecast._xyz import stitch_xyz

ZOOMS = (2, 1)
SOURCE_ZOOM = 4
OUT_DIR = Path(__file__).resolve().parent.parent / "src/linecast/data"


def world_meters(z):
    """The world's elevations at zoom `z`, a list of floats per row."""
    missed = []

    def fetch(z_, x, y):
        data = _fetch_tile(z_, x, y, timeout=30)
        if data is None:
            missed.append((z_, x, y))
            return None
        return decode_rgba(data)

    bbox = (-180.0, -_MERCATOR_LAT, 180.0, _MERCATOR_LAT)
    canvas, cw, ch, _org_x, _org_y, world = stitch_xyz(fetch, bbox, z)
    if missed:
        sys.exit(f"z{z}: {len(missed)} tiles missing ({missed[:4]}…) — "
                 "a baked canvas must be complete; try again")
    assert cw == ch == world
    rows = []
    for y in range(ch):
        row = canvas[y * cw * 4:(y + 1) * cw * 4]
        rows.append([r * 256 + g + b / 256.0 - 32768.0
                     for r, g, b in zip(row[0::4], row[1::4], row[2::4])])
    return rows


def halve(rows):
    """The mean of every two by two."""
    return [[(a + b + c + d) / 4.0
             for a, b, c, d in zip(up[0::2], up[1::2], down[0::2], down[1::2])]
            for up, down in zip(rows[0::2], rows[1::2])]


def terrarium(rows):
    """RGBA, to the whole meter, with land and water left on their own
    sides of zero.  The averages' fractions would be noise to deflate:
    zoom 2 is 1.9 MB without them and 2.8 with."""
    out = bytearray()
    for row in rows:
        for m in row:
            v = (max(1, round(m)) if m > 0.0 else round(m)) + 32768
            out += bytes((v >> 8, v & 0xFF, 0, 255))
    return bytes(out)


def main():
    rows = world_meters(SOURCE_ZOOM)
    at = SOURCE_ZOOM
    for z in ZOOMS:
        while at > z:
            rows, at = halve(rows), at - 1
        size = len(rows)
        blob = struct.pack(">5I", size, size, 0, 0, size) + terrarium(rows)
        out = OUT_DIR / f"globe_canvas_{z}.bin"
        out.write_bytes(zlib.compress(blob, 9))
        print(f"z{z}: {size}x{size} → {out.name}, "
              f"{out.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
