"""The cloud strip, the time lines through the lower hourly rows, and the
hover chips on the hourly chart and the daily rows."""
import json
import re
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch

from linecast.terminal import color as _color
from linecast.terminal import theme as _theme
from linecast.terminal.textwidth import visible_len
from linecast._runtime import WeatherRuntime
from linecast.weather.daily import render_daily_mapped
from linecast.weather.hourly import (
    GUST_CALM_KMH, GUST_FULL_KMH, GUST_INK_KMH, _build_precip_blocks, _indicator_row,
    _render_braille_rows, _render_cloud_row, _render_gust_rows, _rule_inks, render_hourly,
)
from linecast.weather.narrative import _prose
from linecast.weather.style import CLOUD_RGB, DIM_RGB, MUTED_RGB, PRECIP_RAIN_RGB, TEXT
from linecast.weather.view import _build_daily_tooltip, _build_hover_tooltip

_FG = re.compile(r"\x1b\[38;2;(\d+);(\d+);(\d+)m")
_ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
# A full cell of a bar is a space on the bar's color
_FILLED = re.compile(r"\x1b\[48;2;(\d+;\d+;\d+)m (?:\x1b\[0m)?")
FIXTURE = Path(__file__).parent / "fixtures" / "open_meteo_forecast.json"


def _runtime(metric=False):
    return WeatherRuntime(live=False, icons="nerd", lang="en", oneline=False, metric=metric,
                          use_24h=True)


def _as_glyphs(text):
    """The text with each filled cell of a bar written as a █."""
    return _FILLED.sub("\x1b[38;2;\\1m█", text)


def _plain(text):
    return _ANSI.sub("", _as_glyphs(text))


def _colors(line):
    line = _as_glyphs(line)
    return [tuple(int(v) for v in m.groups()) for m in _FG.finditer(line)]


def _distance(a, b):
    return sum((x - y) ** 2 for x, y in zip(a, b))


def test_cloud_strip_fades_with_cover():
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        line = _render_cloud_row([0, 50, 100], 3)
    assert _plain(line) == " ▄▄"
    half, full = _colors(line)
    assert full == tuple(CLOUD_RGB)
    assert _distance(half, _theme.theme_bg) < _distance(full, _theme.theme_bg)


def test_cloud_strip_carries_the_hover_line():
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        line = _render_cloud_row([0, 100, 100], 3, indicator_cols={0: (255, 0, 0), 2: (255, 0, 0)},
                                 through_col=2)
    assert _plain(line) == "│▄▄"
    hair, plain_cell, tinted = _colors(line)
    assert hair == (255, 0, 0)
    assert plain_cell == tuple(CLOUD_RGB)
    assert tinted != plain_cell
    assert _distance(tinted, (255, 0, 0)) < _distance(plain_cell, (255, 0, 0))


def test_fixed_time_lines_stop_behind_the_cloud():
    # A now line or midnight divider draws where the sky is clear and goes
    # behind the strip where there is cloud: a darker cell in a fixed
    # column would read as less cloud.
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        line = _render_cloud_row([0, 100, 100], 3, indicator_cols={0: (255, 0, 0), 2: (255, 0, 0)})
    assert _plain(line) == "│▄▄"
    hair, plain_cell, behind = _colors(line)
    assert hair == (255, 0, 0)
    assert plain_cell == behind == tuple(CLOUD_RGB)


def test_hover_line_tints_its_way_through_the_bar():
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        lines = _build_precip_blocks([5.0] * 3, [100] * 3, [61] * 3, 3, n_rows=1,
                                     indicator_cols={1: (255, 255, 255)}, full=5.0, through_col=1)
    assert _plain(lines[0]) == "███"
    left, middle, right = _colors(lines[0])
    assert left == right == tuple(PRECIP_RAIN_RGB)
    assert _distance(middle, (255, 255, 255)) < _distance(left, (255, 255, 255))


