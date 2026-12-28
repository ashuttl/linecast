"""The settings panel of a live view: `,` lists the settings the view
reads, each with its value and where that came from, and Enter opens a
setting's choices.

A choice is in force at once and for as long as the view runs
(_config.SESSION); the last row saves what was chosen, as `linecast
units metric` and the other commands do.  Under the choices are the
command's own line of help for the highlighted one, and the command.

The panel is the live loop's, as the help panel is, so it takes the keys
and is drawn the same way over every view.  What a change means is the
view's (terminal.live.LiveApp.setting_changed).
"""

import os
import unicodedata

from linecast import _config
from linecast._i18n import LANGUAGE_CODES, LANGUAGE_NAMES, VARIANT_NAMES, VARIANTS, own_name
from linecast.cli_i18n import cs, ds
from linecast.terminal import live as _live
from linecast.terminal.color import bg, fg
from linecast.terminal.help_i18n import hs
from linecast.terminal.keys import list_row
from linecast.terminal.textwidth import fit, pad, visible_len
from linecast.terminal.theme import surface_bg

AUTO = None     # the choice that follows the country, the language or the terminal
BOLD, BOLD_OFF = "\x1b[1m", "\x1b[22m"
_SAVE = "save"  # the row that saves, beside the settings' names
_LONG = 12      # a longer list is narrowed by typing


def _fold(text):
    """*text* as it is compared with what was typed: no case, no accents."""
    return "".join(ch for ch in unicodedata.normalize("NFKD", text.casefold())
                   if not unicodedata.combining(ch))


# ---------------------------------------------------------------------------
# What a setting is, and where from
# ---------------------------------------------------------------------------
def names(app):
    """The settings the panel lists for *app*.  The dates and the digits
    are a question only in a language that has others of its own, or
    where one has been chosen."""
    from linecast._i18n import setting
    lang = app.runtime.lang

    def asked(name):
        if name == "digits":
            return setting(lang, "digits") is not None
        if name == "dates":
            return (setting(lang, "civil_calendar") != "gregorian"
                    or _config.chosen("dates")[0] is not None)
        return True

    return [name for name in app.settings if asked(name)]


def value(app, name):
    """The value in force, as the setting spells it."""
    runtime = app.runtime
    if name == "language":
        return runtime.lang
    if name == "units":
        return "metric" if runtime.metric else "imperial"
    if name == "wind":
        return runtime.wind_unit
    if name == "clock":
        return "24" if runtime.use_24h else "12"
    if name == "week":
        return runtime.week_start
    if name == "dewpoint":
        return "on" if runtime.dewpoint else "off"
    if name == "icons":
        return runtime.icons
    if name == "digits":
        from linecast.terminal.bidi import resolve_digits
        return resolve_digits(runtime.lang)[0]
    if name == "dates":
        from linecast.astro.calendars.civil import SOLAR_HIJRI, resolve_dates
        return "solar-hijri" if resolve_dates(runtime.lang)[0] == SOLAR_HIJRI else "gregorian"
    return getattr(app, f"{name}_name") or "none"


def _flag(name):
    """The flag this run was given for *name*, as it was typed, or None."""
    from linecast import _runtime
    args = _runtime.ARGS
    if name == "units":
        return next((f"--{flag}" for flag in ("metric", "imperial")
                     if getattr(args, flag, False)), None)
    if name == "icons" and getattr(args, "emoji", False):
        return "--emoji"
    flag = {"language": "lang", "week": "week_start", "wind": "wind_units"}.get(name, name)
    given = getattr(args, flag, None)
    if not given:
        return None
    return f"--{given}h" if name == "clock" else "--" + flag.replace("_", "-")


def _override(app, name):
    """The environment variable that stands above *name*'s saved value,
    or None."""
    setting = _config.SETTING[name]
    own = app.runtime._legacy_units_env if name == "units" else None
    return next((var for var in (own, setting.env)
                 if var and setting.read(os.environ.get(var, "")) is not None), None)


