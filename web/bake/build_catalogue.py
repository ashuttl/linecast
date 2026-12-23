"""The sky, the lines on the map, the cities and the tide gauges, as JSON.

    python web/bake/build_catalogue.py NEAPS_JSON ALL_THE_CITIES_JSON

Repacks src/linecast/data for the page, in English, and adds two sets the
terminal fetches or geocodes over the network: NOAA's harmonic constants
for the United States, from @neaps/tide-database (dumped to NEAPS_JSON by
dump_stations.mjs), and GeoNames' places for the search, from
all-the-cities (dumped the same way).
"""

import base64
import gzip
import json
import math
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from linecast.tides import harmonic  # noqa: E402 - from this checkout

DATA = ROOT / "src/linecast/data"
OUT = ROOT / "web/data"


def load(name):
    return json.loads(gzip.decompress((DATA / name).read_bytes()))


def write(name, obj):
    path = OUT / name
    path.write_text(json.dumps(obj, ensure_ascii=False, separators=(",", ":")))
    print(f"{name}: {path.stat().st_size / 1e3:.0f} KB")


def pack(rows):
    """x, y, z as int16, magnitude ×10 and colour ×50 as int8: 8 bytes a star."""
    out = bytearray()
    for ra, dec, mag, bv in rows:
        c = math.cos(dec)
        small = [max(-128, min(127, round(v))) for v in (mag * 10, bv * 50)]
        out += struct.pack("<hhhbb", round(c * math.cos(ra) * 32767),
                           round(c * math.sin(ra) * 32767), round(math.sin(dec) * 32767), *small)
    return base64.b64encode(bytes(out)).decode()


def stars():
    bright = [(math.radians(ra / 100), math.radians(dec / 100), mag / 10, bv / 50)
              for ra, dec, mag, bv in struct.iter_unpack(
                  "<Hhbb", (DATA / "stars.bin").read_bytes())]
    raw = gzip.decompress((DATA / "stars-deep.bin.gz").read_bytes())
    size, = struct.unpack_from("<I", raw)
    deep = [(math.radians(ra / 1000), math.radians(dec / 1000), mag / 10, bv / 50)
            for ra, dec, mag, bv, _id in struct.iter_unpack("<IiBbI", raw[4 + size:])]
    deep.sort(key=lambda s: s[2])
    return {"stars": pack(bright)}, {"stars": pack(deep)}


def sky():
    s = load("sky.json.gz")
    names = {i: [proper, desig] for i, proper, desig, *_rest in s["names"]}
    cons = [[c["id"], c["name"], c["at"], c["lines"]] for c in s["constellations"]]
    objects = [[o["id"], o["name"], round(o["ra"], 3), round(o["dec"], 3), o["mag"],
                o["type"], o["size"]] for o in load("sky-objects.json.gz")]
    iau = {c["id"]: c["name"] for c in s["constellations"]}
    cultures = {}
    ids = {"anutan": "anutan", "belarusian": "belarusian", "blackfoot": "blackfoot",
           "boorong": "boorong", "bugis": "bugis", "chinese": "chinese",
           "chinese_contemporary": "chinese-modern", "hawaiian_starlines": "hawaiian",
           "indian": "indian", "japanese_moon_stations": "japanese", "mandar": "mandar",
           "maori": "maori", "mongolian": "mongolian", "norse": "norse", "romanian": "romanian",
           "ruelle": "ruelle", "sami": "sami", "siberian": "siberian", "tongan": "tongan",
           "tukano": "tukano", "western_SnT": "snt", "western_rey": "rey"}
    for c in load("cultures.json.gz"):
        lang = c["native_lang"]

        def pick(english, native, lang=lang):
            return (english or native) if lang else (native or english)
        figures = []
        for f in c["constellations"]:
            shown = iau.get(f.get("iau")) or pick(f["english"], f["native"])
            other = f["native"] if shown != f["native"] else f["english"]
            if shown:
                figures.append([shown, other if other != shown else "", f["at"], f["lines"]])
        cultures[ids[c["id"]]] = {
            "title": c["title"], "region": c["region"], "fallback": c["fallback"] in (True, "True"),
            "license": c["license"], "figures": figures,
            "stars": {k: pick(*v) for k, v in c["star_names"].items() if pick(*v)}}
    return {"names": names, "constellations": cons, "objects": objects}, cultures