def test_fixed_time_lines_stop_behind_the_bar():
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        # Two dry hours, so the column between them is clear of the bar
        lines = _build_precip_blocks([5.0, 0.0, 0.0, 5.0, 5.0], [100] * 5, [61] * 5, 5, n_rows=1,
                                     indicator_cols={0: (255, 255, 255), 2: (255, 255, 255)},
                                     full=5.0)
    row = _plain(lines[0])
    assert row[0] == row[4] == "█" and row[2] == "│"
    left, _, hair, _, right = _colors(lines[0])
    assert left == right == tuple(PRECIP_RAIN_RGB)
    assert hair == (255, 255, 255)


def test_no_two_neighbors_on_the_freezing_line_share_a_color():
    # Cells of one style can be laid out as one run of text, which drifts
    # off the grid where the font's braille is wider than a cell, and
    # takes a divider at its end along.
    row = [("\u2800", 30)] * 8
    with patch.object(_color, "_COLOR_MODE", "truecolor"), \
            patch("linecast.weather.hourly.DIM", _color.fg(*DIM_RGB)):
        [line] = _render_braille_rows([row], [0.0] * 8, {4}, _runtime(), rule=(0, "\u2840", 32))
    assert _plain(line) == "⡀⡀⡀⡀│⡀⡀⡀"
    inks = _colors(line)
    assert inks[4] == tuple(DIM_RGB)
    assert all(a != b for a, b in zip(inks, inks[1:]))
    assert all(abs(a - b) <= 1 for ink in inks for a, b in zip(ink, DIM_RGB))


def test_the_freezing_line_is_one_color_without_truecolor():
    for mode in ("256", "16", "none"):
        with patch.object(_color, "_COLOR_MODE", mode):
            even, odd = _rule_inks()
        assert even == odd


def test_indicator_row_is_only_the_lines():
    assert _indicator_row(5, {}) == ""
    row = _indicator_row(5, {1: (1, 2, 3), 4: (4, 5, 6)})
    assert _plain(row) == " │  │"


def _gusts(*kmh):
    """Gust speeds given in km/h, in the test runtime's wind unit."""
    return [_runtime().wind_from_kmh(v) for v in kmh]


def test_gust_strip_is_drawn_on_a_fixed_scale():
    # An eighth of the cell for each eighth of GUST_FULL_KMH, whatever the
    # forecast's own peak: a calm week stays low, and a gale past the
    # scale only fills the cell.
    assert GUST_FULL_KMH == 80
    [row] = _render_gust_rows(_gusts(0, 10, 40, 80, 120), 5, _runtime())
    assert _plain(row) == " ▁▄██"
    [calm] = _render_gust_rows(_gusts(10, 12, 10, 12, 10), 5, _runtime())
    assert _plain(calm) == "▁▁▁▁▁"


def test_gust_strip_fades_out_as_the_wind_drops():
    # One grey, full from GUST_INK_KMH up and fainter below it, down to
    # the background itself at GUST_CALM_KMH; the height is not touched.
    assert (GUST_CALM_KMH, GUST_INK_KMH) == (3, 32)
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        [row] = _render_gust_rows(_gusts(5, 8, 16, 24, 32, 80), 6, _runtime())
    assert _plain(row) == "▁▁▂▂▃█"
    inks = _colors(row)
    assert inks[-2:] == [tuple(MUTED_RGB)] * 2
    gaps = [_distance(ink, _theme.theme_bg) for ink in inks[:5]]
    assert gaps == sorted(gaps) and len(set(gaps)) == 5
    # A light air is within a twentieth of the way to the grey.
    assert gaps[0] < _distance(MUTED_RGB, _theme.theme_bg) * 0.05 ** 2


def test_gust_strip_keeps_the_grey_hue_while_it_fades():
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        [row] = _render_gust_rows(_gusts(16), 1, _runtime())
    [ink] = _colors(row)
    for got, bg, grey in zip(ink, _theme.theme_bg, MUTED_RGB):
        assert min(bg, grey) <= got <= max(bg, grey)


