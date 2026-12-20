"""Open-Meteo stamps what falls in an hour at the hour's end.  The views
take a stamp to be the start of its hour, so the precipitation moves up
one when the forecast is read, and the words say how far off it is."""

import copy
from datetime import datetime, timedelta

import pytest

from linecast._runtime import WeatherRuntime
from linecast.weather import forecast
from linecast.weather.hourly import _precip_columns
from linecast.weather.json import build_payload
from linecast.weather.narrative import _time_phrase, precipitation_sentence

NOW = datetime(2026, 12, 16, 20, 48)

# Westbrook, Maine, 16 December 2026, as it was sent: the last of the
# snow falls between nine and ten
SENT = {
    "timezone": "America/New_York",
    "utc_offset_seconds": -18000,
    "hourly": {
        "time": [f"2026-12-16T{h:02d}:00" for h in range(19, 24)],
        "precipitation": [1.1, 3.2, 4.3, 2.2, 0.0],
        "snowfall": [0.07, 0.49, 1.75, 0.77, 0.0],
        "precipitation_probability": [95, 98, 97, 83, 0],
        "weather_code": [71, 73, 75, 73, 3],
        "temperature_2m": [31, 31, 30, 30, 29],
    },
}


def _runtime():
    return WeatherRuntime(live=False, icons="plain", lang="en", oneline=False,
                          celsius=True, metric=True)


@pytest.fixture
def data(monkeypatch):
    monkeypatch.setattr(forecast, "fetch_json_cached", lambda *_a, **_kw: copy.deepcopy(SENT))
    return forecast.fetch_forecast(43.68, -70.37, _runtime())


def test_precipitation_is_under_the_hour_it_falls_in(data):
    hourly = data["hourly"]
    assert hourly["precipitation"] == [3.2, 4.3, 2.2, 0.0, None]
    assert hourly["snowfall"] == [0.49, 1.75, 0.77, 0.0, None]
    assert hourly["precipitation_probability"] == [98, 97, 83, 0, None]
    assert hourly["weather_code"][:4] == [73, 75, 73, 3]
    assert hourly["temperature_2m"] == SENT["hourly"]["temperature_2m"]
    assert hourly["time"] == SENT["hourly"]["time"]


def test_it_moves_once(data):
    before = copy.deepcopy(data)
    assert forecast.precipitation_from_the_hour(data) == before


def test_fog_and_cloud_stay_at_their_stamp():
    moved = forecast.precipitation_from_the_hour(
        {"hourly": {"weather_code": [45, 45, 3, 0, 61, 61, 2, 0]}})
    assert moved["hourly"]["weather_code"] == [45, 45, 3, 61, 61, 2, 2, 0]


@pytest.mark.parametrize("empty", [None, {}, {"hourly": None}, {"hourly": {}}])
def test_a_forecast_without_hours_is_left_alone(empty):
    forecast.precipitation_from_the_hour(empty)


def test_the_snow_ends_at_ten_and_not_eleven(data):
    assert precipitation_sentence(data["hourly"], NOW, _runtime()) == \
        "Heavy snow ending in about an hour"


def test_json_keeps_the_stamps_as_sent(data):
    rows = build_payload(data, "Westbrook", "US", _runtime(), now=NOW)["hourly"]
    assert [r["precipitation"] for r in rows] == [3.2, 4.3, 2.2, 0.0]
    assert [r["snowfall"] for r in rows] == [0.49, 1.75, 0.77, 0.0]
    assert [r["weather_code"] for r in rows] == [73, 75, 73, 3]


def test_the_bar_is_tallest_in_the_middle_of_its_hour():
    # Ten columns to the hour; what falls from one to two
    columns = _precip_columns([0, 4.0, 0, 0], [100] * 4, [61] * 4, 31, 4.0)
    heights = [h for h, _ in columns]
    assert heights.index(max(heights)) == 15


@pytest.mark.parametrize("minutes,phrase", [
    (20, "soon"), (44, "soon"), (45, "in about an hour"), (89, "in about an hour"),
    (90, "in a couple hours"), (132, "in a couple hours"), (149, "in a couple hours"),
    # Past a couple of hours the clock says it better
    (180, "around 15:00"), (239, "around 15:00"),
])
def test_how_far_off_an_hour_is(minutes, phrase):
    noon = datetime(2026, 7, 15, 12)
    assert _time_phrase(noon + timedelta(minutes=minutes), noon, _runtime()) == phrase


def test_a_couple_hours_reaches_further_where_the_other_word_is_overnight():
    # Three hours off and past midnight: no clock hour for the sky or the
    # fog, so "in a couple hours" still beats "overnight".  Rain and snow
    # are given to the hour.
    late = datetime(2026, 7, 15, 22)
    one = late + timedelta(hours=3)
    assert _time_phrase(one, late, _runtime()) == "in a couple hours"
    assert _time_phrase(one, late, _runtime(), exact=True) == "around 01:00"
    assert _time_phrase(late + timedelta(hours=5), late, _runtime()) == "overnight"


def test_a_couple_hours_is_said_once_in_a_sentence():
    noon = datetime(2026, 7, 15, 12)
    start, turn = noon + timedelta(minutes=90), noon + timedelta(hours=2)
    assert _time_phrase(turn, noon, _runtime(), after=start, same_sentence=True) == "around 14:00"
    assert _time_phrase(turn, noon, _runtime(), after=start) == "in a couple hours"
