"""MoonApp: the live moon view's keys, drag and clicks, with no terminal
behind them."""

from datetime import datetime, timedelta, timezone

import pytest

from linecast._config import SETTING
from linecast._i18n import LANGUAGE_CODES
from linecast._runtime import RuntimeConfig
from linecast.moon import live as _moon_live
from linecast.moon.live import MoonApp
from linecast.moon.picker import choices
from linecast.terminal import live as _live
from linecast.terminal import textwidth

ET = timezone(timedelta(hours=-4))
NOW = datetime(2026, 9, 1, 14, 30, tzinfo=ET)


def _runtime(lang="en"):
    return RuntimeConfig(live=True, icons="emoji", lang=lang, oneline=False)


@pytest.fixture
def app():
    return MoonApp(lambda: NOW, 43.7, -70.3, _runtime(), place="Westbrook")


@pytest.fixture
def discs(monkeypatch):
    """What each render asked of the disc view."""
    seen = []
    monkeypatch.setattr(_moon_live, "render",
                        lambda *a, **k: seen.append((a, k)) or "disc")
    return seen


def _grid(app, monkeypatch, cols=100, rows=32):
    """Render the calendar for real, so clicks have a grid to land on."""
    monkeypatch.setattr("linecast.moon.calendar.get_terminal_size",
                        lambda: (cols, rows))
    app.render()
    from linecast.moon import calendar as moon_calendar
    return moon_calendar._last_grid


class TestScrub:
    def test_the_disc_moves_a_quarter_hour(self, app, discs):
        assert app.on_wheel(1, 10, 10) is True
        assert app.intercept("fwd") is True
        assert app.intercept("back") is True
        assert app.minutes == 15 and app.months == 0
        app.render()
        (moment, *_rest), kw = discs[-1]
        assert moment == NOW + timedelta(minutes=15)
        assert kw["offset_minutes"] == 15

    def test_the_calendar_moves_a_month(self, app):
        app.on_action("v")
        assert app.on_wheel(-1, 10, 10) is True
        assert app.intercept("back") is True
        assert app.months == -2 and app.minutes == 0

    def test_space_returns_the_view_on_screen_to_now(self, app):
        app.intercept("fwd")
        app.on_action("v")
        app.intercept("fwd")
        assert app.intercept("reset") is True
        assert app.months == 0 and app.minutes == 15
        app.on_action("v")
        app.intercept("reset")
        assert app.minutes == 0


class TestKeys:
    def test_v_flips_and_each_view_keeps_its_place(self, app):
        app.intercept("fwd")
        assert app.on_action("v") is True and app.month
        app.intercept("fwd")
        assert app.on_action("v") is True and not app.month
        assert app.minutes == 15 and app.months == 1

    def test_t_puts_the_text_away_and_back(self, app, discs):
        assert app.on_action("t") is True and not app.text
        app.render()
        assert discs[-1][1]["show_text"] is False
        assert app.on_action("t") is True and app.text

    def test_t_does_nothing_on_the_calendar(self, app):
        app.on_action("v")
        assert app.on_action("t") is False
        assert app.text

    def test_other_keys_pass_through(self, app):
        assert app.on_action("x") is False
        assert app.intercept("key:t") is False
        assert app.intercept("quit") is False

    def test_opened_on_the_month(self, monkeypatch):
        app = MoonApp(lambda: NOW, 43.7, -70.3, _runtime(), month=True)
        grid = _grid(app, monkeypatch)
        days_in, first = grid[6], grid[7]
        assert first == NOW.date().replace(day=1) and days_in == 30


class TestDrag:
    def test_a_drag_turns_the_disc_and_letting_go_settles_it(self, app):
        assert app.turn.matrix() is None
        assert app.on_drag(6, 2, False) is True
        assert app.turn.matrix() is not None
        assert app.on_drag(6, 2, True) is True
        assert app.turn._settle is not None

    def test_the_hand_turns_it_the_same_way_in_a_mirrored_view(self, app, monkeypatch):
        seen = []
        monkeypatch.setattr(app.turn, "drag", lambda dcol, drow: seen.append((dcol, drow)))
        app.on_drag(6, 2, False)
        monkeypatch.setattr(_moon_live._bidi, "mirrored", lambda: True)
        app.on_drag(6, 2, False)
        assert seen == [(6, 2), (-6, 2)]

    def test_the_calendar_has_nothing_to_drag(self, app):
        app.on_action("v")
        assert app.on_drag(6, 2, False) is False
        assert app.on_drag(6, 2, True) is False
        assert app.turn.matrix() is None


