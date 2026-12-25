"""Tests for the sky overlays: subsolar point, daylight, clouds, lights."""

import time
import types

import pytest

from linecast.maps import globe_now
from linecast.terminal.scenes import Memo


class TestSubsolar:
    def test_equinox_noon_sun_over_the_meridian(self):
        # 2026-03-20 12:00 UTC — the sun stands near (0, 0)
        t = 1774008000
        lat, lon = globe_now.subsolar(t)
        assert abs(lat) < 1.5
        assert abs(lon) < 3.0  # the equation of time is small in March

    def test_june_solstice_sun_over_the_tropic(self):
        # 2026-06-21 12:00 UTC
        t = 1782043200
        lat, _lon = globe_now.subsolar(t)
        assert abs(lat - 23.4) < 1.0

    def test_evening_sun_stands_west(self):
        # 18:00 UTC puts solar noon three time zones west of Greenwich
        t = 1774008000 + 6 * 3600
        _lat, lon = globe_now.subsolar(t)
        assert -95.0 < lon < -85.0

    def test_the_sun_is_overhead_there_by_the_ephemeris(self):
        # The globe's Sun is the one sunrise is timed by: standing at
        # the subsolar point, the ephemeris puts it at the zenith. Its
        # own formula was up to a third of a degree from it.
        from datetime import datetime, timedelta, timezone
        from linecast.astro.ephemeris import sun_alt_az_deg
        start = datetime(2026, 1, 1, tzinfo=timezone.utc)
        for hours in range(0, 365 * 24, 53):
            moment = start + timedelta(hours=hours)
            lat, lon = globe_now.subsolar(moment.timestamp())
            assert -180.0 <= lon <= 180.0
            assert sun_alt_az_deg(moment, lat, lon)[0] > 89.999


class TestDaylight:
    def test_noon_night_and_space(self):
        sun = (0.0, 0.0)
        lls = [[(0.0, 0.0), (0.0, 180.0), None]]
        (day,) = globe_now.daylight(lls, sun)
        assert day[0] == 1.0
        assert day[1] == 0.0
        assert day[2] is None

    def test_the_terminator_is_a_band(self):
        sun = (0.0, 0.0)
        # the sun on the horizon: inside the twilight ramp, not a cliff
        (day,) = globe_now.daylight([[(0.0, 90.0)]], sun)
        assert 0.0 < day[0] < 1.0


class TestFlatLls:
    def test_corners_read_the_bbox(self):
        lls = globe_now.flat_lls((-10.0, 40.0, 10.0, 50.0), 4, 2)
        assert len(lls) == 2 and len(lls[0]) == 4
        lat, lon = lls[0][0]
        assert 47.5 == lat and -7.5 == lon
        lat, lon = lls[1][3]
        assert 42.5 == lat and 7.5 == lon


def _flat_canvas(alpha, size=256):
    buf = bytearray()
    for _ in range(size * size):
        buf += bytes((200, 200, 200, alpha))
    return (buf, size, size, 0, 0, size)


class TestClouds:
    def test_uniform_alpha_samples_uniformly(self):
        canvas = _flat_canvas(128)
        (row,) = globe_now.clouds([[(45.0, -70.0), None]], canvas)
        assert abs(row[0] - 128 / 255.0) < 0.01
        assert row[1] == 0.0  # space is not weather


