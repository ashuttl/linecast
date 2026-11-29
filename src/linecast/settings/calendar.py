"""Show or set the traditional calendar the moon command follows.

Usage: linecast calendar [show]
       linecast calendar chinese | japanese | korean | vietnamese | thai
       linecast calendar almanac
       linecast calendar hawaiian | samoan | chamorro | refaluwasch
       linecast calendar islamic | hebrew | icelandic
       linecast calendar none
       linecast calendar auto

Precedence: moon's --calendar flag > this setting > the calendar
native to the UI language (--lang zh, ja, ko, vi, th, fa, ar, ur, he, or is) >
none.
"""

from linecast._config import SETTING, saved
from linecast._commands import say
from linecast.cli_i18n import cs
from linecast.settings._command import auto_line, forget, remember, run, show, show_help
from linecast._log import exits_on_user_error

# What the moon shows once a calendar is set: each its own line, but for
# the lunisolar four (chinese, japanese, korean, vietnamese), which
# share one.
_LUNISOLAR = ("chinese", "japanese", "korean", "vietnamese")


def _lang():
    from linecast._runtime import cli_lang
    return cli_lang()


def _cmd_show():
    lang = _lang()
    kept = saved("calendar")
    named = [c for c in SETTING["calendar"].choices if c != "none"]
    show(kept or "auto", "config" if kept else "auto",
         (cs("calendar_natural", lang),
          cs("setting_run_to_fix_one", lang, commands=_fix_commands(named, lang))),
         auto_line("calendar", lang, "setting_run_auto_again" if kept == "none"
                   else "setting_run_auto_instead"), lang)


def _fix_commands(named, lang):
    """'linecast calendar chinese', 'japanese', …, or 'almanac'."""
    from linecast.cli_i18n import or_list
    return or_list([f"'linecast calendar {named[0]}'", *(f"'{c}'" for c in named[1:])], lang)


def _cmd_set(choice):
    lang = _lang()
    remember("calendar", choice, lang)
    if choice == "none":
        say(cs("calendar_set_none", lang), lang)
    else:
        key = "lunisolar" if choice in _LUNISOLAR else choice
        say(cs(f"calendar_set_{key}", lang, choice=choice), lang)


def _cmd_auto():
    lang = _lang()
    forget("calendar", lang)
    say(cs("calendar_auto", lang), lang)


@exits_on_user_error
def main():
    lang = _lang()
    run("linecast calendar", "%(prog)s [show | <calendar> | auto]",
        cs("calendar_description", lang),
        (("show", show_help("calendar", lang)),
         *((choice, cs(f"calendar_help_{choice}", lang))
           for choice in SETTING["calendar"].choices),
         ("auto", cs("calendar_help_auto", lang))),
        _cmd_set, _cmd_auto, _cmd_show, metavar="<calendar>")


if __name__ == "__main__":
    main()
