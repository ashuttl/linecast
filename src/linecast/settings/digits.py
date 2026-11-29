"""Show or set the digits numbers are written in.

Usage: linecast digits [show]
       linecast digits latin
       linecast digits native
       linecast digits auto

Precedence: LINECAST_DIGITS env > saved digits (this command) > default
(the language's own digits where it has them, which is Persian today;
0-9 otherwise). JSON output keeps ASCII digits whatever this says.
"""

import os

from linecast.terminal.bidi import resolve_digits
from linecast._config import SETTING, saved
from linecast._runtime import resolve_lang
from linecast._commands import say
from linecast.cli_i18n import cs
from linecast.settings._command import auto_line, fix_line, forget, remember, run, show, show_help
from linecast._log import exits_on_user_error


def _lang():
    from linecast._runtime import cli_lang
    return cli_lang()


def _cmd_show():
    """What the next run will use, and why."""
    words = _lang()
    lang, _source = resolve_lang(None, os.environ)
    choice, source = resolve_digits(lang)
    show(choice, source,
         (cs("digits_auto_tag", words), fix_line("digits", SETTING["digits"].choices, words)),
         auto_line("digits", words, "setting_run_auto_again"), words, saved("digits"))


def _cmd_set(choice):
    lang = _lang()
    remember("digits", choice, lang)
    say(cs(f"digits_set_{choice}", lang), lang)


def _cmd_auto():
    lang = _lang()
    forget("digits", lang)
    say(cs("digits_auto", lang), lang)


@exits_on_user_error
def main():
    lang = _lang()
    run("linecast digits", "%(prog)s [show | latin | native | auto]",
        cs("digits_description", lang),
        (("show", show_help("digits", lang)),
         ("latin", cs("digits_help_latin", lang)),
         ("native", cs("digits_help_native", lang)),
         ("auto", cs("setting_help_auto_language", lang))),
        _cmd_set, _cmd_auto, _cmd_show)


if __name__ == "__main__":
    main()