def source(app, name):
    """Where the value came from, in a word or two: `auto`, the flag, the
    variable, "saved", or "not saved" for a choice only this run has."""
    lang = app.runtime.lang
    if name in _config.SESSION:
        if unsaved(name):
            return hs("unsaved", lang)
        return "auto" if _config.SESSION[name] is None else hs("saved", lang)
    if _flag(name):
        return _flag(name)
    if _override(app, name):
        return _override(app, name)
    return hs("saved", lang) if _config.saved(name) is not None else "auto"


def unsaved(name):
    return name in _config.SESSION and _config.SESSION[name] != _config.saved(name)


# ---------------------------------------------------------------------------
# The choices, and their words
# ---------------------------------------------------------------------------
def label(name, lang):
    """The setting's name.  The language's own is given in English too, so
    a reader who has landed in one they cannot read can find the way out."""
    text = ds(name, lang)
    english = ds(name, "en")
    return f"{text} · {english}" if name == "language" and text != english else text


def title(app, name, choice):
    """A choice as the list shows it."""
    if choice is AUTO:
        return "auto"
    if name == "language":
        return own_name(choice) or choice
    return app.setting_title(name, choice)


def choices(app, name):
    """The choices in the order the list shows them, `auto` first."""
    if name == "language":
        # each regional variant after its base
        return [AUTO, *(c for code in LANGUAGE_CODES
                        for c in (code, *(v for v, base in VARIANTS.items() if base == code)))]
    every = list(_config.SETTING[name].choices)
    if name in ("calendar", "culture"):
        every = ["none", *sorted((c for c in every if c != "none"),
                                 key=lambda c: title(app, name, c).casefold())]
    return [AUTO, *every]


def describe(name, choice, lang):
    """The command's line of help for a choice, "" where its title is all
    there is to say."""
    word = "auto" if choice is AUTO else choice
    if name == "language":
        return "" if choice is not AUTO else cs("language_run_auto", lang)
    if choice is AUTO and name in ("dates", "digits"):
        return cs("setting_help_auto_language", lang)
    if name == "culture" and word not in ("none", "auto"):
        return ""
    if name == "hours" and word.startswith("islamic-"):
        from linecast.astro.hours.prayer_times import METHODS
        method = METHODS.get(word.partition("-")[2])
        if method:
            return cs("hours_help_method", lang, name=method[0])
    return cs(f"{name}_help_{word.replace('-', '_').replace('/', '')}", lang)


def _found_by(app, name, choice):
    """What typing is matched against."""
    words = [title(app, name, choice), choice or "auto"]
    if name == "language" and choice:
        words.append(LANGUAGE_NAMES.get(choice) or VARIANT_NAMES.get(choice, ""))
    return [_fold(word) for word in words]


# ---------------------------------------------------------------------------
# Changing one
# ---------------------------------------------------------------------------
def choose(app, name, choice):
    """Put *choice* in force in the running view."""
    from linecast._runtime import with_setting
    before = dict(_config.SESSION)
    _config.SESSION[name] = choice
    app.setting_changed(name, with_setting(app.wanted_runtime(), name), before)


def keep(name, choice):
    """Take a choice made with the view's own key, the moon's `c` or the
    sky's `t`, so the panel shows it and can save it."""
    _config.SESSION[name] = choice or "none"


def save(app):
    """Write what was chosen to config.json, and say how it went."""
    from linecast._log import UserError
    lang = app.runtime.lang
    chosen = [name for name in _config.SESSION if unsaved(name)]
    config = _config.read_config()
    for name in chosen:
        if _config.SESSION[name] is None:
            config.pop(name, None)
        else:
            config[name] = _config.SESSION[name]
    try:
        _config.save_config(config, lang)
    except UserError as exc:
        return str(exc)
    for name in chosen:
        # The next run reads the variable first: say so now
        if _override(app, name):
            return cs("setting_overridden", lang, saved=_config.SESSION[name] or "auto",
                      source=_override(app, name))
    return hs("settings_saved", lang)


