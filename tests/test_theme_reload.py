"""The theme can change under a live view.

_theme._apply swaps the palette and runs every registered rebuild, so
modules that derived colours at import — and modules that copied those
names out of them — all see the new theme.  The live loop learns of a
change from OSC replies parsed out of its own input stream.
"""

import colorsys
import os
import re
import select
import subprocess
import sys
import textwrap
from datetime import datetime, timezone
from types import SimpleNamespace

import pytest

from linecast.terminal import color as _color
from linecast.terminal import framebuffer as _framebuffer
from linecast.terminal import theme as _theme

from linecast.tides import view as tides

from linecast.sunshine import palette

from linecast.moon import view as moon
from linecast.moon import palette as moon_palette
from linecast.radar import basemap
from linecast.radar import render as _radar_render
from linecast.maps import style as _maps_style
from linecast.weather import alerts
from linecast.weather import view as _weather_view
from linecast.weather import style
from linecast.terminal.keys import read_key
from conftest import SRC


def _ansi(fg, bg):
    ansi = [(205, 0, 0), (0, 205, 0), (205, 205, 0), (0, 0, 205),
            (205, 0, 205), (0, 205, 205)]
    return tuple([bg] + ansi + [fg] + [(128, 128, 128)] + ansi + [fg])


LIGHT = ((20, 20, 24), (250, 250, 248), _ansi((20, 20, 24), (250, 250, 248)))
DARK = ((210, 210, 220), (18, 18, 24), _ansi((210, 210, 220), (18, 18, 24)))


@pytest.fixture
def restore_theme():
    saved = (_theme.theme_fg, _theme.theme_bg, _theme.theme_ansi,
             _theme.theme_available)
    mode = _color._COLOR_MODE
    yield
    # A test that patched the colour mode has it undone after this
    # fixture, not before: conftest's autouse fixture asks for
    # monkeypatch first, so it is torn down last.  Put the mode back
    # here, or the rebuild bakes the test's escapes into every module's
    # inks for whatever runs next in the process.
    _color._COLOR_MODE = mode
    _theme._apply(*saved[:3])
    _theme.theme_available = saved[3]


@pytest.mark.skipif(_theme.theme_legacy_mode, reason="legacy palette is fixed")
class TestApply:
    def test_bumps_generation_and_runs_hooks(self, restore_theme):
        gen = _theme.generation
        _theme._apply(*LIGHT)
        assert _theme.generation == gen + 1
        assert _theme.theme_bg == (250, 250, 248)
        assert _theme.is_light_theme()

    def test_import_time_palettes_follow(self, restore_theme):
        _theme._apply(*DARK)
        dark = (style.TEXT_RGB, palette.INFO_TEXT_RGB,
                tides.PILL_FG_RGB, moon_palette.MOON_SHADOW_RGB, basemap.SEA_FILL)
        _theme._apply(*LIGHT)
        light = (style.TEXT_RGB, palette.INFO_TEXT_RGB,
                 tides.PILL_FG_RGB, moon_palette.MOON_SHADOW_RGB, basemap.SEA_FILL)
        for d, lt in zip(dark, light):
            assert d != lt
        # text is ink on the new background, not the old one
        assert _theme.contrast_ratio(style.TEXT_RGB, (250, 250, 248)) >= 4.5
        assert _theme.contrast_ratio(tides.PILL_FG_RGB, (250, 250, 248)) >= 4.5
        # the ground follows the background; the inks keep the theme's hues
        assert _maps_style._light()
        assert _maps_style.ground_color() != _maps_style._GROUND_ANCHOR_DARK

    def test_themed_inks_follow_the_ansi_hues(self, restore_theme, monkeypatch):
        monkeypatch.setattr(_color, "_COLOR_MODE", "truecolor")
        _theme._apply(*DARK)
        canonical = _maps_style.PALETTE_DARK["water"]
        green = tuple((40, 160, 70) if 1 <= i <= 6 or 9 <= i <= 14 else c
                      for i, c in enumerate(DARK[2]))
        _theme._apply(DARK[0], DARK[1], green)
        assert _maps_style.PALETTE_DARK["water"] != canonical

    def test_land_cover_follows_the_ansi_hues(self, restore_theme, monkeypatch):
        from linecast.maps import paint
        monkeypatch.setattr(_color, "_COLOR_MODE", "truecolor")
        _theme._apply(*DARK)
        canonical = _maps_style.COVER_COLOR["wood"]
        green = tuple((40, 160, 70) if 1 <= i <= 6 or 9 <= i <= 14 else c
                      for i, c in enumerate(DARK[2]))
        _theme._apply(DARK[0], DARK[1], green)
        wood = _maps_style.COVER_COLOR["wood"]
        assert wood != canonical
        assert paint._COVER_RGB[_maps_style.COVER_ORDER.index("wood") + 1] == wood

    def test_track_imports_finds_the_copied_names(self):
        import types
        src = types.ModuleType("linecast._track_imports_probe")
        src.INK = (1, 2, 3)
        src.PAPER = (4, 5, 6)
        src.paint = lambda: None
        src.os = os
        sys.modules[src.__name__] = src
        ns = {"__name__": "probe", "INK": src.INK, "paint": src.paint, "os": os,
              "PAPER": (9, 9, 9), "LOCAL": (7, 7, 7)}
        try:
            n = len(_theme._reload_hooks)
            _theme.track_imports(ns, src.__name__)
            hook = _theme._reload_hooks.pop()
            assert len(_theme._reload_hooks) == n
            src.INK = (10, 20, 30)
            src.PAPER = (40, 50, 60)
            src.paint = lambda: 1
            hook()
        finally:
            del sys.modules[src.__name__]
        assert ns["INK"] == (10, 20, 30)         # copied at import: follows
        assert ns["paint"] is src.paint
        assert ns["PAPER"] == (9, 9, 9)          # the module's own: untouched
        assert ns["LOCAL"] == (7, 7, 7)
        assert ns["os"] is os

    def test_copied_names_are_re_imported(self, restore_theme):
        _theme._apply(*LIGHT)
        assert _color.BG_PRIMARY == (250, 250, 248)
        assert _radar_render.BG_PRIMARY == (250, 250, 248)
        assert _framebuffer.Framebuffer(2, 1).bg == (250, 250, 248)
        assert _weather_view.TEXT == style.TEXT
        assert _weather_view.TOOLTIP_BG_RGB == style.TOOLTIP_BG_RGB
        assert moon_palette.INFO_TEXT_RGB == palette.INFO_TEXT_RGB
        assert moon.PANEL_TEXT_RGB == moon_palette.PANEL_TEXT_RGB
        assert _radar_render.SEA_FILL == basemap.SEA_FILL


