"""Tests for --oneline compact single-line renderers."""

import re
from datetime import datetime, timezone, timedelta

from linecast.weather.oneline import weather_oneline
from linecast.sunshine.oneline import sunshine_oneline
from linecast.moon.oneline import moon_oneline
from linecast.tides.oneline import tides_oneline
from linecast._runtime import WeatherRuntime, TidesRuntime, RuntimeConfig


# Strip ANSI escape sequences for content assertions
def _strip_ansi(s):
    return re.sub(r"\x1b\[[0-9;]*m", "", s)


# ---------------------------------------------------------------------------
# Weather oneline
# ---------------------------------------------------------------------------

class TestWeatherOneline:
    def _runtime(self, **overrides):
        defaults = dict(
            live=False, icons="emoji", lang="en", oneline=True,
            celsius=False, metric=False, shading=True,
        )
        defaults.update(overrides)
        return WeatherRuntime(**defaults)

    def _sample_data(self):
        return {
            "current": {
                "temperature_2m": 58,
                "apparent_temperature": 55,
                "weather_code": 2,
                "wind_speed_10m": 8,
                "wind_gusts_10m": 12,
                "relative_humidity_2m": 32,
                "dew_point_2m": 40,
            },
        }

    def test_basic_output(self):
        rt = self._runtime()
        line = weather_oneline(self._sample_data(), "Portland, ME", rt)
        plain = _strip_ansi(line)
        assert "Portland" in plain
        assert "58" in plain
        assert "Partly cloudy" in plain

    def test_no_data(self):
        rt = self._runtime()
        line = weather_oneline(None, "Portland", rt)
        assert "No weather data" in line

    def test_metric_units(self):
        rt = self._runtime(celsius=True, metric=True)
        data = self._sample_data()
        data["current"]["temperature_2m"] = 14  # Celsius value
        data["current"]["wind_speed_10m"] = 12
        line = weather_oneline(data, "Berlin", rt)
        plain = _strip_ansi(line)
        assert "km/h" in plain
        assert "°C" in plain

    def test_a_temperature_just_below_zero_is_zero(self):
        rt = self._runtime(celsius=True, metric=True)
        data = self._sample_data()
        data["current"]["temperature_2m"] = -0.4
        plain = _strip_ansi(weather_oneline(data, "Montréal", rt))
        assert "0°C" in plain and "-0" not in plain

    def test_a_wind_that_rounds_to_nothing_is_left_off(self):
        rt = self._runtime()
        data = self._sample_data()
        data["current"]["wind_speed_10m"] = 0.4
        assert "Wind" not in _strip_ansi(weather_oneline(data, "Tokyo", rt))
        data["current"]["wind_speed_10m"] = 0.6
        assert "Wind 1mph" in _strip_ansi(weather_oneline(data, "Tokyo", rt))

    def test_imperial_units(self):
        rt = self._runtime(celsius=False, metric=False)
        line = weather_oneline(self._sample_data(), "Portland", rt)
        plain = _strip_ansi(line)
        assert "mph" in plain
        assert "°F" in plain

    def test_the_moisture_is_named_where_the_header_names_it(self):
        # a bare "💧32%" read as the chance of rain
        rt = self._runtime()
        data = self._sample_data()
        for humidity, dew, said in ((50, 40, None), (85, 50, "Humidity 85%"),
                                    (20, 10, "Humidity 20%"), (80, 65, "Dew pt 65°F")):
            data["current"].update(relative_humidity_2m=humidity, dew_point_2m=dew)
            plain = _strip_ansi(weather_oneline(data, "Portland", rt))
            assert "💧" not in plain and "%" not in plain.replace(said or "", "")
            assert plain.endswith(said) if said else plain.endswith("Wind 8mph")
        rt = self._runtime(lang="fr")
        data["current"].update(relative_humidity_2m=85, dew_point_2m=50)
        assert _strip_ansi(weather_oneline(data, "Paris", rt)).endswith("Humidité 85\u00a0%")

    def test_the_dew_point_is_not_colored_as_a_temperature(self, monkeypatch):
        monkeypatch.setattr("linecast.terminal.color._COLOR_MODE", "truecolor")
        data = self._sample_data()
        data["current"].update(relative_humidity_2m=80, dew_point_2m=65)
        assert "Dew pt 65°F" in weather_oneline(data, "Portland", self._runtime())

    def test_localized_description(self):
        rt = self._runtime(lang="fr")
        line = weather_oneline(self._sample_data(), "Paris", rt)
        plain = _strip_ansi(line)
        assert "Partiellement nuageux" in plain

    def test_no_location(self):
        rt = self._runtime()
        line = weather_oneline(self._sample_data(), "", rt)
        plain = _strip_ansi(line)
        # Should not crash and should still have temperature
        assert "58" in plain

    def test_short_location_name(self):
        """Only the first part of a comma-separated location is used."""
        rt = self._runtime()
        line = weather_oneline(self._sample_data(), "Portland, ME, US", rt)
        plain = _strip_ansi(line)
        assert "Portland" in plain
        assert "ME" not in plain


