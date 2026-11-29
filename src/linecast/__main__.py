"""python -m linecast / linecast CLI entry point."""

import errno
import os
import sys
from linecast._commands import SETTINGS, VIEW_NAMES, help_text
from linecast._completion import available_shells, completion_help, render_completion


def sky_now():
    """The Moon tonight, in one line, for the foot of the help page.

    The help page is where linecast introduces itself, and this is the
    one thing it can say about the sky without a place or a network:
    the phase is arithmetic on the clock. Nothing here is worth failing
    the help page over, so any trouble returns an empty string.
    """
    try:
        from datetime import datetime, timezone
        from types import SimpleNamespace
        from linecast._i18n import fmt_percent, moon_name
        from linecast._runtime import cli_lang, resolve_icons
        from linecast.astro.ephemeris import moon_illuminated_fraction
        from linecast.cli_i18n import cs
        from linecast.moon.phase import moon_phase
        from linecast.terminal import theme
        now = datetime.now(timezone.utc)
        icons, _source = resolve_icons()
        runtime = SimpleNamespace(icons=icons, lang=cli_lang())
        idx, _name, icon = moon_phase(now, runtime, bg_color=theme.theme_bg)
        return cs("moon_tonight", runtime.lang, icon=icon, name=moon_name(idx, runtime),
                  percent=fmt_percent(moon_illuminated_fraction(now) * 100, runtime))
    except Exception:
        return ""


COMMANDS = {
    "weather": "linecast.weather.view",
    "sunshine": "linecast.sunshine.view",
    "moon": "linecast.moon.view",
    "sky": "linecast.sky.view",
    "tides": "linecast.tides.view",
    "radar": "linecast.radar.view",
    "maps": "linecast.maps.view",
    # each setting's command is its module in settings/
    **{name: f"linecast.settings.{name}" for name, _blurb in SETTINGS},
    "link": "linecast.link",
    "doctor": "linecast.doctor",
}

# Commands for working on linecast itself: they dispatch, but the help
# page and the completions do not mention them.
HIDDEN = {
    "prose": "linecast.prose",
}

# The commands that answer to their own name as argv[0], for users and
# distro packages that link or copy the binary under a short name. Only
# these dispatch: the utility commands (location, units, doctor) have no
# standalone spelling to honour.
STANDALONE = VIEW_NAMES


# The commands whose parsers read --lang themselves; the rest have it
# taken off their command line here (_lang_off), into the runtime.
OWN_LANG = (*VIEW_NAMES, *HIDDEN)


def _run(cmd, args, lang=None):
    # Shift argv so the subcommand sees itself as argv[0], keeping the
    # original where `linecast link` can find the binary.  *lang* is the
    # --lang taken off a command line whose command has no --lang.
    from linecast import _runtime
    _runtime.INVOKED_AS = sys.argv[0]
    _runtime.LANG_FLAG = lang
    sys.argv = [f"linecast {cmd}"] + list(args)
    if cmd in VIEW_NAMES:
        # once a day, the cached files no view will read again
        from linecast._cache import sweep
        sweep()
    import importlib
    mod = importlib.import_module(COMMANDS.get(cmd) or HIDDEN[cmd])
    mod.main()


def main():
    # A reader that closes early -- `linecast weather --print | head` --
    # ends a run with EPIPE on stdout.  That is the reader's choice, not
    # a failure: swallow it, and give the interpreter something other
    # than the broken pipe to flush at exit, or it reports the same
    # error once more on the way out.  Output shorter than the buffer
    # reaches the pipe only at that flush, so flush here, where the
    # error can still be caught.
    try:
        try:
            _main()
        finally:
            sys.stdout.flush()
    except SystemExit as exc:
        # sys.exit(message), a UserError's: the message goes out through
        # the pass the rest of the command line's text takes
        if isinstance(exc.code, str) and not exc.code.isascii():
            from linecast._runtime import cli_lang
            from linecast.terminal.bidi import printed
            exc.code = printed(exc.code, cli_lang(), sys.stderr)
        raise
    except KeyboardInterrupt:
        # Ctrl-C while a view is still fetching, or in --print: the
        # reader's choice again, not a traceback's
        sys.exit(130)
    except OSError as exc:
        if not _reader_gone(exc):
            raise
        try:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        except OSError:
            pass
        sys.exit(0)


