"""RadarApp and the theme picker: the live radar's keys and state, with
no terminal and no network behind them."""

import pytest

from linecast import _location
from linecast.radar import frames as rf
from linecast.radar import live as _radar_live
from linecast.radar.live import RadarApp
from linecast.radar.ui import ThemePicker

# a test's rf.use() lasts for that test
pytestmark = pytest.mark.usefixtures("keep_radar_source")


class FakeSource:
    """Enough of a RadarSource for the keys: a theme, a palette list, and
    the kind get_source would know it by."""

    def __init__(self, themes=None, theme=None, kind="lwxr"):
        self.themes = themes
        self.theme = theme
        self.kind = kind
        self.swapped = []

    def with_theme(self, theme):
        self.swapped.append(theme)
        return FakeSource(self.themes, theme, self.kind)


THEMES = {"Classic": "classic", "Rainbow": "rainbow", "Mono": "mono"}


@pytest.fixture
def app(monkeypatch):
    monkeypatch.setattr(_radar_live, "get_terminal_size", lambda: (80, 26))
    monkeypatch.setattr(_radar_live, "_sat_timeline", lambda: [])
    rf.use(FakeSource(THEMES, "classic"))
    monkeypatch.setattr(rf, "_buffering", False)
    return RadarApp(None, 43.7, -70.3, "Westbrook", 10.0, frozenset(),
                    "radar", "classic")


class TestActions:
    @pytest.mark.parametrize('key,dlat,dlon', [
        ('w', 1, 0), ('a', 0, -1), ('s', -1, 0), ('d', 0, 1),
    ])
    def test_wasd_pans_without_toggling_layers(self, app, key, dlat, dlon):
        import math
        lat, lon = app.home
        assert app.intercept('key:' + key) is False
        assert app.on_action(key)
        # a tenth of the window, on the sphere: the plane measures the
        # sine of an arc, and a step east follows a great circle, so
        # the centre lands within a hair of the flat grid's answer
        assert app.lat == pytest.approx(lat + dlat * app.zoom * 0.1, abs=0.05)
        span = app.zoom * (80 / (24 * 2)) / math.cos(math.radians(lat))
        assert app.lon == pytest.approx(lon + dlon * span * 0.1, abs=0.02)
        assert app.home == (lat, lon) and app.pan_preview == (0, 0)
        assert app.moving is False
        assert app.layers == set() and app.layer == 'radar'

    def test_c_and_shift_w_toggle_the_condition_layers(self, app):
        assert app.on_action('c') is True
        assert app.layers == {"temp"}
        assert app.on_action('W') is True
        assert app.layers == {"temp", "wind"}
        assert app.on_action('c') is True
        assert app.layers == {"wind"}

    def test_shift_a_toggles_the_warning_outlines(self, app, monkeypatch):
        seen = []
        monkeypatch.setattr(_radar_live, "render_radar",
                            lambda *a, **k: seen.append(k["alerts"]) or ("f", False))
        app.render()
        assert app.on_action('A') is True
        app.render()
        assert app.on_action('A') is True
        app.render()
        assert seen == [True, False, True]
        assert app.layers == set()

    def test_shift_s_cycles_the_layer_only_with_a_satellite_timeline(
            self, app, monkeypatch):
        assert app.on_action('S') is False
        assert app.layer == "radar"
        monkeypatch.setattr(_radar_live, "_sat_timeline", lambda: ["hourly"])
        assert app.on_action('S') is True
        assert app.layer == "sat"
        assert app.on_action('S') is True
        assert app.layer == "radar"

    def test_zoom_keys_clamp_and_stop_repainting_at_the_limit(self, app):
        assert app.on_action('-') is True
        assert app.zoom == 15.0
        while app.on_action('-'):
            pass
        assert app.zoom == _radar_live.MAX_ZOOM
        assert app.on_action('-') is False
        while app.on_action('+'):
            pass
        assert app.zoom == 1.0
        assert app.on_action('+') is False

    def test_other_keys_pass_through(self, app):
        assert app.on_action('x') is False