class TestClick:
    def test_a_day_opens_the_disc_view_on_it(self, app, monkeypatch, discs):
        app.on_action("v")
        left, row0, cell_w, cell_h, weeks, lead, *_rest = _grid(app, monkeypatch)
        day = 16
        wk, c = divmod(lead + day - 1, 7)
        col = left + c * cell_w + 2 + 1     # 1-based, inside the day's cell
        row = row0 + wk * cell_h + 1 + 1
        assert app.on_click(col, row) is True
        assert not app.month
        assert app.minutes == 15 * 1440
        app.render()
        assert discs[-1][0][0] == NOW + timedelta(days=15)
        # ...and space is the way back to now
        app.intercept("reset")
        assert app.minutes == 0

    def test_off_the_grid_nothing_happens(self, app, monkeypatch):
        app.on_action("v")
        _grid(app, monkeypatch)
        assert app.on_click(1, 1) is False
        assert app.month and app.minutes == 0

    def test_the_disc_view_takes_no_clicks(self, app, monkeypatch):
        app.on_action("v")
        _grid(app, monkeypatch)
        app.on_action("v")
        assert app.on_click(30, 12) is False


class TestInterval:
    def test_once_a_minute(self, app):
        assert app.interval() == 60

    def test_every_second_in_the_last_day_of_the_solar_hijri_year(self):
        from linecast.astro.calendars import solar_hijri
        turn = solar_hijri.nowruz_utc(1406)
        now = (turn - timedelta(hours=3)).astimezone(ET)
        assert MoonApp(lambda: now, 35.7, 51.4, _runtime("fa")).interval() == 1
        assert MoonApp(lambda: now, 35.7, 51.4, _runtime("en")).interval() == 60
        earlier = now - timedelta(days=2)
        assert MoonApp(lambda: earlier, 35.7, 51.4, _runtime("fa")).interval() == 60


class TestHelp:
    def test_help_follows_the_view_and_credits_the_place(self, app):
        from linecast.moon.view import place_credit
        from linecast.terminal.help import entries
        panel = app.help_panel()
        credit = place_credit(43.7, -70.3, "Westbrook", app.runtime)
        assert panel.content(100, 30) == (
            app.settings_rows() + app.help_rows() + entries("moon", "en", credits=(credit,)))
        app.on_action("v")
        assert panel.content(100, 30) == (
            app.settings_rows() + app.help_rows()
            + entries("moon_calendar", "en", credits=(credit,)))

    def test_the_place_named_later_is_credited(self, app, monkeypatch):
        monkeypatch.setattr("linecast._geocode.place_label",
                            lambda lat, lng, label, lang: "Westbrook, Maine")
        panel = app.help_panel()
        app.name_the_place()
        assert any("Westbrook, Maine" in row[1] for row in panel.content(100, 30) if row)


class TestRun:
    def test_run_measures_the_glyphs_then_opens_the_loop(self, app, monkeypatch):
        order = []
        monkeypatch.setattr(textwidth, "calibrate_from_terminal",
                            lambda *a, **k: order.append("calibrate"))
        seen = {}

        def fake_loop(render_fn, **kw):
            order.append("loop")
            seen.update(kw, render=render_fn)

        monkeypatch.setattr(_live, "live_loop", fake_loop)
        app.run()
        assert order == ["calibrate", "loop"]
        assert seen["render"].__self__ is app
        assert seen["interval"]() == 60 and seen["mouse"] is True
        assert {"intercept", "on_wheel", "on_action", "on_drag", "on_click"} <= set(seen)


