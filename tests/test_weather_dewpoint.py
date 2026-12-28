"""The dew point line on the hourly graph: the setting, and the drawing."""

import re
from datetime import datetime, timedelta

import pytest

from linecast import _config
from linecast._parsers import weather_parser
from linecast._runtime import WeatherRuntime, resolve_dewpoint, with_setting
from linecast.cli_i18n import CLI
from linecast.terminal.braille import BLANK
from linecast.terminal.color import fg
from linecast.weather.hourly import _merge_curves, render_hourly
from linecast.weather.style import WIND_RGB
from linecast.weather.view import _build_hover_tooltip


def _runtime(argv=(), environ=None):
    namespace = weather_parser().parse_args(["--print", *argv])
    return WeatherRuntime.from_sources(namespace, environ=environ or {})


class TestDewpointSetting:
    def test_off_by_default(self):
        assert _runtime().dewpoint is False
        assert resolve_dewpoint(None, {}) == ("off", "auto")

    def test_flag_turns_it_on(self):
        assert _runtime(["--dewpoint"]).dewpoint is True

    @pytest.mark.parametrize("value,on", [
        ("1", True), ("on", True), ("YES", True), ("true", True),
        ("0", False), ("off", False), ("no", False), ("false", False)])
    def test_the_variable_beats_the_saved_setting_either_way(self, value, on):
        _config.write_config({"dewpoint": "off" if on else "on"})
        assert _runtime(environ={"LINECAST_DEWPOINT": value}).dewpoint is on

    def test_a_variable_that_says_neither_is_passed_over(self):
        _config.write_config({"dewpoint": "on"})
        assert resolve_dewpoint(None, {"LINECAST_DEWPOINT": "maybe"}) == ("on", "config")

    def test_the_panel_beats_the_flag(self, monkeypatch):
        runtime = _runtime(["--dewpoint"])
        monkeypatch.setitem(_config.SESSION, "dewpoint", "off")
        assert with_setting(runtime, "dewpoint").dewpoint is False

    @pytest.mark.parametrize("argv,said", [
        (["on"], "Dew point line set to on"),
        (["auto"], "Dew point line set to auto (off by default)"),
        ([], "off  [auto]")])
    def test_the_command_speaks_in_words(self, argv, said, monkeypatch, capsys):
        from linecast.settings import dewpoint
        monkeypatch.delenv("LINECAST_DEWPOINT", raising=False)
        monkeypatch.setattr("sys.argv", ["linecast dewpoint", *argv])
        dewpoint.main()
        assert said in capsys.readouterr().out

    def test_the_help_is_translated(self):
        from linecast._i18n import LANGUAGE_CODES
        keys = [key for key in CLI["en"] if "dewpoint" in key]
        assert len(keys) == 8
        assert [(lang, key) for lang in LANGUAGE_CODES if lang != "en" for key in keys
                if CLI[lang][key] == CLI["en"][key]] == []


NOW = datetime(2026, 9, 1, 9)
HOURS = 96


def _draw(dews, dewpoint=True, offset_minutes=0):
    start = NOW.replace(hour=0)
    data = {"hourly": {
        "time": [(start + timedelta(hours=i)).isoformat(timespec="minutes")
                 for i in range(HOURS)],
        "temperature_2m": [70 + 10 * (i % 24 > 8) for i in range(HOURS)],
        "dew_point_2m": dews}}
    runtime = WeatherRuntime(live=False, icons="plain", lang="en", oneline=False,
                             metric=False, celsius=False, use_24h=True)
    out = render_hourly(data, 80, n_braille_rows=8, now=NOW, runtime=runtime,
                        offset_minutes=offset_minutes, dewpoint=dewpoint)
    out = out[0] if isinstance(out, tuple) else out
    return out if isinstance(out, str) else "\n".join(out)


def _scale(text):
    """The low end of the scale, as the axis has it."""
    plain = re.sub(r"\x1b\[[0-9;]*m", "", text)
    return [int(n) for n in re.findall(r"^\S?(-?\d+)°", plain, flags=re.M)][-1]