def test_gust_strip_keeps_its_scale_over_two_rows():
    top, bottom = _render_gust_rows(_gusts(0, 10, 40, 60, 80), 5, _runtime(), n_rows=2)
    assert _plain(top) == "   ▄█"
    assert _plain(bottom) == " ▂███"


def test_full_cells_of_a_bar_are_background():
    # A █ is only as tall as the font, so stacked rows come apart where
    # the line spacing is wider; a background fills the whole cell.
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        rows = (_render_gust_rows(_gusts(80, 80), 2, _runtime(), n_rows=2)
                + _build_precip_blocks([5.0] * 2, [100] * 2, [61] * 2, 2, n_rows=2, full=5.0))
    assert len(rows) == 4
    for row in rows:
        assert "█" not in row and len(_FILLED.findall(row)) == 2


def test_full_cells_of_a_bar_stay_glyphs_without_color():
    with patch.object(_color, "_COLOR_MODE", "none"):
        [gusts] = _render_gust_rows(_gusts(80, 80), 2, _runtime())
        [rain] = _build_precip_blocks([5.0] * 2, [100] * 2, [61] * 2, 2, full=5.0)
    assert gusts == rain == "██"


def test_gust_strip_lets_the_time_lines_through_a_calm_hour():
    [row] = _render_gust_rows(_gusts(0, 0, 40), 3, _runtime(), indicator_cols={0})
    assert _plain(row) == "│ ▄"


def test_no_gust_strip_without_gusts():
    assert _render_gust_rows([], 10, _runtime()) == []
    assert _render_gust_rows(_gusts(40, 40), 10, _runtime(), n_rows=0) == []


def test_render_hourly_names_the_rows_its_strips_hold():
    data = _hourly_data()
    data["hourly"]["wind_gusts_10m"] = [10.0] * len(data["hourly"]["time"])
    now = datetime.fromisoformat(data["hourly"]["time"][24])
    strips = {}
    lines = render_hourly(data, 60, n_braille_rows=2, n_precip_rows=2, now=now,
                          runtime=_runtime(), n_gust_rows=2, strips=strips)
    n = len(lines)
    assert strips == {"gusts": range(n - 5, n - 3), "cloud": range(n - 3, n - 2),
                      "precip": range(n - 2, n)}
    render_hourly(data, 60, n_braille_rows=2, n_precip_rows=1, now=now, runtime=_runtime(),
                  n_gust_rows=0, show_cloud=False, strips=strips)
    assert list(strips) == ["precip"]
    # A week with gusts worth a label has the labels' row above the strip
    data["hourly"]["wind_gusts_10m"][-1] = 40.0
    lines = render_hourly(data, 60, n_braille_rows=2, n_precip_rows=2, now=now,
                          runtime=_runtime(), n_gust_rows=2, strips=strips)
    n = len(lines)
    assert strips["wind"] == range(n - 6, n - 5)
    assert strips["gusts"] == range(n - 5, n - 3)


# The hover chip speaks for the row under the pointer.  The section starts
# at line 2 here; the wind labels and the strips sit on lines 7 to 10 of
# the screen.
_STRIPS = {"wind": range(4, 5), "gusts": range(5, 6), "cloud": range(6, 7),
           "precip": range(7, 8)}
_ROW = {"curve": 5, "wind": 7, "gusts": 8, "cloud": 9, "precip": 10}


def _chip_over(row, wind=4.0, gusts=7.0, cloud=80, chance=40, amount=0.05, strips=_STRIPS):
    data = _hourly_data(wind=wind)
    n = len(data["hourly"]["time"])
    data["hourly"]["wind_gusts_10m"] = [gusts] * n
    data["hourly"]["cloud_cover"] = [cloud] * n
    data["hourly"]["precipitation_probability"] = [chance] * n
    data["hourly"]["precipitation"] = [amount] * n
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        chip = _build_hover_tooltip(data, 30, _ROW[row], 2, 12, 100, 40, _runtime(),
                                    strips=strips)
    return chip


