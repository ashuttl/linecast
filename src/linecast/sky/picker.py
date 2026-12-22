"""The sky's tradition picker: `t` opens a panel listing the IAU sky and
the twenty-two cultures (terminal.picker), and the sky draws whichever is
highlighted, so the figures and names change as the arrows move.
"""

from linecast._config import SETTING
from linecast.terminal import picker as _picker

IAU = None   # the culture value for the IAU sky


def choices(lang):
    """The rows, as (culture, title): the IAU sky first, then the cultures
    in the order their titles sort in the display language."""
    from linecast.sky.catalogue import culture_title
    titled = [(culture_title(c, lang), c) for c in SETTING["culture"].choices if c != "none"]
    titled.sort(key=lambda row: row[0].casefold())
    return [(IAU, "IAU")] + [(c, t) for t, c in titled]


class CulturePicker(_picker.Picker):
    def __init__(self, lang):
        super().__init__("t", lambda: choices(lang))


def picker_overlay(state, cols, rows, runtime):
    from linecast.sky.i18n import _sk
    return _picker.picker_overlay(state, cols, rows, _sk("tradition", runtime))
