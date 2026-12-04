"""The radar window on the maps camera: where a place is, what is space,
and the stand-ins a moving window is drawn from."""

import pytest

from linecast import _xyz
from linecast._xyz import bbox_for
from linecast.radar import ui, window
from linecast.radar.basemap import Basemap

GW, HC = 120, 40


def cam_at(lat, lon, zoom, gw=GW, hc=HC):
    return window.camera(bbox_for(lat, lon, zoom, gw, hc), gw, hc)


class TestCamera:
    def test_a_radar_view_is_drawn_by_the_camera(self):
        cam = cam_at(58.0, -14.0, 20.0)
        assert cam is not None
        assert (cam.lat, cam.lon, cam.zoom) == pytest.approx((58.0, -14.0, 20.0))

    def test_the_flat_grid_can_be_asked_for(self, monkeypatch):
        monkeypatch.setenv("LINECAST_RADAR_FLAT", "1")
        assert cam_at(58.0, -14.0, 20.0) is None

    def test_the_centre_sample_is_the_centre(self):
        cam = cam_at(58.0, -14.0, 20.0)
        lat, lon = window.ground(cam, GW // 2, HC // 2)
        assert lat == pytest.approx(58.0, abs=20.0 / HC)
        assert lon == pytest.approx(-14.0, abs=1.0)

    def test_longitudes_are_unwrapped_about_the_centre(self):
        cam = cam_at(-17.0, 179.0, 10.0)
        row = window.grid(cam, GW, HC * 2)[HC]
        lons = [at[1] for at in row]
        assert lons == sorted(lons)          # no jump at the antimeridian
        assert lons[0] < 179.0 < lons[-1] and lons[-1] > 180.0

    def test_a_parallel_bends_away_from_the_centre_meridian(self):
        # the flat grid kept a row at one latitude; the sphere does not
        cam = cam_at(58.0, -14.0, 60.0)
        row = window.grid(cam, GW, HC * 2)[HC]
        assert row[GW // 2][0] > row[2][0] + 3.0

    def test_north_leans_toward_the_centre_meridian(self):
        cam = cam_at(58.0, -14.0, 40.0)
        assert window.north(cam, -14.0, 50.0) == pytest.approx(0.0, abs=1e-6)
        assert window.north(cam, 10.0, 58.0) < -5.0   # east of it: up-left
        assert window.north(cam, -40.0, 58.0) > 5.0   # west of it: up-right


class TestSpace:
    def test_a_regional_window_is_all_planet(self):
        assert window.space(cam_at(58.0, -14.0, 20.0)) is None

    def test_the_widest_window_has_space_at_its_corners(self):
        space = window.space(cam_at(20.0, 0.0, 120.0))
        assert space[0][0] and space[-1][-1]
        assert space[HC][GW // 2] == 0.0
        # the rim glows brightest against the disk and fades outward
        mid = space[HC]
        first = next(i for i, a in enumerate(mid) if not a)
        if first:
            assert mid[first - 1] >= mid[0]


class TestSampleGrid:
    def test_each_sample_reads_its_own_ground(self):
        colours = {(0, 0): (10, 0, 0, 255), (1, 0): (20, 0, 0, 255),
                   (0, 1): (30, 0, 0, 255), (1, 1): (40, 0, 0, 255)}

        def fetch(z, x, y):
            n = _xyz.TILE_SIZE
            return n, n, bytearray(bytes(colours[(x, y)]) * (n * n))

        grid = [[(45.0, -90.0), (45.0, 90.0), None],
                [(-45.0, -90.0), (-45.0, 90.0), (89.99, 0.0)]]
        w, h, out = _xyz.reproject_xyz(fetch, (0, 0, 1, 1), 3, 2, 1, grid=grid,
                                       ground=(-180.0, -85.0, 180.0, 85.0))
        reds = [out[i * 4] for i in range(6)]
        assert reds == [10, 20, 0, 30, 40, 0]   # space and the pole: nothing


class TestBasemap:
    def test_the_sea_is_under_the_centre_and_not_in_space(self):
        gw, hc = 100, 30
        bbox = bbox_for(58.0, -14.0, 120.0, gw, hc)
        cam = window.camera(bbox, gw, hc)
        bm = Basemap(bbox, gw, hc, cam, store=False)
        assert bm.sea[hc][gw // 2]              # the North Atlantic
        assert not bm.sea[0][0] and bm.dots[0][0] == 0   # a corner, in space
        # Greenland is land where the camera puts it
        col, row = cam.screen_cell(-42.0, 72.0)
        assert not bm.sea[row * 2][col]

    def test_cities_sit_where_the_camera_puts_them(self):
        gw, hc = 100, 30
        bbox = bbox_for(50.0, 5.0, 30.0, gw, hc)
        cam = window.camera(bbox, gw, hc)
        bm = Basemap(bbox, gw, hc, cam, store=False)
        dots = {at for at, (ch, _c) in bm.city_overlays().items() if ch == "•"}
        assert dots
        assert cam.screen_cell(2.35, 48.85) in dots   # Paris


class TestStandIn:
    @pytest.fixture(autouse=True)
    def clean(self, monkeypatch):
        monkeypatch.setattr(ui, "_held", {})
        monkeypatch.setattr(ui, "_building", [None])
        started = []

        class Thread:
            def __init__(self, target=None, **_):
                self.target = target

            def start(self):
                started.append(self.target)

        monkeypatch.setattr(ui.threading, "Thread", Thread)
        self.started = started

    def test_a_grid_in_hand_is_turned_to_a_moved_window(self):
        gw, hc = 60, 20
        here = bbox_for(50.0, 5.0, 30.0, gw, hc)
        grid = [[(x, y) for x in range(gw)] for y in range(hc * 2)]
        assert ui.standin("echo", here, gw, hc) is None
        ui.hold("echo", here, gw, hc, grid)
        there = bbox_for(50.0, 9.0, 30.0, gw, hc)
        moved = ui.standin("echo", there, gw, hc)
        assert len(moved) == hc * 2 and len(moved[0]) == gw
        # the ground at the old centre is now west of the new one
        x, y = moved[hc][gw // 2]
        assert x > gw // 2 and abs(y - hc) <= 1
        assert moved[hc][gw - 1] is None      # nothing in hand out there

    def test_a_moved_window_draws_the_basemap_in_hand_and_builds_its_own(self):
        gw, hc = 60, 20
        here = bbox_for(50.0, 5.0, 30.0, gw, hc)
        first = ui.live_basemap(here, gw, hc, window.camera(here, gw, hc))
        assert isinstance(first, Basemap) and not self.started
        there = bbox_for(50.0, 9.0, 30.0, gw, hc)
        stand = ui.live_basemap(there, gw, hc, window.camera(there, gw, hc),
                                moving=True)
        assert not isinstance(stand, Basemap)
        assert len(stand.dots) == hc and len(stand.sea) == hc * 2
        assert any(any(row) for row in stand.dots)
        assert len(self.started) == 1
        # one build at a time: a second frame does not start another
        ui.live_basemap(there, gw, hc, window.camera(there, gw, hc), moving=True)
        assert len(self.started) == 1
        self.started[0]()                      # the build lands
        assert isinstance(ui.live_basemap(there, gw, hc,
                                          window.camera(there, gw, hc)), Basemap)
