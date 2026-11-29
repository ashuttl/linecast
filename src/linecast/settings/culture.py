"""Show or set the sky culture the sky command draws.

Usage: linecast culture [show]
       linecast culture chinese | hawaiian | norse | … (see --help)
       linecast culture none
       linecast culture auto

Precedence: sky's --culture flag > this setting > the culture native to
the UI language (--lang zh) > the IAU sky.
"""

from linecast._config import SETTING, saved
from linecast._commands import say
from linecast.cli_i18n import cs
from linecast.settings._command import auto_line, forget, remember, run, show, show_help
from linecast._log import exits_on_user_error


def _lang():
    from linecast._runtime import cli_lang
    return cli_lang()


def _cmd_show():
    lang = _lang()
    kept = saved("culture")
    show(kept or "auto", "config" if kept else "auto",
         (cs("culture_natural", lang), cs("culture_run_to_fix", lang)),
         auto_line("culture", lang, "setting_run_auto_again" if kept == "none"
                   else "setting_run_auto_instead"), lang)


def _cmd_set(choice):
    from linecast.sky.catalogue import culture_title
    lang = _lang()
    remember("culture", choice, lang)
    if choice == "none":
        say(cs("culture_set_none", lang), lang)
    else:
        say(cs("culture_set", lang, choice=choice, title=culture_title(choice, lang)), lang)


def _cmd_auto():
    lang = _lang()
    forget("culture", lang)
    say(cs("culture_auto", lang), lang)


@exits_on_user_error
def main():
    from linecast.sky.catalogue import culture_title
    lang = _lang()
    run("linecast culture", "%(prog)s [show | <culture> | auto]",
        cs("culture_description", lang),
        (("show", show_help("culture", lang)),
         *((choice, culture_title(choice, lang))
           for choice in SETTING["culture"].choices if choice != "none"),
         ("none", cs("culture_help_none", lang)),
         ("auto", cs("culture_help_auto", lang))),
        _cmd_set, _cmd_auto, _cmd_show, metavar="<culture>")


if __name__ == "__main__":
    main()
