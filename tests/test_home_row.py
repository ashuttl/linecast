"""The home-row keys: h, j, k and l for the arrows or to pan, ctrl-D and
ctrl-U for a longer step, g and G for the ends, and Tab in a list."""

import os
import types

import pytest

import test_help
import test_place_menu
import test_radar_live
import test_tides_live
from linecast.maps.ui import RouteState, SearchState
from linecast.radar.live import RadarApp
from linecast.sky.live import SkyApp
from linecast.maps.live import MapApp
from linecast.terminal import bidi as _bidi
from linecast.terminal import help as _help
from linecast.terminal.keys import HALF_PAGE, home_row, in_time, list_row, read_key
from linecast.terminal.live import DAY
from linecast.terminal.picker import Picker

lookups = test_place_menu.lookups          # the views' terminal, and no network
radar = test_radar_live.app
moon, sky, sunshine = test_place_menu.moon, test_place_menu.sky, test_place_menu.sunshine


def decode(data, text=False):
    r, w = os.pipe()
    try:
        os.write(w, data)
        return read_key(r, text=text)
    finally:
        os.close(r)
        os.close(w)


class TestDecoding:
    @pytest.mark.parametrize("data, action", [
        (b"h", "key:h"), (b"j", "key:j"), (b"k", "key:k"), (b"l", "key:l"),
        (b"H", "key:h"), (b"J", None),      # J would cost Persian its q
        (b"g", "first"), (b"G", "last"),
        (b"\033[H", "first"), (b"\033[F", "last"), (b"\033OH", "first"), (b"\033OF", "last"),
        (b"\033[1~", "first"), (b"\033[4~", "last"),
        (b"\033[5~", "far_fwd"), (b"\033[6~", "far_back"),
        (b"\x04", "far_back"), (b"\x15", "far_fwd"),
        (b"\t", "next"), (b"\033[Z", "prev"),
    ])
    def test_outside_a_text_field(self, data, action):
        assert decode(data) == action

    @pytest.mark.parametrize("data, action", [
        (b"h", "char:h"), (b"G", "char:G"), (b"\x15", "key:kill"), (b"\x04", None),
        (b"\t", "next"), (b"\033[Z", "prev"),
    ])
    def test_in_a_text_field_only_tab_moves(self, data, action):
        assert decode(data, text=True) == action

    def test_the_four_are_the_arrows(self):
        for key, arrow in zip("hjkl", (b"\033[D", b"\033[B", b"\033[A", b"\033[C")):
            assert home_row("key:" + key) == decode(arrow)

    def test_h_and_l_turn_round_with_the_arrows(self, monkeypatch):
        monkeypatch.setattr(_bidi, "mirrored", lambda: True)
        assert [in_time(home_row("key:" + key)) for key in "hjkl"] == ["fwd", "back", "fwd", "back"]


