"""The live tides: what runs when you type `tides`.

main() settles the arguments and finds the station: the one --station
or TIDE_STATION names, else the one nearest the place.  --search and
--nearby list stations and exit, --json and --oneline print from the
predictions, and --print draws one frame; otherwise a TidesApp puts the
chart on screen, fetches more of the weeks either side as the view is
scrolled toward an edge, and moves to another station from the location
menu.  Everything drawn is in tides.view; the stations and what is
fetched for them are in tides.stations.
"""

import os
import sys
import threading
import time as _t
from datetime import datetime, timedelta

from linecast.terminal.framebuffer import get_terminal_size
from linecast.terminal import live as _live
from linecast.terminal.keys import SCRUBS
from linecast._location import country_for_defaults, location_overridden, resolve_location
from linecast._plaintext import plain_text
from linecast._runtime import TidesRuntime, set_current
from linecast._parsers import refuse_view_flag, tides_parser
from linecast._log import log_failure
from linecast.terminal.spinner import Spinner
from linecast.tides.common import Unreachable, month_after, sweep_legacy_cache
from linecast.tides.i18n import ts
from linecast.tides import palette as _palette
from linecast.terminal.color import RESET, fg
from linecast.terminal.textwidth import fit
from linecast.weather.location_menu import LocationMenu
from linecast.weather.locations_i18n import ls
from linecast.tides.providers import (
    NOAA, PROVIDERS, TIDECHECK, provider_for_id, unnamed_station,
)
from linecast.tides.stations import (
    _AHEAD_S, _Ahead, _fetch_conditions, _fetch_station, _find_matching_stations,
    _search_stations, _station_details, _station_distance, _station_for_location, _station_now,
)
from linecast.tides.view import (
    _live_window_hours, _live_window_start, _render_header_line, pill_width, render,
)



