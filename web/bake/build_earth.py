"""The planet for the globe, inked with linecast's own terrain palette.

    PYTHONPATH=src python web/bake/build_earth.py

Stitches the AWS terrarium elevation tiles at zoom 5 into an
equirectangular grid and paints it as maps/paint.py does: the four
hypsometric ramps by Köppen climate, the bathymetric ramp, the lake tint,
glacier white. Writes to web/data/: earth.webp (8192×4096) and
earth-small.webp (4096×2048), the colour without any shading; relief.webp,
the slope of the ground (red east, green north, 128 level), which the
page lights; and lights.webp, the night side's cities.
"""

import gzip
import io
import json
import struct
import sys
import zlib
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from _net import each, get

Image.MAX_IMAGE_PIXELS = None
OUT = Path(__file__).resolve().parent.parent / "data"
DATA = Path(__file__).resolve().parents[2] / "src/linecast/data"
TILES = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/"
Z = 5


def mercator():
    n = 1 << Z

    def tile(xy):
        x, y = xy
        rgb = np.asarray(Image.open(io.BytesIO(get(f"{TILES}{Z}/{x}/{y}.png"))).convert("RGB"))
        r, g, b = (rgb[..., i].astype(np.float32) for i in range(3))
        return r * 256 + g + b / 256 - 32768
    tiles = each(tile, [(x, y) for y in range(n) for x in range(n)], 48)
    return np.concatenate([np.concatenate(tiles[y * n:(y + 1) * n], axis=1) for y in range(n)])


def equirect(merc, w, h):
    size = merc.shape[0]
    lat = np.radians(90 - (np.arange(h) + 0.5) * 180 / h)
    s = np.clip(np.sin(lat), -0.99627, 0.99627)
    ys = (0.5 - np.log((1 + s) / (1 - s)) / (4 * np.pi)) * size - 0.5
    y0 = np.clip(np.floor(ys).astype(int), 0, size - 2)
    f = np.clip(ys - y0, 0, 1)[:, None]
    grid = merc[y0] * (1 - f) + merc[y0 + 1] * f
    if w != size:
        grid = np.asarray(Image.fromarray(grid.astype(np.float32)).resize((w, h), Image.BILINEAR))
    return grid


def polygons(name, w, h, supersample=1):
    """Natural Earth's land or lakes as a mask, from the bundled basemap."""
    data = json.loads(gzip.decompress((DATA / "basemap.json.gz").read_bytes()))[name]
    img = Image.new("L", (w, h))
    draw = ImageDraw.Draw(img)
    for poly in data:
        for k, ring in enumerate(poly):
            pts = [((x + 180) / 360 * w, (90 - y) / 180 * h) for x, y in ring]
            if len(pts) > 2:
                draw.polygon(pts, fill=0 if k else 255)
    return np.asarray(img) > 0


def poles(elev):
    """The tiles stop at 85°; past them the last row would smear to the
    pole. North of there is deep sea, south of it the ice sheet."""
    h = elev.shape[0]
    lat = 90 - (np.arange(h) + 0.5) * 180 / h
    north = np.clip((lat - 83.5) / 1.4, 0, 1)[:, None]
    south = np.clip((-lat - 83.0) / 1.6, 0, 1)[:, None]
    elev = elev * (1 - north) + -3400.0 * north
    return elev * (1 - south) + 2700.0 * south


def grid(name, w, h, how):
    img = Image.open(DATA / name).convert("L").resize((w, h), how)
    return np.asarray(img)


def bands(e, stops):
    lims = np.array([m for m, _c in stops])
    inks = np.array([c for _m, c in stops], np.float32)
    return inks[np.clip(np.searchsorted(lims, e, side="right") - 1, 0, len(stops) - 1)]


def ramp(e, stops):
    lims = [m for m, _c in stops]
    inks = np.array([c for _m, c in stops], np.float32)
    return np.dstack([np.interp(e, lims, inks[:, i]) for i in range(3)])


def paint(elev):
    from linecast.maps import paint as inks
    from linecast.maps import style
    h, w = elev.shape
    land, lakes = polygons("land", w, h), polygons("lakes", w, h)
    # Ground the sea's surface would cover, the Dutch polders and Death
    # Valley, is land all the same.
    elev = np.where(land & (elev <= 0) & (elev > -450), 1.0, elev)
    family = grid("climate.png", w, h, Image.NEAREST)
    out = ramp(np.minimum(elev, 0), inks._BATHY_RAW)
    dry = elev > 0
    for i, stops in enumerate(inks._HYPSO_FAMILIES_RAW):
        # The terminal's bands are flat; here each eases into the next over
        # its last fifth, which reads as the same contour without a jagged edge.
        soft = []
        for (m0, c0), (m1, _c1) in zip(stops, stops[1:]):
            soft += [(m0, c0), (m0 + (m1 - m0) * 0.75, c0)]
        soft.append(stops[-1])
        where = dry & (family == i)
        out[where] = ramp(elev[where][:, None], soft)[:, 0]
    ice = (grid("glaciers.png", w, h, Image.BICUBIC) >= 128) & dry
    ice[int(h * (0.5 + 82.5 / 180)):] = True
    out[ice] = out[ice] * 0.12 + np.array(style._COVER_COLOR_RAW["ice"], np.float32) * 0.88
    out[lakes & ~ice] = inks._LAKE_FILL_RAW
    return out, elev


def slopes(elev, w, h):
    """East and north slope, stacked one over the other in one grey image,
    each the signed square root of rise over run at the texel's own scale."""
    e = np.asarray(Image.fromarray(np.maximum(elev, elev * 0.35)).resize((w, h), Image.BOX))
    lat = np.radians(90 - (np.arange(h) + 0.5) * 180 / h)[:, None]
    step = np.pi * 6371000.0 / h
    east = (np.roll(e, -1, 1) - np.roll(e, 1, 1)) / (2 * step * np.maximum(0.05, np.cos(lat)))
    north = np.zeros_like(e)
    north[1:-1] = (e[:-2] - e[2:]) / (2 * step)
    return np.concatenate([np.clip(128 + 127 * np.sign(s) * np.sqrt(np.abs(s) / 0.12), 0, 255)
                           for s in (east, north)]).astype(np.uint8)


def lights():
    raw = zlib.decompress((DATA / "night_lights.bin").read_bytes())
    w, h = struct.unpack(">II", raw[8:16])
    return Image.frombytes("L", (w, h), raw[16:16 + w * h])


def save(img, name, quality):
    img.save(OUT / name, quality=quality, method=6)
    print(name, img.size, f"{(OUT / name).stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    cache = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    if not (cache / "elev.npy").exists():
        np.save(cache / "elev.npy", equirect(mercator(), 8192, 4096).astype(np.float32))
    elevation = poles(np.load(cache / "elev.npy"))
    colour, elevation = paint(elevation)
    full = Image.fromarray(np.clip(colour, 0, 255).astype(np.uint8))
    save(full, "earth.webp", 82)
    save(full.resize((4096, 2048), Image.LANCZOS), "earth-small.webp", 82)
    save(Image.fromarray(slopes(elevation, 4096, 2048)), "relief.webp", 66)
    save(lights(), "lights.webp", 88)
