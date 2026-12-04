"""The scene caches the live map's loaders share (the scaffold itself is
tested in test_scenes), and the one slot a moving view builds in.
"""

import threading
import time
import types

import pytest

from linecast.maps import view as maps
from linecast.maps import loaders
from linecast.terminal import scenes as _scenes
from linecast.terminal.scenes import FetchHold, SceneCache


class TestMapScenes:
    def test_the_loaders_share_the_scaffold(self):
        assert isinstance(loaders._elev_cache, SceneCache)
        assert isinstance(loaders._street_cache, SceneCache)
        assert isinstance(loaders._globe_cache, SceneCache)
        assert loaders._elev_cache.empty is loaders._EMPTY_TERRAIN
        assert loaders._street_cache.empty == (None, None, None)
        assert loaders._globe_cache.empty is None

    def test_every_loader_waits_on_the_zoom_hold_and_on_motion(self):
        # the gate is a pair now — a zoom run and a camera in motion
        # both keep the loaders off the network
        assert isinstance(loaders._zoom_hold, FetchHold)
        assert loaders._zoom_hold.settle == loaders.ZOOM_SETTLE
        for cache in (loaders._elev_cache, loaders._street_cache,
                      loaders._globe_cache):
            assert cache.held is loaders._held

    def test_motion_holds_and_lets_go(self):
        assert loaders._held() is False
        loaders.hold_motion(True)
        try:
            assert loaders._held() is True
        finally:
            loaders.hold_motion(False)
        assert loaders._held() is False
        loaders._zoom_hold.hold()
        try:
            assert loaders._held() is True
        finally:
            loaders._zoom_hold._deadline = 0.0


@pytest.fixture
def motion(monkeypatch):
    """The camera moving, with the builds' threads left in hand."""
    started = []

    class Thread:
        def __init__(self, target=None, args=(), daemon=False, name=None):
            self.target = target
            started.append(self)

        def start(self):
            pass

    monkeypatch.setattr(loaders, "threading",
                        types.SimpleNamespace(Thread=Thread,
                                              Lock=threading.Lock))
    woke = []
    monkeypatch.setattr(loaders, "_nudge_repaint", lambda: woke.append(1))
    loaders.hold_motion(True)
    yield started, woke
    loaders.hold_motion(False)
    loaders._motion_out[0] = False
    loaders._motion_next[0] = None
    loaders._dest_out[0] = 0
    loaders._dest_next[0] = None


def _cache():
    return SceneCache(empty=None, held=loaders._held, name="test")