class TestThemePicker:
    def test_t_opens_only_when_the_source_has_themes(self, app, monkeypatch):
        rf.use(FakeSource(None))
        assert app.intercept('key:t') is False
        assert not app.picker.is_open
        rf.use(FakeSource(THEMES, "rainbow"))
        assert app.intercept('key:t') is True
        assert app.picker.is_open and app.picker.sel == 1

    def test_the_highlight_wraps_both_ways(self, app):
        app.intercept('key:t')
        assert app.picker.sel == 0
        assert app.intercept('fwd') is True
        assert app.picker.sel == 2
        assert app.intercept('back') is True
        assert app.picker.sel == 0
        app.intercept('back')
        app.intercept('back')
        app.intercept('back')
        assert app.picker.sel == 0

    def test_enter_applies_a_different_theme_and_closes(self, app):
        old = rf.source()
        app.intercept('key:t')
        app.intercept('back')
        assert app.intercept('key:enter') is True
        assert not app.picker.is_open
        assert old.swapped == ["rainbow"]
        assert rf.source().theme == "rainbow"
        assert app.theme == "rainbow"

    def test_enter_on_the_current_theme_fetches_nothing(self, app):
        old = rf.source()
        app.intercept('key:t')
        assert app.intercept('key:enter') is True
        assert not app.picker.is_open
        assert old.swapped == []
        assert rf.source() is old
        assert app.theme == "classic"

    @pytest.mark.parametrize("action", ['escape', 'key:t', 'quit'])
    def test_escape_t_and_quit_close_it(self, app, action):
        app.intercept('key:t')
        assert app.intercept(action) is True
        assert not app.picker.is_open

    def test_every_key_is_consumed_while_open(self, app):
        app.intercept('key:t')
        assert app.intercept('key:c') is True
        assert app.intercept('space') is True
        assert app.picker.is_open

    def test_the_wheel_moves_the_open_menu_not_the_frames(self, app):
        # closed, the loop's own wheel handling steps the frames
        assert app.on_wheel(1, 10, 10) is NotImplemented
        app.intercept('key:t')
        assert app.on_wheel(-1, 10, 10) is True
        assert app.picker.sel == 1
        assert app.on_wheel(1, 10, 10) is True
        assert app.on_wheel(1, 10, 10) is True
        assert app.picker.sel == 2
        assert 'on_wheel' in app.hooks()

    def test_a_source_that_lost_its_themes_closes_it(self, app, monkeypatch):
        app.intercept('key:t')
        rf.use(FakeSource(None))
        assert app.intercept('fwd') is True
        assert not app.picker.is_open

    def test_the_picker_alone_reports_a_choice_once(self):
        picker = ThemePicker()
        assert picker.handle('fwd', THEMES, "classic") is False
        picker.handle('key:t', THEMES, "mono")
        assert picker.sel == 2
        picker.handle('fwd', THEMES, "mono")
        picker.handle('key:enter', THEMES, "mono")
        assert picker.take_chosen() == "rainbow"
        assert picker.take_chosen() is None


