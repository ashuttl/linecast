"""Tests for the maps string table.

All supported languages, one key list. The table is checked for shape rather
than for meaning: every language carries every key, no value is empty,
and every placeholder survives translation — the three ways a
translation table actually breaks at runtime.
"""

import re

import pytest

from linecast.maps import i18n as _maps_i18n
from linecast._completion import LANG_CODES
from linecast.terminal.textwidth import visible_len
from linecast._i18n import VARIANTS
from linecast.maps.i18n import ms

TABLE = _maps_i18n._STRINGS
# The route's units read the same in most languages: written once, in
# English, and carried only where a language spells them otherwise, as
# the radar's and the weather's are.
SHARED = {"unit_m", "unit_km", "unit_ft", "unit_mi"}
KEYS = set(TABLE["en"]) - SHARED
# A regional variant's block holds only the keys it changes from its base.
LANGUAGES = sorted(set(TABLE) - set(VARIANTS))


def test_every_language_the_cli_offers_has_a_table():
    assert set(LANG_CODES) == set(TABLE)


@pytest.mark.parametrize("lang", LANGUAGES)
def test_every_language_carries_every_key(lang):
    assert set(TABLE[lang]) - SHARED == KEYS, sorted((set(TABLE[lang]) - SHARED) ^ KEYS)


@pytest.mark.parametrize("lang", sorted(VARIANTS))
def test_a_variant_changes_only_words_its_base_has(lang):
    base = TABLE[VARIANTS[lang]]
    assert set(TABLE[lang]) <= set(base), sorted(set(TABLE[lang]) - set(base))
    for key, value in TABLE[lang].items():
        assert value != base[key], (lang, key)


@pytest.mark.parametrize("lang", sorted(TABLE))
def test_no_value_is_empty_or_padded(lang):
    for key, value in TABLE[lang].items():
        assert value, (lang, key)
        assert value == value.strip(), (lang, key)


@pytest.mark.parametrize("lang", sorted(TABLE))
def test_placeholders_survive_translation(lang):
    # A dropped {err} is a KeyError at the worst possible moment; an
    # invented one is a KeyError in every language but English.
    for key, value in TABLE[lang].items():
        wanted = set(re.findall(r"{\w+}", TABLE["en"][key]))
        assert set(re.findall(r"{\w+}", value)) == wanted, (lang, key)


@pytest.mark.parametrize("lang", sorted(TABLE))
def test_the_hints_fit_a_narrow_terminal(lang):
    # The footer hint shares 80 columns with a scale bar and an
    # attribution line; a hint that overflows costs the bar.
    for key in ("hint", "hint_route", "search_hint", "steps_hint"):
        if key in TABLE[lang]:
            assert visible_len(TABLE[lang][key]) <= 44, (lang, key)


def test_a_long_credit_label_gives_way_rather_than_overrun(monkeypatch):
    # The footer's credits are rungs, longest first; a translated label
    # that makes every rung too wide leaves the footer bare, never wrapped.
    from linecast.maps import view
    monkeypatch.setitem(TABLE, "xx", {
        "credit_terrain": "Données de relief et de bathymétrie : {source}",
        "credit_clouds": "Couverture nuageuse de cette heure : {source}",
        "credit_lights": "Lumières nocturnes : {source}",
        "credit_lake_depths": "Profondeur des lacs : {source}"})
    for register, globe in (("terrain", False), ("terrain", True), ("street", False)):
        credits = view._credits(register, globe, True, True, True, lang="xx")
        assert "Données de relief" in credits[-1] or register == "street"
        for width in range(1, 160):
            foot = view._footer(credits, "", "hint", width, "xx")
            assert visible_len(foot) <= width, (register, globe, width)


@pytest.mark.parametrize("lang", sorted(TABLE))
def test_the_help_panel_entries_fit_their_column(lang):
    # 47 columns wide, 9 of them the key column, 3 for the frame.
    for key in TABLE[lang]:
        if key.startswith(("help_", "poi_")):
            assert visible_len(TABLE[lang][key]) <= 35, (lang, key)


def test_every_glyph_in_the_legend_has_a_name():
    from linecast.maps import style
    from linecast.maps.ui import HELP_GLYPHS
    assert {g for g, _k in HELP_GLYPHS} == set(style.GLYPH_INK)
    for _glyph, key in HELP_GLYPHS:
        assert key in KEYS


def test_a_missing_key_falls_back_to_english_per_key(monkeypatch):
    monkeypatch.setitem(TABLE, "xx", {"hint": "local hint"})
    assert ms("hint", "xx") == "local hint"
    assert ms("mode_street", "xx") == TABLE["en"]["mode_street"]


def test_an_unknown_language_is_english():
    assert ms("mode_terrain", "qq") == TABLE["en"]["mode_terrain"]


def test_an_unknown_key_returns_itself_rather_than_raising():
    assert ms("no_such_key", "fr") == "no_such_key"


def test_formatting_reaches_every_language():
    for lang in TABLE:
        assert "boom" in ms("unavailable", lang, err="boom")
        assert "boom" in ms("streets_unavailable", lang, err="boom")
