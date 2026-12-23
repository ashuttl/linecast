"""The world's weather, from NOAA's open buckets, for a page that cannot fetch it.

    python web/bake/build_weather.py [YYYYMMDDHH]

An artifact's page may not call Open-Meteo, so the forecast ships with it:
the latest GFS run on a half-degree grid every three hours for a week,
the last day of the GMGSI infrared mosaic for the globe's clouds, and the
last two hours of the MRMS radar mosaic. Everything is written as image
sheets under web/data/wx/, a frame to a tile, with index.json beside them.
Run it again and republish for fresh weather.

Needs numpy, pillow, eccodes, h5py.
"""

import gzip
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
from PIL import Image

from _net import each, get

GFS = "https://noaa-gfs-bdp-pds.s3.amazonaws.com/"
GMGSI = "https://noaa-gmgsi-pds.s3.amazonaws.com/"
MRMS = "https://noaa-mrms-pds.s3.amazonaws.com/"
OUT = Path(__file__).resolve().parent.parent / "data/wx"
HOURS = list(range(0, 169, 3))
COLS = 8

# name: (idx pattern, sheet width, value → 0…255)
FIELDS = {
    "t": (":TMP:2 m above ground:", 720, lambda k: (k - 273.15 + 65) * 2.125),
    "rh": (":RH:2 m above ground:", 360, lambda v: v * 2.55),
    "cloud": (":TCDC:entire atmosphere:", 360, lambda v: v * 2.55),
    "u": (":UGRD:10 m above ground:", 360, lambda v: 128 + v * 3),
    "v": (":VGRD:10 m above ground:", 360, lambda v: 128 + v * 3),
}


def listing(bucket, prefix, delimiter=""):
    out, marker = [], ""
    while True:
        xml = get(f"{bucket}?prefix={prefix}&delimiter={delimiter}&marker={marker}").decode()
        keys = re.findall(r"<Key>([^<]*)</Key>", xml)
        out += keys
        if "<IsTruncated>true" not in xml or not keys:
            return out
        marker = keys[-1]


