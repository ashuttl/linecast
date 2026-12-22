"""The location menu's part in a live view.

The menu itself, with the recent places and the search, is
weather/locations.py; this is what a view does with it.  It is kept
apart so that the views need not load the menu, and the maps search
under it, until a live view starts.
"""

import threading

from linecast._i18n import base_language
from linecast._log import log_failure
from linecast.terminal import live as _live
from linecast.weather.locations_i18n import ls


def _help_case(label, lang):
    """A menu label as the help panel's rows are written: in lower case
    in every language that has one, but German, where these labels begin
    with a noun and keep its capital ("Orte", "Ort hinzufügen")."""
    if base_language(lang) == "de":
        return label
    return label[:1].lower() + label[1:]


class LocationMenu:
    """The location menu of a live view, mixed in before LiveApp: `l` or
    a click on the place opens it, `/` opens it on the search, and a
    place chosen from it loads in the background while the view keeps
    painting the place it has.  Weather, tides and radar have it, and
    the views of the sky through PlaceMenu.

    The view sets `locations` (a LocationPicker), `_state_lock`,
    `_generation`, `_loading`, `_location_result`, `_location_worker`
    and `country`, and supplies:

      _here()                    the place shown, as (lat, lng)
      _label()                   its name as the menu shows it
      _load_place(place, stale)  what the view needs to show *place*,
                                 fetched on a worker thread; *stale*
                                 says the reader has moved on since
      _place_failed(place, result)  the note to show when *result* will
                                 not do, or None
      _commit_place(place, result)  take the loaded place in, on the UI
                                 thread
      _on_place(col, row)        whether a click there is on the place

    A `_load_place` that raises has "failed" as its result.
    """

    LOG_AREA = "weather"

    def _update_location_picker(self):
        from linecast._config import saved_location
        from linecast._location import same_place
        saved = saved_location()
        self.locations.location_name = self._label()
        self.locations.is_default = bool(
            saved and same_place((saved['lat'], saved['lng']), self._here()))
        self.locations.sel = 0

    def _save_default_location(self):
        """Persist the displayed place using the CLI's shared location setting."""
        from linecast._config import save_location
        lat, lng = self._here()
        label = self._label()
        try:
            save_location(lat, lng, label, self.country or "", self.runtime.lang)
        except OSError as exc:
            log_failure(self.LOG_AREA, 'save default location', exc,
                        fallback='keep previous default')
            self.flash([ls('save_failed', self.runtime.lang)], seconds=5)
            return
        self._update_location_picker()
        self.flash([ls('saved', self.runtime.lang, name=label)])

    def _choose_location(self, place):
        if place is None:
            return
        if place == 'save':
            self._save_default_location()
            return
        with self._state_lock:
            self._generation += 1
            generation = self._generation
            self._location_result = None
            self._loading = place
            self.flash([ls('loading', self.runtime.lang, name=place.name)], busy=True)

        def stale():
            return generation != self._generation

        def fetch():
            try:
                result = self._load_place(place, stale)
            except Exception as exc:
                log_failure(self.LOG_AREA, "change location", exc,
                            fallback="keep current location")
                result = "failed"
            with self._state_lock:
                if not stale():
                    self._location_result = (place, result)
            _live.nudge()

        self._location_worker = threading.Thread(target=fetch, daemon=True)
        self._location_worker.start()

    def _finish_location(self):
        """Commit on the UI thread, so recents and the view never change
        mid-input.  Called with the state lock held."""
        from linecast._location import same_place
        from linecast.maps.search import Result
        if self._location_result is None:
            return
        place, result = self._location_result
        self._location_result = self._loading = None
        self.clear_flash()
        note = self._place_failed(place, result)
        if note:
            self.flash([note], seconds=5)
            return
        # Keep the departure point too, so the first trip has a way back.
        here = self._here()
        recent = self.locations.recent
        if self.lat is not None and not any(
                same_place((p.lat, p.lon), here) for p in recent.places):
            recent.remember(Result(self._label(), '', *here, 'point'))
        self._commit_place(place, result)
        recent.remember(place)
        self._update_location_picker()

    def help_rows(self):
        """The menu's keys, at the top of the help panel, in the menu's
        own words."""
        lang = self.runtime.lang
        return [('l', _help_case(ls('locations', lang), lang)),
                ('/', _help_case(ls('add', lang), lang))]

    def setting_taken(self, name):
        super().setting_taken(name)
        if self.locations is not None:
            self.locations.lang = self.runtime.lang

    def menu_overlay(self, cols, rows):
        """The note, and the menu while it is open, for the floating channel."""
        floating = self.flash_overlay(cols, rows)
        if self.locations.active:
            here = tuple(round(v, 4) for v in self._here())
            floating += self.locations.overlay(cols, rows, here)
        return floating

    def text_mode(self):
        return self.locations.search.open

    def intercept(self, action):
        if self.locations.active:
            self._choose_location(self.locations.handle(action, *self._here()))
            return True
        return False

    def on_wheel(self, direction, col, row):
        if not self.locations.active:
            return NotImplemented  # the view's own scrolling
        self.locations.handle('fwd' if direction > 0 else 'back', *self._here())
        return True

    def on_click(self, col, row):
        if self.locations.active:
            self._choose_location(self.locations.click(col, row))
            return True
        if self._on_place(col, row):
            self.locations.start()
            return True
        return False

    def on_action(self, key):
        if key == "l":
            self.locations.start()
            return True
        if key == "/":
            self.locations.choose('add')
            return True
        return False

    def stop(self):
        self.clear_flash()
        self.locations.close()
        with self._state_lock:
            self._generation += 1


