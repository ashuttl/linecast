"""Show or set the calendar dates are written in.

Usage: linecast dates [show]
       linecast dates gregorian
       linecast dates solar-hijri
       linecast dates auto

Precedence: LINECAST_DATES env > saved dates (this command) > default
(the Solar Hijri calendar with --lang fa, the Gregorian otherwise).
JSON output keeps ISO Gregorian dates whatever this says.
"""

import os

from linecast.astro.calendars.civil import SOLAR_HIJRI, resolve_dates
from linecast._config import SETTING, saved
from linecast._runtime import resolve_lang
from linecast._commands import say
from linecast.cli_i18n import cs
from linecast.settings._command import auto_line, fix_line, forget, remember, run, show, show_help
from linecast._log import exits_on_user_error


def _lang():
    from linecast._runtime import cli_lang
    return cli_lang()


def _spelling(calendar):
    return "solar-hijri" if calendar == SOLAR_HIJRI else "gregorian"


def _cmd_show():
    """What the next run will use, and why."""
    words = _lang()
    lang, _source = resolve_lang(None, os.environ)
    calendar, source = resolve_dates(lang)
    show(_spelling(calendar), source,
         (cs("dates_auto_tag", words), fix_line("dates", SETTING["dates"].choices, words)),
         auto_line("dates", words, "setting_run_auto_again"), words, saved("dates"))


def _cmd_set(choice):
    lang = _lang()
    remember("dates", choice, lang)
    say(cs("dates_set", lang, choice=choice), lang)


def _cmd_auto():
    lang = _lang()
    forget("dates", lang)
    say(cs("dates_auto", lang), lang)


@exits_on_user_error
def main():
    lang = _lang()
    run("linecast dates", "%(prog)s [show | gregorian | solar-hijri | auto]",
        cs("dates_description", lang),
        (("show", show_help("dates", lang)),
         ("gregorian", cs("dates_help_gregorian", lang)),
         ("solar-hijri", cs("dates_help_solar_hijri", lang)),
         ("auto", cs("setting_help_auto_language", lang))),
        _cmd_set, _cmd_auto, _cmd_show)


if __name__ == "__main__":
    main()
