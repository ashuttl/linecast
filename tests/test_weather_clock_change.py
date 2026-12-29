"""The hourly chart across a clock change (issue #110).

Open-Meteo stamps a whole response with the zone's UTC offset at the
moment of the request, so a forecast that spans a clock change labels
every hour after it in the offset of the day it was fetched.  wall_clock
reads the stamps back through the zone, which gives the day of the
change 23 or 25 samples, and the chart then lays its markers out among
the samples, where the curve draws them, rather than by counting clock
hours from the first.
"""

from datetime import date, datetime, timedelta, timezone
from unittest.mock import patch
from zoneinfo import ZoneInfo

from linecast.weather import live as _weather_live
from linecast._timefmt import fmt_hour
from linecast._runtime import WeatherRuntime
from linecast.weather.historical import HistoricalAverages
from linecast.weather.hourly import (
    _column_of,
    _compute_sun_labels,
    _compute_time_markers,
    _prepare_hourly_window,
    time_scale,
    render_hourly,
)
from linecast.weather.forecast import wall_clock

TORONTO = ZoneInfo("America/Toronto")
WIDTH = 97  # 48 hours shown


def _stamped(first, hours, offset_seconds, sunrise=(), sunset=(), current=None):
    """A response as Open-Meteo sends it: every stamp in one offset."""
    times = [(first + timedelta(hours=i)).isoformat(timespec="minutes") for i in range(hours)]
    return {
        "timezone": "America/Toronto",
        "utc_offset_seconds": offset_seconds,
        "hourly": {"time": times, "temperature_2m": [float(i) for i in range(hours)]},
        "daily": {"time": sorted({t[:10] for t in times}),
                  "sunrise": list(sunrise), "sunset": list(sunset)},
        "current": {"time": current} if current else {},
    }


def _wall_clock_series(first_utc, hours):
    """Hourly wall-clock times in Toronto for `hours` instants from `first_utc`."""
    return [(first_utc + timedelta(hours=i)).astimezone(TORONTO).replace(tzinfo=None)
            for i in range(hours)]


def _forecast(dts, sun=()):
    n = len(dts)
    return {
        "timezone": "America/Toronto",
        "hourly": {
            "time": [dt.isoformat(timespec="minutes") for dt in dts],
            "temperature_2m": [10.0 + (i % 24) for i in range(n)],
            "precipitation_probability": [0] * n,
            "precipitation": [0.0] * n,
            "weather_code": [1] * n,
        },
        "daily": {"time": [], "sunrise": [r for r, _ in sun], "sunset": [s for _, s in sun]},
    }


def _runtime():
    return WeatherRuntime(live=False, icons="emoji", lang="en", oneline=False, use_24h=True)


def _col(i, n):
    """Where the chart draws the i-th of n samples."""
    return int(i / (n - 1) * (WIDTH - 1))


class TestWallClock:
    def test_the_hours_after_the_clocks_go_back_read_an_hour_earlier(self):
        # Stamped GMT-4 throughout, as a request made before the change is.
        data = _stamped(datetime(2025, 11, 1), 72, -14400,
                        sunrise=["2025-11-01T07:53", "2025-11-02T07:55", "2025-11-03T07:56"],
                        sunset=["2025-11-01T18:07", "2025-11-02T18:06", "2025-11-03T18:05"],
                        current="2025-11-03T12:00")
        wall_clock(data)
        times = data["hourly"]["time"]
        assert len(times) == 72
        assert times.count("2025-11-02T01:00") == 2
        assert sum(t.startswith("2025-11-02T") for t in times) == 25
        assert times[-1] == "2025-11-03T22:00"
        assert data["daily"]["sunrise"] == ["2025-11-01T07:53", "2025-11-02T06:55",
                                            "2025-11-03T06:56"]
        assert data["daily"]["sunset"][2] == "2025-11-03T17:05"
        assert data["current"]["time"] == "2025-11-03T11:00"

    def test_json_starts_at_the_current_hour_when_the_clocks_go_back(self):
        from linecast.weather.json import build_payload
        data = wall_clock(_stamped(datetime(2025, 11, 2), 4, -14400))
        # The two 01:00 samples have temperatures 1 and 2.
        first = datetime(2025, 11, 2, 1, 30)
        for now, expected in ((first, [1, 2, 3]), (first.replace(fold=1), [2, 3])):
            payload = build_payload(data, "Toronto", "CA", _runtime(), now=now)
            assert [h["temperature"] for h in payload["hourly"]] == expected

    def test_the_hour_the_clocks_skip_is_not_in_the_series(self):
        data = _stamped(datetime(2026, 3, 7), 72, -18000)
        wall_clock(data)
        times = data["hourly"]["time"]
        assert "2026-03-08T02:00" not in times
        assert sum(t.startswith("2026-03-08T") for t in times) == 23
        assert times[-1] == "2026-03-10T00:00"

    def test_a_span_with_no_change_is_left_as_it_came(self):
        data = _stamped(datetime(2026, 9, 14), 72, -14400, sunrise=["2026-09-14T06:56"])
        before = list(data["hourly"]["time"])
        wall_clock(data)
        assert data["hourly"]["time"] == before
        assert data["daily"]["sunrise"] == ["2026-09-14T06:56"]

    def test_without_a_zone_the_machine_knows_nothing_moves(self):
        data = _stamped(datetime(2025, 11, 1), 72, -14400)
        before = list(data["hourly"]["time"])
        data["timezone"] = "Mars/Olympus"
        wall_clock(data)
        assert data["hourly"]["time"] == before
        del data["timezone"]
        assert wall_clock(data)["hourly"]["time"] == before
        assert wall_clock(None) is None

    def test_a_null_stamp_is_left_alone(self):
        data = _stamped(datetime(2025, 11, 1), 72, -14400)
        data["hourly"]["time"][5] = None
        data["daily"]["sunrise"] = [None]
        wall_clock(data)
        assert data["hourly"]["time"][5] is None
        assert data["daily"]["sunrise"] == [None]


