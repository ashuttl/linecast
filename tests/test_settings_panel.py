"""The settings panel (terminal.settings_panel): what it lists, what a
choice does to the view, and what is saved."""

import json
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from linecast import _config, _geocode, _runtime
from linecast._i18n import LANGUAGE_CODES, LocaleTable
from linecast._parsers import moon_parser, sunshine_parser, weather_parser
from linecast._runtime import RuntimeConfig, TidesRuntime, WeatherRuntime
from linecast.cli_i18n import DOCTOR
from linecast.maps.search import Result
from linecast.moon.live import MoonApp
from linecast.sky.live import SkyApp
from linecast.sunshine.live import SunshineApp
from linecast.terminal import settings_panel as sp
from linecast.terminal.settings_panel import SettingsPanel, choose
from linecast.weather import live as weather_live

ET = timezone(timedelta(hours=-4))
NOW = datetime(2026, 9, 1, 14, 30, tzinfo=ET)
HERE = (43.68, -70.32)


def runtime(lang="en", **kw):
    base = dict(live=True, icons="plain", lang=lang, oneline=False, metric=False,
                use_24h=False, week_start="sunday")
    return RuntimeConfig(**{**base, **kw})


def hours_for(lat, lng, tz, country):
    from linecast.astro.hours import hours_now, resolve_hours, system_of
    system, variant = system_of(resolve_hours(None, _runtime.current_runtime().lang)[0])
    return lambda now: (hours_now(system, now, lat, lng, tz, variant, country=country)[0]
                        if system else None)


def moon(rt):
    from linecast.astro.calendars.lunisolar import resolve_calendar
    return MoonApp(lambda: NOW, *HERE, rt, place="Westbrook", country="US",
                   calendar_name=resolve_calendar(None, rt.lang)[0])


def moon_month(rt):
    app = moon(rt)
    app.month = True
    return app


def sky(rt):
    from linecast.sky.catalogue import resolve_culture
    return SkyApp(lambda: NOW, *HERE, rt, location_label="Westbrook", place="Westbrook",
                  country="US", culture=resolve_culture(None, rt.lang)[0])


def sunshine(rt):
    return SunshineApp(lambda: NOW, *HERE, rt, tz=ET, hours_at=hours_for(*HERE, ET, "US"),
                       hours_for=hours_for, location_label="Westbrook", place="Westbrook",
                       country="US")


def sunshine_year(rt):
    app = sunshine(rt)
    app.year = True
    return app


@pytest.fixture(autouse=True)
def quiet(monkeypatch):
    """A terminal of one size, English, and a geocoder with no names."""
    for module in ("moon.view", "moon.live", "moon.calendar", "sky.view", "sky.live",
                   "sunshine.view", "sunshine.live", "sunshine.year"):
        monkeypatch.setattr(f"linecast.{module}.get_terminal_size", lambda: (100, 30))
    monkeypatch.setattr(_geocode, "reverse_geocode", lambda *a, **k: ("", "", {}))


def started(make, rt):
    _runtime.set_current(rt)
    return make(rt)


def plain(text):
    return re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", text)


def config():
    path = Path(os.environ["LINECAST_CONFIG_DIR"]) / "config.json"
    return json.loads(path.read_text()) if path.exists() else {}


def press(panel, *actions):
    for action in actions:
        assert panel.handle(action) is True


def pick(panel, name, choice):
    """Open *name* from the list and choose *choice*, by the keys."""
    if not panel.open:
        press(panel, "key:,")
    while panel.rows()[panel.sel] != name:
        press(panel, "back")
    press(panel, "key:enter")
    while panel.rows()[panel.sel] != choice:
        press(panel, "back")
    press(panel, "key:enter")


# ---------------------------------------------------------------------------
# A view that is switched is the view that would have been started
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("make", [moon, moon_month, sky, sunshine, sunshine_year])
@pytest.mark.parametrize("change", [
    ("language", "fa"), ("language", "fr"), ("language", "ja"), ("language", "zh-Hant"),
    ("language", "sw"), ("clock", "24"), ("week", "monday"), ("icons", "emoji"),
    ("digits", "latin"), ("dates", "solar-hijri"), ("calendar", "hebrew"),
    ("culture", "hawaiian"), ("hours", "roman")], ids=lambda c: "-".join(c))
