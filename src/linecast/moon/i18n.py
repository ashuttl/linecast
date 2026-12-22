"""Moon command localization strings.

The phase, month and day names are _i18n's, shared with the other
views; this module holds the strings specific to the ``moon`` command
and the way each language writes a month and day.
"""

from linecast._i18n import DAY_NAMES, MONTHS, LocaleTable, base_language, has_text, lang_of, lookup, name_in_date, plural_category, setting, table_for

_MOON_STRINGS = LocaleTable("MOON")

# The traditional calendars' names, keyed by what --calendar takes
_CALENDARS = LocaleTable("MOON_CALENDARS")

# Date order/format per language: {month} = abbreviated name from
# MONTHS, {mnum} = month number, {day} = day of month.
_DATE_MD = LocaleTable("MONTH_DAY")
_DATE_MD_DEFAULT = "{day} {month}"


def _ms(key, runtime, **kwargs):
    """Look up a moon-specific localized string. A count of days takes
    the form the language gives that count where the table has one
    (Romanian's "peste 1 zi", "peste 21 de zile")."""
    lang = lang_of(runtime)
    if key == "in_days" and "days" in kwargs:
        # The count arrives written with the language's decimal mark
        count = float(str(kwargs["days"]).replace(",", ".").replace("٫", "."))
        variant = f"in_days_{plural_category(lang, count)}"
        if has_text(_MOON_STRINGS, variant, lang):
            key = variant
    return lookup(_MOON_STRINGS, key, lang, **kwargs)


def calendar_title(name, lang):
    """A traditional calendar's name in *lang*, by the name --calendar
    takes; "none" has one too."""
    return lookup(_CALENDARS, name, lang)


# Season names for the four events (March equinox, June solstice,
# September equinox, December solstice), by hemisphere.  East Asian
# solar terms (春分, 夏至, …) name the event itself, not the local
# season — Vietnamese Xuân phân and Hạ chí are the same terms — and
# Thai's Sanskrit terms (วสันตวิษุวัต, …) likewise, so those languages
# keep the northern mapping everywhere. Swahili names the months of
# the events, so its labels also stay the same in either hemisphere.
_SEASON_KEYS_NORTH = ("spring_equinox", "summer_solstice",
                      "autumn_equinox", "winter_solstice")
_SEASON_KEYS_SOUTH = ("autumn_equinox", "winter_solstice",
                      "spring_equinox", "summer_solstice")


def _season_label(event, lat, runtime):
    """Localized name for a season event index, seen from latitude *lat*."""
    south = lat is not None and lat < 0
    if south and not setting(lang_of(runtime), "absolute_seasons"):
        return _ms(_SEASON_KEYS_SOUTH[event], runtime)
    return _ms(_SEASON_KEYS_NORTH[event], runtime)


def fmt_month_day(dt, runtime):
    """Format a month + day date in the runtime language's convention,
    in the civil calendar (astro.calendars.civil): `23 Sep`, or `1 مهر` where
    the dates are Solar Hijri."""
    from linecast.astro.calendars.civil import SOLAR_HIJRI, civil_calendar, solar_hijri_day_month
    lang = lang_of(runtime)
    if civil_calendar(lang) == SOLAR_HIJRI:
        return solar_hijri_day_month(dt, lang)
    return gregorian_month_day(dt, lang)


def gregorian_month_day(dt, lang):
    """`Sep 23`, `23. Sep`, `9月23日`: the Gregorian month and day, whatever
    the civil calendar."""
    fmt = _DATE_MD.get(lang, _DATE_MD.get(base_language(lang), _DATE_MD_DEFAULT))
    months = table_for(MONTHS, lang)
    return fmt.format(month=months[dt.month - 1], mnum=dt.month, day=dt.day)