class TestLightThemeInk:
    """What a light theme must not turn dark.

    An ink contrast-checked against the page comes out dark on a light
    theme, which is right for text on the page and wrong for a sun, or
    for a number knocked out of a bar the page never touches.
    """

    def test_the_sun_keeps_its_colours_on_every_theme(self, restore_theme):
        _theme._apply(*DARK)
        drawn = (palette.SUN_DOT_RGB, palette.SUN_GLOW_RGB)
        _theme._apply(*LIGHT)
        assert (palette.SUN_DOT_RGB, palette.SUN_GLOW_RGB) == drawn
        for ink in drawn:
            assert _theme.luminance(ink) > 0.5

    def test_a_bar_label_takes_its_ink_from_the_bar(self, restore_theme):
        _theme._apply(*LIGHT)
        cold = style.TEMP_COLORS[0][1]   # the coldest fill: on a light page, a navy
        ink = style._knockout_ink(cold)
        assert _theme.luminance(ink) > 0.5        # white, not the page's ink
        assert _theme.contrast_ratio(ink, cold) >= 4.5
        pale = style._knockout_ink((250, 204, 21))
        assert _theme.luminance(pale) < 0.5

    def test_alert_modal_background_follows_the_theme(self, restore_theme, monkeypatch):
        monkeypatch.setattr(_color, "_COLOR_MODE", "truecolor")
        _theme._apply(*DARK)
        old_bg = alerts.bg(*alerts.MODAL_BG_RGB)
        _theme._apply(*LIGHT)
        new_bg = alerts.bg(*alerts.MODAL_BG_RGB)
        modal, _max_scroll = alerts.build_alert_modal(
            {"event": "Fog", "description": "Visibility is low."}, 80, 24)
        assert new_bg in modal
        assert old_bg not in modal
        assert _theme.contrast_ratio(
            alerts.TEXT_RGB, alerts.MODAL_BG_RGB) >= 4.5


