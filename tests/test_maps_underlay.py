"""The planet drawn under a flat view that has outrun its ground.

What has to hold is that it is the same planet the camera shows: the
dots land where `globe.geometry` puts them, in either hemisphere, over
the antimeridian and for a window panned off its eye; that a shore
closer in than the texture's own texels is a line and not a staircase;
and that the last real view lies on top of it, in register, wherever it
still reaches.
"""

import math
import os
from array import array

import pytest

from linecast._xyz import bbox_for
from linecast.maps import globe as _globe
from linecast.maps import globe_texture as gt
from linecast.maps import underlay
from linecast.maps import view as maps
from linecast.maps import worker
from linecast.terminal import live as _live
from linecast.terminal.braille import dot_rows

GW, HC = 60, 20
WATER, GROUND = (0, 0, 200), (0, 200, 0)


def _planet(wet, z=2, register="terrain"):
    """A texture of the planet `wet(lat, lon)` describes: water blue and
    land green, on the grids a bake at `z` has."""
    def rows(w, h, of):
        return [bytes(of(90.0 - (y + 0.5) * 180.0 / h,
                         (x + 0.5) * 360.0 / w - 180.0) for x in range(w))
                for y in range(h)]

    mw, mh = 256 << z, 128 << z
    mask = gt._BytePlane(rows(mw, mh, lambda la, lo: gt.SAMPLED | (
        gt.WATER if wet(la, lo) else 0)))
    w, h = mw // 2, mh // 2
    planes = [gt._BytePlane(rows(w, h, lambda la, lo, i=i: (
        WATER if wet(la, lo) else GROUND)[i])) for i in range(3)]
    level = gt.Level(w, h, *planes, gt._ShortPlane([array("h", [0]) * w] * h),
                     gt._BytePlane([bytes(w)] * h))
    return gt.Texture(z, register, mask, mw, mh, (level,))


def _squares(lat, lon):
    """Ten degree squares, wet and dry by turns."""
    return (math.floor(lat / 10.0) + math.floor(lon / 10.0)) % 2 == 0


@pytest.fixture(scope="module")
def squares():
    return _planet(_squares)


@pytest.fixture(autouse=True)
def _nothing_in_hand():
    gt.clear()
    maps._last_terrain[0] = maps._last_street[0] = None
    yield
    gt.clear()
    maps._last_terrain[0] = maps._last_street[0] = None


class TestTheCamerasOwnGround:
    @pytest.mark.parametrize("lat, lon, zoom, eye", [
        (0.0, 5.0, 30.0, None),
        (47.0, 5.0, 30.0, None),
        (-47.0, 5.0, 30.0, None),
        (47.0, 178.0, 30.0, None),
        (70.0, -179.0, 12.0, None),
        (47.0, 5.0, 14.0, (43.0, -2.0)),
        (-33.0, 12.0, 14.0, (-36.0, 20.0)),
    ])
    @pytest.mark.parametrize("flat", [None, (WATER, GROUND)])
    def test_every_sub_pixel_is_the_ground_under_it(self, squares, lat, lon,
                                                    zoom, eye, flat):
        cam = _globe.Camera(lat, lon, zoom, GW, HC, eye)
        assert cam.local_tiles
        fills, _coast = underlay.draw(squares, cam, flat)
        assert (len(fills), len(fills[0])) == (HC * 2, GW)
        lls = cam.geometry(GW, HC * 2)[0]
        reach = 2.0 * zoom / (HC * 2) + 180.0 / 256
        seen = wrong = 0
        for row, ll_row in zip(fills, lls):
            for ink, (la, lo) in zip(row, ll_row):
                # nearer a square's edge than a sub-pixel or two, or a
                # texel, either answer is a fair one
                if (abs(la - round(la / 10) * 10) < reach
                        or abs(lo - round(lo / 10) * 10)
                        * math.cos(math.radians(la)) < reach):
                    continue
                seen += 1
                wrong += ink != (WATER if _squares(la, lo) else GROUND)
        assert seen > 200
        assert wrong == 0

    def test_the_coast_is_the_edge_of_the_water(self, squares):
        cam = _globe.Camera(47.0, 5.0, 30.0, GW, HC)
        _fills, coast = underlay.draw(squares, cam, (WATER, GROUND))
        lls = cam.geometry(GW * 2, HC * 4)[0]
        lit = [(y, x) for y, row in enumerate(dot_rows(coast, GW, HC))
               for x, on in enumerate(row) if on]
        assert len(lit) > 200
        for y, x in lit:
            la, lo = lls[y][x]
            off = min(abs(la - round(la / 10) * 10),
                      abs(lo - round(lo / 10) * 10) * math.cos(math.radians(la)))
            assert off < 2.5 * 30.0 / (HC * 4) + 0.5


