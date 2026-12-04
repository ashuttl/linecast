"""Tests for the braille geography basemap layer.

Basemap loads real vendored data lazily and caches it in the module-level
_DATA global. Tests that need synthetic data monkeypatch that global directly
and restore whatever was there beforehand, so other tests (which rely on the
real data/basemap.json) aren't affected regardless of test order.
"""

import linecast.radar.basemap as basemap_mod
from linecast.radar.basemap import (
    Basemap, DotLayer, _project, marine_region, nearest_city,
    COAST, CITY, CITY_LABEL,
)
from linecast.terminal.braille import DOT_BITS, line_dots


class TestProject:
    BBOX = (-10.0, -5.0, 10.0, 5.0)  # minlon, minlat, maxlon, maxlat
    W, H = 100, 50

    def test_top_left_corner(self):
        x, y = _project(-10.0, 5.0, self.BBOX, self.W, self.H)
        assert x == 0
        assert y == 0

    def test_bottom_right_corner(self):
        x, y = _project(10.0, -5.0, self.BBOX, self.W, self.H)
        assert x == self.W
        assert y == self.H

    def test_center(self):
        x, y = _project(0.0, 0.0, self.BBOX, self.W, self.H)
        assert x == self.W / 2
        assert y == self.H / 2


class TestBasemapSyntheticData:
    """Uses a small synthetic land/coast/city dataset instead of the real
    (large, whole-world) vendored basemap.json.
    """

    BBOX = (-5.0, -5.0, 5.0, 5.0)
    GRAPH_W = 10
    HEIGHT_CELLS = 5

    def setup_method(self):
        self._original_data = basemap_mod._DATA
        # one square land polygon spanning lon/lat [-2,2]x[-2,2] (closed ring);
        # its outline doubles as the coastline stroke at build time
        land_ring = [(-2, -2), (2, -2), (2, 2), (-2, 2), (-2, -2)]
        cities = [
            [0.0, 0.0, 1_000_000, "Testville"],   # inside bbox
            [100.0, 100.0, 5_000_000, "FarCity"],  # outside bbox
        ]
        basemap_mod._DATA = {
            "land": [[land_ring]],
            "lakes": [],
            "borders": [],
            "cities": cities,
        }

    def teardown_method(self):
        basemap_mod._DATA = self._original_data

    def _build(self):
        return Basemap(self.BBOX, self.GRAPH_W, self.HEIGHT_CELLS)

    def test_land_interior_is_not_sea_and_has_no_braille(self):
        bm = self._build()
        # lon=0, lat=0 is deep inside the land square -> dot (10,10) ->
        # cell (dot_x//2, dot_y//4) = (5, 2), sub-pixel (dot_x//2, dot_y//2)
        assert bm.dots[2][5] == 0
        assert bm.color[2][5] is None
        assert bm.sea[5][5] is False

    def test_sea_outside_land_sets_subpixel_mask(self):
        bm = self._build()
        # lon=4, lat=4 is inside the bbox but far from the land square
        # -> dot (18, 2) -> cell (9, 0), sub-pixel (9, 1).  Sea is a solid
        # fill via the mask; it leaves no braille dots behind.
        assert bm.sea[1][9] is True
        assert bm.dots[0][9] == 0

    def test_sea_mask_covers_full_subpixel_grid(self):
        bm = self._build()
        assert len(bm.sea) == self.HEIGHT_CELLS * 2
        assert all(len(row) == self.GRAPH_W for row in bm.sea)

    def test_land_outline_sets_coast_color(self):
        bm = self._build()
        # lon=0, lat=2 sits on the land square's top edge, whose outline is
        # the coastline stroke -> dot (10, 6) -> cell (5, 1)
        assert bm.dots[1][5] != 0
        assert bm.color[1][5] == COAST

    def test_city_overlays_marker_and_label(self):
        bm = self._build()
        overlays = bm.city_overlays(max_cities=1)
        # Testville projects to cell col=5, row=2 (cell resolution, not dots)
        assert overlays[(5, 2)] == ("•", CITY)
        assert overlays[(6, 2)] == ("T", CITY_LABEL)
        assert overlays[(7, 2)] == ("e", CITY_LABEL)
        assert overlays[(8, 2)] == ("s", CITY_LABEL)
        assert overlays[(9, 2)] == ("t", CITY_LABEL)
        # column 10 would be the next label char but is out of graph_w (10)
        assert (10, 2) not in overlays

    def test_city_outside_bbox_excluded(self):
        bm = self._build()
        overlays = bm.city_overlays(max_cities=8)
        # FarCity (lon=100, lat=100) is outside the bbox, so no marker/label
        # for it should appear anywhere, regardless of max_cities.
        assert ("F", CITY_LABEL) not in overlays.values()
        # only Testville's marker + up to 4 label letters ("Test") exist
        assert len(overlays) == 5

    def test_lake_carves_water_into_the_land_mask(self):
        # a lake ring wholly inside the land square: Natural Earth's land
        # polygons have no lake holes, so without the carve pass the lake
        # interior would read as land. lon=0,lat=0 is dead centre of both.
        basemap_mod._DATA["lakes"] = [[[(-1, -1), (1, -1), (1, 1), (-1, 1),
                                        (-1, -1)]]]
        bm = self._build()
        # centre of the lake -> sub-pixel (5, 5): now water, not land
        assert bm.sea[5][5] is True
        # the lake shoreline is stroked in COAST just like the ocean coast;
        # lon=0,lat=1 sits on the lake's top edge -> dot (10, 8) -> cell (5, 2)
        assert bm.color[2][5] == COAST

    def test_data_restored_after_teardown_is_isolated_per_test(self):
        # sanity: synthetic data is active only inside this class's tests
        assert basemap_mod._DATA["cities"][0][3] == "Testville"