class TestMoonGlyphs:
    @pytest.mark.parametrize("icons", ("nerd", "emoji", "plain"))
    @pytest.mark.parametrize("phase,dark,light", (
        (0, "\U000F0F64", "\U000F0F62"),  # new: dark disc on a light page
        (1, "\U000F0F67", "\U000F0F66"),  # waxing crescent: light at the right
        (2, "\U000F0F61", "\U000F0F63"),  # first quarter: shadow at the left
        (3, "\U000F0F68", "\U000F0F65"),  # waxing gibbous: thin shadow at the left
        (4, "\U000F0F62", "\U000F0F64"),  # full: light disc inside a dark outline
        (5, "\U000F0F66", "\U000F0F67"),
        (6, "\U000F0F63", "\U000F0F61"),
        (7, "\U000F0F65", "\U000F0F68"),
    ))
    def test_oneline_follows_theme_without_changing_phase(
            self, restore_theme, icons, phase, dark, light):
        from linecast._runtime import RuntimeConfig
        from linecast.astro.ephemeris import next_moon_phase_utc
        from linecast.moon.oneline import moon_oneline
        from linecast.moon.phase import moon_phase

        runtime = RuntimeConfig(live=False, icons=icons, lang="en", oneline=True)
        now = next_moon_phase_utc(datetime(2000, 1, 1, tzinfo=timezone.utc), phase / 8)
        index, name, canonical = moon_phase(now, runtime)
        assert index == phase
        for theme, icon in ((DARK, dark), (LIGHT, light), (DARK, dark)):
            _theme._apply(*theme)
            line = moon_oneline(now, 43.7, -70.3, runtime)
            expected = icon if icons == "nerd" else canonical
            assert f"{expected} {name}" in line
            assert moon_phase(now, runtime) == (index, name, canonical)

    def test_moon_panel_keeps_the_dark_sky_and_the_calendar_the_page(
            self, restore_theme, monkeypatch):
        import re
        from linecast._runtime import RuntimeConfig
        from linecast.moon import calendar

        _theme._apply(*LIGHT)
        runtime = RuntimeConfig(live=False, icons="nerd", lang="en", oneline=False)
        now = datetime(2000, 1, 21, tzinfo=timezone.utc)
        monkeypatch.setattr(moon, "get_terminal_size", lambda: (100, 30))
        panel = moon.render(now, 43.7, -70.3, runtime)
        assert "\U000F0F62" in panel and "\U000F0F64" not in panel

        monkeypatch.setattr(calendar, "get_terminal_size", lambda: (80, 10))
        grid = calendar.render_calendar(now, 43.7, -70.3, runtime, fullscreen=True)
        plain = re.sub(r"\x1b\[[0-9;]*m", "", grid)
        # The calendar is drawn on the light page, where the full Moon is
        # an outline in dark ink and the new Moon the filled disc
        assert re.search("21 +\U000F0F64", plain)
        assert re.search("6 +\U000F0F62", plain)

    def test_calendar_page_is_the_terminals_on_a_light_theme(self, restore_theme):
        from linecast.moon import palette as inks

        _theme._apply(*LIGHT)
        assert inks.MONTH_BG_RGB == _theme.theme_bg
        assert not _theme.is_light_theme(inks.SKY_RGB)   # the moon view's sky stays dark
        # a full Moon has an edge on the page, and a new Moon is dark on it
        assert inks.MONTH_LIT_RGB != inks.MONTH_BG_RGB
        assert _theme.contrast_ratio(inks.MONTH_NIGHT_RGB, inks.MONTH_BG_RGB) >= 4.5
        for ink in (inks.MONTH_TEXT_RGB, inks.MONTH_DIM_RGB, inks.MONTH_FAINT_RGB):
            assert _theme.luminance(ink) < _theme.luminance(inks.MONTH_BG_RGB)
        assert _theme.contrast_ratio(inks.MONTH_TEXT_RGB, inks.MONTH_BG_RGB) >= 4.5

        _theme._apply(*DARK)
        assert inks.MONTH_BG_RGB == inks.SKY_RGB == _theme.theme_bg
        assert inks.MONTH_LIT_RGB == inks.MOON_LIT_RGB
        assert inks.MONTH_TEXT_RGB == inks.PANEL_TEXT_RGB

    @pytest.mark.parametrize("principal", (False, True))
    def test_calendar_hover_uses_its_own_background(self, restore_theme, principal):
        from linecast._runtime import RuntimeConfig
        from linecast.moon import calendar
        from linecast.moon.readings import context

        _theme._apply(*LIGHT)
        runtime = RuntimeConfig(live=False, icons="nerd", lang="en", oneline=False)
        # The full moon of 21 January 2000, or a waning gibbous two days on:
        # on the light chip each takes its opposite's shape
        now = datetime(2000, 1, 21 if principal else 23, tzinfo=timezone.utc)
        ctx = context(now, 43.7, -70.3, runtime, None)
        phases = {now.date(): (4, now)} if principal else {}
        chip = calendar._hover_chip(now.date(), ctx, None, phases, (5, 5), 100, 30)
        shown, named = ("\U000F0F64", "\U000F0F62") if principal else ("\U000F0F67", "\U000F0F66")
        assert shown in chip and named not in chip

    def test_tide_month_and_year_marks_follow_theme(self, restore_theme):
        from linecast._runtime import RuntimeConfig
        from linecast.tides import month, year

        runtime = RuntimeConfig(live=False, icons="nerd", lang="en", oneline=False)
        first = datetime(2000, 1, 1, tzinfo=timezone.utc).date()
        for theme, new, full in ((LIGHT, "\U000F0F62", "\U000F0F64"),
                                 (DARK, "\U000F0F64", "\U000F0F62")):
            _theme._apply(*theme)
            marks = month._phase_marks(first, timezone.utc, runtime)
            assert marks[first.replace(day=6)] == new
            assert marks[first.replace(day=21)] == full
            row = year._moon_row(2000, 366, 366, timezone.utc, runtime)
            # One cell per day, including the glyph's ANSI escapes.
            import re
            plain = re.sub(r"\x1b\[[0-9;]*m", "", row)
            assert plain[5] == new and plain[20] == full

    def test_json_keeps_the_named_icon(self, restore_theme):
        from linecast._runtime import RuntimeConfig
        from linecast.moon.json import build_payload

        runtime = RuntimeConfig(live=False, icons="nerd", lang="en", oneline=False)
        now = datetime(2000, 1, 21, tzinfo=timezone.utc)
        _theme._apply(*DARK)
        dark = build_payload(now, 43.7, -70.3, runtime)
        _theme._apply(*LIGHT)
        assert build_payload(now, 43.7, -70.3, runtime) == dark
        assert dark["icon"] == "\U000F0F62" and dark["phase"] == "Full Moon"

    def test_sky_summary_and_hover_use_their_own_surfaces(self, restore_theme, monkeypatch):
        from linecast._runtime import RuntimeConfig
        from linecast.sky import view
        from linecast.sky.oneline import sky_oneline
        from linecast.sky.scene import Scene, default_view

        monkeypatch.setattr(_color, "_COLOR_MODE", "truecolor")
        _theme._apply(*LIGHT)
        runtime = RuntimeConfig(live=False, icons="nerd", lang="en", oneline=False)
        now = datetime(2000, 1, 21, tzinfo=timezone.utc)
        scene = Scene(now, 0, 0)
        assert scene.moon_alt > 0
        facing = default_view(scene, 200, 24)
        summary = sky_oneline(now, 0, 0, runtime)
        status = view._status_line(scene, now, runtime, facing, 200, "", 0, None, None)
        # On the terminal's light background, the full Moon is an outline
        # in dark ink. The sky's pale text ink would disappear here.
        ink = _theme.ensure_contrast(view.TEXT_RGB, _theme.theme_bg, minimum=4.5)
        assert _theme.luminance(ink) < _theme.luminance(_theme.theme_bg)
        for line in (summary, status):
            assert f"{_color.fg(*ink)}\U000F0F64" in line
        chip = view._chip((10, 10), [(9, 18, "moon", None)], scene, runtime,
                          200, 24, 200, 24, facing)
        assert "\U000F0F64" in chip

    @pytest.mark.parametrize("surface,icon", (
        ((15, 23, 42), "\U000F0F62"),
        ((250, 250, 248), "\U000F0F64"),
    ))
    def test_sky_status_reads_the_drawn_background(self, restore_theme, monkeypatch, surface, icon):
        from linecast._runtime import RuntimeConfig
        from linecast.sky import view
        from linecast.sky.scene import Scene, default_view

        _theme._apply(*LIGHT)
        runtime = RuntimeConfig(live=False, icons="nerd", lang="en", oneline=False)
        now = datetime(2000, 1, 21, tzinfo=timezone.utc)
        facing = default_view(Scene(now, 0, 0), 200, 24)
        paint = view._paint_sky

        def sky_surface(fb, scene, lens):
            omega = paint(fb, scene, lens)
            for row in fb.fb[-2:]:
                row[:] = [surface] * len(row)
            return omega

        monkeypatch.setattr(view, "_paint_sky", sky_surface)
        monkeypatch.setattr(view, "get_terminal_size", lambda: (200, 24))
        output = view.render(now, 0, 0, runtime, facing, fullscreen=True)
        assert icon in output.splitlines()[-1]