def test_switching_draws_what_starting_with_it_draws(make, change):
    name, value = change
    before = "fa" if name == "digits" else "en"
    app = started(make, runtime(before))
    app.render()
    choose(app, name, value)
    switched = app.render()
    fields = {"language": {"lang": value}, "clock": {"use_24h": True},
              "week": {"week_start": value}, "icons": {"icons": value}}.get(name, {})
    fresh = started(make, runtime(**{"lang": before, **fields}))
    assert switched == fresh.render()


def test_what_follows_the_language_goes_back_with_it():
    app = started(moon, runtime())
    english = app.render()
    choose(app, "language", "ja")
    assert app.calendar_name == "japanese"
    choose(app, "language", "en")
    assert app.calendar_name is None and app.render() == english


@pytest.mark.parametrize("how", ["panel", "key", "saved", "flag"])
def test_a_calendar_the_reader_chose_outlasts_the_language(how, monkeypatch):
    if how == "saved":
        _config.write_config({"calendar": "hawaiian"})
    if how == "flag":
        monkeypatch.setattr(_runtime, "ARGS",
                            moon_parser().parse_args(["--calendar", "hawaiian"]))
    app = started(moon, runtime())
    if how == "panel":
        choose(app, "calendar", "hawaiian")
    if how == "key":
        app.intercept("key:c")
        while app.picker.value != "hawaiian":
            app.intercept("back")
        app.intercept("key:enter")
    choose(app, "language", "ja")
    assert app.calendar_name == "hawaiian"


def test_a_picker_that_was_escaped_chose_nothing():
    app = started(moon, runtime())
    app.intercept("key:c")
    app.intercept("back")
    app.intercept("escape")
    assert not _config.SESSION


@pytest.fixture
def geocoder(monkeypatch):
    """The geocoder's names by language, to be filled in, answering at
    once; and the languages it was asked in."""
    towns, asked = {}, []

    def geocode(lat, lng, lang=""):
        asked.append(lang)
        return towns.get(lang, ""), "US", {"town": "x"}
    monkeypatch.setattr(_geocode, "reverse_geocode", geocode)
    monkeypatch.setattr("linecast.terminal.live.threading.Thread",
                        lambda target, daemon: type("T", (), {"start": lambda _s: target()})())
    return towns, asked


def test_the_place_is_named_in_the_language(geocoder):
    towns, asked = geocoder
    towns.update(en="Westbrook, Maine", ja="ウェストブルック")
    app = started(sky, runtime())
    choose(app, "language", "ja")
    assert app.place == app.location_label == "ウェストブルック"
    assert app.locations.location_name == "ウェストブルック" and app.locations.lang == "ja"
    choose(app, "language", "en")               # the name it had, without asking
    assert app.place == "Westbrook" and asked == ["en", "ja"]


def test_a_place_the_geocoder_puts_in_another_town_keeps_its_name(geocoder):
    towns, asked = geocoder
    towns.update(en="Portland, Maine", fr="Portland, Maine", ja="ポートランド")
    app = started(sky, runtime())
    for lang in ("fr", "ja", "fr", "en"):
        choose(app, "language", lang)
        assert app.place == app.location_label == "Westbrook"
    assert asked == ["en", "en"]                # once for each new language


def test_a_place_is_not_renamed_while_the_geocoder_is_silent(geocoder):
    towns, _asked = geocoder
    towns.update(ja="ポートランド")
    app = started(sky, runtime())
    choose(app, "language", "ja")
    assert app.place == "Westbrook"
    towns.update(en="Westbrook, Maine", fr="Westbrook, Maine", ja="ウェストブルック")
    choose(app, "language", "fr")
    choose(app, "language", "ja")               # it answers now
    assert app.place == "ウェストブルック"


def test_a_place_with_no_name_takes_the_geocoders(geocoder):
    geocoder[0].update(fr="Portland, Maine")
    app = started(moon, runtime())
    app.place = ""
    choose(app, "language", "fr")
    assert app.place == "Portland, Maine"


