"""Clock times as text: the compact forms the charts and headers use, and
the hour as each language writes it in a sentence.

A chart's axis says "6a" or "06", a header "2:14p" or "14:14"; the
forecast in words says "around 3pm", "gegen 15 Uhr" or "klo 15", and
Swahili, Amharic and Hong Kong Chinese count the hours their own way."""

from datetime import datetime

from linecast._i18n import base_language


def fmt_time(hours, use_24h=False):
    """Format decimal hours as h:MMa/p, or HH:MM on a 24-hour clock."""
    # A sunrise the evening before, far enough north, is a negative hour
    hours %= 24
    h = int(hours)
    m = int((hours % 1) * 60)
    if use_24h:
        return f"{h:02d}:{m:02d}"
    h12 = h % 12 or 12
    return f"{h12}:{m:02d}{'a' if h < 12 else 'p'}"


def fmt_hour(h, use_24h=False):
    """Format hour as compact label: 6a, 12p (12h) or 06, 14 (24h)."""
    h = h % 24
    if use_24h:
        return f"{h:02d}"
    if h == 0:
        return "12a"
    if h == 12:
        return "12p"
    if h < 12:
        return f"{h}a"
    return f"{h - 12}p"


# The 24-hour hour as each language writes it in running text: "around
# 15:00", "gegen 15 Uhr", "omkring kl. 15", "noin klo 15", "verso le 15",
# "15시경", "15时左右".  French, Portuguese and Vietnamese write "15h".
_HOUR_24 = {
    "en": "{h:02d}:00", "cy": "{h:02d}:00", "ga": "{h:02d}:00", "nl": "{h}\u00a0uur",
    "eo": "{h:02d}:00",
    "tr": "{h:02d}:00", "sw": "{h:02d}:00", "la": "{h:02d}:00",
    # Without the leading zero in running text: "около 9:00", "kolem 9:00"
    "pl": "{h}:00", "cs": "{h}:00", "sk": "{h}:00", "ru": "{h}:00", "uk": "{h}:00",
    "el": "{h}:00",
    "ro": "{h}:00",
    "de": "{h}\u00a0Uhr", "it": "{h}", "da": "kl.\u00a0{h}", "no": "kl.\u00a0{h}",
    "sv": "kl.\u00a0{h}", "is": "kl.\u00a0{h}", "fi": "klo\u00a0{h}", "id": "pukul\u00a0{h:02d}.00",
    "ja": "{h}時", "ko": "{h}시", "zh": "{h}时", "zh-Hant": "{h}時", "th": "{h:02d}.00\u00a0น.",
    # French spaces the h, as Météo-France and Environment Canada write
    # it: "18 h".  The spaces are unbreakable, so a paragraph never parts
    # an hour from its word for it.
    "fr": "{h}\u00a0h",
    # Estonian names the hour with kell, as ilmateenistus.ee and the
    # Institute of the Estonian Language write it: "umbes kell 15".
    "et": "kell\u00a0{h}",
    # Catalan writes the hour with its symbol, as the IEC sets it: "cap a
    # les 15 h", "a la 1 h", one o'clock by the "_one" templates.
    "ca": "{h}\u00a0h",
    # Croatian too, as Hrvatski pravopis allows the symbol after the hour:
    # "oko 15 h", "do 1 h".
    "hr": "{h}\u00a0h",
    # Latvian names the hour with its abbreviation, as a forecast or a
    # timetable writes it: "ap plkst. 15", "līdz plkst. 21".
    "lv": "plkst.\u00a0{h}",
    # Spanish and Portuguese drop the leading zero in running text: "hacia
    # las 9:00", "por volta das 9h".  One o'clock takes the singular
    # article ("hacia la 1:00", "por volta da 1h"), by the "_one" forms of
    # the templates.
    "es": "{h}:00", "pt": "{h}h",
    # Vietnamese writes the hour without a leading zero: "kho\u1ea3ng 9h".
    "vi": "{h}h",
    # Lithuanian abbreviates the hour's word, as LHMT writes it: "apie 15
    # val.".  Its templates set the time before the verb, so a sentence
    # never ends on the abbreviation's full stop.
    "lt": "{h} val.",
    # Hungarian says the hour with its word, as HungaroMet writes it, and
    # the word takes the endings a sentence needs: "16 óra körül"
    "hu": "{h}\u00a0óra",
    # Persian names the hour with its word, as IRIMO and the news do:
    # "حدود ساعت ۱۵", "از ساعت ۱۵"
    "fa": "ساعت\u00a0{h}",
    # Urdu on the 24-hour clock, which it writes only when asked: "15 بجے"
    "ur": "{h}\u00a0بجے",
    # Filipino on the 24-hour clock, by choice: "bandang 15:00"
    "tl": "{h}:00",
    # Arabic and Hebrew write the hour as the clock shows it
    "ar": "{h:02d}:00", "he": "{h:02d}:00",
}