def _copied_names():
    """Every name a linecast module took by value from another with a
    module-level `from linecast... import`, as (module, local name,
    source module, source name); functions, classes and modules left out,
    since a theme change never replaces those."""
    import ast
    import importlib
    import pkgutil
    import types

    import linecast
    copies = []
    for info in pkgutil.walk_packages(linecast.__path__, "linecast."):
        if ".locales." in info.name or info.name.endswith("__main__"):
            continue
        module = importlib.import_module(info.name)
        with open(module.__file__, encoding="utf-8") as f:
            tree = ast.parse(f.read())
        for node in tree.body:
            if not (isinstance(node, ast.ImportFrom) and node.level == 0
                    and (node.module or "").startswith("linecast")):
                continue
            source = importlib.import_module(node.module)
            for alias in node.names:
                value = getattr(source, alias.name, None)
                if value is None or callable(value) or isinstance(value, types.ModuleType):
                    continue
                copies.append((module, alias.asname or alias.name, source, alias.name))
    return copies


@pytest.mark.skipif(_theme.theme_legacy_mode, reason="legacy palette is fixed")
def test_no_module_keeps_a_copy_of_the_old_theme():
    # A name taken with `from x import INK` is a copy: when the theme
    # changes, x rebuilds INK and the copy keeps the old colour unless
    # the module asked to follow it (_theme.track_imports at its tail).
    # In truecolor, so that an escape string is more than "" to compare;
    # the theme and the mode are put back by hand, in that order, since
    # the palettes rebuilt in truecolor must be rebuilt again without it.
    copies = _copied_names()
    saved = (_theme.theme_fg, _theme.theme_bg, _theme.theme_ansi, _theme.theme_available)
    mode, _color._COLOR_MODE = _color._COLOR_MODE, "truecolor"
    try:
        for theme in (LIGHT, DARK):
            _theme._apply(*theme)
            stale = [f"{module.__name__}.{local} (from {source.__name__})"
                     for module, local, source, name in copies
                     if getattr(module, local) != getattr(source, name)]
            assert not stale, "not re-imported after a theme change: " + ", ".join(stale)
    finally:
        _color._COLOR_MODE = mode
        _theme._apply(*saved[:3])
        _theme.theme_available = saved[3]


# The package imported in a child under one palette, as {"module.NAME":
# its colours} for every module-level value holding any: an (r, g, b), an
# escape string, or a container or class or function default with one in
# it.  The child is given two palettes. It imports everything under the
# first, lists the colours, changes to the second and lists them again;
# given one, it imports under it and lists once.  The modules the theme
# brings in with it are named too, since they are imported before any
# palette is set: the settings, the strings and the parsers.
_PALETTE_CHILD = textwrap.dedent("""
    import importlib, json, pkgutil, sys, types
    before = set(sys.modules)
    from linecast.terminal import theme
    early = sorted(name for name in set(sys.modules) - before
                   if name.startswith("linecast") and name != theme.__name__)
    palettes = json.loads(sys.argv[1])
    theme._apply(*palettes[0])
    import linecast
    names = sorted(info.name for info in pkgutil.walk_packages(linecast.__path__, "linecast.")
                   if not info.name.endswith(".__main__"))
    for name in names:
        importlib.import_module(name)

    def colours(value, depth=0):
        if depth > 6:
            return None
        if isinstance(value, str):
            return value if "\\x1b[" in value else None
        if (isinstance(value, tuple) and len(value) == 3
                and all(type(c) is int and 0 <= c <= 255 for c in value)):
            return list(value)
        if isinstance(value, dict):
            found = {repr(k): colours(v, depth + 1) for k, v in value.items()}
            return {k: c for k, c in found.items() if c is not None} or None
        if isinstance(value, (tuple, list)):
            found = [colours(v, depth + 1) for v in value]
            return found if any(c is not None for c in found) else None
        if isinstance(value, (set, frozenset)):
            found = (colours(v, depth + 1) for v in value)
            return sorted(json.dumps(c) for c in found if c is not None) or None
        if isinstance(value, types.FunctionType):
            defaults = (*(value.__defaults__ or ()), *(value.__kwdefaults__ or {}).values())
            return colours(defaults, depth + 1)
        if isinstance(value, type) and value.__module__.startswith("linecast"):
            return colours({k: v for k, v in vars(value).items()
                            if not k.startswith("__")}, depth + 1)
        return None

    def listing():
        out = {}
        for name in names:
            for attr, value in vars(sys.modules[name]).items():
                if not attr.startswith("__") and not isinstance(value, types.ModuleType):
                    found = colours(value)
                    if found is not None:
                        out[name + "." + attr] = found
        return out

    lists = [listing()]
    for palette in palettes[1:]:
        theme._apply(*palette)
        lists.append(listing())
    json.dump({"early": early, "lists": lists}, sys.stdout)
""")

# What terminal.color has memoised: the escape for each colour asked for
# so far.  Keyed by the colour, it cannot hold a wrong one, but what was
# asked differs with the palette.
_MEMOS = {"linecast.terminal.color._FG_MEMO", "linecast.terminal.color._BG_MEMO"}