class TestBasemapAntimeridian:
    """An island the data cuts at ±180, as Natural Earth cuts Taveuni,
    seen from views that run past the antimeridian either way."""

    GRAPH_W = 10
    HEIGHT_CELLS = 5

    def setup_method(self):
        self._original_data = basemap_mod._DATA
        west = [(178, -3), (180, -3), (180, 3), (178, 3), (178, -3)]
        east = [(-180, -3), (-178, -3), (-178, 3), (-180, 3), (-180, -3)]
        basemap_mod._DATA = {
            "land": [[west], [east]],
            "lakes": [],
            "borders": [],
            "cities": [[-179.0, 0.0, 1_000_000, "Eastville"]],
        }

    def teardown_method(self):
        basemap_mod._DATA = self._original_data

    def test_land_east_of_the_antimeridian_is_drawn(self):
        # 175..185: lon -179 is 181, dot (12, 10), sub-pixel (6, 5)
        bm = Basemap((175.0, -5.0, 185.0, 5.0), self.GRAPH_W, self.HEIGHT_CELLS)
        assert bm.sea[5][6] is False
        # and its east coast, -178 = 182: dot (14, 10), cell (7, 2)
        assert bm.color[2][7] == COAST

    def test_land_west_of_the_antimeridian_is_drawn(self):
        # -185..-175: lon 179 is -181, dot (8, 10), sub-pixel (4, 5)
        bm = Basemap((-185.0, -5.0, -175.0, 5.0), self.GRAPH_W, self.HEIGHT_CELLS)
        assert bm.sea[5][4] is False

    def test_the_cut_is_not_a_coast(self):
        # lon 180, lat 0: dot (10, 10), cell (5, 2), inside the island
        bm = Basemap((175.0, -5.0, 185.0, 5.0), self.GRAPH_W, self.HEIGHT_CELLS)
        assert bm.dots[2][5] == 0

    def test_a_city_east_of_the_antimeridian_is_named(self):
        bm = Basemap((175.0, -5.0, 185.0, 5.0), self.GRAPH_W, self.HEIGHT_CELLS)
        assert bm.city_overlays(max_cities=1)[(6, 2)] == ("•", CITY)


