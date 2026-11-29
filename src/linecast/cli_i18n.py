"""The command line's words: the usage screen, every --help, the
settings commands, doctor, and the errors a command ends with before a
view opens.

The parsers are built with the CLI table's keys where their help goes,
and the help formatter (_commands.formatter_class) looks a key up only
as it prints it: building a parser resolves no language and loads no
locale file, so a run that prints no help pays nothing for these words.
A text that is not a key reads as itself, which is how argparse's own
words and the code lists (a setting's choices) pass through.

These are the strings alone, below everything that prints them; the
language a run speaks is _runtime.cli_lang's to say.
"""

import sys

from linecast._i18n import LocaleTable, fallbacks, has_text, lookup, plural_category

CLI = LocaleTable("CLI")
DOCTOR = LocaleTable("DOCTOR")

# argparse's own words, as it writes them, and the keys that stand for
# them. A language without its own text for one leaves the word to
# argparse, as English does, so English output is argparse's exactly.
ARGPARSE_WORDS = {
    "options": "argparse_options",
    "positional arguments": "argparse_positionals",
    "show this help message and exit": "help_flag",
}


def flag_lang(args):
    """The language the last --lang in *args* names, as argparse reads
    it -- `--lang ja`, `--lang=ja`, or the unambiguous `--lan` -- or None.
    Scanned rather than parsed, since a view's --help is printed before
    its parser has read the rest of the line."""
    found = None
    for i, arg in enumerate(args):
        if arg == "--":
            break
        name, eq, value = arg.partition("=")
        if name in ("--lang", "--lan"):
            if eq:
                found = value
            elif i + 1 < len(args):
                found = args[i + 1]
    return found


def take_lang(args):
    """(*args* without any --lang and its value, the language the last
    one names or None), for the commands whose parsers have no --lang."""
    rest, found = [], None
    i = 0
    while i < len(args):
        name, eq, value = args[i].partition("=")
        if name in ("--lang", "--lan") and (eq or i + 1 < len(args)):
            found = value if eq else args[i + 1]
            i += 1 if eq else 2
            continue
        if args[i] == "--":
            rest.extend(args[i:])
            break
        rest.append(args[i])
        i += 1
    return rest, found


def cs(key, lang, /, **kwargs):
    """The CLI table's text for *key* in *lang*."""
    return lookup(CLI, key, lang, **kwargs)


def ds(key, lang, /, **kwargs):
    """The DOCTOR table's text for *key* in *lang*."""
    return lookup(DOCTOR, key, lang, **kwargs)


def counted(table, key, lang, n, /, **kwargs):
    """*table*'s text for *key* with a count in it, *n*: the language's
    own form for the count where it has one (key_one, key_few,
    key_many; key_zero, key_two and key_other where its plural rule
    has them), else *key* itself, which is what English has."""
    variant = f"{key}_{plural_category(lang, n)}"
    if has_text(table, variant, lang):
        key = variant
    return lookup(table, key, lang, **kwargs)


def own(key, lang):
    """Whether *lang* has text of its own for *key*, rather than
    English's."""
    return any(code != "en" and key in (CLI.get(code) or {}) for code in fallbacks(lang))


def or_list(items, lang):
    """*items*, choices typed as they are, joined with the language's
    "or": "radar or satellite", "km/h, m/s, mph, or kn"."""
    items = list(items)
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return cs("or_two", lang, first=items[0], last=items[1])
    return cs("or_more", lang, rest=", ".join(items[:-1]), last=items[-1])


def say(text, lang, file=None):
    """Print a line of the command line's text."""
    print(text, file=sys.stdout if file is None else file)
