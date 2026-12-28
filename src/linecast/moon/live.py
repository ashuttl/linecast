"""The live moon view: the disc and the month calendar, and the keys
between them.

A wheel notch or arrow key scrubs the disc view a quarter of an hour
and the calendar a month; space returns each to now. The two keep their
own place, so flipping between them with v returns to where each was
left. On the disc view t puts the text away, leaving the Moon alone in
its sky, and brings it back, and a drag turns the Moon, which settles
back when let go. A click on a calendar day opens the disc view on that
day, at this hour. On either view c lists the traditional calendars
(picker), and the view reads the Moon by the one highlighted, and l
opens the location menu. The place is named in the disc view's corner,
and the calendar's title row, when it is not the reader's own.
"""

import threading
from datetime import timedelta, timezone

from linecast._i18n import lang_of
from linecast._location import same_place
from linecast._runtime import run_flag
from linecast.astro.calendars.civil import SOLAR_HIJRI, civil_calendar
from linecast.astro.calendars.lunisolar import resolve_calendar
from linecast.moon.disc import Turn
from linecast.moon.i18n import calendar_title
from linecast.moon.picker import CalendarPicker, picker_overlay
from linecast.moon.view import keeps_israel_days, next_year_turn, place_credit, render
from linecast.terminal.settings_panel import keep
from linecast.terminal import bidi as _bidi
from linecast.terminal.framebuffer import get_terminal_size
from linecast.terminal.textwidth import fit
from linecast.terminal.live import DAY, LiveApp, nudge, window_title
from linecast.weather.location_menu import PlaceMenu


