"""A forecast from an earlier day: how it is detected, what the view says
about it, and how a newer one is asked for (issue #68)."""

import json
import re
import threading
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from linecast.weather import live as _weather_live
from linecast.weather import view as weather
from linecast.weather import forecast as _forecast
from linecast.weather.forecast import forecast_date, forecast_is_old, forecast_is_todays
from linecast.weather.header import render_header
from linecast.weather.narrative import comparative_sentence
from linecast.weather.historical import HistoricalAverages
from linecast._runtime import WeatherRuntime
from linecast.weather.live import WeatherApp
from linecast.weather.view import forecast_notice

FIXTURE = json.loads(
    (Path(__file__).parent / "fixtures" / "open_meteo_forecast.json").read_text())
# The fixture's daily series starts 2026-03-04, so it calls 2026-03-05 today.
MADE = datetime(2026, 3, 5, 14, 30)      # a Thursday
LATER = datetime(2026, 3, 7, 9, 0)       # the Saturday after


def _strip(text):
    return re.sub(r"\x1b\[[0-9;]*m", "", text)


def _runtime(lang="en", use_24h=False):
    return SimpleNamespace(lang=lang, use_24h=use_24h)


class TestForecastDate:
    def test_is_the_second_daily_entry(self):
        assert forecast_date(FIXTURE) == MADE.date()

    def test_none_without_a_daily_series(self):
        assert forecast_date({}) is None
        assert forecast_date({"daily": {"time": ["2026-03-04"]}}) is None
        assert forecast_date({"daily": {"time": ["x", "not a date"]}}) is None


class TestForecastIsTodays:
    def test_true_on_the_day_it_was_made(self):
        with patch.object(_forecast, "local_now", return_value=MADE):
            assert forecast_is_todays(FIXTURE)

    def test_false_on_a_later_day(self):
        with patch.object(_forecast, "local_now", return_value=LATER):
            assert not forecast_is_todays(FIXTURE)

    def test_false_at_midnight_after(self):
        with patch.object(_forecast, "local_now",
                          return_value=datetime(2026, 3, 6, 0, 0)):
            assert not forecast_is_todays(FIXTURE)

    def test_false_for_a_payload_without_days(self):
        assert not forecast_is_todays({"timezone": "UTC"})

    def test_is_the_cache_test_for_the_forecast(self):
        runtime = SimpleNamespace(celsius=True, metric=True, wind_unit="km/h",
                                  wind_unit_param="kmh")
        with patch.object(_forecast, "fetch_json_cached",
                          return_value={"ok": 1}) as cached:
            assert _forecast.fetch_forecast(43.0, -70.0, runtime) == {"ok": 1}
        assert cached.call_args.kwargs["fresh"] is forecast_is_todays


class TestForecastIsOld:
    MORNING = {**FIXTURE, "current": {"time": "2026-03-05T00:30"}}

    @pytest.mark.parametrize("hours, old", [(0, False), (2.5, False), (4, True), (20, True)])
    def test_by_its_age(self, hours, old):
        now = datetime(2026, 3, 5, 0, 30) + timedelta(hours=hours)
        assert forecast_is_old(self.MORNING, now) is old

    def test_a_new_day_makes_it_old_at_once(self):
        just_before = {"daily": FIXTURE["daily"], "current": {"time": "2026-03-05T23:45"}}
        assert not forecast_is_old(just_before, datetime(2026, 3, 5, 23, 59))
        assert forecast_is_old(just_before, datetime(2026, 3, 6, 0, 1))

    def test_not_without_a_time_to_go_by(self):
        assert not forecast_is_old({"daily": FIXTURE["daily"]}, MADE)

    def test_the_notice_gives_the_time_when_it_is_from_today(self):
        with patch.object(weather, "local_now", return_value=datetime(2026, 3, 5, 23, 0)):
            line = _strip(forecast_notice(self.MORNING, _runtime(use_24h=True)))
        assert line.startswith("This forecast is from Thursday 00:30; a newer one")