class TestTheMotionSlot:
    """While the camera moves, one view builds at a time."""

    def test_one_at_a_time_and_the_newest_request_wins(self, motion):
        started, woke = motion
        cache, built = _cache(), []

        def load(name):
            return lambda: built.append(name) or name

        loaders._motion_build(cache, "a", load("a"))
        assert len(started) == 1
        loaders._motion_build(cache, "b", load("b"))
        loaders._motion_build(cache, "c", load("c"))
        assert len(started) == 1                  # still the one in flight
        assert loaders._motion_next[0][1] == "c"
        started[0].target()                       # "a" lands
        assert built == ["a"] and cache.peek("a") == "a"
        assert woke == [1]                        # and wakes the loop
        assert len(started) == 2                  # the newest takes the slot
        started[1].target()
        assert built == ["a", "c"]                # "b" was never asked for
        assert loaders._motion_out[0] is False
        assert loaders._motion_next[0] is None

    def test_a_view_at_rest_builds_the_ordinary_way(self, motion):
        started, _woke = motion
        loaders.hold_motion(False)
        loaders._motion_build(_cache(), "a", lambda: "a")
        assert started == []

    def test_a_zoom_run_keeps_its_hold(self, motion):
        started, _woke = motion
        loaders._zoom_hold.hold()
        try:
            loaders._motion_build(_cache(), "a", lambda: "a")
        finally:
            loaders._zoom_hold._deadline = 0.0
        assert started == []

    def test_a_view_on_its_way_is_not_asked_for_twice(self, motion):
        # the coast's destination goes to the network at the release;
        # a frame that asks for that same window while it is out waits
        started, _woke = motion
        cache, seen = _cache(), []

        def load():
            seen.append(cache.pending("a"))
            loaders._motion_build(cache, "a", load)
            return "a"

        loaders._motion_build(cache, "a", load)
        started[0].target()
        assert seen == [True] and len(started) == 1
        loaders._motion_build(cache, "a", load)   # nor once it has landed
        assert len(started) == 1

    def test_a_destination_on_its_way_stands_the_slot_down(self, motion):
        # two loaders do not take half as long each; the window the
        # reader will stop on is worth more than the ones they pass
        started, _woke = motion
        cache = _cache()
        loaders.fetch_destination(lambda: None)
        assert loaders._dest_out[0] == 1     # counted before it runs
        loaders._motion_build(cache, "a", lambda: "a")
        assert len(started) == 1                 # the destination's own
        started[0].target()                      # it lands
        assert loaders._dest_out[0] == 0
        loaders._motion_build(cache, "a", lambda: "a")
        assert len(started) == 2

    def test_a_flight_builds_nothing_it_passes_over(self, motion):
        started, _woke = motion
        loaders.hold_motion(True, passing=False)
        loaders._motion_build(_cache(), "a", lambda: "a")
        assert started == []

    def test_a_queued_view_is_dropped_when_the_motion_ends(self, motion):
        started, _woke = motion
        cache = _cache()
        loaders._motion_build(cache, "a", lambda: "a")
        loaders._motion_build(cache, "b", lambda: "b")
        loaders.hold_motion(False)
        started[0].target()
        assert len(started) == 1                  # the frame at rest asks
        assert loaders._motion_out[0] is False

    def test_a_build_that_fails_frees_the_slot(self, motion):
        started, woke = motion
        cache = _cache()

        def boom():
            raise RuntimeError("offline")

        loaders._motion_build(cache, "a", boom)
        started[0].target()
        assert cache.peek("a") is None and woke == [1]
        assert loaders._motion_out[0] is False
        loaders._motion_build(cache, "b", lambda: "b")
        assert len(started) == 2


    def test_a_view_that_just_failed_is_not_built_in_passing(self, motion):
        started, _woke = motion
        cache = _cache()

        def boom():
            raise RuntimeError("HTTP 429")

        with pytest.raises(RuntimeError):
            cache.get("a", True, boom)
        loaders._motion_build(cache, "a", lambda: "a")
        assert started == []


class TestTheGlobeKey:
    """Near a pole the planet is asked for at street zoom, so its key has
    to tell a pan or a zoom step there from the view it left."""

    def test_a_zoom_step_near_the_pole_is_its_own_view(self):
        keys = {loaders._globe_key(85.0, -62.35, z, 100, 28, "street")
                for z in (0.08, 0.12, 0.149)}
        assert len(keys) == 3

    def test_a_pan_of_one_row_is_its_own_view(self):
        zoom, hc = 0.12, 28
        here = loaders._globe_key(85.0, -62.35, zoom, 100, hc, "street")
        there = loaders._globe_key(85.0 - zoom / hc, -62.35, zoom, 100, hc,
                                   "street")
        assert here != there

    def test_the_planet_scale_keeps_its_hundredth(self):
        # a spin at the planet moves the centre a thirtieth of a degree
        # a frame: still a key a frame, and float noise still one key
        key = loaders._globe_key(40.004, -70.001, 130.0, 100, 28, "terrain")
        assert key[:3] == (40.0, -70.0, 130.0)
        assert key == loaders._globe_key(40.0041, -70.0012, 130.0004, 100,
                                         28, "terrain")