class TestPolarNight:
    """Open-Meteo gives a day without a sunrise a sunrise and a sunset
    both at its midnight. That is no sunset: not at 00:00, and not at
    23:00 the evening before, where wall_clock moves the pair once the
    clocks have gone back (Longyearbyen, October 2026)."""

    DAYS = ["2026-10-25", "2026-10-26", "2026-10-27", "2026-10-28"]
    SUNRISE = ["2026-10-25T11:36", "2026-10-26T12:11", "2026-10-27T00:00", "2026-10-28T00:00"]
    SUNSET = ["2026-10-25T13:43", "2026-10-26T13:09", "2026-10-27T00:00", "2026-10-28T00:00"]

    def _data(self):
        # Fetched on the 24th, in summer time: every stamp is +02:00.
        first = datetime(2026, 10, 25)
        times = [(first + timedelta(hours=i)).isoformat(timespec="minutes")
                 for i in range(96)]
        return wall_clock({
            "timezone": "Arctic/Longyearbyen",
            "utc_offset_seconds": 7200,
            "hourly": {"time": times, "temperature_2m": [0.0] * 96,
                       "precipitation_probability": [0] * 96,
                       "precipitation": [0.0] * 96, "weather_code": [3] * 96},
            "daily": {"time": list(self.DAYS), "sunrise": list(self.SUNRISE),
                      "sunset": list(self.SUNSET)},
        })

    def test_the_sunless_days_have_no_sun_events(self):
        from linecast.weather.hourly import _parse_sun_events
        events = _parse_sun_events(self._data()["daily"])
        assert events[2:] == [(None, None), (None, None)]
        # The last days with a sun keep theirs, the 26th on winter time.
        assert events[1] == (datetime(2026, 10, 26, 11, 11), datetime(2026, 10, 26, 12, 9))

    def test_the_chart_marks_no_sunset_in_the_night(self):
        from linecast.weather.hourly import _parse_sun_events
        data = self._data()
        wdts = [datetime.fromisoformat(t) for t in data["hourly"]["time"]]
        labels = _compute_sun_labels(wdts, _parse_sun_events(data["daily"]), WIDTH,
                                     _runtime())
        assert sorted(lbl for lbl, _ in labels.values()) == [
            "↑10:36", "↑11:11", "↓12:09", "↓12:43"]

    def test_the_json_gives_the_sunless_days_no_times(self):
        from linecast.weather.json import build_payload
        payload = build_payload(self._data(), "", "NO", _runtime(),
                                now=datetime(2026, 10, 27, 12))
        assert payload["today"]["sunrise"] is None
        assert payload["today"]["sunset"] is None
        assert [(d["sunrise"], d["sunset"]) for d in payload["daily"]] == [
            (None, None), (None, None)]

    def test_a_day_the_sun_does_not_set_keeps_its_daylight(self):
        from linecast.weather.hourly import _parse_sun_events
        daily = {"sunrise": ["2026-06-21T00:00"], "sunset": ["2026-06-22T00:00"]}
        assert _parse_sun_events(daily) == [
            (datetime(2026, 6, 21), datetime(2026, 6, 22))]


