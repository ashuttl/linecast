"""linecast prose: the undocumented command that reads the weather prose
over a frozen set of forecasts."""

import json
import sys
from datetime import datetime, timedelta
from io import StringIO
from unittest import mock

import pytest

from linecast import prose
from linecast import __main__ as cli
from linecast.weather.narrative import narrative_lines, narrative_text


def _record(**overrides):
    """A frozen place with a comparison and a wind-chill sentence to say."""
    record = {
        "name": "Testville", "lat": 0.0, "lng": 0.0, "metric": False,
        "now": "2026-07-15T12:00:00",
        "data": {
            "current": {"temperature_2m": 40, "apparent_temperature": 30,
                        "relative_humidity_2m": 70, "wind_speed_10m": 18,
                        "wind_gusts_10m": 36, "weather_code": 3},
            "daily": {"time": ["2026-07-14", "2026-07-15", "2026-07-16"],
                      "sunrise": ["2026-07-14T05:40", "2026-07-15T05:40", "2026-07-16T05:40"],
                      "sunset": ["2026-07-14T20:55", "2026-07-15T20:55", "2026-07-16T20:55"],
                      "temperature_2m_max": [60, 62, 63], "temperature_2m_min": [50, 51, 52],
                      "precipitation_sum": [0, 0, 0], "precipitation_probability_max": [0, 0, 0],
                      "weather_code": [3, 3, 3]},
            "hourly": {},
        },
    }
    record.update(overrides)
    return record


class TestTrace:
    def test_every_candidate_is_recorded_and_the_chosen_ones_marked(self):
        record = _record()
        trace = []
        runtime = prose.runtime_for("en", False)
        rows = narrative_lines(record["data"], datetime(2026, 7, 15, 12), 1000, runtime,
                               trace=trace)
        said = prose._ANSI.sub("", " ".join(rows))

        assert [t["text"] for t in trace if t["chosen"]] == [
            "The wind is making it feel colder",
            "Today's high will be about the same as yesterday's",
        ]
        for entry in trace:
            assert set(entry) == {"salience", "at", "text", "chosen"}
            assert (entry["text"] in said) == entry["chosen"]

    def test_the_trace_is_optional(self):
        record = _record()
        runtime = prose.runtime_for("en", False)
        assert narrative_lines(record["data"], datetime(2026, 7, 15, 12), 1000, runtime)

    def test_trace_lines_mark_the_chosen(self):
        lines = prose.trace_lines([
            {"salience": 3, "at": 0.0, "text": "Now", "chosen": True},
            {"salience": 2, "at": float("inf"), "text": "Then", "chosen": False},
        ])
        assert lines[0].startswith("* 3")
        assert lines[1].startswith("  2")
        assert "week" in lines[1]

    def test_chosen_trace_records_inherited_tomorrow_and_paragraph_order(self):
        night = datetime(2026, 7, 15, 21, 0)
        hours = [night + timedelta(hours=k) for k in range(26)]
        codes = [0] * 17 + [61] * 4 + [0] * 5
        data = {
            "daily": {**_record()["data"]["daily"], "temperature_2m_max": [70, 72, 67]},
            "hourly": {
                "time": [h.isoformat(timespec="minutes") for h in hours],
                "weather_code": codes,
                "precipitation_probability": [90 if c else 0 for c in codes],
            },
        }
        trace = []
        paragraph = narrative_text(data, night, prose.runtime_for("en", False), trace=trace)

        assert paragraph == (
            "Tomorrow's high will be a bit cooler than today's. "
            "Light rain from 14:00 to 18:00."
        )
        assert [t["text"] for t in trace if t["chosen"]] == [
            "Tomorrow's high will be a bit cooler than today's",
            "Light rain from 14:00 to 18:00",
        ]
        assert any(line.startswith("* ") and line.endswith("  Light rain from 14:00 to 18:00")
                   for line in prose.trace_lines(trace))

    def test_chosen_trace_records_period_elision_and_keeps_unchosen_preview(self):
        noon = datetime(2026, 7, 15, 12, 0)
        hours = [noon + timedelta(hours=k) for k in range(26)]
        codes = [0] * 7 + [45] * 4 + [0] * 15
        gusts = [10] * 8 + [42, 40] + [10] * 16
        # Add a low-salience next-rain candidate alongside 4 higher-salience
        # sentences so one candidate stays unchosen and keeps its preview.
        data = {
            "current": {
                "temperature_2m": 40, "apparent_temperature": 30,
                "relative_humidity_2m": 70, "wind_speed_10m": 18,
                "wind_gusts_10m": 18, "weather_code": 0,
            },
            "daily": {
                "time": ["2026-07-14", "2026-07-15", "2026-07-16", "2026-07-17", "2026-07-18"],
                "sunrise": ["2026-07-14T05:40"] * 5,
                "sunset": ["2026-07-14T20:55"] * 5,
                "temperature_2m_max": [70, 78, 72, 72, 72],
                "temperature_2m_min": [50, 51, 52, 52, 52],
                "precipitation_sum": [0, 0, 0, 0, 0.5],
                "precipitation_probability_max": [0, 0, 0, 0, 80],
                "weather_code": [0, 0, 0, 0, 63],
            },
            "hourly": {
                "time": [h.isoformat(timespec="minutes") for h in hours],
                "weather_code": codes,
                "wind_gusts_10m": gusts,
            },
        }
        trace = []
        paragraph = narrative_text(data, noon, prose.runtime_for("en", False), trace=trace)

        chosen = [t["text"] for t in trace if t["chosen"]]
        unchosen = [t["text"] for t in trace if not t["chosen"]]
        assert chosen == [
            "The wind is making it feel colder",
            "Today's high will be 8° warmer than yesterday's",
            "Fog this evening, clearing around 23:00",
            "Gusts to 42\u00a0mph then",
        ]
        assert all(text in paragraph for text in chosen)
        assert "this evening" not in chosen[-1]
        assert unchosen and all(text not in paragraph for text in unchosen)


