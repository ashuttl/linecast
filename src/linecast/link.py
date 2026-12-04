"""Give the seven commands their short names, as links to the linecast binary.

Usage: linecast link [--dir DIR]
       linecast link --remove [--dir DIR]

2.0 installs only `linecast`; `weather`, `sunshine`, `moon`, `sky`,
`tides`, `radar` and `maps` are common words that other programs also
claim.
The binary runs as the command it is invoked by, so a link named
`moon` beside it is the moon command.  This makes those links, next
to the binary unless --dir says otherwise, and never touches a file
that is not already a link to linecast.
"""

import filecmp
import os
import sys

from linecast import _runtime
from linecast._commands import VIEW_NAMES, formatter_class, parser_class
from linecast._parsers import VersionAction
from linecast._log import exits_on_user_error
from linecast._commands import say
from linecast.cli_i18n import cs

SHORT_NAMES = VIEW_NAMES


def _binary():
    """The linecast binary as the user runs it, or None under python -m."""
    path = os.path.abspath(_runtime.INVOKED_AS or sys.argv[0] or "")
    name = os.path.splitext(os.path.basename(path))[0].lower()
    return path if name == "linecast" and os.path.isfile(path) else None


def _is_ours(path, binary):
    """True when *path* is a link to the binary, or a copy of it."""
    if os.path.islink(path):
        try:
            return os.path.samefile(os.path.realpath(path), os.path.realpath(binary))
        except OSError:
            return False
    try:
        return filecmp.cmp(path, binary, shallow=False)
    except OSError:
        return False


def linked_names():
    """The short names that run this linecast from the PATH, as links to
    it or copies: the ones a completion fixed when it is written may
    claim.  Sunshine, for one, installs /usr/bin/sunshine."""
    import shutil
    binary = _binary()
    if binary is None:
        return ()
    return tuple(name for name in SHORT_NAMES
                 if (path := shutil.which(name)) and _is_ours(path, binary))


def _make(target, binary):
    """Link, or copy where links are not allowed (Windows without the
    privilege); the console-script launcher works as a copy.  The CLI
    key that says which."""
    try:
        os.symlink(binary, target)
        return "link_linked"
    except (OSError, NotImplementedError):
        import shutil
        shutil.copy2(binary, target)
        return "link_copied"


def _link(directory, binary, lang):
    made, kept, refused = [], [], []
    ext = os.path.splitext(binary)[1] if sys.platform == "win32" else ""
    for name in SHORT_NAMES:
        target = os.path.join(directory, name + ext)
        if os.path.lexists(target):
            if _is_ours(target, binary):
                kept.append(name)
            else:
                refused.append(name)
            continue
        made.append((name, _make(target, binary)))
    if made:
        say(cs("link_in", lang, directory=directory), lang)
    for name, how in made:
        say("  " + cs(how, lang, name=name), lang)
    if kept:
        say(cs("link_kept", lang, names=", ".join(kept)), lang)
    for name in refused:
        say(cs("link_refused", lang, name=name), lang)
    if made and directory not in os.environ.get("PATH", "").split(os.pathsep):
        say(cs("link_not_on_path", lang, directory=directory), lang)
    return 1 if refused else 0


def _remove(directory, binary, lang):
    removed, refused = [], []
    ext = os.path.splitext(binary)[1] if sys.platform == "win32" else ""
    for name in SHORT_NAMES:
        target = os.path.join(directory, name + ext)
        if not os.path.lexists(target):
            continue
        if _is_ours(target, binary):
            os.remove(target)
            removed.append(name)
        else:
            refused.append(name)
    say(cs("link_removed", lang, names=", ".join(removed)) if removed
        else cs("link_none_removed", lang), lang)
    for name in refused:
        say(cs("link_not_ours", lang, name=name), lang)
    return 1 if refused else 0


def link_parser():
    """The parser, shared with generated shell completions."""
    parser = parser_class()(
        prog="linecast link",
        description="link_description",
        formatter_class=formatter_class(),
    )
    parser.add_argument("--version", action=VersionAction)
    parser.add_argument("--dir", default=None, help="link_dir_help")
    parser.add_argument("--remove", action="store_true", help="link_remove_help")
    return parser


@exits_on_user_error
def main():
    args = link_parser().parse_args()
    lang = _runtime.cli_lang()

    binary = _binary()
    if binary is None:
        say(cs("link_no_binary", lang), lang, sys.stderr)
        sys.exit(1)
    directory = os.path.abspath(args.dir) if args.dir else os.path.dirname(binary)
    if not os.path.isdir(directory):
        say(cs("link_not_a_directory", lang, directory=directory), lang, sys.stderr)
        sys.exit(1)
    try:
        sys.exit(_remove(directory, binary, lang) if args.remove
                 else _link(directory, binary, lang))
    except OSError as e:
        # A package manager's bin directory, such as /usr/bin or the Nix
        # store, is not the user's to write in.
        say(cs("link_cannot_write", lang, directory=directory, reason=e.strerror),
            lang, sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
