"""Show or set the preferred icon set.

Usage: linecast icons [show]
       linecast icons nerd
       linecast icons emoji
       linecast icons plain
       linecast icons auto

Precedence for every command: --icons/--emoji flags > LINECAST_ICONS env >
saved icons (this command) > detection (Nerd Font glyphs where the
terminal bundles them, emoji on other interactive terminals, plain
Unicode when piped).
"""

from linecast._config import saved
from linecast._commands import say
from linecast.cli_i18n import cs
from linecast.settings._command import auto_line, fix_line, forget, remember, run, show, show_help
from linecast._log import exits_on_user_error


def _lang():
    from linecast._runtime import cli_lang
    return cli_lang()


def _cmd_show():
    """What the next run will use, and why."""
    import os
    from linecast._runtime import resolve_icons
    lang = _lang()
    icons, source = resolve_icons(None, os.environ)
    show(icons, source,
         ("auto", cs("icons_detected", lang), fix_line("icons", ("nerd|emoji|plain",), lang)),
         auto_line("icons", lang), lang, saved("icons"))


def _cmd_set(icons):
    lang = _lang()
    remember("icons", icons, lang)
    say(cs(f"icons_set_{icons}", lang), lang)


def _cmd_auto():
    lang = _lang()
    forget("icons", lang)
    say(cs("icons_auto", lang), lang)


@exits_on_user_error
def main():
    lang = _lang()
    run("linecast icons", "%(prog)s [show | nerd | emoji | plain | auto]",
        cs("icons_description", lang),
        (("show", show_help("icons", lang)),
         ("nerd", cs("icons_help_nerd", lang)),
         ("emoji", cs("icons_help_emoji", lang)),
         ("plain", cs("icons_help_plain", lang)),
         ("auto", cs("icons_help_auto", lang))),
        _cmd_set, _cmd_auto, _cmd_show)


if __name__ == "__main__":
    main()