class TestLists:
    @pytest.mark.parametrize("action, row", [
        ("key:j", 6), ("down", 6), ("back", 6), ("next", 6),
        ("key:k", 4), ("up", 4), ("fwd", 4), ("prev", 4),
        ("first", 0), ("last", 19), ("far_back", 5 + HALF_PAGE), ("far_fwd", 0),
        ("left", None), ("right", None), ("key:enter", None), (None, None),
    ])
    def test_the_row_a_key_moves_to(self, action, row):
        assert list_row(action, 5, 20) == row

    def test_a_step_goes_round_and_half_a_page_does_not(self):
        assert list_row("next", 19, 20) == 0 and list_row("prev", 0, 20) == 19
        assert list_row("far_back", 18, 20) == 19

    def test_an_empty_list_stays_on_its_first_row(self):
        assert {list_row(a, 0, 0) for a in ("next", "prev", "last", "far_back")} == {0}

    def test_a_picker(self):
        picker = Picker("c", lambda: [(n, str(n)) for n in range(20)])
        picker.start(3)
        for action, value in (("key:j", 4), ("last", 19), ("first", 0), ("next", 1)):
            assert picker.handle(action, None) and picker.value == value

    def test_the_radar_themes(self, radar):
        radar.intercept("key:c")
        start = radar.picker.sel
        radar.intercept("key:j")
        assert radar.picker.sel == start + 1
        radar.intercept("last")
        assert radar.picker.sel == len(test_radar_live.THEMES) - 1

    @pytest.mark.parametrize("make", [moon, sky, sunshine])
    def test_the_location_menu(self, make):
        app = make()
        app.on_action("p")
        rows = len(app.locations.items())
        app.intercept("last")
        assert app.locations.sel == rows - 1
        app.intercept("next")
        assert app.locations.sel == 0
        app.intercept("key:p")
        assert not app.menu_open

    def test_search_results_take_tab(self):
        search = SearchState(refresh=lambda: None)
        search.start()
        search.results = ["a", "b", "c"]
        search.handle("next", 0, 0, 7)
        assert search.sel == 1
        search.handle("prev", 0, 0, 7)
        assert search.sel == 0

    def test_the_directions(self):
        routes = RouteState(refresh=lambda: None)
        steps = [object() for _ in range(20)]
        routes.route = types.SimpleNamespace(steps=steps)
        assert routes.step_key("key:j") is steps[0]
        assert routes.step_key("key:j") is steps[1]
        assert routes.step_key("last") is steps[-1]
        assert routes.step_key("next") is steps[-1]    # arriving is not departing
        assert routes.step_key("first") is steps[0]
        assert routes.step_key("key:l") is None        # not the map's either
        assert routes.step_key("key:w") is False       # still the map's

    def test_the_help_pages(self):
        panel = _help.HelpPanel("sky")
        panel.handle("key:?")
        panel.render(40, 8)
        assert panel.pages > 2
        for action, page in (
                ("key:l", 1), ("key:j", 2), ("up", 1), ("left", 0),
                ("last", panel.pages - 1), ("first", 0)):
            assert panel.handle(action) and panel.page == page


class TestTimelines:
    """In a view of time the four reach the view as the arrows."""

    def offsets(self, monkeypatch, actions, **hooks):
        frames, _, _ = test_help.run_loop(monkeypatch, [*actions, "quit"], **hooks)
        return [frame["offset_minutes"] for frame in frames]

    def test_hjkl_scrub(self, monkeypatch):
        assert self.offsets(monkeypatch, ["key:l", "key:k", "key:h", "key:j"]) == [
            0, 15, 30, 15, 0]

    def test_a_day_at_a_time(self, monkeypatch):
        assert self.offsets(monkeypatch, ["far_fwd", "far_back"]) == [0, DAY, 0]

    def test_the_ends_of_a_view_that_has_them(self, monkeypatch):
        def clamp(minutes):
            return max(-120, min(6000, minutes))
        assert self.offsets(monkeypatch, ["last", "first", "far_back"], clamp_offset=clamp) == [
            0, 6000, -120, -120]

    def test_a_view_with_no_ends_stays(self, monkeypatch):
        assert set(self.offsets(monkeypatch, ["last", "first"])) == {0}

    def test_a_view_that_pans_gets_the_keys(self, monkeypatch):
        seen = []
        offsets = self.offsets(monkeypatch, ["key:h", "key:l"], pans=True,
                               on_action=lambda key: seen.append(key) or True)
        assert seen == ["h", "l"] and set(offsets) == {0}

    def test_the_moon(self):
        app = moon()
        app.intercept("far_fwd")
        assert app.minutes == DAY
        app.month = True
        app.intercept("far_back")
        assert (app.minutes, app.months) == (DAY, -12)

    def test_the_sun(self):
        app = sunshine()
        app.intercept("far_back")
        app.year = True
        assert app.intercept("far_back") and app.minutes == -DAY

    def test_the_sky(self):
        app = sky()
        app.intercept("far_fwd")
        assert app.minutes == DAY

    @pytest.mark.parametrize("view, months", [("month", 12), ("makeup", 12), ("year", 0)])
    def test_the_tides(self, view, months):
        app, _provider = test_tides_live._tidal_app(view)
        # what the view does not use must not move the day behind it
        assert app.intercept("far_fwd") and app.intercept("last")
        assert (app.months, app.years) == (months, 0)

    def test_the_day_of_tides_leaves_them_to_the_loop(self):
        app, _provider = test_tides_live._tidal_app("day")
        assert not app.intercept("far_fwd")