class TestForecastNotice:
    def test_nothing_on_the_day_it_was_made(self):
        with patch.object(weather, "local_now", return_value=MADE):
            assert forecast_notice(FIXTURE, _runtime()) is None

    def test_nothing_for_data_without_days(self):
        assert forecast_notice({"timezone": "UTC"}, _runtime()) is None

    def test_names_the_day_and_says_to_run_again(self):
        with patch.object(weather, "local_now", return_value=LATER):
            line = _strip(forecast_notice(FIXTURE, _runtime()))
        assert line == ("This forecast is from Thursday; a newer one could not be "
                        "fetched. Run again to retry.")

    def test_live_offers_the_key(self):
        with patch.object(weather, "local_now", return_value=LATER):
            line = _strip(forecast_notice(FIXTURE, _runtime(), live=True))
        assert line.endswith("Press r to retry.")

    def test_a_failed_retry_shows_when(self):
        with patch.object(weather, "local_now", return_value=LATER):
            line = _strip(forecast_notice(
                FIXTURE, _runtime(), live=True, failed_at=datetime(2026, 3, 7, 14, 32)))
        assert "could not be fetched at 2:32p." in line
        with patch.object(weather, "local_now", return_value=LATER):
            line = _strip(forecast_notice(
                FIXTURE, _runtime(use_24h=True), live=True,
                failed_at=datetime(2026, 3, 7, 14, 32)))
        assert "could not be fetched at 14:32." in line

    def test_while_fetching_says_so(self):
        with patch.object(weather, "local_now", return_value=LATER):
            line = _strip(forecast_notice(FIXTURE, _runtime(), live=True, fetching=True))
        assert line == "Fetching a newer forecast…"

    def test_a_week_or_more_ago_gives_the_date(self):
        with patch.object(weather, "local_now",
                          return_value=datetime(2026, 3, 12, 9, 0)):
            line = _strip(forecast_notice(FIXTURE, _runtime()))
        assert line.startswith("This forecast is from 2026-03-12".replace("12", "05"))

    def test_the_day_is_in_the_users_language(self):
        with patch.object(weather, "local_now", return_value=LATER):
            line = _strip(forecast_notice(FIXTURE, _runtime(lang="fr")))
        assert "jeudi" in line
        assert "prévision" in line and "Relancez" in line   # one-shot: run again

    def test_the_line_sits_under_the_header(self):
        runtime = WeatherRuntime.defaults()
        with patch("linecast.weather.view.get_terminal_size", return_value=(100, 30)), \
             patch("linecast.weather.view.local_now", return_value=LATER), \
             patch("linecast.weather.hourly.local_now", return_value=LATER):
            notice = forecast_notice(FIXTURE, runtime)
            output, _ = weather.render_from_data(FIXTURE, [], runtime,
                                                 location_name="Toronto", notice=notice)
        lines = _strip(output).split("\n")
        assert lines[1].startswith("This forecast is from Thursday")
        assert lines[2] == ""


class TestDailyLabels:
    def _rows(self, now):
        from linecast.weather.daily import render_daily
        runtime = WeatherRuntime.defaults()
        lines = render_daily(FIXTURE, 100, runtime, now=now)
        return [_strip(line).split()[0] for line in lines]

    def test_the_first_row_is_today_on_the_day_it_was_made(self):
        assert self._rows(MADE)[:3] == ["Today", "Fri", "Sat"]

    def test_the_first_row_is_its_weekday_on_a_later_day(self):
        # The forecast's days keep their names; none of them is today.
        assert self._rows(LATER)[:3] == ["Thu", "Fri", "Sat"]


class TestComparisonDates:
    @pytest.mark.parametrize("hour", [9, 15])
    def test_stale_forecast_compares_the_actual_days(self, hour):
        daily = dict(FIXTURE["daily"], temperature_2m_max=[20, 20, 40, 60, 40, 20, 20, 20])
        now = LATER.replace(hour=hour)
        # March 7 is warmer than March 6; March 8 is cooler than March 7.
        expected = ("Today's high will be 20° warmer than yesterday's" if hour == 9
                    else "Tomorrow's high will be 20° cooler than today's")
        assert expected in comparative_sentence(daily, now, WeatherRuntime.defaults())

    @pytest.mark.parametrize("hour", [9, 15])
    def test_expired_forecast_has_no_comparison(self, hour):
        assert comparative_sentence(FIXTURE["daily"], datetime(2026, 3, 12, hour),
                                    WeatherRuntime.defaults()) == ""

    def test_missing_comparison_day_does_not_use_a_neighbour(self):
        daily = {"time": ["2026-03-05", "2026-03-07", "2026-03-08"],
                 "temperature_2m_max": [20, 60, 40]}
        assert comparative_sentence(daily, LATER, WeatherRuntime.defaults()) == ""