class TestAFailedViewIsHeld:
    """A view whose every tile failed is not asked for again on the
    next repaint: a map at rest repaints on every pointer motion."""

    BBOX = (2.30, 48.83, 2.40, 48.88)

    def test_a_storm_of_repaints_asks_once(self, monkeypatch):
        keys = [(14, x, 5000) for x in range(15)]
        monkeypatch.setattr(loaders.streets, "view_tiles",
                            lambda *a, **k: (12, 14, keys))
        asked = []

        def refused(want):
            asked.extend(want)            # a 429 for every one of them
            return dict.fromkeys(want)

        monkeypatch.setattr(loaders.streets, "fetch_tiles", refused)
        monkeypatch.setattr(_scenes, "nudge", lambda: None)
        cache = loaders._street_cache
        cache.clear()
        try:
            for _ in range(80):
                assert loaders._get_street_tiles(self.BBOX, 8, 4, False) == (
                    None, None, None)
                deadline = time.monotonic() + 2.0
                while cache._pending and time.monotonic() < deadline:
                    time.sleep(0.002)
            key = loaders._view_key(self.BBOX, 8, 4) + ("en", ())
            assert len(asked) == 15
            assert cache.failed_recently(key) and cache.peek(key) is None
        finally:
            cache.clear()


class TestNoTiles:
    def test_the_footer_s_reason_is_in_the_display_language(self, monkeypatch):
        # the error a printed street view fails with is the footer's
        # "street tiles unavailable (…)", so it is said in the reader's words
        from linecast.maps import i18n as maps_i18n
        monkeypatch.setattr(loaders.streets, "view_tiles",
                            lambda *a, **k: (2, 14, [(14, 1, 1)]))
        monkeypatch.setattr(loaders.streets, "fetch_tiles", lambda want: dict.fromkeys(want))
        monkeypatch.setitem(maps_i18n._STRINGS, "xx", {"offline": "aucune tuile"})
        with pytest.raises(RuntimeError, match="^aucune tuile$"):
            loaders.build_street((2.30, 48.83, 2.40, 48.88), 8, 4, lang="xx", live=False)


class TestTheLoadersInMotion:
    def test_a_flat_loader_in_motion_asks_the_slot(self, monkeypatch):
        asked = []
        monkeypatch.setattr(loaders, "_motion_build",
                            lambda cache, key, load: asked.append((cache, key)))
        bbox = (11.25, 3.5, 11.75, 3.75)
        gw, hc = 8, 4
        loaders.hold_motion(True)
        try:
            assert loaders._get_elevation(bbox, gw, hc, False) is (
                loaders._EMPTY_TERRAIN)
            assert loaders._get_street_tiles(bbox, gw, hc, False) == (
                None, None, None)
        finally:
            loaders.hold_motion(False)
        key = loaders._view_key(bbox, gw, hc)
        assert [c for c, _k in asked] == [loaders._elev_cache,
                                          loaders._street_cache]
        assert [k for _c, k in asked] == [key, key + ("en", ())]

    def test_a_blocking_load_never_asks_the_slot(self, monkeypatch):
        # --print and the destination prefetch load on their own thread
        # and are not the loop's frame; the slot is the frames' own
        asked = []
        monkeypatch.setattr(loaders, "_motion_build",
                            lambda *a: asked.append(a))
        bbox = (11.25, 3.5, 11.75, 3.75)
        gw, hc = 8, 4
        cache = loaders._elev_cache
        loaders.hold_motion(True)
        try:
            cache.get(loaders._view_key(bbox, gw, hc), True,
                      lambda: loaders._EMPTY_TERRAIN)
            loaders._get_elevation(bbox, gw, hc, True)
        finally:
            loaders.hold_motion(False)
            cache.clear()
        assert asked == []