# ---------------------------------------------------------------------------
class TidesApp(LocationMenu, _live.LiveApp):
    """The live tide view: a sliding window over predictions fetched a
    week to either side, widened as the user scrolls toward an edge."""

    interval = 60
    mouse = True
    # Larger step makes wheel/arrow scrubbing practical for multi-day browsing.
    scroll_step = 30

    LOG_AREA = 'tides'
    # v steps through them: the day's chart, a month of days, the year
    # (where the source can fill one: see views)
    VIEWS = ("day", "month", "year", "makeup")
    # A month or year that takes longer than this to arrive shows the
    # loading toast.  One already on disk is back well inside it, and a
    # toast for it would only flicker.
    LONG_GRACE = 0.4
    # A month or year that could not be had waits this long before it is
    # asked for again, so a dead network is not asked on every repaint
    LONG_HOLD = 30.0
    # The footer's conditions are asked for again this often, in seconds:
    # as long as a water temperature is kept on disk
    CONDITIONS_EVERY = 900

    def __init__(self, provider, station_id, station_name, station_meta,
                 station_tz, runtime, predictions, hilo, fetched_start,
                 fetched_end, y_range=None, marine_data=None, place=None, country=""):
        self.provider = provider
        self.station_id = station_id
        self.station_name = station_name
        self.station_meta = station_meta
        self.station_tz = station_tz
        self.runtime = runtime
        self.predictions = predictions
        self.hilo = hilo
        self.fetched_start = fetched_start
        self.fetched_end = fetched_end
        self.y_range = y_range
        self.marine_data = marine_data
        self._conditions_at = _t.time()
        self._conditions_worker = None
        self._worker = None
        self._retry_at = 0.0   # monotonic; no expansion before this
        # The place the reader asked for, which the station is nearest
        # to: (lat, lng, label). A named station stands for itself.
        if place is None:
            meta = station_meta or {}
            place = (meta.get("lat"), meta.get("lng"), "")
        self.lat, self.lng, self.place_label = place
        self.country = country
        from linecast.weather.locations import LocationPicker
        self.locations = LocationPicker(runtime.lang, align='left')
        self._update_location_picker()
        self._state_lock = threading.RLock()
        self._generation = 0
        self._loading = None
        self._location_result = None
        self._location_worker = None
        self.view = "day"
        self.months = 0              # the month view's offset from this month
        self.years = 0               # the year view's from this year
        # (view, station, month or year) -> what that view draws; a
        # worker fetches the one on screen.  A fetch that failed keeps
        # nothing here, only when it failed, so it is asked for again
        # once LONG_HOLD has gone by.
        self._long = {}
        self._long_held = {}         # key -> monotonic; when its fetch failed
        self._long_worker = None
        self._long_started = 0.0     # monotonic; when that worker set out

    @property
    def views(self):
        """The views v steps through at this station: no year, and no
        makeup, which is fitted to a year, where the source's predictions
        stop weeks ahead."""
        if self.provider.year_view:
            return self.VIEWS
        return tuple(v for v in self.VIEWS if v not in ("year", "makeup"))

    @property
    def help_view(self):
        if not self.provider.year_view:
            return {"day": "tides_no_year", "month": "tides_month_no_year"}[self.view]
        return {"day": "tides", "month": "tides_month", "year": "tides_year",
                "makeup": "tides_makeup"}[self.view]

    # --- the location menu (LocationMenu) ---------------------------------
    def _here(self):
        try:
            return float(self.lat), float(self.lng)
        except (TypeError, ValueError):
            return 0.0, 0.0

    def title(self):
        return _live.window_title('tides', self.station_name)

    def _label(self):
        lat, lng = self._here()
        return self.place_label or self.station_name or f"{lat:.2f}, {lng:.2f}"

    settings = ("language", "units", "clock", "digits")

    def named_place(self):
        # A station opened by name stands for itself
        return (*self._here(), self.place_label) if self.place_label else None

    def rename_place(self, name):
        self.place_label = name
        self.locations.location_name = self._label()

    def _load_place(self, place, stale):
        """The nearest station to *place* and its data, as main() finds
        them: None when nothing covers it, "failed" when it would not load,
        or could not be looked for."""
        from linecast._geocode import reverse_geocode
        # the global model asked ahead beside the country, as main() does
        model = _Ahead(place.lat, place.lon, _AHEAD_S)
        try:
            try:
                country = reverse_geocode(place.lat, place.lon, lang=self.runtime.lang)[1]
            except Exception as exc:
                log_failure("tides", "place country", exc, fallback="no regional provider")
                country = ""
            provider, station_id, station_name = _station_for_location(
                place.lat, place.lon, country, label=place.name, model=model)
        except Unreachable:
            return "failed"
        finally:
            model.cancel()
        if station_id is None:
            return None
        station_meta, station_name, station_tz = _station_details(
            provider, station_id, station_name)
        fetched = _fetch_station(provider, station_id, station_meta, station_tz, live=True)
        if not fetched[4]:
            return "failed"
        return dict(provider=provider, station_id=station_id, station_name=station_name,
                    station_meta=station_meta, station_tz=station_tz, country=country,
                    fetched=fetched)

    def _place_failed(self, place, result):
        if isinstance(result, dict):
            return None
        key = "no_tides" if result is None else "load_failed"
        return ts(key, self.runtime, name=place.name)

    def _commit_place(self, place, result):
        (self.fetched_start, self.fetched_end, self.y_range, self.marine_data,
         self.predictions, self.hilo) = result["fetched"]
        self.provider = result["provider"]
        self.station_id = result["station_id"]
        self.station_name = result["station_name"]
        self.station_meta = result["station_meta"]
        self.station_tz = result["station_tz"]
        self.country = result["country"]
        self.lat, self.lng, self.place_label = place.lat, place.lon, place.name
        self._conditions_at = _t.time()
        self._retry_at = 0.0
        if self.view not in self.views:
            self.view = "month"   # the new station's source has no year

    def _on_place(self, col, row):
        return row == 1 and bool(self.station_name) and col <= pill_width()

    def expand_for(self, offset_minutes):
        """Widen the fetched range when the user scrolls near an edge.

        The fetch runs on a worker so a slow network never stalls the
        scroll: the view keeps painting the range it has, and the wider
        one nudges a repaint when it lands. The providers absorb network
        failures and answer empty, and an empty range is a failure, not
        a flat sea — the old range stays, and the next try waits out a
        short pause so a dead network is not asked on every repaint.
        """
        current_now = _station_now(self.station_meta, self.predictions)
        hours_shown = _live_window_hours(get_terminal_size()[0])
        view_start = _live_window_start(
            current_now,
            offset_minutes=offset_minutes,
            hours_shown=hours_shown,
        )
        view_end = view_start + timedelta(hours=hours_shown)
        view_start_date = view_start.date()
        view_end_date = view_end.date()

        need_expand = False
        new_start, new_end = self.fetched_start, self.fetched_end

        if view_start_date - timedelta(days=2) < self.fetched_start:
            new_start = view_start_date - timedelta(days=7)
            need_expand = True
        if view_end_date + timedelta(days=2) > self.fetched_end:
            new_end = view_end_date + timedelta(days=7)
            need_expand = True

        if (not need_expand or _t.monotonic() < self._retry_at
                or (self._worker and self._worker.is_alive())):
            return

        provider, station_id, station_tz = self.provider, self.station_id, self.station_tz

        def worker():
            try:
                predictions = provider.tides_range(
                    station_id, new_start, new_end, station_tz)
                hilo = provider.hilo_range(
                    station_id, new_start, new_end, station_tz)
            except Exception as exc:
                log_failure("tides", "range expansion", exc,
                            fallback="edge stays put")
                predictions = None
            if station_id != self.station_id:
                return  # the reader has moved to another station
            if predictions:
                self.predictions = predictions
                self.hilo = hilo
                self.fetched_start = new_start
                self.fetched_end = new_end
                _live.nudge()
            else:
                self._retry_at = _t.monotonic() + 30

        self._worker = threading.Thread(target=worker, daemon=True)
        self._worker.start()

    def refresh_conditions(self):
        """Ask again for the waves and the water temperature once they
        are due, off the loop, so a window left open does not go on
        showing the conditions it opened with.

        The clock on the wall says when, not the monotonic one, which
        on a Mac stands still while the machine sleeps.
        """
        # abs: a clock set back must not put the next one off
        if (abs(_t.time() - self._conditions_at) < self.CONDITIONS_EVERY
                or (self._conditions_worker and self._conditions_worker.is_alive())):
            return
        self._conditions_at = _t.time()
        provider, station_id, meta = self.provider, self.station_id, self.station_meta

        def worker():
            try:
                fresh = _fetch_conditions(provider, station_id, meta)
            except Exception as exc:
                log_failure("tides", "conditions refresh", exc, fallback="no marine line")
                fresh = None
            if station_id != self.station_id:
                return  # the reader has moved to another station
            self.marine_data = fresh
            _live.nudge()

        self._conditions_worker = threading.Thread(target=worker, daemon=True)
        self._conditions_worker.start()

    # --- the month and year views -------------------------------------------
    def _today(self):
        return _station_now(self.station_meta, self.predictions).date()

    def _long_key(self):
        """What the month or year view on screen draws, as _long keys it."""
        from linecast.tides.month import month_of
        today = self._today()
        if self.view in ("month", "makeup"):
            return (self.view, self.station_id, month_of(today, self.months))
        return ("year", self.station_id, today.year + self.years)

    def _held(self, key):
        """Whether *key*'s last fetch failed too recently to ask again."""
        failed = self._long_held.get(key)
        return failed is not None and _t.monotonic() - failed < self.LONG_HOLD

    def _start_long(self):
        """Fetch the month or year on screen, off the loop.  A month is one
        of NOAA's requests; a year of high and low waters is twelve, and
        what the gauge measured two or three more."""
        key = self._long_key()
        if key in self._long or self._held(key):
            return
        if key[0] == "makeup" and ("makeup fit", self.station_id) in self._long:
            # The makeup view fetches once, for its fit.  With that in
            # hand another month is sums alone, a twentieth of a second
            # of them, so it is made here and the view never draws a
            # month it has not got.
            try:
                self._long[key] = self._make_up(self.provider, self.station_id,
                                                self.station_tz, self._today(), key[2])
            except Exception as exc:
                log_failure("tides", "makeup view", exc, fallback="view left empty")
                self._long_held[key] = _t.monotonic()
            return
        if self._loading is not None or (self._long_worker and self._long_worker.is_alive()):
            return
        provider, station_id, tz = self.provider, self.station_id, self.station_tz
        today = self._today()

        def worker():
            kind, _station, when = key
            try:
                if kind == "month":
                    last = month_after(when) - timedelta(days=1)
                    data = (provider.tides_range(station_id, when, last, tz),
                            provider.hilo_range(station_id, when - timedelta(days=1),
                                                last + timedelta(days=1), tz))
                elif kind == "makeup":
                    data = self._make_up(provider, station_id, tz, today, when)
                else:
                    from linecast.tides.year import daily_ranges
                    hilo = provider.year_turns(station_id, when, tz)
                    # without the turns there is no year, and the gauge
                    # is read at them, so it is not asked
                    data = ((daily_ranges(hilo),
                             provider.observed_extremes(station_id, when, today),
                             provider.flood_stage(station_id)) if hilo else ({}, {}, None))
            except Exception as exc:
                log_failure("tides", f"{kind} view", exc, fallback="view left empty")
                data = None
            if _answered(kind, data):
                self._long[key] = data
                self._long_held.pop(key, None)
            else:
                # A provider answers a fetch that failed with nothing,
                # which is no answer: a flat sea kept here would stand
                # for the month all session
                if data is not None:
                    log_failure("tides", f"{kind} view", LookupError("nothing came back"),
                                fallback=f"asked again in {self.LONG_HOLD:.0f} s")
                self._long_held[key] = _t.monotonic()
            _live.nudge()

        self._long_started = _t.monotonic()
        self._long_worker = threading.Thread(target=worker, daemon=True)
        self._long_worker.start()

    def _long_toast(self, cols, rows):
        """The loading toast, the location menu's own, while the month
        or year on screen is still on its way.  It names what is awaited:
        the month, the year, or for the makeup view, which is fitted to
        the station's year of turns, the station."""
        key = self._long_key()
        worker = self._long_worker
        if key in self._long or self._flash is not None or not (worker and worker.is_alive()):
            return ""
        kind, _station, when = key
        if kind == "month":
            from linecast._i18n import lang_of
            from linecast.moon.calendar import month_title
            name = month_title(when.year, when.month, lang_of(self.runtime), full=True)
        else:
            name = str(when) if kind == "year" else self.station_name
        return self.busy_toast(ls('loading', self.runtime.lang, name=name), cols, rows,
                               after=self._long_started + self.LONG_GRACE - _t.monotonic())

    def _make_up(self, provider, station_id, tz, today, first):
        """What the makeup view draws for the month from *first*.  The
        fit is to this year's high and low waters, the request the year
        view makes, and is kept: another month costs only its own sums."""
        from linecast.tides.makeup import Makeup, sky_marks
        fit_key = ("makeup fit", station_id)
        made = self._long.get(fit_key)
        if made is None:
            turns = provider.year_turns(station_id, today.year, tz)
            try:
                lat = float((self.station_meta or {}).get("lat"))
            except (TypeError, ValueError):
                lat = None
            made = self._long[fit_key] = Makeup(turns, lat)
        return (made, made.month(first, tz), made.year(first.year), made.long(today.year),
                sky_marks(first, tz), today.year)

    def _step(self, n):
        if self.view in ("month", "makeup"):
            self.months += n
        else:
            self.years += n
        return True

    def _render_long(self, mouse_pos):
        from linecast.terminal import help as _help
        from linecast._i18n import lang_of
        self._start_long()
        cols, _rows = get_terminal_size()
        lang = lang_of(self.runtime)
        now_local = _station_now(self.station_meta, self.predictions)
        key = self._long_key()
        data = self._long.get(key)
        text, dim = fg(*_palette.TEXT_RGB), fg(*_palette.DIM_RGB)
        source = f"{dim}{fit(self.provider.footer_label(self.runtime), cols)}{RESET}"
        if self.view == "month":
            from linecast.tides.month import render_month
            first = key[2]
            header = _render_header_line(
                cols, self.station_name, self.runtime, offset_minutes=self.months,
                location_menu=True, right="")
            footer = _help.footer(source, cols, lang,
                                  controls=(("v", "hint_view"), ("←→", "months")))
            return render_month(first, data[0] if data else None, data[1] if data else None,
                                self.runtime, header=header, footer=footer,
                                station_meta=self.station_meta, station_tz=self.station_tz,
                                now_local=now_local, mouse_pos=mouse_pos)
        if self.view == "makeup":
            from linecast.tides.makeup import render_makeup

            def header(right):
                return _render_header_line(cols, self.station_name, self.runtime,
                                           offset_minutes=self.months, location_menu=True,
                                           right=right)

            foot = _help.footer(source, cols, lang, controls=(("v", "hint_view"),))
            return render_makeup(key[2], data, self.runtime, header=header,
                                 footer=foot,
                                 station_tz=self.station_tz, now_local=now_local,
                                 mouse_pos=mouse_pos)
        from linecast.tides import year as _year
        year = key[2]
        predicted, observed, flood = data or ({}, {}, None)
        summary = _year.summary(year, predicted, observed, self.runtime, now_local.date())
        right = f"{text}{year}{RESET}" + (f"  {dim}{summary}{RESET}" if summary else "")
        header = _render_header_line(cols, self.station_name, self.runtime,
                                     offset_minutes=self.years, location_menu=True, right=right)
        legend = source
        pen_name = self.provider.observed_label
        if observed:
            pen, band = fg(*_year.PEN_RGB), fg(*_year.BAND_RGB)
            legend += (f"   {pen}⠤⠒⠉{RESET} {dim}{ts(pen_name, self.runtime)}{RESET}"
                       f"   {band}██{RESET} {dim}{ts('predicted', self.runtime)}{RESET}")
        footer = _help.footer(legend, cols, lang, controls=(("v", "hint_view"),))
        return _year.render_year(year, predicted, observed, flood, self.runtime,
                                 header=header, footer=footer, today=now_local.date(),
                                 tzinfo=self.station_tz, mouse_pos=mouse_pos,
                                 observed_name=pen_name)

    # --- keys and the wheel -----------------------------------------------
    def intercept(self, action):
        if super().intercept(action):
            return True
        if self.view == "day":
            return False
        # The month and year views move by months and years; the day's
        # time scrub stays where it was left.
        if action in ("fwd", "back"):
            return self._step(1 if action == "fwd" else -1)
        if action in SCRUBS:
            # a year at a time through the months; the years have no more
            if self.view != "year" and action in ("far_fwd", "far_back"):
                return self._step(12 if action == "far_fwd" else -12)
            return True
        if action == "reset":
            self.months = self.years = 0
            return True
        return False

    def on_wheel(self, direction, col, row):
        answer = super().on_wheel(direction, col, row)
        if answer is not NotImplemented or self.view == "day":
            return answer
        return self._step(direction)

    def on_action(self, key):
        if super().on_action(key):
            return True
        if key == "v":
            views = self.views
            self.view = views[(views.index(self.view) + 1) % len(views)]
            return True
        return False

    def render(self, offset_minutes=0, mouse_pos=None, active_alert=None,
               modal_scroll=0):
        with self._state_lock:
            self._finish_location()
        panel = self.locations.active
        if self.view != "day":
            output = self._render_long(None if panel else mouse_pos)
            cols, rows = get_terminal_size()
            floating = self._long_toast(cols, rows) + self.menu_overlay(cols, rows)
            return _live.overlay(output, floating), {}
        self.expand_for(offset_minutes)
        self.refresh_conditions()
        output = render(
            self.station_id,
            self.station_name,
            station_meta=self.station_meta,
            runtime=self.runtime,
            fullscreen=True,
            offset_minutes=offset_minutes,
            predictions=self.predictions,
            hilo=self.hilo,
            y_range=self.y_range,
            marine_data=self.marine_data,
            provider=self.provider,
            mouse_pos=None if panel else mouse_pos,
            location_menu=True,
            dist_nm=_station_distance(self.provider, self.station_meta, self.lat, self.lng),
        )
        cols, rows = get_terminal_size()
        floating = self.menu_overlay(cols, rows)
        output = _live.overlay(output, floating)
        return output, {}