def gregorian_date_label(dt, lang):
    """The Gregorian date with its year, for the hovers that set it beside
    a Solar Hijri one: `Sep 23, 2026`, `Set 23, 2026`, `23 سپتامبر 2026`,
    `2026年9月23日`."""
    md = gregorian_month_day(dt, lang)
    base = base_language(lang)
    if base in ("ja", "zh", "zh-Hant"):
        return f"{dt.year}年{md}"
    if base == "ko":
        return f"{dt.year}년 {md}"
    if base in ("en", "tl"):
        return f"{md}, {dt.year}"
    if base == "hu":
        return f"{dt.year}. {md}"
    if base == "hr":
        # Croatian writes the year as an ordinal too: "29. 11. 2026."
        return f"{md} {dt.year}."
    if base == "lv":
        # Latvian dates run from the year too, with its word: "2026. gada
        # 23. sept."
        return f"{dt.year}. gada {md}"
    if base == "et":
        # Estonian writes the date in figures, "23.9.2026"
        return f"{md}.{dt.year}"
    if base == "lt":
        return f"{dt.year} m. {md}"
    return f"{md} {dt.year}"


def _day_abbrev(dt, runtime):
    """Localized three-letter-ish weekday abbreviation."""
    return table_for(DAY_NAMES, lang_of(runtime))[dt.weekday()]


# ---------------------------------------------------------------------------
# The Moon's age numbered as the computus numbers the days of the Moon,
# luna I to luna XXX, as Bede's tables and the Roman Martyrology do. The
# computus counts from its tabular new moon, which falls about a day
# after the conjunction, near the evening the crescent first shows; so
# the count here begins a day after the astronomical new moon, and the
# day of the conjunction is the old Moon's last, luna XXX. The full
# moon then falls on luna XIV or XV, as the Paschal one does in the
# tables. A language that counts so carries the "luna" key
# (Latin's "luna {n}"); English and the rest have none, and show the
# age in days alone.
# ---------------------------------------------------------------------------