class TestCityLights:
    def test_globe_lights_land_on_the_near_side(self):
        lights = globe_now.city_lights_globe(20.0, -30.0, 125.0, 80, 44)
        assert lights
        for (x, y), w in lights.items():
            assert 0 <= x < 80 and 0 <= y < 44
            assert 0.0 < w <= 1.0

    def test_same_view_is_served_from_the_memo(self, monkeypatch):
        monkeypatch.setattr(globe_now, "_lights_cache",
                            Memo(keep=globe_now._LIGHTS_KEEP))
        first = globe_now.city_lights_globe(20.0, -30.0, 125.0, 80, 44)
        assert globe_now.city_lights_globe(20.0, -30.0, 125.0, 80, 44) \
            is first
        for lon0 in (-31.0, -32.0, -33.0, -34.0):
            globe_now.city_lights_globe(20.0, lon0, 125.0, 80, 44)
        assert len(globe_now._lights_cache) == globe_now._LIGHTS_KEEP

    def test_the_night_side_is_the_whole_mapping_where_it_is_dark(self):
        # apply() asks a view's lights for the night side alone; what
        # it gets must be exactly the whole mapping's entries under
        # the terminator's threshold, sampled fresh rather than cut
        # from a mapping already in hand
        from linecast.maps import night_lights
        from linecast.maps.globe import geometry
        lls, zs, _rhos = geometry(20.0, -30.0, 125.0, 80, 44)
        day = globe_now.daylight(lls, (0.0, 60.0))
        levels = night_lights.load()
        fresh = globe_now.CityLights(levels, lls, 125.0 / 44, zs)
        night = fresh.under(day)
        whole = dict(globe_now.CityLights(levels, lls, 125.0 / 44, zs).items())
        want = {k: v for k, v in whole.items()
                if day[k[1]][k[0]] is not None
                and day[k[1]][k[0]] <= globe_now._LIGHTS_DAY}
        assert night == want
        assert night and len(night) < len(whole)
        # once the whole mapping is in hand it answers for the night
        # too, and apply() skips the lit ones itself
        assert fresh == whole and fresh.under(day) == whole

    def test_a_view_asked_twice_is_at_rest_and_samples_once_more(self, monkeypatch):
        # a drag frame asks its view's lights once; a view asked again
        # is being repainted where it stands, and from then on answers
        # from the whole mapping rather than sampling the night side
        # on every pointer move, toast and clock tick
        from linecast.maps import night_lights
        from linecast.maps.globe import geometry
        lls, zs, _rhos = geometry(20.0, -30.0, 125.0, 80, 44)
        day = globe_now.daylight(lls, (0.0, 60.0))
        lights = globe_now.CityLights(night_lights.load(), lls, 125.0 / 44, zs)
        real, calls = night_lights.sample, []
        monkeypatch.setattr(night_lights, "sample",
                            lambda *a, **k: calls.append(1) or real(*a, **k))
        first = lights.under(day)
        second = lights.under(day)
        third = lights.under(day)
        assert calls == [1, 1]
        assert second is third
        assert {k: v for k, v in second.items()
                if day[k[1]][k[0]] is not None
                and day[k[1]][k[0]] <= globe_now._LIGHTS_DAY} == first


class TestApply:
    def test_day_leaves_the_ground_alone(self):
        buf = [[(90, 110, 60)]]
        globe_now.apply(buf, [[1.0]], None, {})
        assert buf == [[(90, 110, 60)]]

    def test_night_dims_toward_blue(self):
        buf = [[(90, 110, 60)]]
        globe_now.apply(buf, [[0.0]], None, {})
        r, g, b = buf[0][0]
        assert r < 90 and g < 110 and b < 60
        assert b / 60 > r / 90  # the floor leans blue

    def test_clouds_whiten_the_day(self):
        buf = [[(90, 110, 60)]]
        globe_now.apply(buf, None, [[1.0]], {})
        r, g, b = buf[0][0]
        assert r > 200 and g > 200 and b > 200

    def test_night_clouds_stay_faintly_visible(self):
        clear = [[(90, 110, 60)]]
        cloudy = [[(90, 110, 60)]]
        globe_now.apply(clear, [[0.0]], [[0.0]], {})
        globe_now.apply(cloudy, [[0.0]], [[1.0]], {})
        assert sum(cloudy[0][0]) > sum(clear[0][0])

    def test_city_burns_through_the_night(self):
        buf = [[(20, 25, 35)]]
        globe_now.apply(buf, [[0.0]], None, {(0, 0): 1.0})
        r, g, b = buf[0][0]
        assert r > 150 and r > b  # warm, not blue

    def test_a_higher_night_floor_keeps_more_of_the_ground(self):
        # the street planet's night: no lights to carry it, so the two
        # fills have to survive the dark themselves
        default = [[(90, 110, 60)]]
        street = [[(90, 110, 60)]]
        globe_now.apply(default, [[0.0]], None, {})
        globe_now.apply(street, [[0.0]], None, {},
                         night=globe_now.NIGHT_STREET)
        assert sum(street[0][0]) > sum(default[0][0])
        assert sum(street[0][0]) < 90 + 110 + 60  # still night

    def test_the_street_floor_keeps_land_off_sea(self):
        # what the floor is for: a dark grey land and a black sea stay
        # two different colours after the terminator passes
        land, sea = [[(58, 62, 72)]], [[(7, 9, 14)]]
        for buf in (land, sea):
            globe_now.apply(buf, [[0.0]], None, {},
                             night=globe_now.NIGHT_STREET)
        assert sum(land[0][0]) - sum(sea[0][0]) > 30

    def test_daylit_city_stays_dark(self):
        buf = [[(90, 110, 60)]]
        globe_now.apply(buf, [[1.0]], None, {(0, 0): 1.0})
        assert buf == [[(90, 110, 60)]]

    def test_none_pixels_survive(self):
        buf = [[None, (90, 110, 60)]]
        globe_now.apply(buf, [[0.0, 0.0]], [[0.5, 0.5]], {(0, 0): 1.0})
        assert buf[0][0] is None


