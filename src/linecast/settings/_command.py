"""What the settings commands share: saving a choice, clearing it,
saying what is in force, and reading the command line.

The words are each command's own, in the CLI table (cli_i18n) under its
name; this is the plumbing under them, and the lines every command
says the same way.  A settings command prints every time it runs, so it
reads its words as it builds its parser, in the language cli_lang()
gives: the run's --lang, which dispatch took off the line, or the
saved or terminal's language.
"""

from linecast._commands import formatter_class, parser_class
from linecast._config import read_config, save_config
from linecast._parsers import VersionAction
from linecast._commands import say
from linecast.cli_i18n import cs, or_list


def remember(key, value, lang="en"):
    """Save *value* as the setting *key* in config.json."""
    config = read_config()
    config[key] = value
    save_config(config, lang)


def forget(key, lang="en"):
    """Clear the saved setting *key*. config.json is written only when
    it held one."""
    config = read_config()
    if config.pop(key, None) is not None:
        save_config(config, lang)


def show_help(name, lang):
    """The help for `show`, the first subcommand of every setting."""
    return cs("setting_help_show", lang, name=name)


def fix_line(name, choices, lang, key="setting_run_to_fix"):
    """The line that says how to fix a setting: "Run 'linecast units
    metric' or 'linecast units imperial' to fix it."  The commands are
    code; only the words around them are the language's."""
    return cs(key, lang, commands=or_list(
        [f"'linecast {name} {choice}'" for choice in choices], lang))


def auto_line(name, lang, key="setting_run_auto_default"):
    """The line under a saved setting that says how to clear it."""
    return cs(key, lang, command=f"linecast {name} auto")


def show(value, source, auto, fixed, lang, saved=None, defaults=("auto",)):
    """Print what the next run will use, and why.

    The first line is *value* and, in brackets, where it came from;
    the lines under it say how to change it.  *source* is the
    resolver's: one of *defaults* when the default decided, "config"
    when the saved setting did, else the flag or the variable that
    overrides the saved setting.  *auto* is what the brackets hold for
    the default, then the lines printed under it; *fixed* is the line
    printed under a saved setting; *saved* is the saved setting as the
    line about an override names it, or None when nothing is saved.
    All of them are in *lang* already.
    """
    if source in defaults:
        tag, *lines = auto
        say(f"{value}  [{tag}]", lang)
        for line in lines:
            say(line, lang)
    elif source == "config":
        say(f"{value}  [{cs('setting_fixed', lang)}]", lang)
        say(fixed, lang)
    else:
        say(f"{value}  [{source}]", lang)
        if saved is not None:
            say(cs("setting_overridden", lang, saved=saved, source=source), lang)


def run(prog, usage, description, commands, on_set, on_auto, on_show, metavar=None,
        argv=None):
    """Read `linecast <setting> [show | <choice> | auto]` and do it.

    *commands* is each subcommand's name and help, in the order --help
    lists them: show, the choices, then auto.  A choice is handed to
    *on_set*; auto runs *on_auto*, and show, or nothing, *on_show*.
    *argv* stands in for the command line, for a setting that respells
    a choice before argparse reads it.  The texts are in the command
    line's language already.
    """
    parser = parser_class()(
        prog=prog, usage=usage, description=description,
        formatter_class=formatter_class(),
    )
    parser.add_argument("--version", action=VersionAction)
    sub = parser.add_subparsers(dest="action", metavar=metavar)
    for name, help_ in commands:
        sub.add_parser(name, help=help_)
    args = parser.parse_args(argv)
    if args.action in (None, "show"):
        on_show()
    elif args.action == "auto":
        on_auto()
    else:
        on_set(args.action)
