"""A list to choose from over a live view: the sky's traditions, the
moon's calendars. One key opens the panel, and the view shows whichever
row is highlighted, so it changes as the arrows move. Enter keeps the one
shown, Escape puts the view back as it was.

The panel is the radar's theme picker: the same box, centred, drawn
by live.menu_box. The list can be longer than a short terminal, so it
scrolls, keeping the highlight in view.
"""

from linecast.terminal import live as _live
from linecast.terminal.color import bg, fg
from linecast.terminal.keys import list_row
from linecast.terminal.theme import surface_bg


class Picker:
    """The panel's state: closed, or open on a highlighted row.

    *key* is the letter that opens it, and *choices*, called on opening,
    gives the rows as (value, title), the first the one that turns the
    rest off.

    `handle(action, current)` consumes one key. It returns False for a
    key that is not the panel's — any key while closed but its own — and
    True otherwise, after which `value` is what the view should show:
    the highlighted row's while the panel is open, the chosen one after
    Enter or the key again, and the one the panel opened on after Escape.
    """

    def __init__(self, key, choices):
        self.key = f"key:{key}"
        self.choices = choices
        self.rows = []        # (value, title) while open
        self.sel = None       # None = closed, else the highlighted row
        self.kept = None      # the value on opening, back with Escape
        self.value = None     # what the view should show now

    @property
    def open(self):
        return self.sel is not None

    def start(self, current):
        self.rows = self.choices()
        values = [v for v, _t in self.rows]
        self.sel = values.index(current) if current in values else 0
        self.kept = self.value = current

    def close(self):
        self.sel = None

    def move(self, delta):
        """Move the highlight `delta` rows down (up when negative), wrapping;
        the view follows."""
        if not self.open:
            return False
        self.sel = (self.sel + delta) % len(self.rows)
        self.value = self.rows[self.sel][0]
        return True

    def handle(self, action, current):
        if not self.open:
            if action == self.key:
                self.start(current)
                return True
            return False
        row = list_row(action, self.sel, len(self.rows))
        if row is not None:
            self.move(row - self.sel)
        elif action in ("key:enter", self.key):
            self.value = self.rows[self.sel][0]
            self.close()
        elif action in ("escape", "quit"):
            self.value = self.kept
            self.close()
        return True   # while the panel is open, no key reaches the view


def picker_overlay(state, cols, rows, title):
    """The panel, as cursor-addressed escapes for the floating channel:
    the list in a box with a rule after the first row. A list taller than
    the terminal scrolls about the highlight, with ▲ and ▼ in the
    borders where there is more."""
    # The lines of the list: a row index, or None for the rule.
    entries = [0, None, *range(1, len(state.rows))]
    window = max(3, rows - 4)
    at = entries.index(state.sel)
    start = min(max(0, at - window // 2), max(0, len(entries) - window))
    shown = entries[start:start + window]
    lines = []
    for i in shown:
        if i is None:
            lines.append(None)
        else:
            value, name = state.rows[i]
            mark = "●" if value == state.kept else " "
            lines.append(f" {mark} {name}")
    return _live.menu_box(
        lines, cols, rows, title=title,
        sel=shown.index(state.sel), border=fg(*_live.MUTED),
        fill=bg(*surface_bg(0.10)),
        more=(start > 0, start + window < len(entries)))