class TestBasemapLakes:
    """Lakes are carved out of the land fill (their islands staying land via
    even-odd fill) and their shorelines stroked like coastline."""

    BBOX = (-5.0, -5.0, 5.0, 5.0)
    GRAPH_W = 10
    HEIGHT_CELLS = 5

    def setup_method(self):
        self._original_data = basemap_mod._DATA
        def square(x0, y0, x1, y1):
            return [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]
        basemap_mod._DATA = {
            # land spans [-4,4]^2; the lake [-2,2]^2 has an island [0.5,1.5]^2
            "land": [[square(-4, -4, 4, 4)]],
            "lakes": [[square(-2, -2, 2, 2), square(0.5, 1.5, 1.5, 0.5)]],
            "borders": [],
            "cities": [],
        }

    def teardown_method(self):
        basemap_mod._DATA = self._original_data

    def _build(self):
        return Basemap(self.BBOX, self.GRAPH_W, self.HEIGHT_CELLS)

    def test_lake_interior_is_water_in_sea_fill(self):
        bm = self._build()
        # lon=-1, lat=0.5 is open lake water (clear of shore and island)
        # -> sub-pixel (4, 4)
        assert bm.sea[4][4] is True

    def test_land_between_lake_and_coast_stays_empty(self):
        bm = self._build()
        # lon=-3, lat=3 is on land, between the lake and the outer coast
        # -> dot (4, 4) -> cell (2, 1); land is neither stroked nor sea-filled
        assert bm.dots[1][2] == 0
        assert bm.color[1][2] is None
        assert bm.sea[2][2] is False

    def test_lake_shoreline_stroked_as_coast(self):
        bm = self._build()
        # lon=0, lat=2 sits on the lake's northern shoreline
        # -> dot (10, 6) -> cell (5, 1)
        assert bm.dots[1][5] != 0
        assert bm.color[1][5] == COAST

    def test_island_in_lake_is_land_in_mask(self):
        bm = self._build()
        land = bm._sea_mask()
        assert land[8][12] == 1   # island centre (lon=1, lat=0.75)
        assert land[9][8] == 0    # open lake (lon=-1, lat=0.25)
        assert land[4][4] == 1    # mainland (lon=-3, lat=2.75)
        assert land[19][19] == 0  # open sea outside the land square


class TestCityLocalization:
    """Localized placenames on the map, incl. CJK double-width alignment."""

    BBOX = (-5.0, -5.0, 5.0, 5.0)
    GRAPH_W = 10
    HEIGHT_CELLS = 5

    def setup_method(self):
        self._original_data = basemap_mod._DATA
        basemap_mod._DATA = {
            "land": [], "borders": [],
            # default Latin name + a translations dict (5th element)
            "cities": [[0.0, 0.0, 1_000_000, "Beijing",
                        {"zh": "北京", "fr": "Pékin"}]],
        }

    def teardown_method(self):
        basemap_mod._DATA = self._original_data

    def _build(self):
        return Basemap(self.BBOX, self.GRAPH_W, self.HEIGHT_CELLS)

    def test_translation_used_when_present(self):
        ov = self._build().city_overlays(max_cities=1, lang="fr")
        assert ov[(5, 2)] == ("•", CITY)
        # "Pékin" — the 5th char runs off the 10-wide grid, leaving "Péki"
        assert "".join(ov[(6 + i, 2)][0] for i in range(4)) == "Péki"
        assert (10, 2) not in ov

    def test_falls_back_to_default_name(self):
        # no translation for German -> default Latin name
        ov = self._build().city_overlays(max_cities=1, lang="de")
        assert ov[(6, 2)] == ("B", CITY_LABEL)

    def test_default_when_no_translations_dict(self):
        basemap_mod._DATA["cities"] = [[0.0, 0.0, 1_000_000, "Plainville"]]
        ov = self._build().city_overlays(max_cities=1, lang="zh")
        assert ov[(6, 2)] == ("P", CITY_LABEL)

    def test_cjk_reserves_trailing_column(self):
        ov = self._build().city_overlays(max_cities=1, lang="zh")
        # "北京" -> wide glyph then a consumed sentinel, twice
        assert ov[(6, 2)] == ("北", CITY_LABEL)
        assert ov[(7, 2)] == ("", None)   # sentinel: covered by 北
        assert ov[(8, 2)] == ("京", CITY_LABEL)
        assert ov[(9, 2)] == ("", None)   # sentinel: covered by 京

    def test_cjk_rows_stay_column_aligned(self):
        from linecast.radar.render import compose
        from linecast.terminal.textwidth import visible_len
        bm = self._build()
        ov = bm.city_overlays(max_cities=1, lang="zh")
        radar = [[None] * self.GRAPH_W for _ in range(self.HEIGHT_CELLS * 2)]
        lines = compose(bm, radar, ov, self.GRAPH_W, self.HEIGHT_CELLS)
        # every line must occupy exactly graph_w display columns despite the
        # double-width CJK glyphs on the labelled row
        assert all(visible_len(ln) == self.GRAPH_W for ln in lines)


