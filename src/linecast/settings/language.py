"""Show or set the language linecast speaks.

Usage: linecast language [show]
       linecast language fr
       linecast language auto

Precedence for every command: --lang flag > LINECAST_LANG env > saved
language (this command) > the terminal's locale (LANGUAGE, LC_ALL,
LC_MESSAGES, LANG) > English.
"""

import os
from types import SimpleNamespace

from linecast._i18n import (
    LANGUAGE_CODES, VARIANTS, canonical_language, is_language_code, own_name,
)
from linecast._commands import fill, formatter_class, parser_class
from linecast._runtime import LOCALE_VARS, cli_lang, resolve_lang
from linecast._parsers import VersionAction
from linecast._config import saved
from linecast._commands import say
from linecast.cli_i18n import cs
from linecast.settings._command import forget, remember, show
from linecast._log import exits_on_user_error


def _describe(code, lang):
    """A language's name in itself; a code linecast has no words in is
    said to read in English."""
    return own_name(code) or cs("language_unspoken", lang)


def _grid(codes, width):
    """*codes* and their own names in columns, down and then across, as
    many columns as fit in *width* terminal cells; each column's codes
    and names are padded by cells, so the codes line up whatever script
    the names are in."""
    from linecast.terminal.textwidth import pad, visible_len
    entries = [(code, own_name(code)) for code in codes]
    for columns in range(len(entries), 0, -1):
        rows = -(-len(entries) // columns)
        cols = [entries[i:i + rows] for i in range(0, len(entries), rows)]
        sizes = [(max(len(c) for c, _n in col), max(visible_len(n) for _c, n in col))
                 for col in cols]
        if columns == 1 or 2 + sum(c + 1 + n for c, n in sizes) + 2 * (len(cols) - 1) <= width:
            break
    return ["  " + "  ".join(
        f"{pad(c, cw)} {pad(n, nw)}" for (c, n), (cw, nw) in
        ((col[r], size) for col, size in zip(cols, sizes) if r < len(col))).rstrip()
            for r in range(rows)]


def _languages(lang):
    """The lines that list the languages to pick from, each under its
    own name."""
    import shutil
    width = shutil.get_terminal_size().columns - 2
    return (cs("language_pick", lang), *_grid(LANGUAGE_CODES, width),
            "  " + cs("language_variants", lang), *_grid(tuple(VARIANTS), width))


def _cmd_show():
    """What the next run will use, and why."""
    words = cli_lang()
    lang, source = resolve_lang(None, os.environ)
    # The terminal's locale decides by default, and English without one
    tag = (f"auto: {source}={os.environ[source]}" if source in LOCALE_VARS
           else cs("language_default", words))
    show(f"{lang}  {_describe(lang, words)}", "--lang" if source == "flag" else source,
         (tag, *_languages(words)),
         cs("language_run_auto", words), words,
         saved("language"), defaults=("default", *LOCALE_VARS))


def _cmd_set(lang):
    words = cli_lang()
    lang = canonical_language(lang)
    remember("language", lang, words)
    say(cs("language_set", words, code=lang, name=_describe(lang, words)), words)


def _cmd_auto():
    words = cli_lang()
    forget("language", words)
    # what auto follows from now on: the terminal, not this run's --lang
    lang, source = resolve_lang(SimpleNamespace(lang=None), os.environ)
    if source in LOCALE_VARS:
        say(cs("language_auto_locale", words, code=lang, name=_describe(lang, words),
               source=source), words)
    else:
        say(cs("language_auto_english", words), words)


@exits_on_user_error
def main():
    codes = ", ".join(LANGUAGE_CODES)
    variants = ", ".join(VARIANTS)
    parser = parser_class()(
        prog="linecast language",
        usage="%(prog)s [show | <code> | auto]",
        description="language_description",
        formatter_class=formatter_class(),
        epilog=fill("language_epilog", lambda lang: {"codes": codes, "variants": variants}),
    )
    parser.add_argument("--version", action=VersionAction)
    parser.add_argument("action", nargs="?", default="show",
                        metavar="show | <code> | auto", help="language_help_action")
    args = parser.parse_args()

    action = args.action.strip().lower()
    if action == "show":
        _cmd_show()
    elif action == "auto":
        _cmd_auto()
    elif is_language_code(action):
        _cmd_set(action)
    else:
        parser.error(cs("language_invalid", cli_lang(), value=args.action, codes=codes))


if __name__ == "__main__":
    main()