def latest_run():
    now = datetime.now(timezone.utc)
    for back in range(0, 8):
        t = now - timedelta(hours=6 * back)
        t = t.replace(hour=t.hour // 6 * 6, minute=0, second=0, microsecond=0)
        key = f"gfs.{t:%Y%m%d}/{t:%H}/atmos/gfs.t{t:%H}z.pgrb2.0p50.f{HOURS[-1]:03d}.idx"
        if key in listing(GFS, key):
            return t
    sys.exit("no complete GFS run in the last two days")


def grib(data):
    import eccodes
    h = eccodes.codes_new_from_message(data)
    try:
        w, ht = eccodes.codes_get(h, "Ni"), eccodes.codes_get(h, "Nj")
        eccodes.codes_set(h, "missingValue", -9999.0)
        return eccodes.codes_get_values(h).reshape(ht, w)
    finally:
        eccodes.codes_release(h)


def message(url, lines, sizes, want):
    for i, line in enumerate(lines):
        if want(line):
            return grib(get(url, sizes[i], sizes[i + 1]))
    return None


def step(run, hour):
    url = f"{GFS}gfs.{run:%Y%m%d}/{run:%H}/atmos/gfs.t{run:%H}z.pgrb2.0p50.f{hour:03d}"
    lines = get(url + ".idx").decode().strip().split("\n")
    sizes = [int(line.split(":")[1]) for line in lines] + [None]
    when = ":anl:" if hour == 0 else f":{hour} hour fcst:"
    got = {}
    for name, (pattern, _w, _enc) in FIELDS.items():
        got[name] = message(url, lines, sizes,
                            lambda s, p=pattern: p in s and s.endswith(when))
    # The rate over the last three hours, from the bucket averages: a
    # six-hour bucket's second half is twice the whole less the first.
    # What falls is snow where the model says so.
    rate = None
    if hour:
        start = (hour - 1) // 6 * 6
        ave = message(url, lines, sizes, lambda s: ":PRATE:surface:" in s
                      and f":{start}-{hour} hour ave" in s)
        rate = (start, ave)
    snow = message(url, lines, sizes, lambda s: ":CSNOW:surface:" in s and s.endswith(when))
    print(".", end="", flush=True)
    return got, rate, snow


def roll(grid):
    """0…360 to −180…180, the pole row dropped so rows pair up."""
    return np.roll(grid, grid.shape[1] // 2, axis=1)[:360]


def sheet(frames, name, quality):
    h, w = frames[0].shape
    rows = -(-len(frames) // COLS)
    out = np.zeros((rows * h, COLS * w), np.uint8)
    for i, f in enumerate(frames):
        r, c = divmod(i, COLS)
        out[r * h:(r + 1) * h, c * w:(c + 1) * w] = np.clip(np.round(f), 0, 255)
    path = OUT / f"{name}.webp"
    Image.fromarray(out).save(path, quality=quality, method=6)
    back = np.asarray(Image.open(path).convert("L")).astype(int)
    print(f"{name}: {path.stat().st_size / 1e6:.2f} MB, rms error "
          f"{np.sqrt(np.mean((back - out) ** 2)):.2f}/255")


def halve(f):
    return f.reshape(f.shape[0] // 2, 2, f.shape[1] // 2, 2).mean(axis=(1, 3))


def forecast(run):
    steps = each(lambda h: step(run, h), HOURS, 16)
    print()
    jobs = []
    for name, (_p, width, enc) in FIELDS.items():
        frames = [enc(roll(got[name])) if got[name] is not None else None
                  for got, _r, _s in steps]
        # some fields have no analysis; the first forecast stands in
        frames = [f if f is not None else frames[i + 1] for i, f in enumerate(frames)]
        if width == 360:
            frames = [halve(f) for f in frames]
        jobs.append((frames, name, 86 if name == "cloud" else 90))
    # precipitation as the square root of the rate, so drizzle and downpour
    # both show, and beside it how much of a cell the model has as snow
    rain, white = [], []
    for i, (_got, rate, snow) in enumerate(steps):
        white.append(halve(roll(snow if snow is not None else np.zeros((361, 720)))) * 255)
        if rate is None or rate[1] is None:
            rain.append(None)
            continue
        start, ave = rate
        mm = ave * 3600
        if HOURS[i] - start == 6 and steps[i - 1][1][1] is not None:
            mm = 2 * mm - steps[i - 1][1][1] * 3600
        mm = np.clip(mm, 0, 40)
        mark = np.sqrt(mm / 16) * 255
        mark[mm < 0.04] = 0
        rain.append(roll(mark))
    global first_cover
    first_cover = halve(roll(steps[1][0]["cloud"])) * 2.55
    rain[0] = rain[0] if rain[0] is not None else rain[1]
    rain = [r if r is not None else np.zeros((360, 720)) for r in rain]
    jobs += [(rain, "rain", 86), (white, "snow", 60)]
    each(lambda job: sheet(*job), jobs, 4)
    return {"run": run.strftime("%Y-%m-%dT%H:%M:%SZ"), "hours": HOURS, "cols": COLS,
            "w": 720, "h": 360}


def clouds():
    """The last day of the infrared mosaic, every two hours, as opacity."""
    import io

    import h5py
    now = datetime.now(timezone.utc)
    keys = []
    for day in (now - timedelta(days=1), now):
        keys += [k for k in listing(GMGSI, f"GMGSI_LW/{day:%Y/%m/%d}/") if k.endswith(".nc")]
    keys = keys[-25::3]
    lat = 90 - (np.arange(1024) + 0.5) * 180 / 1024
    lon = -180 + (np.arange(2048) + 0.5) * 360 / 2048

    def frame(key):
        with h5py.File(io.BytesIO(get(GMGSI + key, timeout=120))) as f:
            data = np.asarray(f["data"]).squeeze().astype(np.float32)
            la, lo = np.asarray(f["lat"]), np.asarray(f["lon"])
        la1, lo1 = la[:, la.shape[1] // 2], lo[lo.shape[0] // 2]
        order = np.argsort(lo1)
        rows = np.interp(lat, la1[::-1], np.arange(len(la1))[::-1], left=-1, right=-1)
        cols = np.interp(lon, lo1[order], np.arange(len(lo1)), period=360)
        ok = rows >= 0
        r = np.clip(rows, 0, data.shape[0] - 1)
        img = Image.fromarray(data[:, order]).resize((2048, 1024 * 2), Image.BOX)
        img = np.asarray(img)
        ry = r * (img.shape[0] - 1) / (data.shape[0] - 1)
        cx = cols * (img.shape[1] - 1) / (data.shape[1] - 1)
        out = img[np.round(ry).astype(int)][:, np.round(cx).astype(int)]
        return np.where(ok[:, None], out, np.nan)
    frames = np.stack(each(frame, keys, 6))
    times = [re.search(r"_s(\d{12})", k).group(1) for k in keys]
    return opacity(frames), [datetime.strptime(t, "%Y%m%d%H%M") for t in times]


def opacity(ir):
    """Infrared brightness to how much of the sky is cloud, 0…1.

    Cold ground is as bright as low cloud, so each spot is measured from
    its own clearest hour of the day, or the clear end of its parallel
    where cloud sat all day.
    """
    from scipy.ndimage import gaussian_filter, gaussian_filter1d
    ir = np.where(ir >= 253, np.nan, ir)
    row = np.nanpercentile(np.where(np.isnan(ir), 255, ir), 12, axis=(0, 2))
    row = gaussian_filter1d(row, 12)[:, None]
    clear = np.nanmin(np.where(np.isnan(ir), 255, ir), axis=0)
    clear = gaussian_filter(np.clip(clear, row - 10, row + 34), 5)
    out = np.clip((np.nan_to_num(ir, nan=0) - clear - 12) / 95, 0, 1)
    return out ** 1.15


def cloud_sheet(run_cover):
    """The mosaic's frames, with the forecast model's cover where no
    geostationary satellite sees, past the 66th parallels."""
    frames, times = clouds()
    n, h, w = frames.shape
    lat = np.abs(90 - (np.arange(h) + 0.5) * 180 / h)[:, None]
    cap = np.clip((lat - 62) / 7, 0, 1)
    cover = np.asarray(Image.fromarray(run_cover.astype(np.float32)).resize((w, h), Image.BICUBIC))
    cover = np.clip(cover / 255, 0, 1) ** 1.6 * 0.75
    cols = 3
    rows = -(-n // cols)
    out = np.zeros((rows * h, cols * w), np.uint8)
    for i, f in enumerate(frames):
        r, c = divmod(i, cols)
        out[r * h:(r + 1) * h, c * w:(c + 1) * w] = (f * (1 - cap) + cover * cap) * 255
    Image.fromarray(out).save(OUT / "clouds.webp", quality=62, method=6)
    print(f"clouds: {n} frames, {(OUT / 'clouds.webp').stat().st_size / 1e6:.2f} MB")
    return {"times": [t.strftime("%Y-%m-%dT%H:%M:%SZ") for t in times], "cols": cols,
            "w": w, "h": h}


def radar():
    """Two hours of MRMS composite reflectivity, every ten minutes."""
    now = datetime.now(timezone.utc)
    path = "CONUS/MergedReflectivityQCComposite_00.50/"
    keys = []
    for day in (now - timedelta(days=1), now):
        keys += [k for k in listing(MRMS, f"{path}{day:%Y%m%d}/") if k.endswith(".gz")]
    stamp = {datetime.strptime(k[-24:-9], "%Y%m%d-%H%M%S"): k for k in keys}
    last = max(stamp)
    picks = [min(stamp, key=lambda t, m=m: abs(t - (last - timedelta(minutes=m))))
             for m in range(120, -1, -10)]

    def frame(t):
        dbz = grib(gzip.decompress(get(MRMS + stamp[t], timeout=120)))
        # 0.01° to 0.04°: the strongest echo in each block
        h, w = dbz.shape
        return dbz[:h // 4 * 4, :w // 4 * 4].reshape(h // 4, 4, w // 4, 4).max(axis=(1, 3))
    frames = each(frame, picks, 6)
    cols = 4
    h, w = frames[0].shape
    rows = -(-len(frames) // cols)
    out = np.zeros((rows * h, cols * w), np.uint8)
    for i, f in enumerate(frames):
        r, c = divmod(i, cols)
        # 5 dBZ and up, in 2.5 dBZ steps
        out[r * h:(r + 1) * h, c * w:(c + 1) * w] = np.where(
            f >= 5, np.clip((f - 5) / 2.5 + 1, 1, 28), 0).astype(np.uint8)
    img = Image.fromarray(out * 9)
    img.save(OUT / "radar.png", optimize=True)
    print(f"radar: {len(frames)} frames {w}x{h}, {(OUT / 'radar.png').stat().st_size / 1e6:.2f} MB")
    return {"times": [t.strftime("%Y-%m-%dT%H:%M:%SZ") for t in picks], "cols": cols,
            "w": w, "h": h, "bbox": [-130, 20, -60, 55]}


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    index = {}
    run = (datetime.strptime(sys.argv[1], "%Y%m%d%H").replace(tzinfo=timezone.utc)
           if len(sys.argv) > 1 else latest_run())
    print("GFS", run)
    index["gfs"] = forecast(run)
    index["radar"] = radar()
    index["clouds"] = cloud_sheet(first_cover)
    (OUT / "index.json").write_text(json.dumps(index))
