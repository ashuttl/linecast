"""Tests for the radar condition layers (temperature tint, wind arrows)."""

import re

import pytest

from linecast.terminal import color as _color
from linecast.terminal.color import BG_PRIMARY, lerp
from linecast.radar.layers import (
    Field, TEMP_STOPS, build_temp_buffer, field_key, wind_color,
    wind_overlays,
)
from linecast.radar.render import compose
from linecast.radar.view import parse_layers

_ANSI_RE = re.compile(r"\033\[[^m]*m")


def _make_field(nx=2, ny=2, temps=None, u=None, v=None, n_times=1, gust=None):
    """A tiny hand-built field over bbox (0, 0, 10, 10)."""
    lats = [10.0 - j * 10.0 / (ny - 1) for j in range(ny)]
    lons = [i * 10.0 / (nx - 1) for i in range(nx)]
    npts = nx * ny
    payload = {
        "lats": lats,
        "lons": lons,
        "times": ["2026-07-14T%02d:00" % h for h in range(n_times)],
        "temp": temps or [[20.0] * n_times] * npts,
        "u": u or [[0.0] * n_times] * npts,
        "v": v or [[0.0] * n_times] * npts,
    }
    if gust is not None:
        payload["gust"] = gust
    return Field(payload)


class TestFieldSampling:
    def test_gusts_are_interpolated_between_the_points(self):
        f = _make_field(gust=[[20.0], [40.0], [20.0], [40.0]])
        assert f.sample_gust(0, 0.0, 5.0) == pytest.approx(20.0)
        assert f.sample_gust(0, 5.0, 5.0) == pytest.approx(30.0)

    def test_a_field_cached_without_gusts_has_none(self):
        assert _make_field().sample_gust(0, 5.0, 5.0) is None

    def test_uniform_field_samples_uniform(self):
        f = _make_field()
        assert f.sample_temp(0, 5.0, 5.0) == 20.0
        assert f.sample_temp(0, 0.0, 10.0) == 20.0

    def test_bilinear_midpoint(self):
        # corners: nw=0, ne=10, sw=20, se=30 → centre = mean = 15
        f = _make_field(temps=[[0.0], [10.0], [20.0], [30.0]])
        assert abs(f.sample_temp(0, 5.0, 5.0) - 15.0) < 0.2
        # north edge midpoint: between nw and ne
        assert abs(f.sample_temp(0, 5.0, 10.0) - 5.0) < 0.2

    def test_sample_clamps_outside_bbox(self):
        f = _make_field(temps=[[0.0], [10.0], [20.0], [30.0]])
        assert f.sample_temp(0, -100.0, 100.0) == 0.0  # nw corner

    def test_wind_direction_recovered_from_vectors(self):
        # pure northward flow: u=0, v=+10 → bearing 0°, speed 10
        f = _make_field(u=[[0.0]] * 4, v=[[10.0]] * 4)
        speed, bearing = f.sample_wind(0, 5.0, 5.0)
        assert abs(speed - 10.0) < 1e-9
        assert bearing == 0.0
        # pure eastward flow: u=+10 → bearing 90°
        f = _make_field(u=[[10.0]] * 4, v=[[0.0]] * 4)
        _, bearing = f.sample_wind(0, 5.0, 5.0)
        assert abs(bearing - 90.0) < 1e-9

    def test_wind_interpolation_crosses_north_correctly(self):
        # NW wind on one side, NE wind on the other must average to N,
        # not to S (the 0°/360° wrap bug vector components avoid)
        import math
        s = 10.0 / math.sqrt(2)
        f = _make_field(u=[[-s], [s], [-s], [s]], v=[[s], [s], [s], [s]])
        _, bearing = f.sample_wind(0, 5.0, 5.0)
        assert bearing == 0.0

    def test_nearest_time_idx(self):
        import datetime
        f = _make_field(n_times=3)
        when = datetime.datetime(2026, 7, 14, 1, 20,
                                 tzinfo=datetime.timezone.utc)
        assert f.nearest_time_idx(when) == 1
        when = datetime.datetime(2026, 7, 14, 1, 40,
                                 tzinfo=datetime.timezone.utc)
        assert f.nearest_time_idx(when) == 2


