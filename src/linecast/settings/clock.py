"""Show or set the preferred clock style (12-hour or 24-hour).

Usage: linecast clock [show]
       linecast clock 12
       linecast clock 24
       linecast clock auto

Precedence for every command: --12h/--24h flags > LINECAST_CLOCK env >
saved clock (this command) > default (12-hour in the countries that
write it, judged by the saved location or the machine's IP; 24-hour
elsewhere).
"""

import os

from linecast._runtime import resolve_clock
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
    clock, source = resolve_clock(None, os.environ, country)
    kept = saved("clock")
    show(cs("clock_value", lang, n=clock), source,
         (f"auto: {country}" if country else cs("clock_auto_unknown", lang),
          fix_line("clock", SETTING["clock"].choices, lang)),
         auto_line("clock", lang), lang,
         kept and cs("clock_value", lang, n=kept))


def _cmd_set(clock):
    lang = _lang()
    remember("clock", clock, lang)
    say(cs("clock_set", lang, n=clock), lang)


def _cmd_auto():
    lang = _lang()
    forget("clock", lang)
    say(cs("clock_auto", lang), lang)


@exits_on_user_error
def main():
    lang = _lang()
    run("linecast clock", "%(prog)s [show | 12 | 24 | auto]",
        cs("clock_description", lang),
        (("show", show_help("clock", lang)),
         ("12", cs("clock_help_12", lang)),
         ("24", cs("clock_help_24", lang)),
         ("auto", cs("clock_help_auto", lang))),
        _cmd_set, _cmd_auto, _cmd_show)


if __name__ == "__main__":
    main()