# ---------------------------------------------------------------------------
# The panel
# ---------------------------------------------------------------------------
class TestPanel:
    def test_its_key_opens_and_closes_it_and_others_pass_while_it_is_closed(self):
        panel = started(moon, runtime()).settings_panel()
        for action in ("key:enter", "escape", "quit", "fwd", "key:l", None, ("mouse", 0, 1, 1, 0)):
            assert panel.handle(action) is False
        press(panel, "key:,")
        assert panel.open
        press(panel, "key:v")                    # no other key reaches the view
        assert panel.open
        press(panel, "key:,")
        assert not panel.open

    def test_escape_goes_back_a_step(self):
        panel = started(moon, runtime()).settings_panel()
        press(panel, "key:,", "back", "key:enter")
        assert panel.name == "clock"
        press(panel, "escape")
        assert panel.open and panel.name is None and panel.rows()[panel.sel] == "clock"
        press(panel, "escape")
        assert not panel.open and not _config.SESSION

    def test_the_languages_are_narrowed_by_typing(self):
        panel = started(moon, runtime()).settings_panel()
        press(panel, "key:,")
        assert not panel.typing()
        press(panel, "key:enter")
        assert panel.typing()
        for typed, first in (("fran", "fr"), ("japan", "ja"), ("日本", "ja"), ("cestina", "cs"),
                             ("pt-pt", "pt-PT"), ("q", None)):
            press(panel, "key:kill", *(f"char:{c}" for c in typed))
            if first:
                assert panel.rows()[0] == first, typed
        press(panel, "key:kill", *(f"char:{c}" for c in "xyzzy"))
        assert panel.rows() == []
        panel.render(100, 30)
        press(panel, "key:enter")                # nothing to choose
        assert panel.name == "language" and not _config.SESSION

    def test_every_language_and_variant_is_there(self):
        rows = sp.choices(started(moon, runtime()), "language")
        assert rows[0] is None and set(rows[1:]) == set(_config.SETTING["language"].choices)

    def test_the_language_can_be_found_by_a_reader_of_english(self):
        app = started(moon, runtime("ja"))
        assert sp.label("language", "ja") == "言語 · language"
        assert app.settings_rows() == [(",", "設定 · settings · 日本語")]
        assert started(moon, runtime()).settings_rows() == [(",", "settings · English")]

    def test_a_click_chooses_and_a_click_outside_closes(self):
        app = started(moon, runtime())
        panel = app.settings_panel()
        press(panel, "key:,")
        panel.render(100, 30)
        row = next(r for r, i in panel.hits.items() if panel.rows()[i] == "clock")
        press(panel, ("mouse", 0, 50, row, False))
        assert panel.name == "clock"
        panel.render(100, 30)
        row = next(r for r, i in panel.hits.items() if panel.rows()[i] == "24")
        press(panel, ("mouse", 0, 50, row, True), ("mouse", 0, 50, row, False))
        assert app.runtime.use_24h and panel.name is None
        press(panel, ("mouse", 65, 50, 5, False))
        assert panel.sel == 2
        press(panel, ("mouse", 0, 1, 1, False))
        assert not panel.open

    @pytest.mark.parametrize("size", [(100, 30), (60, 16), (40, 10), (24, 8), (16, 6)])
    @pytest.mark.parametrize("lang", ["en", "ta", "ja", "fa"])
    def test_it_fits_the_screen_and_shows_the_highlight(self, size, lang):
        from linecast.terminal.textwidth import visible_len
        cols, rows = size
        panel = started(sunshine, runtime(lang)).settings_panel()
        press(panel, "key:,")
        for name in [None, *sp.names(panel.app)]:
            if name:
                panel.name = name
            for sel in {0, len(panel.rows()) // 2, len(panel.rows()) - 1}:
                panel.sel = sel
                out = panel.render(cols, rows)
                assert sel in panel.hits.values()
                for at, text in re.findall(r"\x1b\[(\d+);\d+H([^\x00]*?)(?=\x1b\[\d+;\d+H|$)", out):
                    assert 1 <= int(at) <= rows and visible_len(text) <= cols

    def test_every_choice_is_described_in_words_the_tables_have(self):
        app = started(moon, runtime())
        app.settings = tuple(s.name for s in _config.SETTINGS if s.name != "location")
        for name in app.settings:
            for choice in sp.choices(app, name):
                about = sp.describe(name, choice, "en")
                assert "_help_" not in about, (name, choice)
                assert about or name in ("language", "culture")

    def test_the_words_are_in_every_language(self):
        table = LocaleTable("HELP")
        for lang in LANGUAGE_CODES:
            for key in ("settings", "save_settings", "unsaved", "saved", "settings_saved"):
                assert table[lang].get(key), (lang, key)

    def test_dates_and_digits_are_asked_where_they_are_a_question(self):
        assert not {"dates", "digits"} & set(sp.names(started(moon, runtime())))
        assert {"dates", "digits"} <= set(sp.names(started(moon, runtime("fa"))))


class TestSource:
    def test_each_source_is_named(self, monkeypatch):
        app = started(moon, runtime())
        assert sp.source(app, "clock") == "auto"
        _config.write_config({"clock": "24"})
        assert sp.source(app, "clock") == "saved"
        monkeypatch.setenv("LINECAST_CLOCK", "12")
        assert sp.source(app, "clock") == "LINECAST_CLOCK"
        monkeypatch.setattr(_runtime, "ARGS", moon_parser().parse_args(["--24h"]))
        assert sp.source(app, "clock") == "--24h"
        choose(app, "clock", "12")
        assert sp.source(app, "clock") == "not saved"

    def test_the_flags_are_named_as_typed(self, monkeypatch):
        monkeypatch.setattr(_runtime, "ARGS", weather_parser().parse_args(
            ["--metric", "--lang", "fr", "--wind-units", "kn", "--emoji"]))
        app = started(moon, runtime("fr"))
        assert [sp.source(app, n) for n in ("units", "language", "wind", "icons")] == [
            "--metric", "--lang", "--wind-units", "--emoji"]
        monkeypatch.setattr(_runtime, "ARGS", sunshine_parser().parse_args(["--hours", "roman"]))
        assert sp.source(app, "hours") == "--hours"

    def test_defaults_do_not_replace_the_running_commands_line(self):
        args = moon_parser().parse_args(["--24h"])
        RuntimeConfig.from_sources(args)
        RuntimeConfig.defaults()
        assert _runtime.ARGS is args


class TestSaving:
    def test_a_choice_is_the_sessions_until_it_is_saved(self):
        app = started(moon, runtime())
        panel = app.settings_panel()
        press(panel, "key:,")
        assert "save" not in panel.rows()
        pick(panel, "clock", "24")
        assert config() == {} and panel.rows()[-1] == "save"
        while panel.rows()[panel.sel] != "save":
            press(panel, "back")
        press(panel, "key:enter")
        assert config() == {"clock": "24"} and "save" not in panel.rows()
        assert "Saved as default." in plain(panel.render(100, 30))
        assert RuntimeConfig.defaults().use_24h

    @pytest.mark.parametrize("rows", [30, 10, 8])
    def test_the_command_to_save_is_set_apart_and_can_be_clicked(self, rows):
        app = started(moon, runtime())
        panel = app.settings_panel()
        pick(panel, "clock", "24")
        while panel.rows()[panel.sel] != "save":
            press(panel, "back")
        out = panel.render(100, rows)
        drawn = [plain(line) for line in re.split(r"(?=\x1b\[\d+;\d+H)", out)]
        at = next(i for i, line in enumerate(drawn) if "Save changes" in line)
        assert "├" in drawn[at - 1] and "★" not in out and "*" not in plain(out)
        assert "\x1b[7m" in re.split(r"(?=\x1b\[\d+;\d+H)", out)[at]
        row = next(r for r, i in panel.hits.items() if panel.rows()[i] == "save")
        assert re.search(rf"\x1b\[{row};\d+H[^\n]*?Save changes", out)
        press(panel, ("mouse", 0, 50, row, False))
        assert config() == {"clock": "24"}

    def test_auto_clears_a_saved_one_and_leaves_the_rest(self):
        _config.write_config({"language": "fr", "tidecheck_key": "k", "units": "metric"})
        app = started(moon, runtime("fr"))
        choose(app, "language", None)
        assert app.runtime.lang == "en"
        sp.save(app)
        assert config() == {"tidecheck_key": "k", "units": "metric"}

    def test_auto_goes_past_the_variable_and_the_flag(self, monkeypatch):
        monkeypatch.setenv("LINECAST_LANG", "de")
        monkeypatch.setenv("LANG", "fr_FR.UTF-8")
        app = started(moon, runtime("de"))
        choose(app, "language", None)
        assert app.runtime.lang == "fr"

    def test_a_variable_that_will_win_next_time_is_said(self, monkeypatch):
        monkeypatch.setenv("LINECAST_LANG", "de")
        app = started(moon, runtime("de"))
        choose(app, "language", "en")
        assert "LINECAST_LANG" in sp.save(app)
        assert config() == {"language": "en"}

    def test_a_config_that_cannot_be_written_is_said_and_can_be_tried_again(self, monkeypatch):
        app = started(moon, runtime())
        choose(app, "clock", "24")

        def refuse(_data):
            raise PermissionError(13, "Permission denied")
        monkeypatch.setattr(_config, "write_config", refuse)
        panel = SettingsPanel(app)
        press(panel, "key:,")
        assert "Permission denied" in sp.save(app)
        assert panel.rows()[-1] == "save"


# ---------------------------------------------------------------------------
# Weather: the units are the forecast's own
# ---------------------------------------------------------------------------
class TestWeather:
    @pytest.fixture
    def app(self, monkeypatch):
        rt = WeatherRuntime(live=True, icons="plain", lang="en", oneline=False, metric=False,
                            celsius=False, use_24h=False)
        monkeypatch.setattr(weather_live.WeatherApp, "_start_climate", lambda self, delay=0: None)
        app = weather_live.WeatherApp({"v": "°F"}, [], None, *HERE, rt,
                                      location_name="Westbrook", country="US")
        self.gathered = []

        def gather(lat, lng, country, runtime, geo_label="", stale=None):
            self.gathered.append((lat, runtime))
            return self.answer(runtime)
        self.answer = lambda rt: {"data": {"v": "°C" if rt.celsius else "°F"}, "name": geo_name,
                                  "country_code": "US", "alerts": [], "historical": None}
        geo_name = "Elsewhere"
        monkeypatch.setattr(weather_live, "gather", gather)
        monkeypatch.setattr(app, "_refresh", lambda *a: None)
        yield app
        app.stop()

    def finish(self, app):
        app._location_worker.join(5)
        app._finish_location()

    def test_the_units_change_when_their_forecast_is_here(self, app):
        choose(app, "units", "metric")
        assert not app.runtime.metric and app.data == {"v": "°F"}
        self.finish(app)
        assert app.runtime.metric and app.runtime.celsius and app.data == {"v": "°C"}
        assert app.location_name == "Westbrook"          # the place has not changed
        assert app.locations.recent.places == []         # and nobody went anywhere

    def test_a_forecast_that_does_not_come_leaves_the_units_as_they_were(self, app):
        self.answer = lambda rt: {"data": None}
        choose(app, "clock", "24")
        choose(app, "units", "metric")
        self.finish(app)
        assert not app.runtime.metric and app.runtime.use_24h
        assert _config.SESSION == {"clock": "24"} and app._flash is not None

    def test_the_clock_needs_no_forecast(self, app):
        choose(app, "clock", "24")
        assert app.runtime.use_24h and not self.gathered

    def test_a_language_that_gives_wind_another_way_waits_for_it(self, app):
        choose(app, "units", "metric")
        self.finish(app)
        choose(app, "language", "ja")                    # m/s, not km/h
        assert app.runtime.lang == "en"
        self.finish(app)
        assert app.runtime.lang == app.locations.lang == "ja" and app.runtime.wind_unit == "m/s"

    def test_two_changes_in_a_row_are_both_kept(self, app):
        choose(app, "units", "metric")
        choose(app, "clock", "24")
        self.finish(app)
        assert app.runtime.metric and app.runtime.use_24h

    def test_units_chosen_while_a_place_loads_arrive_with_the_place(self, app):
        app._choose_location(Result("Paris", "", 48.85, 2.35, "city"))
        choose(app, "units", "metric")
        self.finish(app)
        assert (app.lat, app.data, app.location_name) == (48.85, {"v": "°C"}, "Elsewhere")
        assert app.runtime.metric and self.gathered[-1][0] == 48.85

    def test_a_place_chosen_while_the_units_load_brings_them_too(self, app):
        choose(app, "units", "metric")
        app._choose_location(Result("Paris", "", 48.85, 2.35, "city"))
        self.finish(app)
        assert app.lat == 48.85 and app.data == {"v": "°C"} and app.runtime.metric

    def test_the_dew_point_line_is_turned_on_and_off_in_the_panel(self, app):
        panel = SettingsPanel(app)
        pick(panel, "dewpoint", "on")
        assert app.runtime.dewpoint and sp.value(app, "dewpoint") == "on"
        pick(panel, "dewpoint", "off")
        assert not app.runtime.dewpoint and not self.gathered

    def test_every_setting_has_a_value_and_words(self, app):
        for name in app.settings:
            assert sp.value(app, name)
            assert name in DOCTOR["en"]
            for choice in sp.choices(app, name):
                assert not sp.describe(name, choice, "en").startswith(f"{name}_help_")


def test_the_runtime_takes_each_setting(monkeypatch):
    rt = TidesRuntime(live=True, icons="plain", lang="en", oneline=False)
    monkeypatch.setenv("LINECAST_UNITS", "metric")
    for name, value, field, want in (
            ("units", "imperial", "metric", False), ("wind", "kn", "wind_unit", "kn"),
            ("clock", "12", "use_24h", False), ("week", "saturday", "week_start", "saturday"),
            ("icons", "nerd", "icons", "nerd"), ("language", "fr", "lang", "fr")):
        _config.SESSION[name] = value
        rt = _runtime.with_setting(rt, name)
        assert getattr(rt, field) == want
    assert isinstance(rt, TidesRuntime)


# ---------------------------------------------------------------------------
# The loop
# ---------------------------------------------------------------------------
class TestLoop:
    """The panel under the live loop, by the bytes a terminal sends."""

    @pytest.fixture
    def loop(self, monkeypatch):
        from types import SimpleNamespace

        from linecast.terminal import live, term
        app = started(moon, runtime())
        read, write = os.pipe()
        loop = live._LiveLoop(
            app.render, interval=60, mouse=True, scroll_step=15, clamp_offset=None,
            auto_play=False, play_interval=1, play_gate=None, help_panel=app.help_panel(),
            settings_panel=app.settings_panel(), on_open=None,
            **{name: app.hooks().get(name) for name in (
                "on_action", "on_drag", "on_click", "on_wheel", "intercept", "text_mode")})
        loop.term = SimpleNamespace(fd=read, drain=lambda: None)
        loop.app = app

        def type_(text):
            for ch in text:
                os.write(write, ch.encode())
                verdict = loop._on_input()
            return verdict
        loop.type = type_
        yield loop
        term._pending.clear()
        os.close(read)
        os.close(write)

    def test_letters_narrow_the_languages_and_do_not_reach_the_view(self, loop):
        assert loop.type(",\rvq") == "repaint"
        assert loop.settings_panel.query == "vq" and not loop.app.month
        assert loop.type("\x7f\x7fit\r") == "repaint"
        assert loop.app.runtime.lang == "it" and not loop.settings_panel.typing()

    def test_help_hands_over_to_the_settings(self, loop):
        loop.type("?")
        assert loop.panels[0].open
        loop.type(",")
        assert loop.settings_panel.open and not loop.panels[0].open
        loop.type("q")                       # closes the panel, not the view
        assert not loop.settings_panel.open and loop.type("q") == "quit"

    def test_help_is_in_the_language_just_chosen(self, loop):
        loop.type(",\rfran\rq?")
        assert loop.panels[0].lang == "fr"
        assert "réglages · settings · Français" in plain(loop.panels[0].render(100, 30))

    def test_a_comma_typed_in_a_search_is_a_comma(self, loop):
        loop.type("/a,")
        assert loop.app.locations.search.query == "a," and not loop.settings_panel.open


def test_the_comma_is_reached_from_every_layout():
    from linecast.terminal.keylayouts import LAYOUTS, _KEYS, _SHIFTED, table
    for name, (low, high) in LAYOUTS.items():
        assert len(low) == len(_KEYS) and len(high) == len(_SHIFTED), name
        key = low[_KEYS.index(",")]
        assert key == "," or table((name,)).get(key) == ",", name


def test_every_view_has_its_settings_and_no_other_name():
    from linecast.maps.live import MapApp
    from linecast.radar.live import RadarApp
    from linecast.tides.live import TidesApp
    for app in (weather_live.WeatherApp, TidesApp, RadarApp, MapApp, MoonApp, SkyApp, SunshineApp):
        assert app.settings[0] == "language"
        assert set(app.settings) <= set(_config.SETTING)
