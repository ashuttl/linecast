"""The live moon view: the disc and the month calendar, and the keys
between them.

A wheel notch or arrow key scrubs the disc view a quarter of an hour
and the calendar a month; space returns each to now. The two keep their
own place, so flipping between them with v returns to where each was
left. On the disc view t puts the text away, leaving the Moon alone in
its sky, and brings it back, and a drag turns the Moon, which settles
back when let go. A click on a calendar day opens the disc view on that
day, at this hour. On either view c lists the traditional calendars
(picker), and the view reads the Moon by the one highlighted.
"""

import threading
from datetime import timedelta, timezone

from linecast._i18n import lang_of
from linecast.astro.calendars.civil import SOLAR_HIJRI, civil_calendar
from linecast.moon.disc import Turn
from linecast.moon.picker import CalendarPicker, picker_overlay
from linecast.moon.view import keeps_israel_days, next_year_turn, place_credit, render
from linecast.terminal import bidi as _bidi
from linecast.terminal.framebuffer import get_terminal_size
from linecast.terminal.live import LiveApp, nudge, overlay, window_title


class MoonApp(LiveApp):
    """The live moon view: which view is up, how far each is scrubbed,
    whether the disc view's text is showing, and the way the disc has
    been turned."""

    def __init__(self, now_fn, lat, lng, runtime, calendar_name=None, israel=False,
                 country="", month=False, place="", show_text=True):
        self.now_fn = now_fn
        self.lat, self.lng = lat, lng
        self.runtime = runtime
        self.calendar_name = calendar_name   # the traditional calendar, or None
        self.israel = israel                 # the place keeps Israel's holidays
        self.country = country               # the place's, or blank if unknown
        self._israel_asked = calendar_name == "hebrew"   # israel is the answer
        self.picker = CalendarPicker(lang_of(runtime))
        self._panel_was_open = False
        self.month = month                   # the calendar view is up
        self.minutes = 0                     # the disc view's scrub
        self.months = 0                      # the calendar's
        self.text = show_text                # the disc view's corners are showing
        self.turn = Turn()
        self.place = place                   # the place's name, for help
        self.solar_hijri = civil_calendar(lang_of(runtime)) == SOLAR_HIJRI

    def interval(self):
        """Seconds to the next repaint: once a minute, except in the last
        day before the Solar Hijri year turns, when the panel counts down
        to the second. Asked at every repaint, so a view left open
        reaches the last day too."""
        if self.solar_hijri:
            now = self.now_fn()
            if next_year_turn(now)[1] - now.astimezone(timezone.utc) < timedelta(days=1):
                return 1
        return 60

    def title(self):
        return window_title('moon', self.place)

    def name_the_place(self):
        """Ask the (cached) reverse geocoder what the place is called:
        run off the loop, since it may go to the network."""
        from linecast._geocode import place_label
        self.place = place_label(self.lat, self.lng, self.place, self.runtime.lang)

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
        self.israel = keeps_israel_days(self.country, self.lat, self.lng)
        nudge()

    def render(self, mouse_pos=None, **_):
        if self.picker.open:
            # The panel owns the keys; motion reporting is off while it is
            # open, since a torn motion sequence reads as ESC.
            self._panel_was_open = True
            return overlay(self._view(None),
                           picker_overlay(self.picker, *get_terminal_size(),
                                          lang_of(self.runtime)), motion=False)
        frame = self._view(mouse_pos)
        if self._panel_was_open:
            self._panel_was_open = False
            return overlay(frame, motion=True)
        return frame

    def _view(self, mouse_pos):
        # The loop's offset_minutes goes unused: each view keeps its own
        # scrub (step).
        if self.month:
            from linecast.moon.calendar import render_calendar
            return render_calendar(self.now_fn(), self.lat, self.lng, self.runtime,
                                   month_offset=self.months,
                                   fullscreen=self.runtime.live, mouse_pos=mouse_pos,
                                   calendar_name=self.calendar_name, israel=self.israel)
        moment = self.now_fn()
        if self.minutes:
            moment += timedelta(minutes=self.minutes)
        return render(moment, self.lat, self.lng, self.runtime,
                      fullscreen=self.runtime.live, offset_minutes=self.minutes,
                      calendar_name=self.calendar_name, israel=self.israel,
                      turn=self.turn,
                      # a calendar being chosen is in the text
                      show_text=self.text or self.picker.open)

    def step(self, n):
        """n months of the calendar, or n quarter hours of the disc."""
        if self.month:
            self.months += n
        else:
            self.minutes += self.scroll_step * n
        return True

    def intercept(self, action):
        if self.picker.handle(action, self.calendar_name):
            self.set_calendar(self.picker.value)
            return True
        if action == "fwd":
            return self.step(1)
        if action == "back":
            return self.step(-1)
        if action == "reset":
            if self.month:
                self.months = 0
            else:
                self.minutes = 0
            return True
        return False

    def on_wheel(self, direction, _col, _row):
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
        return False

    def on_drag(self, dcol, drow, done):
        # Drag the disc to turn the Moon; let go and it settles back.
        # The calendar has nothing to drag, but the loop only tracks
        # clicks while a drag callback is set, so it answers here too.
        if self.picker.open or self.month:
            return False
        # The disc is never mirrored, so a drag turns it the way the
        # hand moved even when the view reads from the right
        if _bidi.mirrored():
            dcol = -dcol
        return self.turn.release() if done else self.turn.drag(dcol, drow)

    def on_click(self, col, row):
        # A calendar day is a doorway: click it and the disc view opens
        # on that day, at this hour, with space the way back to now.
        if self.picker.open or not self.month:
            return False
        from linecast.moon.calendar import clicked_day
        target = clicked_day(col, row)
        if target is None:
            return False
        self.minutes = (target - self.now_fn().date()).days * 1440
        self.month = False
        return True