def simplify(line, tol):
    """Douglas-Peucker on longitude and latitude."""
    if len(line) < 3:
        return line
    keep = [False] * len(line)
    keep[0] = keep[-1] = True
    stack = [(0, len(line) - 1)]
    while stack:
        a, b = stack.pop()
        (x0, y0), (x1, y1) = line[a], line[b]
        dx, dy = x1 - x0, y1 - y0
        n = math.hypot(dx, dy)
        far, at = 0.0, -1
        for i in range(a + 1, b):
            x, y = line[i]
            d = abs(dx * (y - y0) - dy * (x - x0)) / n if n > 1e-9 else math.hypot(x - x0, y - y0)
            if d > far:
                far, at = d, i
        if far > tol:
            keep[at] = True
            stack += [(a, at), (at, b)]
    return [p for p, k in zip(line, keep) if k]


def lines():
    """Coast, borders, states and lake shores as hundredths of a degree,
    each line a start and then steps."""
    base = load("basemap.json.gz")

    def enc(parts, tol, least=0.0):
        out = []
        for part in parts:
            xs, ys = [p[0] for p in part], [p[1] for p in part]
            if max(max(xs) - min(xs), max(ys) - min(ys)) < least:
                continue
            q = [(round(x * 100), round(y * 100)) for x, y in simplify(part, tol)]
            flat, px, py = [], 0, 0
            for x, y in q:
                flat += [x - px, y - py]
                px, py = x, y
            if len(flat) >= 4:
                out.append(flat)
        return out
    n = base["states"]
    rings = lambda polys: [r for p in polys for r in p]   # noqa: E731
    return {"coast": enc(rings(base["land"]), 0.02, 0.12),
            "borders": enc(base["borders"][n:], 0.015),
            "states": enc(base["borders"][:n], 0.02),
            "lakes": enc(rings(base["lakes"]), 0.02, 0.25)}


def labels():
    """The cities a map names, most important first."""
    cities = sorted(load("basemap.json.gz")["cities"], key=lambda c: -c[2])
    return [[c[4].get("en", c[3]), round(c[0], 2), round(c[1], 2), c[2]] for c in cities[:2600]]


def places(path):
    rows = json.loads(Path(path).read_text())
    english = {"US", "CA", "GB", "IE", "AU", "NZ", "IS", "NO", "FO"}
    keep = [r for r in rows if r[5] >= (3000 if r[2] in english else 20000)]
    keep.sort(key=lambda r: -r[5])
    return [[r[0], round(r[3], 3), round(r[4], 3), r[2], r[1], r[5]] for r in keep]


def tides(path):
    ticon = load("ticon.json.gz")
    # TICON's list, and the ones NOAA has that the tide machine knows besides
    names = list(ticon["constituents"])
    names += [n for n in harmonic.CONSTITUENTS if n not in names]
    index = {n: i for i, n in enumerate(names)}
    alias = {"LAM2": "LAMBDA2", "RHO": "RHO1", "SIG1": "SGM", "SIGMA1": "SGM", "EPS2": "EP2",
             "EPSILON2": "EP2", "NU2": "NU2", "MSF": "MSF"}
    out = []
    for (_id, name, region, _country, lat, lng, tz, datum, z0, amps, phases) in ticon["stations"]:
        where = region if region.lower() not in name.lower() else ""
        cons = [x for i, (a, p) in enumerate(zip(amps, phases)) if a for x in (i, a, p)]
        out.append([f"{name}, {where}" if where else name, round(lat, 3), round(lng, 3), tz,
                    datum, z0, "TICON-4", cons])
    for s in json.loads(Path(path).read_text()):
        cons, lost = [], 0.0
        for n, amp, phase in s["constants"]:
            i = index.get(alias.get(n.upper(), n.upper()))
            if i is not None and amp >= 0.002:
                cons += [i, round(amp * 1000), round(phase * 10)]
            elif i is None:
                lost += amp
        # NOAA adds up 120 constituents for a few shallow inlets such as Cook
        # Inlet, and the tide machine knows about forty of them; the page says so
        if len(cons) >= 12:
            out.append([s["name"], round(s["lat"], 3), round(s["lng"], 3), s["tz"], s["datum"],
                        round(s["z0"] * 1000), "NOAA", cons, *([1] if lost > 0.25 else [])])
    return {"constituents": names, "stations": out}


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    bright, deep = stars()
    write("stars.json", bright)
    write("stars-deep.json", deep)
    catalogue, cultures = sky()
    write("sky.json", catalogue)
    write("cultures.json", cultures)
    write("lines.json", lines())
    write("cities.json", labels())
    write("tides.json", tides(sys.argv[1]))
    write("places.json", places(sys.argv[2]))
    from PIL import Image
    Image.frombytes("L", (1080, 540), gzip.decompress(
        (DATA / "milkyway.bin.gz").read_bytes())).save(OUT / "milkyway.webp", quality=90, method=6)