class TestLandings:
    def test_a_landed_view_is_taken_once(self):
        loaders._street_landed[0] = ("bbox", 8, 4, "fills", "layer")
        assert loaders.take_street()[0] == "bbox"
        assert loaders.take_street() is None
        loaders._terrain_landed[0] = ("bbox", 8, 4, "view")
        assert loaders.take_terrain()[3] == "view"
        assert loaders.take_terrain() is None


class TestDestinationFetches:
    def test_a_prefetch_is_counted_from_the_frame_that_asks(self, motion,
                                                            monkeypatch):
        started, _woke = motion
        seen = []
        monkeypatch.setattr(maps, "_get_elevation",
                            lambda *a, **k: seen.append("loaded"))
        loaders.hold_motion(True)
        maps.prefetch_view(1.0, 2.0, 1.0, "terrain", 8, 4, "en")
        # counted on the caller's thread: the very next frame in motion
        # already knows to stand aside
        assert loaders._dest_out[0] == 1
        loaders._motion_build(_cache(), "a", lambda: "a")
        assert len(started) == 1                 # the destination alone
        seen.append(loaders._dest_out[0])
        started[0].target()                      # the prefetch lands
        assert loaders._dest_out[0] == 0
        assert seen == [1, "loaded"]


    def test_one_destination_at_a_time_and_the_newest_wins(self, motion):
        # five flicks in a row started five builds at once, each a
        # second or two of the interpreter, every one but the last for
        # a view the reader would never stop on
        started, _woke = motion
        ran = []
        for name in "abcde":
            loaders.fetch_destination(lambda name=name: ran.append(name))
        assert len(started) == 1 and loaders._dest_out[0] == 1
        started[0].target()                      # "a" lands
        assert ran == ["a"] and len(started) == 2
        assert loaders._dest_out[0] == 1         # "e" holds the slot now
        started[1].target()
        assert ran == ["a", "e"]                 # b, c and d never ran
        assert loaders._dest_out[0] == 0 and loaders._dest_next[0] is None

    def test_a_waiting_destination_is_dropped_when_the_motion_ends(
            self, motion):
        started, _woke = motion
        ran = []
        loaders.fetch_destination(lambda: ran.append("a"))
        loaders.fetch_destination(lambda: ran.append("b"))
        loaders.hold_motion(False)
        started[0].target()
        # the frame at rest asks for its own view
        assert ran == ["a"] and len(started) == 1
        assert loaders._dest_out[0] == 0 and loaders._dest_next[0] is None

    def test_a_destination_that_fails_frees_the_slot(self, motion):
        started, _woke = motion

        def boom():
            raise RuntimeError("offline")

        loaders.fetch_destination(boom)
        loaders.fetch_destination(lambda: None)
        with pytest.raises(RuntimeError):
            started[0].target()
        assert len(started) == 2
        started[1].target()
        assert loaders._dest_out[0] == 0


@pytest.fixture
def mending(monkeypatch):
    """A live loop on screen, with the rebuilds' threads left in hand
    and their waits skipped."""
    started = []

    class Thread:
        def __init__(self, target=None, args=(), daemon=False, name=None):
            self.target = target
            started.append(self)

        def start(self):
            pass

    monkeypatch.setattr(loaders, "threading",
                        types.SimpleNamespace(Thread=Thread,
                                              Lock=threading.Lock))
    monkeypatch.setattr(loaders, "time",
                        types.SimpleNamespace(sleep=lambda s: None))
    monkeypatch.setattr(loaders._live, "_running", True)
    woke = []
    monkeypatch.setattr(loaders, "_nudge_repaint", lambda: woke.append(1))
    monkeypatch.setattr(loaders.streets, "prefetch_around", lambda *a: None)
    loaders._street_cache.clear()
    loaders._mends.clear()
    yield started, woke
    loaders._street_cache.clear()
    loaders._mends.clear()
    loaders._street_built[0] = None
    loaders._street_landed[0] = None