class TestDewpointLine:
    def test_the_temperature_is_drawn_over_the_dew_point(self):
        temp = [[("⠉", 70), (BLANK, 71), (BLANK, 72)]]
        dew = [[("⠤", 60), ("⠤", 61), (BLANK, 62)]]
        rows, mask = _merge_curves(temp, dew)
        assert [ch for ch, _ in rows[0]] == ["⠉", "⠤", BLANK]
        assert mask == [{1}]

    def test_the_line_is_drawn_only_when_asked_for(self, monkeypatch):
        monkeypatch.setattr("linecast.terminal.color._COLOR_MODE", "truecolor")
        dews = [50] * HOURS
        assert fg(*WIND_RGB) in _draw(dews)
        assert fg(*WIND_RGB) not in _draw(dews, dewpoint=False)

    def test_the_scale_reaches_the_forecasts_lowest_dew_point_and_holds_still(self):
        # the driest hour is on the last day, out of sight at first
        dews = [50] * (HOURS - 1) + [12]
        assert _scale(_draw(dews)) == _scale(_draw(dews, offset_minutes=2880)) == 12

    def test_a_forecast_with_no_dew_points_is_drawn_without_the_line(self):
        assert _draw([None] * HOURS) == _draw([None] * HOURS, dewpoint=False)
        assert _draw([]) == _draw([], dewpoint=False)


class TestDewpointInTheChip:
    # Lines 2 to 12 of the screen are the hourly section, the wind strip
    # on the fifth row of it
    STRIPS = {"gusts": range(5, 6)}

    def _chip(self, dew, humidity, dewpoint=True, row=5, plain=True):
        times = [(NOW + timedelta(hours=i)).isoformat(timespec="minutes") for i in range(HOURS)]
        data = {"hourly": {"time": times, "temperature_2m": [80] * HOURS,
                           "dew_point_2m": [dew] * HOURS,
                           "relative_humidity_2m": [humidity] * HOURS}}
        runtime = WeatherRuntime(live=False, icons="plain", lang="en", oneline=False,
                                 metric=False, celsius=False, use_24h=True, dewpoint=dewpoint)
        chip = _build_hover_tooltip(data, 30, row, 2, 12, 100, 40, runtime,
                                    strips=self.STRIPS, now=NOW)
        return re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", chip) if plain else chip

    def test_it_is_given_at_an_ordinary_hour_only_with_the_line_on(self):
        assert "Dew pt 45°" in self._chip(45, 50)
        assert "Dew pt" not in self._chip(45, 50, dewpoint=False)

    def test_notable_humidity_is_still_given(self):
        text = self._chip(23, 70)
        assert "Dew pt 23°" in text and "Humidity 70%" in text

    def test_a_muggy_hour_gives_it_once(self):
        assert self._chip(68, 80).count("Dew pt 68°") == 1

    def test_a_missing_reading_and_the_strips_go_without(self):
        assert "Dew pt" not in self._chip(None, 70)
        assert "Dew pt" not in self._chip(45, 50, row=8)

    @pytest.mark.parametrize("dew", [45, 68])
    def test_it_is_in_the_gray_of_the_line(self, dew, monkeypatch):
        monkeypatch.setattr("linecast.terminal.color._COLOR_MODE", "truecolor")
        assert f"Dew pt {fg(*WIND_RGB)}{dew}°" in self._chip(dew, 50, plain=False)

    def test_with_no_line_it_is_in_the_text_s_ink(self, monkeypatch):
        monkeypatch.setattr("linecast.terminal.color._COLOR_MODE", "truecolor")
        assert "Dew pt 68°" in self._chip(68, 50, dewpoint=False, plain=False)

    def test_the_gray_can_be_read_on_a_light_theme_s_chip(self, monkeypatch):
        from linecast.terminal import theme
        from linecast.weather import view
        monkeypatch.setattr("linecast.terminal.color._COLOR_MODE", "truecolor")
        monkeypatch.setattr(view, "WIND_RGB", (150, 150, 150))
        monkeypatch.setattr(view, "TOOLTIP_BG_RGB", (225, 225, 223))
        ink = tuple(map(int, re.search(r"38;2;(\d+);(\d+);(\d+)m", view._dew_ink()).groups()))
        assert theme.contrast_ratio(ink, view.TOOLTIP_BG_RGB) >= 4.5