class TestRefresh:
    def _index(self, paths, ago=0):
        return {"host": "https://example.invalid",
                "satellite": {"infrared": [{"time": time.time() - ago, "path": p}
                                           for p in paths]}}

    TILE = (256, 256, bytearray((255, 255, 255, 200) * (256 * 256)))

    def _serve(self, monkeypatch, down=()):
        """Tiles from a fake server, those in `down` failing; what was asked."""
        asked = []

        def fetch_tile(prov, host, path, z, x, y, timeout=15):
            asked.append((z, x, y))
            return None if (z, x, y) in down else b"png"

        monkeypatch.setattr(globe_now.tiles, "fetch_tile", fetch_tile)
        monkeypatch.setattr(globe_now, "decode_rgba", lambda data: self.TILE)
        return asked

    def test_new_frame_stitches_and_repeat_is_free(self, monkeypatch):
        tiles = globe_now.tiles
        monkeypatch.setattr(globe_now, "_cloud",
                            {"stamp": None, "canvas": None, "checked": 0.0})
        monkeypatch.setattr(tiles, "fetch_index",
                            lambda prov, timeout=15: self._index(["/v2/s/1"]))
        asked = self._serve(monkeypatch)
        assert globe_now.refresh(130.0, 208) is True
        assert globe_now.peek() is not None
        assert not globe_now.stale()
        del asked[:]
        assert globe_now.refresh(130.0, 208) is False
        assert asked == []

    def test_clouds_from_hours_ago_are_not_the_sky_now(self, monkeypatch):
        tiles = globe_now.tiles
        hours = [7]
        monkeypatch.setattr(globe_now, "_cloud",
                            {"stamp": None, "canvas": None, "checked": 0.0})
        monkeypatch.setattr(tiles, "fetch_index", lambda prov, timeout=15:
                            self._index(["/v2/s/1"], ago=hours[0] * 3600))
        asked = self._serve(monkeypatch)
        assert globe_now.refresh(130.0, 208) is False
        assert asked == [] and globe_now.peek() is None
        hours[0] = 2
        assert globe_now.refresh(130.0, 208) is True
        assert globe_now.peek() is not None
        # and a canvas kept through a long failure goes the same way
        later = time.time() + 5 * 3600
        monkeypatch.setattr(globe_now, "time", types.SimpleNamespace(time=lambda: later))
        assert globe_now.peek() is None

    def test_a_missing_tile_is_asked_for_again_alone_and_pasted_in(self, monkeypatch):
        # the canvas kept its hole under the frame's stamp until the
        # mosaic's next frame: a tile that timed out was never asked again
        tiles = globe_now.tiles
        monkeypatch.setattr(globe_now, "_cloud",
                            {"stamp": None, "canvas": None, "checked": 0.0, "failures": 0})
        now = [1000.0]
        monkeypatch.setattr(globe_now, "time", types.SimpleNamespace(time=lambda: now[0]))
        monkeypatch.setattr(tiles, "fetch_index",
                            lambda prov, timeout=15: self._index(["/v2/s/1"]))
        down = {(1, 1, 0)}
        asked = self._serve(monkeypatch, down)
        assert globe_now.refresh(130.0, 208) is True
        first = globe_now.peek()
        buf, cw = first[0], first[1]
        assert buf[(10 * cw + 300) * 4 + 3] == 0        # the hole, in tile (1, 0)
        # asked again on the failed scene's schedule while it stays away
        for wait in (2.0, 4.0, 8.0):
            now[0] += wait - 0.1
            assert not globe_now.stale()
            now[0] += 0.2
            assert globe_now.stale()
            del asked[:]
            assert globe_now.refresh(130.0, 208) is False
            assert asked == [(1, 1, 0)]
            assert globe_now.peek() is first
        down.clear()
        now[0] += 16.1
        assert globe_now.stale()
        del asked[:]
        assert globe_now.refresh(130.0, 208) is True
        assert asked == [(1, 1, 0)]
        mended = globe_now.peek()
        assert mended is not first and first[0][(10 * cw + 300) * 4 + 3] == 0
        assert mended[0][(10 * cw + 300) * 4 + 3] == 200
        # whole now, so trusted as a read index is
        now[0] += 60.0
        assert not globe_now.stale()
        del asked[:]
        assert globe_now.refresh(130.0, 208) is False
        assert asked == []

    def test_a_torn_tile_is_dropped_so_the_mend_can_fetch_it(self, monkeypatch):
        tiles = globe_now.tiles
        monkeypatch.setattr(globe_now, "_cloud",
                            {"stamp": None, "canvas": None, "checked": 0.0, "failures": 0})
        monkeypatch.setattr(tiles, "fetch_index",
                            lambda prov, timeout=15: self._index(["/v2/s/1"]))
        self._serve(monkeypatch)
        monkeypatch.setattr(globe_now, "decode_rgba",
                            lambda data: (_ for _ in ()).throw(ValueError("torn")))
        dropped = []
        monkeypatch.setattr(tiles, "discard_tile", lambda prov, path, z, x, y:
                            dropped.append((path, z, x, y)))
        globe_now.refresh(130.0, 208)
        assert sorted(dropped) == [("/v2/s/1", 1, x, y) for x in (0, 1) for y in (0, 1)]

    def test_no_satellite_section_keeps_calm(self, monkeypatch):
        tiles = globe_now.tiles
        monkeypatch.setattr(globe_now, "_cloud",
                            {"stamp": None, "canvas": None, "checked": 0.0})
        monkeypatch.setattr(tiles, "fetch_index",
                            lambda prov, timeout=15: {"host": "h"})
        assert globe_now.refresh(130.0, 208) is False
        assert globe_now.peek() is None


    def test_an_unreadable_index_is_asked_again_later_each_time(
            self, monkeypatch):
        # with no copy on disk the globe asked on every frame it drew:
        # 53 index requests in 2 s of a spinning `--view now`
        tiles = globe_now.tiles
        monkeypatch.setattr(globe_now, "_cloud",
                            {"stamp": None, "canvas": None, "checked": 0.0,
                             "failures": 0})
        now = [1000.0]
        monkeypatch.setattr(globe_now, "time",
                            types.SimpleNamespace(time=lambda: now[0]))
        asked = []

        def down(prov, timeout=15):
            asked.append(1)
            raise OSError("HTTP 503")

        monkeypatch.setattr(tiles, "fetch_index", down)
        for wait in (2.0, 4.0, 8.0):
            assert globe_now.stale()
            with pytest.raises(OSError):
                globe_now.refresh(130.0, 208)
            now[0] += wait - 0.1
            assert not globe_now.stale()
            now[0] += 0.2
        assert asked == [1, 1, 1]
        monkeypatch.setattr(tiles, "fetch_index",
                            lambda prov, timeout=15: self._index([]))
        assert globe_now.refresh(130.0, 208) is False
        now[0] += 60.0
        assert not globe_now.stale()      # a read index is trusted again

    def test_the_loader_waits_out_the_hold(self, monkeypatch):
        from linecast.maps import loaders
        monkeypatch.setattr(globe_now, "_cloud",
                            {"stamp": None, "canvas": None,
                             "checked": globe_now.time.time(), "failures": 1})
        monkeypatch.setattr(loaders._live, "_running", True)
        started = []
        monkeypatch.setattr(loaders, "threading", types.SimpleNamespace(
            Thread=lambda **k: started.append(k)))
        for _ in range(30):
            assert loaders._get_clouds(130.0, 40, True) is None
        assert started == []