class TestFieldKey:
    def test_snaps_outward(self):
        key = field_key((-71.13, 42.11, -70.87, 42.39))
        assert key == (-71.25, 42.0, -70.75, 42.5)

    def test_nearby_views_share_a_key(self):
        a = field_key((-71.13, 42.11, -70.87, 42.39))
        b = field_key((-71.14, 42.12, -70.88, 42.38))
        assert a == b


class TestFieldFetch:
    def test_a_view_across_the_antimeridian_asks_for_longitudes_in_range(
            self, monkeypatch):
        from linecast.radar import layers
        asked = []

        def fetch(url, timeout=10):
            asked.append(url)
            hourly = {"time": ["2026-09-28T00:00"], "temperature_2m": [25.0],
                      "wind_speed_10m": [10.0], "wind_direction_10m": [90.0],
                      "wind_gusts_10m": [24.0]}
            return [{"hourly": hourly}] * 60

        monkeypatch.setattr(layers, "fetch_json", fetch)
        # Suva's view at the default zoom
        field = layers.fetch_field((173.7, -20.5, 185.3, -14.5))
        asked_lons = [float(x) for x in re.search(
            r"longitude=([^&]*)", asked[0]).group(1).split(",")]
        assert all(-180 <= lon <= 180 for lon in asked_lons)
        assert min(asked_lons) < 0 < max(asked_lons)
        assert field.lons[-1] > 180

    def test_the_field_carries_the_gusts(self, monkeypatch, tmp_path):
        from linecast.radar import layers
        hourly = {"time": ["2026-09-28T00:00"], "temperature_2m": [25.0],
                  "wind_speed_10m": [10.0], "wind_direction_10m": [90.0],
                  "wind_gusts_10m": [24.0]}
        asked = []
        monkeypatch.setattr(layers, "fetch_json", lambda url, timeout=10:
                            asked.append(url) or [{"hourly": hourly}] * 60)
        field = layers.fetch_field((-71.0, 43.0, -69.0, 44.0))
        assert "wind_gusts_10m" in asked[0]
        assert field.sample_gust(0, -70.0, 43.5) == pytest.approx(24.0)
        # and it comes back from the cache with them
        again = layers.fetch_field((-71.0, 43.0, -69.0, 44.0))
        assert len(asked) == 1
        assert again.sample_gust(0, -70.0, 43.5) == pytest.approx(24.0)


class TestMissingValues:
    """A value the model does not have is not a zero, which would be
    drawn as a frost or a calm."""
    BOX = (-31.0, 43.0, -29.0, 44.0)   # its own, as fields are cached by it

    @pytest.fixture
    def field(self, monkeypatch):
        from linecast.radar import layers
        hourly = {"time": ["2026-09-28T00:00"], "temperature_2m": [None],
                  "wind_speed_10m": [None], "wind_direction_10m": [90.0],
                  "wind_gusts_10m": [None]}
        monkeypatch.setattr(layers, "fetch_json",
                            lambda url, timeout=10: [{"hourly": hourly}] * 60)
        return layers.fetch_field(self.BOX)

    def test_nothing_is_read_or_drawn(self, field):
        from linecast.radar.ui import conditions_at
        box = self.BOX
        assert conditions_at(field, 0, {"temp", "wind"}, -30.0, 43.5, None) == []
        assert wind_overlays(field, 0, box, 40, 12) == {}
        assert {c for row in build_temp_buffer(field, 0, box, 8, 4) for c in row} == {None}


class TestOldField:
    """The network is down and a kept field is all there is."""

    @pytest.mark.parametrize("hours_left, stands_in", [(5, True), (-5, False)])
    def test_only_one_that_reaches_now_stands_in(self, monkeypatch, hours_left, stands_in):
        import datetime
        from linecast.radar import layers
        last = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=hours_left)
        kept = {"lats": [44, 43], "lons": [-71, -70], "temp": [], "u": [], "v": [],
                "times": [last.strftime("%Y-%m-%dT%H:%M")]}

        def down(url, timeout=10):
            raise OSError("offline")

        monkeypatch.setattr(layers, "fetch_json", down)
        monkeypatch.setattr(layers, "read_cache", lambda *a: None)
        monkeypatch.setattr(layers, "read_stale", lambda *a: kept)
        if stands_in:
            assert layers.fetch_field((-71.0, 43.0, -69.0, 44.0)).lats == [44, 43]
        else:
            with pytest.raises(OSError):
                layers.fetch_field((-71.0, 43.0, -69.0, 44.0))