class TestNearestCity:
    """nearest_city against a synthetic city list (same isolation pattern
    as TestBasemapSyntheticData)."""

    def setup_method(self):
        self._original_data = basemap_mod._DATA
        basemap_mod._DATA = {
            "land": [],
            "borders": [],
            "cities": [
                [0.0, 0.0, 1_000_000, "Origin"],
                [10.0, 0.0, 5_000_000, "East City"],
                [179.5, 0.0, 2_000_000, "Dateline West"],
            ],
        }

    def teardown_method(self):
        basemap_mod._DATA = self._original_data

    def test_picks_closest_regardless_of_population(self):
        name, dist_km, _ = nearest_city(0.5, 0.5)
        assert name == "Origin"
        assert 70 < dist_km < 90  # ~78.6 km for 0.5deg x 0.5deg at equator

    def test_bearing_is_from_city_to_point(self):
        # due north of Origin -> bearing ~0
        _, _, bearing = nearest_city(1.0, 0.0)
        assert bearing < 1 or bearing > 359
        # due east of Origin -> bearing ~90
        _, _, bearing = nearest_city(0.0, 1.0)
        assert 89 < bearing < 91

    def test_dateline_wraparound(self):
        # -179.5 lon is 1 degree from Dateline West across the antimeridian,
        # far from everything else
        name, dist_km, _ = nearest_city(0.0, -179.5)
        assert name == "Dateline West"
        assert dist_km < 150

    def test_empty_city_list_returns_none(self):
        basemap_mod._DATA["cities"] = []
        assert nearest_city(0.0, 0.0) is None


class TestMarineRegion:
    """marine_region against synthetic water bodies."""

    def setup_method(self):
        self._original_data = basemap_mod._DATA
        def square(x0, y0, x1, y1):
            return [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]
        basemap_mod._DATA = {
            "land": [], "borders": [], "cities": [],
            # smallest-area-first, as the builder writes it; Big Sea has an
            # island hole (second ring) in its north-east corner
            "marine": [
                ["Little Gulf", 4.0, [square(0, 0, 2, 2)]],
                ["Big Sea", 100.0, [square(-5, -5, 5, 5),
                                    square(3, 3, 4, 4)],
                 {"ja": "大きな海", "zht": "大海", "zh": "大海洋"}],
            ],
        }

    def teardown_method(self):
        basemap_mod._DATA = self._original_data

    def test_most_specific_name_wins(self):
        # (1, 1) is inside both; Little Gulf is listed first (smaller)
        assert marine_region(1.0, 1.0) == "Little Gulf"

    def test_name_in_the_language(self):
        # the optional 4th element is read as a city's names are
        assert marine_region(-4.0, -4.0, "ja") == "大きな海"
        assert marine_region(-4.0, -4.0, "zh-HK") == "大海"
        assert marine_region(-4.0, -4.0, "zh") == "大海洋"

    def test_default_name_without_one(self):
        assert marine_region(-4.0, -4.0, "de") == "Big Sea"
        assert marine_region(1.0, 1.0, "ja") == "Little Gulf"

    def test_enclosing_feature_outside_the_small_one(self):
        assert marine_region(-4.0, -4.0) == "Big Sea"

    def test_hole_is_outside(self):
        # (3.5, 3.5) sits in Big Sea's island hole (even-odd: 2 rings crossed)
        assert marine_region(3.5, 3.5) is None

    def test_outside_everything(self):
        assert marine_region(20.0, 20.0) is None