class TestWindUnits:
    def test_a_metres_per_second_language_gets_converted_wind(self):
        record = _record(metric=True)
        record["data"]["hourly"] = {"wind_gusts_10m": [36.0, None]}
        data = prose.wind_for(record["data"], prose.runtime_for("ja", True))

        assert data["current"]["wind_gusts_10m"] == pytest.approx(10.0)
        assert data["hourly"]["wind_gusts_10m"] == [pytest.approx(10.0), None]
        # The frozen record is untouched
        assert record["data"]["current"]["wind_gusts_10m"] == 36

    def test_a_kilometres_per_hour_language_reads_the_data_as_is(self):
        record = _record(metric=True)
        data = prose.wind_for(record["data"], prose.runtime_for("fr", True))
        assert data is record["data"]


class TestShow:
    def test_prints_a_heading_and_a_paragraph_per_language(self):
        out = StringIO()
        said = prose.show([_record()], ["en", "ja"], 200, out=out)
        text = out.getvalue()

        assert "Testville   Wed 12:00   Overcast 40°F, feels 30°F" in text
        assert "    en  The wind is making it feel colder." in text
        assert "    ja  " in text
        assert set(said["testville"]) == {"en", "ja"}
        assert said["testville"]["en"].endswith("as yesterday's.")

    def test_continuation_lines_sit_under_the_first(self):
        out = StringIO()
        prose.show([_record()], ["en"], 50, out=out)
        lines = out.getvalue().splitlines()
        first = next(line for line in lines if line.startswith("    en  "))
        after = lines[lines.index(first) + 1]
        assert after.startswith(" " * len("    en  "))
        assert not after.startswith(" " * (len("    en  ") + 1))

    def test_data_adds_the_days_table(self):
        out = StringIO()
        prose.show([_record()], ["en"], 200, data=True, out=out)
        assert " yest " in out.getvalue()
        assert "today " in out.getvalue()

    def test_trace_adds_the_candidates(self):
        out = StringIO()
        prose.show([_record()], ["en"], 200, trace=True, out=out)
        assert "[en]" in out.getvalue()
        assert "* 3   +0.0h  The wind is making it feel colder" in out.getvalue()


class TestDiff:
    def test_only_changed_paragraphs_are_listed(self):
        before = {"a": {"en": "Same.", "ja": "同じ。"}, "b": {"en": "Old."}}
        after = {"a": {"en": "Same.", "ja": "同じ。"}, "b": {"en": "New."}, "c": {"en": "Unseen."}}
        assert prose.diff_lines(before, after) == ["b [en]", "  - Old.", "  + New."]

    def test_silence_is_written_out(self):
        assert prose.diff_lines({"a": {"en": ""}}, {"a": {"en": "Said."}}) == [
            "a [en]", "  - (nothing to say)", "  + Said."]


class TestLanguages:
    def test_all_is_every_language_with_its_variants(self):
        every = prose.languages("all")
        assert set(prose.LANGUAGE_CODES) <= set(every)
        assert every.index("pt-PT") == every.index("pt") + 1
        assert every.index("zh-HK") == every.index("zh-Hant") + 1

    def test_a_regional_variant_is_a_language(self):
        assert prose.languages("fr-CA,es_es,pt-pt") == ["fr-CA", "es-ES", "pt-PT"]

    def test_a_list_keeps_its_order(self):
        assert prose.languages("ja,en") == ["ja", "en"]

    def test_an_unknown_code_is_refused(self):
        with pytest.raises(SystemExit):
            prose.languages("xx")

    def test_the_default_is_english_and_the_configured_language(self):
        with mock.patch.object(prose, "resolve_lang", return_value=("ja", "config")):
            assert prose.languages(None) == ["en", "ja"]
        with mock.patch.object(prose, "resolve_lang", return_value=("en", "default")):
            assert prose.languages(None) == ["en"]


