"""Tests for the radar hybrid compositor (geography + radar + overlays)."""

import math
import re
from types import SimpleNamespace

from linecast.terminal.color import BG_PRIMARY, bg, lerp
from linecast.terminal.framebuffer import HALF_BLOCK
from linecast.radar.basemap import SEA_FILL
from linecast._xyz import bbox_for
from linecast.radar.render import build_radar_buffer, compose

_ANSI_RE = re.compile(r"\033\[[^m]*m")


def _strip_ansi(s):
    return _ANSI_RE.sub("", s)


class FakeBasemap:
    def __init__(self, dots, color, sea=None):
        self.dots = dots
        self.color = color
        if sea is not None:
            self.sea = sea


class TestBboxFor:
    def test_lat_span_equals_zoom(self):
        minlon, minlat, maxlon, maxlat = bbox_for(40.0, -105.0, 10.0, 80, 20)
        assert maxlat - minlat == 10.0

    def test_centered_on_lat_lon(self):
        lat, lon = 40.0, -105.0
        minlon, minlat, maxlon, maxlat = bbox_for(lat, lon, 8.0, 80, 20)
        assert (minlat + maxlat) / 2 == lat
        assert abs((minlon + maxlon) / 2 - lon) < 1e-9

    def test_lon_span_grows_with_latitude(self):
        zoom, gw, hc = 10.0, 80, 20
        b0 = bbox_for(0.0, 0.0, zoom, gw, hc)
        b60 = bbox_for(60.0, 0.0, zoom, gw, hc)
        span0 = b0[2] - b0[0]
        span60 = b60[2] - b60[0]
        assert span60 > span0
        # span grows as 1/cos(lat); at 60 degrees cos=0.5 so span should double
        assert math.isclose(span60, span0 / math.cos(math.radians(60.0)), rel_tol=1e-9)

    def test_returns_tuple_order(self):
        bbox = bbox_for(10.0, 20.0, 4.0, 40, 10)
        minlon, minlat, maxlon, maxlat = bbox
        assert minlon < maxlon
        assert minlat < maxlat


class TestBuildRadarBuffer:
    def test_zero_alpha_is_none(self):
        pw, ph = 2, 2
        rgba = bytearray(pw * ph * 4)  # all zero -> alpha 0 everywhere
        buf, echo = build_radar_buffer(rgba, pw, ph, graph_w=2, height_cells=1)
        for row in buf:
            for cell in row:
                assert cell is None
        assert echo == 0.0

    def test_opaque_pixel_exact_color(self):
        pw, ph = 2, 2
        rgba = bytearray(pw * ph * 4)
        rgba[0:4] = bytes([10, 20, 30, 255])  # pixel (0,0) fully opaque
        buf, echo = build_radar_buffer(rgba, pw, ph, graph_w=2, height_cells=1)
        assert buf[0][0] == (10, 20, 30)

    def test_partial_alpha_keeps_its_alpha(self):
        # what a translucent echo fades into is compose()'s to decide
        pw, ph = 1, 1
        rgba = bytearray([10, 20, 30, 128])
        buf, echo = build_radar_buffer(rgba, pw, ph, graph_w=1, height_cells=1)
        # spy_h = 2 but ph = 1, so only row 0 is populated
        assert buf[0][0] == (10, 20, 30, 128)
        assert buf[1][0] is None

    def test_echo_percentage(self):
        # 2x2 image (matches graph_w=2, height_cells=1 -> spy_h=2), one opaque pixel
        pw, ph = 2, 2
        rgba = bytearray(pw * ph * 4)
        rgba[0:4] = bytes([255, 255, 255, 255])
        buf, echo = build_radar_buffer(rgba, pw, ph, graph_w=2, height_cells=1)
        assert echo == 25.0

    def test_full_coverage_is_100_percent(self):
        pw, ph = 2, 2
        rgba = bytearray()
        for _ in range(pw * ph):
            rgba += bytes([1, 2, 3, 255])
        buf, echo = build_radar_buffer(rgba, pw, ph, graph_w=2, height_cells=1)
        assert echo == 100.0