# The two palettes differ in the text, the background and every ANSI hue,
# and each from the fallback the theme starts on.
_WARM = ((40, 30, 20), (245, 240, 225), tuple(
    [(245, 240, 225)] + [(170, 60, 30), (60, 150, 40), (180, 140, 0), (40, 80, 190),
                         (150, 50, 160), (20, 140, 150)] + [(40, 30, 20), (110, 110, 110)]
    + [(200, 80, 40), (80, 180, 60), (210, 170, 20), (60, 110, 220), (180, 80, 190),
       (40, 170, 180)] + [(20, 15, 10)]))


def test_every_colour_built_at_import_follows_a_theme_change():
    """A module that builds colours from the theme when it is imported
    builds them again when the theme changes, with theme.on_reload, and
    one that copies them out of another follows with theme.track_imports;
    a module that does neither keeps the old colours on screen until the
    view is restarted.  Imported under a dark palette and changed to a
    warm light one, every colour in the package must be what a fresh
    import under the light one makes.  Unlike the copied-names test
    above, this catches a module whose own palette never rebuilds."""
    import json
    env = dict(os.environ, PYTHONPATH=SRC, LINECAST_COLOR="truecolor", LINECAST_THEME="auto")
    children = [subprocess.Popen([sys.executable, "-c", _PALETTE_CHILD, json.dumps(palettes)],
                                 stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                 stderr=subprocess.PIPE, env=env, text=True)
                for palettes in ([DARK, _WARM], [_WARM])]
    results = []
    for child in children:
        out, err = child.communicate(timeout=120)
        assert child.returncode == 0, err
        results.append(json.loads(out))
    (dark, changed), (fresh,) = results[0]["lists"], results[1]["lists"]
    stale = sorted(name for name in set(changed) | set(fresh)
                   if changed.get(name) != fresh.get(name) and name not in _MEMOS)
    assert not stale, (
        "kept a colour from the palette before a theme change: " + ", ".join(stale)
        + ". A module that builds colours from the theme at import registers a"
          " rebuild with theme.on_reload; one that copies them from another calls"
          " theme.track_imports(globals(), that module) at its end.")
    # and the check saw the palette: hundreds of colours move with it,
    # none of them in a module imported before the first palette was set
    moved = {name for name in fresh if dark.get(name) != fresh[name]} - _MEMOS
    assert len(moved) > 100, sorted(moved)
    assert {"linecast.terminal.color.BG_PRIMARY", "linecast.weather.style.TEXT",
            "linecast.tides.year.BAND_FLOOD_RGB"} <= moved
    early = set(results[1]["early"])
    assert early and not [name for name in fresh if name.rsplit(".", 1)[0] in early]


@pytest.mark.skipif(_theme.theme_legacy_mode, reason="legacy palette is fixed")
class TestExtremeColors:
    """Below freezing the temperature colors deepen from the theme's
    blue and then pale toward ice, staying blue; past red they turn
    crimson and deepen toward a maroon."""

    ADWAITA_DARK = ((255, 255, 255), (28, 28, 31), (
        (36, 31, 49), (192, 28, 40), (46, 194, 126), (245, 194, 17),
        (30, 120, 228), (152, 65, 187), (10, 185, 220), (192, 191, 188),
        (94, 92, 100), (237, 51, 59), (87, 227, 137), (248, 228, 92),
        (81, 161, 255), (192, 97, 203), (79, 210, 253), (246, 245, 244)))

    # Gruvbox Dark's two blues are teals.
    GRUVBOX_DARK = ((235, 219, 178), (40, 40, 40), (
        (40, 40, 40), (204, 36, 29), (152, 151, 26), (215, 153, 33),
        (69, 133, 136), (177, 98, 134), (104, 157, 106), (168, 153, 132),
        (146, 131, 116), (251, 73, 52), (184, 187, 38), (250, 189, 47),
        (131, 165, 152), (211, 134, 155), (142, 192, 124), (235, 219, 178)))

    @staticmethod
    def _hue(rgb):
        return colorsys.rgb_to_hls(*(c / 255 for c in rgb))[0] * 360

    def test_colder_deepens_and_then_pales_to_ice(self, restore_theme):
        _theme._apply(*self.ADWAITA_DARK)
        rt = SimpleNamespace(celsius=False)
        freezing, deep, cold, ice = (style._temp_color(t, rt) for t in (32, 15, -10, -40))
        assert _theme.luminance(deep) < _theme.luminance(freezing)
        assert _theme.luminance(deep) < _theme.luminance(cold) < _theme.luminance(ice)
        for color in (deep, cold, ice):
            assert 190 <= self._hue(color) <= 240

    def test_the_scale_runs_to_forty_below(self, restore_theme):
        _theme._apply(*self.ADWAITA_DARK)
        rt = SimpleNamespace(celsius=False)
        assert style._temp_color(-40, rt) != style._temp_color(-20, rt)
        assert style._temp_color(-60, rt) == style._temp_color(-40, rt)

    def test_a_teal_blue_turns_toward_sky_blue_for_the_ice(self, restore_theme):
        _theme._apply(*self.GRUVBOX_DARK)
        rt = SimpleNamespace(celsius=False)
        assert self._hue(_theme.theme_ansi[4]) < 185
        assert 190 <= self._hue(style._temp_color(-40, rt)) <= 235

    def test_hotter_turns_crimson_and_deepens(self, restore_theme):
        _theme._apply(*self.ADWAITA_DARK)
        rt = SimpleNamespace(celsius=False)
        red, crimson, maroon = (style._temp_color(t, rt) for t in (95, 105, 115))
        assert 332 <= self._hue(crimson) <= 348
        assert _theme.luminance(maroon) < _theme.luminance(crimson) < _theme.luminance(red)
        assert _theme.contrast_ratio(maroon, _theme.theme_bg) >= 2.1
        assert style._temp_color(130, rt) == maroon

    def test_on_a_light_theme_the_ice_darkens_instead(self, restore_theme):
        _theme._apply(*LIGHT)
        rt = SimpleNamespace(celsius=False)
        deep, ice = style._temp_color(15, rt), style._temp_color(-40, rt)
        assert _theme.luminance(ice) < _theme.luminance(deep)
        crimson, maroon = style._temp_color(105, rt), style._temp_color(115, rt)
        assert _theme.luminance(maroon) < _theme.luminance(crimson)


