"""The day of the Moon, luna I to luna XXX, in the languages that count it.

The lunation these read is the one of the 2026 Paschal full moon: the
new moon came at 21:25 on 18 March in Portland, Maine (EDT), late in
the evening, the full moon at 22:15 on 1 April, 14.03 days later, and
the next new moon at 07:55 on 17 April, 29.44 days after the first.
"""

import re
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

import pytest

from linecast._runtime import RuntimeConfig
from linecast.moon.i18n import luna_day, to_roman

EDT = timezone(timedelta(hours=-4))
PORTLAND = (43.66, -70.26)


def _runtime(lang):
    return RuntimeConfig(live=False, icons="emoji", lang=lang, oneline=False)


def _strip(text):
    return re.sub(r"\x1b\[[^a-zA-Z]*[a-zA-Z]", "", text)


def _oneline(stamp, lang="la", calendar=None):
    from linecast.moon.oneline import moon_oneline
    now = datetime.strptime(stamp, "%Y-%m-%d %H:%M").replace(tzinfo=EDT)
    return _strip(moon_oneline(now, *PORTLAND, _runtime(lang), calendar=calendar))


class TestRomanNumerals:
    def test_the_days_of_a_lunation(self):
        assert [to_roman(n) for n in range(1, 31)] == [
            "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
            "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX",
            "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI", "XXVII", "XXVIII", "XXIX", "XXX"]

    def test_the_subtractive_forms_and_the_range(self):
        assert [to_roman(n) for n in (40, 49, 90, 99, 400, 1987, 2026, 3999)] == [
            "XL", "XLIX", "XC", "XCIX", "CD", "MCMLXXXVII", "MMXXVI", "MMMCMXCIX"]
        for n in (0, -1, 4000):
            with pytest.raises(ValueError):
                to_roman(n)


class TestTheCount:
    def test_the_first_day_begins_a_day_after_the_new_moon(self):
        # The day of the conjunction is the old Moon's last
        assert luna_day(0.0) == 30
        assert luna_day(0.99) == 30
        assert luna_day(1.0) == 1
        assert luna_day(16.3) == 16

    def test_the_last_days_of_a_lunation(self):
        assert luna_day(28.9) == 28
        assert luna_day(29.0) == 29
        assert luna_day(29.8) == 29
        # A search a hair long never runs past the twenty-ninth
        assert luna_day(30.2) == 29

    def test_an_evening_new_moon(self):
        # The new moon at 21:25 begins luna XXX, the old Moon's last
        # day, and luna I begins at 21:25 the next day, not at midnight.
        assert _oneline("2026-03-18 20:00").endswith("· luna XXIX")
        assert _oneline("2026-03-18 23:00").endswith("· luna XXX")
        assert _oneline("2026-03-19 21:00").endswith("· luna XXX")
        assert _oneline("2026-03-19 22:00").endswith("· luna I")

    def test_the_paschal_full_moon_is_luna_xiv(self):
        # 2 April 2026 in the Martyrology; the full moon is at 22:15 on
        # the 1st in Portland.
        full = _oneline("2026-04-01 22:15")
        assert "Luna plena" in full and full.endswith("· luna XIV")
        assert _oneline("2026-04-17 07:00").endswith("· luna XXIX")
        assert _oneline("2026-04-17 08:30").endswith("· luna XXX")


class TestWhereItShows:
    def test_only_a_language_that_counts_it(self):
        assert "luna" not in _oneline("2026-04-01 22:15", lang="en")
        assert "luna" not in _oneline("2026-04-01 22:15", lang="it")

    def test_a_calendar_s_date_has_the_line_s_end(self):
        line = _oneline("2026-04-01 22:15", calendar="hebrew")
        assert line.endswith("· 15 Nisan 5786") and "luna" not in line

    def _panel(self, stamp, calendar=None):
        from linecast.moon.view import render
        now = datetime.strptime(stamp, "%Y-%m-%d %H:%M").replace(tzinfo=EDT)
        with patch("linecast.moon.view.get_terminal_size", return_value=(100, 30)):
            return _strip(render(now, *PORTLAND, _runtime("la"), calendar_name=calendar))

    def test_the_panel_numbers_the_age_it_gives(self):
        assert "Luna XIV · dies 14.0 ex 29.4" in self._panel("2026-04-01 22:15")
        assert "Luna XIV · dies 14.0 ex 29.4" in self._panel("2026-04-01 22:15", "hebrew")

    def test_a_calendar_that_names_its_nights_says_which_night_instead(self):
        panel = self._panel("2026-04-01 22:15", "hawaiian")
        assert "Aetas Lunae 14.0 d" in panel and "Luna XIV" not in panel