class TestDrag:
    def test_a_drag_moves_the_centre_with_every_motion(self, app):
        lat0, lon0 = app.lat, app.lon
        assert app.on_drag(3, 1, False) is True
        assert app.moving and app.pan_preview == (0, 0)
        assert app.lat > lat0 and app.lon < lon0
        at = (app.lat, app.lon)
        assert app.on_drag(3, 1, False) is False  # the hand has not moved
        # each motion is measured from the press, not from the last one
        assert app.on_drag(6, 2, False) is True
        assert app.on_drag(3, 1, False) is True
        assert (app.lat, app.lon) == at
        assert app.on_drag(0, 0, True) is True    # back where it began
        assert not app.moving and (app.lat, app.lon) == (lat0, lon0)
        assert app.on_drag(0, 0, True) is False   # a plain click

    def test_the_flat_grid_slides_a_preview(self, app, monkeypatch):
        monkeypatch.setenv("LINECAST_RADAR_FLAT", "1")
        assert app.on_drag(3, 1, False) is True
        assert app.pan_preview == (3, 1)
        assert app.on_drag(3, 1, False) is False
        assert app.on_drag(0, 0, True) is True   # release clears the preview
        assert app.pan_preview == (0, 0)
        assert app.on_drag(0, 0, True) is False  # a plain click

    def test_a_commit_moves_the_centre_against_the_drag(self, app):
        lat0, lon0 = app.lat, app.lon
        assert app.on_drag(8, -2, True) is True
        assert app.lat < lat0 and app.lon < lon0
        assert app.pan_preview == (0, 0)
        assert app.home == (43.7, -70.3)  # the marker stays put

    def test_the_longitude_wraps(self, app):
        app.lon = 179.9
        app.on_drag(-40, 0, True)
        assert -180.0 <= app.lon < 0.0
        app.lon = -179.9
        app.on_drag(40, 0, True)
        assert 0.0 < app.lon <= 180.0

    def test_leaving_conus_repicks_a_fallback_source(
            self, app, monkeypatch):
        picks = []
        monkeypatch.setattr(rf, "reroute", lambda *a: picks.append(a))
        rf.use(FakeSource(None, kind="iem"))
        monkeypatch.setattr(_radar_live, "_in_conus",
                            lambda lat, lon: lon < -60)
        app.region = True
        app.on_drag(-40, 0, True)   # eastwards, out over the Atlantic
        assert app.region is False
        assert len(picks) == 1
        assert picks[0][2:] == (rf.N_FRAMES, "classic")

    def test_librewxr_is_left_alone_across_the_boundary(
            self, app, monkeypatch):
        picks = []
        monkeypatch.setattr(rf, "reroute", lambda *a: picks.append(a))
        monkeypatch.setattr(_radar_live, "_in_conus",
                            lambda lat, lon: lon < -60)
        app.region = True
        app.on_drag(-40, 0, True)
        assert app.region is False
        assert picks == []

    def test_the_pick_does_not_hold_up_the_drag(self, app, monkeypatch):
        """Picking a source may fetch an index for its whole 15 s
        timeout; the drag that crossed the line must not wait for it."""
        import threading
        import time
        release = threading.Event()
        picked = FakeSource(None, kind="lwxr")

        def slow(*a):
            release.wait(5)
            return picked
        monkeypatch.setattr(rf._sources, "get_source", slow)
        monkeypatch.setattr(_radar_live, "get_source", slow)
        monkeypatch.setattr(rf, "_nudge", lambda: None)
        rf.use(FakeSource(None, kind="iem"))
        monkeypatch.setattr(_radar_live, "_in_conus",
                            lambda lat, lon: lon < -60)
        app.region = True
        t0 = time.monotonic()
        assert app.on_drag(-40, 0, True)
        assert time.monotonic() - t0 < 0.5
        assert rf.source().kind == "iem"   # the old one serves meanwhile
        release.set()
        deadline = time.monotonic() + 2
        while rf.source() is not picked and time.monotonic() < deadline:
            time.sleep(0.01)
        assert rf.source() is picked

    def test_a_themed_rainviewer_is_still_a_fallback_to_retry(
            self, app, monkeypatch):
        picks = []
        monkeypatch.setattr(rf, "reroute", lambda *a: picks.append(a))
        rf.use(FakeSource({"terminal": "terminal"}, "terminal", kind="rv"))
        monkeypatch.setattr(_radar_live, "_in_conus",
                            lambda lat, lon: lon < -60)
        app.region = True
        app.on_drag(-40, 0, True)
        assert len(picks) == 1


class TestPlayGate:
    def test_follows_the_buffering_flag(self, app, monkeypatch):
        assert app.play_gate() is True
        monkeypatch.setattr(rf, "_buffering", True)
        assert app.play_gate() is False


class TestViewLatitude:
    """The marker keeps the true location; the view centre stops where
    the tiles do, as it does for a pan."""

    def test_a_polar_location_centres_the_view_at_the_edge(self, monkeypatch):
        rf.use(FakeSource(THEMES, "classic"))
        app = RadarApp(None, 89.0, 15.0, "Svalbard", 10.0, frozenset(),
                       "radar", "classic")
        assert app.lat == 80.0
        assert app.home == (89.0, 15.0)

    def test_view_lat_is_the_pan_clamp(self):
        assert _radar_live.view_lat(-89.0) == -80.0
        assert _radar_live.view_lat(43.7) == 43.7