class TestCalendarPicker:
    def test_c_opens_the_calendars_on_the_current_one(self):
        app = MoonApp(lambda: NOW, 43.7, -70.3, _runtime(), calendar_name="thai")
        assert app.intercept("key:c") is True
        rows = app.picker.rows
        assert rows[app.picker.sel] == ("thai", "Thai")
        assert rows[0] == (None, "none")
        titles = [title for _name, title in rows[1:]]
        assert titles == sorted(titles, key=str.casefold)
        assert {name for name, _title in rows[1:]} == \
            set(SETTING["calendar"].choices) - {"none"}

    @pytest.mark.parametrize("month", [False, True])
    def test_the_view_follows_the_highlight_and_enter_keeps_it(self, app, monkeypatch, month):
        monkeypatch.setattr("linecast.moon.view.get_terminal_size", lambda: (120, 36))
        monkeypatch.setattr("linecast.moon.calendar.get_terminal_size", lambda: (120, 36))
        monkeypatch.setattr(_moon_live, "get_terminal_size", lambda: (120, 36))
        app.month = month
        before = app.render()
        app.intercept("key:c")
        body, _, panel = app.render().partition("\x00")
        assert body == before and " calendar " in panel
        while app.calendar_name != "chinese":
            assert app.intercept("back") is True
        assert app.render().partition("\x00")[0] != before
        assert app.minutes == app.months == 0      # the arrows are the panel's
        app.intercept("key:enter")
        assert not app.picker.open and app.calendar_name == "chinese"
        assert app.render() == _live.overlay(app._view(None), motion=True)
        assert "\x00" not in app.render()

    def test_escape_puts_the_calendar_back(self):
        app = MoonApp(lambda: NOW, 43.7, -70.3, _runtime(), calendar_name="thai")
        app.intercept("key:c")
        app.on_wheel(-1, 0, 0)                     # wheel down moves down
        assert app.calendar_name != "thai" and app.minutes == 0
        assert app.intercept("escape") is True
        assert not app.picker.open and app.calendar_name == "thai"

    def test_the_open_panel_takes_every_key_the_drag_and_the_click(self, app, monkeypatch):
        app.month = True
        grid = _grid(app, monkeypatch)
        app.intercept("key:c")
        assert app.intercept("key:v") is True and app.month
        assert app.on_drag(5, 0, False) is False
        assert app.on_click(grid.left + 1 + 3 * grid.cell_w, grid.row0 + 2) is False
        assert app.month and app.picker.open

    def test_hidden_text_shows_while_a_calendar_is_chosen(self, app, discs):
        app.on_action("t")
        app.intercept("key:c")
        app.render()
        assert discs[-1][1]["show_text"] is True
        app.intercept("key:enter")
        app.render()
        assert discs[-1][1]["show_text"] is False

    def test_the_hebrew_calendar_asks_once_which_holidays_the_place_keeps(self, monkeypatch):
        asked = []
        monkeypatch.setattr(_moon_live, "keeps_israel_days",
                            lambda *place: asked.append(place) or True)
        app = MoonApp(lambda: NOW, 31.8, 35.2, _runtime(), country="IL")
        app.set_calendar("islamic")
        assert not asked and app.israel is False
        app.set_calendar("hebrew")
        app.set_calendar(None)
        app.set_calendar("hebrew")
        assert asked == [("IL", 31.8, 35.2)] and app.israel is True

    def test_an_unnamed_place_is_asked_off_the_loop(self, monkeypatch):
        import threading
        threads, done = [], threading.Event()

        def ask(*_place):
            threads.append(threading.current_thread())
            return True
        monkeypatch.setattr(_moon_live, "keeps_israel_days", ask)
        monkeypatch.setattr(_moon_live, "nudge", done.set)
        app = MoonApp(lambda: NOW, 31.8, 35.2, _runtime())
        app.set_calendar("hebrew")
        assert done.wait(5) and app.israel is True
        assert threads[0] is not threading.current_thread()

    def test_every_language_names_every_calendar(self):
        from linecast.moon.i18n import _CALENDARS
        for lang in LANGUAGE_CODES:
            assert set(_CALENDARS[lang]) == set(SETTING["calendar"].choices), lang
            titles = [title for _name, title in choices(lang)]
            assert len(set(titles)) == len(titles), lang