def _chip_text(row, **kwargs):
    return _plain(_chip_over(row, **kwargs))


def test_gust_strip_chip_gives_the_wind_however_light():
    text = _chip_text("gusts", wind=4.0, gusts=7.0)
    assert "4mph  gusts 7mph" in text
    assert "°" not in text and "Cloud" not in text and "chance" not in text
    # The wind labels' row above the strip answers the same
    assert _chip_text("wind", wind=4.0, gusts=7.0) == text
    # The curve's chip still leaves a light wind out
    assert "mph" not in _chip_text("curve", wind=4.0, gusts=7.0)
    assert "8mph  gusts 25mph" in _chip_text("curve", wind=8.0, gusts=25.0)


def test_cloud_strip_chip_gives_the_cover_however_thin():
    text = _chip_text("cloud", cloud=4)
    assert "Cloud 4%" in text
    assert "°" not in text and "mph" not in text and "chance" not in text
    # With the strip on screen the cover is its chip's alone
    assert "Cloud" not in _chip_text("curve", cloud=80)


def test_cloud_cover_is_on_the_curves_chip_when_the_strip_is_not_shown():
    strips = {"precip": range(7, 8)}
    assert "Cloud 80%" in _chip_text("curve", cloud=80, strips=strips)


def test_the_curves_chip_gives_every_wind_when_the_gust_strip_is_not_shown():
    # A short window drops the strip; the lightest wind is then on the
    # curve's chip, so there is always somewhere to read it (issue #156).
    strips = {"cloud": range(6, 7), "precip": range(7, 8)}
    assert "4mph  gusts 7mph" in _chip_text("curve", wind=4.0, gusts=7.0, strips=strips)
    assert "0mph  gusts 0mph" in _chip_text("curve", wind=0.0, gusts=0.0, strips=strips)


def test_rain_bar_chip_gives_the_chance_however_slim():
    text = _chip_text("precip", chance=5, amount=0.0)
    assert "5% chance" in text
    assert "°" not in text and "mph" not in text and "Cloud" not in text
    text = _chip_text("precip", chance=60, amount=0.05)
    assert "0.05″" in text and "60% chance" in text


def test_the_curves_chip_keeps_the_rain():
    text = _chip_text("curve", chance=60, amount=0.05)
    assert "°" in text
    assert "0.05″" in text and "60% chance" in text


def test_a_slim_chance_on_the_rain_bar_is_in_plain_ink():
    # The bar's shade at 5% is all but the background's, and unreadable
    chip = _chip_over("precip", chance=5, amount=0.0)
    faint = _theme.lerp_rgb(_theme.theme_bg, PRECIP_RAIN_RGB, 0.05)
    assert tuple(faint) not in _colors(chip)


def _hourly_data(hours=72, wind=0.0, uv=0.0):
    start = datetime.now().replace(minute=0, second=0, microsecond=0) - timedelta(hours=24)
    times = [(start + timedelta(hours=i)).isoformat(timespec="minutes") for i in range(hours)]
    return {
        "hourly_units": {"precipitation": "inch"},
        "hourly": {
            "time": times,
            "temperature_2m": [70.0] * hours,
            "apparent_temperature": [70.0] * hours,
            "precipitation": [0.05] * hours,
            "precipitation_probability": [40] * hours,
            "weather_code": [61] * hours,
            "wind_speed_10m": [wind] * hours,
            "wind_direction_10m": [90] * hours,
            "relative_humidity_2m": [50] * hours,
            "dew_point_2m": [50.0] * hours,
            "uv_index": [uv] * hours,
            "cloud_cover": [80] * hours,
        },
        "daily": {"time": [], "sunrise": [], "sunset": []},
    }