class TestRender:
    def test_passes_the_state_through(self, app, monkeypatch):
        seen = {}
        monkeypatch.setattr(_radar_live, "render_radar",
                            lambda *a, **k: seen.update(args=a, **k) or ("f", False))
        app.layers.add("wind")
        app.pan_preview = (2, -1)
        assert app.render(play_frame=3, playing=False,
                          mouse_pos=(4, 5), offset_minutes=0) == "f"
        assert seen["args"] == (43.7, -70.3, "Westbrook", 10.0)
        assert seen["play_frame"] == 3 and seen["playing"] is False
        assert seen["marker"] == (43.7, -70.3)
        assert seen["block"] is False and seen["mouse_pos"] == (4, 5)
        assert seen["pan_offset"] == (2, -1)
        assert seen["layers"] == frozenset({"wind"})
        assert seen["layer"] == "radar"
        assert seen["theme_menu"] is None

    def test_the_theme_menu_rides_along_while_the_picker_is_open(
            self, app, monkeypatch):
        seen = {}
        monkeypatch.setattr(_radar_live, "render_radar",
                            lambda *a, **k: seen.update(k) or ("f", False))
        app.intercept('key:t')
        app.intercept('back')
        app.render()
        assert seen["theme_menu"] == (["Classic", "Rainbow", "Mono"], 1)
        app.intercept('escape')
        app.render()
        assert seen["theme_menu"] is None

    def test_the_loop_gets_the_radar_tuning(self):
        assert RadarApp.interval == _radar_live.FRAME_STEP
        assert RadarApp.mouse is True and RadarApp.auto_play is True
        assert RadarApp.play_interval == 0.2


class TestPrinted:
    def test_print_measures_the_terminal_and_prints_a_frame(self, monkeypatch):
        """--print asks the terminal its glyph widths before the spinner
        has the screen, and prints through print_frame, which orders
        right-to-left text and clips at the edge."""
        import sys
        from linecast import _geocode
        from linecast.terminal import textwidth

        calls = []

        class QuietSpinner:
            def __init__(self, *a, **k):
                pass

            def start(self):
                calls.append("spin")

            def stop(self):
                pass

        monkeypatch.setattr(sys, "argv", ["linecast-radar", "--print",
                                          "--location", "43.68,-70.35"])
        monkeypatch.setattr(textwidth, "calibrate_from_terminal", lambda: calls.append("measure"))
        monkeypatch.setattr(_radar_live, "Spinner", QuietSpinner)
        monkeypatch.setattr(_location, "country_for_defaults", lambda *a: None)
        monkeypatch.setattr(_geocode, "place_label", lambda lat, lon, name, lang: "Westbrook")
        monkeypatch.setattr(_radar_live, "get_source", lambda *a: FakeSource())
        monkeypatch.setattr(rf, "use", lambda source: None)
        monkeypatch.setattr(_radar_live, "render_radar",
                            lambda *a, **k: calls.append("draw") or ("frame", False))
        monkeypatch.setattr(_radar_live, "print_frame", calls.append)
        _radar_live.main()
        assert calls == ["measure", "spin", "draw", "frame"]

    def test_a_place_set_elsewhere_has_its_own_clock(self, monkeypatch):
        """Radar told a Tokyo frame's time on the machine's clock, where
        sky and sunshine tell Tokyo's."""
        import sys
        from datetime import datetime, timezone
        from zoneinfo import ZoneInfo
        from linecast import _geocode
        from linecast.radar import ui as _ui
        from linecast.terminal import textwidth

        class QuietSpinner:
            def __init__(self, *a, **k):
                pass

            start = stop = lambda self: None

        told = []
        frame_time = datetime(2026, 10, 24, 11, 30, tzinfo=timezone.utc)
        monkeypatch.setattr(textwidth, "calibrate_from_terminal", lambda: None)
        monkeypatch.setattr(_radar_live, "Spinner", QuietSpinner)
        monkeypatch.setattr(_location, "country_for_defaults", lambda *a: None)
        monkeypatch.setattr(_location, "location_tzinfo", lambda lat, lon: ZoneInfo("Asia/Tokyo"))
        monkeypatch.setattr(_geocode, "place_label", lambda lat, lon, name, lang: "Tokyo")
        monkeypatch.setattr(_radar_live, "get_source", lambda *a: FakeSource())
        monkeypatch.setattr(rf, "use", lambda source: None)
        monkeypatch.setattr(_radar_live, "render_radar",
                            lambda *a, **k: told.append(_ui._fmt_local(frame_time)) or ("", False))
        monkeypatch.setattr(_radar_live, "print_frame", lambda out: None)
        monkeypatch.setattr(sys, "argv", ["linecast-radar", "--print",
                                          "--location", "35.68,139.69"])
        _radar_live.main()
        monkeypatch.setattr(_location, "location_is_pinned", lambda cli=None: False)
        monkeypatch.setattr(_location, "get_location", lambda: (35.68, 139.69, "JP"))
        monkeypatch.setattr(sys, "argv", ["linecast-radar", "--print"])
        _radar_live.main()
        assert told == ["8:30p", _ui.fmt_time_dt(frame_time.astimezone())]

    def test_the_name_is_looked_up_while_the_source_is(self, monkeypatch):
        """The header's place name and the source's index are both waits
        before the frame; on a stalled network they were one after the
        other."""
        import sys
        import threading
        from linecast import _geocode
        from linecast.terminal import textwidth

        source_asked, seen = threading.Event(), {}

        def place_label(lat, lon, name, lang):
            seen["the source was asked meanwhile"] = source_asked.wait(2)
            return "Westbrook"

        def get_source(*_args):
            source_asked.set()
            return FakeSource()

        class QuietSpinner:
            def __init__(self, *a, **k):
                pass

            start = stop = lambda self: None

        drawn = []
        monkeypatch.setattr(sys, "argv", ["linecast-radar", "--print"])
        monkeypatch.setattr(textwidth, "calibrate_from_terminal", lambda: None)
        monkeypatch.setattr(_radar_live, "Spinner", QuietSpinner)
        monkeypatch.setattr(_location, "get_location", lambda: (43.68, -70.35, "US"))
        monkeypatch.setattr(_geocode, "place_label", place_label)
        monkeypatch.setattr(_radar_live, "get_source", get_source)
        monkeypatch.setattr(rf, "use", lambda source: None)
        monkeypatch.setattr(_radar_live, "render_radar",
                            lambda lat, lon, name, *a, **k: drawn.append(name) or ("", False))
        monkeypatch.setattr(_radar_live, "print_frame", lambda out: None)
        _radar_live.main()
        assert seen == {"the source was asked meanwhile": True}
        assert drawn == ["Westbrook"]


