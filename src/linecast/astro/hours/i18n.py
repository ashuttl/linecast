"""The names the traditional hours go by, in each language.

The zmanim are transliterated in every language, as the Hebrew months
are, with the Hebrew itself kept for `--json`; candle lighting, which
is described rather than named, reads in each language's words. Latin
is Latin everywhere. The Edo hours keep their kanji in Japanese and
take the bell count and the animal's hour elsewhere, from the EDO_HOURS
table. The prayer names are transliterated, with Indonesian's own
spellings, as the Hijri months have theirs, Turkish's own names, İmsak
to Yatsı, as the Diyanet prints them, and Persian's, امساک to
نیمه\u200cشب شرعی, as Iranian timetables print them, each in its
language's PRAYERS table; sunrise, sunset, and the Ja'fari midnight
read in each language's own word where its table has none. Swahili
time reads in Swahili everywhere, as Latin does.

Each mark has a short name for the line under the chart and a full
name for `--json` and the help.
"""

from linecast._i18n import LocaleTable, has_text, lang_of, lookup

# key → (short, full, hebrew)
_ZMANIM = {
    "alot": ("alot", "alot hashachar", "עלות השחר"),
    "misheyakir": ("misheyakir", "misheyakir", "משיכיר"),
    "sunrise": ("sunrise", "sunrise", "הנץ החמה"),
    "shema": ("Shema", "sof zman Shema", "סוף זמן קריאת שמע"),
    "tefillah": ("Tefillah", "sof zman Tefillah", "סוף זמן תפילה"),
    "chatzot": ("chatzot", "chatzot", "חצות"),
    "mincha_gedola": ("mincha gedola", "mincha gedola", "מנחה גדולה"),
    "mincha_ketana": ("mincha ketana", "mincha ketana", "מנחה קטנה"),
    "plag": ("plag", "plag hamincha", "פלג המנחה"),
    "sunset": ("sunset", "sunset", "שקיעה"),
    "tzeit": ("tzeit", "tzeit hakochavim", "צאת הכוכבים"),
    "chatzot_halayla": ("chatzot halayla", "chatzot halayla", "חצות הלילה"),
}
# Candle lighting is described rather than named, so it reads in the
# language's words: key → (short key, full key) in the HOURS table, and
# the Hebrew.
_ZMAN_GLOSSES = {
    "candles": ("candles", "candle_lighting", "הדלקת נרות"),
}

# The Roman marks: key → (short, full). Latin in every language.
_ROMAN = {
    "hora_tertia": ("tertia", "hora tertia"),
    "hora_sexta": ("sexta", "hora sexta"),
    "hora_nona": ("nona", "hora nona"),
    "vigilia_secunda": ("vigilia II", "vigilia secunda"),
    "vigilia_tertia": ("vigilia III", "vigilia tertia"),
    "vigilia_quarta": ("vigilia IV", "vigilia quarta"),
}

# The Edo koku, by their keys in the EDO_HOURS table: each koku's short
# name under its key, and its full name, with the animal's hour, under
# the key and "_full". Japanese's are the kanji, which --json carries in
# every language.
EDO_HOURS = LocaleTable("EDO_HOURS")

# The prayers, by their keys in the PRAYERS table. A language whose
# table names sunrise, sunset, or the Ja'fari midnight as its prayer
# cards do reads them so; any other reads its own word for each. The
# Diyanet's İmsak is the Fajr time, so Turkish reads Fajr as İmsak
# unless the table lists a separate Imsak before it, when Fajr is
# Sabah, the morning prayer: its "fajr_after_imsak".
PRAYERS = LocaleTable("PRAYERS")
# The Arabic, for --json, in every language.
_PRAYERS_ARABIC = {
    "imsak": "الإمساك", "fajr": "الفجر", "sunrise": "الشروق", "dhuhr": "الظهر",
    "asr": "العصر", "maghrib": "المغرب", "isha": "العشاء", "sunset": "الغروب",
    "midnight": "منتصف الليل",
}