class TestHistoricalComparisonDates:
    @pytest.mark.parametrize("now, expected", [
        (MADE, "20° below avg"),
        (LATER, "20° above avg"),
        (datetime(2026, 3, 12, 9), None),
    ])
    def test_header_compares_todays_high_or_omits_an_expired_forecast(self, now, expected):
        daily = dict(FIXTURE["daily"], temperature_2m_max=[20, 20, 40, 60, 40, 20, 20, 20])
        data = dict(FIXTURE, daily=daily)
        hist = HistoricalAverages(avg_high=40, avg_low=20, avg_precip=0, years=10)
        with patch.object(_forecast, "datetime") as clock:
            clock.now.return_value = now
            header = _strip(render_header(data, 200, runtime=WeatherRuntime.defaults(),
                                          historical=hist))
        if expected is None:
            assert "avg" not in header
        else:
            assert expected in header


def _app(clock=lambda: 1000.0):
    with patch("time.monotonic", side_effect=clock):
        return WeatherApp({"v": 1}, [], None, 43.0, -70.0, _runtime(),
                          location_name="Westbrook", historical=None, country="US")


class TestRetryKey:
    def test_r_asks_for_a_newer_forecast_now(self):
        app = _app()
        with patch.object(_weather_live, "fetch_forecast", return_value={"v": 2}) as forecast, \
             patch.object(_weather_live, "fetch_alerts", return_value=[]), \
             patch.object(_weather_live, "reverse_geocode", return_value=("", "US", {})), \
             patch.object(_weather_live, "fetch_aqi", return_value=None), \
             patch("time.monotonic", return_value=1001.0):
            assert app.on_action("r")     # well inside the interval
            app._worker.join(1.0)
        forecast.assert_called_once_with(43.0, -70.0, app.runtime)
        assert app.data == {"v": 2}

    def test_a_refresh_that_still_gets_an_old_forecast_records_when(self):
        app = _app()
        with patch.object(_weather_live, "fetch_forecast", return_value=FIXTURE), \
             patch.object(_weather_live, "fetch_alerts", return_value=[]), \
             patch.object(_weather_live, "reverse_geocode", return_value=("", "US", {})), \
             patch.object(_weather_live, "fetch_aqi", return_value=None), \
             patch.object(_forecast, "datetime") as dt:
            dt.now.return_value = LATER
            app.on_action("r")
            app._worker.join(1.0)
        assert app.attempted == LATER    # the notice can say when it was tried

    def test_a_refresh_that_gets_todays_forecast_records_nothing(self):
        # At midnight the forecast stops being today's; the line must not
        # then report the fetch that got it, which succeeded, as a failed one.
        app = _app()
        with patch.object(_weather_live, "fetch_forecast", return_value=FIXTURE), \
             patch.object(_weather_live, "fetch_alerts", return_value=[]), \
             patch.object(_weather_live, "reverse_geocode", return_value=("", "US", {})), \
             patch.object(_weather_live, "fetch_aqi", return_value=None), \
             patch.object(_forecast, "local_now", return_value=MADE):
            app.on_action("r")
            app._worker.join(1.0)
        assert app.attempted is None

    def test_other_keys_are_not_ours(self):
        app = _app()
        assert not app.on_action("x")
        assert app._worker is None

    def test_r_during_a_refresh_starts_no_second_one(self):
        app = _app()
        release = threading.Event()

        def slow_forecast(*a, **k):
            release.wait(1.0)
            return {"v": 2}

        with patch.object(_weather_live, "fetch_forecast", side_effect=slow_forecast), \
             patch.object(_weather_live, "fetch_alerts", return_value=[]), \
             patch.object(_weather_live, "reverse_geocode", return_value=("", "US", {})), \
             patch.object(_weather_live, "fetch_aqi", return_value=None):
            app.on_action("r")
            worker = app._worker
            app.on_action("r")
            assert app._worker is worker
            release.set()
            worker.join(1.0)

    def test_render_passes_the_notice(self):
        app = _app()
        app.data = FIXTURE
        with patch.object(_weather_live, "render_from_data",
                          return_value=("out", {})) as render, \
             patch.object(weather, "local_now", return_value=LATER), \
             patch("time.monotonic", return_value=1001.0):
            app.render()
        notice = _strip(render.call_args.kwargs["notice"])
        assert notice.startswith("This forecast is from Thursday")
        assert notice.endswith("Press r to retry.")