class TestPolarCap:
    def _cover(self, north=1.0, south=0.0):
        """Ring cover: a solid deck up north, clear skies down south."""
        n = [north] * globe_now._CAP_SECT
        s = [south] * globe_now._CAP_SECT
        return {True: (n, north), False: (s, south)}

    def test_clouds_fill_the_cap_and_fade_at_the_edge(self, monkeypatch):
        monkeypatch.setitem(globe_now._cloud, "cover", self._cover())
        monkeypatch.setitem(globe_now._cloud, "white", None)
        canvas = (bytes(4 * 4 * 4), 4, 4, 0, 0, 4)  # empty mosaic
        lls = [[(85.0, 0.0), (66.5, 0.0), (-85.0, 0.0), None]]
        out = globe_now.clouds(lls, canvas)
        assert out[0][0] > 0.35     # deep in the cloudy cap: a deck
        assert out[0][1] == 0.0     # equatorward of the seeding: untouched
        assert out[0][2] == 0.0     # the clear hemisphere stays clear
        assert out[0][3] == 0.0     # off the disk

    def test_no_measure_leaves_the_mosaic_alone(self, monkeypatch):
        monkeypatch.setitem(globe_now._cloud, "cover", None)
        canvas = (bytes(4 * 4 * 4), 4, 4, 0, 0, 4)
        out = globe_now.clouds([[(85.0, 0.0)]], canvas)
        assert out[0][0] == 0.0

    def test_the_deck_is_billowed_not_flat(self, monkeypatch):
        # a solid deck must not paint one flat sheet: the noise gives
        # it grain, held under the mosaic's own white
        monkeypatch.setitem(globe_now._cloud, "cover", self._cover())
        monkeypatch.setitem(globe_now._cloud, "white", 0.6)
        canvas = (bytes(4 * 4 * 4), 4, 4, 0, 0, 4)
        lls = [[(80.0, -180.0 + k * 1.7) for k in range(200)]]
        (row,) = globe_now.clouds(lls, canvas)
        assert max(row) - min(row) > 0.1
        assert max(row) <= 0.6 * 1.25 + 1e-9
        assert min(row) > 0.0

    def test_a_clear_ring_keeps_its_cap_clear(self, monkeypatch):
        # the noise invents texture, never cloud where the ring is dark
        monkeypatch.setitem(globe_now._cloud, "cover",
                            self._cover(north=0.0))
        canvas = (bytes(4 * 4 * 4), 4, 4, 0, 0, 4)
        lls = [[(74.0 + k % 15, -180.0 + k * 3.7) for k in range(100)]]
        (row,) = globe_now.clouds(lls, canvas)
        assert max(row) == 0.0

    def test_the_cap_continues_the_ring_sector_by_sector(self, monkeypatch):
        # a cloudy west and a clear east, and the cap follows each
        half = globe_now._CAP_SECT // 2
        ring = [1.0] * half + [0.0] * half
        monkeypatch.setitem(globe_now._cloud, "cover",
                            {True: (ring, 0.5), False: (ring, 0.5)})
        monkeypatch.setitem(globe_now._cloud, "white", 0.6)
        canvas = (bytes(4 * 4 * 4), 4, 4, 0, 0, 4)
        cloudy = [[(75.0, -90.0 + k * 0.7) for k in range(100)]]
        clear = [[(75.0, 90.0 + k * 0.7) for k in range(100)]]
        (cl,) = globe_now.clouds(cloudy, canvas)
        (cr,) = globe_now.clouds(clear, canvas)
        assert sum(cl) / len(cl) > 0.3
        assert max(cr) == 0.0

    def test_noise_is_stable_and_bounded(self):
        tab = globe_now._noise_grid()
        assert len(tab) == globe_now._NOISE_ROWS * globe_now._NOISE_COLS
        assert min(tab) >= 0.0 and max(tab) <= 1.0
        assert globe_now._noise_grid() is tab

    def test_the_sphere_noise_has_no_antimeridian_seam(self):
        assert abs(globe_now._fbm(80.0, -180.0)
                   - globe_now._fbm(80.0, 180.0)) < 1e-6

    def test_the_pole_wears_billows_not_a_pinch(self):
        # every point within a tenth of a degree of the pole is nearly
        # the same point in space, so the noise must nearly agree —
        # the failure mode this guards is a texture anchored to the
        # graticule, whose longitudes pinch to slivers at 90°
        vals = [globe_now._fbm(89.9, -180.0 + k * 10.0)
                for k in range(36)]
        assert max(vals) - min(vals) < 0.15

    def test_white_follows_the_mosaic(self):
        size = 256
        cloudy = (bytearray(bytes((200, 200, 200, 180)) * size * size),
                  size, size, 0, 0, size)
        w = globe_now._mosaic_white(cloudy)
        assert abs(w - 180 / 255.0) < 0.02
        empty = (bytearray(size * size * 4), size, size, 0, 0, size)
        assert globe_now._mosaic_white(empty) is None

    def test_ring_cover_reads_the_band(self):
        size = 256
        cloudy = (bytearray(bytes((200, 200, 200, 180)) * size * size),
                  size, size, 0, 0, size)
        cover = globe_now._ring_cover(cloudy, 180 / 255.0)
        for northern in (True, False):
            sectors, mean = cover[northern]
            assert len(sectors) == globe_now._CAP_SECT
            assert all(abs(s - 1.0) < 1e-6 for s in sectors)
            assert abs(mean - 1.0) < 1e-6
        empty = (bytearray(size * size * 4), size, size, 0, 0, size)
        assert globe_now._ring_cover(empty, 0.7)[True][1] == 0.0


