"""The live sunshine view: the day's arc and the year, and the keys
between them.

A wheel notch or arrow key scrubs the day view a quarter of an hour;
the year view takes them without moving, since the mouse hovers it
instead. v flips between the two, and y still does, since the year
view is --year's. The two keep their own place, so flipping returns to
where each was left, and space brings the day back to now. In either
view, t hides the supporting text but keeps the location and clock,
and l or a click on them opens the location menu.
"""

import threading
from datetime import timedelta

from linecast._location import same_place
from linecast._log import log_failure
from linecast._runtime import run_flag
from linecast.astro.hours import resolve_hours, system_of
from linecast.terminal.framebuffer import get_terminal_size
from linecast.terminal.live import DAY, LiveApp, nudge, window_title
from linecast.terminal.textwidth import visible_len
from linecast.sunshine.solar import day_offset
from linecast.sunshine.i18n import clock_label
from linecast.sunshine.view import corner_label, render
from linecast.weather.location_menu import PlaceMenu


class SunshineApp(PlaceMenu, LiveApp):
    """The live sunshine view: which view is up, and how far the day is
    scrubbed."""

    def __init__(self, now_fn, lat, lng, runtime, tz=None, hours_at=None, year=False,
                 dst=False, location_label="", show_text=True, hours_for=None,
                 place="", country=""):
        self.now_fn = now_fn
        self.lat, self.lng = lat, lng
        self.runtime = runtime
        self.tz = tz              # the place's zone, or None for the machine's
        self.hours_at = hours_at  # callable(moment) -> the traditional hours, or None
        self.hours_for = hours_for   # callable(lat, lng, tz, country) -> an hours_at
        self.dst = dst
        self.location_label = location_label
        self.year = year          # the year view is up
        self.text = show_text     # the supporting text is showing
        self.minutes = 0          # the day view's scrub
        self._corner = 0          # the cells the corner's place and clock take
        self._start_menu(place or location_label, country, align="right")

    @property
    def help_view(self):
        # The controls follow the view on screen
        return 'sunshine_year' if self.year else 'sunshine'

    def title(self):
        return window_title('sunshine', self.location_label)

    def _moved(self):
        self.location_label = self.place
        self.tz = self.zone
        self._read_hours()

    def _read_hours(self):
        """The traditional hours, for the place and the system in force."""
        if self.hours_for is not None:
            self.hours_at = self.hours_for(self.lat, self.lng, self.tz, self.country)

    # -- the settings panel (LiveApp) --------------------------------------
    settings = ("language", "clock", "hours", "dates", "digits", "icons")

    @property
    def hours_name(self):
        return resolve_hours(run_flag("hours"), self.runtime.lang)[0]

    def setting_taken(self, name):
        super().setting_taken(name)
        if name not in ("language", "hours"):
            return
        self._read_hours()
        if system_of(self.hours_name)[0] == "islamic" and not self.country:
            # Whose convention the prayer times follow is the country's to
            # say, and a place given by --location has none yet
            threading.Thread(target=self._ask_country, daemon=True).start()

    def _ask_country(self):
        from linecast._geocode import reverse_geocode
        here = self._here()
        try:
            country = reverse_geocode(*here)[1]
        except Exception as exc:
            log_failure("sunshine", "place country", exc,
                        fallback="the Muslim World League's angles")
            return
        if country and same_place(here, self._here()):
            self.country = country
            self._read_hours()
            nudge()

    def rename_place(self, name):
        super().rename_place(name)
        self.location_label = name.split(",")[0].strip()

    def _on_place(self, col, row):
        # The place gives way to the clock where the corner is short of
        # room, and the clock is then the way to the menu.
        return row == 1 and get_terminal_size()[0] - self._corner <= col

    def render(self, mouse_pos=None, **_):
        self._take_place()
        cols, rows = get_terminal_size()
        frame = self._view(None if self.menu_open else mouse_pos, cols)
        return self._with_menu(frame, cols, rows)

    def _view(self, mouse_pos, cols):
        # The loop's offset_minutes goes unused: the day view keeps its
        # own scrub (step), which the year view leaves where it was.
        fullscreen = self.runtime.live
        now = self._now()
        if self.minutes and not self.year:
            now = now + timedelta(minutes=self.minutes)
        label = self.location_label
        if self.locations is not None and label and self.text:
            label += " \u25bc"
        self._corner = visible_len(corner_label(label, clock_label(now, self.runtime), cols))
        if self.year:
            from linecast.sunshine.year import render_year
            return render_year(
                self.lat, self.lng, now, self.runtime, tz=self.tz,
                fullscreen=fullscreen, dst=self.dst,
                location_label=label, mouse_pos=mouse_pos,
                show_text=self.text,
            )
        doy = now.timetuple().tm_yday
        now_hour = now.hour + now.minute / 60 + now.second / 3600
        return render(
            self.lat,
            self.lng,
            doy,
            now_hour,
            fullscreen=fullscreen,
            offset_minutes=self.minutes,
            runtime=self.runtime,
            tz_offset_h=day_offset(now.date(), now.tzinfo),
            location_label=label,
            now=now,
            hours=self.hours_at(now) if self.hours_at else None,
            show_text=self.text,
        )

    def step(self, n):
        """n quarter hours through the day; the year view stays put."""
        if not self.year:
            self.minutes += self.scroll_step * n
        return True

    def intercept(self, action):
        if super().intercept(action):
            return True
        if action == "fwd":
            return self.step(1)
        if action == "back":
            return self.step(-1)
        if action in ("far_fwd", "far_back"):
            if not self.year:
                self.minutes += DAY if action == "far_fwd" else -DAY
            return True
        if action == "reset":
            self.minutes = 0
            return True
        return False

    def on_wheel(self, direction, col, row):
        answer = super().on_wheel(direction, col, row)
        return self.step(direction) if answer is NotImplemented else answer

    def on_action(self, key):
        if key == "t":
            self.text = not self.text
            return True
        if key in ("v", "y"):
            self.year = not self.year
            return True
        return super().on_action(key)