class PlaceMenu(LocationMenu):
    """The location menu of a view that needs only where a place is and
    what its clock says: moon, sky and sunshine, which work out the rest.

    The view has `now_fn`, `lat`, `lng` and `runtime`, calls
    _start_menu() when it is made, and in render() _take_place() first
    and _with_menu() last.  It reads the time from _now(), and *place*
    is the shown place's name, "" for one that has none.
    """

    place = ""
    country = ""
    zone = None        # the zone of a place chosen here; None is now_fn's
    locations = None   # no menu in a frame that is only printed
    _panel_was_open = False

    def _start_menu(self, place="", country="", align="left", bottom=False):
        self.place, self.country = place, country or ""
        if not self.runtime.live:
            return
        from linecast.weather.locations import LocationPicker
        self._state_lock = threading.RLock()
        self._generation = 0
        self._loading = self._location_result = self._location_worker = None
        self.locations = LocationPicker(self.runtime.lang, align=align, bottom=bottom)
        self._update_location_picker()

    @property
    def menu_open(self):
        return self.locations is not None and self.locations.active

    def _now(self):
        now = self.now_fn()
        return now if self.zone is None else now.astimezone(self.zone)

    def _here(self):
        return self.lat, self.lng

    def _label(self):
        return self.place or f"{self.lat:.2f}, {self.lng:.2f}"

    def _load_place(self, place, stale):
        """The place's time zone, without which its times would be told
        on another place's clock, and its country."""
        from linecast._fanout import Fanout
        from linecast._geocode import reverse_geocode
        from linecast._location import place_tzinfo
        fanout = Fanout()
        zone = fanout.submit(place_tzinfo, place.lat, place.lon, again=True)
        named = fanout.submit(reverse_geocode, place.lat, place.lon)
        return dict(
            zone=fanout.settle(zone, "place time zone", tag="location",
                               note="keep current location"),
            country=fanout.settle(named, "place country", ("", "", ""), tag="location",
                                  note="no country")[1] or "")

    def _place_failed(self, place, result):
        if isinstance(result, dict) and result["zone"] is not None:
            return None
        return ls("place_failed", self.runtime.lang, name=place.name)

    def _commit_place(self, place, result):
        self.lat, self.lng, self.place = place.lat, place.lon, place.name
        self.zone, self.country = result["zone"], result["country"]
        self._moved()

    def _moved(self):
        """What else the view keeps about the place, worked out again."""

    def named_place(self):
        return self.lat, self.lng, self.place

    def rename_place(self, name):
        self.place = name
        if self.locations is not None:
            self.locations.location_name = self._label()

    def _take_place(self):
        if self.locations is not None:
            with self._state_lock:
                self._finish_location()

    def _with_menu(self, frame, cols, rows, panel="", panel_open=False):
        """*frame* with the menu and its notes over it, and the view's own
        *panel*.  Motion reporting is off while either is open, since a
        torn motion sequence reads as ESC."""
        if self.locations is None:
            return frame
        floating = self.menu_overlay(cols, rows) + panel
        is_open = panel_open or self.menu_open
        motion = False if is_open else True if self._panel_was_open else None
        self._panel_was_open = is_open
        return _live.overlay(frame, floating, motion=motion)