class TestCloseIn:
    def test_a_slanting_shore_is_a_line_and_not_a_staircase(self):
        tex = _planet(lambda la, lo: la + lo > 40.0)
        cam = _globe.Camera(20.0, 20.0, 3.0, GW, HC)
        texel = 180.0 / tex.mask_h
        assert texel > 8 * cam.zoom / (HC * 4)      # eight dots and more
        _fills, coast = underlay.draw(tex, cam, (WATER, GROUND))
        lls = cam.geometry(GW * 2, HC * 4)[0]
        offs = [(la + lo - 40.0) / math.sqrt(2)
                for row, ll in zip(dot_rows(coast, GW, HC), lls)
                for on, (la, lo) in zip(row, ll) if on]
        assert len(offs) > 40
        # a staircase of texels would wander by seven tenths of one
        assert max(offs) - min(offs) < texel / 4

    def test_colours_run_into_one_another(self):
        tex = _planet(lambda la, lo: lo > 20.0)
        cam = _globe.Camera(0.0, 20.0, 2.0, GW, HC)
        fills, _coast = underlay.draw(tex, cam)
        row = [px[2] for px in fills[HC]]
        assert row == sorted(row) and len(set(row)) > 5

    def test_a_window_inside_one_texel_is_drawn(self):
        tex = _planet(lambda la, lo: False)
        fills, coast = underlay.draw(tex, _globe.Camera(43.0, 9.0, 0.01, GW, HC))
        assert {px for row in fills for px in row} == {GROUND}
        assert not any(map(any, coast))


def _terrain_view(lat, lon, zoom, ink, gw=GW, hc=HC):
    """A terrain view in hand, one flat colour and all coast."""
    return (bbox_for(lat, lon, zoom, gw, hc), gw, hc,
            [[ink] * gw for _ in range(hc * 2)], [[0xFF] * gw for _ in range(hc)],
            None, None, None, None, None, None, None)