# The strings the hours line and the corner need beyond the names:
# "night" for the night hours, "in {dur}" for the countdown, and the
# unit the corner measures, "1h = 62m", where a system has its own,
# "fast" for the corner's count of a day of fasting, "iftar" for the
# meal that ends it, and "midnight",
# the Ja'fari midnight of the Iranian prayer table, in the language's
# own word where the prayers have no column of their own.
_HOURS_STRINGS = LocaleTable("HOURS")

# The sunrise and sunset marks read in the language's own words, since
# the line above the marks names them too; the rest are names.
_SUN_KEYS = {"sunrise": "sunrise", "sunset": "sunset"}


def hs(key, runtime, **kwargs):
    """A string of the hours line's own."""
    return lookup(_HOURS_STRINGS, key, lang_of(runtime), **kwargs)


def mark_name(system, key, runtime, short=False, hours=None):
    """The name of a mark in the display language. *hours* is the
    table the mark is from, where the name depends on its company."""
    lang = lang_of(runtime)
    if key in _SUN_KEYS and (system != "islamic" or not has_text(PRAYERS, key, lang)):
        from linecast.sunshine.i18n import sky_event
        return sky_event(_SUN_KEYS[key], runtime)
    if system == "islamic" and key == "midnight" and not has_text(PRAYERS, key, lang):
        return hs("midnight", runtime)
    if system == "halachic":
        if key in _ZMAN_GLOSSES:
            short_key, full_key, _hebrew = _ZMAN_GLOSSES[key]
            return hs(short_key if short else full_key, runtime)
        short_name, full, _hebrew = _ZMANIM[key]
        return short_name if short else full
    if system == "roman":
        short_name, full = _ROMAN[key]
        return short_name if short else full
    if system == "japanese":
        return lookup(EDO_HOURS, key if short else f"{key}_full", lang)
    if system == "islamic":
        if (key == "fajr" and hours is not None
                and any(m.key == "imsak" for m in hours.marks)
                and has_text(PRAYERS, "fajr_after_imsak", lang)):
            return lookup(PRAYERS, "fajr_after_imsak", lang)
        return lookup(PRAYERS, key, lang)
    return key


def mark_native(system, key):
    """The name in the tradition's own script, for `--json`: the Hebrew
    of a zman. None where the display name already is it."""
    if system == "halachic":
        return (_ZMANIM.get(key) or _ZMAN_GLOSSES[key])[2]
    if system == "japanese":
        return lookup(EDO_HOURS, key, "ja")
    if system == "islamic":
        return _PRAYERS_ARABIC[key]
    return None


def unit_name(system, runtime, night=False):
    """What the corner calls one of the system's hours: '1h', '1刻', or
    at Rome by night '1 vigilia'."""
    if system == "japanese":
        return hs("koku", runtime)
    if system == "roman" and night:
        return "1 vigilia"
    return "1h"


def reading_name(system, r, runtime):
    """The reading of a moment in the system's own terms: '4:20' of the
    halachic hours, 'night 4:20' after sunset; 'hora quarta'; '昼四つ半'."""
    if system == "roman":
        from linecast.astro.hours.roman import hour_name
        return hour_name(r, runtime)
    if system == "japanese":
        from linecast.astro.hours.wadokei import koku_name
        return koku_name(r, runtime)
    if system == "swahili":
        from linecast.astro.hours.swahili import moment, saa
        return saa(moment(r))
    clock = f"{r.index}:{int(r.fraction * 60):02d}"
    return f"{hs('night', runtime)} {clock}" if r.night else clock


def variant_name(system, variant):
    """What the table's opinion or method is called."""
    if system == "halachic":
        from linecast.astro.hours.zmanim import OPINION_NAMES
        return OPINION_NAMES.get(variant)
    if system == "islamic" and variant:
        from linecast.astro.hours.prayer_times import METHOD_SHORT
        method, _hyphen, school = variant.partition("-")
        name = METHOD_SHORT.get(method, method)
        return f"{name} · {school.capitalize()}" if school else name
    return variant