class TestMarkersFollowTheSamples:
    """Every marker sits on the column of the sample it names."""

    def _window(self, dts, now, sun=()):
        # At the time scale the chart would draw this forecast at
        data = _forecast(dts, sun=sun)
        window = _prepare_hourly_window(data["hourly"], now, WIDTH,
                                        offset_minutes=-12 * 60,
                                        cols_per_hour=time_scale(data, _runtime()))
        assert window is not None
        return window

    def _check(self, dts, now, sunrise, skipped_hour=None, tick_hour=3):
        sun = [(sunrise.isoformat(timespec="minutes"), None)]
        window = self._window(dts, now, sun=sun)
        wdts = window["dts"]
        n = len(wdts)
        assert window["total_hours"] == n - 1
        if skipped_hour:
            assert skipped_hour not in wdts

        # The now line
        assert int(_column_of(now, wdts, WIDTH)) == _col(wdts.index(now), n)

        # The midnight dividers, each on a sample whose hour is 0
        midnights, _noons, _names = _compute_time_markers(wdts, WIDTH, _runtime())
        expected = {_col(i, n) for i, dt in enumerate(wdts) if dt.hour == 0}
        expected = {x for x in expected if 0 < x < WIDTH - 1}
        assert midnights == expected

        # The sunrise, forty minutes past the hour it follows
        labels = _compute_sun_labels(wdts, [(sunrise, None)], WIDTH, _runtime())
        on_the_hour = sunrise.replace(minute=0)
        i = wdts.index(on_the_hour)
        assert list(labels) == [int((i + sunrise.minute / 60) / (n - 1) * (WIDTH - 1))]

        # The tick labels, read off the rendered line
        lines = render_hourly(_forecast(dts, sun=sun),
                              WIDTH, now=now, runtime=_runtime(), offset_minutes=-12 * 60)
        import re
        tick = re.sub(r"\x1b\[[0-9;]*m", "", lines[1])
        first_tick = next(dt for dt in wdts if dt.hour == tick_hour and dt > wdts[7])
        x = _col(wdts.index(first_tick), n)
        label = "╵" + fmt_hour(tick_hour, True)
        assert tick[x:x + len(label)] == label, tick
        now_x = _col(wdts.index(now), n)
        assert tick[now_x] == "│" and tick[now_x + 1] == " ", tick

    def test_the_night_the_clocks_go_forward(self):
        # 2026-03-08 02:00 EST becomes 03:00 EDT: the day has 23 samples.
        dts = _wall_clock_series(datetime(2026, 3, 6, 5, tzinfo=timezone.utc), 96)
        now = datetime(2026, 3, 8, 5, 0)
        self._check(dts, now, sunrise=datetime(2026, 3, 8, 6, 40),
                    skipped_hour=datetime(2026, 3, 8, 2, 0))

    def test_the_night_the_clocks_go_back(self):
        # 2025-11-02 01:00 comes twice: the day has 25 samples.
        dts = _wall_clock_series(datetime(2025, 10, 31, 4, tzinfo=timezone.utc), 96)
        now = datetime(2025, 11, 2, 5, 0)
        window = self._window(dts, now)
        assert window["dts"].count(datetime(2025, 11, 2, 1, 0)) == 2
        self._check(dts, now, sunrise=datetime(2025, 11, 2, 6, 40))

    def test_the_now_line_in_an_hour_that_comes_twice(self):
        # Half past one, before the clocks go back and after: half way
        # from the first 01:00 to the second, then from that to 02:00.
        dts = _wall_clock_series(datetime(2025, 10, 31, 4, tzinfo=timezone.utc), 96)
        half_past = datetime(2025, 11, 2, 1, 30)
        wdts = self._window(dts, half_past)["dts"]
        first = wdts.index(datetime(2025, 11, 2, 1, 0))
        for now, sample in ((half_past, first), (half_past.replace(fold=1), first + 1)):
            assert _column_of(now, wdts, WIDTH) == (sample + 0.5) / (len(wdts) - 1) * (WIDTH - 1)

    def test_the_chart_opens_on_the_second_of_the_two_hours(self):
        dts = _wall_clock_series(datetime(2025, 10, 31, 4, tzinfo=timezone.utc), 96)
        hourly = _forecast(dts)["hourly"]
        first = dts.index(datetime(2025, 11, 2, 1, 0))
        half_past = datetime(2025, 11, 2, 1, 30)
        for now, sample in ((half_past, first), (half_past.replace(fold=1), first + 1)):
            window = _prepare_hourly_window(hourly, now, WIDTH)
            assert window["start_idx"] == sample
            assert window["offset_minutes"] == 0

    def test_the_now_line_in_the_hour_before_the_clocks_go_forward(self):
        # 01:30 is half way to the next sample, though that one reads 03:00.
        dts = _wall_clock_series(datetime(2026, 3, 6, 5, tzinfo=timezone.utc), 96)
        now = datetime(2026, 3, 8, 1, 30)
        wdts = self._window(dts, now)["dts"]
        i = wdts.index(datetime(2026, 3, 8, 1, 0))
        assert _column_of(now, wdts, WIDTH) == (i + 0.5) / (len(wdts) - 1) * (WIDTH - 1)

    def test_an_ordinary_night_is_laid_out_as_before(self):
        # No change in the span: the sample axis and the clock agree, and
        # the now line sits where the old clock-hour formula put it.
        # (Enough hours after now that the window is not cut short.)
        dts = _wall_clock_series(datetime(2026, 9, 14, 4, tzinfo=timezone.utc), 120)
        now = datetime(2026, 9, 16, 5, 0)
        window = self._window(dts, now)
        assert int(_column_of(now, window["dts"], WIDTH)) == int(12 / 48 * (WIDTH - 1))
        self._check(dts, now, sunrise=datetime(2026, 9, 16, 6, 40))

    def test_the_hover_reads_the_sample_under_the_now_line(self):
        dts = _wall_clock_series(datetime(2026, 3, 6, 5, tzinfo=timezone.utc), 96)
        now = datetime(2026, 3, 8, 5, 0)
        window = self._window(dts, now)
        col = int(_column_of(now, window["dts"], WIDTH))
        # The hover chip's column-to-sample formula, from weather/view.py
        idx = int(col / (WIDTH - 1) * window["total_hours"] + 0.5)
        assert window["dts"][idx] == now

    def test_a_moment_outside_the_window_has_no_column(self):
        dts = _wall_clock_series(datetime(2026, 9, 14, 4, tzinfo=timezone.utc), 96)
        assert _column_of(dts[0] - timedelta(hours=1), dts, WIDTH) is None
        assert _column_of(dts[-1] + timedelta(minutes=1), dts, WIDTH) is None
        assert _column_of(dts[-1], dts, WIDTH) == WIDTH - 1
        assert _column_of(dts[0], dts, WIDTH) == 0