class TestCompose:
    def test_returns_height_cells_lines(self):
        basemap = FakeBasemap(dots=[[0, 0] for _ in range(3)],
                               color=[[None, None] for _ in range(3)])
        radar = [[None, None] for _ in range(6)]  # spy_h = height_cells*2
        lines = compose(basemap, radar, {}, graph_w=2, height_cells=3)
        assert len(lines) == 3

    def test_overlay_beats_radar(self):
        basemap = FakeBasemap(dots=[[0]], color=[[None]])
        # radar present at this cell with two distinct colors (would draw a
        # half-block if not overridden by the overlay)
        radar = [[(10, 20, 30)], [(40, 50, 60)]]
        overlays = {(0, 0): ("X", (9, 9, 9))}
        lines = compose(basemap, radar, overlays, graph_w=1, height_cells=1)
        assert "X" in lines[0]
        assert HALF_BLOCK not in lines[0]

    def test_radar_cell_contains_half_block(self):
        basemap = FakeBasemap(dots=[[0]], color=[[None]])
        radar = [[(10, 20, 30)], [(40, 50, 60)]]
        lines = compose(basemap, radar, {}, graph_w=1, height_cells=1)
        assert HALF_BLOCK in lines[0]

    def test_braille_cell_contains_dot_char(self):
        basemap = FakeBasemap(dots=[[5]], color=[[(1, 2, 3)]])
        radar = [[None], [None]]
        lines = compose(basemap, radar, {}, graph_w=1, height_cells=1)
        assert chr(0x2800 + 5) in lines[0]

    def test_empty_cell_is_space(self):
        basemap = FakeBasemap(dots=[[0]], color=[[None]])
        radar = [[None], [None]]
        lines = compose(basemap, radar, {}, graph_w=1, height_cells=1)
        stripped = _strip_ansi(lines[0])
        assert stripped == " "

    def test_overlay_background_is_blended_echo(self):
        # a label over the weather keeps the echo colour as its background
        # instead of punching a dark hole in the storm
        basemap = FakeBasemap(dots=[[0]], color=[[None]])
        radar = [[(10, 20, 30)], [(40, 50, 60)]]
        overlays = {(0, 0): ("X", (9, 9, 9))}
        lines = compose(basemap, radar, overlays, graph_w=1, height_cells=1)
        assert bg(*lerp((10, 20, 30), (40, 50, 60), 0.5)) in lines[0]

    def test_braille_geography_draws_over_echo(self):
        # coast/border braille stays visible on top of the weather, with the
        # blended echo colour as its background
        basemap = FakeBasemap(dots=[[5]], color=[[(1, 2, 3)]])
        radar = [[(10, 20, 30)], [(40, 50, 60)]]
        lines = compose(basemap, radar, {}, graph_w=1, height_cells=1)
        assert chr(0x2800 + 5) in lines[0]
        assert HALF_BLOCK not in lines[0]
        assert bg(*lerp((10, 20, 30), (40, 50, 60), 0.5)) in lines[0]

    def test_sea_mask_renders_solid_fill(self):
        basemap = FakeBasemap(dots=[[0]], color=[[None]], sea=[[True], [True]])
        radar = [[None], [None]]
        lines = compose(basemap, radar, {}, graph_w=1, height_cells=1)
        assert bg(*SEA_FILL) in lines[0]
        assert _strip_ansi(lines[0]) == " "  # equal halves render as a space

    def test_a_colour_in_effect_is_not_set_again(self, monkeypatch):
        from linecast.terminal import color as _color
        monkeypatch.setattr(_color, "_COLOR_MODE", "truecolor")
        basemap = FakeBasemap(dots=[[0, 0, 0]], color=[[None] * 3],
                              sea=[[True] * 3, [True] * 3])
        radar = [[None] * 3, [None] * 3]
        lines = compose(basemap, radar, {}, graph_w=3, height_cells=1)
        assert lines[0].count(bg(*SEA_FILL)) == 1
        assert _strip_ansi(lines[0]) == "   "

    def test_sea_half_cell_renders_half_block(self):
        # top sub-pixel water, bottom land -> a half-block splits the cell
        basemap = FakeBasemap(dots=[[0]], color=[[None]], sea=[[True], [False]])
        radar = [[None], [None]]
        lines = compose(basemap, radar, {}, graph_w=1, height_cells=1)
        assert HALF_BLOCK in lines[0]

    # A label over a cell takes the cell's colour as its background, which
    # is how these read what a translucent echo was blended into.
    _EDGE = (10, 20, 30, 128)

    def _cell(self, sea=None, under=None):
        basemap = FakeBasemap(dots=[[0]], color=[[None]], sea=sea)
        lines = compose(basemap, [[self._EDGE], [self._EDGE]], {(0, 0): ("X", (9, 9, 9))},
                        graph_w=1, height_cells=1, under=under)
        return lines[0]

    def test_partial_alpha_blends_toward_the_land_background(self):
        assert bg(*lerp(BG_PRIMARY, (10, 20, 30), 128 / 255)) in self._cell()

    def test_partial_alpha_blends_toward_sea_fill_over_water(self):
        line = self._cell(sea=[[True], [True]])
        assert bg(*lerp(SEA_FILL, (10, 20, 30), 128 / 255)) in line

    def test_partial_alpha_blends_toward_the_temperature_tint(self):
        tint = (110, 200, 110)
        line = self._cell(sea=[[True], [True]], under=[[tint], [tint]])
        assert bg(*lerp(tint, (10, 20, 30), 128 / 255)) in line

    def test_priority_order_across_row(self):
        # col0: overlay+radar -> overlay wins; col1: radar only -> half-block;
        # col2: braille dot only; col3: nothing -> space
        basemap = FakeBasemap(
            dots=[[0, 0, 7, 0]],
            color=[[None, None, (4, 5, 6), None]],
        )
        radar = [
            [(1, 1, 1), (10, 20, 30), None, None],
            [(1, 1, 1), (40, 50, 60), None, None],
        ]
        overlays = {(0, 0): ("Y", (9, 9, 9))}
        lines = compose(basemap, radar, overlays, graph_w=4, height_cells=1)
        line = lines[0]
        assert "Y" in line
        assert HALF_BLOCK in line
        assert chr(0x2800 + 7) in line
        assert _strip_ansi(line).count(" ") >= 1


