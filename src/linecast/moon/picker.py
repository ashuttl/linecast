"""The moon's calendar picker: `c` opens a panel listing the traditional
calendars (terminal.picker), and the panel's corners, or the month grid,
read the Moon by whichever is highlighted as the arrows move.
"""

from linecast._config import SETTING
from linecast.terminal import picker as _picker

NO_CALENDAR = None   # the calendar value for the Moon read by none


def choices(lang):
    """The rows, as (calendar, title): none first, then the calendars in
    the order their titles sort in the display language."""
    from linecast.moon.i18n import calendar_title
    titled = [(calendar_title(c, lang), c) for c in SETTING["calendar"].choices if c != "none"]
    titled.sort(key=lambda row: row[0].casefold())
    return [(NO_CALENDAR, calendar_title("none", lang))] + [(c, t) for t, c in titled]


class CalendarPicker(_picker.Picker):
    def __init__(self, lang):
        super().__init__("c", lambda: choices(lang))


def picker_overlay(state, cols, rows, lang):
    from linecast.cli_i18n import ds
    return _picker.picker_overlay(state, cols, rows, ds("calendar", lang))