class TestTheLastViewOnTop:
    INK = (9, 9, 9)

    def _stand_in(self, prev, lat, lon, zoom):
        return maps._terrain_stand_in(
            prev, bbox_for(lat, lon, zoom, GW, HC), GW, HC, False)

    def test_a_zoom_out_is_painted_to_the_edges(self, monkeypatch, squares):
        monkeypatch.setattr(gt, "finest", lambda _r: squares)
        prev = _terrain_view(45.0, 5.0, 5.0, self.INK)
        fill, coast, _rivers, _borders = self._stand_in(prev, 45.0, 5.0, 10.0)
        inks = {px for row in fill for px in row}
        assert self.INK in inks and maps.BG_PRIMARY not in inks
        held = [(y, x) for y, row in enumerate(fill)
                for x, px in enumerate(row) if px == self.INK]
        # the middle half of it, both ways
        assert min(held) == (HC // 2, GW // 4)
        assert max(held) == (HC * 3 // 2 - 1, GW * 3 // 4 - 1)
        assert coast[HC // 2][GW // 2] == 0xFF

    def test_it_lies_where_the_camera_puts_it(self, monkeypatch, squares):
        # a flight's view of where it left, far enough over that the
        # linear map is cells away from the ground drawn round it
        monkeypatch.setattr(gt, "finest", lambda _r: squares)
        prev = _terrain_view(45.0, 0.0, 6.0, self.INK)
        cam = _globe.Camera(41.0, 14.0, 24.0, GW, HC)
        fill, *_rest = self._stand_in(prev, cam.lat, cam.lon, cam.zoom)
        held = [(y, x) for y, row in enumerate(fill)
                for x, px in enumerate(row) if px == self.INK]
        col, row = cam.cell(0.0, 45.0)
        assert sum(x for _y, x in held) / len(held) + 0.5 == pytest.approx(col, abs=1)
        assert (sum(y for y, _x in held) / len(held) + 0.5) / 2 == pytest.approx(row, abs=1)

    def test_its_lines_stop_where_its_ground_does(self, monkeypatch, squares):
        monkeypatch.setattr(gt, "finest", lambda _r: squares)
        prev = list(_terrain_view(45.0, 5.0, 5.0, self.INK))
        prev[5] = maps._ShiftedLayer([[0xFF] * GW for _ in range(HC)],
                                     [[(4, 4, 4)] * GW for _ in range(HC)])
        fill, _coast, rivers, _borders = self._stand_in(
            tuple(prev), 45.0, 5.0, 9.3)
        lit = {(y, x) for y, row in enumerate(rivers.dots)
               for x, on in enumerate(row) if on}
        held = {(y // 2, x) for y, row in enumerate(fill)
                for x, px in enumerate(row) if px == self.INK}
        assert lit and lit <= held

    def test_shrunk_to_a_patch_it_is_dropped(self, monkeypatch, squares):
        monkeypatch.setattr(gt, "finest", lambda _r: squares)
        prev = _terrain_view(45.0, 5.0, 1.0, self.INK)
        for zoom, kept in ((6.0, True), (12.0, False)):
            fill, *_rest = self._stand_in(prev, 45.0, 5.0, zoom)
            assert (self.INK in {px for row in fill for px in row}) is kept

    def test_a_window_it_fills_asks_for_no_planet(self, monkeypatch):
        monkeypatch.setattr(gt, "finest", lambda _r: pytest.fail("asked"))
        prev = _terrain_view(45.0, 5.0, 10.0, self.INK)
        fill, *_rest = self._stand_in(prev, 45.0, 5.0, 5.0)
        assert {px for row in fill for px in row} == {self.INK}

    def test_a_view_that_was_the_planet_gives_way_to_it(self, monkeypatch, squares):
        # a flight coming down off the globe: its last frame out there
        # covers the window, and is the texture at a coarser pitch
        monkeypatch.setattr(gt, "finest", lambda _r: squares)
        prev = _terrain_view(45.0, 5.0, 60.0, self.INK)
        fill, *_rest = self._stand_in(prev, 45.0, 5.0, 20.0)
        assert self.INK not in {px for row in fill for px in row}

    def test_with_nothing_baked_it_is_carried_as_it_was(self, monkeypatch):
        monkeypatch.setattr(gt, "finest", lambda _r: None)
        prev = _terrain_view(45.0, 5.0, 5.0, self.INK)
        fill, *_rest = self._stand_in(prev, 45.0, 5.0, 10.0)
        assert fill[0][0] == maps.BG_PRIMARY
        assert self._stand_in(None, 45.0, 5.0, 10.0) is None

    def test_a_map_opening_close_in_waits_for_its_own_ground(
            self, monkeypatch, squares):
        monkeypatch.setattr(gt, "finest", lambda _r: squares)
        texel = 180.0 / squares.mask_h
        assert self._stand_in(None, 45.0, 5.0, texel) is None
        assert self._stand_in(None, 45.0, 5.0, texel * 4) is not None

    def test_the_street_map_paints_it_in_its_own_inks(self, monkeypatch, squares):
        monkeypatch.setattr(gt, "finest", lambda _r: squares)
        monkeypatch.setattr(maps.style, "palette", lambda: {
            "water": (1, 1, 1), "ground": (2, 2, 2), "coast": (3, 3, 3)})
        layer = maps._ShiftedLayer([[0xFF] * GW for _ in range(HC)],
                                   [[(4, 4, 4)] * GW for _ in range(HC)])
        prev = (bbox_for(45.0, 5.0, 5.0, GW, HC), GW, HC,
                [[self.INK] * GW for _ in range(HC * 2)], layer, {}, None)
        fills, lines = maps._street_stand_in(
            prev, bbox_for(45.0, 5.0, 15.0, GW, HC), GW, HC, False, (2, 2, 2))
        assert {px for row in fills for px in row} == {
            (1, 1, 1), (2, 2, 2), self.INK}
        assert lines.color[0][0] == (3, 3, 3)
        assert lines.color[HC // 2][GW // 2] == (4, 4, 4)
        assert lines.dots[HC // 2][GW // 2] == 0xFF


class TestTheTextureInHand:
    def _have(self, z, register):
        tex = _planet(lambda la, lo: False, z=0)._replace(z=z, register=register)
        gt._texture_cache.put(gt._key(z, register), tex)
        return tex

    def test_the_finest_there_is(self):
        assert gt.finest("terrain") is None
        self._have(1, "terrain")
        best = self._have(2, "terrain")
        assert gt.finest("terrain") is best

    def test_the_street_map_makes_do_with_terrains(self):
        tex = self._have(3, "terrain")
        assert gt.finest("street") is tex
        gt.clear()
        self._have(3, "street")
        assert gt.finest("terrain") is None

    def test_nothing_is_fetched_off_the_live_loop(self, monkeypatch):
        monkeypatch.setattr(gt, "_fetch_for_flight",
                            lambda r: pytest.fail("fetched"))
        assert not _live.running()
        gt.finest("terrain")

    def _fetch(self, monkeypatch, register, on_disk=()):
        class Now:
            def __init__(self, target, **_k):
                self.start = target
        built = []

        def texture(z, reg):
            return _planet(lambda la, lo: False, z=0)._replace(z=z, register=reg)

        def build(z, reg, _key):
            built.append((z, reg))
            return texture(z, reg)
        monkeypatch.setattr(gt.threading, "Thread", Now)
        monkeypatch.setattr(gt, "_load", lambda z, reg: (
            texture(z, reg) if (z, reg) in on_disk else None))
        monkeypatch.setattr(gt, "_nudge_repaint", lambda: None)
        monkeypatch.setattr(gt, "_build", build)
        gt._fetch_for_flight(register)
        assert not gt._pending
        return built

    def test_a_flight_bakes_the_middle_level_and_no_finer(self, monkeypatch):
        assert self._fetch(monkeypatch, "terrain") == [(2, "terrain")]
        assert gt.finest("terrain").z == 2

    @pytest.mark.parametrize("kept", [(3, "street"), (3, "terrain"),
                                      (2, "terrain")])
    def test_what_is_on_disk_already_will_do(self, monkeypatch, kept):
        assert self._fetch(monkeypatch, "street", {kept}) == []
        tex = gt.finest("street")
        assert (tex.z, tex.register) == kept
        assert gt._texture_cache.get(gt._key(*kept)) is tex

    def test_with_enough_in_hand_nothing_more_is_asked_for(self, monkeypatch):
        monkeypatch.setattr(_live, "running", lambda: True)
        asked = []
        monkeypatch.setattr(gt, "_fetch_for_flight", asked.append)
        self._have(1, "terrain")
        gt.finest("terrain")
        assert asked == ["terrain"]
        self._have(2, "terrain")
        gt.finest("terrain")
        assert asked == ["terrain"]

    def test_a_globe_waiting_for_its_level_is_drawn_from_another(self, monkeypatch):
        tex = self._have(3, "terrain")
        monkeypatch.setattr(gt, "_load", lambda z, r: None)
        gt._pending.add(gt._key(1, "terrain"))
        assert gt.for_view(130.0, 120, "terrain", False) is tex
        assert not gt.ready(130.0, 120, "terrain")

    def test_two_themes_are_kept_on_disk(self, monkeypatch, tmp_path):
        tex = _planet(lambda la, lo: False, z=0)
        for i, name in enumerate(("light", "dark", "third")):
            path = tmp_path / f"globe_texture_v2_1_terrain_{name}.bin"
            monkeypatch.setattr(gt, "_path", lambda z, r, p=path: p)
            gt._store(1, "terrain", tex)
            stamp = 1_000_000 + i
            os.utime(path, (stamp, stamp))
        left = sorted(p.name for p in tmp_path.glob("*.bin"))
        assert [n.split("_")[-1] for n in left] == ["dark.bin", "third.bin"]


class TestTheBakeApart:
    def test_it_goes_to_a_child_of_its_own(self, monkeypatch):
        monkeypatch.setattr(worker, "alive", lambda: True)
        monkeypatch.setattr(worker, "run_alone", lambda kind, *a: (kind, *a))
        assert gt._bake_apart(3, "street") == ("texture", 3, "street")

    def test_and_is_done_here_where_there_is_none(self, monkeypatch):
        def gone(*_a):
            raise worker.Unavailable()
        monkeypatch.setattr(worker, "run_alone", gone)
        monkeypatch.setattr(gt, "bake", lambda z, r: "here")
        for alive in (True, False):
            monkeypatch.setattr(worker, "alive", lambda a=alive: a)
            assert gt._bake_apart(3, "street") == "here"

    def test_the_child_is_gone_when_the_build_is_done(self, monkeypatch):
        monkeypatch.setenv("LINECAST_MAPS_WORKER", "1")   # off for the suite
        made = []
        real = worker.Builder

        def builder(**kw):
            made.append(real(**kw))
            return made[-1]
        monkeypatch.setattr(worker, "Builder", builder)
        assert worker.run_alone("echo", 1, 2) == (1, 2)
        assert len(made) == 1 and not made[0].alive()