def test_reserved_rows_carry_the_time_lines():
    """A wind row reserved for a gale later in the week, with none in
    this window, still shows the now line and midnight dividers, and so
    does the gust strip under it through its calm hours."""
    data = _hourly_data(wind=0.0)
    data["hourly"]["wind_gusts_10m"] = [0.0] * (len(data["hourly"]["time"]) - 1) + [40.0]
    now = datetime.fromisoformat(data["hourly"]["time"][24])
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        lines = render_hourly(data, 60, n_braille_rows=2, n_precip_rows=1, now=now,
                              runtime=_runtime())
    plain = [_plain(line) for line in lines]
    wind_row, gust_row = plain[-4], plain[-3]  # wind, gusts, cloud, precip at the bottom
    for row in (wind_row, gust_row):
        assert set(row) <= {" ", "│"}
        assert "│" in row
    assert "▄" in plain[-2]


def test_hourly_chip_names_the_rain_and_the_cloud():
    data = _hourly_data()
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        chip = _build_hover_tooltip(data, 30, 5, 2, 12, 100, 40, _runtime())
    text = _plain(chip)
    assert "0.05″" in text
    assert "40% chance" in text
    assert "Cloud 80%" in text


def test_hourly_chip_shades_the_chance_like_the_bar():
    data = _hourly_data()
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        chip = _build_hover_tooltip(data, 30, 5, 2, 12, 100, 40, _runtime())
    expected = _theme.lerp_rgb(_theme.theme_bg, PRECIP_RAIN_RGB, 0.4)
    assert tuple(expected) in _colors(chip)


def test_daily_spans_cover_the_parts_they_name():
    data = json.loads(FIXTURE.read_text())
    lines, spans = render_daily_mapped(data, 100, _runtime())
    assert len(lines) == len(spans)
    assert all(0 < s["index"] < len(data["daily"]["time"]) for s in spans)
    for line, span in zip(lines, spans):
        plain = _plain(line)
        if "rain" in span["cols"]:
            a, b = span["cols"]["rain"]
            for mark in ("%", "″"):
                if mark in plain:
                    assert a <= visible_len(plain[:plain.rindex(mark)]) < b
        a, b = span["cols"]["bar"]
        assert visible_len(plain[:plain.index("°")]) >= a


def test_daily_chips_answer_for_each_part():
    data = json.loads(FIXTURE.read_text())
    runtime = _runtime()
    lines, spans = render_daily_mapped(data, 100, runtime)
    wet = next((k for k, s in enumerate(spans)
                if "rain" in s["cols"] and "″" in _plain(lines[k])), None)
    assert wet is not None, "the fixture should have a rainy day"
    daily_start = 20
    row = daily_start + wet + 1
    span = spans[wet]

    raw = {}
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        for field, (a, _b) in span["cols"].items():
            # A wide terminal, so the chip need not slide in from the edge.
            raw[field] = _build_daily_tooltip(data, a + 1, row, daily_start, spans,
                                              200, 40, runtime)
        off_row = _build_daily_tooltip(data, 1, daily_start + len(spans) + 1, daily_start, spans,
                                       100, 40, runtime)
    texts = {field: _plain(chip) for field, chip in raw.items()}
    assert off_row == ""
    day = datetime.fromisoformat(data["daily"]["time"][span["index"]]).strftime("%A")
    assert all(text.lstrip().startswith(day) for text in texts.values())
    assert re.search(r"\d+% chance of (rain|snow)", texts["rain"])
    assert re.search(r"\d\S*\u2033 between \d\d:\d\d and \d\d:\d\d", texts["rain"])
    assert re.search(r"heaviest around \d\d:\d\d", texts["rain"])
    assert texts["bar"].count("°") == 2
    assert "around" not in texts["bar"]
    assert any("\u2801" <= ch <= "\u28ff" for ch in texts["bar"])
    assert re.search(r"[A-Z][a-z]+", texts["day"].replace(day, ""))  # the conditions
    # The chip's left edge is at the pointer column, two rows below it.
    a = span["cols"]["rain"][0]
    assert f"\x1b[{row + 2};{a + 1}H" in raw["rain"]


