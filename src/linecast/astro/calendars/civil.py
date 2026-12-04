"""The civil calendar: the one the app writes its dates in.

Gregorian everywhere, except in Persian, where the date is the Solar
Hijri one (solar_hijri.py): it is Iran's civil calendar and the one a
reader there thinks in, so the moon's panel and month grid, and the
sunshine year's axis and hover, read ۱ مهر ۱۴۰۵ rather than 23
September. The Gregorian date stays beside it in the hovers.

The choice is a setting like the others. Precedence: LINECAST_DATES >
the `dates` key in config.json (`linecast dates gregorian|solar-hijri`)
> the language. JSON output is never touched: it stays ISO Gregorian.

The helpers here write ASCII digits; the output pass (terminal.bidi)
puts them in the reader's digits.
"""

from datetime import datetime

from linecast.astro.calendars import solar_hijri
from linecast._i18n import SOLAR_HIJRI_MONTHS, lookup, name_in_date, setting

GREGORIAN = "gregorian"
SOLAR_HIJRI = "solar_hijri"

# The settings' spellings, as `linecast dates` and LINECAST_DATES take
# them, and the calendar each names.
_CHOICE_CALENDAR = {"gregorian": GREGORIAN, "solar-hijri": SOLAR_HIJRI}


def resolve_dates(lang, environ=None):
    """(calendar, source) for *lang*: GREGORIAN or SOLAR_HIJRI, and
    "LINECAST_DATES", "config", or "auto"."""
    from linecast._config import chosen
    choice, source = chosen("dates", environ)
    if choice:
        return _CHOICE_CALENDAR[choice], source
    return setting(lang or "en", "civil_calendar"), "auto"


def civil_calendar(lang, environ=None):
    """The calendar dates are written in for *lang*: GREGORIAN or
    SOLAR_HIJRI."""
    return resolve_dates(lang, environ)[0]


# ---------------------------------------------------------------------------
# Writing a Solar Hijri date
# ---------------------------------------------------------------------------
# Persian writes the months in full, day before month before year:
# ۱ مهر ۱۴۰۵. Other languages write them by the SOLAR_HIJRI_MONTHS
# table, in the customary transliterations (1 Mehr 1405) where they have
# none of their own, in the same order, which is how the Solar Hijri
# date is written in English too.  Inside a date the month takes the
# table's "_in_date" form where the language has one (1 мехра 1405);
# a month heading a calendar keeps the name as it stands.

_MONTH_KEYS = ("farvardin", "ordibehesht", "khordad", "tir", "mordad", "shahrivar",
               "mehr", "aban", "azar", "dey", "bahman", "esfand")


def _as_date(d):
    return d.date() if isinstance(d, datetime) else d


def solar_hijri_month_name(month, lang):
    return lookup(SOLAR_HIJRI_MONTHS, _MONTH_KEYS[month - 1], lang or "en")


def _month_in_date(month, lang):
    return name_in_date(SOLAR_HIJRI_MONTHS, _MONTH_KEYS[month - 1], lang or "en")


def solar_hijri_day_month(d, lang):
    """`31 شهریور`: the day and month of the civil date *d*, the month in
    the form a date takes (31 шахривара)."""
    _year, month, day = solar_hijri.solar_hijri_date(_as_date(d))
    return f"{day} {_month_in_date(month, lang)}"


def solar_hijri_date_label(d, lang):
    """`1 مهر 1405`: the full date of the civil date *d*."""
    year, month, day = solar_hijri.solar_hijri_date(_as_date(d))
    return f"{day} {_month_in_date(month, lang)} {year}"


def solar_hijri_month_title(year, month, lang):
    """`مهر 1405`: a month and its year, as a calendar heads it."""
    return f"{solar_hijri_month_name(month, lang)} {year}"


def solar_hijri_day_of_year(d):
    """(day, days in year) of the civil date *d* in its Solar Hijri year."""
    d = _as_date(d)
    year = solar_hijri.solar_hijri_date(d)[0]
    start = solar_hijri.month_start(year, 1)
    total = 366 if solar_hijri.is_leap_year(year) else 365
    return (d - start).days + 1, total


def shift_month(year, month, n):
    """(year, month) *n* Solar Hijri months from *year*/*month*."""
    k = year * 12 + (month - 1) + n
    y, m = divmod(k, 12)
    return y, m + 1
