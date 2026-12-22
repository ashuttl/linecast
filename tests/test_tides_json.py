"""Tests for the `tides --json` machine-readable payload."""

import json
import math
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from linecast._runtime import TidesRuntime
from linecast._parsers import tides_parser
from linecast.tides.json import build_payload
from linecast.tides.chart import interp_height

FIXED_NOW = datetime(2026, 8, 14, 12, 0)

EXPECTED_TOP_KEYS = {
    "schema", "location", "timezone", "fetched_at", "station", "units",
    "events", "series", "now_height", "station_id", "source",
    "station_distance",
}

# Semidiurnal-ish synthetic tide: period ~12.4h, range 0..9 ft, high at now-3h.
_PERIOD_H = 12.4


def _height_ft(dt):
    hours = (dt - FIXED_NOW).total_seconds() / 3600
    return 4.5 + 4.5 * math.cos(2 * math.pi * (hours + 3) / _PERIOD_H)


def _predictions(start_h=-12, end_h=30, step_min=6):
    out = []
    t = FIXED_NOW + timedelta(hours=start_h)
    end = FIXED_NOW + timedelta(hours=end_h)
    while t <= end:
        out.append((t, round(_height_ft(t), 3)))
        t += timedelta(minutes=step_min)
    return out


def _hilo():
    """Alternating extremes: one past high, then seven future events."""
    events = []
    t = FIXED_NOW - timedelta(hours=3)  # a high crest
    kind = "H"
    for _ in range(8):
        events.append((t, round(_height_ft(t), 3), kind))
        t += timedelta(hours=_PERIOD_H / 2)
        kind = "L" if kind == "H" else "H"
    return events


def _runtime(**overrides):
    defaults = dict(live=False, icons="nerd", lang="en", oneline=False,
                    metric=False)
    defaults.update(overrides)
    return TidesRuntime(**defaults)


def _payload(**kwargs):
    defaults = dict(
        station_name="Portland, ME",
        runtime=_runtime(),
        now_local=FIXED_NOW,
        predictions=_predictions(),
        hilo=_hilo(),
        station_id="8418150",
        source="noaa",
        tz_name="America/New_York",
    )
    defaults.update(kwargs)
    return build_payload(**defaults)


def _dt(iso):
    return datetime.fromisoformat(iso)


class TestStationDistance:
    def test_it_is_in_the_units_beside_it(self):
        miles = _payload(dist_nm=10)
        assert (miles["station_distance"], miles["units"]["distance"]) == (11.5, "mi")
        km = _payload(dist_nm=10, runtime=_runtime(metric=True))
        assert (km["station_distance"], km["units"]["distance"]) == (18.5, "km")

    def test_it_is_null_when_not_known(self):
        assert _payload()["station_distance"] is None


class TestPayloadShape:
    def test_top_level_keys_exact(self):
        assert set(_payload().keys()) == EXPECTED_TOP_KEYS

    def test_round_trips_through_json(self):
        payload = _payload()
        text = json.dumps(payload, ensure_ascii=False)
        assert json.loads(text) == payload

    def test_schema_and_identity(self):
        p = _payload()
        assert p["schema"] == 1
        assert p["location"] == "Portland, ME"
        assert p["station"] == "Portland, ME"
        assert p["station_id"] == "8418150"
        assert p["source"] == "noaa"
        assert p["timezone"] == "America/New_York"
        assert p["fetched_at"] == "2026-08-14T12:00"

    def test_units_feet_default_meters_metric(self):
        assert _payload()["units"] == {"height": "ft", "distance": "mi"}
        assert _payload(runtime=_runtime(metric=True))["units"] == {
            "height": "m", "distance": "km"}


class TestEvents:
    def test_events_upcoming_chronological_capped_at_six(self):
        events = _payload()["events"]
        assert len(events) == 6  # seven future extremes, capped
        times = [e["time"] for e in events]
        assert times == sorted(times)
        for e in events:
            assert _dt(e["time"]) >= FIXED_NOW

    def test_past_events_excluded(self):
        events = _payload()["events"]
        assert "2026-08-14T09:00" not in [e["time"] for e in events]

    def test_kinds_alternate_high_low(self):
        kinds = [e["kind"] for e in _payload()["events"]]
        assert set(kinds) <= {"high", "low"}
        for a, b in zip(kinds, kinds[1:]):
            assert a != b

    def test_heights_converted_to_meters(self):
        ft = _payload()["events"][0]["height"]
        m = _payload(runtime=_runtime(metric=True))["events"][0]["height"]
        assert abs(m - ft * 0.3048) < 0.02