class TestTempBuffer:
    def test_shape_and_tint(self):
        f = _make_field()
        buf = build_temp_buffer(f, 0, (0, 0, 10, 10), 8, 4)
        assert len(buf) == 8 and len(buf[0]) == 8
        # uniform 20°C field → every sub-pixel is the same tinted color,
        # blended halfway toward the terminal background
        from linecast.terminal.color import interp_stops
        expected = lerp(BG_PRIMARY, interp_stops(TEMP_STOPS, 20.0), 0.5)
        assert buf[0][0] == expected
        assert buf[7][7] == expected


class TestWindOverlays:
    def test_arrow_points_where_wind_blows(self):
        f = _make_field(u=[[0.0]] * 4, v=[[10.0]] * 4)  # northward
        ov = wind_overlays(f, 0, (0, 0, 10, 10), 40, 12)
        assert ov, "expected arrows on the lattice"
        chars = {ch for ch, _color in ov.values()}
        assert chars == {"↑"}

    def test_calm_draws_nothing(self):
        f = _make_field()  # zero wind everywhere
        ov = wind_overlays(f, 0, (0, 0, 10, 10), 40, 12)
        assert ov == {}

    def test_speed_sets_contrast_not_hue(self):
        from linecast.terminal.theme import contrast_ratio, theme_bg
        assert wind_color(0.0) is None
        assert wind_color(4.0) is None  # lightest breeze stays invisible
        breeze, gale = wind_color(12.0), wind_color(70.0)
        # neutral: on the bg→fg axis, both are grays (channels near-equal
        # when fg/bg are), and faster wind stands out more from the bg
        assert contrast_ratio(gale, theme_bg) > contrast_ratio(breeze,
                                                               theme_bg)
        ov = wind_overlays(_make_field(u=[[60.0]] * 4, v=[[0.0]] * 4),
                           0, (0, 0, 10, 10), 40, 12)
        assert {color for _ch, color in ov.values()} == {wind_color(60.0)}


class TestParseLayers:
    def test_aliases(self):
        assert parse_layers("temp,wind") == frozenset({"temp", "wind"})
        assert parse_layers("Temperature; W") == frozenset({"temp", "wind"})
        assert parse_layers("") == frozenset()

    def test_unknown_layer_is_an_error(self):
        assert parse_layers("temp,plasma") is None


class TestComposeUnder:
    # color mode resolves to "none" under pytest (no tty); force truecolor
    # so the tint's escape codes are observable.
    @pytest.fixture(autouse=True)
    def _truecolor(self, monkeypatch):
        monkeypatch.setattr(_color, "_COLOR_MODE", "truecolor")

    def test_under_fills_empty_cells_and_backs_braille(self):
        gw, hc = 2, 1
        radar = [[None] * gw for _ in range(hc * 2)]
        tint = (60, 40, 40)
        under = [[tint] * gw for _ in range(hc * 2)]

        class FakeBasemap:
            dots = [[0, 0x01]]
            color = [[None, (120, 150, 178)]]

        lines = compose(FakeBasemap(), radar, {}, gw, hc, under=under)
        # empty cell renders the tint as a half-block pair, braille cell
        # renders the geography glyph over a tinted background
        assert "⠁" in lines[0]
        assert f"48;2;{tint[0]};{tint[1]};{tint[2]}" in lines[0]

    def test_radar_echo_beats_under(self):
        gw, hc = 1, 1
        echo = (200, 30, 30)
        radar = [[echo], [None]]
        under = [[(60, 40, 40)], [(60, 40, 40)]]

        class FakeBasemap:
            dots = [[0]]
            color = [[None]]

        lines = compose(FakeBasemap(), radar, {}, gw, hc, under=under)
        # halfblock: top sub-pixel is the bg code, bottom (▄) the fg code —
        # echo owns the top, the tint backfills the bottom
        assert f"48;2;{echo[0]};{echo[1]};{echo[2]}" in lines[0]
        assert "38;2;60;40;40" in lines[0]

    def test_no_under_matches_previous_behavior(self):
        gw, hc = 1, 1
        radar = [[None], [None]]

        class FakeBasemap:
            dots = [[0]]
            color = [[None]]

        lines = compose(FakeBasemap(), radar, {}, gw, hc)
        assert _ANSI_RE.sub("", lines[0]) == " "