class TestInkDusk:
    def test_ink_fades_by_the_fills_night_factor(self):
        # a 2x2-cell view: left column at the subsolar point (noon),
        # right column at its antipode (night); space on the top row
        sun = (0.0, 0.0)
        lls = [[None, None], [None, None],
               [(0.0, 0.0), (0.0, 180.0)], [(0.0, 0.0), (0.0, 180.0)]]
        night = (0.5, 0.5, 0.5)
        dusk = globe_now.ink_dusk(lls, sun, night, 2, 2)
        assert dusk[0] == [None, None]           # space is not dark
        assert dusk[1][0] is None                # noon keeps the ink
        assert dusk[1][1] == (0.5, 0.5, 0.5)     # night takes the floor
        assert globe_now.dim_ink((100, 140, 180), dusk[1][1]) == (50, 70, 90)
        assert globe_now.dim_ink((100, 140, 180), None) == (100, 140, 180)
        assert globe_now.dim_ink(None, dusk[1][1]) is None


# daylight() as it stood before its inner loop was written out: the
# reference the fast ramp has to agree with.
def _daylight_longhand(lls, sun):
    import math
    sin_d = math.sin(math.radians(sun[0]))
    cos_d = math.cos(math.radians(sun[0]))
    out = []
    for row in lls:
        o = []
        for ll in row:
            if ll is None:
                o.append(None)
                continue
            phi = math.radians(ll[0])
            cos_z = (math.sin(phi) * sin_d + math.cos(phi) * cos_d
                     * math.cos(math.radians(ll[1] - sun[1])))
            elev = math.degrees(math.asin(max(-1.0, min(1.0, cos_z))))
            t = max(0.0, min(1.0, (elev + 9.0) / 12.0))
            o.append(t * t * (3.0 - 2.0 * t))
        out.append(o)
    return out


