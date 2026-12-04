"""Show or set the preferred measurement units.

Usage: linecast units [show]
       linecast units metric
       linecast units imperial
       linecast units auto

Precedence for every command: --metric/--imperial (and weather's
--celsius/--fahrenheit) flags > WEATHER_UNITS / TIDES_UNITS env >
LINECAST_UNITS env > saved units (this command) > default (metric;
imperial in the United States, judged by the saved location or the
machine's IP).
"""

import os

from linecast._runtime import resolve_units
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
    units, source = resolve_units(None, os.environ, "WEATHER_UNITS", country)
    show(units, source,
         (f"auto: {country}" if country else cs("units_auto_unknown", lang),
          fix_line("units", SETTING["units"].choices, lang)),
         auto_line("units", lang), lang, saved("units"))


def _cmd_set(units):
    lang = _lang()
    remember("units", units, lang)
    say(cs("units_set_metric" if units == "metric" else "units_set_imperial", lang), lang)


def _cmd_auto():
    lang = _lang()
    forget("units", lang)
    say(cs("units_auto", lang), lang)


@exits_on_user_error
def main():
    lang = _lang()
    run("linecast units", "%(prog)s [show | metric | imperial | auto]",
        cs("units_description", lang),
        (("show", show_help("units", lang)),
         ("metric", cs("units_help_metric", lang)),
         ("imperial", cs("units_help_imperial", lang)),
         ("auto", cs("units_help_auto", lang))),
        _cmd_set, _cmd_auto, _cmd_show)


if __name__ == "__main__":
    main()
