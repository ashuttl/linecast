"""SunshineApp: the live sunshine view's keys and state, with no
terminal behind them."""

from datetime import datetime, timedelta, timezone

import pytest

from linecast._runtime import RuntimeConfig
from linecast.sunshine import live as _sun_live
from linecast.sunshine.live import SunshineApp
from linecast.terminal import live as _live
from linecast.terminal import textwidth

ET = timezone(timedelta(hours=-4))
NOW = datetime(2026, 9, 1, 14, 30, tzinfo=ET)


@pytest.fixture
def frames(monkeypatch):
    """What each render asked of the day and the year views."""
    seen = []
    monkeypatch.setattr(_sun_live, "render",
                        lambda *a, **k: seen.append(("day", a, k)) or "day")
    monkeypatch.setattr("linecast.sunshine.year.render_year",
                        lambda *a, **k: seen.append(("year", a, k)) or "year")
    return seen


@pytest.fixture
def app():
    runtime = RuntimeConfig(live=True, icons="emoji", lang="en", oneline=False)
    return SunshineApp(lambda: NOW, 43.7, -70.3, runtime, location_label="Westbrook")


class TestScrub:
    def test_the_wheel_and_arrows_move_the_day_a_quarter_hour(self, app, frames):
        assert app.on_wheel(1, 10, 10) is True
        assert app.intercept("fwd") is True
        assert app.intercept("back") is True
        assert app.minutes == 15
        app.render()
        kind, (_lat, _lng, doy, now_hour), kw = frames[-1]
        assert kind == "day" and kw["offset_minutes"] == 15
        assert kw["now"] == NOW + timedelta(minutes=15)
        assert now_hour == pytest.approx(14.75) and doy == 244

    def test_space_returns_to_now(self, app):
        app.on_wheel(-1, 10, 10)
        assert app.intercept("reset") is True
        assert app.minutes == 0

    def test_the_year_view_takes_them_without_moving(self, app, frames):
        app.on_wheel(1, 10, 10)
        assert app.on_action("v") is True and app.year
        assert app.on_wheel(1, 10, 10) is True
        assert app.intercept("back") is True
        assert app.minutes == 15
        app.render(mouse_pos=(40, 12))
        kind, _args, kw = frames[-1]
        assert kind == "year" and kw["mouse_pos"] == (40, 12)

    def test_the_day_is_where_it_was_left(self, app, frames):
        app.intercept("fwd")
        app.on_action("v")
        assert app.on_action("y") is True and not app.year
        app.render()
        assert frames[-1][2]["offset_minutes"] == 15


class TestKeys:
    def test_v_and_y_flip_the_view(self, app):
        assert app.on_action("v") is True and app.year
        assert app.on_action("v") is True and not app.year
        assert app.on_action("y") is True and app.year

    def test_t_hides_text_in_both_views_and_restores_it(self, app, frames):
        assert app.on_action("t") is True
        app.render()
        assert frames[-1][2]["show_text"] is False
        app.on_action("v")
        app.render()
        assert frames[-1][0] == "year"
        assert frames[-1][2]["show_text"] is False
        assert app.on_action("t") is True
        app.render()
        assert frames[-1][2]["show_text"] is True

    def test_other_keys_pass_through(self, app):
        assert app.on_action("x") is False
        assert app.intercept("key:t") is False
        assert app.intercept("quit") is False
        assert not app.year and app.minutes == 0

    def test_opened_with_year(self, frames):
        runtime = RuntimeConfig(live=False, icons="emoji", lang="en", oneline=False)
        app = SunshineApp(lambda: NOW, 43.7, -70.3, runtime, year=True, dst=True)
        app.render()
        kind, _args, kw = frames[-1]
        assert kind == "year" and kw["dst"] is True and kw["fullscreen"] is False

    def test_the_traditional_hours_are_read_at_the_shown_moment(self, frames):
        runtime = RuntimeConfig(live=True, icons="emoji", lang="en", oneline=False)
        asked = []
        app = SunshineApp(lambda: NOW, 43.7, -70.3, runtime,
                          hours_at=lambda moment: asked.append(moment) or "hours")
        app.intercept("fwd")
        app.render()
        assert asked == [NOW + timedelta(minutes=15)]
        assert frames[-1][2]["hours"] == "hours"


class TestHelp:
    def test_help_follows_the_view(self, app):
        from linecast.terminal.help import entries
        panel = app.help_panel()
        assert panel.content(100, 30) == (
            app.settings_rows() + app.help_rows() + entries("sunshine", "en"))
        app.on_action("v")
        assert panel.content(100, 30) == (
            app.settings_rows() + app.help_rows() + entries("sunshine_year", "en"))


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
        assert seen["mouse"] is True and seen["interval"] == 60
        assert {"intercept", "on_wheel", "on_action", "on_click"} <= set(seen)
        # The loop tells a click by tracking the press, but nothing drags
        assert seen["on_drag"](5, 0, False) is False