_ROMAN = ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
          (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"))


def to_roman(n):
    """*n*, 1 to 3999, in Roman numerals: XIV for 14, XXIX for 29."""
    if not 0 < n < 4000:
        raise ValueError(f"no Roman numeral for {n}")
    out = ""
    for value, letters in _ROMAN:
        while n >= value:
            out += letters
            n -= value
    return out


def luna_day(age):
    """The day of the Moon *age* days after the new moon, as the
    computus counts it: the whole days the Moon has, so luna I begins a
    day after the new moon and the Moon is in luna XVII from seventeen
    days on. The first twenty-four hours from the new moon are still
    the old Moon's, luna XXX. The days are the age's own, not the
    calendar's, so the label agrees with the age in days printed beside
    it whatever the hour of the new moon; a lunation runs 29.3 to 29.8
    days, so luna XXIX is its last before the new moon."""
    return min(29, int(age)) if age >= 1 else 30


def has_luna(runtime):
    """Whether the display language numbers the days of the Moon."""
    return has_text(_MOON_STRINGS, "luna", lang_of(runtime))


def luna_label(age, runtime):
    """"luna XVII" for the Moon *age* days old, in a language that
    numbers the days of the Moon (has_luna)."""
    return _ms("luna", runtime, n=to_roman(luna_day(age)))


# ---------------------------------------------------------------------------
# The lunisolar calendar's names (see astro/calendars/lunisolar.py for the calendar
# itself). Each reads in the UI language by the tables, in the language's
# own words where it has them and in the customary English where it does
# not. Chinese and Vietnamese write the date in code below, since their
# day names (初一, mùng 1, rằm) are words, not numbers in a template.
# ---------------------------------------------------------------------------

# Solar terms in longitude order, index 0 at the March equinox — the
# indexing current_term() and next_term() use. The terms are common to
# all four calendars; only the writing differs.
SOLAR_TERMS_I18N = LocaleTable("SOLAR_TERMS")
_TERM_KEYS = (
    "spring_equinox", "clear_and_bright", "grain_rain",
    "start_of_summer", "grain_buds", "grain_in_ear",
    "summer_solstice", "minor_heat", "major_heat",
    "start_of_autumn", "end_of_heat", "white_dew",
    "autumn_equinox", "cold_dew", "frosts_descent",
    "start_of_winter", "minor_snow", "major_snow",
    "winter_solstice", "minor_cold", "major_cold",
    "start_of_spring", "rain_water", "awakening_of_insects",
)

# Festivals dated by the lunar calendar, (month, day) → their key in the
# LUNAR_FESTIVALS table, per calendar. Japan moved its festivals to
# Gregorian dates in 1873; the two moon-viewing nights are what remains
# on the old calendar. Vietnam's are the public holidays and the days
# every household keeps: the Hùng Kings' day is a holiday by law, and the
# Kitchen Gods' departure a week before Tết opens the new year's rites.
LUNAR_FESTIVALS = LocaleTable("LUNAR_FESTIVALS")
_FESTIVAL_DAYS = {
    "chinese": {(1, 1): "chinese_new_year", (1, 15): "lantern_festival",
                (5, 5): "dragon_boat", (7, 7): "qixi", (8, 15): "mid_autumn",
                (9, 9): "double_ninth"},
    "japanese": {(8, 15): "tsukimi", (9, 13): "jusanya"},
    "korean": {(1, 1): "seollal", (1, 15): "daeboreum", (5, 5): "dano",
               (8, 15): "chuseok"},
    "vietnamese": {(1, 1): "tet", (1, 15): "tet_nguyen_tieu", (3, 10): "hung_kings",
                   (5, 5): "tet_doan_ngo", (7, 15): "vu_lan", (8, 15): "tet_trung_thu",
                   (12, 23): "kitchen_gods"},
}


def festival_table(calendar, lang):
    """(month, day) → name for a calendar's festivals, in *lang*."""
    return {md: lookup(LUNAR_FESTIVALS, key, lang)
            for md, key in _FESTIVAL_DAYS[calendar].items()}

# Chinese months and days have names, not numbers: the eleventh and
# twelfth months are 冬月 and 腊月, the first ten days take 初, the
# twenties 廿. The traditional script writes 臘月 and 閏 for a leap month.
_ZH_MONTHS = ["正月", "二月", "三月", "四月", "五月", "六月",
              "七月", "八月", "九月", "十月", "冬月", "腊月"]
_ZH_MONTHS_HANT = [*_ZH_MONTHS[:11], "臘月"]
_ZH_DIGITS = "一二三四五六七八九十"


def zh_month_label(month, leap, lang):
    """The Chinese month's name, 正月, 闰六月, 臘月, in either script."""
    if base_language(lang) == "zh-Hant":
        return ("閏" if leap else "") + _ZH_MONTHS_HANT[month - 1]
    return ("闰" if leap else "") + _ZH_MONTHS[month - 1]


def _zh_day_name(day):
    if day <= 10:
        return "初" + _ZH_DIGITS[day - 1]
    if day < 20:
        return "十" + _ZH_DIGITS[day - 11]
    if day == 20:
        return "二十"
    if day < 30:
        return "廿" + _ZH_DIGITS[day - 21]
    return "三十"


# Vietnamese months are numbered but for the first and the last, tháng
# Giêng and tháng Chạp; a leap month takes nhuận after its number. The
# first ten days are mùng, the fifteenth is rằm, the full-moon day.
_VI_MONTHS = {1: "Giêng", 12: "Chạp"}


def vi_month_label(month, leap, short=False):
    """tháng Giêng, tháng 8, tháng 6 nhuận, tháng Chạp — or, for the
    grid's cells, the printed calendars' thg 8."""
    name = _VI_MONTHS.get(month, str(month))
    word = "thg" if short and name.isdigit() else "tháng"
    label = name if short and not name.isdigit() else f"{word} {name}"
    return f"{label} nhuận" if leap else label


def lunar_date_label(month, day, leap, lang):
    """The lunar date as *lang* writes it: rằm tháng 8 âm lịch,
    农历八月十五, 旧暦8月15日, month 8 day 15."""
    if lang == "vi":
        if day <= 10:
            day_name = f"mùng {day}"
        elif day == 15:
            day_name = "rằm"
        else:
            day_name = f"ngày {day}"
        return f"{day_name} {vi_month_label(month, leap)} âm lịch"
    if lang == "zh":
        return f"农历{zh_month_label(month, leap, lang)}{_zh_day_name(day)}"
    if base_language(lang) == "zh-Hant":
        return f"農曆{zh_month_label(month, leap, lang)}{_zh_day_name(day)}"
    return lookup(_MOON_STRINGS, "lunar_date_leap" if leap else "lunar_date", lang,
                  month=month, day=day)


def lunar_month_start_label(month, leap, lang):
    """A lunar month's first day in its grid cell: 八月, thg 8, 8月, m8."""
    if lang == "zh" or base_language(lang) == "zh-Hant":
        return zh_month_label(month, leap, lang)
    if lang == "vi":
        return vi_month_label(month, leap, short=True)
    return lookup(_MOON_STRINGS, "lunar_month_start", lang, month=month)


def term_label(index, lang):
    """The name of solar term *index* (0 = March equinox)."""
    return lookup(SOLAR_TERMS_I18N, _TERM_KEYS[index], lang)


# Japan names the nights, not just the phases: after the full moon the
# names narrate the lengthening wait for moonrise — stand and wait,
# sit and wait, lie down, wait past midnight. The named nights are the
# traditional ones; the days between take the plain counted form.
_JA_NIGHT_NAMES = (
    "新月", "二日月", "三日月", "四日月", "五日月",
    "六日月", "七日月", "八日月", "九日月", "十日夜",
    "十一日月", "十二日月", "十三夜", "小望月", "十五夜",
    "十六夜", "立待月", "居待月", "寝待月", "更待月",
    "二十一日月", "二十二日月", "二十三夜", "二十四日月", "二十五日月",
    "二十六夜", "二十七日月", "二十八日月", "二十九日月", "三十日月",
)


def ja_night_name(day):
    """The Japanese name of the old calendar's night *day* (1-30)."""
    return _JA_NIGHT_NAMES[day - 1]


# ---------------------------------------------------------------------------
# The Thai calendar's names (see astro/calendars/thai_lunar.py for the calendar
# itself). Thai lunar dates are traditionally printed in Thai numerals
# — ขึ้น ๘ ค่ำ เดือน ๓ — so the Thai labels keep them, built here; the rest
# of the UI stays with Arabic digits, as modern Thai print does. Every
# other language reads the date from its MOON templates.
# ---------------------------------------------------------------------------

_TH_DIGITS = "๐๑๒๓๔๕๖๗๘๙"


def _th_num(n):
    return "".join(_TH_DIGITS[ord(c) - 48] for c in str(n))


def thai_month_label(month, doubled, lang):
    """เดือนอ้าย, เดือนยี่, เดือน ๓ … เดือน ๘๘ — the months as the
    printed calendars name them: the first two by their archaic names,
    the doubled eighth by its doubled numeral. Elsewhere, month 8/8."""
    if lang == "th":
        if doubled:
            return "เดือน ๘๘"
        if month == 1:
            return "เดือนอ้าย"
        if month == 2:
            return "เดือนยี่"
        return f"เดือน {_th_num(month)}"
    return lookup(_MOON_STRINGS, "thai_month", lang, month="8/8" if doubled else month)


def thai_lunar_label(month, day, doubled, lang):
    """The Thai lunar date as the printed calendars write it."""
    if lang == "th":
        phase, d = ("ขึ้น", day) if day <= 15 else ("แรม", day - 15)
        return f"{phase} {_th_num(d)} ค่ำ {thai_month_label(month, doubled, lang)}"
    key, d = ("thai_waxing", day) if day <= 15 else ("thai_waning", day - 15)
    return lookup(_MOON_STRINGS, key, lang, month=thai_month_label(month, doubled, lang), day=d)


# The twelve-animal cycle, by its keys in the ZODIAC table, indexed as
# year_animal_index counts it (0 = ชวด, the rat).
ZODIAC = LocaleTable("ZODIAC")
_ANIMAL_KEYS = ("rat", "ox", "tiger", "rabbit", "dragon", "snake",
                "horse", "goat", "monkey", "rooster", "dog", "pig")


def thai_year_label(animal_index, lang):
    """ปีมะเมีย — the lunar year named by its animal."""
    animal = lookup(ZODIAC, _ANIMAL_KEYS[animal_index], lang)
    return lookup(_MOON_STRINGS, "animal_year", lang, animal=animal)


def wan_phra_label(today, lang):
    """The Buddhist holy day, named — today's, or the coming one's."""
    return lookup(_MOON_STRINGS, "wan_phra_today" if today else "wan_phra", lang)


# Festival names by the keys thai_lunar's next_thai_festival returns.
THAI_FESTIVALS = LocaleTable("THAI_FESTIVALS")


def thai_festival_name(key, lang):
    return lookup(THAI_FESTIVALS, key, lang)


# Hawaiʻi names the nights too — the pō mahina, as the WPRFMC's annual
# Kaulana Mahina prints them (after Clarice Taylor's Hawaiian Almanac,
# Oʻahu). Proper nouns with no customary English renderings, so every
# UI language reads them in Hawaiian. Three ten-night anahulu: the four
# waxing ʻOle nights, then three waning ones, keep the count at thirty.
_PO_MAHINA = (
    "Hilo", "Hoaka", "Kūkahi", "Kūlua", "Kūkolu",
    "Kūpau", "ʻOlekūkahi", "ʻOlekūlua", "ʻOlekūkolu", "ʻOlepau",
    "Huna", "Mōhalu", "Hua", "Akua", "Hoku",
    "Māhealani", "Kulu", "Lāʻaukūkahi", "Lāʻaukūlua", "Lāʻaupau",
    "ʻOlekūkahi", "ʻOlekūlua", "ʻOlepau", "Kāloakūkahi", "Kāloakūlua",
    "Kāloapau", "Kāne", "Lono", "Mauli", "Muku",
)

_ANAHULU = ("hoʻonui", "poepoe", "hōʻemi")


# American Samoa names its nights too — the masina, as the Council's
# annual American Samoa lunar calendar prints them, the same thirty in
# every edition since 2021. Two nights carry a second name on the
# page, the first and the full moon, written here as printed.
_MASINA = (
    "Masina Fou/Faatoavaaia", "Masina Tofilofilo", "Masina Tolu",
    "Masina Faalao", "Masina Salefuga", "Masina Tulalupe",
    "Masina Motuega", "Masina Aufasa", "Masina Matuatua",
    "Masina Loloatai",
    "Masina Malupeaua", "Masina Mātofitofi", "Masina Aiaina",
    "Masina Punifaga", "Masina Atoa/Atoa Liʻo le Masina",
    "Masina Leʻaleʻa", "Masina Feetetele", "Masina Ataatatai",
    "Masina Fagaeleele", "Masina Sulutele",
    "Masina Nauna", "Masina Usunoa", "Masina Motusaga",
    "Masina Tatelega", "Masina Faasagafulu", "Masina Tāfaleu",
    "Masina Fataleu", "Masina Mitiloa", "Masina Fanoloa", "Masina Maunā",
)

# The CHamoru nights — the pulan — as the Council's Guam calendar
# prints them, and as its CNMI calendar has printed them since 2025.
# Pulan Gualåffon, the sixteenth, is the full moon.
_PULAN = (
    "Sinahen Håcha", "Sinahen Hugua", "Sinahen Tulu", "Sumahi I Pilan",
    "Sinahen Lima", "Sinahen Gunum", "Sinahen Fiti", "Kuåtto",
    "Kuåtto Kosiente", "E’egeng",
    "Dengnga", "Luma’annok", "Gumofatanon", "Pånglao Tunas/Echong",
    "Atahguen Atdao", "Pulan Gualåffon", "Mumalilingu Empe’",
    "Ketai’ Empe’", "Sumenhomhom", "Kuåtto Mangguånte",
    "Humunaohuyong Pulan", "Humomhom", "Tunas Talo’", "Hihot Talo’",
    "Halomsahguan", "Sinahen Ulu", "Finaloffan Puti’on", "Dalalai Pulan",
    "Kumaninifes", "Sinahi",
)

# The Refaluwasch (Carolinian) names the CNMI calendar sets beside the
# CHamoru ones, keyed by position in the thirty: eleven nights, the
# same eleven in the 2025 and 2026 editions. The 2022–2024 editions
# printed a Refaluwasch name for every night; the Council trimmed the
# list, and these are the names it kept.
_REFALUWASCH = {
    1: "Sighauru", 2: "Eling", 3: "Meseling", 9: "Eschúw",
    14: "Emmasch", 15: "Úúr", 16: "Letiw", 17: "Ghiney", 18: "Ara",
    21: "Arosan Efnágh", 27: "Arofú",
}

_PACIFIC_NIGHTS = {
    "hawaiian": _PO_MAHINA, "samoan": _MASINA,
    "chamorro": _PULAN, "refaluwasch": _PULAN,
}


def _night_index(night, nights):
    """Where *night* of a month of *nights* (29 or 30) sits in the thirty.

    A 29-night month drops the twenty-ninth name, never the last — the
    convention of every published 29-night month in all three
    calendars: Mauli goes and Muku closes, Masina Fanoloa goes and
    Masina Maunā closes, Kumaninifes goes and Sinahi closes.
    """
    if night >= nights:
        return 29                            # the last name closes the month
    if night == nights - 1 and nights >= 30:
        return 28                            # the twenty-ninth keeps its place
    return min(night, 28) - 1


def pacific_night_name(cal, night, nights):
    """The name of *night* in a month of *nights*, in *cal*'s tradition."""
    return _PACIFIC_NIGHTS[cal][_night_index(night, nights)]


def po_mahina_name(night, nights):
    """The Hawaiian name of *night* in a month of *nights* (29 or 30)."""
    return pacific_night_name("hawaiian", night, nights)


def refaluwasch_name(night, nights):
    """The Refaluwasch name of *night*, or None on a night without one."""
    return _REFALUWASCH.get(_night_index(night, nights) + 1)


def pacific_night_label(cal, night, nights):
    """The headline for a night: its name, with the Refaluwasch beside
    the CHamoru where the CNMI calendar prints one."""
    name = pacific_night_name(cal, night, nights)
    if cal == "refaluwasch":
        other = refaluwasch_name(night, nights)
        if other:
            return f"{name} · {other}"
    return name


def anahulu_name(night):
    """The anahulu (ten-night span) that *night* falls in."""
    return _ANAHULU[min((night - 1) // 10, 2)]


# The Kaulana Mahina's counsel, by the keys astro/calendars/pacific.py
# gives each anahulu and each night it notes, and the line that credits
# it ("source"). The Hawaiian names stay Hawaiian in every language.
PACIFIC_COUNSEL = LocaleTable("PACIFIC_COUNSEL")


def pacific_counsel(key, lang, **kwargs):
    return lookup(PACIFIC_COUNSEL, key, lang, **kwargs)


# ---------------------------------------------------------------------------
# The Islamic calendar's names (see astro/calendars/hijri.py for the calendar itself).
# Arabic writes the months in Arabic, Persian as Iranian calendars print
# them with the era ق (qamari, lunar), and Indonesian with the spellings
# its dictionary standardizes; a language without its own names reads
# the customary English transliterations.
# ---------------------------------------------------------------------------

_HIJRI_MONTHS = LocaleTable("HIJRI_MONTHS")
_HIJRI_MONTH_KEYS = ("muharram", "safar", "rabi_al_awwal", "rabi_al_thani",
                     "jumada_al_ula", "jumada_al_thani", "rajab", "shaban",
                     "ramadan", "shawwal", "dhu_al_qadah", "dhu_al_hijjah")

# Observance names by the keys hijri's next_observance returns.
HIJRI_OBSERVANCES = LocaleTable("HIJRI_OBSERVANCES")


def hijri_era(lang):
    """The era the Hijri year is written with: AH, H, ق."""
    return lookup(_MOON_STRINGS, "hijri_era", lang)


def hijri_month_name(month, lang):
    return lookup(_HIJRI_MONTHS, _HIJRI_MONTH_KEYS[month - 1], lang)


def hijri_date_label(year, month, day, lang):
    """23 Ramadan 1447 AH — the Hijri date as it is customarily written,
    the month in the form a date takes (23 рамадана)."""
    month_name = name_in_date(_HIJRI_MONTHS, _HIJRI_MONTH_KEYS[month - 1], lang)
    return lookup(_MOON_STRINGS, "hijri_date", lang, day=day, month=month_name,
                  year=year, era=hijri_era(lang))


def hijri_observance_name(key, lang):
    return lookup(HIJRI_OBSERVANCES, key, lang)


def month_titles(cal, lang):
    """How the month grid's title names *cal*'s months ("hijri" or
    "hebrew") in *lang*: the template for one month and for two of one
    year (readings.month_span fills them), `Ramadan 1447 AH`,
    `1447年ラマダーン月`."""
    return (lookup(_MOON_STRINGS, f"{cal}_title", lang),
            lookup(_MOON_STRINGS, f"{cal}_title_span", lang))


# Iran fixes the lunar months by its own sighting of the crescent, so its
# Hijri dates can sit a day from Umm al-Qura's. Said once, in the grid's
# hover, where the reader is looking at a single day.
_HIJRI_SIGHTING_NOTE = LocaleTable("HIJRI_SIGHTING_NOTE")


def hijri_sighting_note(lang):
    """The caveat the grid's hover sets under a Hijri date, or None."""
    return _HIJRI_SIGHTING_NOTE.get(base_language(lang))


# ---------------------------------------------------------------------------
# The Solar Hijri observances (see astro/calendars/solar_hijri.py), by the keys
# its next_observance returns: Persian names for Persian, the customary
# English transliterations where a language has none of its own. Nowruz
# is also counted down to the moment of the equinox, تحویل سال, the
# turn of the year.
# ---------------------------------------------------------------------------

SOLAR_HIJRI_OBSERVANCES = LocaleTable("SOLAR_HIJRI_OBSERVANCES")


def solar_hijri_observance_name(key, lang):
    return lookup(SOLAR_HIJRI_OBSERVANCES, key, lang)


def year_turn_label(year, lang):
    """`تحویل سال 1406`: the moment Nowruz is counted down to."""
    return lookup(_MOON_STRINGS, "year_turn", lang, year=year)


# ---------------------------------------------------------------------------
# The Hebrew calendar's names (see astro/calendars/hebrew.py for the calendar itself).
# Hebrew writes the date in Hebrew letters, built here; the month and
# holiday names read from the tables, Hebrew's own in Hebrew and the
# customary transliterations where a language has none of its own.
# ---------------------------------------------------------------------------

HEBREW_MONTHS = LocaleTable("HEBREW_MONTHS")
# By the numbers hebrew.py gives the months, Nisan first. The twelfth is
# Adar I in a year with two Adars, and the thirteenth is Adar II.
_HEBREW_MONTH_KEYS = ("nisan", "iyar", "sivan", "tammuz", "av", "elul",
                      "tishrei", "cheshvan", "kislev", "tevet", "shevat",
                      "adar", "adar_2")

# Holiday names by the keys hebrew's next_holiday returns.
HEBREW_HOLIDAYS = LocaleTable("HEBREW_HOLIDAYS")

# The letter numerals: units, tens, and hundreds each have a letter,
# read by adding them up; 15 and 16 are written ט״ו and ט״ז rather
# than with the letters of the divine name.
_GEMATRIA = ((400, "ת"), (300, "ש"), (200, "ר"), (100, "ק"), (90, "צ"),
             (80, "פ"), (70, "ע"), (60, "ס"), (50, "נ"), (40, "מ"),
             (30, "ל"), (20, "כ"), (10, "י"), (9, "ט"), (8, "ח"),
             (7, "ז"), (6, "ו"), (5, "ה"), (4, "ד"), (3, "ג"),
             (2, "ב"), (1, "א"))
_GERESH, _GERSHAYIM = "׳", "״"



def _hebrew_month_key(year, month):
    from linecast.astro.calendars.hebrew import is_leap_year
    return "adar_1" if month == 12 and is_leap_year(year) else _HEBREW_MONTH_KEYS[month - 1]


def hebrew_month_name(year, month, lang="en"):
    """The month's name; the twelfth is Adar I in a year with two Adars."""
    return lookup(HEBREW_MONTHS, _hebrew_month_key(year, month), lang)


def hebrew_date_label(year, month, day, lang="en"):
    """23 Tishrei 5787 — the Hebrew date as it is customarily written,
    the month in the form a date takes (23 тишрея)."""
    if lang == "he":
        return hebrew_date_hebrew(year, month, day)
    month_name = name_in_date(HEBREW_MONTHS, _hebrew_month_key(year, month), lang)
    return lookup(_MOON_STRINGS, "hebrew_date", lang, day=day, month=month_name, year=year)


def hebrew_holiday_name(key, lang="en"):
    return lookup(HEBREW_HOLIDAYS, key, lang)


def hebrew_numeral(n):
    """*n* in Hebrew letters: כ׳ for 20, כ״ג for 23, ט״ו for 15."""
    letters = ""
    while n:
        for value, letter in _GEMATRIA:
            if value <= n:
                letters += letter
                n -= value
                break
    letters = letters.replace("יה", "טו").replace("יו", "טז")
    if len(letters) == 1:
        return letters + _GERESH
    return letters[:-1] + _GERSHAYIM + letters[-1]


def hebrew_year_numeral(year):
    """The year as it is written, without its thousands: תשפ״ו for 5786.

    A round thousand has nothing left to write, so the thousands
    stand alone: ו׳ for 6000.
    """
    rest = year % 1000
    return hebrew_numeral(rest if rest else year // 1000)


def hebrew_date_hebrew(year, month, day):
    """כ״ג תשרי תשפ״ז — the date in Hebrew letters, for --json."""
    name = hebrew_month_name(year, month, "he")
    return f"{hebrew_numeral(day)} {name} {hebrew_year_numeral(year)}"


def rosh_chodesh_label(year, month, lang="en"):
    return lookup(_MOON_STRINGS, "rosh_chodesh", lang,
                  month=hebrew_month_name(year, month, lang))


# ---------------------------------------------------------------------------
# The old Icelandic calendar's names (see astro/calendars/icelandic.py).
# The months, named days, and moons keep their Icelandic names in every
# language, as the Pacific nights do: they have no English ones. The
# week, which is how the calendar gives a date, reads in the UI
# language: "week 23 of summer", "23. vika sumars".
# ---------------------------------------------------------------------------

_ICELANDIC_MONTHS = {
    "harpa": "Harpa",
    "skerpla": "Skerpla",
    "solmanudur": "Sólmánuður",
    "aukanaetur": "Aukanætur",
    "sumarauki": "Sumarauki",
    "heyannir": "Heyannir",
    "tvimanudur": "Tvímánuður",
    "haustmanudur": "Haustmánuður",
    "gormanudur": "Gormánuður",
    "ylir": "Ýlir",
    "morsugur": "Mörsugur",
    "thorri": "Þorri",
    "goa": "Góa",
    "einmanudur": "Einmánuður",
}

_ICELANDIC_DAYS = {
    "sumardagurinn_fyrsti": "Sumardagurinn fyrsti",
    "fardagar": "Fardagar",
    "midsumar": "Miðsumar",
    "veturnaetur": "Veturnætur",
    "fyrsti_vetrardagur": "Fyrsti vetrardagur",
    "bondadagur": "Bóndadagur",
    "thorrathraell": "Þorraþræll",
    "konudagur": "Konudagur",
    "gouthraell": "Góuþræll",
    "sumarmal": "Sumarmál",
}

_ICELANDIC_MOONS = {
    "vetrartungl": "Vetrartungl",
    "jolatungl": "Jólatungl",
    "aukatungl": "Aukatungl",
    "thorratungl": "Þorratungl",
    "goutungl": "Góutungl",
    "paskatungl": "Páskatungl",
    "sumartungl": "Sumartungl",
}


def icelandic_month_name(key):
    return _ICELANDIC_MONTHS[key]


def icelandic_day_name(key):
    return _ICELANDIC_DAYS[key]


def icelandic_moon_name(key):
    return _ICELANDIC_MOONS[key]


def icelandic_week_label(local_date, runtime):
    """The date as the calendar gives it: the week of summer or winter,
    or on summer's last two days, which no week counts, their name."""
    from linecast.astro.calendars.icelandic import icelandic_week
    misseri, week = icelandic_week(local_date)
    if week is None:
        return icelandic_day_name("veturnaetur")
    return _ms(f"week_of_{misseri}", runtime, n=week)
