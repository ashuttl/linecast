"""The commands, and the one line the help pages say about each.

`linecast --help` lists them, and each view command's own --help opens
with its line, so both come from here.  The page itself is laid out by
argparse's help formatter, which is what colours and wraps every other
help page: the names go in as positional metavars, which argparse
never parses, only prints.
"""

import sys

from linecast import _config

# The one line each says, as a key in the CLI table, which the help
# formatter reads when it prints.
VIEWS = tuple((name, f"blurb_{name}") for name in
              ("weather", "sunshine", "moon", "sky", "tides", "radar", "maps"))

HOUSEKEEPING = tuple((name, f"blurb_{name}") for name in ("link", "doctor", "completion"))


def _choices(choices):
    """The fill for a setting's line: {choices}, its choices joined with
    the language's "or" ("metric or imperial"), for the lines that list
    them all."""
    def kwargs_for(lang):
        from linecast.cli_i18n import or_list
        return {"choices": or_list(choices, lang)} if choices else {}
    return kwargs_for


# The settings, in the order the help page lists them; each one's line
# is declared with the rest of it, in _config.SETTINGS, and filled with
# its choices (HELP_FILL below).
SETTINGS = tuple((setting.name, setting.blurb) for setting in _config.SETTINGS)

BLURB = dict(VIEWS + SETTINGS + HOUSEKEEPING)
# The names alone: the views are the commands with a short name of their
# own (linecast link), and all three are what the completions offer.
VIEW_NAMES = tuple(name for name, _blurb in VIEWS)
COMMAND_NAMES = tuple(BLURB)


# The fill for a help text built from code (a list of choices, the
# language codes), by its key: a function of the language, called when
# the text is printed.  Registering costs a parser one dict entry, so the
# parsers need not resolve a language to be built.
HELP_FILL = {setting.blurb: _choices(setting.choices) for setting in _config.SETTINGS}


def fill(key, kwargs_for):
    """*key*, with *kwargs_for* -- a function of the language returning
    the keyword arguments its text takes -- kept for when it is printed."""
    HELP_FILL[key] = kwargs_for
    return key


def translate(text, lang):
    """*text*, as it reached the help formatter, in *lang*: a key read
    from the CLI table with the fill registered for it, argparse's own
    word where the language has one of its own, or anything else as it
    is."""
    from linecast._i18n import lookup
    from linecast.cli_i18n import ARGPARSE_WORDS, CLI, cs, own
    key = ARGPARSE_WORDS.get(text)
    if key is not None:
        return cs(key, lang) if own(key, lang) else text
    kwargs_for = HELP_FILL.get(text)
    return lookup(CLI, text, lang, **(kwargs_for(lang) if kwargs_for else {}))


def say(text, lang, file=None):
    """Print a line of the command line's text to *file* (stdout by
    default), its right-to-left runs ordered for the terminal
    (terminal.bidi.printed), whatever language the rest is in."""
    file = sys.stdout if file is None else file
    if not text.isascii():
        from linecast.terminal.bidi import printed
        text = printed(text, lang, file)
    print(text, file=file)