class TestFrameAge:
    """What the header says of a frame's age."""

    @staticmethod
    def _age(frame_min, behind_min, layer="radar"):
        """The frame `frame_min` from the newest, itself `behind_min` old."""
        from datetime import datetime, timedelta, timezone
        from linecast.radar.view import frame_age
        clock = datetime(2026, 12, 24, 12, 0, tzinfo=timezone.utc)
        newest = clock - timedelta(minutes=behind_min)
        return frame_age(newest + timedelta(minutes=frame_min), newest, layer, clock)

    def test_the_newest_frame_is_now_while_it_is_recent(self):
        assert self._age(0, 0) == self._age(0, 25) == ""
        assert self._age(-20, 9) == "-20m"
        assert self._age(-60, 9) == "-1h"
        assert self._age(30, 9) == "+30m"

    def test_an_old_one_is_not(self):
        assert self._age(0, 45) == "-45m"
        assert self._age(-20, 45) == "-65m"
        assert self._age(0, 5 * 60 + 10) == "-5h"
        assert self._age(0, 26 * 60) == "-26h"

    def test_a_forecast_for_a_time_gone_by_is_behind_the_clock(self):
        assert self._age(30, 45) == "-15m"

    def test_the_hourly_clouds_are_given_longer(self):
        assert self._age(0, 100, "sat") == ""
        assert self._age(0, 240, "sat") == "-4h"