class TestAViewShortOfATileIsBuiltAgain:
    """A tile that did not arrive is asked for again, later, rather than
    leaving a gap for as long as the view is on screen."""

    BBOX = (-70.3, 43.6, -70.2, 43.7)

    def _street(self, monkeypatch, answers):
        keys = [(14, 1, 1), (14, 2, 1)]
        monkeypatch.setattr(loaders.streets, "view_tiles",
                            lambda *a, **k: (7, 14, keys))
        asked = []

        def fetch(want):
            asked.append(list(want))
            return dict(zip(want, answers.pop(0)))

        monkeypatch.setattr(loaders.streets, "fetch_tiles", fetch)
        monkeypatch.setattr(
            loaders.streets, "build_street_view",
            lambda bbox, gw, hc, tiles, *a: (dict(tiles), "layer", {}))
        return asked

    def test_the_gap_is_filled_by_a_later_build(self, mending, monkeypatch):
        started, woke = mending
        asked = self._street(monkeypatch,
                             [[b"a", None], [b"a", b"b"]])
        first = loaders._get_street_tiles(self.BBOX, 8, 4, True)
        assert first[0][(14, 2, 1)] is None
        assert len(started) == 1
        started[0].target()
        key = loaders._view_key(self.BBOX, 8, 4) + ("en", ())
        mended = loaders._street_cache.peek(key)
        assert mended[0] == {(14, 1, 1): b"a", (14, 2, 1): b"b"}
        # it lands as any view does, and wakes a loop at rest
        assert loaders.take_street()[3] is mended[0]
        assert woke == [1]
        assert len(asked) == 2
        assert len(started) == 1        # whole now: nothing more to ask

    def test_a_whole_view_is_not_built_again(self, mending, monkeypatch):
        started, _woke = mending
        self._street(monkeypatch, [[b"a", b"b"]])
        loaders._get_street_tiles(self.BBOX, 8, 4, True)
        assert started == []

    def test_a_view_left_behind_is_forgotten_instead(self, mending,
                                                     monkeypatch):
        started, woke = mending
        asked = self._street(monkeypatch,
                             [[b"a", None], [b"a", b"b"]])
        loaders._get_street_tiles(self.BBOX, 8, 4, True)
        loaders._get_street_tiles((-70.2, 43.6, -70.1, 43.7), 8, 4, True)
        started[0].target()
        key = loaders._view_key(self.BBOX, 8, 4) + ("en", ())
        # coming back to it is a load of its own, not the gap again
        assert loaders._street_cache.peek(key) is None
        assert len(asked) == 2 and woke == []

    def test_it_stops_asking_after_the_last_try(self, mending, monkeypatch):
        started, _woke = mending
        tries = len(loaders.MEND_AFTER)
        self._street(monkeypatch, [[b"a", None]] * (tries + 1))
        loaders._get_street_tiles(self.BBOX, 8, 4, True)
        for i in range(tries):
            started[i].target()
        assert len(started) == tries
        assert loaders._mends == {}

    def test_print_never_waits_to_build_again(self, mending, monkeypatch):
        started, _woke = mending
        monkeypatch.setattr(loaders._live, "_running", False)
        self._street(monkeypatch, [[b"a", None]])
        loaders._get_street_tiles(self.BBOX, 8, 4, True)
        assert started == []

    def test_a_terrain_view_short_of_elevation_is_shaded_afresh(
            self, mending, monkeypatch):
        started, _woke = mending
        tiles = [None, 12.0]

        def grid(bbox, w, h, camera=None, missing=None):
            value = tiles.pop(0)
            if value is None:
                missing.append((8, 1, 1))
            return [[value] * w for _ in range(h)]

        monkeypatch.setattr(loaders, "elevation_grid", grid)
        monkeypatch.setattr(loaders, "_tile_water",
                            lambda *a: (None, None, None, None))
        monkeypatch.setattr(loaders, "_builtup_layer", lambda *a: None)
        loaders._elev_cache.clear()
        try:
            first = loaders._get_elevation(self.BBOX, 8, 4, True)
            assert first.elev[0][0] is None
            loaders._terrain_cache.put("shaded with the gap", [])
            started[0].target()
            key = loaders._view_key(self.BBOX, 8, 4)
            assert loaders._elev_cache.peek(key).elev[0][0] == 12.0
            # the buffer shaded from the gap is not the one it keeps
            assert "shaded with the gap" not in loaders._terrain_cache
        finally:
            loaders._elev_cache.clear()
            loaders._terrain_built[0] = None
            loaders._terrain_landed[0] = None


