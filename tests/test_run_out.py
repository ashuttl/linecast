"""Predictions and readings that end before now.

A table that has run out, or a copy kept from days ago, has a last value.
It is not the value now, and none of these gives it as one."""

from datetime import datetime, timedelta, timezone

import pytest

from linecast._runtime import TidesRuntime
from linecast.tides import qld
from linecast.tides.chart import has_height
from linecast.tides.json import build_payload
from linecast.tides.oneline import tides_oneline

NOW = datetime(2027, 1, 1, 12, 0, tzinfo=timezone.utc)
MIDNIGHT = NOW - timedelta(hours=12)


def _runtime(live=False):
    return TidesRuntime(live=live, icons="nerd", lang="en", metric=False, oneline=False,
                        use_24h=True)


def _until(end, hours=36):
    """Predictions every six minutes, up to *end*."""
    return [(end - timedelta(minutes=6 * k), 5.0 + k % 40 / 10)
            for k in range(hours * 10, -1, -1)]


def test_the_predictions_reach_an_hour_past_the_last():
    table = _until(MIDNIGHT)
    assert has_height(MIDNIGHT + timedelta(minutes=59), table)
    assert not has_height(MIDNIGHT + timedelta(minutes=61), table)
    assert not has_height(NOW, [])


def test_json_has_no_height_for_now():
    def height(table):
        return build_payload("Portland", _runtime(), NOW, table, [])["now_height"]
    assert height(_until(MIDNIGHT)) is None
    assert height(_until(NOW + timedelta(hours=6))) is not None


def test_oneline_does_not_give_yesterdays_tides():
    old = [(MIDNIGHT - timedelta(hours=h), 5.0, t) for h, t in ((8, "L"), (2, "H"))]
    line = tides_oneline("Portland", old, NOW, _runtime())
    assert "22:00" not in line and "High" not in line


def test_the_chart_is_blank_past_the_end(monkeypatch):
    from linecast.tides import view
    drawn = {}
    real = view._render_tide_braille_rows

    def rows(braille_rows, *args, **kwargs):
        drawn["columns"] = ["".join(row[x][0] for row in braille_rows).strip("\u2800")
                            for x in range(len(braille_rows[0]))]
        return real(braille_rows, *args, **kwargs)

    monkeypatch.setenv("COLUMNS", "96")
    monkeypatch.setenv("LINES", "20")
    monkeypatch.setattr(view, "_station_now", lambda *a: NOW)
    monkeypatch.setattr(view, "_render_tide_braille_rows", rows)
    view.render("jma:x", "Tokyo", station_meta={"lat": 35.6, "lng": 139.8, "timeZoneCode": "UTC"},
                runtime=_runtime(live=True), fullscreen=False,
                predictions=_until(NOW - timedelta(hours=1, minutes=30)), hilo=[], y_range=(0, 10))
    assert drawn["columns"][0] and not any(drawn["columns"][-60:])


@pytest.mark.parametrize("years, picked", [
    (("this", "last"), "Far"),
    # with no gauge up to date, the year's tables are late: any will do
    (("last", "last"), "Near ended"),
])
def test_a_queensland_gauge_past_its_last_year_is_not_the_nearest(monkeypatch, tmp_path,
                                                                  years, picked):
    this = datetime.now(qld.AEST).year
    held = {"this": {str(this): "x"}, "last": {str(this - 1): "x"}}
    far, near = (held[y] for y in years)
    gauges = [{"name": "Far", "lat": -27.5, "lng": 153.1, "years": far},
              {"name": "Near ended", "lat": -26.8, "lng": 153.1, "years": near}]
    monkeypatch.setenv("LINECAST_CACHE_DIR", str(tmp_path))
    monkeypatch.setattr(qld, "fetch_all_stations_qld", lambda: gauges)
    assert qld.find_nearest_station_qld(-26.8, 153.1)[0] == picked


@pytest.mark.parametrize("hours, given", [(1, True), (4, False)])
def test_an_old_air_quality_reading_is_not_given(monkeypatch, hours, given):
    from linecast.weather import air
    read = datetime.now(timezone.utc) - timedelta(hours=hours)
    data = {"utc_offset_seconds": 0,
            "current": {"time": read.strftime("%Y-%m-%dT%H:%M"), "us_aqi": 40}}
    monkeypatch.setattr(air, "fetch_json_cached", lambda *a, **k: data)
    assert air.fetch_aqi(43.66, -70.25) == (data if given else None)
