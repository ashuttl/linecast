"""Every display language appears in every table of sky names, or is
listed here with the reason it has none. A language may lack the name
of one star or pattern, since it takes only names its own sources use;
what this catches is a language missing from a whole table, so that a
language added to LANGUAGES does not silently get no names at all."""

import gzip
import json

from linecast._i18n import LANGUAGE_CODES
from linecast._paths import data_path
from linecast.sky.asterisms import ASTERISMS

# The languages with no names in a table, and why. English is the
# names' own language and is never listed. When a language gains a
# name, its entry comes out.
ACCEPTED = {
    "asterisms": {
        "sw": "No Swahili source names an asterism.",
        "la": "No Latin asterism name has been sourced yet (Vicipaedia, or Plaustrum and "
              "Septentriones for the Big Dipper from the classical authors).",
        "ur": "Urdu Wikipedia has no article on an asterism; its دب اکبر describes the "
              "Big Dipper's seven stars but gives them no name of their own.",
        "am": "No Amharic source found names an asterism (am.wikipedia has no article on "
              "the Big Dipper, Orion or the Pleiades).",
    },
    "constellations": {
        "id": "Indonesian astronomers write the Latin names (langitselatan.com), and "
              "Indonesian Wikipedia's list of the constellations gives them in Latin.",
        "la": "The IAU names are Latin already.",
        "ca": "The catalogue was baked before Catalan was a display language; Wikidata has "
              "Catalan labels (Ossa Major, Orió, Cigne) for the next bake to read.",
        "hr": "The catalogue was baked before Croatian was a display language; Wikidata has "
              "Croatian labels (Veliki medvjed, Labud, Škorpion) for the next bake to read.",
        "lv": "The catalogue was baked before Latvian was a display language; Wikidata has "
              "Latvian labels (Lielais Lācis, Orions, Gulbis) for the next bake to read.",
        "et": "The catalogue was baked before Estonian was a display language; Wikidata has "
              "Estonian labels (Suur Vanker, Kiil, Väike Lõvi) for the next bake to read.",
        "ga": "The catalogue was baked before Irish was a display language; Wikidata has "
              "Irish labels (an Béar Mór, An Reithe, an Cúpla) for the next bake to read.",
        "ur": "The catalogue was baked before Urdu was a display language; Urdu Wikipedia "
              "has the constellations (دب اکبر، جبار، اسد) for the next bake to read.",
        "am": "The catalogue was baked before Amharic was a display language; am.wikipedia "
              "has no article on Ursa Major, Orion or Crux, so a bake may find few labels.",
        "lt": "The catalogue was baked before Lithuanian was a display language; Lithuanian "
              "Wikipedia names the constellations (Didieji Grįžulo Ratai, Orionas, Gulbė) for "
              "the next bake to read.",
        "tl": "The catalogue was baked before Filipino was a display language; Wikidata's "
              "Tagalog labels are few (Ursa Mayor, Orion) and mostly the Latin names.",
    },
    "stars": {
        "id": "Indonesian Wikipedia titles the stars by their IAU names or Bayer letters.",
        "sw": "Swahili keeps the IAU star names until a source names one (STARS.md).",
        "la": "The IAU star names are the ones Latin astronomy writes; the catalogue was not "
              "baked with Latin labels.",
        "ca": "The catalogue was baked before Catalan was a display language (Wikidata has "
              "Sírius).",
        "hr": "The catalogue was baked before Croatian was a display language; Wikidata's "
              "Croatian labels are mostly the IAU names (Sirius, Betelgeuse).",
        "lv": "The catalogue was baked before Latvian was a display language (Wikidata has "
              "Sīriuss).",
        "et": "The catalogue was baked before Estonian was a display language (Wikidata has "
              "Siirius).",
        "ga": "The catalogue was baked before Irish was a display language (Wikidata has "
              "Sirius as it stands).",
        "ur": "The catalogue was baked before Urdu was a display language.",
        "am": "The catalogue was baked before Amharic was a display language; am.wikipedia "
              "has no article on Sirius or Polaris.",
        "lt": "The catalogue was baked before Lithuanian was a display language (Lithuanian "
              "Wikipedia has Sirijus, Denebas, Altayras).",
        "tl": "The catalogue was baked before Filipino was a display language; Wikidata's "
              "Tagalog labels are the IAU names (Sirius).",
    },
    "deep_sky": {
        "sw": "Swahili takes only sourced names, and none is sourced for a Messier object.",
        "ca": "The deep-sky objects were baked before Catalan was a display language (Wikidata "
              "has Gran galàxia d'Andròmeda).",
        "hr": "The deep-sky objects were baked before Croatian was a display language "
              "(Wikidata's label for M31 is Messier 31, which the bake would not take as a name).",
        "lv": "The deep-sky objects were baked before Latvian was a display language (Wikidata "
              "has Andromedas galaktika).",
        "et": "The deep-sky objects were baked before Estonian was a display language "
              "(Wikidata has Andromeeda galaktika).",
        "ga": "The deep-sky objects were baked before Irish was a display language (Wikidata "
              "has Réaltra Andraiméide).",
        "ur": "The deep-sky objects were baked before Urdu was a display language.",
        "am": "The deep-sky objects were baked before Amharic was a display language; "
              "am.wikipedia names the Milky Way (ሚልኪ ዌይ) but no Messier object.",
        "lt": "The deep-sky objects were baked before Lithuanian was a display language "
              "(Lithuanian Wikipedia has Sietynas, Andromedos ūkas).",
        "tl": "The deep-sky objects were baked before Filipino was a display language "
              "(Wikidata has Galaksiyang Andromeda).",
    },
}


def _tables():
    """{table: [{lang: name}, …]} for each set of names the sky shows."""
    sky = json.loads(gzip.decompress((data_path() / "sky.json.gz").read_bytes()))
    objects = json.loads(gzip.decompress((data_path() / "sky-objects.json.gz").read_bytes()))
    return {
        "asterisms": [a["names"] for a in ASTERISMS],
        "constellations": [c["names"] for c in sky["constellations"]],
        "stars": [rest[0] for _index, _proper, _desig, *rest in sky["names"] if rest],
        "deep_sky": [o["names"] for o in objects],
    }


def test_every_language_has_names_in_every_table_or_a_reason():
    languages = set(LANGUAGE_CODES) - {"en"}
    for table, records in _tables().items():
        named = {lang for names in records for lang in names}
        without = languages - named
        accepted = set(ACCEPTED[table])
        assert without == accepted, (
            f"{table}: no names and no reason: {sorted(without - accepted)}; "
            f"listed but named now: {sorted(accepted - without)}")


def test_asterism_names_are_keyed_by_display_language():
    # A misspelled code ("zh_Hant", "nb") would never be read.
    languages = set(LANGUAGE_CODES) - {"en"}
    for asterism in ASTERISMS:
        assert set(asterism["names"]) <= languages, asterism["name"]