class TestLocations:
    def _place(self, name="Sydney", lat=-33.87, lon=151.21):
        from linecast.maps.search import Result
        return Result(name, "Australia", lat, lon, "city")

    def test_l_and_slash_open_the_menu_and_it_takes_the_keys(self, app):
        assert app.on_action('l') and app.locations.open
        assert app.intercept('key:t') is True      # not the theme picker's
        assert not app.picker.is_open
        assert app.intercept('escape') is True and not app.locations.active
        assert app.on_action('/') and app.text_mode()
        zoom = app.zoom
        assert app.intercept('char:+') is True and app.zoom == zoom

    def test_a_chosen_place_moves_the_marker_and_the_centre(self, app, monkeypatch):
        from datetime import timezone
        zones = []
        monkeypatch.setattr(_radar_live._ui, "use_zone", zones.append)
        app.on_action('d')                         # panned away from home
        app._location_result = (self._place(), dict(zone=timezone.utc, country="AU"))
        app._finish_location()
        assert app.home == (-33.87, 151.21) == (app.lat, app.lon)
        assert (app.location_name, app.country) == ("Sydney", "AU")
        assert zones == [timezone.utc]
        assert "Sydney" in app.title()
        names = [p.name for p in app.locations.recent.places]
        assert names == ["Sydney", "Westbrook"]    # and the way back

    def test_a_polar_place_keeps_its_marker_and_a_centre_on_the_map(self, app):
        app._location_result = (self._place("Alert", 82.5, -62.35), "failed")
        app._finish_location()
        assert app.home == (82.5, -62.35) and app.lat == 80.0

    def test_leaving_the_region_repicks_a_fallback_source(self, app, monkeypatch):
        picks = []
        monkeypatch.setattr(rf, "reroute", lambda *a: picks.append(a[:2]))
        rf.use(FakeSource(kind="iem"))
        app._location_result = (self._place(), {})
        app._finish_location()
        assert picks == [(-33.87, 151.21)]

    def test_the_lookups_are_made_side_by_side_and_may_fail(self, app, monkeypatch):
        from types import SimpleNamespace
        from linecast import _geocode
        app.runtime = SimpleNamespace(lang="en")
        monkeypatch.setattr(_location, "location_tzinfo", lambda lat, lon: "zone")

        def offline(*a, **k):
            raise OSError("offline")
        monkeypatch.setattr(_geocode, "reverse_geocode", offline)
        place = self._place()
        result = app._load_place(place, stale=lambda: False)
        assert result == dict(zone="zone", country="")
        assert app._place_failed(place, result) is None

    def test_the_place_in_the_header_opens_the_menu(self, app, monkeypatch):
        monkeypatch.setattr(_radar_live, "place_width", lambda: 11)
        assert not app.on_click(12, 1) and not app.on_click(5, 2)
        assert app.on_click(11, 1) and app.locations.active
        assert app.on_click(70, 10) and not app.locations.active

    def test_a_click_closes_the_theme_picker_first(self, app):
        app.intercept('key:t')
        assert app.on_click(1, 1)
        assert not app.picker.is_open and not app.locations.active

    def test_the_map_stays_put_under_the_menu(self, app):
        centre = (app.lat, app.lon)
        app.on_action('l')
        assert app.on_drag(5, 3, True) is False
        assert app.on_wheel(1, 10, 10) is True     # the menu's highlight
        assert (app.lat, app.lon) == centre

    def test_a_menu_opened_over_a_drag_ends_it(self, app):
        app.on_drag(3, 1, False)
        centre = (app.lat, app.lon)
        app.on_action('l')
        assert app.on_drag(6, 2, False) is True   # the drag's last frame
        assert not app.moving and (app.lat, app.lon) == centre
        assert app.on_drag(6, 2, True) is False
        app.intercept('escape')
        # the next drag starts from where the map is, not the old press
        assert app.on_drag(0, 0, False) is True and (app.lat, app.lon) == centre

    def test_the_menu_is_drawn_and_the_hover_chip_is_not(self, app, monkeypatch):
        seen = []
        monkeypatch.setattr(_radar_live, "render_radar",
                            lambda *a, **k: seen.append(k) or ("f", False))
        app.render(mouse_pos=(4, 4))
        app.on_action('l')
        app.render(mouse_pos=(4, 4))
        assert [k["mouse_pos"] for k in seen] == [(4, 4), None]
        assert seen[0]["menu"] == "" and "Add location" in seen[1]["menu"]
        assert all(k["location_menu"] for k in seen)