def test_daily_chips_call_a_day_of_rain_rain():
    # Its row does, whatever the day's own code: an hour of snow in it
    data = _hourly_data()
    times = data["hourly"]["time"]
    date = times[30][:10]
    day = [t for t in times if t.startswith(date)]
    data["hourly"]["weather_code"] = [
        71 if t == day[-1] else 63 if t in day else 3 for t in times]
    data["hourly"]["precipitation"] = [0.05 if t in day else 0.0 for t in times]
    data["daily"] = {
        "time": [times[0][:10], date, "2099-01-01"],
        "temperature_2m_max": [50, 50, 50], "temperature_2m_min": [40, 40, 40],
        "precipitation_sum": [0.0, 1.2, 0.0], "snowfall_sum": [0.0, 0.03, 0.0],
        "precipitation_probability_max": [0, 90, 0], "weather_code": [3, 71, 3],
        "wind_speed_10m_max": [5, 5, 5],
    }
    runtime = _runtime()
    _, spans = render_daily_mapped(data, 120, runtime)
    chips = {field: _plain(_build_daily_tooltip(data, a + 1, 1, 0, spans, 200, 40, runtime))
             for field, (a, _) in spans[0]["cols"].items() if field in ("day", "rain")}
    assert "Rain" in chips["day"]
    assert "90% chance of rain" in chips["rain"] and "1.2″" in chips["rain"]


def test_daily_rain_chip_says_through_the_day_for_all_day_rain():
    data = _hourly_data()
    times = data["hourly"]["time"]
    date = times[30][:10]
    data["hourly"]["precipitation"] = [0.02 if t.startswith(date) else 0.0 for t in times]
    data["daily"] = {
        "time": [times[0][:10], date, "2099-01-01"],
        "temperature_2m_max": [70, 70, 70],
        "temperature_2m_min": [60, 60, 60],
        "precipitation_sum": [0, 0.48, 0],
        "precipitation_probability_max": [0, 90, 0],
        "weather_code": [61, 61, 0],
        "wind_speed_10m_max": [5, 5, 5],
        "wind_gusts_10m_max": [8, 8, 8],
        "sunrise": [], "sunset": [],
    }
    runtime = _runtime()
    lines, spans = render_daily_mapped(data, 100, runtime)
    k = next(k for k, s in enumerate(spans) if s["index"] == 1)
    a = spans[k]["cols"]["rain"][0]
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        text = _plain(_build_daily_tooltip(data, a + 1, 21 + k, 20, spans, 100, 40, runtime))
    assert "90% chance of rain" in text
    assert "0.48″ through the day" in text
    assert "between" not in text


def test_daily_rain_chip_gives_the_span_for_showers_at_either_end_of_the_day():
    data = _hourly_data()
    times = data["hourly"]["time"]
    date = times[30][:10]
    # Showers in the small hours and again at night, dry from 3am to 8pm
    data["hourly"]["precipitation"] = [
        0.06 if t.startswith(date) and not 3 <= int(t[11:13]) < 20 else 0.0 for t in times]
    data["daily"] = {
        "time": [times[0][:10], date, "2099-01-01"],
        "temperature_2m_max": [70, 70, 70],
        "temperature_2m_min": [60, 60, 60],
        "precipitation_sum": [0, 0.42, 0],
        "precipitation_probability_max": [0, 70, 0],
        "weather_code": [61, 80, 0],
        "wind_speed_10m_max": [5, 5, 5],
        "wind_gusts_10m_max": [8, 8, 8],
        "sunrise": [], "sunset": [],
    }
    runtime = _runtime()
    lines, spans = render_daily_mapped(data, 100, runtime)
    k = next(k for k, s in enumerate(spans) if s["index"] == 1)
    a = spans[k]["cols"]["rain"][0]
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        text = _plain(_build_daily_tooltip(data, a + 1, 21 + k, 20, spans, 100, 40, runtime))
    assert "through the day" not in text
    assert "0.42″ between 00:00 and 23:00" in text