def formatter_class():
    """argparse's help formatter, keeping hyphenated words whole and
    speaking the command line's language.

    The stock one wraps at hyphens, which cuts fr-CA and zh-Hant in two
    at the end of a line.  A newline in a flag's help starts a new line,
    so a long list of choices can stand apart from what they do.  A
    command's subcommands are listed without argparse's {show,set,…}
    line over them, which only repeats their names.  It is fetched, not
    imported, so this module, which every run of `linecast` loads, loads
    without argparse: a run that parses no flags, `linecast --version`
    say, never imports it.

    The help, the descriptions and the section titles reach it as keys
    of the CLI table (cli_i18n), and it reads them in the methods only
    printing calls -- never in __init__ or _expand_help, which Python
    3.14 and later call as each flag is added, to check its help -- so a
    parser is built without a language.  Text wider than its characters
    (CJK) or narrower (Thai's marks) wraps by terminal cells.
    """
    import argparse
    import textwrap

    def wrap(text, width):
        if text.isascii():
            return textwrap.wrap(text, width, break_on_hyphens=False)
        from linecast.terminal.textwidth import visible_len, wrap_display_width
        if visible_len(text) == len(text):
            return textwrap.wrap(text, width, break_on_hyphens=False)
        return wrap_display_width(text, width)

    class Formatter(argparse.HelpFormatter):
        _cli_lang = None

        def _lang(self):
            if self._cli_lang is None:
                from linecast._runtime import cli_lang
                self._cli_lang = cli_lang()
            return self._cli_lang

        def _words(self, text):
            return translate(text, self._lang())

        def add_argument(self, action):
            if isinstance(action, argparse._SubParsersAction):
                for sub in action._get_subactions():
                    super().add_argument(sub)
            else:
                super().add_argument(action)

        def start_section(self, heading):
            super().start_section(self._words(heading) if heading else heading)

        class _Section(argparse.HelpFormatter._Section):
            # argparse writes a title and a colon, "%(heading)s:", inside
            # this method; a language with its own (argparse_heading)
            # has the colon traded on the title's line once it is written
            def format_help(self):
                text = super().format_help()
                heading = self.heading
                if text and heading and heading is not argparse.SUPPRESS:
                    from linecast.cli_i18n import cs, own
                    lang = self.formatter._lang()
                    if own("argparse_heading", lang):
                        text = text.replace(f"{heading}:",
                                            cs("argparse_heading", lang, heading=heading), 1)
                return text

        def add_usage(self, usage, actions, groups, prefix=None):
            if prefix is None:
                from linecast.cli_i18n import cs, own
                if own("argparse_usage", self._lang()):
                    prefix = cs("argparse_usage", self._lang())
            super().add_usage(usage, actions, groups, prefix)

        def _split_lines(self, text, width):
            return [line for part in self._words(text).split("\n")
                    for line in wrap(part, width)]

        def _fill_text(self, text, width, indent):
            text = self._words(text)
            if text.isascii():
                return textwrap.fill(text, width, initial_indent=indent,
                                     subsequent_indent=indent, break_on_hyphens=False)
            return "\n".join(indent + line
                             for line in wrap(text, max(width - len(indent), 1)))

    return Formatter


def parser_class():
    """argparse's parser, taking "-33.87,151.21" for a value.

    Before Python 3.14 argparse read anything that starts with a dash
    and is not a plain number as an option, so a place south of the
    equator or west of Greenwich, given as coordinates, was refused:
    "--location: expected one argument".  This is the rule 3.14 uses.
    Subcommands made from it are made from it too.

    Its error line is in the command line's language where that has
    the words; in English, and in a language without them, argparse
    writes it, as it always has.  What argparse says went wrong stays
    in English (unrecognized arguments, an invalid choice).
    """
    import argparse
    import re

    class Parser(argparse.ArgumentParser):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self._negative_number_matcher = re.compile(r"-\.?\d")

        def _print_message(self, message, file=None):
            # a help page or an error, through the same pass as the rest
            # of the command line's text
            if message and not message.isascii():
                from linecast._runtime import cli_lang
                from linecast.terminal.bidi import printed
                message = printed(message, cli_lang(), file or sys.stderr)
            super()._print_message(message, file)

        def error(self, message):
            from linecast._runtime import cli_lang
            from linecast.cli_i18n import cs, own
            lang = cli_lang()
            if not own("argparse_error", lang):
                super().error(message)
            self.print_usage(sys.stderr)
            self.exit(2, cs("argparse_error", lang, prog=self.prog, message=message) + "\n")

    return Parser


def help_text(version):
    """The `linecast --help` page, formatted like every command's own."""
    parser = parser_class()(
        prog="linecast", usage="%(prog)s <command> [options]", add_help=False,
        formatter_class=formatter_class(),
        description=fill("usage_description", lambda lang: {"version": version}),
        epilog="usage_epilog")
    sections = (("section_commands", VIEWS),
                ("section_settings", SETTINGS),
                ("section_housekeeping", HOUSEKEEPING))
    for title, rows in sections:
        group = parser.add_argument_group(title)
        for name, blurb in rows:
            group.add_argument(name, metavar=f"linecast {name}", help=blurb)
    return parser.format_help().rstrip()
