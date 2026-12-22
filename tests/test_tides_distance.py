"""How far away the tide station is, and where the views say so."""

import re
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from linecast._runtime import TidesRuntime
from linecast.terminal.textwidth import visible_len
from linecast.tides import live as tides_live
from linecast.tides import view as tides
from linecast.tides.oneline import tides_oneline
from linecast.tides.providers import NOAA, OPENMETEO
from linecast.tides.stations import _FAR_NM, _far_label, _station_distance

PORTLAND = {"lat": "43.6567", "lng": "-70.2467"}


def _runtime(lang="en", metric=False):
    return TidesRuntime(live=True, icons="emoji", lang=lang, oneline=False, metric=metric)


def _plain(text):
    return re.sub(r"\033\[[0-9;]*m", "", text)


def test_the_distance_is_from_the_place_to_the_station():
    # a degree of latitude is sixty nautical miles
    assert _station_distance(NOAA, PORTLAND, 44.6567, -70.2467) == pytest.approx(60, abs=0.2)


@pytest.mark.parametrize("provider, meta, lat", [
    (NOAA, PORTLAND, None),              # a station asked for by name
    (NOAA, None, 44.0),                  # its metadata out of reach
    (NOAA, {"lat": "", "lng": ""}, 44.0),
    (OPENMETEO, PORTLAND, 44.0),         # a model has no station
])
def test_no_distance_where_there_is_none_to_tell(provider, meta, lat):
    assert _station_distance(provider, meta, lat, -70.0) is None


def test_only_a_far_station_is_labelled():
    assert _far_label(None, _runtime()) == ""
    assert _far_label(_FAR_NM, _runtime()) == ""
    assert _far_label(54, _runtime()) == " (62 mi)"
    assert _far_label(54, _runtime(metric=True)) == " (100 km)"


def test_oneline_tells_a_far_station():
    from datetime import datetime
    now = datetime(2026, 3, 5, 12, 0)
    assert "Portland (62 mi)" in _plain(tides_oneline("Portland, ME", [], now, _runtime(), 54))
    assert "(" not in _plain(tides_oneline("Portland, ME", [], now, _runtime(), 5))


@pytest.mark.parametrize("lang", ["en", "cy", "ru", "ja"])
@pytest.mark.parametrize("cols", [40, 50, 60, 80])
@pytest.mark.parametrize("offset", [0, 60])
def test_the_header_keeps_the_distance_and_its_columns(lang, cols, offset):
    line = tides._render_header_line(cols, "PORTLAND, ME", _runtime(lang),
                                     offset_minutes=offset, location_menu=True, far=" (62 mi)")
    assert visible_len(line) <= cols
    assert "(62 mi) \u25bc" in _plain(line)


def test_a_header_with_no_room_for_the_distance_still_names_the_station():
    line = tides._render_header_line(20, "PORTLAND, ME", _runtime(), location_menu=True,
                                     far=" (62 mi)")
    assert visible_len(line) <= 20
    assert "Portland" in _plain(line) and "(" not in _plain(line)


def test_the_live_view_measures_from_the_place_on_screen():
    app = tides_live.TidesApp(
        NOAA, "8418150", "Portland, ME", PORTLAND, None, SimpleNamespace(lang="en"),
        [("p", 0.0)], [], None, None, place=(44.6567, -70.2467, "Somewhere"))
    with patch.object(app, "expand_for"), patch.object(app, "refresh_conditions"), \
         patch.object(tides_live, "render", return_value="") as render:
        app.render()
        assert render.call_args.kwargs["dist_nm"] == pytest.approx(60, abs=0.2)
        app.lat, app.lng = 43.6567, -70.2467
        app.render()
        assert render.call_args.kwargs["dist_nm"] == pytest.approx(0)