class TestHueHelpers:
    def test_clamp_hue_turns_only_a_hue_outside_the_window(self):
        teal = (69, 133, 136)
        turned = _theme.clamp_hue(teal, 215, 20)
        assert round(_theme.hue_distance(turned, 215)) == 20
        h1, l1, s1 = colorsys.rgb_to_hls(*(c / 255 for c in teal))
        h2, l2, s2 = colorsys.rgb_to_hls(*(c / 255 for c in turned))
        assert abs(l1 - l2) < 0.01 and abs(s1 - s2) < 0.02
        sky = (30, 120, 228)
        assert _theme.clamp_hue(sky, 215, 20) == sky

    def test_hue_distance_goes_the_short_way_round(self):
        red = (220, 60, 50)
        assert _theme.hue_distance(red, 340) < 30
        assert _theme.hue_distance(red, 340) == pytest.approx(
            _theme.hue_distance(red, 340 - 360))


@pytest.fixture
def pipe():
    r, w = os.pipe()
    yield r, w
    for fd in (r, w):
        try:
            os.close(fd)
        except OSError:
            pass


def _replies(fg, bg, ansi):
    def hexpair(c):
        return "rgb:" + "/".join(f"{v:02x}{v:02x}" for v in c)
    out = [f"10;{hexpair(fg)}", f"11;{hexpair(bg)}"]
    out += [f"4;{i};{hexpair(c)}" for i, c in enumerate(ansi)]
    return out


@pytest.mark.skipif(_theme.theme_legacy_mode, reason="legacy palette is fixed")
class TestProbe:
    def test_query_goes_out_and_replies_complete_it(self, pipe, restore_theme):
        _theme._apply(*DARK)
        r, w = pipe
        assert _theme.request_probe(w)
        assert os.read(r, 4096).startswith(b"\x1b]10;?\x07\x1b]11;?\x07\x1b]4;0;?\x07")
        assert _theme.probe_pending()
        gen = _theme.generation
        replies = _replies(*LIGHT)
        for body in replies[:-1]:
            assert _theme.ingest_osc(body.encode()) is False
        assert _theme.ingest_osc(replies[-1].encode()) is True
        assert _theme.generation == gen + 1
        assert _theme.theme_bg == (250, 250, 248)
        assert not _theme.probe_pending()

    def test_a_probe_put_off_in_the_background_is_made_from_the_foreground(
            self, pipe, restore_theme, monkeypatch):
        """`linecast sky &` stands aside at import; after `fg` the live
        loop asks for the whole palette once."""
        monkeypatch.setattr(_theme, "theme_available", False)
        monkeypatch.setattr(_theme, "_stood_aside", True)
        assert _theme.can_reprobe() and _theme.stood_aside()
        r, w = pipe
        assert _theme.request_probe(w, full=False)
        assert os.read(r, 4096).startswith(b"\x1b]10;?\x07\x1b]11;?\x07\x1b]4;0;?\x07")
        assert not _theme.stood_aside()
        for body in _replies(*LIGHT):
            _theme.ingest_osc(body.encode())
        assert _theme.theme_available
        assert _theme.theme_bg == (250, 250, 248)

    def test_a_terminal_that_does_not_answer_it_is_asked_no_more(
            self, pipe, restore_theme, monkeypatch):
        monkeypatch.setattr(_theme, "theme_available", False)
        monkeypatch.setattr(_theme, "_stood_aside", True)
        assert _theme.request_probe(pipe[1])
        monkeypatch.setattr(_theme, "_probe", None)   # given up on, unanswered
        assert not _theme.can_reprobe()
        assert not _theme.request_probe(pipe[1])

    def test_same_answer_is_not_a_change(self, pipe, restore_theme):
        _theme._apply(*DARK)
        _theme.request_probe(pipe[1])
        gen = _theme.generation
        for body in _replies(*DARK):
            assert _theme.ingest_osc(body.encode()) is False
        assert _theme.generation == gen

    @pytest.mark.parametrize("before,after", ((DARK, LIGHT), (LIGHT, DARK)))
    def test_tmux_waits_for_the_default_colours_to_catch_up(
            self, pipe, restore_theme, monkeypatch, before, after):
        monkeypatch.setenv("TMUX", "/tmp/tmux-test/default,1,0")
        _theme._apply(*before)
        gen = _theme.generation
        # tmux forwards fresh ANSI slots but can keep the default colours
        # it read when the client attached. Repeated polls must leave the
        # whole old palette in place until those defaults catch up.
        for _ in range(2):
            assert _theme.request_probe(pipe[1])
            for body in _replies(before[0], before[1], after[2]):
                assert _theme.ingest_osc(body.encode()) is False
            assert not _theme.probe_pending()
            assert _theme.generation == gen
            assert (_theme.theme_fg, _theme.theme_bg, _theme.theme_ansi) == before

        assert _theme.request_probe(pipe[1])
        replies = _replies(*after)
        for body in replies[:-1]:
            assert _theme.ingest_osc(body.encode()) is False
        assert _theme.ingest_osc(replies[-1].encode()) is True
        assert (_theme.theme_fg, _theme.theme_bg, _theme.theme_ansi) == after
        assert _theme.generation == gen + 1
        assert not _theme.probe_pending()

    @pytest.mark.parametrize("changed", (0, 1))
    def test_tmux_accepts_a_change_to_either_default_colour(
            self, pipe, restore_theme, monkeypatch, changed):
        monkeypatch.setenv("TMUX", "/tmp/tmux-test/default,1,0")
        _theme._apply(*DARK)
        after = list(DARK)
        after[changed] = LIGHT[changed]
        assert _theme.request_probe(pipe[1])
        results = [_theme.ingest_osc(body.encode()) for body in _replies(*after)]
        assert results == [False] * 17 + [True]
        assert (_theme.theme_fg, _theme.theme_bg, _theme.theme_ansi) == tuple(after)

    @pytest.mark.parametrize("tmux", (None, ""))
    def test_ansi_only_changes_still_apply_outside_tmux(
            self, pipe, restore_theme, monkeypatch, tmux):
        if tmux is None:
            monkeypatch.delenv("TMUX", raising=False)
        else:
            monkeypatch.setenv("TMUX", tmux)
        _theme._apply(*DARK)
        assert _theme.request_probe(pipe[1])
        results = [_theme.ingest_osc(body.encode())
                   for body in _replies(DARK[0], DARK[1], LIGHT[2])]
        assert results == [False] * 17 + [True]
        assert (_theme.theme_fg, _theme.theme_bg, _theme.theme_ansi) == (
            DARK[0], DARK[1], LIGHT[2])

    def test_a_light_probe_asks_for_the_two_defaults_alone(self, pipe, restore_theme):
        """The periodic probe asks two questions, not eighteen, and with
        both answers as they were it is done."""
        _theme._apply(*DARK)
        r, w = pipe
        assert _theme.request_probe(w, full=False)
        assert os.read(r, 4096) == b"\x1b]10;?\x07\x1b]11;?\x07"
        gen = _theme.generation
        for body in _replies(*DARK)[:2]:
            assert _theme.ingest_osc(body.encode()) is False
        assert not _theme.probe_pending()
        assert _theme.generation == gen
        os.set_blocking(r, False)
        with pytest.raises(BlockingIOError):
            os.read(r, 4096)   # and asked nothing more

    @pytest.mark.parametrize("moved", (0, 1))
    def test_a_light_probe_that_sees_a_default_move_asks_for_the_palette(
            self, pipe, restore_theme, moved):
        _theme._apply(*DARK)
        r, w = pipe
        assert _theme.request_probe(w, full=False)
        os.read(r, 4096)
        after = list(DARK)
        after[moved] = LIGHT[moved]
        after[2] = LIGHT[2]
        for body in _replies(*after)[:2]:
            assert _theme.ingest_osc(body.encode()) is False
        assert os.read(r, 4096).startswith(b"\x1b]10;?\x07\x1b]11;?\x07\x1b]4;0;?\x07")
        assert _theme.probe_pending()
        replies = _replies(*after)
        for body in replies[:-1]:
            assert _theme.ingest_osc(body.encode()) is False
        assert _theme.ingest_osc(replies[-1].encode()) is True
        assert (_theme.theme_fg, _theme.theme_bg, _theme.theme_ansi) == tuple(after)

    def test_replies_without_a_probe_are_ignored(self, restore_theme):
        _theme._probe = None
        assert _theme.ingest_osc(b"11;rgb:ffff/ffff/ffff") is False

    def test_read_key_swallows_osc_and_reports_a_change(self, pipe, restore_theme):
        _theme._apply(*DARK)
        r, w = pipe
        qr, qw = os.pipe()
        try:
            _theme.request_probe(qw)
        finally:
            os.close(qr)
            os.close(qw)
        replies = _replies(*LIGHT)
        for body in replies[:-1]:
            os.write(w, b"\x1b]" + body.encode() + b"\x07")
            assert read_key(r) is None
        # ST-terminated, the other legal ending
        os.write(w, b"\x1b]" + replies[-1].encode() + b"\x1b\\")
        assert read_key(r) == "theme"
        # and the key after it is still a key
        os.write(w, b"q")
        assert read_key(r) == "quit"