class TestProseInAnHourThatComesTwice:
    """The paragraph takes the hour we are in for the present, and the
    first of the two for the past once it is over."""

    FIRST = datetime(2025, 11, 2, 1, 30)

    def _hourly(self):
        dts = _wall_clock_series(datetime(2025, 11, 1, 4, tzinfo=timezone.utc), 72)
        return dts.index(datetime(2025, 11, 2, 1, 0)), _forecast(dts)["hourly"]

    def test_the_hours_ahead_start_at_the_one_we_are_in(self):
        from linecast.weather.narrative import _hours_ahead
        first, hourly = self._hourly()
        assert _hours_ahead(hourly, self.FIRST)[0][0] == first
        assert _hours_ahead(hourly, self.FIRST.replace(fold=1))[0][0] == first + 1

    def test_rain_in_the_first_hour_is_past_in_the_second(self):
        from linecast.weather.narrative import _past_precip
        first, hourly = self._hourly()
        hourly["precipitation"][first] = 20.0
        hourly["weather_code"][first] = 63
        assert _past_precip(hourly, self.FIRST, _runtime())[0] == ""
        assert _past_precip(hourly, self.FIRST.replace(fold=1), _runtime())[0] != ""


HIST = HistoricalAverages(avg_high=40.0, avg_low=25.0, avg_precip=0.1, years=10)


class TestArchiveDay:
    """The climate archive is read for the day it is at the location."""

    def _gather(self, there):
        with patch.object(_weather_live, "reverse_geocode",
                          return_value=("Kiritimati", "KI", {})), \
             patch.object(_weather_live, "fetch_forecast",
                          return_value={"timezone": "Pacific/Kiritimati"}), \
             patch.object(_weather_live, "fetch_aqi", return_value=None), \
             patch.object(_weather_live, "fetch_alerts", return_value=[]), \
             patch.object(_weather_live, "local_now", return_value=there), \
             patch.object(_weather_live, "fetch_historical", return_value=HIST) as hist:
            runtime = WeatherRuntime(live=False, icons="emoji", lang="en", oneline=False)
            result = _weather_live.gather(1.87, -157.4, "KI", runtime)
        return result, hist

    def test_across_the_date_line_the_archive_is_asked_for_the_day_there(self):
        result, hist = self._gather(datetime(2030, 1, 1, 12, 0))
        assert result["historical"] is HIST
        assert hist.call_count == 2
        assert hist.call_args_list[-1].args[2] == date(2030, 1, 1)

    def test_on_the_same_day_one_answer_serves(self):
        _result, hist = self._gather(datetime.combine(date.today(), datetime.min.time()))
        assert hist.call_count == 1