@pytest.mark.parametrize("year", [False, True])
def test_hidden_text_keeps_only_the_place_and_clock(app, monkeypatch, year):
    import re
    from linecast.sunshine import view as day_view, year as year_view
    from linecast.sunshine.i18n import clock_label

    monkeypatch.setattr(day_view, "get_terminal_size", lambda: (100, 32))
    monkeypatch.setattr(year_view, "get_terminal_size", lambda: (100, 32))
    monkeypatch.setattr(day_view, "install_banner", lambda: "")
    app.year = year
    app.on_action("t")
    frame = app.render(mouse_pos=(50, 20))
    plain = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", frame)
    assert "Westbrook" in plain
    assert clock_label(NOW, app.runtime) in plain
    assert "?" not in plain
    assert len(plain.splitlines()) == 32
    # All remaining letters belong to the location and clock in the top row.
    assert not any(ch.isalpha() for ch in "\n".join(plain.splitlines()[1:]))


class TestClockChangeNight:
    """Between midnight and two on the night the clocks change, the day
    view and --oneline read the day on its own clock, as --json does:
    in Portland at 00:40 on 1 November the clocks still say EDT, but the
    day's sunrise is on EST."""

    PORTLAND = (43.66, -70.26)

    @pytest.mark.parametrize("moment, offset", [
        (datetime(2026, 11, 1, 0, 40), -5),   # still EDT; the day is EST
        (datetime(2026, 3, 8, 0, 30), -4),    # still EST; the day is EDT
    ])
    def test_the_day_view_reads_the_day_on_its_own_clock(self, frames, moment, offset):
        from zoneinfo import ZoneInfo
        tz = ZoneInfo("America/New_York")
        now = moment.replace(tzinfo=tz)
        runtime = RuntimeConfig(live=True, icons="emoji", lang="en", oneline=False)
        SunshineApp(lambda: now, *self.PORTLAND, runtime, tz=tz).render()
        _kind, _args, kw = frames[-1]
        assert kw["tz_offset_h"] == offset

    def test_the_day_view_prints_the_days_own_sunrise(self, monkeypatch):
        import re
        from zoneinfo import ZoneInfo
        from linecast._timefmt import fmt_time
        from linecast.sunshine import solar
        monkeypatch.setattr("linecast.sunshine.view.get_terminal_size", lambda: (80, 24))
        tz = ZoneInfo("America/New_York")
        now = datetime(2026, 11, 1, 0, 40, tzinfo=tz)
        monkeypatch.setattr(solar, "_local_today", lambda: now.date())
        runtime = RuntimeConfig(live=False, icons="emoji", lang="en", oneline=False)
        frame = re.sub(r"\x1b\[[0-9;]*m", "",
                       SunshineApp(lambda: now, *self.PORTLAND, runtime, tz=tz).render())
        doy = now.timetuple().tm_yday
        rise, sset = solar.solar_times(*self.PORTLAND, doy, -5)
        early, _ = solar.solar_times(*self.PORTLAND, doy, -4)
        info = frame.splitlines()[-1]
        assert fmt_time(rise, True) in info and fmt_time(sset, True) in info
        assert fmt_time(early, True) not in info

    def test_the_oneline_gives_the_sunrise_the_json_does(self, monkeypatch):
        from zoneinfo import ZoneInfo
        from linecast._timefmt import fmt_time_dt
        from linecast.sunshine import solar, view
        from linecast.sunshine.json import build_payload
        london = ZoneInfo("Europe/London")
        moment = datetime(2026, 10, 25, 0, 30, tzinfo=london)   # still BST

        class Frozen(datetime):
            @classmethod
            def now(cls, tz=None):
                return moment.astimezone(tz) if tz else moment.replace(tzinfo=None)

        printed = []
        monkeypatch.setattr(view, "datetime", Frozen)
        monkeypatch.setattr(solar, "_local_today", lambda: moment.date())
        monkeypatch.setattr(view, "place_for",
                            lambda args, runtime, **_: (51.51, -0.13, "GB", "London", runtime))
        monkeypatch.setattr(view, "location_tzinfo", lambda *a: london)
        monkeypatch.setattr("linecast.terminal.oneline.emit", printed.append)
        monkeypatch.setattr("sys.argv", ["sunshine", "--oneline", "--location", "London",
                                         "--hours", "none", "--lang", "en", "--24h"])
        view.main()
        sunrise = build_payload(51.51, -0.13, now=moment, location="London")["sunrise"]
        assert f"↑{fmt_time_dt(datetime.fromisoformat(sunrise), True)} " in _plain(printed[0])


def _plain(text):
    import re
    return re.sub(r"\x1b\[[0-9;]*m", "", text)
