"""Show or set the unit for wind speeds.

Usage: linecast wind [show]
       linecast wind km/h
       linecast wind m/s
       linecast wind mph
       linecast wind kn
       linecast wind auto

Precedence for weather and radar: --wind-units flag >
LINECAST_WIND_UNITS env > saved wind units (this command) > default
(mph with imperial units; with metric, m/s in the languages whose
forecasts give it, km/h in the rest).  The other spellings the flag
takes are taken here too: kmh, ms, knots.
"""

import os
import sys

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
    from linecast._runtime import resolve_lang, resolve_units, resolve_wind_units
    words = _lang()
    units, _source = resolve_units(None, os.environ, "WEATHER_UNITS", own_country())
    lang, _source = resolve_lang(None, os.environ)
    wind, source = resolve_wind_units(None, os.environ, units == "metric", lang)
    show(wind, source,
         (cs("wind_auto_tag", words, units=units, code=lang),
          fix_line("wind", SETTING["wind"].choices, words)),
         auto_line("wind", words), words, saved("wind"))


def _cmd_set(unit):
    lang = _lang()
    remember("wind", unit, lang)
    say(cs("wind_set", lang, unit=unit), lang)


def _cmd_auto():
    lang = _lang()
    forget("wind", lang)
    say(cs("wind_auto", lang), lang)


@exits_on_user_error
def main():
    lang = _lang()
    run("linecast wind", "%(prog)s [show | km/h | m/s | mph | kn | auto]",
        cs("wind_description", lang),
        (("show", show_help("wind", lang)),
         ("km/h", cs("wind_help_kmh", lang)),
         ("m/s", cs("wind_help_ms", lang)),
         ("mph", cs("wind_help_mph", lang)),
         ("kn", cs("wind_help_kn", lang)),
         ("auto", cs("wind_help_auto", lang))),
        _cmd_set, _cmd_auto, _cmd_show,
        argv=[SETTING["wind"].read(arg) or arg for arg in sys.argv[1:]])


if __name__ == "__main__":
    main()