# ---------------------------------------------------------------------------
# The panel
# ---------------------------------------------------------------------------
class SettingsPanel:
    """The panel's state: closed, on the list of settings, or on the
    choices of one (*name*).  It owns the input while it is open."""

    key = "key:,"

    def __init__(self, app):
        self.app = app
        self.open = False
        self.name = None      # the setting whose choices are listed
        self.sel = 0          # the highlighted row of the list on screen
        self.query = ""       # what has been typed to narrow the choices
        self.note = ""        # what saving came to
        self.hits = {}        # terminal row -> index, from the last paint
        self.bounds = (0, 0)  # the box's first and last columns

    # -- the rows ----------------------------------------------------------
    def rows(self):
        """What the rows of the list on screen stand for."""
        if self.name is None:
            rows = names(self.app)
            return rows + [_SAVE] if any(unsaved(n) for n in _config.SESSION) else rows
        every = choices(self.app, self.name)
        wanted = _fold(self.query.strip())
        if not wanted:
            return every
        found = [(c, _found_by(self.app, self.name, c)) for c in every]
        return ([c for c, words in found if any(w.startswith(wanted) for w in words)]
                + [c for c, words in found if any(wanted in w for w in words)
                   and not any(w.startswith(wanted) for w in words)])

    def typing(self):
        """Whether letters narrow the list on screen."""
        return (self.open and self.name is not None
                and len(choices(self.app, self.name)) > _LONG)

    def _current(self):
        """The row of the choice in force: `auto` where that is what
        gives the value."""
        given = source(self.app, self.name) != "auto"
        if self.name in _config.SESSION:
            given = _config.SESSION[self.name] is not None
        return value(self.app, self.name) if given else AUTO

    # -- the input ---------------------------------------------------------
    def close(self):
        self.open, self.name, self.query, self.note = False, None, "", ""

    def _back(self):
        """From the choices to the settings, on the one they were of."""
        name, self.name, self.query = self.name, None, ""
        self.sel = self.rows().index(name) if name in self.rows() else 0

    def _enter(self):
        rows = self.rows()
        if not rows:
            return
        row = rows[min(self.sel, len(rows) - 1)]
        self.note = ""
        if self.name is not None:
            choose(self.app, self.name, row)
            self._back()
        elif row == _SAVE:
            self.note = save(self.app)
            self.sel = 0
        else:
            self.name = row
            current = self._current()
            self.sel = self.rows().index(current) if current in self.rows() else 0

    def handle(self, action):
        """Take one key or mouse report.  False for one that is not the
        panel's: any while it is closed, but its own key."""
        if not self.open:
            if action != self.key:
                return False
            self.open, self.sel = True, 0
            return True
        if isinstance(action, tuple):
            self._mouse(*action[1:])
        elif (row := list_row(action, self.sel, len(self.rows()))) is not None:
            self.sel = row
        elif action == "key:enter":
            self._enter()
        elif action == "escape" and self.name is not None:
            self._back()
        elif action in ("escape", "quit", self.key):
            self.close()
        elif action == "key:backspace":
            self.query, self.sel = self.query[:-1], 0
        elif action == "key:kill":
            self.query, self.sel = "", 0
        elif isinstance(action, str) and action.startswith("char:"):
            self.query, self.sel = self.query + action[5:], 0
        return True

    def _move(self, step):
        self.sel = (self.sel + step) % max(1, len(self.rows()))

    def _mouse(self, code, col, row, released):
        from linecast.terminal.keys import wheel_code
        if wheel_code(code) in (64, 65):
            self._move(-1 if wheel_code(code) == 64 else 1)
        elif code & 0b11 == 0 and code < 32 and not released:
            if not (self.bounds[0] <= col <= self.bounds[1]):
                self.close()
            elif row in self.hits:
                self.sel = self.hits[row]
                self._enter()

    # -- the picture -------------------------------------------------------
    def _settings(self, cols):
        """The list of settings: (lines, heading, foot)."""
        app, lang = self.app, self.app.runtime.lang
        listed = [name for name in self.rows() if name != _SAVE]
        cells = [(label(name, lang), title(app, name, value(app, name)), source(app, name))
                 for name in listed]
        widths = [max((visible_len(cell[i]) for cell in cells), default=0) for i in range(3)]
        room = max(6, cols - 12 - widths[0] - widths[2])
        lines = [f" {pad(a, widths[0])}  {pad(fit(b, room), min(room, widths[1]))}  {c}"
                 for a, b, c in cells]
        if len(listed) < len(self.rows()):
            lines.append(f" {BOLD}{hs('save_settings', lang)}{BOLD_OFF}")
        return lines, hs("settings", lang), [self.note] if self.note else []

    def _choices(self, cols):
        """The choices of one setting, and what the highlighted one is."""
        name, lang = self.name, self.app.runtime.lang
        rows, current = self.rows(), self._current()
        titles = [title(self.app, name, row) for row in rows]
        width = max(map(visible_len, titles), default=0)
        lines = []
        for row, text in zip(rows, titles):
            mark = "●" if row == current else " "
            # the word the command takes, where the title is not it
            word = "" if row in (AUTO, text) else row
            lines.append(f" {mark} {pad(text, width)}  {word}".rstrip())
        if not rows:
            return [" –"], label(name, lang), []
        row = rows[min(self.sel, len(rows) - 1)]
        about = describe(name, row, lang)
        return lines, label(name, lang), [
            *([about] if about else []), f"linecast {name} {'auto' if row is AUTO else row}"]

    def _foot_rows(self, width):
        """The most rows the foot takes at *width* for any choice, so the
        box holds still as the highlight moves."""
        from linecast.terminal.help import wrap
        lang = self.app.runtime.lang
        abouts = (describe(self.name, c, lang) for c in choices(self.app, self.name))
        return 1 + max(len(wrap(about, width)) for about in abouts)

    def render(self, cols, rows):
        """The panel, as cursor-addressed escapes for the floating channel."""
        from linecast.terminal.help import wrap
        lines, heading, foot = (self._settings if self.name is None else self._choices)(cols)
        self.sel = min(self.sel, len(lines) - 1)
        listing = max(map(visible_len, lines))
        width = max(1, min(cols - 6, max(listing, 44)))
        below = [f" {line}" for text in foot for line in wrap(text, width - 1)]
        height = len(below) if self.name is None else self._foot_rows(width - 1)
        if self.typing():
            heading = f"{heading}: {self.query}▏" if self.query else f"{heading} /"
        # What the list leaves of the screen; the foot goes first
        if rows - 4 - (height + 1 if height else 0) < 3:
            below, height = [], 0
        # A rule sets the command to save apart from the settings
        saving = self.name is None and self.rows()[-1] == _SAVE
        window = max(1, rows - 3 - (height + 1 if height else 0) - saving)
        start = min(max(0, self.sel - window // 2), max(0, len(lines) - window))
        shown = lines[start:start + window]
        box = list(shown)
        ruled = len(shown) - 1 if saving and 1 < len(shown) == len(lines) - start else None
        if ruled is not None:
            box.insert(ruled, None)
        if height:
            # filled out, so that a short list keeps the width of a long one
            box += [None, *(below + [""] * (height - len(below)))[:height]]
        box = [line if line is None else pad(line, width) for line in box]
        top, left, inner = _live.menu_place(box, cols, rows)
        at = [i + (i == ruled) for i in range(len(shown))]   # each row's place in the box
        self.hits = {top + 1 + place: start + i for i, place in enumerate(at)}
        self.bounds = (left, left + inner + 1)
        return _live.menu_box(
            box, cols, rows, title=heading, sel=at[self.sel - start],
            border=fg(*_live.MUTED), fill=bg(*surface_bg(0.10)),
            more=(start > 0, start + window < len(lines)))
