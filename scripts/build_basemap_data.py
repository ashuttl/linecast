"""Build the vendored global basemap data file from Natural Earth GeoJSON.

Simplifies with Douglas-Peucker, rounds coordinates, and writes a compact
gzipped JSON consumed at runtime by linecast.radar.basemap.  Run once at
authoring time:

    NE_DIR=/path/to/geojson python3 scripts/build_basemap_data.py

Output: src/linecast/data/basemap.json.gz

The seven GeoJSON files named in main() come from the natural-earth-vector
repository's geojson/ folder.  The vendored file was built from commit
ca96624a (2 June 2022, version 5.2.0-pre), which is still master:

    https://raw.githubusercontent.com/nvkelso/natural-earth-vector/ca96624a56bd078437bca8184e78163e5039ad19/geojson/<name>.geojson

Natural Earth names its places and waters in 25 languages.  For the
languages linecast speaks that it has no column for (CITY_WIKIDATA), the
names are Wikidata's labels (CC0) for the item each feature's wikidataid
points to, and a water's name in any language may come from its label or
from the title of its article in that language's Wikipedia (water_names).
The labels and titles are asked for a thousand items at a time and kept
in NE_DIR as wikidata_labels.csv and wikipedia_titles.csv, so a rerun is
offline; delete them to ask again.  The same seven files and the same two
CSV files rebuild the file byte for byte.  The query service sometimes
cuts an answer short; one cut mid-row is refused, but one cut at a row's
end is not, so a fresh ask is worth making twice and comparing.
"""

import csv
import gzip
import io
import json
import math
import os
import re
import time
import unicodedata
import urllib.parse
import urllib.request

NE_DIR = os.environ.get("NE_DIR", ".")
OUT = os.path.join(os.path.dirname(__file__), "..", "src", "linecast",
                   "data", "basemap.json.gz")

# The languages linecast speaks that Natural Earth has no name column for,
# and the Wikidata label languages behind each, in order, as
# scripts/build_sky_catalogue.py asks for them: Norwegian is filed as
# Bokmål.  Latin is not yet a language linecast speaks; its names are
# carried for when it is.  It takes what Vicipaedia titles the place
# first (CITY_TITLES): Latin as the living working language Vicipaedia
# writes, modern places included, not an ancient name its usage has left.
CITY_WIKIDATA = {
    "th": ("th",), "ro": ("ro",), "da": ("da",), "no": ("nb",), "fi": ("fi",),
    "cs": ("cs",), "sk": ("sk",), "is": ("is",), "cy": ("cy",), "sw": ("sw",),
    "eo": ("eo",), "la": ("la",),
    "ca": ("ca",), "hr": ("hr",), "lv": ("lv",), "et": ("et",), "ga": ("ga",),
    "am": ("am",), "lt": ("lt",), "tl": ("tl",),
}
CITY_TITLES = ("la",)

# Natural Earth's own name columns on the water layers, by its suffixes.
# English is left out: the default name is already the English one, and
# name_en drops the hemisphere ("Pacific Ocean" for both halves).  So are
# Bengali and Hindi, which the cities carry but linecast does not speak.
# Urdu's cities are Natural Earth's too, so it is here and not among the
# languages whose places come from Wikidata.
NE_WATER_LANGS = (
    "ar", "de", "el", "es", "fa", "fr", "he", "hu", "id", "it", "ja", "ko",
    "nl", "pl", "pt", "ru", "sv", "tr", "uk", "ur", "vi", "zh", "zht",
)

# Every language a water is named in, and the Wikidata label languages
# behind each: the simplified and traditional Chinese scripts by their
# own codes before the plain one.
WATER_WIKIDATA = {
    **{lang: (lang,) for lang in NE_WATER_LANGS},
    "zh": ("zh-hans", "zh-cn", "zh"), "zht": ("zh-hant", "zh-tw", "zh-hk"),
    **CITY_WIKIDATA,
}

# The Wikipedia each language's titles are read from.
WIKIS = {lang: {"zht": "zh"}.get(lang, lang) for lang in WATER_WIKIDATA}

WIKIDATA = "https://query.wikidata.org/sparql"
WIKIDATA_CACHE = "wikidata_labels.csv"
TITLES_CACHE = "wikipedia_titles.csv"
USER_AGENT = "basemap-label-bake/1.0 (Python urllib)"

# whole world (lon_min, lat_min, lon_max, lat_max)
REGION = (-180.0, -90.0, 180.0, 90.0)

# Simplification tolerance in degrees.  Coastlines and lake shorelines (the
# drawn foreground) and borders share one density here; marine polygons are
# naming-only and never drawn, so they can be far coarser.  (The sister
# project blips keeps a finer EPS_COAST — the copies differ here, and in
# the water names and the Wikidata names, which only this copy adds.)
EPS_COAST = 0.012
EPS_BORDER = 0.012
EPS_MARINE = 0.05     # naming only, never drawn — can be much coarser

# keep only lakes at least this big (km^2) from the finer 1:10m set — a
# worldwide gain (Sebago is ~117, Moosehead ~340) without a flood of ponds
LAKE_MIN_KM2 = 40.0

# land is 1:10m too (see main); its floor sits near one scope dot (~1 km at
# approach zoom) so sub-dot islets that could never draw are dropped while
# every island you could actually see survives — the ones dotting a bay are
# the whole point of the finer coast
LAND_MIN_KM2 = 1.0


def _load(name):
    with open(os.path.join(NE_DIR, name)) as fh:
        return json.load(fh)["features"]