class TestPanning:
    def test_the_views_that_pan(self):
        assert MapApp.pans and RadarApp.pans and SkyApp.pans

    @pytest.mark.parametrize("home, wasd", ["ha", "js", "kw", "ld"])
    def test_the_radar(self, radar, home, wasd):
        start = radar.lat, radar.lon
        radar.on_action(home)
        moved = radar.lat, radar.lon
        radar.lat, radar.lon = start
        radar.on_action(wasd)
        assert moved == (radar.lat, radar.lon) != start

    @pytest.mark.parametrize("home, wasd", ["ha", "js", "kw", "ld"])
    def test_the_sky(self, monkeypatch, home, wasd):
        pans = []
        app = sky()
        monkeypatch.setattr(app.camera, "pan", lambda *way: pans.append(way))
        app.on_action(home)
        app.on_action(wasd)
        assert pans[0] == pans[1]

    def test_the_arrows_pan_a_map_and_step_time_in_the_sky(self, monkeypatch):
        import test_maps_live
        app = test_maps_live.make()
        pans = []
        monkeypatch.setattr(app.camera, "pan_by", lambda *way: pans.append(way))
        monkeypatch.setattr(app._ticker, "start", lambda: None)
        for action in ("left", "down", "up", "right"):
            assert app.intercept(action)
        for key in "aswd":
            app.on_action(key)
        assert pans[:4] == pans[4:] and len(set(pans)) == 4
        above = sky()
        assert not above.intercept("up")      # the loop asks again, in time
        assert above.intercept("fwd") and above.minutes == above.scroll_step


class TestSpace:
    """Space plays what plays, and elsewhere returns to now as n does."""

    def test_a_view_of_time(self, monkeypatch):
        offsets = TestTimelines().offsets(monkeypatch, ["up", "space", "up", "reset"])
        assert offsets == [0, 15, 0, 15, 0]

    def test_an_animation(self, monkeypatch):
        frames, _, _ = test_help.run_loop(
            monkeypatch, ["space", "space", "up", "reset", "quit"], auto_play=True)
        assert [f["playing"] for f in frames] == [True, False, True, False, False]
        assert frames[3]["play_frame"] != 0 and frames[4]["play_frame"] == 0

    def test_the_map_does_not_fly_home(self):
        import test_maps_live
        app = test_maps_live.make()
        assert app.intercept("space") and not app.camera.flying()

    def test_the_sky(self, monkeypatch):
        app = sky()
        monkeypatch.setattr(app._ticker, "start", lambda: None)
        assert app.intercept("space") and app.speed
        app.intercept("reset")
        assert app.speed is None


def test_a_key_means_one_thing_in_every_view():
    """The panels' letters: one description each, but for the few whose
    views word the same thing their own way."""
    from linecast.maps.ui import HELP_KEYS
    said = {}
    for rows in (*_help.CONTROLS.values(), [e for e in HELP_KEYS if e]):
        for mark, word in rows:
            for key in mark.split(" / "):
                if len(key) == 1 and key.isalpha():
                    said.setdefault(key, set()).add(word)
    assert not [key for key in said if key.isupper()]    # none needs shift
    assert said["t"] == {"hide_text"}
    assert said["c"] == {"bar_colors", "calendars", "cultures", "theme"}
    assert said["f"] == {"figures", "help_labels"}
    assert said["n"] == {"now", "help_reset"}