def fmt_hour_phrase(hour, use_24h=False, lang="en", span_end=False):
    """Conversational hour: '3pm' (12h), or the 24-hour form the language
    writes in a sentence: '15:00', '15 Uhr', 'kl. 15', '15時'."""
    hour = hour % 24
    if base_language(lang) == "sw":
        return _swahili_hour(hour)
    if base_language(lang) == "am":
        return _amharic_hour(hour, span_end)
    if lang == "zh-HK":
        return _hong_kong_hour(hour)
    if use_24h:
        form = _HOUR_24.get(lang, _HOUR_24.get(base_language(lang), "{h:02d}h"))
        return form.format(h=hour)
    if base_language(lang) == "ur":
        return _urdu_hour(hour)
    h12 = hour % 12 or 12
    if lang == "el":
        # Words fit running prose and avoid a full stop after an am/pm
        # abbreviation colliding with the paragraph's sentence punctuation.
        if hour == 0:
            return "12 τα μεσάνυχτα"
        if hour == 12:
            return "12 το μεσημέρι"
        period = ("τη νύχτα" if hour < 5 else "το πρωί" if hour < 12
                  else "το μεσημέρι" if hour < 15 else "το απόγευμα" if hour < 19
                  else "το βράδυ")
        return f"{h12} {period}"
    if base_language(lang) == "tl":
        return _filipino_hour(hour)
    return f"{h12}{'am' if hour < 12 else 'pm'}"


def _filipino_hour(hour):
    """The hour as PAGASA and the Filipino press write it on the 12-hour
    clock: "alas-3 ng hapon", and one o'clock "ala-1", with the part of
    the day after it: madaling-araw before six, umaga to noon, tanghali
    at noon, hapon to six, gabi after, hatinggabi at midnight."""
    h12 = hour % 12 or 12
    part = ("hatinggabi" if hour == 0 else "madaling-araw" if hour < 6
            else "umaga" if hour < 12 else "tanghali" if hour == 12
            else "hapon" if hour < 18 else "gabi")
    return f"{'ala' if h12 == 1 else 'alas'}-{h12} ng {part}"


_SW_HOURS = ("moja", "mbili", "tatu", "nne", "tano", "sita", "saba", "nane",
             "tisa", "kumi", "kumi na moja", "kumi na mbili")


def _swahili_hour(hour):
    """The hour as Swahili tells it, counted from seven in the morning and
    seven at night, with the part of the day that says which: "saba
    mchana" for 13:00, "moja usiku" for 19:00.  The sentence supplies
    the "saa" before it."""
    count = _SW_HOURS[(hour - 7) % 12]
    part = ("usiku" if hour < 4 or hour >= 19 else "alfajiri" if hour < 6
            else "asubuhi" if hour < 12 else "mchana" if hour < 16 else "jioni")
    return f"{count} {part}"


def _urdu_hour(hour):
    """The hour as the Pakistan Meteorological Department and the Urdu
    papers write it, on the 12-hour clock with the part of the day
    before it: "صبح 8 بجے", "دوپہر 12 بجے", "سہ پہر 3 بجے", "شام 6
    بجے", "رات 11 بجے"; midnight is "رات 12 بجے"."""
    part = ("رات" if hour < 4 or hour >= 20 else "صبح" if hour < 12
            else "دوپہر" if hour < 15 else "سہ پہر" if hour < 17 else "شام")
    return f"{part}\u00a0{hour % 12 or 12}\u00a0بجے"


def _amharic_hour(hour, span_end=False):
    """The hour as Amharic writes it in running text: Ethiopian time, the
    hours of the day counted from six in the morning and those of the
    night from six in the evening, with the part of the day before it, as
    the Ethiopian press prints it for any place, at home or abroad: "ከቀኑ
    9 ሰዓት" for 15:00, "ከምሽቱ 2 ሰዓት" for 20:00, "ከሌሊቱ 10 ሰዓት" for
    04:00.  The part of the day carries its own "from" (ከ), which the
    hour a span ends on goes without, after "until": "ከጠዋቱ 1 ሰዓት እስከ
    ቀኑ 8 ሰዓት".  The views' clocks keep the civil hours."""
    count = (hour - 6) % 12 or 12
    part = ("ሌሊቱ" if hour < 6 else "ጠዋቱ" if hour < 12 else "ቀኑ" if hour < 18
            else "ምሽቱ")
    return f"{'' if span_end else 'ከ'}{part} {count} ሰዓት"


def _hong_kong_hour(hour):
    """The hour as the Hong Kong Observatory writes it, on the 12-hour
    clock with the part of the day before it: "下午3時", "凌晨2時",
    "中午12時", "午夜12時"."""
    if hour == 0:
        return "午夜12時"
    if hour == 12:
        return "中午12時"
    part = ("凌晨" if hour < 6 else "上午" if hour < 12 else "下午" if hour < 18
            else "傍晚" if hour < 19 else "晚上")
    return f"{part}{hour % 12}時"


def fmt_time_dt(dt, use_24h=False):
    """Format a datetime as a compact time string."""
    if use_24h:
        return dt.strftime("%H:%M")
    # %-I is a glibc/BSD extension that Windows' CRT rejects, and %p is
    # locale-dependent; derive both by hand as fmt_time does just above.
    hour = dt.hour % 12 or 12
    return f"{hour}:{dt.minute:02d}{'a' if dt.hour < 12 else 'p'}"


def from_iso(text):
    """datetime.fromisoformat, reading a trailing Z as UTC, which it does
    itself only from Python 3.11: Environment Canada, the NWS and IEM
    write their times as "2026-09-28T14:00:00Z".  Raises as
    fromisoformat does."""
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    return datetime.fromisoformat(text)


def iso_minutes(dt):
    """A local time as the --json payloads give it, to the minute
    ("2026-03-05T14:30"), or None."""
    if dt is None:
        return None
    return dt.strftime("%Y-%m-%dT%H:%M")