class MoonApp(PlaceMenu, LiveApp):
    """The live moon view: which view is up, how far each is scrubbed,
    whether the disc view's text is showing, and the way the disc has
    been turned."""

    def __init__(self, now_fn, lat, lng, runtime, calendar_name=None, israel=False,
                 country="", month=False, place="", show_text=True, away=False):
        self.now_fn = now_fn
        self.lat, self.lng = lat, lng
        self.runtime = runtime
        self.calendar_name = calendar_name   # the traditional calendar, or None
        self.israel = israel                 # the place keeps Israel's holidays
        self._israel_asked = calendar_name == "hebrew"   # israel is the answer
        self.picker = CalendarPicker(lang_of(runtime))
        # The reader's own place, which goes without saying; None when the
        # view was opened on another (*away*)
        self.home = None if away else (lat, lng)
        self.month = month                   # the calendar view is up
        self.minutes = 0                     # the disc view's scrub
        self.months = 0                      # the calendar's
        self.text = show_text                # the disc view's corners are showing
        self.turn = Turn()
        self.solar_hijri = civil_calendar(lang_of(runtime)) == SOLAR_HIJRI
        self._start_menu(place, country, align="right")

    def interval(self):
        """Seconds to the next repaint: once a minute, except in the last
        day before the Solar Hijri year turns, when the panel counts down
        to the second. Asked at every repaint, so a view left open
        reaches the last day too."""
        if self.solar_hijri:
            now = self._now()
            if next_year_turn(now)[1] - now.astimezone(timezone.utc) < timedelta(days=1):
                return 1
        return 60

    def title(self):
        return window_title('moon', self.place)

    def name_the_place(self):
        """Ask the (cached) reverse geocoder what the place is called:
        run off the loop, since it may go to the network."""
        from linecast._geocode import place_label
        here = self._here()
        name = place_label(*here, self.place, self.runtime.lang)
        if same_place(here, self._here()):   # and has not moved on since
            self.place = name
            if self.locations is not None:
                self.locations.location_name = self._label()
            nudge()

    # -- the location menu (PlaceMenu) -------------------------------------
    def _moved(self):
        self.israel = self._israel_asked = False
        self.set_calendar(self.calendar_name)

    # -- the settings panel (LiveApp) --------------------------------------
    settings = ("language", "clock", "week", "calendar", "dates", "digits")

    def setting_title(self, name, choice):
        if name == "calendar":
            return calendar_title(choice, lang_of(self.runtime))
        return choice

    def setting_taken(self, name):
        super().setting_taken(name)
        lang = lang_of(self.runtime)
        if name == "language":
            self.picker = CalendarPicker(lang)
        if name in ("language", "calendar"):
            self.set_calendar(resolve_calendar(run_flag("calendar"), lang)[0])
        self.solar_hijri = civil_calendar(lang) == SOLAR_HIJRI

    def _save_default_location(self):
        super()._save_default_location()
        if self.locations.is_default:
            self.home = self._here()

    def _place_shown(self):
        """The place as the view names it, "" at the reader's own."""
        if self.home is not None and same_place(self.home, self._here()):
            return ""
        name = fit(self.place.split(",")[0].strip() or self._label(), 30)
        return name if self.locations is None else f"{name} \u25bc"

    def _on_place(self, col, row):
        if self.month:
            from linecast.moon import calendar as shown
        else:
            from linecast.moon import view as shown
        return shown.on_place(col, row)

    @property
    def help_view(self):
        # The controls follow the view on screen
        return 'moon_calendar' if self.month else 'moon'

    def help_credits(self):
        # Help credits the place the Moon is seen from, where the
        # weather's names its sources.
        return (place_credit(self.lat, self.lng, self.place, self.runtime),)

    def set_calendar(self, name):
        """Read the Moon by calendar *name*, or None for none."""
        self.calendar_name = name
        if name == "hebrew" and not self._israel_asked:
            # Which holidays the place keeps is its country's to say, and
            # a place given by --location has none until the reverse
            # geocoder names it, which may go to the network.
            self._israel_asked = True
            if self.country:
                self._ask_israel()
            else:
                threading.Thread(target=self._ask_israel, daemon=True).start()

    def _ask_israel(self):
        here = self._here()
        israel = keeps_israel_days(self.country, *here)
        if same_place(here, self._here()):
            self.israel = israel
            nudge()

    def render(self, mouse_pos=None, **_):
        self._take_place()
        cols, rows = get_terminal_size()
        panel = self.picker.open
        frame = self._view(None if panel or self.menu_open else mouse_pos)
        return self._with_menu(
            frame, cols, rows, panel_open=panel,
            panel=picker_overlay(self.picker, cols, rows, lang_of(self.runtime))
            if panel else "")

    def _view(self, mouse_pos):
        # The loop's offset_minutes goes unused: each view keeps its own
        # scrub (step).
        if self.month:
            from linecast.moon.calendar import render_calendar
            return render_calendar(self._now(), self.lat, self.lng, self.runtime,
                                   month_offset=self.months,
                                   fullscreen=self.runtime.live, mouse_pos=mouse_pos,
                                   calendar_name=self.calendar_name, israel=self.israel,
                                   place=self._place_shown())
        moment = self._now()
        if self.minutes:
            moment += timedelta(minutes=self.minutes)
        return render(moment, self.lat, self.lng, self.runtime,
                      fullscreen=self.runtime.live, offset_minutes=self.minutes,
                      calendar_name=self.calendar_name, israel=self.israel,
                      turn=self.turn,
                      # a calendar being chosen is in the text
                      show_text=self.text or self.picker.open, place=self._place_shown())

    def step(self, n):
        """n months of the calendar, or n quarter hours of the disc."""
        if self.month:
            self.months += n
        else:
            self.minutes += self.scroll_step * n
        return True

    def leap(self, n):
        """n years of the calendar, or n days of the disc."""
        if self.month:
            self.months += 12 * n
        else:
            self.minutes += DAY * n
        return True

    def intercept(self, action):
        if super().intercept(action):
            return True
        if self.picker.handle(action, self.calendar_name):
            self.set_calendar(self.picker.value)
            if not self.picker.open and action != "escape" and action != "quit":
                keep("calendar", self.calendar_name)
            return True
        if action == "fwd":
            return self.step(1)
        if action == "back":
            return self.step(-1)
        if action in ("far_fwd", "far_back"):
            return self.leap(1 if action == "far_fwd" else -1)
        if action == "reset":
            if self.month:
                self.months = 0
            else:
                self.minutes = 0
            return True
        return False

    def on_wheel(self, direction, col, row):
        answer = super().on_wheel(direction, col, row)
        if answer is not NotImplemented:
            return answer
        if self.picker.open:
            self.picker.move(-direction)
            self.set_calendar(self.picker.value)
            return True
        return self.step(direction)

    def on_action(self, key):
        if key == "v":
            self.month = not self.month
            return True
        if key == "t" and not self.month:
            # Put the text away, and leave the Moon alone in its sky.
            self.text = not self.text
            return True
        return super().on_action(key)

    def on_drag(self, dcol, drow, done):
        # Drag the disc to turn the Moon; let go and it settles back.
        # The calendar has nothing to drag, but the loop only tracks
        # clicks while a drag callback is set, so it answers here too.
        if self.picker.open or self.menu_open or self.month:
            return False
        # The disc is never mirrored, so a drag turns it the way the
        # hand moved even when the view reads from the right
        if _bidi.mirrored():
            dcol = -dcol
        return self.turn.release() if done else self.turn.drag(dcol, drow)

    def on_click(self, col, row):
        # A calendar day is a doorway: click it and the disc view opens
        # on that day, at this hour, with space the way back to now.
        if self.picker.open:
            return False
        if super().on_click(col, row):
            return True
        if not self.month:
            return False
        from linecast.moon.calendar import clicked_day
        target = clicked_day(col, row)
        if target is None:
            return False
        self.minutes = (target - self._now().date()).days * 1440
        self.month = False
        return True