class TestDaylightIsUnchanged:
    SUNS = [(0.0, 0.0), (23.44, 120.0), (-23.44, -75.0), (10.0, 179.5),
            (0.0, -180.0)]

    @staticmethod
    def _same(lls, sun):
        for want, got in zip(_daylight_longhand(lls, sun),
                             globe_now.daylight(lls, sun)):
            for a, b in zip(want, got):
                assert (a is None) == (b is None)
                if a is not None:
                    assert abs(a - b) < 1e-9

    def test_the_globe_grid_matches_the_long_way(self):
        from linecast.maps import globe
        for lat0, lon0 in ((20.0, -30.0), (-60.0, 140.0), (89.0, 0.0)):
            lls, _zs, _rhos = globe.geometry(lat0, lon0, 125.0, 60, 40)
            for sun in self.SUNS:
                self._same(lls, sun)

    def test_the_flat_grid_matches_the_long_way(self):
        lls = globe_now.flat_lls((-40.0, -20.0, 60.0, 55.0), 60, 40)
        for sun in self.SUNS:
            self._same(lls, sun)

    def test_the_whole_ramp_is_walked_end_to_end(self):
        # a meridian of samples through the terminator: night, the
        # twilight band itself, and full day, at a tenth of a degree
        sun = (0.0, 0.0)
        lls = [[(0.0, 80.0 + k * 0.1) for k in range(300)]]
        self._same(lls, sun)
        (day,) = globe_now.daylight(lls, sun)
        assert day[0] == 1.0 and day[-1] == 0.0
        assert any(0.0 < d < 1.0 for d in day)