def test_daily_snow_chip_gives_the_snow_not_its_water():
    data = _hourly_data()
    times = data["hourly"]["time"]
    date = times[30][:10]
    data["hourly"]["precipitation"] = [0.02 if t.startswith(date) else 0.0 for t in times]
    data["daily"] = {
        "time": [times[0][:10], date, "2099-01-01"],
        "temperature_2m_max": [30, 28, 30],
        "temperature_2m_min": [20, 18, 20],
        "precipitation_sum": [0, 0.48, 0],
        "snowfall_sum": [0, 3.4, 0],
        "precipitation_probability_max": [0, 90, 0],
        "weather_code": [3, 73, 3],
        "wind_speed_10m_max": [5, 5, 5],
        "wind_gusts_10m_max": [8, 8, 8],
        "sunrise": [], "sunset": [],
    }
    runtime = _runtime()
    lines, spans = render_daily_mapped(data, 100, runtime)
    k = next(k for k, s in enumerate(spans) if s["index"] == 1)
    a = spans[k]["cols"]["rain"][0]
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        text = _plain(_build_daily_tooltip(data, a + 1, 21 + k, 20, spans, 100, 40, runtime))
    assert "3.4″ through the day" in text
    assert "0.48″" not in text


def test_hourly_chip_leaves_off_a_slim_chance():
    data = _hourly_data()
    data["hourly"]["precipitation_probability"] = [15] * len(data["hourly"]["time"])
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        text = _plain(_build_hover_tooltip(data, 30, 5, 2, 12, 100, 40, _runtime()))
    assert "0.05″" in text
    assert "chance" not in text


def test_hourly_chip_gives_a_snowy_hours_snow_not_its_water():
    data = _hourly_data()
    n = len(data["hourly"]["time"])
    data["hourly"]["weather_code"] = [75] * n
    data["hourly"]["precipitation"] = [0.12] * n
    data["hourly"]["snowfall"] = [0.84] * n
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        text = _plain(_build_hover_tooltip(data, 30, 5, 2, 12, 100, 40, _runtime()))
    assert "0.8″" in text
    assert "0.12″" not in text
    # An hour of rain keeps its water, and so does one coded snow that
    # the model has laying no snow
    data["hourly"]["weather_code"] = [63] * n
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        text = _plain(_build_hover_tooltip(data, 30, 5, 2, 12, 100, 40, _runtime()))
    assert "0.12″" in text
    data["hourly"]["weather_code"] = [73] * n
    data["hourly"]["snowfall"] = [0.0] * n
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        text = _plain(_build_hover_tooltip(data, 30, 5, 2, 12, 100, 40, _runtime()))
    assert "0.12″" in text


def _hourly_chip_with_wind(wind, gusts):
    data = _hourly_data(wind=wind)
    data["hourly"]["wind_gusts_10m"] = [gusts] * len(data["hourly"]["time"])
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        return _plain(_build_hover_tooltip(data, 30, 5, 2, 12, 100, 40, _runtime(),
                                           strips=_STRIPS))


def test_hourly_chip_gives_the_wind_above_a_light_breeze():
    # The runtime's wind is in mph: 15 km/h is 9.3 of them, 30 is 18.6
    assert "mph" not in _hourly_chip_with_wind(9.0, 15.0)
    text = _hourly_chip_with_wind(12.0, 15.0)
    assert "12mph" in text
    assert "gusts" not in text


def test_hourly_chip_gives_the_gusts_of_a_gusty_hour():
    assert "8mph  gusts 25mph" in _hourly_chip_with_wind(8.0, 25.0)
    assert "20mph  gusts 30mph" in _hourly_chip_with_wind(20.0, 30.0)


