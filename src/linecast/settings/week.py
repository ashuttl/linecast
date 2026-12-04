"""Show or set the day the week opens on in the moon's calendar.

Usage: linecast week [show]
       linecast week monday
       linecast week sunday
       linecast week saturday
       linecast week auto

Precedence: --week-start flag > LINECAST_WEEK_START env > saved week
(this command) > default (Sunday in the countries whose printed
calendars open on it, Saturday in Egypt and the Gulf, Monday
everywhere else; judged by the saved location or the machine's IP).
"""

import os

from linecast._runtime import resolve_week_start
from linecast._config import SETTING, saved
from linecast._commands import say
from linecast.cli_i18n import cs
from linecast.settings._command import auto_line, fix_line, forget, remember, run, show, show_help
from linecast._log import exits_on_user_error


def _lang():
    from linecast._runtime import cli_lang
    return cli_lang()


def _cmd_show():
    """What the next run will use, and why."""
    from linecast._location import own_country
    lang = _lang()
    country = own_country()
    week, source = resolve_week_start(None, os.environ, country)
    show(week, source,
         (f"auto: {country}" if country else cs("week_auto_unknown", lang),
          fix_line("week", SETTING["week"].choices, lang)),
         auto_line("week", lang), lang, saved("week"))


def _cmd_set(week):
    lang = _lang()
    remember("week", week, lang)
    say(cs("week_set", lang, week=week), lang)


def _cmd_auto():
    lang = _lang()
    forget("week", lang)
    say(cs("week_auto", lang), lang)


@exits_on_user_error
def main():
    lang = _lang()
    run("linecast week", "%(prog)s [show | monday | sunday | saturday | auto]",
        cs("week_description", lang),
        (("show", show_help("week", lang)),
         ("monday", cs("week_help_monday", lang)),
         ("sunday", cs("week_help_sunday", lang)),
         ("saturday", cs("week_help_saturday", lang)),
         ("auto", cs("week_help_auto", lang))),
        _cmd_set, _cmd_auto, _cmd_show)


if __name__ == "__main__":
    main()