class TestSeaField:
    """The modeled sea surface temperature on the field's lattice, for
    the chip under the pointer (issue #169)."""

    def _sea(self, temp):
        from linecast.radar.layers import SeaField
        return SeaField({"lats": [10.0, 0.0], "lons": [0.0, 10.0], "temp": temp})

    def test_it_reads_between_the_points(self):
        sea = self._sea([10.0, 20.0, 10.0, 20.0])
        assert sea.sample(5.0, 5.0) == pytest.approx(15.0)
        assert sea.sample(0.0, 10.0) == pytest.approx(10.0)

    def test_the_points_with_water_speak_for_the_land(self):
        # the west side is land: off the east shore the sea is the east's
        sea = self._sea([None, 12.0, None, 14.0])
        assert sea.sample(8.0, 5.0) == pytest.approx(13.0)

    def test_a_bay_narrower_than_the_lattice_reads_its_one_corner(self):
        sea = self._sea([None, None, None, 14.0])
        assert sea.sample(5.0, 5.0) == pytest.approx(14.0)

    def test_land_has_no_reading(self):
        # the far side of a cell from its one corner of sea, and no sea at all
        sea = self._sea([None, None, None, 14.0])
        assert sea.sample(2.0, 8.0) is None
        assert self._sea([None] * 4).sample(5.0, 5.0) is None

    def test_one_request_of_the_marine_api_kept_six_hours(self, monkeypatch):
        from linecast.radar import layers
        asked = []

        def fetch(url, timeout=10):
            asked.append(url)
            return [{"current": {"sea_surface_temperature": 9.5}}] * 59 + [
                {"current": {"sea_surface_temperature": None}}]

        monkeypatch.setattr(layers, "fetch_json", fetch)
        sea = layers.fetch_sea((-71.0, 43.0, -69.0, 44.0))
        assert asked[0].startswith("https://marine-api.open-meteo.com/v1/marine?")
        assert asked[0].endswith("&current=sea_surface_temperature")
        assert len(re.search(r"latitude=([^&]*)", asked[0]).group(1).split(",")) == 60
        assert sea.sample(-70.5, 43.6) == pytest.approx(9.5)
        assert layers._SEA_TTL == 6 * 3600
        again = layers.fetch_sea((-71.0, 43.0, -69.0, 44.0))
        assert len(asked) == 1
        assert again.sample(-70.5, 43.6) == pytest.approx(9.5)

    def test_an_old_copy_does_not_stand_in_when_the_fetch_fails(self, monkeypatch):
        import os
        import time
        from linecast.radar import layers
        monkeypatch.setattr(layers, "fetch_json", lambda url, timeout=10:
                            [{"current": {"sea_surface_temperature": 9.5}}] * 60)
        bbox = (-61.0, 43.0, -59.0, 44.0)
        layers.fetch_sea(bbox)
        path = layers._cache_path("sea", layers.field_key(bbox))
        then = time.time() - 3 * 86400
        os.utime(path, (then, then))

        def down(url, timeout=10):
            raise OSError("down")

        monkeypatch.setattr(layers, "fetch_json", down)
        with pytest.raises(OSError):
            layers.fetch_sea(bbox)

    def test_a_view_across_the_antimeridian_asks_for_longitudes_in_range(
            self, monkeypatch):
        from linecast.radar import layers
        asked = []
        monkeypatch.setattr(layers, "fetch_json", lambda url, timeout=10: asked.append(url)
                            or [{"current": {"sea_surface_temperature": 27.0}}] * 60)
        layers.fetch_sea((173.7, -20.5, 185.3, -14.5))
        lons = [float(x) for x in re.search(
            r"longitude=([^&]*)", asked[0]).group(1).split(",")]
        assert all(-180 <= lon <= 180 for lon in lons)