def test_hourly_chip_gives_the_wind_of_a_forecast_without_gusts():
    data = _hourly_data(wind=12.0)
    with patch.object(_color, "_COLOR_MODE", "truecolor"):
        text = _plain(_build_hover_tooltip(data, 30, 5, 2, 12, 100, 40, _runtime()))
    assert "12mph" in text
    assert "gusts" not in text


def test_prose_lines_are_in_the_text_color():
    assert _prose("Rain later.").startswith(TEXT)
    assert _prose("") == ""


def _daily_data(wind_on_rain_day):
    n = 8
    wind = [5.0] * n
    wind[2] = 18.0
    if wind_on_rain_day:
        wind[1] = 18.0
    return {"daily": {
        "time": [f"2026-09-{12 + i:02d}" for i in range(n)],
        "temperature_2m_max": [66, 65, 68, 67, 80, 69, 76, 68],
        "temperature_2m_min": [55, 55, 52, 46, 52, 58, 53, 51],
        "precipitation_sum": [0, 0.22, 0, 0, 0, 0.19, 0, 0],
        "precipitation_probability_max": [0, 74, 10, 10, 10, 32, 32, 30],
        "weather_code": [3, 61, 3, 3, 3, 61, 3, 3],
        "wind_speed_10m_max": wind,
    }}


def test_daily_rain_and_wind_share_a_column_when_no_day_has_both():
    lines, spans = render_daily_mapped(_daily_data(False), 90, _runtime())
    rain_row, wind_row = _plain(lines[0]), _plain(lines[1])
    assert rain_row.endswith("Rain 0.22″")
    assert wind_row.endswith("Wind 18mph")
    assert visible_len(rain_row) == visible_len(wind_row)
    assert spans[0]["cols"]["rain"][1] == spans[1]["cols"]["wind"][1]
    assert "wind" not in spans[0]["cols"]
    assert "rain" not in spans[1]["cols"]


def test_daily_rain_and_wind_keep_their_columns_when_a_day_has_both():
    lines, spans = render_daily_mapped(_daily_data(True), 90, _runtime())
    assert _plain(lines[0]).endswith("Rain 0.22″  Wind 18mph")
    assert spans[0]["cols"]["rain"][1] < spans[0]["cols"]["wind"][0]


def test_daily_words_go_before_the_bar_is_squeezed():
    wide, _ = render_daily_mapped(_daily_data(True), 90, _runtime())
    middle, _ = render_daily_mapped(_daily_data(True), 80, _runtime())
    tight, spans = render_daily_mapped(_daily_data(True), 62, _runtime())
    assert "Rain 0.22″" in _plain(wide[0]) and "Wind" in _plain(wide[0])
    # "Rain" and "Wind" go before the condition does
    assert "Light rain" in _plain(middle[0])
    assert _plain(middle[0]).endswith("74%  0.22″  18mph")
    assert "Light rain" not in _plain(tight[0])
    assert _plain(tight[0]).endswith("74%  0.22″  18mph")
    a, b = spans[0]["cols"]["bar"]
    assert b - a >= 30


def test_the_weeks_lowest_low_keeps_its_label_at_every_width():
    # Westbrook, Sep 26 2026: a 52-55° day beside a 77° one. The scale
    # puts the 52 exactly three cells in, which float error once made
    # 2.9999... and so dropped the label at about half of all widths.
    data = {"daily": {
        "time": [f"2026-09-{25 + i:02d}" for i in range(8)],
        "temperature_2m_max": [66, 69, 58, 55, 58, 71, 77, 77],
        "temperature_2m_min": [55, 57, 55, 52, 54, 54, 57, 58],
        "precipitation_sum": [0] * 8,
        "precipitation_probability_max": [0] * 8,
        "weather_code": [3] * 8,
        "wind_speed_10m_max": [5.0] * 8,
    }}
    for width in range(40, 140):
        lines, _ = render_daily_mapped(data, width, _runtime())
        assert "52°" in _plain(lines[2]), width