class TestHeaderPlace:
    def test_a_wide_place_name_is_cut_by_cells(self, monkeypatch):
        """A place too long for the header is cut to the room there is,
        counted in cells as the overflow is."""
        from datetime import datetime, timedelta, timezone
        from types import SimpleNamespace
        from linecast._plaintext import plain_text
        from linecast._runtime import RuntimeConfig
        from linecast.radar import view as radar
        from linecast.terminal.textwidth import visible_len

        now = datetime(2026, 9, 6, 21, 15, tzinfo=timezone(timedelta(hours=-4)))
        cols = 40
        runtime = RuntimeConfig(live=False, icons='plain', lang='ja', oneline=False)
        monkeypatch.setattr(radar, 'get_terminal_size', lambda: (cols, 24))
        monkeypatch.setattr(radar, '_now', lambda: now)
        radar._frames.use(SimpleNamespace(attribution='LibreWXR', current_frames=lambda: [
            SimpleNamespace(time=now, future=False)]))
        monkeypatch.setattr(radar, '_get_basemap', lambda *a: SimpleNamespace(
            city_overlays=lambda **kw: {}))
        monkeypatch.setattr(radar, '_load_frame', lambda *a: ([], 0))
        monkeypatch.setattr(radar._warnings, 'covers', lambda *a: False)
        monkeypatch.setattr(radar, 'compose', lambda *a, **kw: [''] * 22)
        monkeypatch.setattr(radar, 'has_radar', lambda *a: True)
        place = "東京都千代田区丸の内一丁目九番地"
        output, _failed = radar.render_radar(35.68, 139.77, place, 6, runtime=runtime)
        header = plain_text(output, lines=True).splitlines()[0]
        assert header.startswith("東京都千代…")
        # counted in characters, the overflow was more than the name had,
        # and the line ran past the edge uncut
        assert cols - 1 <= visible_len(header.rstrip()) <= cols


class TestFooterCredit:
    """The credit's phrase is the reader's language; the source's name
    and licence are as the source gives them, and are what a narrow
    footer keeps."""

    def _phrases(self, monkeypatch):
        from linecast.radar import i18n as radar_i18n
        from linecast.weather import i18n as weather_i18n
        monkeypatch.setitem(weather_i18n._STRINGS, "xx", {
            "credit_forecast": "Données météo de {source}"})
        monkeypatch.setitem(radar_i18n._STRINGS, "xx", {
            "credit_model": "Modèle de précipitations de {source} (pas de radar ici)"})

    def test_the_phrase_is_translated_and_the_name_and_licence_are_not(self, monkeypatch):
        from linecast.radar.sources import IEMSource, LibreWXRSource, RainViewerSource
        from linecast.radar.view import credit_rungs
        self._phrases(monkeypatch)
        assert credit_rungs(RainViewerSource, "xx") == (
            "Données météo de RainViewer", "RainViewer")
        assert credit_rungs(LibreWXRSource, "xx") == (
            "Données météo de LibreWXR · CC BY 4.0", "LibreWXR · CC BY 4.0")
        assert credit_rungs(LibreWXRSource, "xx", radar=False)[0] == (
            "Modèle de précipitations de LibreWXR (pas de radar ici) · CC BY 4.0")
        # RainViewer has no model of its own to warn of
        assert credit_rungs(RainViewerSource, "xx", radar=False)[0] == (
            "Données météo de RainViewer")
        assert credit_rungs(IEMSource, "xx") == ("NEXRAD · IEM", "NEXRAD · IEM")

    def test_a_footer_too_narrow_for_the_credit_keeps_what_is_owed(self, monkeypatch):
        from datetime import datetime, timezone
        from types import SimpleNamespace
        from linecast._plaintext import plain_text
        from linecast._runtime import RuntimeConfig
        from linecast.radar import frames
        from linecast.radar import view as radar
        from linecast.radar.sources import LibreWXRSource
        from linecast.terminal.textwidth import visible_len

        self._phrases(monkeypatch)
        now = datetime(2026, 10, 23, 14, 0, tzinfo=timezone.utc)
        runtime = RuntimeConfig(live=False, icons='plain', lang='xx', oneline=False)
        source = SimpleNamespace(credit=LibreWXRSource.credit, licence=LibreWXRSource.licence,
                                 models=True, current_frames=lambda: [
                                     SimpleNamespace(time=now, future=False)])
        before = frames.source()
        frames.use(source)
        try:
            monkeypatch.setattr(radar, '_get_basemap', lambda *a: SimpleNamespace(
                city_overlays=lambda **kw: {}))
            monkeypatch.setattr(radar, '_load_frame', lambda *a: ([], 0))
            monkeypatch.setattr(radar._warnings, 'covers', lambda *a: False)
            monkeypatch.setattr(radar, 'has_radar', lambda *a: False)
            feet = {}
            for cols in (100, 64, 30, 12):
                monkeypatch.setattr(radar, 'get_terminal_size', lambda c=cols: (c, 20))
                monkeypatch.setattr(radar, 'compose', lambda *a, **kw: [''] * 18)
                output, _failed = radar.render_radar(-20.0, 30.0, "Harare", 6, runtime=runtime)
                feet[cols] = plain_text(output, lines=True).splitlines()[-1].rstrip()
                assert visible_len(feet[cols]) <= cols, (cols, feet[cols])
        finally:
            frames.use(before)
        assert feet[100].startswith("Modèle de précipitations de LibreWXR (pas de radar ici)")
        assert feet[30] == "LibreWXR · CC BY 4.0"
        assert feet[12] == "LibreWXR · …"