def _ask_wikidata(query):
    """The query service's answer to a SPARQL query, as CSV rows."""
    request = urllib.request.Request(
        WIKIDATA, data=urllib.parse.urlencode({"query": query}).encode(),
        headers={"Accept": "text/csv", "User-Agent": USER_AGENT})
    text = urllib.request.urlopen(request, timeout=300).read().decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(text)))
    # The service can cut a long answer short, mid-row ("http://www."),
    # which would lose the batch's last names without a word.
    if any(not re.fullmatch(r"http://www\.wikidata\.org/entity/Q\d+", row.get("item") or "")
           for row in rows):
        raise RuntimeError("Wikidata's answer was cut short; ask again")
    return rows


def _ask_items(ids, select, body, in_order=False):
    """Rows of `select` for `body`, a pattern about ?at, asked of the items
    a thousand at a time; an item merged into another since answers with
    the other's rows under the id that was asked for.  `in_order` has the
    service join in the order written, items first, which a pattern
    reaching through the Wikipedia articles needs to finish in time."""
    hint = 'hint:Query hint:optimizer "None" . ' if in_order else ""
    rows = []
    for i in range(0, len(ids), 1000):
        if i:
            time.sleep(5)
        values = " ".join(f"wd:{qid}" for qid in ids[i:i + 1000])
        rows += _ask_wikidata(f"SELECT {select} WHERE {{ {hint}VALUES ?item {{ {values} }} "
                              + body.replace("?at", "?item") + " }")
    found = {row["item"] for row in rows}
    merged = [q for q in ids if f"http://www.wikidata.org/entity/{q}" not in found]
    if merged:
        time.sleep(5)
        values = " ".join(f"wd:{qid}" for qid in merged)
        rows += _ask_wikidata(f"SELECT {select} WHERE {{ {hint}VALUES ?item {{ {values} }} "
                              "?item owl:sameAs ?at . " + body + " }")
    return rows