CHILD = textwrap.dedent("""
    import sys
    from linecast.terminal import theme as _theme
    from linecast.terminal.live import live_loop
    def render(offset_minutes=0, **kw):
        sys.stderr.write("BG %r\\n" % (_theme.theme_bg,))
        sys.stderr.flush()
        return "."
    live_loop(render, interval=5)
""")


def _reply_bytes(fg, bg, ansi):
    return b"".join(b"\x1b]" + r.encode() + b"\x07" for r in _replies(fg, bg, ansi))


@pytest.mark.skipif(not hasattr(os, "openpty"), reason="needs a pty")
def test_live_loop_re_inks_when_the_terminal_changes(tmp_path):
    """The real live loop on a pty: we play the terminal, answer its
    palette queries, then answer differently and expect a repaint in
    the new colours."""
    import time
    master, slave = os.openpty()
    env = dict(os.environ, TERM="xterm-256color", COLORTERM="truecolor",
               LINECAST_THEME="auto", LINECAST_THEME_TIMEOUT_MS="1000",
               LINECAST_THEME_POLL="0.2", LINECAST_THEME_WATCH="",
               PYTHONPATH=SRC)
    env.pop("NO_COLOR", None)
    proc = subprocess.Popen([sys.executable, "-c", CHILD], stdin=slave,
                            stdout=slave, stderr=subprocess.PIPE, env=env,
                            close_fds=True)
    os.close(slave)
    os.set_blocking(proc.stderr.fileno(), False)
    palette = DARK
    seen, errbuf, outbuf = [], b"", b""
    deadline = time.monotonic() + 15
    try:
        while time.monotonic() < deadline:
            ready, _, _ = select.select([master, proc.stderr], [], [], 0.1)
            if master in ready:
                try:
                    outbuf += os.read(master, 65536)
                except OSError:
                    break
                # Answer each question as a terminal does, in order: the
                # light probes ask for the two defaults alone.
                replies = dict(zip((b"10", b"11", *(b"4;%d" % i for i in range(16))),
                                   (r.encode() for r in _replies(*palette))))
                answered = 0
                for match in re.finditer(rb"\x1b\](10|11|4;\d+);\?\x07", outbuf):
                    os.write(master, b"\x1b]" + replies[match.group(1)] + b"\x07")
                    answered = match.end()
                outbuf = outbuf[answered:]
            if proc.stderr in ready:
                chunk = proc.stderr.read()
                if chunk:
                    errbuf += chunk
                    while b"\n" in errbuf:
                        line, errbuf = errbuf.split(b"\n", 1)
                        if line.startswith(b"BG "):
                            seen.append(line.decode())
            if seen and palette is DARK and seen[-1] == "BG (18, 18, 24)":
                palette = LIGHT   # the user switches themes
            if "BG (250, 250, 248)" in seen:
                break
        os.write(master, b"q")
        # Keep draining the pty until the child is gone: its teardown
        # restores the tty with TCSADRAIN, which on macOS waits for the
        # master to read every pending byte before it returns.
        deadline = time.monotonic() + 5
        while proc.poll() is None and time.monotonic() < deadline:
            if select.select([master], [], [], 0.05)[0]:
                try:
                    os.read(master, 65536)
                except OSError:
                    # EIO: the child closed its side of the pty, which
                    # happens a beat before it can be reaped
                    break
        proc.wait(timeout=5)
    finally:
        if proc.poll() is None:
            proc.kill()
        os.close(master)
    assert "BG (18, 18, 24)" in seen, (seen, errbuf)
    assert "BG (250, 250, 248)" in seen, (seen, errbuf)


