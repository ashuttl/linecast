"""Show or set whether the dew point line is drawn on the hourly chart.

Usage: linecast dewpoint [show]
       linecast dewpoint off
       linecast dewpoint on
       linecast dewpoint auto

Precedence: --dewpoint flag > LINECAST_DEWPOINT env > saved dewpoint
(this command) > default (off).
"""

from linecast._runtime import resolve_dewpoint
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
    lang = _lang()
    value, source = resolve_dewpoint(None, None)
    show(value, source,
         (fix_line("dewpoint", SETTING["dewpoint"].choices, lang),),
         auto_line("dewpoint", lang), lang, saved("dewpoint"))


def _cmd_set(value):
    lang = _lang()
    remember("dewpoint", value, lang)
    say(cs("dewpoint_set", lang, value=value), lang)


def _cmd_auto():
    lang = _lang()
    forget("dewpoint", lang)
    say(cs("dewpoint_auto", lang), lang)


@exits_on_user_error
def main():
    lang = _lang()
    run("linecast dewpoint", "%(prog)s [show | off | on | auto]",
        cs("dewpoint_description", lang),
        (("show", show_help("dewpoint", lang)),
         ("off", cs("dewpoint_help_off", lang)),
         ("on", cs("dewpoint_help_on", lang)),
         ("auto", cs("dewpoint_help_auto", lang))),
        _cmd_set, _cmd_auto, _cmd_show)


if __name__ == "__main__":
    main()