class TestVendoredDataLookups:
    """Guard the real vendored basemap data end-to-end."""

    def test_gulf_of_maine(self):
        assert marine_region(43.3, -68.4) == "Gulf of Maine"

    def test_open_atlantic(self):
        assert marine_region(35.0, -40.0) == "North Atlantic Ocean"

    def test_water_named_in_the_language(self):
        # Natural Earth's own columns, and Wikidata's labels for Thai
        assert marine_region(-30.0, -120.0, "ja") == "太平洋"
        assert marine_region(43.3, -68.4, "ja") == "メイン湾"
        assert marine_region(-30.0, -120.0, "th") == "มหาสมุทรแปซิฟิก"
        # English keeps the hemisphere Natural Earth's name_en drops
        assert marine_region(-30.0, -120.0, "en") == "South Pacific Ocean"

    def test_water_name_says_it_is_water(self):
        # Natural Earth's Russian "Мэн" is the state's name; no source
        # gives the gulf a Russian name that says it is a gulf
        assert marine_region(43.3, -68.4, "ru") == "Gulf of Maine"
        # its lake layer drops "lac"; Wikidata's label keeps it
        assert marine_region(47.6, -87.5, "fr") == "lac Supérieur"
        # simplified Chinese, where Natural Earth's zh is traditional
        assert marine_region(42.0, 50.5, "zh") == "里海"

    def test_thai_cities_named_from_wikidata(self):
        # Natural Earth has no Thai column; the names are Wikidata's labels
        assert nearest_city(13.75, 100.5, "th")[0] == "กรุงเทพมหานคร"
        assert nearest_city(51.5, -0.12, "th")[0] == "ลอนดอน"
        # less the municipality's designation (เทศบาลนครเชียงใหม่)
        assert nearest_city(18.79, 98.98, "th")[0] == "เชียงใหม่"
        # a language whose name is the default stores nothing
        assert nearest_city(51.5, -0.12, "hu")[0] == "London"

    def test_latin_script_exonyms_from_wikidata(self):
        assert nearest_city(55.68, 12.57, "cs")[0] == "Kodaň"
        assert nearest_city(55.68, 12.57, "is")[0] == "Kaupmannahöfn"
        assert nearest_city(51.5, -0.12, "fi")[0] == "Lontoo"
        assert nearest_city(51.5, -0.12, "cy")[0] == "Llundain"
        # Norway's towns are joined to their municipalities ("Hamar
        # Kommune"), whose word for the kind of division comes off
        assert nearest_city(60.8, 11.07, "da")[0] == "Hamar"

    def test_latin_names_before_latin_is_a_language(self):
        # whether or not "la" is in LANGUAGES yet, the lookup takes any key
        # the data carries
        assert nearest_city(51.5, -0.12, "la")[0] == "Londinium"
        assert nearest_city(40.71, -74.0, "la")[0] == "Novum Eboracum"
        assert marine_region(35.0, -40.0, "la") == "Oceanus Atlanticus"

    def test_land_is_not_water(self):
        assert marine_region(42.36, -71.06) is None  # Boston

    def test_great_lakes_are_named_water(self):
        # inland lakes join the marine set so the readout treats them as seas
        assert marine_region(47.6, -87.5) == "Lake Superior"
        assert marine_region(44.0, -87.0) == "Lake Michigan"

    def test_caspian_sea_named_via_marine_layer(self):
        # the Caspian is carved out of NE's *land* layer (not the lakes
        # layer), so it must keep resolving through the marine polys
        assert marine_region(42.0, 50.5) == "Caspian Sea"

    def test_lakeside_city_is_not_water(self):
        assert marine_region(41.88, -87.63) is None  # Chicago

    def test_east_siberian_sea_survives_simplification(self):
        # regression: the old Douglas-Peucker dropped each split vertex, which
        # collapsed this sea's sparse 3-point northern boundary and left the
        # middle of it "outside"
        assert marine_region(75.0, 160.0) == "East Siberian Sea"

    def test_coast_matches_lake_fidelity(self):
        # regression: the coast was 1:50m while lakes were 1:10m, so lake
        # shorelines read crisp next to a blocky sea coast.  Guard that the
        # Gulf of Maine coastline now carries 1:10m detail (it collapsed to
        # ~100 vertices at 1:50m; 1:10m gives several hundred).
        import linecast.radar.basemap as bm
        gom = (-71.5, 42.5, -66.5, 45.5)
        minlon, minlat, maxlon, maxlat = gom
        n = sum(1 for rings in bm.load_data()["land"]
                for ring in rings for x, y in ring
                if minlon <= x <= maxlon and minlat <= y <= maxlat)
        assert n > 300

    def test_nearest_city_real_data(self):
        name, dist_km, bearing = nearest_city(42.6, -70.8)
        assert name == "Salem"
        assert 5 < dist_km < 20
        assert 20 < bearing < 70  # NE of Salem


