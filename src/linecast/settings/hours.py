"""Show or set the system of hours the sunshine command reads the day in.

Usage: linecast hours [show]
       linecast hours halachic | halachic-mga
       linecast hours roman
       linecast hours japanese
       linecast hours islamic
       linecast hours swahili
       linecast hours none
       linecast hours auto

Precedence: sunshine's --hours flag > this setting > the language's
own (swahili with --lang sw) > none.
"""

from linecast._config import saved
from linecast._commands import say
from linecast.cli_i18n import cs, or_list
from linecast.settings._command import auto_line, forget, remember, run, show, show_help
from linecast._log import exits_on_user_error

# The systems with a line of their own when set; a prayer-time
# convention (islamic-mwl) is said by the convention's name.
_SET = ("halachic", "halachic-mga", "roman", "japanese", "islamic", "swahili",
        "islamic-hanafi", "islamic-shafii")


def _lang():
    from linecast._runtime import cli_lang
    return cli_lang()


def _key(choice):
    return choice.replace("-", "_")


def _cmd_show():
    lang = _lang()
    kept = saved("hours")
    named = ("halachic", "halachic-mga", "roman", "japanese", "islamic", "swahili")
    commands = or_list([f"'linecast hours {named[0]}'", *(f"'{c}'" for c in named[1:])], lang)
    show(kept or "auto", "config" if kept else "auto",
         (cs("hours_natural", lang), cs("hours_run_to_choose", lang, commands=commands)),
         auto_line("hours", lang, "hours_run_auto"), lang)


def _cmd_set(choice):
    lang = _lang()
    remember("hours", choice, lang)
    if choice == "none":
        say(cs("hours_set_none", lang), lang)
    elif choice in _SET:
        say(cs(f"hours_set_{_key(choice)}", lang, choice=choice), lang)
    else:
        from linecast.astro.hours.prayer_times import METHODS
        method = choice.partition("-")[2]
        say(cs("hours_set_method", lang, choice=choice, name=METHODS[method][0]), lang)


def _cmd_auto():
    lang = _lang()
    forget("hours", lang)
    say(cs("hours_auto", lang), lang)


@exits_on_user_error
def main():
    from linecast.astro.hours.prayer_times import METHODS
    lang = _lang()
    run("linecast hours", "%(prog)s [show | <hours> | auto]",
        cs("hours_description", lang),
        (("show", show_help("hours", lang)),
         *((choice, cs(f"hours_help_{_key(choice)}", lang))
           for choice in ("halachic", "halachic-mga", "roman", "japanese", "islamic",
                          "islamic-hanafi", "islamic-shafii")),
         *((f"islamic-{key}", cs("hours_help_method", lang, name=name))
           for key, (name, _fajr, _isha, _maghrib) in METHODS.items()),
         ("swahili", cs("hours_help_swahili", lang)),
         ("none", cs("hours_help_none", lang)),
         ("auto", cs("hours_help_auto", lang))),
        _cmd_set, _cmd_auto, _cmd_show, metavar="<hours>")


if __name__ == "__main__":
    main()