# ---------------------------------------------------------------------------
# Sunshine oneline
# ---------------------------------------------------------------------------

class TestSunshineOneline:
    def _runtime(self, **overrides):
        defaults = dict(live=False, icons="emoji", lang="en", oneline=True)
        defaults.update(overrides)
        return RuntimeConfig(**defaults)

    def test_basic_output(self):
        # Portland, ME in summer (doy=172 = ~June 21)
        rt = self._runtime()
        line = sunshine_oneline(43.66, -70.26, 172, rt)
        plain = _strip_ansi(line)
        # Should contain up/down arrows and time-like patterns
        assert "↑" in plain  # sunrise arrow
        assert "↓" in plain  # sunset arrow
        assert "h" in plain       # day length hours

    def test_contains_delta(self):
        rt = self._runtime()
        line = sunshine_oneline(43.66, -70.26, 172, rt)
        plain = _strip_ansi(line)
        # Delta should have + or - sign with m (minutes), or at the
        # solstice s (seconds)
        assert re.search(r"[+\u2212]\d+[ms]", plain)

    def test_24h_format(self):
        rt = self._runtime(lang="fr")
        line = sunshine_oneline(48.86, 2.35, 172, rt)
        plain = _strip_ansi(line)
        # 24h format should have HH:MM without a/p
        assert "a" not in plain.split("h")[0] or ":" in plain

    def test_a_polar_season_has_no_sunrise_or_sunset(self):
        rt = self._runtime()
        winter = _strip_ansi(sunshine_oneline(69.65, 18.96, 355, rt, tz_offset_h=1))
        summer = _strip_ansi(sunshine_oneline(69.65, 18.96, 172, rt, tz_offset_h=2))
        assert winter.startswith("↑— ↓— 0h00m polar night")
        assert summer.startswith("↑— ↓— 24h00m midnight sun")

    def test_a_change_under_a_minute_is_in_seconds(self):
        # On the equator the day changes by seconds all year: Singapore
        # in September loses 4s a day, not "0m 4s".
        line = _strip_ansi(sunshine_oneline(1.35, 103.82, 264,
                                            self._runtime(use_24h=True), tz_offset_h=8))
        assert " −4s " in line
        assert "0m" not in line

    def test_persian_writes_the_day_length_in_words(self):
        # As the change beside it is, and as the day view writes both:
        # a Persian reader does not read h and m as units.
        line = _strip_ansi(sunshine_oneline(35.69, 51.39, 300,
                                            self._runtime(lang="fa"), tz_offset_h=3.5))
        assert "ساعت" in line and "دقیقه" in line
        assert "h" not in line and "m " not in line

    def test_a_sunrise_the_evening_before_keeps_its_hour(self):
        # Vorkuta in mid-July: the Sun rises at 23:41 on the 16th, which
        # comes back as a negative hour on the 17th
        rt = self._runtime(use_24h=True)
        line = _strip_ansi(sunshine_oneline(67.5, 64.05, 198, rt, tz_offset_h=3))
        assert line.startswith("↑23:")


# ---------------------------------------------------------------------------
# Moon oneline
# ---------------------------------------------------------------------------