class TestDotLayerRank:
    """The rank contest that lets one layer take strokes in any order.

    Radar passes no rank at all, so its cells must keep resolving
    last-writer-wins; street mode passes LINE_STYLES ranks and must be
    immune to the order features arrive from tiles.
    """

    BBOX = (-5.0, -5.0, 5.0, 5.0)
    RED, BLUE, GREEN = (255, 0, 0), (0, 0, 255), (0, 255, 0)

    def _layer(self):
        return DotLayer(self.BBOX, 2, 1)

    def test_unranked_writes_keep_last_writer_wins(self):
        # The radar semantics, pinned: coast then borders then warnings
        # are drawn in priority order and the later ink owns the cell.
        layer = self._layer()
        layer._set_dot(0, 0, self.RED)
        layer._set_dot(1, 1, self.BLUE)
        assert layer.color[0][0] == self.BLUE
        assert layer.dots[0][0] == 0x01 | 0x10   # both dots survive

    def test_higher_rank_takes_the_cell_when_drawn_second(self):
        layer = self._layer()
        layer._set_dot(0, 0, self.RED, 10)
        layer._set_dot(1, 1, self.BLUE, 50)
        assert layer.color[0][0] == self.BLUE

    def test_higher_rank_keeps_the_cell_when_drawn_first(self):
        # The point of the whole exercise: arrival order stops mattering.
        layer = self._layer()
        layer._set_dot(0, 0, self.BLUE, 50)
        layer._set_dot(1, 1, self.RED, 10)
        assert layer.color[0][0] == self.BLUE
        assert layer.dots[0][0] == 0x01 | 0x10   # the low-rank dot still ORs

    def test_equal_ranks_still_fall_back_to_last_writer(self):
        layer = self._layer()
        layer._set_dot(0, 0, self.RED, 34)
        layer._set_dot(1, 1, self.BLUE, 34)
        assert layer.color[0][0] == self.BLUE

    def test_rank_grid_starts_below_every_real_rank(self):
        layer = self._layer()
        assert layer.rank[0][0] == -1
        assert layer.ribbon == set()
        layer._set_dot(0, 0, self.RED, 0)
        assert layer.rank[0][0] == 0

    def test_out_of_bounds_dots_are_dropped_silently(self):
        layer = self._layer()
        for dx, dy in ((-1, 0), (0, -1), (4, 0), (0, 4)):
            layer._set_dot(dx, dy, self.RED, 99)
        assert layer.dots == [[0, 0]]
        assert layer.rank == [[-1, -1]]

    def test_dot_line_threads_its_rank(self):
        layer = self._layer()
        layer._dot_line(0, 0, 3, 0, self.RED, 40)      # top dot row
        layer._dot_line(0, 1, 3, 1, self.BLUE, 20)     # second dot row
        assert layer.color[0][0] == self.RED
        assert layer.color[0][1] == self.RED
        assert layer.rank[0][0] == 40

    def test_dot_line_walks_bresenham(self):
        # the dots a line sets are exactly the integer walk, endpoints
        # rounded first (a wide layer so the diagonal fits)
        layer = DotLayer(self.BBOX, 4, 2)
        layer._dot_line(0.4, 0.6, 6.5, 7.4, self.RED, 1)
        want = set(line_dots(0, 1, 6, 7))
        got = {(cx * 2 + dx, cy * 4 + dy)
               for cy, row in enumerate(layer.dots)
               for cx, mask in enumerate(row)
               for dx in range(2) for dy in range(4)
               if mask & DOT_BITS[dx][dy]}
        assert got == want

    def test_draw_lines_threads_its_rank(self):
        layer = self._layer()
        west_east = [[(-5.0, 0.0), (5.0, 0.0)]]
        layer._draw_lines(west_east, self.BLUE, rank=50)
        layer._draw_lines(west_east, self.RED, rank=10)
        assert any(c == self.BLUE for row in layer.color for c in row)
        assert not any(c == self.RED for row in layer.color for c in row)

    def test_or_mask_admits_an_edge_mask(self):
        layer = self._layer()
        layer.or_mask([[0x03, 0]], self.GREEN, 14)
        assert layer.dots[0][0] == 0x03
        assert layer.color[0][0] == self.GREEN
        assert layer.rank[0][0] == 14
        assert layer.color[0][1] is None

    def test_or_mask_respects_rank_in_both_directions(self):
        # A road (rank 34) beats the coast (14) whichever lands first.
        first = self._layer()
        first.or_mask([[0x01, 0]], self.GREEN, 14)
        first._set_dot(1, 1, self.RED, 34)
        assert first.color[0][0] == self.RED
        assert first.dots[0][0] == 0x01 | 0x10

        second = self._layer()
        second._set_dot(1, 1, self.RED, 34)
        second.or_mask([[0x01, 0]], self.GREEN, 14)
        assert second.color[0][0] == self.RED
        assert second.dots[0][0] == 0x01 | 0x10

    def test_or_mask_leaves_untouched_cells_alone(self):
        layer = self._layer()
        layer._set_dot(2, 0, self.RED, 5)
        layer.or_mask([[0x80, 0]], self.GREEN, 90)
        assert layer.color[0][1] == self.RED     # no mask bit in this cell
        assert layer.rank[0][1] == 5