def _answered(kind, data):
    """Whether what a month, year or makeup worker brought back is an
    answer.  The providers answer a failed fetch with an empty list, so
    a month is answered only with its curve and its turns, and a year
    with its days; what the gauge measured and the flood stage may be
    missing from an answer, as they are where there is no gauge."""
    if data is None:
        return False
    if kind == "month":
        return bool(data[0]) and bool(data[1])
    if kind == "year":
        return bool(data[0])
    return True


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    parser = tides_parser()
    args = parser.parse_args()
    runtime = TidesRuntime.from_sources(args)
    set_current(runtime)
    if args.view != "day":
        refuse_view_flag(parser, f"--{args.view}", runtime)
    # The tide curve is time, so in a right-to-left language the whole
    # view reads from the right, the next tide at the right edge
    from linecast.terminal import bidi as _bidi
    _bidi.set_mirror(True)
    sweep_legacy_cache()

    # --search / --nearby: list stations and exit.  A bare `--search`
    # behaves like --nearby (empty query = nearest stations).
    if args.nearby or args.search is not None:
        query = args.search or ""
        _search_stations(query, metric=runtime.metric,
                         limit=15 if not query.strip() else 20,
                         cli_location=args.location, lang=runtime.lang)
        return

    # Ask the terminal how wide it draws things before the spinner has
    # the screen: the probe wants stdin and stdout to itself.
    if not runtime.json_mode:
        from linecast.terminal.textwidth import calibrate_from_terminal
        calibrate_from_terminal()

    # everything from here to the first paint may block on the network
    # (station lookup, metadata, two weeks of predictions) — spin
    # (suppressed for --json: stdout must carry nothing but the payload)
    spin = Spinner(ts("loading", runtime))
    if not runtime.json_mode:
        spin.start()
    try:
        # Station: --station flag > TIDE_STATION env var > geolocation
        override = args.station or os.environ.get("TIDE_STATION", "").strip()
        place, country = None, ""  # what the station was found for
        model = None  # the global model's lookup, once asked ahead

        if override:
            provider = provider_for_id(override)
            if provider is not None:
                station_id = override
                station_name = plain_text(provider.name_for_id(override))
            else:
                # Text query — pick the closest matching station (first match
                # when the current location is unknown)
                matches = _find_matching_stations(override,
                                                  cli_location=args.location)
                if not matches:
                    from linecast._commands import say
                    from linecast.cli_i18n import cs
                    say(cs("tides_no_station_matching", runtime.lang, query=override),
                        runtime.lang, sys.stderr)
                    sys.exit(1)
                best = matches[0]
                provider = PROVIDERS[best["source"]]
                station_id = best["id"]
                station_name = best["name"] or unnamed_station(station_id[:8])
            # A named station says nothing about where the user is; the
            # units default still follows their own location, as it does
            # in the branch below.
            _lat, _lng, _cc = resolve_location(args.location, lang=runtime.lang)
            own = country_for_defaults(args.location, _cc, _lat, _lng)
            if own:
                runtime = TidesRuntime.from_sources(args, country=own)
                set_current(runtime)
        else:
            # return_label: the forward geocoder already named the place
            # the user asked for. Keeping it spares a reverse-geocode
            # round trip and, more to the point, keeps the header able to
            # show that "Leith" was read as the one in Tasmania.
            lat, lng, country_code, resolved_label = resolve_location(
                args.location, lang=runtime.lang, return_label=True)
            if lat is None:
                from linecast._commands import say
                from linecast.cli_i18n import cs
                say(cs("tides_location_unknown", runtime.lang), runtime.lang, sys.stderr)
                sys.exit(1)
            # The lookups from here to the station's may all wait on the
            # network, so the global model is asked ahead beside them
            # (stations._Ahead), the country's as well as the stations'.
            model = _Ahead(lat, lng, _AHEAD_S)
            if location_overridden(args.location):
                # Provider routing (CHS for Canada, QLD for Queensland)
                # hinges on the country of the target location, which an
                # override leaves blank.
                from linecast._geocode import reverse_geocode
                country_code = reverse_geocode(lat, lng)[1]
            if resolved_label:
                from linecast._geocode import place_label
                resolved_label = place_label(lat, lng, resolved_label, runtime.lang)

            # Re-resolve the runtime a cold cache made countryless.
            own = country_for_defaults(args.location, country_code, lat, lng)
            if own:
                runtime = TidesRuntime.from_sources(args, country=own)
                set_current(runtime)

            try:
                provider, station_id, station_name = _station_for_location(
                    lat, lng, country_code, label=resolved_label, model=model)
            except Unreachable:
                # Offline, and nothing kept for the place: say so, as the
                # location menu does, rather than that it has no tides
                spin.stop()
                print(ts("load_failed", runtime,
                         name=resolved_label or f"{lat:.2f}, {lng:.2f}"), file=sys.stderr)
                sys.exit(1)
            place, country = (lat, lng, resolved_label or ""), country_code or ""

            if station_id is None and runtime.json_mode:
                # No station in range: emit the payload shape anyway, with
                # station/events/series empty-or-null, and exit cleanly.
                import json as _json
                from linecast.sunshine.json import location_label
                from linecast.tides.json import build_payload
                payload = build_payload(
                    None, runtime, datetime.now().astimezone(), [], [],
                    location=resolved_label or location_label(lat, lng),
                )
                print(_json.dumps(payload, ensure_ascii=False))
                return

            if station_id is None:
                from linecast._commands import say
                from linecast.cli_i18n import cs
                say(cs("tides_no_station", runtime.lang), runtime.lang, sys.stderr)
                say("  " + cs("tides_no_station_try", runtime.lang), runtime.lang, sys.stderr)
                if not TIDECHECK.available():
                    say("  " + cs("tides_tidecheck_hint", runtime.lang), runtime.lang,
                        sys.stderr)
                sys.exit(1)

        if args.view in ("year", "makeup") and not provider.year_view:
            spin.stop()
            from linecast.cli_i18n import cs
            parser.error(cs("tides_view_unavailable", runtime.lang, flag=f"--{args.view}",
                            station=station_name))

        station_meta, station_name, station_tz = _station_details(
            provider, station_id, station_name)
        # a station asked for by name is not far from anywhere
        lat, lng = place[:2] if place else (None, None)
        dist_nm = _station_distance(provider, station_meta, lat, lng)
        now_local = _station_now(station_meta)
        today = now_local.date()

        if runtime.json_mode:
            import json as _json
            from linecast.tides.json import build_payload
            preds = provider.tides_range(
                station_id, today - timedelta(days=1),
                today + timedelta(days=2), station_tz)
            hilo_data = provider.hilo_range(
                station_id, today - timedelta(days=1),
                today + timedelta(days=2), station_tz)
            now_local = _station_now(station_meta, preds or hilo_data)
            tz_name = (getattr(station_tz, "key", None)
                       or (now_local.tzname() if now_local.tzinfo else None))
            payload = build_payload(
                station_name, runtime, now_local, preds, hilo_data,
                station_id=station_id, source=provider.name, tz_name=tz_name,
                dist_nm=dist_nm,
            )
            print(_json.dumps(payload, ensure_ascii=False))
            return

        if runtime.oneline:
            from linecast.terminal.oneline import emit
            from linecast.tides.oneline import tides_oneline
            hilo_data = provider.hilo_range(
                station_id, today - timedelta(days=1),
                today + timedelta(days=1), station_tz)
            line = tides_oneline(station_name, hilo_data or [],
                                 _station_now(station_meta, hilo_data),
                                 runtime, dist_nm=dist_nm)
            spin.stop()
            emit(line)
            return

        fetch_start, fetch_end, y_range, marine_data, preds, hilo_data = _fetch_station(
            provider, station_id, station_meta, station_tz, runtime.live)

        if not preds:
            spin.stop()
            print(ts("load_failed", runtime, name=station_name), file=sys.stderr)
            sys.exit(1)

        if runtime.live or args.view != "day":
            app = TidesApp(
                provider, station_id, station_name, station_meta,
                station_tz, runtime, preds, hilo_data, fetch_start, fetch_end,
                y_range=y_range, marine_data=marine_data, place=place, country=country,
            )
            app.view = args.view
            if runtime.live:
                spin.stop()
                app.run()
            else:
                # A single frame must wait for the month, year, or fit;
                # the live renderer normally loads it in the background.
                app._start_long()
                app._long_worker.join()
                spin.stop()
                if app._long_key() not in app._long:
                    # The fetch failed, and the frame would be the view
                    # with no water in it; say so, as when no station
                    # could be looked for
                    print(ts("load_failed", runtime, name=station_name), file=sys.stderr)
                    sys.exit(1)
                _live.print_frame(app._render_long(None))
        elif provider is NOAA:
            # NOAA's static view is the calendar day, which render fetches
            # itself from the month already cached above; every other
            # provider shows the same 24-hour window as the live view.
            out = render(
                station_id,
                station_name,
                station_meta=station_meta,
                runtime=runtime,
                y_range=y_range,
                marine_data=marine_data,
                provider=provider,
                dist_nm=dist_nm,
            )
            spin.stop()
            _live.print_frame(out)
        else:
            out = render(
                station_id,
                station_name,
                station_meta=station_meta,
                runtime=runtime,
                predictions=preds,
                hilo=hilo_data,
                y_range=y_range,
                marine_data=marine_data,
                provider=provider,
                dist_nm=dist_nm,
            )
            spin.stop()
            _live.print_frame(out)
    finally:
        spin.stop()
        if model is not None:
            model.cancel()