@pytest.mark.parametrize("cols, name, width", [
    (80, "Westbrook", 11),
    (50, "Westbrook, Maine, United States", None),  # squeezed to fit
])
def test_the_header_marks_the_place_and_says_how_wide_it_is(monkeypatch, cols, name, width):
    import re
    from datetime import datetime, timezone
    from types import SimpleNamespace
    from linecast._runtime import RuntimeConfig
    from linecast.radar import view as radar
    from linecast.terminal.textwidth import visible_len
    runtime = RuntimeConfig(live=True, icons='plain', lang='en', oneline=False)
    monkeypatch.setattr(radar, 'get_terminal_size', lambda: (cols, 24))
    rf.use(SimpleNamespace(attribution='LibreWXR', current_frames=lambda: [
        SimpleNamespace(time=datetime(2026, 12, 3, 12, tzinfo=timezone.utc), future=False)]))
    monkeypatch.setattr(radar, '_get_basemap', lambda *a: SimpleNamespace(
        city_overlays=lambda **kw: {}))
    monkeypatch.setattr(radar, '_load_frame', lambda *a: ([], 0))
    monkeypatch.setattr(radar._warnings, 'covers', lambda *a: False)
    monkeypatch.setattr(radar, 'compose', lambda *a, **kw: [''] * 22)
    monkeypatch.setattr(radar, 'has_radar', lambda *a: True)

    def header(**kw):
        out, _failed = radar.render_radar(43.68, -70.32, name, 1, runtime=runtime, **kw)
        return re.sub(r'\x1b\[[0-9;]*m', '', out).splitlines()[0]

    assert '▼' not in header()
    marked = header(location_menu=True, menu='')
    assert visible_len(marked) == cols
    place = marked[:marked.index('▼') + 1]
    assert radar.place_width() == visible_len(place) == (width or radar.place_width())
    assert place.startswith(name[:5])