def _reader_gone(exc):
    """Whether an error writing stdout says the reader has closed it.

    POSIX reports it as EPIPE.  Windows has no reader to signal: its C
    runtime turns the pipe's ERROR_NO_DATA into EINVAL, so on Windows
    an EINVAL from stdout is taken the same way.
    """
    if isinstance(exc, BrokenPipeError):
        return True
    return sys.platform == "win32" and exc.errno == errno.EINVAL


def _main():
    # A binary named for a command is that command: a symlink or copy
    # of the linecast binary called `weather` runs the weather command,
    # arguments untouched.  Distro packages ship the short commands as
    # symlinks to this binary, so a name some other package owns can be
    # left out without losing the command.  lower() and splitext cover
    # Windows, where the copy is weather.exe.
    prog = os.path.splitext(os.path.basename(sys.argv[0] or ""))[0].lower()
    if prog in STANDALONE:
        _run(prog, sys.argv[1:])
        return

    args = sys.argv[1:]

    # A --lang before the command's name is the run's, whatever the
    # command: `linecast --lang ja weather`, `linecast --lang ja`.
    lead = None
    name, eq, value = args[0].partition("=") if args else ("", "", "")
    if name in ("--lang", "--lan") and (eq or len(args) > 1):
        lead, args = (value, args[1:]) if eq else (args[1], args[2:])

    # The version comes from importlib.metadata, which costs more than
    # the rest of this dispatch put together, so only the branches that
    # print it look it up.
    if not args or args[0] in ("-h", "--help"):
        from linecast import __version__
        from linecast._commands import say
        from linecast._runtime import cli_lang
        _set_lang(_lang_off(args)[1] or lead)
        lang = cli_lang()
        say(help_text(__version__), lang)
        sky = sky_now()
        if sky:
            print()
            say(sky, lang)
        sys.exit(0)

    if args[0] in ("-v", "--version"):
        from linecast import __version__
        print(f"linecast {__version__}")
        sys.exit(0)

    if args[0] == "completion":
        completion_args, flag = _lang_off(args[1:])
        _set_lang(flag or lead)
        if not completion_args or completion_args[0] in ("-h", "--help"):
            from linecast._commands import say
            from linecast._runtime import cli_lang
            say(completion_help(), cli_lang())
            sys.exit(0)
        try:
            print(render_completion(completion_args[0]), end="")
        except ValueError:
            from linecast._runtime import cli_lang
            from linecast._commands import say
            from linecast.cli_i18n import cs
            lang = cli_lang()
            say(cs("completion_unknown_shell", lang, shell=completion_args[0]), lang, sys.stderr)
            say(cs("completion_shells", lang, shells=", ".join(available_shells())), lang,
                sys.stderr)
            sys.exit(2)
        sys.exit(0)

    cmd = args[0]
    if cmd not in COMMANDS and cmd not in HIDDEN:
        import difflib
        from linecast._runtime import cli_lang
        from linecast._commands import say
        from linecast.cli_i18n import cs
        _set_lang(lead)
        lang = cli_lang()
        say(cs("unknown_command", lang, command=cmd), lang, sys.stderr)
        near = difflib.get_close_matches(cmd, list(COMMANDS), n=1)
        if near:
            say(cs("did_you_mean", lang, command=f"linecast {near[0]}"), lang, sys.stderr)
        say(cs("run_help", lang), lang, sys.stderr)
        sys.exit(1)

    if cmd in OWN_LANG:
        _run(cmd, (["--lang", lead] if lead else []) + args[1:])
    else:
        rest, flag = _lang_off(args[1:])
        _run(cmd, rest, lang=flag or lead)


def _lang_off(args):
    """(*args* without any --lang and its value, the language the last
    one named or None).  A command line with no --lang costs a scan."""
    if not any(arg.startswith("--lan") for arg in args):
        return args, None
    from linecast.cli_i18n import take_lang
    return take_lang(args)


def _set_lang(lang):
    """The run's --lang, for a branch that runs no command."""
    from linecast import _runtime
    _runtime.LANG_FLAG = lang


if __name__ == "__main__":
    main()