class TestMarshalledBasemap:
    def test_another_pythons_copy_is_left_alone(self, tmp_path, monkeypatch):
        """Each interpreter keeps its own parsed copy, since marshal's
        format is the Python version's: a new copy replaces this
        interpreter's older one and no other."""
        import gzip
        import json
        import sys
        from linecast._paths import cache_dir

        monkeypatch.setenv("LINECAST_CACHE_DIR", str(tmp_path / "cache"))
        source = tmp_path / "basemap.json.gz"
        with gzip.open(source, "wt", encoding="utf-8") as fh:
            json.dump({"borders": []}, fh)
        root = cache_dir()
        root.mkdir(parents=True)
        tag = sys.implementation.cache_tag
        mine, theirs = root / f"basemap_{tag}_1.marshal", root / "basemap_other-399_1.marshal"
        mine.write_bytes(b"stale")
        theirs.write_bytes(b"theirs")
        assert basemap_mod._load_marshalled(source) == {"borders": []}
        assert not mine.exists()
        assert theirs.read_bytes() == b"theirs"
        assert len(list(root.glob(f"basemap_{tag}_*.marshal"))) == 1


class TestStateLinesByScale:
    """State and province lines leave a view too wide to tell them apart."""

    def setup_method(self):
        self._original_data = basemap_mod._DATA
        # a state line along 1°N and a country line along 1°S
        basemap_mod._DATA = {
            "land": [], "lakes": [], "cities": [],
            "borders": [[(-4.0, 1.0), (4.0, 1.0)], [(-4.0, -1.0), (4.0, -1.0)]],
            "states": 1,
        }

    def teardown_method(self):
        basemap_mod._DATA = self._original_data

    @staticmethod
    def _inked_rows(bm):
        return [y for y, row in enumerate(bm.dots) if any(row)]

    def test_a_close_view_draws_both(self):
        # 10 rows over 10° of latitude: one row a degree
        bm = Basemap((-5.0, -5.0, 5.0, 5.0), 20, 10)
        assert self._inked_rows(bm) == [4, 6]

    def test_a_wide_view_keeps_only_the_country_line(self):
        # 8 rows over the same 10°
        bm = Basemap((-5.0, -5.0, 5.0, 5.0), 20, 8)
        rows = self._inked_rows(bm)
        assert len(rows) == 1 and rows[0] >= 4

    def test_data_without_a_count_draws_every_line(self):
        del basemap_mod._DATA["states"]
        bm = Basemap((-5.0, -5.0, 5.0, 5.0), 20, 8)
        assert len(self._inked_rows(bm)) == 2

    def test_the_vendored_count_splits_states_from_countries(self):
        basemap_mod._DATA = self._original_data
        data = basemap_mod.load_data()
        assert 0 < data["states"] < len(data["borders"])