class TestPrintedFrameFetches:
    """A printed frame's warnings and condition field are fetched beside
    its image: on a stalled network each was a timeout of its own, one
    after another."""

    def test_the_warnings_and_the_field_are_asked_while_the_image_is(self, monkeypatch):
        import threading
        from datetime import datetime, timezone
        from types import SimpleNamespace
        from linecast._runtime import RuntimeConfig
        from linecast.radar import frames
        from linecast.radar import view as radar

        before = frames.source()
        now = datetime(2026, 10, 23, 14, 0, tzinfo=timezone.utc)
        asked = {"warnings": threading.Event(), "field": threading.Event()}
        seen = {}

        def load_frame(*_args):
            # the image is on its way: the others must be out already
            seen.update({k: e.wait(2) for k, e in asked.items()})
            raise OSError("timed out")

        def warnings_at(when):
            asked["warnings"].set()
            return []

        def get_field(bbox, block):
            asked["field"].set()
            return None

        runtime = RuntimeConfig(live=False, icons='plain', lang='en', oneline=False)
        frames.use(SimpleNamespace(attribution='IEM', current_frames=lambda: [
            SimpleNamespace(time=now, future=False)]))
        try:
            monkeypatch.setattr(radar, 'get_terminal_size', lambda: (60, 20))
            monkeypatch.setattr(radar, '_get_basemap', lambda *a: SimpleNamespace(
                city_overlays=lambda **kw: {}))
            monkeypatch.setattr(radar, '_load_frame', load_frame)
            monkeypatch.setattr(radar, '_get_field', get_field)
            monkeypatch.setattr(radar._warnings, 'covers', lambda *a: True)
            monkeypatch.setattr(radar._warnings, 'warnings_at', warnings_at)
            monkeypatch.setattr(radar, 'compose', lambda *a, **kw: [''] * 18)
            monkeypatch.setattr(radar, 'has_radar', lambda *a: True)
            _out, failed = radar.render_radar(43.66, -70.25, "Portland", 6, runtime=runtime,
                                              layers=frozenset({"temp"}))
        finally:
            frames.use(before)
        assert failed
        assert seen == {"warnings": True, "field": True}


