"""Bake Messier objects from d3-celestial's BSD-licensed data.

    python scripts/build_sky_objects.py --from DIR

DIR holds messier.json and dsonames.json from
https://github.com/ofrohn/d3-celestial/tree/master/data .
Exclude M40/M73 (stars/asterisms) and M24 (a Milky Way star cloud already
in the background). Dimensions are arcminutes, coordinates J2000 degrees.

The names in other languages are d3-celestial's first, and Wikidata's
labels (CC0) behind them, matched by Messier number, for the languages
d3-celestial lacks and its gaps, as build_sky_catalogue.py does for the
stars and constellations. Wikidata's answer is kept in DIR as
wikidata_objects.csv, so a rerun is offline; delete it to ask again.
Traditional Chinese reads the Chinese names in the traditional
characters. The constellation names come from sky.json.gz, so bake the
catalogue first.
"""

import argparse
import csv
import gzip
import io
import json
import re
from pathlib import Path

from build_sky_catalogue import WIKIDATA_LANG, fetch_wikidata, traditional

DATA = Path(__file__).resolve().parent.parent / 'src/linecast/data'

# Labels are filed under the item for the object; its catalogue number
# is a P528 statement qualified by the Messier catalogue (Q14530).
QUERY = ("SELECT ?code ?lang ?l WHERE {{ ?item p:P528 [ ps:P528 ?code; pq:P972 wd:Q14530 ]; "
         "rdfs:label ?l . BIND(LANG(?l) AS ?lang) FILTER(?lang IN ({langs})) }}")

# The traditional form of each simplified character the Chinese object
# names use beyond those build_sky_catalogue.TRADITIONAL covers, in
# Taiwan's forms (戶, 奧). Each has one traditional form in these names;
# 后 (仙后座) and 系 (星系) are the same character in both scripts. Any
# other character passes through unchanged.
TRADITIONAL_OBJECTS = str.maketrans(
    "伦冲却哑团尘户枭盐状狮猎环纺铃链锤闪韦风鲸鳄鸭鹅鹰奥机",
    "倫衝卻啞團塵戶梟鹽狀獅獵環紡鈴鏈錘閃韋風鯨鱷鴨鵝鷹奧機",
)

# Where Wikidata's label is not the name the language's Wikipedia gives:
# keyed by language, then Messier number. An empty string keeps the
# English name.
OVERRIDES = {
    # Slovak Wikidata labels the Orion Nebula "Orión nebula"; Slovak
    # Wikipedia's article opens "Hmlovina Orión alebo Veľká hmlovina v
    # Orióne".
    'sk': {'M42': 'Hmlovina Orión'},
    # Irish Wikidata gives the Little Dumbbell M27's name, Réaltnéal an
    # Tromáin Lúith, and Irish Wikipedia has no article on it.
    'ga': {'M76': ''},
}


def wikidata_labels(src):
    """{Messier id: {Wikidata language: label}}."""
    langs = ', '.join(f'"{code}"' for code in sorted(set(WIKIDATA_LANG.values())))
    text = fetch_wikidata('wikidata_objects.csv', QUERY.format(langs=langs), src)
    out = {}
    for row in csv.DictReader(io.StringIO(text)):
        m = re.fullmatch(r'M\s*(\d+)', row['code'].strip())
        if m:
            out.setdefault(f'M{m.group(1)}', {})[row['lang']] = row['l']
    return out


def constellation_names():
    """Every constellation's name, Latin and in each language, folded."""
    sky = json.loads(gzip.decompress((DATA / 'sky.json.gz').read_bytes()))
    return {name.casefold() for c in sky['constellations']
            for name in (c['name'], *c['names'].values())}


def object_label(label, english, constellations):
    """A label as a chart would print it, or None where it is not a name:
    a designation or anything with a number in it (Messier 13, NGC 6205),
    the English name again, or a constellation's name, which would read as
    the constellation's label (Slovak and Romanian label the Andromeda
    Galaxy Andromeda). Wikidata writes a label in lower case where the
    language would mid-sentence (nebulosa do Caranguejo); a chart starts
    it with a capital, as the language's Wikipedia titles it."""
    text = re.sub(r'\s*\(.*?\)\s*$', '', label).strip()
    if not text or any(ch.isdigit() for ch in text) or text == english:
        return None
    if text.casefold() in constellations:
        return None
    return text[0].upper() + text[1:]


def bake(src):
    names = json.loads((src / 'dsonames.json').read_text())
    labels = wikidata_labels(src)
    constellations = constellation_names()
    records = []
    added = {}
    for feature in json.loads((src / 'messier.json').read_text())['features']:
        p = feature['properties']
        if p['type'] == 'pos':
            continue
        ident = feature['id']
        aliases = names.get(p['desig'], names.get(ident.replace('M', 'M '), {}))
        dims = [float(n) for n in p['dim'].split('x')]
        ra, dec = feature['geometry']['coordinates']
        name = aliases.get('name') or p['alt'] or ident
        local = {k: v for k, v in aliases.items() if k != 'name'}
        found = labels.get(ident, {})
        for lang, wd_lang in WIKIDATA_LANG.items():
            if lang in local:
                continue
            text = object_label(found[wd_lang], name, constellations) if wd_lang in found else None
            text = OVERRIDES.get(lang, {}).get(ident, text)
            if text:
                local[lang] = text
                added[lang] = added.get(lang, 0) + 1
        if 'zh' in local:
            text = object_label(traditional(local['zh']).translate(TRADITIONAL_OBJECTS),
                                name, constellations)
            if text:
                local['zh-Hant'] = text
                added['zh-Hant'] = added.get('zh-Hant', 0) + 1
        records.append(dict(id=ident, designation=p['desig'],
                            name=name,
                            aliases=[p['alt']] if p['alt'] else [],
                            names=local,
                            ra=ra % 360, dec=dec, mag=p['mag'], type=p['type'],
                            size=[dims[0], dims[-1]]))
    # Major-axis position angle east of celestial north: Hodge's M31 atlas,
    # https://ned.ipac.caltech.edu/level5/ANDROMEDA_Atlas/Hodge_intro.html
    # Other objects use circular schematic glows, without invented orientations.
    next(r for r in records if r['id'] == 'M31')['pa'] = 37.7
    out = DATA / 'sky-objects.json.gz'
    out.write_bytes(gzip.compress(json.dumps(records, ensure_ascii=False,
                                             separators=(',', ':')).encode(), mtime=0))
    print(f'{len(records)} deep-sky objects; {out.stat().st_size:,} bytes; names from '
          'Wikidata: ' + ', '.join(f'{lang} {n}' for lang, n in added.items()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--from', dest='src', type=Path, required=True)
    bake(parser.parse_args().src)