class TestSeries:
    def test_series_spans_past_six_to_future_24_hours(self):
        series = _payload()["series"]
        assert series
        assert _dt(series[0]["time"]) >= FIXED_NOW - timedelta(hours=6)
        assert _dt(series[-1]["time"]) <= FIXED_NOW + timedelta(hours=24)
        # Both edges of the window are actually reached (data covers it).
        assert _dt(series[0]["time"]) == FIXED_NOW - timedelta(hours=6)
        assert _dt(series[-1]["time"]) == FIXED_NOW + timedelta(hours=24)

    def test_series_step_at_most_60_minutes(self):
        series = _payload()["series"]
        for a, b in zip(series, series[1:]):
            gap = (_dt(b["time"]) - _dt(a["time"])).total_seconds()
            assert 0 < gap <= 3600

    def test_series_heights_match_interpolation(self):
        preds = _predictions()
        for point in _payload()["series"][::7]:
            expected = interp_height(_dt(point["time"]), preds)
            assert abs(point["height"] - expected) < 0.01

    def test_series_clipped_to_available_data(self):
        # Predictions ending at +2h: no series points invented beyond them.
        preds = _predictions(start_h=-12, end_h=2)
        series = _payload(predictions=preds)["series"]
        assert series
        assert _dt(series[-1]["time"]) <= FIXED_NOW + timedelta(hours=2)

    def test_now_height_matches_interpolation(self):
        p = _payload()
        assert abs(p["now_height"] - interp_height(FIXED_NOW, _predictions())) < 0.01


class TestClockChange:
    """The series steps by the hours that pass, as the chart is drawn:
    the hour the clocks repeat is in it twice, and the hour they skip
    is not in it at all."""

    @staticmethod
    def _series(now):
        start = now.astimezone(timezone.utc) - timedelta(hours=8)
        # each sample's height is its hours from now, so a step's height
        # says which instant it was read at
        preds = [((start + timedelta(minutes=6 * i)).astimezone(now.tzinfo), i / 10 - 8)
                 for i in range(400)]
        return _payload(now_local=now, predictions=preds, hilo=[])["series"]

    def test_the_repeated_hour_is_read_twice(self):
        series = self._series(datetime(2026, 11, 1, tzinfo=ZoneInfo("America/New_York")))
        assert [p["height"] for p in series] == [k / 2 - 6 for k in range(61)]
        assert [p["time"][11:] for p in series[12:19]] == [
            "00:00", "00:30", "01:00", "01:30", "01:00", "01:30", "02:00"]

    def test_the_skipped_hour_is_not_in_the_series(self):
        series = self._series(datetime(2026, 3, 8, tzinfo=ZoneInfo("America/New_York")))
        assert [p["height"] for p in series] == [k / 2 - 6 for k in range(61)]
        assert [p["time"][11:] for p in series[12:18]] == [
            "00:00", "00:30", "01:00", "01:30", "03:00", "03:30"]


class TestNoStation:
    def test_empty_inputs_yield_nulls_not_errors(self):
        p = build_payload(None, _runtime(), FIXED_NOW, None, None)
        assert p["station"] is None
        assert p["station_id"] is None
        assert p["source"] is None
        assert p["timezone"] is None
        assert p["events"] == []
        assert p["series"] == []
        assert p["now_height"] is None
        assert set(p.keys()) == EXPECTED_TOP_KEYS
        assert json.loads(json.dumps(p, ensure_ascii=False)) == p

    def test_location_fallback_when_no_station(self):
        p = build_payload(None, _runtime(), FIXED_NOW, [], [],
                          location="Westbrook, Maine")
        assert p["location"] == "Westbrook, Maine"
        assert p["station"] is None


class TestNaiveNowAwareData:
    """A station whose metadata gave no zone hands over a naive now,
    while CHS and TideCheck data is aware; the payload is built from
    the same instant read in the data's zone rather than failing."""

    def test_now_is_read_in_the_data_zone(self):
        tz = ZoneInfo("Europe/Lisbon")
        preds = [(dt.replace(tzinfo=tz), h) for dt, h in _predictions()]
        hilo = [(dt.replace(tzinfo=tz), h, k) for dt, h, k in _hilo()]
        p = build_payload("Cascais", _runtime(), FIXED_NOW, preds, hilo)
        assert p["fetched_at"] == FIXED_NOW.astimezone(tz).strftime("%Y-%m-%dT%H:%M")
        assert p["now_height"] is not None
        assert p["events"]
        assert json.loads(json.dumps(p, ensure_ascii=False)) == p


class TestLiveSuppression:
    def test_json_flag_forces_live_off(self):
        args = tides_parser().parse_args(["--json", "--live"])
        runtime = TidesRuntime.from_sources(namespace=args)
        assert runtime.json_mode is True
        assert runtime.live is False

    def test_json_mode_defaults_false(self):
        args = tides_parser().parse_args(["--print"])
        runtime = TidesRuntime.from_sources(namespace=args)
        assert runtime.json_mode is False