class TestHoverReadsTheWholeField:
    """With either condition layer drawn, the field in hand has the
    temperature, the wind and the gusts, so the chip under the pointer
    gives them all (issue #168). The header keeps to the layers drawn."""

    def _render(self, monkeypatch, layers, sea=None, wet=False):
        from datetime import datetime, timezone
        from types import SimpleNamespace
        from linecast._plaintext import plain_text
        from linecast._runtime import RuntimeConfig
        from linecast.radar import frames
        from linecast.radar import view as radar

        now = datetime(2026, 10, 23, 14, 0, tzinfo=timezone.utc)
        asked = []

        class Field:
            def nearest_time_idx(self, when):
                return 0

            def sample_temp(self, t, lon, lat):
                return 14.0

            def sample_wind(self, t, lon, lat):
                return 36.0, 45.0

            def sample_gust(self, t, lon, lat):
                return 58.0

        def get_field(bbox, block):
            asked.append(bbox)
            return Field()

        runtime = RuntimeConfig(live=False, icons='plain', lang='en', oneline=False)
        before = frames.source()
        frames.use(SimpleNamespace(attribution='IEM', current_frames=lambda: [
            SimpleNamespace(time=now, future=False)]))
        try:
            monkeypatch.setattr(radar, 'get_terminal_size', lambda: (80, 20))
            monkeypatch.setattr(radar, '_get_basemap', lambda *a: SimpleNamespace(
                city_overlays=lambda **kw: {}, sea=[[wet] * 80 for _ in range(36)]))
            monkeypatch.setattr(radar, '_load_frame', lambda *a: ([], 0))
            monkeypatch.setattr(radar, '_get_field', get_field)
            monkeypatch.setattr(radar, '_get_sea',
                                lambda bbox: asked.append("sea") or sea)
            monkeypatch.setattr(radar, '_temp_buffer', lambda *a: None)
            monkeypatch.setattr(radar._warnings, 'covers', lambda *a: False)
            monkeypatch.setattr(radar, 'compose', lambda *a, **kw: [''] * 18)
            monkeypatch.setattr(radar, 'has_radar', lambda *a: True)
            out, _failed = radar.render_radar(
                43.66, -70.25, "Portland", 6, runtime=runtime, mouse_pos=(40, 10),
                layers=frozenset(layers))
        finally:
            frames.use(before)
        text = plain_text(out, lines=True)
        header, _, rest = text.partition("\n")
        return header, rest, asked

    def test_the_chip_gives_the_wind_with_only_temperature_drawn(self, monkeypatch):
        header, rest, _asked = self._render(monkeypatch, {"temp"})
        assert "14°C" in header and "km/h" not in header
        assert "14°C  ↗ 36km/h  gusts 58km/h" in rest

    def test_the_chip_gives_the_temperature_with_only_wind_drawn(self, monkeypatch):
        header, rest, _asked = self._render(monkeypatch, {"wind"})
        assert "36km/h" in header and "°C" not in header
        assert "14°C  ↗ 36km/h  gusts 58km/h" in rest

    def test_no_layer_asks_for_no_field(self, monkeypatch):
        _header, rest, asked = self._render(monkeypatch, ())
        assert asked == []
        assert "°C" not in rest and "km/h" not in rest

    def test_over_water_the_chip_gives_the_sea(self, monkeypatch):
        sea = SimpleNamespace(sample=lambda lon, lat: 9.4)
        _header, rest, asked = self._render(monkeypatch, {"wind"}, sea=sea, wet=True)
        assert "14°C  ↗ 36km/h  gusts 58km/h  water 9°C" in rest
        assert "sea" in asked

    def test_over_land_the_sea_is_not_asked_for(self, monkeypatch):
        sea = SimpleNamespace(sample=lambda lon, lat: 9.4)
        _header, rest, asked = self._render(monkeypatch, {"wind"}, sea=sea, wet=False)
        assert "sea" not in asked
        assert "water" not in rest

    def test_a_lake_is_not_the_sea(self, monkeypatch):
        from linecast.radar import view as radar
        from linecast.radar.basemap import in_lake
        assert in_lake(-87.0, 43.0) and in_lake(-70.56, 43.85)   # Michigan, Sebago
        assert not in_lake(-70.0, 43.6) and not in_lake(-70.25, 43.66)
        monkeypatch.setattr(radar, 'in_lake', lambda lon, lat: True)
        sea = SimpleNamespace(sample=lambda lon, lat: 9.4)
        _header, rest, asked = self._render(monkeypatch, {"wind"}, sea=sea, wet=True)
        assert "sea" not in asked and "water" not in rest

    def test_no_layer_asks_for_no_sea_either(self, monkeypatch):
        sea = SimpleNamespace(sample=lambda lon, lat: 9.4)
        _header, rest, asked = self._render(monkeypatch, (), sea=sea, wet=True)
        assert asked == []
        assert "water" not in rest

    def test_a_sea_not_yet_in_hand_or_without_a_reading_is_left_out(self, monkeypatch):
        _header, rest, _asked = self._render(monkeypatch, {"temp"}, sea=None, wet=True)
        assert "14°C  ↗ 36km/h  gusts 58km/h" in rest and "water" not in rest
        lake = SimpleNamespace(sample=lambda lon, lat: None)
        _header, rest, _asked = self._render(monkeypatch, {"temp"}, sea=lake, wet=True)
        assert "water" not in rest
