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


class TestFarSide:
    def test_a_view_opposite_a_continent_keeps_its_sea(self):
        # Fiji's antipode is in Mali: Africa, laid out round the outside
        # of the disk, encloses everything but itself
        gw, hc = 80, 22
        bbox = bbox_for(-17.0, 179.0, 8.0, gw, hc)
        bm = Basemap(bbox, gw, hc, window.camera(bbox, gw, hc), store=False)
        wet = sum(map(sum, bm.sea)) / (gw * hc * 2)
        assert wet > 0.9

    def test_a_whole_disk_opposite_a_continent_is_mostly_sea(self):
        gw, hc = 100, 30
        bbox = bbox_for(-40.0, -110.0, 120.0, gw, hc)   # the South Pacific
        cam = window.camera(bbox, gw, hc)
        bm = Basemap(bbox, gw, hc, cam, store=False)
        col, row = cam.screen_cell(-110.0, -40.0)
        assert bm.sea[row * 2][col]
        col, row = cam.screen_cell(-65.0, -35.0)          # Argentina
        assert not bm.sea[row * 2][col]


class TestRough:
    @pytest.mark.parametrize("zoom", [120.0, 40.0])
    def test_a_rough_build_is_the_same_picture_to_a_dot(self, zoom):
        gw, hc = 100, 30
        bbox = bbox_for(45.0, -30.0, zoom, gw, hc)
        cam = window.camera(bbox, gw, hc)
        full = Basemap(bbox, gw, hc, cam, store=False)
        rough = Basemap(bbox, gw, hc, cam, store=False, rough=True)
        assert rough.rough and not full.rough
        differ = sum(a != b for fr, rr in zip(full.sea, rough.sea)
                     for a, b in zip(fr, rr))
        assert differ < gw * hc * 2 * 0.02
        inked = sum(1 for row in full.dots for v in row if v)
        kept = sum(1 for fr, rr in zip(full.dots, rough.dots)
                   for a, b in zip(fr, rr) if a and b)
        assert kept > inked * 0.6

    def test_a_close_view_is_not_thinned(self):
        gw, hc = 100, 30
        bbox = bbox_for(60.0, 10.0, 2.0, gw, hc)
        cam = window.camera(bbox, gw, hc)
        if cam is None:
            pytest.skip("flat at this size")
        full = Basemap(bbox, gw, hc, cam, store=False)
        rough = Basemap(bbox, gw, hc, cam, store=False, rough=True)
        assert rough.dots == full.dots and rough.sea == full.sea


class TestStandIn:
    @pytest.fixture(autouse=True)
    def clean(self, monkeypatch):
        from linecast.radar import basemap
        from linecast.terminal.scenes import Memo
        monkeypatch.setattr(ui, "_held", {})
        monkeypatch.setattr(ui, "_building", [None])
        monkeypatch.setattr(ui, "_rough", [None])
        monkeypatch.setattr(ui, "_basemap_cache", Memo(keep=3))
        monkeypatch.setattr(basemap, "_GEOMETRY", (None, None))
        started, args = [], []

        class Thread:
            def __init__(self, target=None, args=(), **_):
                self.target, self.args = target, args

            def start(self):
                started.append(self.target)
                args.append(self.args)

        monkeypatch.setattr(ui.threading, "Thread", Thread)
        self.started, self.args = started, args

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

    def test_a_window_in_motion_is_drawn_rough_and_built_at_rest(self):
        gw, hc = 60, 20
        here = bbox_for(50.0, 5.0, 30.0, gw, hc)
        # the first frame waits for the full build, and the data is
        # thinned behind it for the frames in motion to come
        first = ui.live_basemap(here, gw, hc, window.camera(here, gw, hc))
        assert isinstance(first, Basemap) and not first.rough
        assert len(self.started) == 1
        self.started.pop()(*self.args.pop())
        there = bbox_for(50.0, 9.0, 30.0, gw, hc)
        cam = window.camera(there, gw, hc)
        moving = ui.live_basemap(there, gw, hc, cam, moving=True)
        assert moving.rough and not self.started   # nothing built behind it
        assert len(moving.dots) == hc and len(moving.sea) == hc * 2
        assert any(any(row) for row in moving.dots)
        # at rest the same picture stays up while the window's own is built
        assert ui.live_basemap(there, gw, hc, cam) is moving
        assert len(self.started) == 1
        # one build at a time: a second frame does not start another
        ui.live_basemap(there, gw, hc, cam)
        assert len(self.started) == 1
        self.started[0]()                      # the build lands
        landed = ui.live_basemap(there, gw, hc, cam)
        assert isinstance(landed, Basemap) and not landed.rough