class TestMoonOneline:
    def _runtime(self, **overrides):
        defaults = dict(live=False, icons="emoji", lang="en", oneline=True)
        defaults.update(overrides)
        return RuntimeConfig(**defaults)

    def _now(self):
        # 2000-01-21 05:00 UTC is within a day of a known full moon
        # (new moon reference 2000-01-06 + half a synodic month).
        est = timezone(timedelta(hours=-5))
        return datetime(2000, 1, 21, 0, 0, tzinfo=est)

    def test_full_moon_phase_and_illumination(self):
        line = moon_oneline(self._now(), 43.66, -70.26, self._runtime())
        plain = _strip_ansi(line)
        assert "Full Moon" in plain
        pct = int(re.search(r"(\d+)%", plain).group(1))
        assert pct >= 98

    def test_events_are_upcoming_and_chronological(self):
        from linecast.moon.phase import upcoming_moon_events
        now = self._now()
        rise, sset = upcoming_moon_events(now, 43.66, -70.26)
        assert rise is not None and rise > now
        assert sset is not None and sset > now
        line = moon_oneline(now, 43.66, -70.26, self._runtime())
        plain = _strip_ansi(line)
        # Both arrows present, ordered by event time
        first, second = ("↑", "↓") if rise < sset else ("↓", "↑")
        assert plain.index(first) < plain.index(second)

    def test_localized_phase_name(self):
        line = moon_oneline(self._now(), 43.66, -70.26, self._runtime(lang="fr"))
        plain = _strip_ansi(line)
        assert "Pleine lune" in plain

    def test_a_calendar_date_ends_the_line(self):
        # 21 January 2000 is 14 Shevat 5760, the eve of Tu BiShvat;
        # the line a status bar already shows is kept, and the date
        # follows it.
        plain = _strip_ansi(moon_oneline(self._now(), 43.66, -70.26,
                                         self._runtime(), calendar="none"))
        with_cal = _strip_ansi(moon_oneline(self._now(), 43.66, -70.26,
                                            self._runtime(), calendar="hebrew"))
        assert " · " not in plain
        assert with_cal == f"{plain} · 14 Shevat 5760"

    def test_the_icelandic_week_ends_the_line(self):
        # 21 January 2000 was bóndadagur, the first day of Þorri, which
        # opens on the Friday of the 13th week of winter. The moon was
        # the aukatungl, new on 6 January, a day before the church's
        # tables had it.
        plain = _strip_ansi(moon_oneline(self._now(), 64.1, -21.9,
                                         self._runtime(), calendar="none"))
        with_cal = _strip_ansi(moon_oneline(self._now(), 64.1, -21.9,
                                            self._runtime(), calendar="icelandic"))
        assert with_cal == f"{plain} · Aukatungl · week 13 of winter"

    def test_a_calendar_that_names_nights_replaces_the_phase_name(self):
        plain = _strip_ansi(moon_oneline(self._now(), 19.7, -155.1,
                                         self._runtime(), calendar="hawaiian"))
        assert "Full Moon" not in plain
        assert " · anahulu " in plain

    def test_the_almanac_names_the_half_of_the_month(self):
        plain = _strip_ansi(moon_oneline(self._now(), 43.66, -70.26,
                                         self._runtime(), calendar="almanac"))
        # The test moment sits at the full moon, on the turn between halves.
        assert plain.endswith((" · light of the moon", " · dark of the moon"))


# ---------------------------------------------------------------------------
# Tides oneline
# ---------------------------------------------------------------------------

