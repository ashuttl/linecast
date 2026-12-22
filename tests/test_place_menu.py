"""The location menu in the views of the sky: moon, sky and sunshine
(weather.location_menu.PlaceMenu)."""

import re
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import pytest

from linecast import _geocode, _location
from linecast._config import saved_location
from linecast._runtime import RuntimeConfig
from linecast.maps.search import Result
from linecast.moon.live import MoonApp
from linecast.sky.live import SkyApp
from linecast.sunshine.live import SunshineApp

ET = timezone(timedelta(hours=-4))
NOW = datetime(2026, 9, 1, 14, 30, tzinfo=ET)
HOME = (43.68, -70.32)
SYDNEY = Result("Sydney", "New South Wales, Australia", -33.87, 151.21, "city")


def runtime(lang="en", live=True):
    return RuntimeConfig(live=live, icons="plain", lang=lang, oneline=False)


def moon(**kw):
    return MoonApp(lambda: NOW, *HOME, runtime(), place="Westbrook, Maine", country="US", **kw)


def sky(**kw):
    return SkyApp(lambda: NOW, *HOME, runtime(), location_label="Westbrook",
                  place="Westbrook, Maine", country="US", **kw)


def sunshine(**kw):
    return SunshineApp(lambda: NOW, *HOME, runtime(), location_label="Westbrook",
                       place="Westbrook, Maine", country="US", **kw)


VIEWS = pytest.mark.parametrize("make", [moon, sky, sunshine])


@pytest.fixture(autouse=True)
def lookups(monkeypatch):
    """A terminal of one size, and a network that knows Sydney."""
    size = (100, 30)
    for module in ("moon.view", "moon.live", "moon.calendar", "sky.view", "sky.live",
                   "sunshine.view", "sunshine.live", "sunshine.year"):
        monkeypatch.setattr(f"linecast.{module}.get_terminal_size", lambda: size)
    monkeypatch.setattr(_location, "place_tzinfo",
                        lambda lat, lng, again=False: ZoneInfo("Australia/Sydney"))
    monkeypatch.setattr(_geocode, "reverse_geocode",
                        lambda *a, **k: ("Sydney", "AU", {}))


def go(app, place=SYDNEY):
    app._choose_location(place)
    app._location_worker.join(5)
    return app.render()


def plain(text):
    return re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", text)


def cell_of(app, name):
    """The 1-based (column, row) *name* begins at in the frame."""
    for n, line in enumerate(plain(app.render().partition("\x00")[0]).split("\n"), 1):
        if name in line:
            return line.index(name) + 1, n
    return None


@VIEWS
def test_a_chosen_place_moves_the_view_and_its_clock(make):
    app = make()
    before = app.render()
    app._choose_location(SYDNEY)
    assert app._here() == HOME                   # nothing moves until it is all here
    app._location_worker.join(5)
    after = app.render()
    assert after != before
    assert app._here() == (SYDNEY.lat, SYDNEY.lon) and app.country == "AU"
    assert app._now() == NOW                     # the same moment, on Sydney's clock
    assert app._now().utcoffset() == timedelta(hours=10)
    assert "Sydney" in app.title() and "Sydney" in plain(after)
    # and the way back is among the recent places
    assert [p.name for p in app.locations.recent.places] == ["Sydney", "Westbrook, Maine"]


@VIEWS
def test_a_place_whose_zone_is_not_found_is_not_moved_to(make, monkeypatch):
    app = make()
    app.render()
    monkeypatch.setattr(_location, "place_tzinfo", lambda *a, **k: None)
    after = go(app)
    assert app._here() == HOME and app.zone is None
    assert "Could not load Sydney" in plain(after)
    assert not app.locations.recent.places


@VIEWS
def test_a_country_not_found_does_not_stop_the_move(make, monkeypatch):
    def offline(*_a, **_k):
        raise OSError("offline")
    monkeypatch.setattr(_geocode, "reverse_geocode", offline)
    app = make()
    go(app)
    assert app.title() and app._here() == (SYDNEY.lat, SYDNEY.lon) and app.country == ""


@VIEWS
def test_the_open_menu_owns_the_keys_the_wheel_and_the_pointer(make):
    app = make()
    quiet = app.render()
    assert app.on_action("l") is True and app.menu_open
    body, _, menu = app.render(mouse_pos=(50, 10)).partition("\x00")
    assert body == quiet and "Add location" in plain(menu)
    assert "\x1b[?1003l" in menu                 # no torn motion read as ESC
    for action in ("fwd", "back", "key:v", "key:t", "key:c", "reset"):
        assert app.intercept(action) is True
    assert app.on_wheel(1, 50, 10) is True
    assert app.on_drag(5, 0, False) is False
    assert app.minutes == 0 and app.menu_open
    app.intercept("escape")
    assert not app.menu_open
    assert app.render().endswith("\x1b[?1003h") and app.render() == quiet


@VIEWS
def test_a_click_on_the_place_opens_the_menu_and_nowhere_else(make):
    app = make()
    go(app)
    col, row = cell_of(app, "Sydney")
    assert not app.on_click(50, 15) and not app.menu_open
    assert not app.on_click(col, row + (1 if row == 1 else -1)) and not app.menu_open
    assert app.on_click(col, row) is True and app.menu_open