class TestOneToneTowns:
    """From BUILTUP_FLAT_BAND the settlement raster paints one violet,
    over the cells the vector story already marked urban as over bare
    ground, so a town is never two tones of it."""

    BBOX = (-70.26, 43.66, -70.25, 43.665)   # a few streets: past the band

    def test_urban_cells_take_the_one_tone(self, mending, monkeypatch):
        from linecast.maps import style
        gw, hc = 8, 4
        assert style.band_for(style.z_eff(self.BBOX, hc)) >= style.BUILTUP_FLAT_BAND
        urban = style.COVER_ORDER.index("urban") + 1
        suburb = style.COVER_ORDER.index("suburb") + 1
        cover = [bytearray([urban, 0] * (gw // 2)) for _ in range(hc * 2)]
        monkeypatch.setattr(loaders, "elevation_grid",
                            lambda bbox, w, h, camera=None, missing=None:
                            [[12.0] * w for _ in range(h)])
        monkeypatch.setattr(loaders, "_tile_water",
                            lambda *a: (None, None, cover, None))
        monkeypatch.setattr(loaders, "_builtup_layer",
                            lambda *a: [[100] * gw for _ in range(hc * 2)])
        loaders._elev_cache.clear()
        try:
            view = loaders._get_elevation(self.BBOX, gw, hc, True)
            assert all(set(row) == {suburb} for row in view.cover)
        finally:
            loaders._elev_cache.clear()
            loaders._terrain_built[0] = None
            loaders._terrain_landed[0] = None


class TestTheRasterWithoutTiles:
    """The settlement raster is asked beside the street tiles, but not
    when no TileJSON could be had: then there is no tile to fetch, the
    view fails without it, and on a stalled network it was a further
    fifteen seconds."""

    BBOX = (-70.3, 43.6, -70.2, 43.7)

    def _load(self, monkeypatch, info, tiles, asked):
        keys = list(tiles)
        monkeypatch.setattr(loaders.streets, "view_tiles",
                            lambda *a, **k: (loaders._style.FILL_DEBUT["builtup"], 14, keys))
        monkeypatch.setattr(loaders.streets, "tile_info", lambda: info)
        monkeypatch.setattr(loaders.streets, "fetch_tiles", lambda want: dict(tiles))
        monkeypatch.setattr(loaders, "_builtup_layer",
                            lambda *a: asked.append("builtup") or [[0]])
        monkeypatch.setattr(loaders.streets, "build_street_view",
                            lambda bbox, gw, hc, tiles, band, lang, reserved, bu, *a:
                            (dict(tiles), bu, {}))
        loaders._street_cache.clear()
        try:
            return loaders._get_street_tiles(self.BBOX, 8, 4, True)
        finally:
            loaders._street_cache.clear()
            loaders._street_built[0] = None
            loaders._street_landed[0] = None
            loaders._mends.clear()

    def test_no_tilejson_asks_no_raster(self, monkeypatch):
        asked = []
        with pytest.raises(RuntimeError):
            self._load(monkeypatch, None, {(14, 1, 1): None}, asked)
        assert asked == []

    def test_a_tilejson_asks_it_beside_the_tiles(self, monkeypatch):
        asked = []
        view = self._load(monkeypatch, ("t", "v", 14), {(14, 1, 1): b"a"}, asked)
        assert asked == ["builtup"]
        assert view[1] == [[0]]