def _store(root, name, now="2026-07-15T12:00:00", offset=0):
    """A one-place set named `name` under `root`, fetched at `now` local."""
    folder = root / name
    folder.mkdir(parents=True)
    record = _record(now=now)
    record["data"]["utc_offset_seconds"] = offset
    (folder / "testville.json").write_text(json.dumps(record))
    (folder / "index.json").write_text(json.dumps(["testville"]))


class TestSets:
    @pytest.fixture
    def root(self, tmp_path, monkeypatch):
        monkeypatch.setattr(prose, "sets_root", lambda: tmp_path / "prose")
        return tmp_path / "prose"

    def test_the_latest_is_the_last_fetched_not_the_last_by_name(self, root):
        _store(root, "2026-07-15", now="2026-07-15T12:00:00")
        _store(root, "storm", now="2026-07-14T20:00:00", offset=-4 * 3600)
        # storm was fetched at 00:00 UTC on the 15th, before 12:00 UTC
        assert prose.list_sets() == ["storm", "2026-07-15"]
        assert prose.find_set(None) == "2026-07-15"

    def test_sets_lines_show_places_and_fetch_time(self, root):
        _store(root, "storm", now="2026-07-14T20:00:00", offset=-4 * 3600)
        assert prose.sets_lines(["storm"]) == ["storm    1 place   2026-07-15 00:00 UTC  latest"]

    def test_a_set_is_found_by_part_of_its_name(self, root):
        _store(root, "2026-07-14")
        _store(root, "2026-07-15", now="2026-07-15T13:00:00")
        assert prose.find_set("07-14") == "2026-07-14"
        assert prose.find_set("2026-07-15") == "2026-07-15"
        with pytest.raises(SystemExit, match="could be"):
            prose.find_set("2026")
        with pytest.raises(SystemExit, match="no set named"):
            prose.find_set("storm")

    def test_a_set_name_alone_shows_that_set(self, root, capsys):
        _store(root, "storm")
        _store(root, "calm", now="2026-07-15T13:00:00")
        prose.main(["storm", "--lang", "en", "--save", str(root / "s.json")])
        assert json.loads((root / "s.json").read_text())["set"] == "storm"

    def test_mv_renames_and_rm_deletes(self, root, capsys):
        _store(root, "2026-07-15")
        prose.main(["mv", "07-15", "storm"])
        assert prose.list_sets() == ["storm"]
        prose.main(["rm", "-y", "storm"])
        assert prose.list_sets() == []

    def test_mv_will_not_overwrite_or_take_an_action_name(self, root):
        _store(root, "a")
        _store(root, "b")
        with pytest.raises(SystemExit, match="already exists"):
            prose.main(["mv", "a", "b"])
        with pytest.raises(SystemExit, match="is an action"):
            prose.main(["mv", "a", "sets"])
        with pytest.raises(SystemExit, match="can't name a set"):
            prose.main(["mv", "a", "../elsewhere"])


class TestTheCommand:
    def test_save_then_diff_round_trip(self, tmp_path, monkeypatch, capsys):
        root = tmp_path / "prose" / "2026-07-15"
        root.mkdir(parents=True)
        record = _record()
        (root / "testville.json").write_text(json.dumps(record))
        (root / "index.json").write_text(json.dumps(["testville"]))
        monkeypatch.setattr(prose, "sets_root", lambda: tmp_path / "prose")

        saved = tmp_path / "before.json"
        prose.main(["--lang", "en", "--save", str(saved), "--width", "200"])
        assert json.loads(saved.read_text())["paragraphs"]["testville"]["en"]

        prose.main(["--diff", str(saved), "--lang", "en"])
        assert capsys.readouterr().out.strip().endswith("no change")

    def test_no_sets_says_how_to_get_one(self, tmp_path, monkeypatch):
        monkeypatch.setattr(prose, "sets_root", lambda: tmp_path / "none")
        with pytest.raises(SystemExit, match="linecast prose fetch"):
            prose.main([])

    def test_dispatches_but_is_not_on_the_help_page(self):
        ran = {}

        def fake_import(name):
            ran["module"] = name
            return mock.Mock(main=lambda: None)

        old = sys.argv
        try:
            sys.argv = ["linecast", "prose", "--lang", "en"]
            with mock.patch("importlib.import_module", side_effect=fake_import):
                cli.main()
        finally:
            sys.argv = old
        assert ran["module"] == "linecast.prose"
        from linecast._commands import help_text
        from linecast._completion import TOP_LEVEL_COMMANDS
        assert "prose" not in help_text("0")
        assert "prose" not in TOP_LEVEL_COMMANDS