@VIEWS
def test_a_printed_frame_has_no_menu(make):
    live = make()
    app = type(live)(lambda: NOW, *HOME, runtime(live=False))
    assert app.locations is None
    if make is not sky:                          # the sky is printed by its view
        assert "▼" not in app.render()


@VIEWS
def test_saving_keeps_the_place_with_its_country(make):
    app = make()
    go(app)
    app._save_default_location()
    saved = saved_location()
    assert (saved["label"], saved["country"]) == ("Sydney", "AU")


class TestMoon:
    def test_the_readers_own_place_goes_unsaid(self):
        app = moon()
        assert "Westbrook" not in plain(app.render())
        go(app)
        assert "Sydney ▼" in plain(app.render())
        go(app, Result("Westbrook", "Maine", *HOME, "city"))
        assert "Westbrook" not in plain(app.render())

    def test_a_place_named_with_location_is_said(self):
        assert "Westbrook ▼" in plain(moon(away=True).render())

    def test_a_place_saved_as_the_default_becomes_the_readers_own(self):
        app = moon()
        go(app)
        app._save_default_location()
        app.clear_flash()
        assert "Sydney" not in plain(app.render())

    def test_the_month_names_it_too(self):
        app = moon()
        app.month = True
        assert "Westbrook" not in plain(app.render())
        go(app)
        col, row = cell_of(app, "Sydney")
        assert row == 1 and app.on_click(col, row) and app.menu_open

    def test_the_hebrew_holidays_are_asked_of_each_place(self, monkeypatch):
        asked = []
        monkeypatch.setattr("linecast.moon.live.keeps_israel_days",
                            lambda country, *_place: asked.append(country) or country == "IL")
        app = MoonApp(lambda: NOW, 31.78, 35.22, runtime(), country="IL")
        app.set_calendar("hebrew")
        assert app.israel is True
        go(app)
        assert asked == ["IL", "AU"] and app.israel is False

    def test_a_name_that_comes_late_is_not_given_to_the_next_place(self, monkeypatch):
        app = moon()

        def slow(*_args):
            go(app)
            return "Westbrook, Maine"
        monkeypatch.setattr(_geocode, "place_label", slow)
        app.name_the_place()
        assert app.place == "Sydney"


class TestSky:
    def test_the_view_keeps_its_direction(self):
        app = sky()
        before = app.camera.view()
        go(app)
        assert app.camera.view() == before

    def test_slash_still_searches_the_sky(self):
        app = sky()
        assert app.intercept("key:/") is True
        assert app.search.open and not app.menu_open
        assert [key for key, _word in app.help_rows()] == ["l"]


class TestSunshine:
    def test_the_traditional_hours_are_the_new_places(self):
        made = []

        def hours_for(*place):
            made.append(place)
            return lambda _now: None
        app = sunshine(hours_for=hours_for)
        go(app)
        assert made == [(SYDNEY.lat, SYDNEY.lon, ZoneInfo("Australia/Sydney"), "AU")]
        assert app.tz == ZoneInfo("Australia/Sydney")

    def test_hidden_text_leaves_the_place_without_its_mark(self):
        app = sunshine()
        assert "Westbrook ▼" in plain(app.render())
        app.on_action("t")
        assert "Westbrook ·" in plain(app.render())
        col, row = cell_of(app, "Westbrook")
        assert app.on_click(col, row) is True


def test_a_zone_that_was_not_found_can_be_asked_again(monkeypatch):
    monkeypatch.undo()
    answers = [None, {"timezone": "Australia/Sydney"}]
    monkeypatch.setattr(_location, "fetch_json_cached", lambda *a, **k: answers.pop(0))
    monkeypatch.setattr(_location, "_zones", {})
    assert _location.place_tzinfo(-33.87, 151.21) is None
    assert _location.place_tzinfo(-33.87, 151.21) is None and len(answers) == 1
    assert _location.place_tzinfo(-33.87, 151.21, again=True) == ZoneInfo("Australia/Sydney")


class TestTheMenuAboveTheStatusLine:
    """The sky names its place on the last row, and its menu opens upward."""

    def rows_of(self, menu):
        return [int(n) for n in re.findall(r"\x1b\[(\d+);\d+H", menu)]

    def test_it_ends_just_above_the_place(self):
        app = sky()
        go(app)
        assert "Sydney ▲" in plain(app.render())
        app.on_action("l")
        rows = self.rows_of(app.render().partition("\x00")[2])
        assert rows == list(range(rows[0], 30)) and rows[0] > 15

    def test_a_click_chooses_the_row_it_is_on(self):
        app = sky()
        go(app)
        app.on_action("l")
        app.render()
        row = next(n for n, item in app.locations.hits.items() if item == "add")
        app.on_click(5, row)
        assert app.locations.search.open
        menu = app.render().partition("\x00")[2]
        # the field takes the place's own row, and a click there keeps it
        assert self.rows_of(menu)[0] == 30 and max(self.rows_of(menu)[1:]) == 29
        app.on_click(5, 30)
        assert app.locations.search.open

    def test_the_other_views_menus_still_hang_from_the_top(self):
        app = moon(away=True)
        app.on_action("l")
        assert self.rows_of(app.render().partition("\x00")[2])[0] == 2