def _idle_loop(monkeypatch, seconds, watch="", at=None):
    """live_loop left alone for `seconds` on a fake terminal and clock,
    with `at`'s (seconds in, fn) run once on the way. Returns the
    timeout of every wait, the probes sent as (seconds in, full?), and
    the clock."""
    import io
    from linecast.terminal import live as _live
    clock = [1000.0]
    waits, probes = [], []

    hooks = [at] if at else []

    def wait(timeout):
        waits.append(timeout)
        clock[0] += timeout
        if hooks and clock[0] - 1000 >= hooks[0][0]:
            hooks.pop()[1]()
        if clock[0] - 1000 > seconds:
            raise KeyboardInterrupt
        return 'timeout'

    class Out(io.StringIO):
        def fileno(self):
            return 1

    terminal = SimpleNamespace(fd=0, install=lambda: None, set_cbreak=lambda: None,
                               suspend_pending=False, drain=lambda: None,
                               close=lambda: None, settle=lambda timeout, replies=1: None,
                               wait=wait)
    monkeypatch.setattr(_live._term, "LiveTerminal", lambda fd: terminal)
    monkeypatch.setattr(_live, "_time", SimpleNamespace(
        monotonic=lambda: clock[0], time=lambda: clock[0]))
    monkeypatch.setenv("LINECAST_FRAME_SYNC", "0")
    monkeypatch.setenv("LINECAST_THEME_POLL", "2")
    monkeypatch.setenv("LINECAST_THEME_WATCH", watch)
    monkeypatch.setattr(_theme, "can_reprobe", lambda: True)
    monkeypatch.setattr(_theme, "probe_pending", lambda: False)
    monkeypatch.setattr(_theme, "request_probe", lambda fd, full=True: (
        probes.append((round(clock[0] - 1000, 3), full)), True)[1])
    monkeypatch.setattr(_live.sys, "stdin", SimpleNamespace(fileno=lambda: 0))
    monkeypatch.setattr(_live.sys, "stdout", Out())
    monkeypatch.setattr(_framebuffer, "get_terminal_size", lambda: (80, 24))
    _live.live_loop(lambda **kw: ".", interval=3600)
    return waits, probes, clock


def test_an_idle_view_sleeps_until_a_probe_is_due(monkeypatch):
    """It woke ten times a second to look, and asked all eighteen colours
    every two seconds. Now it sleeps to the next probe, which asks for
    the two defaults, and for the whole palette every ten seconds."""
    waits, probes, _clock = _idle_loop(monkeypatch, 65)
    assert len(waits) < 40
    assert [t for t, full in probes if full] == [10, 20, 30, 40, 50, 60]
    assert [t for t, full in probes if not full] == [
        t for t in range(2, 66, 2) if t % 10]


def test_a_changed_watch_file_is_seen_within_half_a_second(tmp_path, monkeypatch):
    """Omarchy's theme marker is looked at twice a second, and a change
    to it asks for the whole palette at once, then briskly for a while."""
    watch = tmp_path / "theme.name"
    watch.write_text("tokyo-night")
    # a second apart: NTFS keeps a file's times to 100 ns, so on Windows
    # one nanosecond and two are the same time
    os.utime(watch, ns=(10**9, 10**9))

    def switch():
        os.utime(watch, ns=(2 * 10**9, 2 * 10**9))
    waits, probes, _clock = _idle_loop(monkeypatch, 12, watch=str(watch), at=(7.2, switch))
    assert max(waits) <= 0.5
    after = [(t, full) for t, full in probes if t > 7.2]
    assert after[0] == (7.5, True)
    assert all(full for t, full in after if t < 11.5)


@pytest.mark.parametrize("background,foreground", [
    ((28, 28, 38), (180, 185, 210)),
    ((250, 250, 248), (35, 35, 40)),
])
def test_chip_text_contrast(background, foreground, monkeypatch):
    monkeypatch.setattr(_theme, "theme_bg", background)
    monkeypatch.setattr(_theme, "theme_fg", foreground)
    surface, text, secondary = _theme.chip_inks()
    assert _theme.contrast_ratio(text, surface) >= 4.5
    assert _theme.contrast_ratio(secondary, surface) >= 4.5