def _cached(name, columns, ask):
    """{qid: {column 1: column 2}} from NE_DIR/name, written by `ask` the
    first time."""
    path = os.path.join(NE_DIR, name)
    if not os.path.exists(path):
        rows = ask()
        with open(path, "w", encoding="utf-8", newline="") as fh:
            out = csv.DictWriter(fh, ("item", *columns), lineterminator="\n")
            out.writeheader()
            out.writerows(sorted(
                rows, key=lambda r: (int(r["item"].rsplit("Q", 1)[-1]), r[columns[0]])))
    found = {}
    with open(path, encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            qid = row["item"].rsplit("/", 1)[-1]
            found.setdefault(qid, {})[row[columns[0]]] = row[columns[1]]
    return found


def _by_number(qids):
    return sorted(qids, key=lambda q: int(q[1:]))


def wikidata_labels(city_qids, water_qids):
    """{qid: {wikidata lang: label}}: the cities' labels in the languages
    their names come from Wikidata in, and the waters' in every language,
    with English for both, so the kept answer shows which item each
    feature was joined to."""
    def ask(qids, codes):
        langs = ", ".join(f'"{code}"' for code in sorted({*codes, "en"}))
        return _ask_items(_by_number(qids), "?item ?lang ?l",
                          "?at rdfs:label ?l . BIND(LANG(?l) AS ?lang) "
                          f"FILTER(?lang IN ({langs}))")

    def ask_all():
        print(f"asking Wikidata for the labels of {len(city_qids | water_qids)} items")
        city = {code for codes in CITY_WIKIDATA.values() for code in codes}
        water = {code for codes in WATER_WIKIDATA.values() for code in codes}
        return ask(city_qids - water_qids, city) + ask(water_qids, city | water)
    return _cached(WIKIDATA_CACHE, ("lang", "l"), ask_all)


def wikipedia_titles(city_qids, water_qids):
    """{qid: {wiki: title}}: what each language's Wikipedia titles the
    waters' articles, and what Vicipaedia titles every place's."""
    def ask(qids, wikis):
        if not wikis:
            return []
        sites = " ".join(f"<https://{wiki}.wikipedia.org/>" for wiki in sorted(wikis))
        return [{"item": r["item"], "wiki": r["site"].split("//")[1].split(".")[0],
                 "title": r["title"]}
                for r in _ask_items(_by_number(qids), "?item ?site ?title",
                                    "?article schema:about ?at . ?article schema:isPartOf "
                                    f"?site . VALUES ?site {{ {sites} }} "
                                    "?article schema:name ?title .", in_order=True)]

    def ask_all():
        print(f"asking Wikidata for the Wikipedia titles of {len(city_qids | water_qids)} items")
        return (ask(city_qids - water_qids, set(CITY_TITLES))
                + ask(water_qids, set(WIKIS.values()) | set(CITY_TITLES)))
    return _cached(TITLES_CACHE, ("wiki", "title"), ask_all)


# Words a language's labels put before or after a place's name to say
# what kind of division it is, which a map leaves off, as the sky's build
# drops Hungarian's "csillagkép": (prefixes, suffixes), the longest first.
# Thai Wikipedia's เทศบาลนครเชียงใหม่ is the city municipality of เชียงใหม่,
# ประเทศสิงคโปร์ the country of สิงคโปร์, อำเภอ a district; Natural Earth
# joins Norway's towns to their municipalities ("Comuna Hamar", "Hamar
# Kommune"), some Chinese cities to a district (Welsh "Ardal Fuyang"),
# and some Tanzanian towns to their district ("Wilaya ya Tanga").  A word
# that tells a city from a country or state of the same name stays, as
# "City" does in English: Welsh "Dinas Kansas", Norwegian "Mexico by".
DIVISIONS = {
    "th": (("เทศบาลนคร", "เทศบาลเมือง", "เทศบาลตำบล", "ประเทศ", "จังหวัด",
            "อำเภอ", "มณฑล", "เขต"), ()),
    "ro": (("Comuna ",), ()),
    "da": ((), (" Kommune",)),
    "no": ((), (" kommune",)),
    "cy": (("Bwrdeistref ", "Ardal ", "Sir "), ()),
    "sw": (("Wilaya ya ", "Tarafa ya ", "Jimbo ya ", "Jimbo la ", "Mkoa wa "), ()),
    "la": (("Municipium ",), ()),
    # Estonian labels some Chinese cities by the romanised 市 ("Putian Shi"),
    # the Finnish towns as towns ("Oulu linn"), and Tokyo as its prefecture;
    # Catalan labels two places by their municipality or district
    # ("municipi de Cuauhtémoc"), Irish Taoyuan by its district ("Ceantar
    # Taoyuan"), and Tagalog Chlef by its province ("Lalawigan ng Chlef").
    # Tagalog's Lungsod ng, Irish Cathair, Catalan Ciutat de, and Amharic
    # ከተማ stay: nearly every one tells a city from a province, state, or
    # country of its name (Lungsod ng Okayama, Cathair Mheicsiceo).
    "ca": (("municipi de ", "Districte de "), ()),
    "et": ((), (" Shi", " linn", " prefektuur")),
    "ga": (("Ceantar ",), ()),
    "tl": (("Lalawigan ng ",), ()),
}

# A Latin title that is a state's style rather than the place's name, with
# the name in the genitive ("Principatus Monoeci"), is not used, so the
# label (Monoecus) is.
STATE_STYLES = {"la": ("Principatus ", "Regnum ", "Res publica ")}

# Nor is a label that names the division a town gives its name to, with
# the town's name in the genitive: Latvian "Ārendāles komūna", the
# municipality of Arendal (Natural Earth joins Norway's towns to their
# municipalities), Estonian "Hamari vald", Lithuanian "Jumeno miestas",
# the city of Yumen, and "Turfano prefektūra".  Taking the word off would
# leave the genitive, not the name, so the default name shows.
GENITIVE_DIVISIONS = {
    "lv": (" komūna", " pilsēta"),
    "et": (" vald", " suurvald"),
    "lt": (" miestas", " apskritis", " prefektūra"),
}

# The script each language's names are written in; a label with a letter
# from another is not the language's name for the place ("panama city fl"
# in Thai, a Greek omicron in an Esperanto "Tripolο").
SCRIPTS = {"th": "THAI", "am": "ETHIOPIC", **{lang: "LATIN" for lang in (
    "ro", "da", "no", "fi", "cs", "sk", "is", "cy", "sw", "eo", "la",
    "ca", "hr", "lv", "et", "ga", "lt", "tl")}}


def place_label(label, lang, default):
    """A Wikidata label as a map would print it, or None.  A trailing
    parenthesis disambiguates the article and is not part of the name
    ("พอร์ตแลนด์ (รัฐเมน)" is พอร์ตแลนด์), nor is a trailing ", country"
    where the default name has no comma ("กอมบี, ไนจีเรีย" is กอมบี, and
    Amharic "ሜሪዳ፣ እስፓንያ", with its own comma, is ሜሪዳ), nor a word for the
    kind of division (DIVISIONS).  A label with a digit in it is not a
    name, and neither is one with a letter outside the language's script
    (SCRIPTS)."""
    text = re.sub(r"\s*\(.*?\)\s*$", "", label).strip()
    comma = next((mark for mark in ",፣፥" if mark in text), None)
    if comma and "," not in default:
        text = text.split(comma)[0].strip()
    if text.startswith(STATE_STYLES.get(lang, ())):
        return None
    if text.endswith(GENITIVE_DIVISIONS.get(lang, ())):
        return None
    script = SCRIPTS.get(lang)
    if script and any(ch.isalpha() and not unicodedata.name(ch, "").startswith(script)
                      for ch in text):
        return None
    prefixes, suffixes = DIVISIONS.get(lang, ((), ()))
    for word in prefixes:
        if text.startswith(word) and len(text) > len(word):
            text = text[len(word):]
            break
    for word in suffixes:
        if text.endswith(word) and len(text) > len(word):
            text = text[:-len(word)]
            break
    if not text or any(ch.isdigit() for ch in text):
        return None
    return text


def wikidata_names(qid, default, labels, titles, ne_id=None):
    """{lang: name} from Wikidata's labels for the item, only where the
    name differs from the default one; none for a feature MISJOINED.  A
    language in CITY_TITLES takes its Wikipedia's title first."""
    if ne_id in MISJOINED:
        return {}
    found, wikis = labels.get(qid or "", {}), titles.get(qid or "", {})
    out = {}
    for lang, codes in CITY_WIKIDATA.items():
        candidates = [found[code] for code in codes if found.get(code)][:1]
        if lang in CITY_TITLES and wikis.get(WIKIS[lang]):
            candidates.insert(0, wikis[WIKIS[lang]])
        text = next((t for t in (place_label(c, lang, default) for c in candidates) if t), None)
        if text and text != default:
            out[lang] = text
    return out


# Features Natural Earth joins to another place's Wikidata item, so that
# every label names that other place, by ne_id: Pyongsan (38.3°N) to
# Pyongyang's, Bose (Baise) to Baicheng's, "Jianmen" (Tianmen, by its
# coordinates) to Jingmen's, and Jalal-Abad to an item now labelled
# Manas.  No Wikidata name is taken for them, so the default name shows.
# Natural Earth's own name columns carry the same mistakes (平壌 for
# Pyongsan in Japanese).
MISJOINED = {1159139161, 1159149783, 1159146993, 1159136459}


def _bbox_hit(coords):
    """Does any vertex of a (possibly nested) coord list fall in REGION+margin?"""
    minlon, minlat, maxlon, maxlat = REGION
    stack = [coords]
    while stack:
        c = stack.pop()
        if c and isinstance(c[0], (int, float)):
            lon, lat = c[0], c[1]
            if minlon <= lon <= maxlon and minlat <= lat <= maxlat:
                return True
        else:
            stack.extend(c)
    return False


def _dp(points, eps):
    """Douglas-Peucker simplify a list of [lon, lat]."""
    if len(points) < 3:
        return points
    # find point farthest from the line (first, last)
    x0, y0 = points[0]
    x1, y1 = points[-1]
    dx, dy = x1 - x0, y1 - y0
    denom = math.hypot(dx, dy) or 1e-12
    dmax, idx = 0.0, 0
    for i in range(1, len(points) - 1):
        px, py = points[i]
        # perpendicular distance to the segment
        d = abs(dy * px - dx * py + x1 * y0 - y1 * x0) / denom
        if d > dmax:
            dmax, idx = d, i
    if dmax > eps:
        # split AT the farthest point so it survives in the output (it is
        # the most significant vertex); it ends both halves' baselines and
        # left[:-1] dedupes the shared copy
        left = _dp(points[:idx + 1], eps)
        right = _dp(points[idx:], eps)
        return left[:-1] + right
    return [points[0], points[-1]]


def _simplify(points, eps):
    """Simplify a polyline OR closed ring.

    Plain Douglas-Peucker degenerates on a closed ring (first == last makes a
    zero-length baseline that collapses everything), so for rings we split at
    the vertex farthest from the start and simplify each half independently.
    """
    if len(points) >= 4 and points[0] == points[-1]:
        p0 = points[0]
        far = max(range(1, len(points) - 1),
                  key=lambda i: (points[i][0] - p0[0]) ** 2 + (points[i][1] - p0[1]) ** 2)
        head = _dp(points[:far + 1], eps)
        tail = _dp(points[far:], eps)
        return head[:-1] + tail
    return _dp(points, eps)


def _round(points, nd=3):
    return [[round(x, nd), round(y, nd)] for x, y in points]


def _lines(features, eps):
    out = []
    for ft in features:
        g = ft["geometry"]
        parts = ([g["coordinates"]] if g["type"] == "LineString"
                 else g["coordinates"] if g["type"] == "MultiLineString" else [])
        for coords in parts:
            if len(coords) < 2 or not _bbox_hit(coords):
                continue
            out.append(_round(_simplify([list(c) for c in coords], eps)))
    return out


def _feature_area_km2(ft):
    """Area of a feature's largest polygon, latitude-corrected — used to keep
    only real lakes/islands out of the dense 1:10m land and lake sets."""
    g = ft["geometry"]
    polys = ([g["coordinates"]] if g["type"] == "Polygon"
             else g["coordinates"] if g["type"] == "MultiPolygon" else [])
    best = 0.0
    for poly in polys:
        ring = poly[0]
        lat = sum(p[1] for p in ring) / len(ring)
        a = abs(sum(ring[i][0] * ring[i + 1][1] - ring[i + 1][0] * ring[i][1]
                    for i in range(len(ring) - 1))) / 2
        best = max(best, a * (111.32 ** 2) * math.cos(math.radians(lat)))
    return best


def _polys(features, eps, min_ring=6):
    out = []
    for ft in features:
        g = ft["geometry"]
        polys = ([g["coordinates"]] if g["type"] == "Polygon"
                 else g["coordinates"] if g["type"] == "MultiPolygon" else [])
        for poly in polys:
            if not _bbox_hit(poly):
                continue
            rings = []
            for ring in poly:
                simp = _round(_simplify([list(c) for c in ring], eps))
                if len(simp) >= min_ring:
                    rings.append(simp)
            if rings:
                out.append(rings)
    return out


# What a water's name in a language must say for it to be used: that it
# is water.  Natural Earth's lake layer drops the word for lake in most
# languages ("Supérieur", "Michigan"), and its other columns, Wikidata's
# labels, and Wikipedia's titles drop the word for gulf or sea in some
# (Russian "Мэн" for the Gulf of Maine, "Бали" for the Bali Sea), which
# leaves the name of a state, an island, or a region.  A name says it is
# water when it carries one of the language's words for a kind of water,
# matched as a word ("word"), at the end of a word for the compounding
# languages ("tail"), at the end or the start of the name for the scripts
# that write the word there ("end", "start"), or anywhere ("part").
WATER_WORDS = {
    "ar": ("part", "إنليت بحر بحيرة حوض خزان خليج خور ساوند شط قناة ليك محيط "
                   "مرجان مصب مضائق مضيق نهر"),
    "de": ("tail", "bai becken bodden bucht durchfahrt enge fjord fluss förde "
                   "golf haff kanal lagune meer ozean passage riff see "
                   "strasse straße strom sund talsperre"),
    "el": ("part", "διαυλ διωρυγ θαλασσ κολπ λιμν ορμος πορθμ ποταμ στεν "
                   "ταμιευτηρ υφαλ φιορδ ωκεαν"),
    "es": ("word", "albufera arrecife bahía barrera boca bocas caleta canal "
                   "cuenca embalse ensenada estrecho estuario fiordo golfo "
                   "lago lagos laguna lagunas mar mares océano pasaje paso "
                   "represa río seno"),
    "fa": ("part", "آبراه آبسنگ اقیانوس تنگه خلیج خور دریا رود لیک مخزن "
                   "مرجانی مرداب کانال"),
    "fr": ("word", "anse baie barrière bassin bras canal chenal crique "
                   "détroit estuaire fjord fleuve golfe lac lacs lagon lagune "
                   "mer océan passage pertuis rivière récif réservoir"),
    "he": ("part", "אגם אוקיינוס לגונה מאגר מיצר מפרץ מפרצ מצר נהר ערוץ פיורד "
                   "שונית תעלה תעלת"),
    "hu": ("tail", "csatorna fjord folyó lagúna medence szoros tava tenger "
                   "tengerek tározó tó zátony átjáró óceán öble öböl"),
    "id": ("word", "danau fjord fyord kanal karang laguna laut lautan "
                   "perairan samudera samudra selat sungai tasik teluk "
                   "terusan waduk"),
    "it": ("word", "bacino baia barriera bocche canale estuario fiordo fiume "
                   "golfo insenatura laghi lago laguna lagune mar mare oceano "
                   "passaggio seno serbatoio stretto"),
    "ja": ("end", "インレット サウンド チャンネル フィヨルド ベイ リーフ "
                  "入り江 入江 内海 峡 川 水道 江 池 河 沼 洋 海 海盆 湖 湾 "
                  "潟 瀬 瀬戸 灘 礁 航路 運河"),
    "ko": ("end", "강 걸프 내해 레이크 레저보어 리프 만 베이 베이슨 사운드 "
                  "석호 수로 스트레이트 씨 양 엔트란스 운하 인렛 저수지 채널 "
                  "초 패시지 피오르 피오르드 항로 해 해분 해역 해협 협만 호 "
                  "호수"),
    "nl": ("tail", "baai bekken bocht doorgang fjord golf haf inham kanaal "
                   "kreek lagune meer oceaan poort rif rivier sont straat wad "
                   "zee"),
    "pl": ("word", "basen bełt cieśnina cieśniny estuarium fiord fiordy "
                   "jeziora jezioro kanał laguna morza morze ocean przejście "
                   "przesmyk rafa rzeka sund wejście wrota zalew zatoka "
                   "zatoki zbiornik"),
    "pt": ("word", "angra açude bacia barreira baía canal enseada estreito "
                   "estuário fiorde golfo lago lagoa lagos laguna mar mares "
                   "oceano passagem recife represa reservatório rio"),
    "ru": ("word", "бассейн бей бухта водохранилище ворота гол губа залив "
                   "заливы инлет канал куль кёль лагуна лиман море моря нур "
                   "нуур озера озеро озёра океан пролив проливы протока "
                   "проход река риф саунд устье фиорд фьорд цо эстуарий"),
    "sv": ("tail", "bassäng bassängen bukt bukten damm dammen fjord fjorden "
                   "flod floden golf golfen hav havet kanal kanalen lagun "
                   "lagunen passage reservoar reservoaren rev revet sjö sjön "
                   "sund sundet vik viken älv älven"),
    "tr": ("word", "baraj barajı boğaz boğazı deniz denizi fiyordu fiyort "
                   "geçidi geçit göl gölü haliç havza havzası kanal kanalı "
                   "koy koyu körfez körfezi lagün lagünü nehir nehri okyanus "
                   "okyanusu resif resifi rezervuar rezervuarı ırmak ırmağı"),
    "uk": ("word", "басейн бей бухта водосховище ворота гол губа естуарій "
                   "затока канал куль лагуна лиман море моря нуур озера озеро "
                   "океан пролив протока прохід риф ріка річка саунд фьорд "
                   "фіорд інлет"),
    "vi": ("word", "biển bồn dương eo hồ kênh phá rạn sông vũng vịnh vụng đầm"),
    "zh": ("end", "小港 峡 峽 水库 水庫 水道 江 河 泻湖 洋 海 海道 湖 湾 潟湖 "
                  "澳 灣 盆 礁 航道 运河 運河 錯 错"),
    "th": ("start", "คลอง ช่องทาง ช่องแคบ ทะเล ทะเลสาบ ทางผ่าน ปากแม่น้ำ "
                    "ฟยอร์ด มหาสมุทร ลากูน อ่างเก็บน้ำ อ่าว แนวปะการัง แม่น้ำ "
                    "แอ่ง"),
    "ro": ("word", "bariera barieră bazinul canalul fiordul fluviul golf "
                   "golful golfulețul lac lacul lacurile laguna mare marea "
                   "mării ocean oceanul pasajul reciful rezervor rezervorul "
                   "râul strâmtoare strâmtoarea"),
    "da": ("tail", "bassin bugt bugten fjord fjorden flod floden golf golfen "
                   "hav havet kanal kanalen lagune reservoiret rev revet "
                   "stræde strædet sund sundet sø søen vig vigen"),
    "no": ("tail", "basseng bassenget bukt bukta bukten elv elva elven fjord "
                   "fjorden golf golfen hav havet kanal kanalen lagune "
                   "reservoar reservoaret rev revet sjø sjøen stred stredet "
                   "sund sundet vik vika viken"),
    "fi": ("tail", "allas joki järvi kanaali kanava laguuni lahti meri rauma "
                   "riutta salmi selkä vuono väylä"),
    "cs": ("word", "fjord jezera jezero kanál laguna moře nádrž oceán průliv "
                   "průplav pánev záliv zátoka útes úžina řeka"),
    "sk": ("word", "fjord jazero jazerá kanál lagúna more nádrž oceán panva "
                   "prieliv prieplav rieka záliv zátoka útes úžina"),
    "is": ("tail", "fjörður fjörðurinn flói flóinn haf hafið lón rif salt "
                   "sjór sjórinn skurður sund sundið vatn vatnið vogur vík"),
    "cy": ("word", "afon bae camlas cefnfor chefnfor cronfa culfor fae ffiord "
                   "forlyn fôr gamlas gefnfor gulfor gwlff llyn lyn mor "
                   "morlyn môr riff sianel swnt"),
    "sw": ("word", "bahari bwawa ghuba maziwa mfereji mlango mto ziwa"),
    "eo": ("word", "baseno fjordo golfeto golfo kanalo lago lagoj laguno "
                   "markolo maro maroj oceano rifo rivero"),
    "la": ("word", "aestuarium canalis fauces flumen fluvius freta fretum "
                   "lacus maria mare oceanus palus sinus stagnum"),
    # The languages added in November 2026, each list the words for a kind
    # of water in that language's Wikipedia titles for the seas, lakes,
    # gulfs, and straits Natural Earth names.  Irish takes the word's end,
    # so its mutated forms count ("An tAigéan", "An Mheánmhuir").
    "ca": ("word", "ansa badia barrera canal conca embassament estret fiord golf "
                   "llac llacuna mar oceà pas riu"),
    "hr": ("word", "greben jezero kanal more ocean prolaz rijeka tjesnac vrata "
                   "zaljev"),
    "lv": ("tail", "baseins ezers fjords jūra jūrasceļš lagūna līcis okeāns rifs "
                   "šaurums ūdenskrātuve"),
    "et": ("tail", "fjord järv jõgi laht meri ookean rahu veehoidla väil väin"),
    "ga": ("tail", "aigéan bá caolas loch muir mhuir murascaill pasáiste sceir"),
    "lt": ("word", "ežerai ežeras fjordas įlanka jūra lagūna nuras rifas sąsiauris "
                   "tvenkinys upė užutėkis vandenynas"),
    "tl": ("word", "bahura bambang dagat golpo golpong ilog karagatan karagatang "
                   "kipot lagusan lawa look"),
    "ur": ("word", "آبنائے بحر بحیرہ جھیل جھیلیں خلیج دریا دریائے رودبار شعب "
                   "کھاڑی گزرگاہ لیک"),
    "am": ("word", "ሀይቅ ሃይቅ ሐይቅ ባህረስላጤ ባህር ባሕር ሥላጤ ውቅያኖስ ወሽመጥ ወንዝ"),
}
WATER_WORDS["zht"] = WATER_WORDS["zh"]
# Hebrew's sea is a two-letter word, matched whole.
HEBREW_SEA = {"ים", "הים", "ימת"}
# A name in a Latin-script language may keep an English generic or the
# local one of the default name ("Long Island Sound" in German, "Lough
# Neagh", "Hulun Nuur"), and says it is water as well.
NAME_WATER_WORDS = {
    "bahía", "baia", "baie", "basin", "bay", "baía", "bight", "boca",
    "bögeni", "channel", "co", "cove", "danau", "embalse", "ensenada",
    "entrance", "estrecho", "estuary", "firth", "fjord", "fjorden", "gol",
    "golfe", "golfo", "guba", "gulf", "göl", "haff", "harbor", "harbour",
    "hu", "inlet", "jaure", "järvi", "ko", "kol", "kul", "köl", "lac", "lago",
    "lagoa", "lagoon", "laguna", "lake", "lakes", "laut", "loch", "lough",
    "meer", "nur", "nuur", "ocean", "ozero", "passage", "passages", "proliv",
    "reef", "represa", "reservoir", "rio", "river", "réservoir", "río", "sea",
    "see", "selat", "seno", "sjön", "sjø", "sound", "strait", "straits",
    "sund", "sundet", "teluk", "tonle", "tonlé", "tso", "vann", "vatn",
    "zaliv",
}
LATIN_SCRIPT = {"ca", "cs", "cy", "da", "de", "eo", "es", "et", "fi", "fr", "ga", "hr",
                "hu", "id", "is", "it", "la", "lt", "lv", "nl", "no", "pl", "pt", "ro",
                "sk", "sv", "sw", "tl", "tr", "vi"}


def _fold(text):
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def says_water(name, lang):
    """Whether `name` carries one of `lang`'s words for a kind of water."""
    mode, words = WATER_WORDS[lang]
    words = words.split()
    tokens = [t for t in re.split(r"[\s\-‐'’.,]+", name.lower()) if t]
    if lang in LATIN_SCRIPT and any(t in NAME_WATER_WORDS for t in tokens):
        return True
    if mode == "word":
        return any(t in words for t in tokens)
    if mode == "tail":
        return any(t.endswith(w) for t in tokens for w in words)
    if mode == "end":
        return name.endswith(tuple(words))
    if mode == "start":
        return name.startswith(tuple(words))
    if lang == "he" and HEBREW_SEA & set(name.split()):
        return True
    text = _fold(name) if lang == "el" else name
    return any(w in text for w in words)


def water_name(lang, candidates, title, default):
    """The first of `candidates` that is sound, or None.  A name is sound
    when it says it is water, or when it is exactly the title, with no
    parenthesis, of the water's article in the language's Wikipedia,
    which makes the name alone the water's there ("Босфор", but not
    "Мэн", whose article is "Мэн (залив)").  A trailing parenthesis is
    taken off a candidate first, so a label that needs it to say it is
    water is not used at all; and a name with a comma the default lacks
    is a qualified or inverted form ("Ronne, bahía") and is not used."""
    bare = title.strip() if title and "(" not in title else None
    for name in candidates:
        name = re.sub(r"\s*\(.*?\)\s*$", "", name or "").strip()
        if not name or ("," in name and "," not in default):
            continue
        if name == bare or says_water(name, lang):
            return name
    return None


def water_names(props, default, labels, titles):
    """{lang: name} for a water body, only where the name differs from the
    default one.  The candidates are Natural Earth's name_<lang> column,
    then Wikidata's label, then the Wikipedia title (`water_name`).  For
    simplified Chinese, Wikidata's zh-hans label comes first where Natural
    Earth's zh is its traditional name and the simplified label differs;
    the traditional ``zht`` is dropped where it equals ``zh``."""
    qid = props.get("wikidataid") or ""
    found, wikis = labels.get(qid, {}), titles.get(qid, {})
    out = {}
    for lang, codes in WATER_WIKIDATA.items():
        ne = (props.get(f"name_{lang}") or "").strip() if lang in NE_WATER_LANGS else ""
        wd = next((found[code] for code in codes if found.get(code)), "")
        title = wikis.get(WIKIS[lang])
        candidates = [title, wd] if lang in CITY_TITLES else [ne, wd, title]
        if lang == "zh" and ne:
            simplified = next((found[c] for c in ("zh-hans", "zh-cn") if found.get(c)), "")
            traditional = {(props.get("name_zht") or "").strip(), found.get("zh-hant", "")}
            if simplified and ne in traditional and simplified != ne:
                candidates.insert(0, simplified)
        name = water_name(lang, candidates, title, default)
        if name and name != default:
            out[lang] = name
    if out.get("zht") == out.get("zh"):
        out.pop("zht", None)
    return out


def _marine(features, eps, labels, titles):
    """[name, area_deg2, rings, names?] per named water body, smallest-first.

    Only used at runtime for point-in-polygon naming ("which water body is
    the view centre in?"), so simplification can be much coarser than the
    drawn layers.  All of a feature's rings (across MultiPolygon parts,
    exteriors and holes alike) are flattened into one list: even-odd ray
    casting over the lot gives correct containment.  Smallest-area-first
    ordering makes the first hit the most specific name (Gulf of Maine
    before North Atlantic Ocean).  The optional 4th element is the
    {lang: name} dict of `water_names`, read as a city's names are.
    """
    out = []
    for ft in features:
        # keep the plain name ("North Pacific Ocean" — name_en drops the
        # hemisphere), except a couple of all-caps entries ("INDIAN OCEAN")
        # where name_en has the clean casing
        name = (ft["properties"].get("name") or "").strip()
        if name.isupper():
            name = (ft["properties"].get("name_en") or name.title()).strip()
        if not name:
            continue
        names = water_names(ft["properties"], name, labels, titles)
        g = ft["geometry"]
        polys = ([g["coordinates"]] if g["type"] == "Polygon"
                 else g["coordinates"] if g["type"] == "MultiPolygon" else [])
        rings, area = [], 0.0
        for poly in polys:
            for i, ring in enumerate(poly):
                pts = [list(c) for c in ring]
                shoelace = abs(sum(
                    pts[j][0] * pts[j + 1][1] - pts[j + 1][0] * pts[j][1]
                    for j in range(len(pts) - 1))) / 2
                area += shoelace if i == 0 else -shoelace
                simp = _round(_simplify(pts, eps), 2)
                if len(simp) >= 4:
                    rings.append(simp)
        if rings:
            entry = [name, round(max(area, 0.0), 2), rings]
            if names:
                entry.append(names)
            out.append(entry)
    out.sort(key=lambda m: m[1])
    return out


def place_kept(ft):
    """Whether a populated place makes the list: 40,000 people or a capital."""
    minlon, minlat, maxlon, maxlat = REGION
    lon, lat = ft["geometry"]["coordinates"]
    if not (minlon <= lon <= maxlon and minlat <= lat <= maxlat):
        return False
    pr = ft["properties"]
    capital = "capital" in (pr.get("FEATURECLA") or "").lower()
    return int(pr.get("POP_MAX") or 0) >= 40000 or capital


def build_cities(features, labels, titles):
    """Extract [lon, lat, pop, name, translations?] entries from NE places.

    Uses the *full* ne_10m_populated_places set (not the _simple variant),
    because only the full set carries the NAME_<LANG> translation fields.
    Note the full set uses UPPERCASE property keys.  Each city gets an
    optional 5th element: a {lang: name} dict holding only the translations
    that actually differ from the default name, so Latin-script duplicates
    cost nothing.  The traditional-Chinese ``zht`` value is dropped when it
    equals the simplified ``zh`` value (they coincide for most places).
    Wikidata's labels (`wikidata_names`) follow Natural Earth's columns.

    The stored population is POP_MAX — the LandScan urban-agglomeration
    figure — only for a place that can answer for its agglomeration:
    NE's MEGACITY anchor, a city of a million in its own right, or a
    national capital.  Every other place stores POP_MIN, the city
    proper.  POP_MAX alone hands each satellite its whole metro (Irvine
    carries greater LA's 3.0M against 212k of its own), which put
    IRVINE in the caps register over Stockton and sorted it as the
    second-biggest city in California.  Anchors keep POP_MAX because
    the city proper undercounts exactly the places that matter most:
    San Francisco is 732k inside its own lines.
    """
    cities = []
    for ft in features:
        if not place_kept(ft):
            continue
        lon, lat = ft["geometry"]["coordinates"]
        pr = ft["properties"]
        pop_max = int(pr.get("POP_MAX") or 0)
        pop_min = int(pr.get("POP_MIN") or 0)
        fcla = pr.get("FEATURECLA") or ""
        anchor = (pr.get("MEGACITY") == 1 or pop_min >= 1_000_000
                  or fcla.startswith("Admin-0 capital"))
        pop = pop_max if anchor else min(pop_max, pop_min)
        name = pr.get("NAME") or "?"
        # NAME_<LANG> keys → {lang: value}, keeping only real differences
        tr = {k[5:].lower(): pr[k] for k in pr
              if k.startswith("NAME_") and pr[k] and pr[k] != name}
        if tr.get("zht") == tr.get("zh"):
            tr.pop("zht", None)
        # then Wikidata's, for the languages Natural Earth has no column for
        tr.update(wikidata_names(pr.get("WIKIDATAID"), name, labels, titles,
                                 pr.get("NE_ID")))
        entry = [round(lon, 3), round(lat, 3), pop, name]
        if tr:
            entry.append(tr)
        cities.append(entry)
    cities.sort(key=lambda c: -c[2])
    return cities


def main():
    # land polygons serve double duty at runtime: sea-mask fill AND coastline
    # strokes (ring outlines), so there is no separate coastline dataset to
    # drift out of alignment with the fill boundary.
    # 1:10m (not 1:50m), same as the lakes below: the coarse set made the sea
    # coast read blocky right next to the finer lakes — the whole world's
    # coastline carried fewer vertices than the lakes alone.  Area-filtered so
    # the finer set is a worldwide gain rather than a flood of islets; same
    # eps/min_ring as the lakes so coast and lake shorelines match fidelity.
    land = _polys([f for f in _load("ne_10m_land.geojson")
                   if _feature_area_km2(f) >= LAND_MIN_KM2],
                  eps=EPS_COAST, min_ring=4)
    # lakes carve holes in the land mask at runtime (NE land has none) and add
    # their own shoreline strokes, so they render as water like the sea. Same
    # eps/min_ring as land so the lake shorelines match coastline fidelity.
    # 1:10m (not 1:50m): the coarse set drops Sebago and Moosehead while
    # keeping Lake Winnipesaukee next door — area-filtered so the finer set
    # is a worldwide gain, not a flood of ponds.
    lakes = _polys([f for f in _load("ne_10m_lakes.geojson")
                    if _feature_area_km2(f) >= LAKE_MIN_KM2],
                   eps=EPS_COAST, min_ring=4)
    # state and province lines first, then countries: "states" counts the
    # first kind, so a wide view can leave them out
    states = _lines(_load("ne_50m_admin_1_states_provinces_lines.geojson"), eps=EPS_BORDER)
    borders = states + _lines(_load("ne_50m_admin_0_boundary_lines_land.geojson"), eps=EPS_BORDER)

    # 1:10m places (the 1:50m set is mostly capitals — it misses mid-size
    # cities like Portland, ME), filtered to keep the file reasonable
    places = [f for f in _load("ne_10m_populated_places.geojson") if place_kept(f)]
    seas = _load("ne_10m_geography_marine_polys.geojson")
    named_lakes = _load("ne_50m_lakes.geojson")
    city_qids = {f["properties"]["WIKIDATAID"] for f in places
                 if f["properties"].get("WIKIDATAID")}
    water_qids = {f["properties"]["wikidataid"] for f in seas + named_lakes
                  if f["properties"].get("wikidataid") and f["properties"].get("name")}
    labels = wikidata_labels(city_qids, water_qids)
    titles = wikipedia_titles(city_qids, water_qids)
    cities = build_cities(places, labels, titles)

    # named water bodies (gulfs, bays, seas, oceans) for the header's
    # "where am I" readout — naming only, never drawn.  Named inland lakes
    # join the list so the readout treats them as seas too ("Lake Superior");
    # unnamed lakes are dropped by tides.marine.  Re-sort so smallest-area-first
    # (most specific name) holds across the merged set.
    marine = (_marine(seas, eps=EPS_MARINE, labels=labels, titles=titles)
              + _marine(named_lakes, eps=EPS_MARINE, labels=labels, titles=titles))
    marine.sort(key=lambda m: m[1])

    data = {"region": list(REGION), "land": land, "lakes": lakes,
            "borders": borders, "states": len(states),
            "cities": cities, "marine": marine}
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    # mtime=0 keeps the archive byte-identical across rebuilds of same input.
    # ensure_ascii=False stores CJK/other translations as raw UTF-8 (smaller
    # gzipped than \uXXXX escapes); the runtime reader decodes UTF-8 explicitly.
    with gzip.GzipFile(OUT, "wb", compresslevel=9, mtime=0) as fh:
        fh.write(json.dumps(data, separators=(",", ":"),
                            ensure_ascii=False).encode("utf-8"))
    size = os.path.getsize(OUT)
    print(f"wrote {OUT} ({size // 1024} KB): "
          f"{len(land)} land polys, {len(lakes)} lake polys, "
          f"{len(borders)} border lines, {len(cities)} cities, "
          f"{len(marine)} water bodies")


if __name__ == "__main__":
    main()
