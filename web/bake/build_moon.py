"""The Moon's face and its relief, from the USGS mosaics of NASA's LRO data.

    python web/bake/build_moon.py

Writes web/data/moon.webp, the LROC wide-angle mosaic as brightness, and
web/data/moon-relief.webp, the slope of the ground from LOLA's altimetry:
the slope toward the east over the slope toward the north, 128 is level.
Each is 4096×2048, longitude −180…180 left to right, north at the top.
The sources are 6 GB and 2 GB; only the rows needed are read.
"""

import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from _net import each, get

BASE = "https://asc-pds-services.s3.us-west-2.amazonaws.com/mosaic/"
WAC = BASE + "Lunar_LRO_LROC-WAC_Mosaic_global_100m_June2013.tif"
WAC_W, WAC_H, WAC_START = 109164, 54582, 874303
LOLA = BASE + "Lunar_LRO_LOLA_DEM_Global_128ppd_v04.cub"
LOLA_W, LOLA_H, LOLA_START, TILE, LOLA_SCALE = 46080, 23040, 65536, 128, 0.5
W, H = 4096, 2048
RADIUS_M = 1737400.0
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "web/data"
CACHE = Path(os.environ.get("LINECAST_WEB_CACHE", OUT))


def face():
    taps = 4
    rows = [int((y + (k + 0.5) / taps) * WAC_H / H) for y in range(H) for k in range(taps)]

    def row(r):
        at = WAC_START + r * WAC_W
        line = np.frombuffer(get(WAC, at, at + WAC_W), np.uint8).astype(np.float32)
        edges = np.linspace(0, WAC_W, W + 1).astype(int)
        return np.add.reduceat(line, edges[:-1]) / np.diff(edges)
    grey = np.stack(each(row, rows, 32)).reshape(H, taps, W).mean(axis=1)
    np.save(CACHE / "wac.npy", grey)
    tone(grey)


def tone(grey):
    """The mosaic's detail over the bundled map's tone.

    The mosaic was taken with the Sun low near the poles, so it carries
    their shadows and a seam where two seasons meet. The terminal's own
    map, scripts/build_moon_albedo.py's, is brightness alone; the page
    casts its shadows from the relief. So the broad tone is the map's and
    the mosaic adds what is finer, less of it toward the poles.
    """
    bundled = Image.open(ROOT / "src/linecast/data/moon_albedo.png").convert("L")
    broad = np.asarray(bundled.resize((W, H), Image.BICUBIC)).astype(np.float32)
    wrap = np.concatenate([grey[:, -256:], grey, grey[:, :256]], axis=1)
    soft = Image.fromarray(wrap.astype(np.float32))
    soft = np.asarray(soft.resize((wrap.shape[1] // 8, H // 8), Image.BOX)
                      .resize((wrap.shape[1], H), Image.BICUBIC))[:, 256:-256]
    lat = np.abs(90 - (np.arange(H) + 0.5) * 180 / H)[:, None]
    weight = np.interp(lat, [0, 45, 65, 80], [0.8, 0.7, 0.35, 0.12])
    detail = np.clip(grey / np.maximum(soft, 8), 0.45, 1.8) ** weight
    out = np.clip(broad * detail * 0.93, 0, 255)
    Image.fromarray(out.astype(np.uint8)).save(OUT / "moon.webp", quality=78, method=6)


def relief():
    pool = 8
    across, down = LOLA_W // TILE, LOLA_H // TILE
    band = across * TILE * TILE * 2

    def strip(i):
        at = LOLA_START + i * band
        raw = np.frombuffer(get(LOLA, at, at + band, timeout=180), "<i2")
        lines = raw.reshape(across, TILE, TILE).transpose(1, 0, 2).reshape(TILE, LOLA_W)
        return (lines.reshape(TILE // pool, pool, LOLA_W // pool, pool)
                .astype(np.float32).mean(axis=(1, 3)) * LOLA_SCALE)
    dem = np.concatenate(each(strip, range(down), 12))
    # this map runs 0…360 east; turn it to −180…180 like the mosaic
    dem = np.roll(dem, dem.shape[1] // 2, axis=1)
    dem = np.asarray(Image.fromarray(dem).resize((W, H), Image.LANCZOS))
    lat = np.radians(90 - (np.arange(H) + 0.5) * 180 / H)[:, None]
    step = np.pi * RADIUS_M / H
    east = (np.roll(dem, -1, 1) - np.roll(dem, 1, 1)) / (2 * step * np.maximum(0.05, np.cos(lat)))
    north = np.zeros_like(dem)
    north[1:-1] = (dem[:-2] - dem[2:]) / (2 * step)
    # east over north in one grey image: colour would be subsampled
    enc = [np.clip(128 + 127 * np.sign(s) * np.sqrt(np.abs(s) / 0.6), 0, 255).astype(np.uint8)
           for s in (east, north)]
    Image.fromarray(np.concatenate(enc)).save(OUT / "moon-relief.webp", quality=50, method=6)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name in sys.argv[1:] or ("face", "relief"):
        {"face": face, "relief": relief}[name]()