class TestTidesOneline:
    def _runtime(self, **overrides):
        defaults = dict(live=False, icons="emoji", lang="en", oneline=True, metric=False)
        defaults.update(overrides)
        return TidesRuntime(**defaults)

    def test_basic_output(self):
        rt = self._runtime()
        now = datetime(2026, 3, 27, 12, 0)
        hilo = [
            (datetime(2026, 3, 27, 8, 14), 9.2, "H"),
            (datetime(2026, 3, 27, 14, 47), 1.1, "L"),
            (datetime(2026, 3, 27, 20, 30), 8.5, "H"),
        ]
        line = tides_oneline("Casco Bay, ME", hilo, now, rt)
        plain = _strip_ansi(line)
        assert "Casco Bay" in plain
        assert "\u25b2" in plain or "High" in plain  # high tide marker
        assert "\u25bc" in plain or "Low" in plain    # low tide marker

    def test_no_hilo_data(self):
        rt = self._runtime()
        now = datetime(2026, 3, 27, 12, 0)
        line = tides_oneline("Portland, ME", [], now, rt)
        plain = _strip_ansi(line)
        assert "No tide data" in plain

    def test_metric_heights(self):
        rt = self._runtime(metric=True)
        now = datetime(2026, 3, 27, 12, 0)
        hilo = [
            (datetime(2026, 3, 27, 14, 0), 9.2, "H"),
            (datetime(2026, 3, 27, 20, 0), 1.1, "L"),
        ]
        line = tides_oneline("Station", hilo, now, rt)
        plain = _strip_ansi(line)
        # Metric uses meters, so 9.2ft * 0.3048 = ~2.8m
        assert "m" in plain
        # Height should be converted
        assert "2.8" in plain

    def test_upcoming_events_preferred(self):
        """When there are both past and future events, upcoming ones are shown."""
        rt = self._runtime()
        now = datetime(2026, 3, 27, 12, 0)
        hilo = [
            (datetime(2026, 3, 27, 6, 0), 8.0, "H"),   # past
            (datetime(2026, 3, 27, 13, 0), 1.5, "L"),   # upcoming
            (datetime(2026, 3, 27, 19, 0), 9.0, "H"),   # upcoming
        ]
        line = tides_oneline("Bay", hilo, now, rt)
        plain = _strip_ansi(line)
        # Should show the two upcoming events
        assert "1.5" in plain
        assert "9.0" in plain

    def test_short_station_name(self):
        rt = self._runtime()
        now = datetime(2026, 3, 27, 12, 0)
        hilo = [
            (datetime(2026, 3, 27, 14, 0), 5.0, "H"),
            (datetime(2026, 3, 27, 20, 0), 2.0, "L"),
        ]
        line = tides_oneline("Portland, ME", hilo, now, rt)
        plain = _strip_ansi(line)
        assert "Portland" in plain
        assert "ME" not in plain

    def test_high_and_low_are_named_in_the_display_language(self):
        now = datetime(2026, 3, 27, 12, 0)
        hilo = [
            (datetime(2026, 3, 27, 14, 0), 4.9, "H"),
            (datetime(2026, 3, 27, 20, 0), 0.7, "L"),
        ]
        de = tides_oneline("Cuxhaven", hilo, now, self._runtime(lang="de", metric=True))
        ja = tides_oneline("東京", hilo, now, self._runtime(lang="ja", metric=True))
        assert _strip_ansi(de) == "Cuxhaven ▲Hochwasser 14:00 1,5m ▼Niedrigwasser 20:00 0,2m"
        assert _strip_ansi(ja) == "東京 ▲満潮 14:00 1.5m ▼干潮 20:00 0.2m"

    def test_a_low_just_below_the_datum_is_not_negative_zero(self):
        now = datetime(2026, 9, 28, 12, 0)
        hilo = [
            (datetime(2026, 9, 28, 14, 32), -0.01, "L"),
            (datetime(2026, 9, 28, 20, 33), 2.95, "H"),
        ]
        line = _strip_ansi(tides_oneline("Pago Pago", hilo, now, self._runtime()))
        assert line == "Pago Pago ▼Low 14:32 0.0′ ▲High 20:33 3.0′"
        de = tides_oneline("Pago Pago", hilo, now, self._runtime(lang="de", metric=True))
        assert "Niedrigwasser 14:32 0,0m" in _strip_ansi(de)

    def test_no_tide_data_in_the_display_language(self):
        now = datetime(2026, 3, 27, 12, 0)
        de = tides_oneline("Cuxhaven", [], now, self._runtime(lang="de"))
        ja = tides_oneline("東京", [], now, self._runtime(lang="ja"))
        assert _strip_ansi(de) == "Cuxhaven Keine Gezeitendaten"
        assert _strip_ansi(ja) == "東京 潮汐データなし"


class TestSunshineOnelineMoon:
    def test_the_moon_is_read_at_the_moment_shown_as_an_instant(self, monkeypatch):
        # the phase is found from an instant; a naive local time handed to
        # moon_phase is read as UTC, hours off anywhere but Greenwich
        from linecast.sunshine import oneline
        seen = []
        monkeypatch.setattr("linecast.moon.phase.moon_phase", lambda dt, runtime=None, **kwargs:
                            (seen.append(dt), (0, "", "🌑"))[1])
        now = datetime(2026, 3, 5, 14, 30, tzinfo=timezone(timedelta(hours=-10)))
        oneline.sunshine_oneline(21.3, -157.8, 64, RuntimeConfig(
            live=False, icons="emoji", lang="en", oneline=True), tz_offset_h=-10, now=now)
        assert seen and seen[0].tzinfo is not None and seen[0] == now
