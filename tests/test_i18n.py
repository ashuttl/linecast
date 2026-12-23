"""The shared string-table lookup behind _s, ts, _ms, rs and ms."""

import ast
import re
import sys
from collections.abc import Mapping
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

from linecast._i18n import LOCALE_CODES, LocaleTable, lang_of, lookup, tr_dative
from linecast.maps.i18n import ms
from linecast.moon.i18n import _ms
from linecast.radar.i18n import rs
from linecast.tides.i18n import ts
from linecast.weather.i18n import WMO_NAMES_I18N, _s, precip_unit_label, wind_unit_label
from linecast._i18n import DAY_NAMES
from linecast.weather.narrative import _past_precip_line, _precipitation_line, comparative_sentence

TABLE = {
    "en": {"hello": "Hello", "count": "{n} items", "braces": "{literal}"},
    "fr": {"hello": "Bonjour"},
}


class TestLookup:
    def test_language_then_english_then_key(self):
        assert lookup(TABLE, "hello", "fr") == "Bonjour"
        assert lookup(TABLE, "count", "fr", n=2) == "2 items"
        assert lookup(TABLE, "missing", "fr") == "missing"
        assert lookup(TABLE, "hello", "xx") == "Hello"

    def test_formats_only_when_given_kwargs(self):
        assert lookup(TABLE, "braces", "en") == "{literal}"


class TestLocaleFiles:
    """The files in linecast/locales are data a translator can edit
    without reading code: a docstring, then NAME = literal and comments,
    nothing else."""

    SRC = Path(__file__).resolve().parent.parent / "src" / "linecast"

    def locale_files(self):
        return sorted((self.SRC / "locales").glob("[!_]*.py"))

    def test_files_hold_only_literals(self):
        for path in self.locale_files():
            tree = ast.parse(path.read_text(encoding="utf-8"))
            body = tree.body
            assert ast.get_docstring(tree), path.name
            for node in body[1:]:
                assert isinstance(node, ast.Assign) and len(node.targets) == 1, (
                    path.name,
                    node.lineno,
                )
                target = node.targets[0]
                assert isinstance(target, ast.Name) and target.id.isupper(), (
                    path.name,
                    node.lineno,
                )
                ast.literal_eval(node.value)

    def test_every_section_is_one_the_code_reads(self):
        # A misspelled section name would be read by nothing, silently.
        read = set()
        for path in self.SRC.rglob("*.py"):
            read.update(re.findall(r'LocaleTable\("([A-Z_]+)"\)', path.read_text(encoding="utf-8")))
        for path in self.locale_files():
            tree = ast.parse(path.read_text(encoding="utf-8"))
            names = {node.targets[0].id for node in tree.body[1:]}
            assert names <= read, (path.name, names - read)

    def test_settings_are_ones_the_code_knows(self):
        # A misspelled setting would read as the default, silently; en.py
        # lists every one, with the default's type.
        import linecast._i18n as i18n

        known = i18n._SETTING_DEFAULTS
        assert set(i18n._SETTINGS["en"]) == set(known)
        for code in LOCALE_CODES:
            for name, value in i18n._SETTINGS.get(code, {}).items():
                assert name in known, (code, name)
                default = known[name]
                if default is not None:
                    assert type(value) is type(default), (code, name)
        assert set(i18n.setting("fa", "duration")) == set(known["duration"])

    def test_a_language_loads_only_its_own_files(self, monkeypatch):
        import linecast._i18n as i18n

        monkeypatch.setattr(i18n, "_locales", {})
        for code in LOCALE_CODES:
            monkeypatch.delitem(
                sys.modules, f"linecast.locales.{code.replace('-', '_')}", raising=False
            )
        table = i18n.LocaleTable("WEATHER")
        assert i18n.lookup(table, "today", "pt-PT") == "hoje"
        assert set(i18n._locales) == {"pt-PT", "pt"}

    def test_a_set_value_shadows_the_file(self):
        table = LocaleTable("WEATHER")
        table["sw"] = {"today": "Leo!"}
        assert lookup(table, "today", "sw") == "Leo!"
        del table["sw"]
        assert lookup(table, "today", "sw") == "Leo"


class TestTurkishDative:
    def test_the_suffix_follows_the_time_as_it_is_read(self):
        # On the hour, the hour: yirmi, on altı, on sekiz, sıfır.
        # Otherwise the minutes: otuz, beş, elli.
        cases = {
            "20:00": "'ye",
            "16:00": "'ya",
            "18:00": "'e",
            "17:00": "'ye",
            "10:00": "'a",
            "19:00": "'a",
            "00:00": "'a",
            "12:30": "'a",
            "08:05": "'e",
            "23:50": "'ye",
            "09:40": "'a",
        }
        for clock, suffix in cases.items():
            assert tr_dative(f"Paz {clock}") == f"Paz {clock}{suffix}", clock

    def test_text_without_a_time_is_unchanged(self):
        assert tr_dative("yarın") == "yarın"


class TestLangOf:
    def test_runtime_language_or_english(self):
        assert lang_of(SimpleNamespace(lang="de")) == "de"
        assert lang_of(SimpleNamespace()) == "en"
        assert lang_of(None) == "en"


class TestWrappers:
    def test_each_command_helper_reads_its_own_table(self):
        fr = SimpleNamespace(lang="fr")
        assert _s("feels", fr) != _s("feels", None)
        assert ts("space_to_now", fr) != ts("space_to_now", None)
        assert _ms("up_now", fr) != _ms("up_now", None)
        assert rs("loading", "fr") != rs("loading", "en")
        assert ms("hint", "fr") != ms("hint", "en")
        assert _s("no_such_key", fr) == "no_such_key"


class TestPolishWeather:
    def test_comparative_sentence_is_idiomatic(self):
        runtime = SimpleNamespace(lang="pl", celsius=True)
        daily = {"temperature_2m_max": [20, 21, 22]}

        sentence = comparative_sentence(daily, datetime(2026, 8, 24, 15), runtime)

        assert sentence == (
            "Jutrzejsza temperatura maksymalna będzie mniej więcej taka sama jak dzisiejsza"
        )

    def test_weekdays_use_standard_abbreviations(self):
        assert DAY_NAMES["pl"] == [
            "pon.",
            "wt.",
            "śr.",
            "czw.",
            "pt.",
            "sob.",
            "niedz.",
        ]

    def test_historical_comparison_spells_out_average(self):
        runtime = SimpleNamespace(lang="pl")
        assert _s("hist_below_avg", runtime, diff="3°") == "3° poniżej średniej"

    def test_metric_units_are_separated(self):
        runtime = SimpleNamespace(lang="pl")
        assert _s("metric_unit_sep", runtime) == "\u00a0"


class TestUkrainianWeather:
    def test_comparative_sentences_are_idiomatic(self):
        runtime = SimpleNamespace(lang="uk", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Завтра максимальна температура буде на 4\u00a0градуси вищою, ніж сьогодні"
        assert same == "Завтра максимальна температура буде приблизно такою ж, як сьогодні"

    def test_precipitation_phrases_read_as_clock_times(self):
        runtime = SimpleNamespace(lang="uk", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        hourly = {
            "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
            "precipitation_probability": [0, 0, 0, 0, 0, 70],
            "weather_code": [0, 0, 0, 0, 0, 95],
        }
        line = _precipitation_line(hourly, now, runtime)
        assert "Гроза, ймовірно, почнеться близько 17:00" in line

    def test_past_precipitation_takes_the_genitive(self):
        runtime = SimpleNamespace(lang="uk", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "випало 4,0\u00a0мм дощу" in _past_precip_line(hourly, now, runtime)

    def test_weekdays_use_standard_abbreviations(self):
        assert DAY_NAMES["uk"] == ["пн", "вт", "ср", "чт", "пт", "сб", "нд"]

    def test_historical_comparison_speaks_of_the_norm(self):
        runtime = SimpleNamespace(lang="uk")
        assert _s("hist_below_avg", runtime, diff="3°") == "3° нижче норми"


class TestVietnameseWeather:
    def test_comparative_sentences_are_idiomatic(self):
        runtime = SimpleNamespace(lang="vi", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Nhiệt độ cao nhất ngày mai sẽ cao hơn hôm nay 4\u00a0độ"
        assert same == "Nhiệt độ cao nhất ngày mai sẽ gần bằng hôm nay"

    def test_precipitation_phrases_read_as_vietnamese_clock_times(self):
        # 17h is how Vietnamese writes five in the afternoon.
        runtime = SimpleNamespace(lang="vi", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        hourly = {
            "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
            "precipitation_probability": [0, 0, 0, 0, 0, 70],
            "weather_code": [0, 0, 0, 0, 0, 95],
        }
        assert "Mưa dông nhiều khả năng sẽ bắt đầu vào khoảng 17h" in _precipitation_line(
            hourly, now, runtime
        )

    def test_past_precipitation_sets_the_unit_off_with_a_space(self):
        runtime = SimpleNamespace(lang="vi", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "Lượng mưa trong 24\u00a0giờ qua là 4,0\u00a0mm" in _past_precip_line(
            hourly, now, runtime
        )

    def test_weekdays_are_numbered_from_monday_as_the_second_day(self):
        assert DAY_NAMES["vi"] == ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]


class TestEsperantoWeather:
    def test_comparative_sentences_are_impersonal(self):
        """The weather is an adverb in Esperanto: "estas varme", not "varma"."""
        runtime = SimpleNamespace(lang="eo", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == (
            "La morgaŭa maksimuma temperaturo estos je 4\u00a0gradoj pli alta ol la hodiaŭa"
        )
        assert same == "La morgaŭa maksimuma temperaturo estos proksimume la sama kiel la hodiaŭa"

    def test_precipitation_phrases_read_as_clock_times(self):
        runtime = SimpleNamespace(lang="eo", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        hourly = {
            "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
            "precipitation_probability": [0, 0, 0, 0, 0, 70],
            "weather_code": [0, 0, 0, 0, 0, 95],
        }
        line = _precipitation_line(hourly, now, runtime)
        assert "Fulmotondro verŝajne komenciĝos ĉirkaŭ 17:00" in line

    def test_past_precipitation_takes_da(self):
        runtime = SimpleNamespace(lang="eo", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "En la lastaj 24\u00a0horoj falis 4,0\u00a0mm da pluvo" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_weekdays_use_standard_abbreviations(self):
        assert DAY_NAMES["eo"] == ["lun", "mar", "mer", "ĵaŭ", "ven", "sab", "dim"]


class TestTurkishWeather:
    def test_comparative_sentences_carry_the_suffix_in_the_template(self):
        """The reference day takes a case suffix, "bugünden", "dünle"."""
        runtime = SimpleNamespace(lang="tr", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        earlier = comparative_sentence(
            {"temperature_2m_max": [20, 24, 22]}, datetime(2026, 8, 24, 9), runtime
        )
        assert warmer == "Yarın en yüksek sıcaklık bugünkünden 4\u00a0derece daha yüksek olacak"
        assert same == "Yarın en yüksek sıcaklık bugünküyle hemen hemen aynı olacak"
        assert earlier == "Bugün en yüksek sıcaklık dünkünden 4\u00a0derece daha yüksek olacak"

    def test_precipitation_phrases_read_as_clock_times(self):
        runtime = SimpleNamespace(lang="tr", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        hourly = {
            "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
            "precipitation_probability": [0, 0, 0, 0, 0, 70],
            "weather_code": [0, 0, 0, 0, 0, 95],
        }
        line = _precipitation_line(hourly, now, runtime)
        assert "Gök gürültülü sağanak muhtemelen saat 17:00 civarında başlayacak" in line

    def test_past_precipitation_puts_the_span_first(self):
        runtime = SimpleNamespace(lang="tr", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "Son 24\u00a0saatte 4,0\u00a0mm yağmur" in _past_precip_line(hourly, now, runtime)

    def test_weekdays_use_standard_abbreviations(self):
        assert DAY_NAMES["tr"] == ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]


class TestRussianWeather:
    def test_comparative_sentences_are_idiomatic(self):
        runtime = SimpleNamespace(lang="ru", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Завтра максимальная температура будет на 4\u00a0градуса выше, чем сегодня"
        assert same == "Завтра максимальная температура будет примерно такой же, как сегодня"

    def test_precipitation_phrases_read_as_clock_times(self):
        runtime = SimpleNamespace(lang="ru", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        hourly = {
            "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
            "precipitation_probability": [0, 0, 0, 0, 0, 70],
            "weather_code": [0, 0, 0, 0, 0, 95],
        }
        line = _precipitation_line(hourly, now, runtime)
        assert "Гроза, вероятно, начнётся около 17:00" in line

    def test_the_preposition_changes_shape_before_tuesday(self):
        """ "в пн" but "во вт", as Russian writes it before вт."""
        from linecast.weather.i18n import ON_DAY_FORMS

        days = DAY_NAMES["ru"]
        phrases = [
            ON_DAY_FORMS["ru"].get(i, _s("on_day", SimpleNamespace(lang="ru"))).format(day=days[i])
            for i in range(7)
        ]
        assert phrases == ["в пн", "во вт", "в ср", "в чт", "в пт", "в сб", "в вс"]

    def test_past_precipitation_takes_the_genitive(self):
        runtime = SimpleNamespace(lang="ru", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "выпало 4,0\u00a0мм дождя" in _past_precip_line(hourly, now, runtime)

    def test_weekdays_use_standard_abbreviations(self):
        assert DAY_NAMES["ru"] == ["пн", "вт", "ср", "чт", "пт", "сб", "вс"]


class TestRomanianWeather:
    def test_comparative_sentences_are_idiomatic(self):
        runtime = SimpleNamespace(lang="ro", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Maxima de mâine va fi cu 4\u00a0grade mai ridicată decât cea de azi"
        assert same == "Maxima de mâine va fi apropiată de cea de azi"

    def test_precipitation_takes_the_article_with_a_verb(self):
        """ "Ploaie" is indefinite: a note without a verb, "ploaia" with one."""
        runtime = SimpleNamespace(lang="ro", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        hourly = {
            "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
            "precipitation_probability": [0, 0, 0, 0, 0, 70],
            "weather_code": [0, 0, 0, 0, 0, 95],
        }
        assert "Probabil furtună în jurul orei 17:00" in _precipitation_line(hourly, now, runtime)
        hourly["weather_code"] = [63, 63, 63, 63, 63, 0]
        hourly["precipitation_probability"] = [80, 80, 80, 80, 80, 0]
        assert "Ploaia încetează în jurul orei 17:00" in _precipitation_line(hourly, now, runtime)

    def test_past_precipitation_takes_de(self):
        runtime = SimpleNamespace(lang="ro", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "4,0\u00a0mm de ploaie în ultimele 24\u00a0h" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_weekdays_use_standard_abbreviations(self):
        assert DAY_NAMES["ro"] == ["lun", "mar", "mie", "joi", "vin", "sâm", "dum"]


class TestCzechWeather:
    def test_comparative_sentences_are_idiomatic(self):
        runtime = SimpleNamespace(lang="cs", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Zítřejší nejvyšší teplota bude o 4\u00a0stupně vyšší než dnešní"
        assert same == "Zítřejší nejvyšší teplota bude přibližně stejná jako dnešní"

    def test_precipitation_phrases_read_as_clock_times(self):
        runtime = SimpleNamespace(lang="cs", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        hourly = {
            "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
            "precipitation_probability": [0, 0, 0, 0, 0, 70],
            "weather_code": [0, 0, 0, 0, 0, 95],
        }
        assert "Bouřka pravděpodobně začne kolem 17:00" in _precipitation_line(hourly, now, runtime)

    def test_the_preposition_changes_shape_before_wednesday_and_thursday(self):
        """ "v po" but "ve st" and "ve čt", as Czech writes it."""
        from linecast.weather.i18n import ON_DAY_FORMS

        days = DAY_NAMES["cs"]
        phrases = [
            ON_DAY_FORMS["cs"].get(i, _s("on_day", SimpleNamespace(lang="cs"))).format(day=days[i])
            for i in range(7)
        ]
        assert phrases == ["v po", "v út", "ve st", "ve čt", "v pá", "v so", "v ne"]

    def test_past_precipitation_takes_the_genitive(self):
        runtime = SimpleNamespace(lang="cs", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "spadlo 4,0\u00a0mm deště" in (_past_precip_line(hourly, now, runtime))

    def test_the_percent_sign_is_set_off_with_a_space(self):
        from linecast._i18n import fmt_percent

        assert fmt_percent(40, SimpleNamespace(lang="cs")) == "40 %"
        assert fmt_percent(40, SimpleNamespace(lang="ru")) == "40%"
        assert fmt_percent(40, SimpleNamespace(lang="ro")) == "40%"

    def test_weekdays_use_standard_abbreviations(self):
        assert DAY_NAMES["cs"] == ["po", "út", "st", "čt", "pá", "so", "ne"]


class TestSlovakWeather:
    def test_comparative_sentences_are_idiomatic(self):
        runtime = SimpleNamespace(lang="sk", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Zajtrajšia najvyššia teplota bude o 4\u00a0stupne vyššia ako dnešná"
        assert same == "Zajtrajšia najvyššia teplota bude približne rovnaká ako dnešná"

    def test_what_sets_in_comes_last(self):
        runtime = SimpleNamespace(lang="sk", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, 70],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "Okolo 17:00 sa pravdepodobne začne dážď" in (
            _precipitation_line(hourly(63), now, runtime)
        )
        assert "Okolo 17:00 sa pravdepodobne začnú búrky" in (
            _precipitation_line(hourly(95), now, runtime)
        )

    def test_days_take_their_preposition_and_case(self):
        from linecast.weather.narrative import _day_span
        from linecast.weather.i18n import ON_DAY_FORMS

        runtime = SimpleNamespace(lang="sk")
        assert [ON_DAY_FORMS["sk"][i] for i in range(7)] == [
            "v pondelok",
            "v utorok",
            "v stredu",
            "vo štvrtok",
            "v piatok",
            "v sobotu",
            "v nedeľu",
        ]
        now = datetime(2026, 8, 24, 12)  # a Monday
        wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "v stredu a vo štvrtok"
        assert _day_span([thursday, friday, saturday], now, runtime) == "od štvrtka do soboty"

    def test_past_precipitation_takes_the_genitive(self):
        runtime = SimpleNamespace(lang="sk", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "spadlo 4,0\u00a0mm dažďa" in _past_precip_line(hourly, now, runtime)

    def test_the_percent_sign_is_set_off_with_a_space(self):
        from linecast._i18n import fmt_percent

        assert fmt_percent(40, SimpleNamespace(lang="sk")) == "40\u00a0%"

    def test_weekdays_use_standard_abbreviations(self):
        assert DAY_NAMES["sk"] == ["po", "ut", "st", "št", "pi", "so", "ne"]


class TestWelshWeather:
    def test_comparative_sentences_are_idiomatic(self):
        runtime = SimpleNamespace(lang="cy", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Bydd tymheredd uchaf yfory 4° yn uwch na heddiw"
        assert same == "Bydd tymheredd uchaf yfory tua'r un fath â heddiw"

    def test_the_noun_mutates_after_o_and_keeps_its_form_first(self):
        runtime = SimpleNamespace(lang="cy", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code, chance):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, chance],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "Glaw yn debygol o ddechrau tua 17:00" in (
            _precipitation_line(hourly(63, 70), now, runtime)
        )
        assert "Siawns o law tua 17:00" in _precipitation_line(hourly(63, 40), now, runtime)
        assert "Siawns o gawodydd tua 17:00" in _precipitation_line(hourly(81, 40), now, runtime)
        assert "Siawns o eira tua 17:00" in _precipitation_line(hourly(73, 40), now, runtime)

    def test_days_take_the_mutation_of_their_place(self):
        from linecast.weather.narrative import _day_span
        from linecast.weather.i18n import ON_DAY_FORMS

        runtime = SimpleNamespace(lang="cy")
        assert ON_DAY_FORMS["cy"][0] == "ddydd Llun"
        now = datetime(2026, 8, 24, 12)  # a Monday
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "ddydd Mercher a dydd Iau"
        assert _day_span([thursday, friday, saturday], now, runtime) == (
            "rhwng dydd Iau a dydd Sadwrn"
        )
        assert _day_span([tuesday, wednesday], now, runtime) == "yfory a dydd Mercher"

    def test_past_precipitation_mutates_the_rain(self):
        runtime = SimpleNamespace(lang="cy", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "4.0\u00a0mm o law yn y 24 awr ddiwethaf" in _past_precip_line(hourly, now, runtime)

    def test_two_days_take_the_soft_mutation(self):
        from linecast._i18n import plural_category
        from linecast.sunshine.i18n import relative_day

        runtime = SimpleNamespace(lang="cy")
        assert [plural_category("cy", n) for n in (0, 1, 2, 3, 4, 6, 7, 2.5)] == [
            "zero",
            "one",
            "two",
            "few",
            "other",
            "many",
            "other",
            "other",
        ]
        assert relative_day(1, runtime) == "ymhen 1 diwrnod"
        assert relative_day(2, runtime) == "ymhen 2 ddiwrnod"
        assert relative_day(3, runtime) == "ymhen 3 diwrnod"
        assert relative_day(-2, runtime) == "2 ddiwrnod yn ôl"
        assert relative_day(-6, runtime) == "6 diwrnod yn ôl"

    def test_weekdays_use_standard_abbreviations(self):
        assert DAY_NAMES["cy"] == ["Llun", "Maw", "Mer", "Iau", "Gwe", "Sad", "Sul"]


class TestLatinWeather:
    def test_the_comparison_agrees_with_the_temperature(self):
        runtime = SimpleNamespace(lang="la", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Temperatura maxima crastina erit 4° altior quam hodierna"
        assert same == "Temperatura maxima crastina erit fere eadem atque hodierna"

    def test_the_verb_takes_the_number_of_what_falls(self):
        runtime = SimpleNamespace(lang="la", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code, chance):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, chance],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "Pluvia probabiliter circa 17:00 incipiet" in (
            _precipitation_line(hourly(63, 70), now, runtime)
        )
        assert "Imbres probabiliter circa 17:00 incipient" in (
            _precipitation_line(hourly(81, 70), now, runtime)
        )
        assert "Fortasse tonitrua circa 17:00 erunt" in (
            _precipitation_line(hourly(95, 40), now, runtime)
        )

    def test_days_take_their_case(self):
        from linecast.weather.narrative import _day_span

        runtime = SimpleNamespace(lang="la")
        now = datetime(2026, 8, 24, 12)  # a Monday
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "die Mercurii et die Iovis"
        assert _day_span([thursday, friday, saturday], now, runtime) == (
            "a die Iovis ad diem Saturni"
        )
        assert _day_span([tuesday, wednesday, thursday], now, runtime) == (
            "a crastino die ad diem Iovis"
        )

    def test_past_precipitation_takes_the_genitive(self):
        runtime = SimpleNamespace(lang="la", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "Proximis 24 horis ceciderunt 4.0\u00a0mm pluviae" in (
            _past_precip_line(hourly, now, runtime)
        )


class TestCatalanWeather:
    def test_the_comparison_agrees_with_the_maximum_and_elides(self):
        # The subject is la màxima, and "de" elides before avui and ahir
        runtime = SimpleNamespace(lang="ca", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "La màxima de demà serà 4° més alta que la d'avui"
        assert same == "La màxima de demà serà semblant a la d'avui"

    def test_the_verb_takes_the_number_of_what_falls(self):
        runtime = SimpleNamespace(lang="ca", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code, chance):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, chance],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "És probable que la pluja comenci cap a les 17 h" in (
            _precipitation_line(hourly(63, 70), now, runtime)
        )
        assert "És probable que els ruixats comencin cap a les 17 h" in (
            _precipitation_line(hourly(81, 70), now, runtime)
        )
        assert "És possible que hi hagi tempestes cap a les 17 h" in (
            _precipitation_line(hourly(95, 40), now, runtime)
        )

    def test_one_o_clock_takes_the_singular_article(self):
        from linecast._timefmt import fmt_hour_phrase

        runtime = SimpleNamespace(lang="ca")
        assert fmt_hour_phrase(15, True, "ca") == "15 h"
        assert _s("around", runtime, time=fmt_hour_phrase(1, True, "ca")) == "cap a la 1 h"
        assert _s("around", runtime, time=fmt_hour_phrase(13, True, "ca")) == "cap a les 13 h"

    def test_days_stand_whole_without_a_preposition(self):
        from linecast.weather.narrative import _day_span, _time_phrase

        runtime = SimpleNamespace(lang="ca", use_24h=True)
        now = datetime(2026, 8, 24, 12)  # a Monday
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "dimecres i dijous"
        assert _day_span([thursday, friday, saturday], now, runtime) == "de dijous a dissabte"
        assert _day_span([tuesday, wednesday, thursday], now, runtime) == "de demà a dijous"
        # The weekday in full in the prose, not its abbreviation "dc."
        assert _time_phrase(datetime(2026, 8, 26, 15), now, runtime) == "dimecres"

    def test_past_precipitation_takes_the_decimal_comma(self):
        runtime = SimpleNamespace(lang="ca", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "4,0 mm de pluja en les últimes 24 hores" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_weekdays_use_the_iec_abbreviations(self):
        assert DAY_NAMES["ca"] == ["dl.", "dt.", "dc.", "dj.", "dv.", "ds.", "dg."]


class TestCroatianWeather:
    def test_the_comparison_agrees_with_the_temperature(self):
        # The subject is najviša temperatura, and "nego" takes the
        # nominative, so the reference day stands as it is
        runtime = SimpleNamespace(lang="hr", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Sutrašnja najviša temperatura bit će za 4° viša nego današnja"
        assert same == "Sutrašnja najviša temperatura bit će približno ista kao današnja"

    def test_the_future_takes_one_auxiliary_for_either_number(self):
        # "će" is the same after the singular rain and the plural showers,
        # and what may fall is in the accusative after "za"
        runtime = SimpleNamespace(lang="hr", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code, chance):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, chance],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "Kiša će vjerojatno početi oko 17 h" in (
            _precipitation_line(hourly(63, 70), now, runtime)
        )
        assert "Pljuskovi će vjerojatno početi oko 17 h" in (
            _precipitation_line(hourly(81, 70), now, runtime)
        )
        assert "Oko 17 h mogućnost za grmljavinu" in (
            _precipitation_line(hourly(95, 40), now, runtime)
        )

    def test_counts_take_the_singular_the_paucal_and_the_plural(self):
        from linecast._i18n import plural_category
        from linecast.sunshine.i18n import relative_day

        assert [plural_category("hr", n) for n in (1, 2, 4, 5, 11, 21, 22, 25)] == [
            "one",
            "few",
            "few",
            "many",
            "many",
            "one",
            "few",
            "many",
        ]
        runtime = SimpleNamespace(lang="hr")
        assert [relative_day(n, runtime) for n in (1, 2, 5, 21, -1, -3)] == [
            "za 1 dan",
            "za 2 dana",
            "za 5 dana",
            "za 21 dan",
            "prije 1 dana",
            "prije 3 dana",
        ]

    def test_days_take_their_preposition_and_case(self):
        from linecast.weather.narrative import _day_span, _time_phrase

        runtime = SimpleNamespace(lang="hr", use_24h=True)
        now = datetime(2026, 8, 24, 12)  # a Monday
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "u srijedu i u četvrtak"
        assert _day_span([thursday, friday, saturday], now, runtime) == "od četvrtka do subote"
        assert _day_span([tuesday, wednesday, thursday], now, runtime) == "od sutra do četvrtka"
        # The weekday in full in the prose, not its abbreviation "sri"
        assert _time_phrase(datetime(2026, 8, 26, 15), now, runtime) == "u srijedu"

    def test_past_precipitation_takes_the_genitive(self):
        runtime = SimpleNamespace(lang="hr", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "palo je 4,0 mm kiše" in _past_precip_line(hourly, now, runtime)

    def test_dates_and_hours_take_their_full_stops_and_symbols(self):
        from linecast._i18n import fmt_percent
        from linecast._timefmt import fmt_hour_phrase
        from linecast.moon.calendar import month_title
        from linecast.moon.i18n import gregorian_date_label, gregorian_month_day

        day = datetime(2026, 11, 29)
        assert gregorian_month_day(day, "hr") == "29. 11."
        assert gregorian_date_label(day, "hr") == "29. 11. 2026."
        assert month_title(2026, 11, "hr", full=True) == "studeni 2026."
        assert fmt_hour_phrase(15, True, "hr") == "15 h"
        assert fmt_percent(40, SimpleNamespace(lang="hr")) == "40 %"

    def test_weekdays_use_the_locale_abbreviations(self):
        assert DAY_NAMES["hr"] == ["pon", "uto", "sri", "čet", "pet", "sub", "ned"]


class TestLatvianWeather:
    def test_the_comparison_agrees_with_the_maximum(self):
        # The subject is maksimālā temperatūra, the other day an adverb
        runtime = SimpleNamespace(lang="lv", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Rītdienas maksimālā temperatūra būs par 4° augstāka nekā šodien"
        assert same == "Rītdienas maksimālā temperatūra būs līdzīga kā šodien"

    @staticmethod
    def _hourly(code, chance):
        return {
            "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
            "precipitation_probability": [0, 0, 0, 0, 0, chance],
            "weather_code": [0, 0, 0, 0, 0, code],
        }

    def test_a_verb_is_the_same_for_one_and_many(self):
        runtime = SimpleNamespace(lang="lv", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        assert "Lietus, visticamāk, sāksies ap plkst. 17" in (
            _precipitation_line(self._hourly(63, 70), now, runtime)
        )
        assert "Stipras lietusgāzes, visticamāk, sāksies ap plkst. 17" in (
            _precipitation_line(self._hourly(82, 70), now, runtime)
        )

    def test_the_participle_agrees_with_what_falls(self):
        # LVĢMC's iespējams agrees in gender and number: masculine
        # singular, masculine plural (sniega graudi), feminine plural
        # (lietusgāzes)
        runtime = SimpleNamespace(lang="lv", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        assert "Ap plkst. 17 iespējams pērkona negaiss" in (
            _precipitation_line(self._hourly(95, 40), now, runtime)
        )
        assert "Ap plkst. 17 iespējami sniega graudi" in (
            _precipitation_line(self._hourly(77, 40), now, runtime)
        )
        assert "Ap plkst. 17 iespējamas stipras lietusgāzes" in (
            _precipitation_line(self._hourly(82, 40), now, runtime)
        )

    def test_the_hour_takes_its_abbreviation(self):
        from linecast._timefmt import fmt_hour_phrase

        runtime = SimpleNamespace(lang="lv")
        assert fmt_hour_phrase(15, True, "lv") == "plkst. 15"
        assert _s("around", runtime, time=fmt_hour_phrase(1, True, "lv")) == "ap plkst. 1"

    def test_days_take_the_case_their_place_asks(self):
        from linecast.weather.narrative import _day_span, _time_phrase

        runtime = SimpleNamespace(lang="lv", use_24h=True)
        now = datetime(2026, 8, 24, 12)  # a Monday
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "trešdien un ceturtdien"
        # "no" takes the genitive, "līdz" the dative
        assert _day_span([thursday, friday, saturday], now, runtime) == (
            "no ceturtdienas līdz sestdienai"
        )
        assert _day_span([tuesday, wednesday, thursday], now, runtime) == (
            "no rītdienas līdz ceturtdienai"
        )
        # The weekday's own "on" form, not its abbreviation "Tr"
        assert _time_phrase(datetime(2026, 8, 26, 15), now, runtime) == "trešdien"

    def test_past_precipitation_takes_the_genitive_and_the_decimal_comma(self):
        runtime = SimpleNamespace(lang="lv", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "Pēdējās 24 stundās nokrita 4,0 mm lietus" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_a_count_ending_in_one_but_not_eleven_is_singular(self):
        from linecast.sunshine.i18n import relative_day

        runtime = SimpleNamespace(lang="lv")
        assert relative_day(1, runtime) == "pēc 1 dienas"
        assert relative_day(21, runtime) == "pēc 21 dienas"
        assert relative_day(11, runtime) == "pēc 11 dienām"
        assert relative_day(10, runtime) == "pēc 10 dienām"
        assert relative_day(-2, runtime) == "pirms 2 dienām"

    def test_weekdays_use_the_cldr_abbreviations(self):
        assert DAY_NAMES["lv"] == ["Pr", "Ot", "Tr", "Ce", "Pk", "Se", "Sv"]

    def test_a_date_with_its_year_runs_from_the_year(self):
        from linecast.moon.i18n import gregorian_date_label

        assert gregorian_date_label(datetime(2026, 9, 23), "lv") == "2026. gada 23. sept."


class TestEstonianWeather:
    def test_the_comparison_counts_in_the_partitive(self):
        # The reference day stands in the nominative after kui, or after
        # mis when it is the same, and a number above one takes the
        # partitive singular
        runtime = SimpleNamespace(lang="et", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Homne kõrgeim temperatuur on 4\u00a0kraadi kõrgem kui tänane"
        assert same == "Homne kõrgeim temperatuur on umbes sama mis tänane"
        assert _s("degrees_one", runtime, n="1") == "1 kraad"

    def test_what_falls_is_partitive_after_sadama(self):
        runtime = SimpleNamespace(lang="et", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code, chance):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, chance],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "Umbes kell\u00a017 hakkab tõenäoliselt sadama vihma" in (
            _precipitation_line(hourly(63, 70), now, runtime)
        )
        assert "Umbes kell\u00a017 hakkab tõenäoliselt sadama hooglund" in (
            _precipitation_line(hourly(85, 70), now, runtime)
        )
        assert "Umbes kell\u00a017 võib sadada äikesevihma" in (
            _precipitation_line(hourly(95, 40), now, runtime)
        )

    def test_snow_grains_stop_in_the_plural(self):
        from linecast.weather.i18n import _precip_s

        runtime = SimpleNamespace(lang="et")
        assert (
            _precip_s("ending", 77, runtime, desc="lumeterad", time="öösel")
            == "lumeterad lakkavad öösel"
        )
        assert _precip_s("ending", 63, runtime, desc="vihm", time="öösel") == "vihm lakkab öösel"

    def test_the_hour_is_named_with_kell(self):
        from linecast._timefmt import fmt_hour_phrase

        runtime = SimpleNamespace(lang="et")
        assert fmt_hour_phrase(15, True, "et") == "kell 15"
        assert _s("around", runtime, time=fmt_hour_phrase(1, True, "et")) == "umbes kell 1"

    def test_days_take_their_cases(self):
        from linecast.weather.narrative import _day_span, _time_phrase

        runtime = SimpleNamespace(lang="et", use_24h=True)
        now = datetime(2026, 8, 24, 12)  # a Monday
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "kolmapäeval ja neljapäeval"
        assert _day_span([thursday, friday, saturday], now, runtime) == "neljapäevast laupäevani"
        assert _day_span([tuesday, wednesday, thursday], now, runtime) == "homsest neljapäevani"
        # The weekday in full in the adessive, not its one-letter abbreviation
        assert _time_phrase(datetime(2026, 8, 26, 15), now, runtime) == "kolmapäeval"
        assert _time_phrase(datetime(2026, 8, 28, 15), now, runtime) == "reedel"

    def test_past_precipitation_takes_the_decimal_comma(self):
        runtime = SimpleNamespace(lang="et", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "Viimase 24 tunni jooksul on sadanud 4,0 mm vihma" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_dates_are_written_in_figures(self):
        from datetime import date
        from linecast.moon.i18n import gregorian_date_label, gregorian_month_day

        assert gregorian_month_day(date(2026, 11, 29), "et") == "29.11"
        assert gregorian_date_label(date(2026, 11, 29), "et") == "29.11.2026"
        assert DAY_NAMES["et"] == ["E", "T", "K", "N", "R", "L", "P"]


class TestIrishWeather:
    def test_the_comparison_is_of_the_day_itself(self):
        # The day is the subject, and the reference day carries its
        # article, so "le" reads "leis an" before it
        runtime = SimpleNamespace(lang="ga", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Beidh an lá amárach 4° níos teo ná an lá inniu"
        assert same == "Beidh an lá amárach mórán mar an gcéanna leis an lá inniu"

    def test_what_falls_keeps_its_form_after_the_verb(self):
        # The noun follows "beidh … ann" or a verb, where nothing mutates
        # it; with the article the feminine báisteach is lenited
        runtime = SimpleNamespace(lang="ga", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code, chance):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, chance],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "Is dócha go dtosóidh báisteach thart ar 17:00" in (
            _precipitation_line(hourly(63, 70), now, runtime)
        )
        assert "Seans go mbeidh ceathanna ann thart ar 17:00" in (
            _precipitation_line(hourly(81, 40), now, runtime)
        )
        assert "Tosóidh sneachta thart ar 17:00" in (
            _precipitation_line(hourly(73, 90), now, runtime)
        )
        from linecast.weather.i18n import _precip_s

        assert (
            _precip_s("ending", 63, runtime, desc="báisteach", time="thart ar 17:00")
            == "Stopfaidh an bháisteach thart ar 17:00"
        )
        assert (
            _precip_s("ending", 81, runtime, desc="ceathanna", time="thart ar 17:00")
            == "Stopfaidh na ceathanna thart ar 17:00"
        )

    def test_noon_and_the_days_take_their_mutations(self):
        from linecast.weather.narrative import _day_span, _time_phrase

        runtime = SimpleNamespace(lang="ga", use_24h=True)
        now = datetime(2026, 8, 24, 7)  # a Monday
        assert _time_phrase(datetime(2026, 8, 24, 12), now, runtime) == "thart ar mheán lae"
        assert _time_phrase(datetime(2026, 8, 24, 15), now, runtime) == "thart ar 15:00"
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        # The weekday with its "Dé" in the prose, not its abbreviation
        assert _time_phrase(datetime(2026, 8, 28, 15), now, runtime) == "Dé hAoine"
        assert _day_span([wednesday, thursday], now, runtime) == "Dé Céadaoin agus Déardaoin"
        # Lenited after "ó", with "h" before a vowel after "go"
        assert _day_span([wednesday, thursday, friday], now, runtime) == "ó Chéadaoin go hAoine"
        assert _day_span([tuesday, wednesday, thursday], now, runtime) == "ó amárach go Déardaoin"
        assert _day_span([thursday, friday, saturday], now, runtime) == "ó Dhéardaoin go Satharn"

    def test_past_precipitation_takes_the_genitive(self):
        runtime = SimpleNamespace(lang="ga", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "Thit 4.0\u00a0mm báistí le 24 uair an chloig anuas" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_the_days_stay_singular_at_every_count(self):
        # "Lá" after a number has no form to change, whatever the count
        from linecast.sunshine.i18n import relative_day

        runtime = SimpleNamespace(lang="ga")
        expected = {
            1: "i gceann lae",
            2: "i gceann 2 lá",
            3: "i gceann 3 lá",
            7: "i gceann 7 lá",
            11: "i gceann 11 lá",
            20: "i gceann 20 lá",
            -1: "lá ó shin",
            -2: "2 lá ó shin",
            -7: "7 lá ó shin",
            -20: "20 lá ó shin",
        }
        for diff, text in expected.items():
            assert relative_day(diff, runtime) == text, diff
        assert _ms("in_days", SimpleNamespace(lang="ga"), days="7") == "7 lá eile"

    def test_files_and_requests_take_the_number_s_mutation(self):
        # Lenition from 1 to 6, eclipsis from 7 to 10, neither from 11
        from linecast.cli_i18n import CLI, DOCTOR, counted

        files = {
            n: counted(DOCTOR, "cache_exists", "ga", n, count=str(n), size="3.1 MB")
            for n in (1, 2, 3, 7, 11, 20)
        }
        assert files == {
            1: "ann; 1 chomhad, 3.1 MB",
            2: "ann; 2 chomhad, 3.1 MB",
            3: "ann; 3 chomhad, 3.1 MB",
            7: "ann; 7 gcomhad, 3.1 MB",
            11: "ann; 11 comhad, 3.1 MB",
            20: "ann; 20 comhad, 3.1 MB",
        }
        sent = {n: counted(CLI, "tidecheck_sent", "ga", n, used=n) for n in (1, 2, 3, 7, 11, 20)}
        assert sent[3] == "TideCheck: 3 iarratas seolta inniu (UTC)"
        assert sent[7] == "TideCheck: 7 n-iarratas seolta inniu (UTC)"
        assert sent[11] == "TideCheck: 11 iarratas seolta inniu (UTC)"
        assert sent[20] == "TideCheck: 20 iarratas seolta inniu (UTC)"

    def test_weekdays_use_the_cldr_abbreviations(self):
        assert DAY_NAMES["ga"] == ["Luan", "Máirt", "Céad", "Déar", "Aoine", "Sath", "Domh"]


class TestUrduWeather:
    def test_the_comparison_agrees_with_the_temperature(self):
        # The subject is درجہ حرارت, masculine, whatever the comparison
        runtime = SimpleNamespace(lang="ur", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "کل کا زیادہ سے زیادہ درجہ حرارت آج سے 4\u00a0ڈگری زیادہ ہوگا"
        assert same == "کل کا زیادہ سے زیادہ درجہ حرارت تقریباً آج جتنا ہوگا"

    def test_the_verb_agrees_with_what_falls_or_with_the_odds(self):
        # Every precipitation noun is feminine: what will happen agrees
        # with it, and a hedge with امکان
        runtime = SimpleNamespace(lang="ur", use_24h=False)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code, chance):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, chance],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "بارش شام\u00a05\u00a0بجے کے قریب شروع ہوگی" in (
            _precipitation_line(hourly(63, 90), now, runtime)
        )
        assert "شام\u00a05\u00a0بجے کے قریب وقفے وقفے سے بارش شروع ہونے کا قوی امکان ہے" in (
            _precipitation_line(hourly(81, 70), now, runtime)
        )
        assert "شام\u00a05\u00a0بجے کے قریب گرج چمک کے ساتھ بارش کا امکان ہے" in (
            _precipitation_line(hourly(95, 40), now, runtime)
        )

    def test_the_hour_carries_the_part_of_the_day(self):
        # As the Pakistan Meteorological Department and the papers write it
        from linecast._timefmt import fmt_hour_phrase

        assert [fmt_hour_phrase(h, False, "ur") for h in (0, 9, 12, 15, 18, 21)] == [
            "رات\u00a012\u00a0بجے",
            "صبح\u00a09\u00a0بجے",
            "دوپہر\u00a012\u00a0بجے",
            "سہ پہر\u00a03\u00a0بجے",
            "شام\u00a06\u00a0بجے",
            "رات\u00a09\u00a0بجے",
        ]
        assert fmt_hour_phrase(15, True, "ur") == "15\u00a0بجے"

    def test_days_take_ko(self):
        from linecast.weather.narrative import _day_span, _time_phrase

        runtime = SimpleNamespace(lang="ur", use_24h=False)
        now = datetime(2026, 8, 24, 12)  # a Monday
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "بدھ اور جمعرات کو"
        assert _day_span([thursday, friday, saturday], now, runtime) == "جمعرات سے ہفتہ تک"
        assert _day_span([tuesday, wednesday, thursday], now, runtime) == "کل سے جمعرات تک"
        assert _time_phrase(datetime(2026, 8, 26, 15), now, runtime) == "بدھ کو"

    def test_past_precipitation_is_recorded(self):
        runtime = SimpleNamespace(lang="ur", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "گزشتہ 24 گھنٹوں میں 4.0\u00a0ملی میٹر بارش ریکارڈ کی گئی" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_the_paragraph_ends_on_the_urdu_full_stop(self):
        assert _s("sentence_end", SimpleNamespace(lang="ur")) == "۔"

    def test_weekdays_are_written_whole(self):
        # Urdu calendars and CLDR do not abbreviate the days
        assert DAY_NAMES["ur"] == ["پیر", "منگل", "بدھ", "جمعرات", "جمعہ", "ہفتہ", "اتوار"]


class TestAmharicWeather:
    def test_the_comparison_carries_its_verb(self):
        runtime = SimpleNamespace(lang="am", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "የነገው ከፍተኛ የሙቀት መጠን ከዛሬው በ4\u00a0ዲግሪ ከፍ ይላል"
        assert same == "የነገው ከፍተኛ የሙቀት መጠን ከዛሬው ጋር ተቀራራቢ ይሆናል"

    def test_the_hedge_follows_the_odds_and_one_verb_fits_every_kind(self):
        # Every noun is headed by a masculine singular, so rain, showers
        # and storms take the same verb
        runtime = SimpleNamespace(lang="am", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code, chance):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, chance],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "ዝናብ ከቀኑ 11 ሰዓት አካባቢ ይጀምራል ተብሎ ይጠበቃል" in (
            _precipitation_line(hourly(63, 70), now, runtime)
        )
        assert "ጊዜያዊ ዝናብ ከቀኑ 11 ሰዓት አካባቢ ይጀምራል ተብሎ ይጠበቃል" in (
            _precipitation_line(hourly(81, 70), now, runtime)
        )
        assert "ከቀኑ 11 ሰዓት አካባቢ መብረቅ የቀላቀለ ዝናብ ሊኖር ይችላል" in (
            _precipitation_line(hourly(95, 40), now, runtime)
        )
        assert "በረዶ ከቀኑ 11 ሰዓት አካባቢ ይጀምራል" in (_precipitation_line(hourly(73, 90), now, runtime))

    def test_the_hour_in_a_sentence_is_ethiopian_time(self):
        # Counted from six, with the part of the day before it, as the
        # press writes it, whatever the clock setting
        from linecast._timefmt import fmt_hour_phrase

        assert fmt_hour_phrase(15, True, "am") == "ከቀኑ 9 ሰዓት"
        assert fmt_hour_phrase(15, False, "am") == "ከቀኑ 9 ሰዓት"
        assert fmt_hour_phrase(0, True, "am") == "ከሌሊቱ 6 ሰዓት"
        assert fmt_hour_phrase(4, True, "am") == "ከሌሊቱ 10 ሰዓት"
        assert fmt_hour_phrase(6, True, "am") == "ከጠዋቱ 12 ሰዓት"
        assert fmt_hour_phrase(7, True, "am") == "ከጠዋቱ 1 ሰዓት"
        assert fmt_hour_phrase(12, True, "am") == "ከቀኑ 6 ሰዓት"
        assert fmt_hour_phrase(18, True, "am") == "ከምሽቱ 12 ሰዓት"
        assert fmt_hour_phrase(20, True, "am") == "ከምሽቱ 2 ሰዓት"

    def test_days_stand_whole_in_the_prose(self):
        from linecast.weather.narrative import _day_span, _time_phrase

        runtime = SimpleNamespace(lang="am", use_24h=True)
        now = datetime(2026, 8, 24, 12)  # a Monday
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "ረቡዕ እና ሐሙስ"
        assert _day_span([thursday, friday, saturday], now, runtime) == "ከሐሙስ እስከ ቅዳሜ"
        assert _day_span([tuesday, wednesday, thursday], now, runtime) == "ከነገ እስከ ሐሙስ"
        # Tuesday in full, not CLDR's abbreviation ማክሰ
        assert _time_phrase(datetime(2026, 9, 1, 15), now, runtime) == "ማክሰኞ"

    def test_frost_reads_the_same_under_fahrenheit(self):
        from linecast.weather.narrative import freeze_sentence

        runtime = SimpleNamespace(lang="am", celsius=False, metric=False, use_24h=True)
        temps = [40, 38, 36, 35, 34, 33, 32, 31, 26, 22, 27]
        hourly = {
            "time": [
                f"2026-07-15T{(20 + k) % 24:02d}:00" if k < 4 else f"2026-07-16T{(k - 4):02d}:00"
                for k in range(len(temps))
            ],
            "temperature_2m": temps,
        }
        assert (
            freeze_sentence(hourly, {"temperature_2m": 41}, datetime(2026, 7, 15, 20, 10), runtime)
            == "ነገ ማለዳ ውርጭ ይኖራል፤ የሙቀት መጠኑ እስከ 22\u00a0ዲግሪ ይወርዳል"
        )

    def test_past_precipitation_takes_the_institutes_verb(self):
        runtime = SimpleNamespace(lang="am", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "ባለፉት 24 ሰዓታት ውስጥ 4.0\u00a0ሚሜ ዝናብ ተመዝግቧል" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_weekdays_use_the_cldr_abbreviations(self):
        assert DAY_NAMES["am"] == ["ሰኞ", "ማክሰ", "ረቡዕ", "ሐሙስ", "ዓርብ", "ቅዳሜ", "እሑድ"]

    def test_each_word_is_spelled_one_way(self):
        # Amharic writes some sounds with more than one letter; the file
        # keeps BBC Amharic's commonest spelling of each word, and never
        # the other
        import linecast.locales.am as am

        def strings(value):
            if isinstance(value, str):
                yield value
            elif isinstance(value, dict):
                for v in value.values():
                    yield from strings(v)
            elif isinstance(value, (list, tuple)):
                for v in value:
                    yield from strings(v)

        text = "\n".join(
            s for name in dir(am) if name.isupper() for s in strings(getattr(am, name))
        )
        for other in (
            "ምስራቅ",
            "ጸሐይ",
            "ፀሀይ",
            "ጸሀይ",
            "አመት",
            "ሰአት",
            "ጥዋት",
            "ለሊት",
            "ነፋስ",
            "ባሕር",
            "ዕድል",
            "መልእክት",
            "ትእዛዝ",
            "ዕይታ",
            "ፆም",
            "ዓምድ",
        ):
            assert other not in text, other


class TestLithuanianWeather:
    def test_the_comparison_is_the_forecaster_s_adverb(self):
        # "šilčiau", "vėsiau" agree with nothing; the reference day is an adverb too
        runtime = SimpleNamespace(lang="lt", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == "Rytoj bus 4° šilčiau nei šiandien"
        assert same == "Rytoj bus panašiai kaip šiandien"

    def test_the_time_comes_before_the_verb(self):
        # The verb is the same for one and many, and the sentence does not
        # end on the abbreviation's full stop
        runtime = SimpleNamespace(lang="lt", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code, chance):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, chance],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "Apie 17 val. tikriausiai prasidės lietus" in (
            _precipitation_line(hourly(63, 70), now, runtime)
        )
        assert "Apie 17 val. tikriausiai prasidės trumpas lietus" in (
            _precipitation_line(hourly(81, 70), now, runtime)
        )
        assert "Apie 17 val. gali prasidėti perkūnija" in (
            _precipitation_line(hourly(95, 40), now, runtime)
        )
        assert "Apie 17 val. prasidės sniego grūdai" in (
            _precipitation_line(hourly(77, 90), now, runtime)
        )

    def test_days_take_their_case(self):
        from linecast.weather.narrative import _day_span, _time_phrase

        runtime = SimpleNamespace(lang="lt", use_24h=True)
        now = datetime(2026, 8, 24, 12)  # a Monday
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "trečiadienį ir ketvirtadienį"
        assert _day_span([thursday, friday, saturday], now, runtime) == (
            "nuo ketvirtadienio iki šeštadienio"
        )
        assert _day_span([tuesday, wednesday, thursday], now, runtime) == (
            "nuo rytojaus iki ketvirtadienio"
        )
        # The weekday in full and in the accusative, not its abbreviation "Tr"
        assert _time_phrase(datetime(2026, 8, 26, 15), now, runtime) == "trečiadienį"

    def test_past_precipitation_takes_the_genitive(self):
        runtime = SimpleNamespace(lang="lt", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "Per pastarąsias 24 valandas iškrito 4,0 mm lietaus" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_the_wind_is_in_metres_per_second(self):
        from linecast._runtime import WeatherRuntime

        runtime = WeatherRuntime(
            lang="lt",
            live=False,
            icons="emoji",
            oneline=False,
            celsius=True,
            metric=True,
            shading=False,
        )
        assert runtime.wind_unit == wind_unit_label(runtime) == "m/s"

    def test_dates_run_from_the_year(self):
        from linecast.moon.calendar import month_title
        from linecast.moon.i18n import gregorian_date_label

        assert month_title(2026, 11, "lt") == "2026 m. lapkr."
        assert month_title(2026, 11, "lt", full=True) == "2026 m. lapkritis"
        assert gregorian_date_label(datetime(2026, 11, 29), "lt") == "2026 m. lapkr. 29 d."

    def test_weekdays_use_the_calendar_abbreviations(self):
        assert DAY_NAMES["lt"] == ["Pr", "An", "Tr", "Kt", "Pn", "Št", "Sk"]


class TestFilipinoWeather:
    def test_the_comparison_joins_the_high_to_its_comparison_with_ay(self):
        # The subject is PAGASA's "pinakamataas na temperatura"; "kapareho
        # ng sa" is "the same as that of"
        runtime = SimpleNamespace(lang="tl", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == (
            "Ang pinakamataas na temperatura bukas ay mas mataas nang 4° kaysa ngayong araw"
        )
        assert same == "Ang pinakamataas na temperatura bukas ay halos kapareho ng sa ngayong araw"

    def test_what_falls_is_the_subject_and_nothing_agrees_with_it(self):
        # "ang" before what starts, "ng" after magkaroon for what may fall,
        # and the same verb for the plural showers as for the rain
        runtime = SimpleNamespace(lang="tl", use_24h=False)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code, chance):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, chance],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "Malamang na magsisimula ang ulan bandang alas-5 ng hapon" in (
            _precipitation_line(hourly(63, 70), now, runtime)
        )
        assert "Malamang na magsisimula ang mga pag-ulan bandang alas-5 ng hapon" in (
            _precipitation_line(hourly(81, 70), now, runtime)
        )
        assert "Posibleng magkaroon ng pagkidlat-pagkulog bandang alas-5 ng hapon" in (
            _precipitation_line(hourly(95, 40), now, runtime)
        )

    def test_the_hour_is_the_twelve_hour_clock_with_its_part_of_the_day(self):
        from linecast._timefmt import fmt_hour_phrase

        assert fmt_hour_phrase(15, False, "tl") == "alas-3 ng hapon"
        assert fmt_hour_phrase(9, False, "tl") == "alas-9 ng umaga"
        assert fmt_hour_phrase(19, False, "tl") == "alas-7 ng gabi"
        assert fmt_hour_phrase(3, False, "tl") == "alas-3 ng madaling-araw"
        # One o'clock is "ala-1"; noon and midnight name themselves
        assert fmt_hour_phrase(13, False, "tl") == "ala-1 ng hapon"
        assert fmt_hour_phrase(1, False, "tl") == "ala-1 ng madaling-araw"
        assert fmt_hour_phrase(12, False, "tl") == "alas-12 ng tanghali"
        assert fmt_hour_phrase(0, False, "tl") == "alas-12 ng hatinggabi"
        # The 24-hour clock where the reader chose it
        assert fmt_hour_phrase(15, True, "tl") == "15:00"

    def test_days_stand_whole_after_sa_and_mula(self):
        from linecast.weather.narrative import _day_span, _time_phrase

        runtime = SimpleNamespace(lang="tl", use_24h=False)
        now = datetime(2026, 8, 24, 12)  # a Monday
        tuesday, wednesday, thursday, friday, saturday = (
            now.date().replace(day=d) for d in (25, 26, 27, 28, 29)
        )
        assert _day_span([wednesday, thursday], now, runtime) == "sa Miyerkules at Huwebes"
        assert (
            _day_span([thursday, friday, saturday], now, runtime) == "mula Huwebes hanggang Sabado"
        )
        assert (
            _day_span([tuesday, wednesday, thursday], now, runtime) == "mula bukas hanggang Huwebes"
        )
        # The weekday in full in the prose, not its abbreviation "Miy"
        assert _time_phrase(datetime(2026, 8, 26, 15), now, runtime) == "sa Miyerkules"

    def test_past_precipitation_takes_the_decimal_point(self):
        runtime = SimpleNamespace(lang="tl", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "4.0\u00a0mm ng ulan ang bumagsak sa nakalipas na 24 oras" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_weekdays_use_the_cldr_abbreviations(self):
        assert DAY_NAMES["tl"] == ["Lun", "Mar", "Miy", "Huw", "Biy", "Sab", "Lin"]

    def test_a_date_puts_the_month_first(self):
        from linecast.moon.i18n import gregorian_date_label

        assert gregorian_date_label(datetime(2026, 11, 29), "tl") == "Nob 29, 2026"


class TestMixedDays:
    def test_a_freezing_day_s_chance_is_named_in_words(self):
        """The hover names the kind as the past day's total does, not by
        the row's label: "40% chance of mixed precipitation", not "of
        Mix"; Czech in the genitive, not "Smíšené"."""
        from linecast.weather.view import _precip_kind_lower

        for lang, expected in (
            ("en", "40% chance of mixed precipitation"),
            ("cs", "pravděpodobnost smíšených srážek 40%"),
        ):
            runtime = SimpleNamespace(lang=lang)
            assert (
                _s("chance_of", runtime, p="40%", what=_precip_kind_lower(66, runtime)) == expected
            )
        runtime = SimpleNamespace(lang="en")
        assert _precip_kind_lower(63, runtime) == "rain"
        assert _precip_kind_lower(73, runtime) == "snow"


class TestHungarianWeather:
    def test_comparative_sentences_are_idiomatic(self):
        runtime = SimpleNamespace(lang="hu", celsius=True)
        now = datetime(2026, 8, 24, 15)
        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        same = comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime)
        assert warmer == (
            "A holnapi legmagasabb hőmérséklet 4\u00a0fokkal magasabb lesz, mint a mai"
        )
        assert same == "A holnapi legmagasabb hőmérséklet nagyjából ugyanannyi lesz, mint a mai"

    def test_rain_begins_and_storms_form(self):
        runtime = SimpleNamespace(lang="hu", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)

        def hourly(code):
            return {
                "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
                "precipitation_probability": [0, 0, 0, 0, 0, 70],
                "weather_code": [0, 0, 0, 0, 0, code],
            }

        assert "17\u00a0óra körül valószínűleg eső kezdődik" in (
            _precipitation_line(hourly(63), now, runtime)
        )
        assert "17\u00a0óra körül valószínűleg zivatar alakul ki" in (
            _precipitation_line(hourly(95), now, runtime)
        )

    def test_rain_falling_now_takes_the_article(self):
        runtime = SimpleNamespace(lang="hu", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        hourly = {
            "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
            "precipitation_probability": [90, 90, 0, 0, 0, 0],
            "weather_code": [63, 63, 0, 0, 0, 0],
        }
        assert "Az eső néhány óra múlva megszűnik" in (_precipitation_line(hourly, now, runtime))

    def test_a_run_of_days_takes_the_case_endings(self):
        from linecast.weather.narrative import _day_span

        runtime = SimpleNamespace(lang="hu")
        now = datetime(2026, 8, 24, 12)  # a Monday
        thursday, friday, saturday, sunday = (now.date().replace(day=d) for d in (27, 28, 29, 30))
        monday = now.date().replace(day=31)
        assert _day_span([thursday, friday], now, runtime) == "csütörtökön és pénteken"
        assert _day_span([saturday, sunday, monday], now, runtime) == "szombattól hétfőig"

    def test_past_precipitation(self):
        runtime = SimpleNamespace(lang="hu", metric=True, precip_unit="mm")
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "Az elmúlt 24\u00a0órában 4,0\u00a0mm eső hullott" in (
            _past_precip_line(hourly, now, runtime)
        )

    def test_weekdays_use_standard_abbreviations(self):
        assert DAY_NAMES["hu"] == ["H", "K", "Sze", "Cs", "P", "Szo", "V"]

    def test_dates_run_from_the_year(self):
        from linecast.moon.calendar import month_title
        from linecast.moon.i18n import gregorian_date_label

        assert month_title(2026, 9, "hu") == "2026. szept."
        assert gregorian_date_label(datetime(2026, 9, 27), "hu") == "2026. szept. 27."


class TestSwahili:
    def test_comparative_sentences_and_precipitation(self):
        runtime = SimpleNamespace(
            lang="sw", celsius=True, use_24h=True, metric=True, precip_unit="mm"
        )
        now = datetime(2026, 8, 24, 15)
        assert comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime) == (
            "Kiwango cha juu cha joto kesho kitakuwa juu kwa nyuzi\u00a04 kuliko cha leo"
        )
        assert comparative_sentence({"temperature_2m_max": [20, 21, 22]}, now, runtime) == (
            "Kiwango cha juu cha joto kesho kitakuwa karibu sawa na cha leo"
        )
        assert comparative_sentence(
            {"temperature_2m_max": [20, 21, 22]}, now.replace(hour=9), runtime
        ) == ("Kiwango cha juu cha joto leo kitakuwa karibu sawa na cha jana")
        assert comparative_sentence({"temperature_2m_max": [20, 21, 17]}, now, runtime) == (
            "Kiwango cha juu cha joto kesho kitakuwa chini kwa nyuzi\u00a04 kuliko cha leo"
        )
        hourly = {
            "time": [f"2026-08-24T{h:02d}:00" for h in range(12, 18)],
            "precipitation_probability": [0, 0, 0, 0, 0, 70],
            "weather_code": [0, 0, 0, 0, 0, 95],
        }
        assert "Mvua ya radi inatarajiwa kuanza karibu saa kumi na moja jioni" in (
            _precipitation_line(hourly, now.replace(hour=12, minute=10), runtime)
        )
        hourly = {
            "time": ["2026-08-24T14:00"],
            "precipitation": [4.0],
            "snowfall": [0],
            "weather_code": [63],
        }
        assert "Katika saa 24\u00a0zilizopita kumenyesha mvua ya 4.0\u00a0mm" in _past_precip_line(
            hourly, now, runtime
        )

    def test_precipitation_verbs_agree_when_starting_ending_or_continuing(self):
        from linecast.weather.narrative import precipitation_sentence

        runtime = SimpleNamespace(lang="sw", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        times = [f"2026-08-24T{h:02d}:00" for h in range(12, 15)]
        for code in (51, 53, 55, 56, 57, 61, 73, 95):
            drizzle = code in (51, 53, 55, 56, 57)
            desc = WMO_NAMES_I18N["sw"][code]
            for codes, suffix in (
                ([0, code, code], "yanatarajiwa kuanza" if drizzle else "inatarajiwa kuanza"),
                ([code, 0, 0], "yataisha" if drizzle else "itaisha"),
                ([code] * 3, "yataendelea" if drizzle else "itaendelea"),
            ):
                hourly = {
                    "time": times,
                    "weather_code": codes,
                    "precipitation_probability": [70 if c else 0 for c in codes],
                }
                when = "siku nzima" if codes == [code] * 3 else "baada ya muda wa saa moja hivi"
                assert precipitation_sentence(hourly, now, runtime) == f"{desc} {suffix} {when}"

    def test_showers_are_spells_of_rain_and_take_ki_vi_agreement(self):
        from linecast.weather.narrative import precipitation_sentence

        runtime = SimpleNamespace(lang="sw", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        times = [f"2026-08-24T{h:02d}:00" for h in range(12, 15)]
        for codes, expected in (
            ([0, 81, 81], "Vipindi vya mvua vinatarajiwa kuanza baada ya muda wa saa moja hivi"),
            ([81, 0, 0], "Vipindi vya mvua vitaisha baada ya muda wa saa moja hivi"),
            ([81] * 3, "Vipindi vya mvua vitaendelea siku nzima"),
        ):
            hourly = {
                "time": times,
                "weather_code": codes,
                "precipitation_probability": [70 if c else 0 for c in codes],
            }
            assert precipitation_sentence(hourly, now, runtime) == expected

    def test_the_hour_is_told_in_swahili_time(self):
        from linecast._timefmt import fmt_hour_phrase

        assert fmt_hour_phrase(7, True, "sw") == "moja asubuhi"
        assert fmt_hour_phrase(13, True, "sw") == "saba mchana"
        assert fmt_hour_phrase(18, True, "sw") == "kumi na mbili jioni"
        assert fmt_hour_phrase(19, False, "sw") == "moja usiku"
        assert fmt_hour_phrase(0, True, "sw") == "sita usiku"
        assert fmt_hour_phrase(5, True, "sw") == "kumi na moja alfajiri"

    def test_calendar_labels_remain_distinct_in_narrow_columns(self):
        from linecast.moon.i18n import fmt_month_day
        from linecast.sunshine.i18n import axis_month_labels, relative_day

        runtime = SimpleNamespace(lang="sw")
        assert DAY_NAMES["sw"] == ["J3", "J4", "J5", "Alh", "Ij", "J1", "J2"]
        assert len({name[:2] for name in DAY_NAMES["sw"]}) == 7
        assert fmt_month_day(datetime(2026, 8, 24), runtime) == "24 Ago"
        assert axis_month_labels(runtime)[2] == "Mac"
        assert relative_day(-1, runtime) == "siku 1 iliyopita"
        assert relative_day(-2, runtime) == "siku 2 zilizopita"

    def test_season_events_name_the_month_in_both_hemispheres(self):
        from linecast.moon.i18n import _season_label

        runtime = SimpleNamespace(lang="sw")
        for event, month in enumerate(("Machi", "Juni", "Septemba", "Desemba")):
            assert _season_label(event, -6.8, runtime).endswith(month)
            assert _season_label(event, 51.5, runtime).endswith(month)


class TestTurkishPercentAndUnits:
    def test_the_percent_sign_leads_in_turkish(self):
        from linecast._i18n import fmt_percent

        assert fmt_percent(40, SimpleNamespace(lang="tr")) == "%40"
        assert fmt_percent(40.4, SimpleNamespace(lang="en")) == "40%"
        assert fmt_percent(40, None) == "40%"

    def test_the_wind_reads_km_sa_on_screen_and_km_h_in_json(self):
        from linecast._runtime import WeatherRuntime

        defaults = dict(
            live=False, icons="emoji", oneline=False, celsius=True, metric=True, shading=False
        )
        turkish = WeatherRuntime(lang="tr", **defaults)
        english = WeatherRuntime(lang="en", **defaults)
        assert wind_unit_label(turkish) == "km/sa"
        assert turkish.wind_unit == "km/h"
        assert wind_unit_label(english) == "km/h"
        imperial = WeatherRuntime(lang="tr", **{**defaults, "metric": False})
        assert wind_unit_label(imperial) == "mph"

    def test_the_wind_is_in_metres_per_second_where_the_forecasts_are(self):
        from linecast._runtime import WeatherRuntime

        defaults = dict(
            live=False, icons="emoji", oneline=False, celsius=True, metric=True, shading=False
        )
        japanese = WeatherRuntime(lang="ja", **defaults)
        assert japanese.wind_unit == wind_unit_label(japanese) == "m/s"
        assert japanese.wind_unit_param == "ms"
        assert japanese.wind_kmh(10) == 36
        russian = WeatherRuntime(lang="ru", **defaults)
        assert russian.wind_unit == "m/s" and wind_unit_label(russian) == "м/с"
        for lang in ("en", "de", "zh", "pt-PT", "el"):
            assert WeatherRuntime(lang=lang, **defaults).wind_unit == "km/h", lang
        imperial = WeatherRuntime(lang="ja", **{**defaults, "metric": False})
        assert imperial.wind_unit == "mph" and imperial.wind_unit_param == "mph"
        assert round(imperial.wind_kmh(10), 3) == 16.093


class TestTablesComplete:
    """Every language table carries every English key, so nothing falls
    back to English unnoticed (issue #111). The exceptions are keys whose
    English text is the default the other languages share by design."""

    # A unit that reads the same in most languages is written once, in
    # English, and only the languages that spell it differently carry it.
    # The Canadian index is named AQHI in English and CAS (cote air
    # santé) in French, and by its English name elsewhere.
    # A day of the month alone is its bare number but where the language
    # counts it: 27日, 27일.  The prayers are transliterated in every
    # language but the ones whose own timetables name them otherwise, and
    # the half of an Edo koku is "½" but in Japanese, 半.  Doctor joins
    # two phrases in a row with "; " but where a semicolon reads
    # otherwise (Greek's question mark), and writes a size in B and MB
    # but in French (o, Mo); a help page's section title takes a colon,
    # spaced in French and full-width in Chinese and Japanese.  The month
    # grid names the Hijri and Hebrew months after the civil month in
    # English's order, month then year, but where the language writes the
    # year first (1447年ラマダーン月, 1447 AH ramadán).
    DEFAULTS = {
        "linecast.moon.i18n": {
            "hijri_title",
            "hijri_title_span",
            "hebrew_title",
            "hebrew_title_span",
        },
        "linecast.weather.i18n": {
            "unit_kmh",
            "unit_ms",
            "unit_mph",
            "unit_kn",
            "unit_mm",
            "unit_cm",
            "unit_km",
            "unit_mi",
            "aqhi",
            "day_of_month",
        },
        "linecast.tides.i18n": {"period"},
        "linecast.radar.i18n": {"unit_km", "unit_mi"},
        "linecast.maps.i18n": {"unit_m", "unit_km", "unit_ft", "unit_mi"},
        "linecast.astro.hours.i18n": {
            "imsak",
            "fajr",
            "dhuhr",
            "asr",
            "maghrib",
            "isha",
            "koku_half",
        },
        "linecast.cli_i18n": {
            "unit_km",
            "unit_mi",
            "joiner",
            "unit_b",
            "unit_kb",
            "unit_mb",
            "unit_gb",
            "argparse_heading",
        },
    }
    # Keys a language needs that English does not: the Slavic few-form,
    # Romanian's one and its "de" form for a count of days, a dawn and a
    # dusk word where one twilight word will not do, and the sunrise,
    # sunset, and midnight a language's prayer cards name as prayers
    # (Terbit, Güneş, طلوع آفتاب), with Turkish's Sabah for Fajr after a
    # separate İmsak; and Latin's day of the Moon, luna XVII, which
    # English does not count.
    EXTRAS = {
        "linecast.sunshine.i18n": {
            "in_days_few",
            "days_ago_few",
            "in_days_two",
            "days_ago_two",
            "in_days_many",
            "days_ago_many",
        },
        "linecast.moon.i18n": {"in_days_one", "in_days_many", "in_days_two", "in_days_few", "luna"},
        "linecast.astro.hours.i18n": {"sunrise", "sunset", "midnight", "fajr_after_imsak"},
    }
    # Variants of an English key: Greek's one o'clock, the precipitation
    # noun classes (Swahili ma- and ki-vi, the Romance, Finnish, Czech and
    # Polish plurals, and a feminine plural where a participle agrees with
    # the noun in gender as well as number),
    # the dative "by" a time of day in Russian and Ukrainian, the
    # reference day with Korean's "and" (어제와, 오늘과), the Korean
    # templates whose noun ends in a consonant (눈은, 눈이), midday by its
    # name, a unit spaced or spelled out in a sentence ("12 mm of
    # rain", "3 inches of snow"), rain likely in a part of the day
    # rather than from an hour, and Hungarian's showers and storms, which
    # form rather than begin, a freeze in a part of the day already named
    # and gusts said after one; and a month's name as a date bends it
    # (Russian's "16 рамадана"), for the Hijri, Hebrew and Solar Hijri
    # dates (_i18n.name_in_date).
    VARIANTS = {
        "linecast.sunshine.i18n": ("_dawn", "_dusk"),
        "linecast.moon.i18n": ("_in_date",),
        "linecast._i18n": ("_in_date",),
        # a count's plural forms, cli_i18n.counted
        "linecast.cli_i18n": ("_zero", "_one", "_two", "_few", "_many", "_other"),
        "linecast.weather.i18n": (
            "_one",
            "_ma",
            "_vi",
            "_pl",
            "_fpl",
            "_by",
            "_few",
            "_many",
            "_diff",
            "_diff_one",
            "_diff_few",
            "_then",
            "_heavier",
            "_with",
            "_noon",
            "_prose",
            "_span",
            "_span_becoming",
            "_span_heavier",
            "_heavier_pl",
            "_batchim",
            "_heavier_batchim",
            "_cold",
            "_zt",
            "_same",
            "_freeze",
            "_from",
            "_to",
            "_two",
        ),
    }

    # Keys a language may leave out, and goes without: Thai has no
    # "at that time" that sits in every slot a part of the day takes
    # (not "ลมจะทำให้…รู้สึกหนาว"), so it names the part again; and a
    # language without "later" for a part named twice in one sentence
    # names it twice ("*" is every language).
    # Chinese and Vietnamese write the lunar date with day names of their
    # own (农历八月十五, rằm tháng 8 âm lịch), Thai its date in Thai
    # numerals (แรม ๔ ค่ำ เดือน ๙), and Hebrew its date in Hebrew letters
    # (כ׳ אלול תשפ״ו), built in moon/i18n.py, so they have no use for the
    # templates.
    _LUNAR_DATE = {"lunar_date", "lunar_date_leap", "lunar_month_start"}
    # Noon and midnight go by name only where the name fits: as one bare
    # word, as a phrase of its own ("hacia la medianoche"), or in the form
    # each end of a span takes ("noon_from", "noon_to"); a language says
    # the figure wherever it has none of them.  And rain over a span of
    # hours has a template of its own only where the one for a start reads
    # wrong before a span.
    _NOON_AND_MIDNIGHT = {"noon", "midnight", "around_midnight", "around_noon_tomorrow"}
    # A span from tomorrow's small hours into its morning has a form of
    # its own only where the day turns at dawn and those hours are still
    # tonight's.
    OPTIONAL = {
        ("linecast.weather.i18n", "th"): {"same_time"},
        ("linecast.weather.i18n", "*"): {
            "same_part_later",
            "starting_sure_span",
            "same_time_by",
            "hour_from",
            "hour_to",
            "span_hours_overnight",
        }
        | _NOON_AND_MIDNIGHT,
        ("linecast.moon.i18n", "zh"): _LUNAR_DATE,
        ("linecast.moon.i18n", "zh-Hant"): _LUNAR_DATE,
        ("linecast.moon.i18n", "vi"): _LUNAR_DATE,
        ("linecast.moon.i18n", "th"): {"thai_month", "thai_waxing", "thai_waning"},
        ("linecast.moon.i18n", "he"): {"hebrew_date"},
        # The Council's own words, carried by its leave: they
        # stay as it wrote them until a translation has its
        # leave too. Only "Source:" is the app's to translate.
        ("linecast.moon.i18n", "*"): {
            "anahulu_hoonui",
            "anahulu_poepoe",
            "anahulu_hoemi",
            "kapu_ku",
            "ole",
            "kapu_hua",
            "kapu_kaloa",
            "kapu_kane",
            "kapu_kane_lono",
        },
    }

    # Keys whose presence switches a feature on, and the languages it is
    # on in: Canada's humidex and wind chill show in English and French,
    # the country's two, because those languages carry the words
    # (weather.i18n.felt_index), so no other language may.
    ONLY_IN = {
        "linecast.weather.i18n": (
            {"humidex", "humidex_ahead", "wind_chill", "wind_chill_ahead"},
            {"en", "fr"},
        )
    }

    def _tables(self):
        import importlib
        import pkgutil
        import linecast
        from linecast._i18n import _SETTINGS

        for info in pkgutil.walk_packages(linecast.__path__, "linecast."):
            if "i18n" not in info.name:
                continue
            module = importlib.import_module(info.name)
            for name, obj in vars(module).items():
                # The settings are switches with defaults, not strings: a
                # language sets only what differs, and
                # test_settings_are_ones_the_code_knows reads them.
                if obj is _SETTINGS:
                    continue
                # The tables are LocaleTables, which read the locale
                # files; a plain dict still counts.
                if isinstance(obj, Mapping) and isinstance(obj.get("en"), dict):
                    yield info.name, name, obj

    def test_every_language_has_every_english_key(self):
        from linecast._i18n import LANGUAGE_CODES

        gaps = []
        for module, name, table in self._tables():
            # A variant English happens to carry is optional elsewhere too
            suffixes = self.VARIANTS.get(module, ())
            english = {
                key
                for key in table["en"]
                if not any(
                    key.endswith(end) and key[: -len(end)] in table["en"] for end in suffixes
                )
            } - self.DEFAULTS.get(module, set())
            only, langs = self.ONLY_IN.get(module, (set(), set()))
            for lang in LANGUAGE_CODES:
                carried = set(table.get(lang, {}))
                missing = sorted(
                    english
                    - carried
                    - self.OPTIONAL.get((module, lang), set())
                    - self.OPTIONAL.get((module, "*"), set())
                    - (set() if lang in langs else only)
                )
                if missing:
                    gaps.append(f"{module}.{name} {lang}: {missing}")
                stray = sorted(only & carried) if lang not in langs else []
                if stray:
                    gaps.append(f"{module}.{name} {lang} switches on {stray}")
        assert not gaps, "\n".join(gaps)

    def test_no_language_carries_a_key_english_does_not(self):
        dead = []
        for module, name, table in self._tables():
            english = set(table["en"]) | self.EXTRAS.get(module, set())
            suffixes = self.VARIANTS.get(module, ())

            def variant_of_english(key, en=table["en"], suffixes=suffixes):
                # Variants stack: a turn heavier for a plural noun is
                # "ending_heavier_pl"
                return any(
                    key.endswith(end)
                    and (key[: -len(end)] in en or variant_of_english(key[: -len(end)]))
                    for end in suffixes
                )

            for lang, strings in table.items():
                extra = sorted(key for key in set(strings) - english if not variant_of_english(key))
                if extra:
                    dead.append(f"{module}.{name} {lang}: {extra}")
        assert not dead, "\n".join(dead)


class TestPersianOrthography:
    """Persian writes its own kaf and yeh (ک ی), never the Arabic ones
    (ك ي ى) that an Arabic keyboard or a careless paste leaves behind.
    They look alike, but they sort, search and join differently."""

    ARABIC = {"ك": "ARABIC LETTER KAF", "ي": "ARABIC LETTER YEH", "ى": "ARABIC LETTER ALEF MAKSURA"}

    def _strings(self, value, path):
        if isinstance(value, str):
            yield path, value
        elif isinstance(value, dict):
            for key, item in value.items():
                yield from self._strings(item, f"{path}[{key!r}]")
        elif isinstance(value, (list, tuple)):
            for n, item in enumerate(value):
                yield from self._strings(item, f"{path}[{n}]")

    def _persian(self):
        import importlib
        import pkgutil
        import linecast
        from linecast import _timefmt

        yield "linecast._timefmt._HOUR_24['fa']", _timefmt._HOUR_24.get("fa", "")
        for info in pkgutil.walk_packages(linecast.__path__, "linecast."):
            if "i18n" not in info.name:
                continue
            module = importlib.import_module(info.name)
            for name, obj in vars(module).items():
                if isinstance(obj, Mapping) and "fa" in obj:
                    yield from self._strings(obj["fa"], f"{info.name}.{name}['fa']")

    def test_no_arabic_kaf_or_yeh_in_persian(self):
        found = [
            f"{path}: {self.ARABIC[ch]} in {text!r}"
            for path, text in self._persian()
            for ch in self.ARABIC
            if ch in text
        ]
        assert not found, "\n".join(found)


class TestUrduOrthography:
    """Urdu writes its own kaf, yeh and heh (ک ی ہ, with ھ and ے), never
    the Arabic look-alikes (ك ي ه ى ة) an Arabic keyboard leaves behind:
    they join, sort and search differently, and ه is not ہ."""

    ARABIC = {
        "ك": "ARABIC LETTER KAF",
        "ي": "ARABIC LETTER YEH",
        "ه": "ARABIC LETTER HEH",
        "ى": "ARABIC LETTER ALEF MAKSURA",
        "ة": "ARABIC LETTER TEH MARBUTA",
    }

    def _urdu(self):
        import importlib
        import pkgutil
        import linecast
        from linecast import _timefmt

        strings = TestPersianOrthography()._strings
        yield "linecast._timefmt._HOUR_24['ur']", _timefmt._HOUR_24["ur"]
        yield (
            "linecast._timefmt._urdu_hour",
            "".join(_timefmt.fmt_hour_phrase(h, False, "ur") for h in range(24)),
        )
        for info in pkgutil.walk_packages(linecast.__path__, "linecast."):
            if "i18n" not in info.name:
                continue
            module = importlib.import_module(info.name)
            for name, obj in vars(module).items():
                if isinstance(obj, Mapping) and "ur" in obj:
                    yield from strings(obj["ur"], f"{info.name}.{name}['ur']")

    def test_no_arabic_look_alikes_in_urdu(self):
        texts = list(self._urdu())
        assert len(texts) > 1000
        found = [
            f"{path}: {self.ARABIC[ch]} in {text!r}"
            for path, text in texts
            for ch in self.ARABIC
            if ch in text
        ]
        assert not found, "\n".join(found)


class TestRegionalVariants:
    """pt-PT, es-ES, and fr-CA are overlays: a block holds only the keys
    it changes, and a lookup reads through to the base, then English."""

    def _tables(self):
        return TestTablesComplete()._tables()

    def test_a_variant_changes_only_keys_its_base_has(self):
        import re
        from linecast._i18n import VARIANTS

        wrong = []
        for module, name, table in self._tables():
            for variant, base in VARIANTS.items():
                for key, text in table.get(variant, {}).items():
                    if key not in table.get(base, {}):
                        wrong.append(f"{module}.{name} {variant}: {key} is not in {base}")
                        continue
                    if text == table[base][key]:
                        wrong.append(f"{module}.{name} {variant}: {key} is the same as {base}")

                    # The noun with or without its article is the one slot
                    # to the code, which fills both: "{desc} se terminant"
                    # in Canada, "fin de {desc_def}" in France
                    # And so are a span's hours with or without the word
                    # the two share: "上午7時至10時" in Hong Kong
                    def fields(t):
                        for slot, same in (("desc_def", "desc"), ("from", "start"), ("to", "end")):
                            t = t.replace("{%s}" % slot, "{%s}" % same)
                        return set(re.findall(r"{\w+}", t))

                    if fields(text) != fields(table[base][key]):
                        wrong.append(f"{module}.{name} {variant}: {key} placeholders differ")
        assert not wrong, "\n".join(wrong)

    def test_a_lookup_reads_the_variant_then_the_base_then_english(self):
        from linecast._i18n import lookup, table_for, has_text

        table = {
            "en": {"a": "A", "b": "B", "c": "C"},
            "pt": {"a": "pt a", "b": "pt b"},
            "pt-PT": {"a": "PT a"},
        }
        assert lookup(table, "a", "pt-PT") == "PT a"
        assert lookup(table, "b", "pt-PT") == "pt b"
        assert lookup(table, "c", "pt-PT") == "C"
        assert lookup(table, "d", "pt-PT") == "d"
        assert lookup(table, "a", "pt") == "pt a"
        assert lookup(table, "a", "xx") == "A"
        assert table_for({"en": [1], "pt": [2]}, "pt-PT") == [2]
        assert table_for({"en": [1], "pt": [2], "pt-PT": [3]}, "pt-PT") == [3]
        assert table_for({"en": [1]}, "pt-PT") == [1]
        assert has_text(table, "a", "pt-PT") and has_text(table, "b", "pt-PT")
        assert not has_text(table, "c", "pt-PT") and not has_text(table, "c", "pt")
        assert has_text(table, "c", "en") and has_text(table, "c", "xx")

    def test_the_words_that_differ(self):
        from linecast.weather.i18n import _s, wmo_label
        from linecast.maps.i18n import ms
        from linecast.weather.narrative import _precip_descs
        from types import SimpleNamespace as runtime

        pt, pt_pt = runtime(lang="pt"), runtime(lang="pt-PT")
        assert _s("humidity", pt) == "Umidade" and _s("humidity", pt_pt) == "Humidade"
        assert _s("fog_ending", pt, time="logo") == "o nevoeiro se dissipará logo"
        assert _s("fog_ending", pt_pt, time="logo") == "o nevoeiro vai dissipar-se logo"
        assert _s("gusts_to", pt_pt, speed="50 km/h", time="logo") == "rajadas até 50 km/h logo"
        assert _s("rain", pt_pt) == "chuva"
        assert wmo_label(81, "pt") == "Pancadas de chuva" and wmo_label(81, "pt-PT") == "Aguaceiros"
        assert wmo_label(63, "pt-PT") == "Chuva"
        assert _precip_descs("pt-PT")[81] == "aguaceiros" and _precip_descs("pt-PT")[63] == "chuva"
        assert _s("retry_key", runtime(lang="es")).startswith("Presione")
        assert _s("retry_key", runtime(lang="es-ES")).startswith("Pulse")
        assert wmo_label(3, "es") == "Nublado" and wmo_label(3, "es-ES") == "Cubierto"
        assert _precip_descs("es")[61] == "lluvia ligera"
        assert _precip_descs("es-ES")[61] == "lluvia débil"
        assert ms("hov_ferry", "fr") == "ferry" and ms("hov_ferry", "fr-CA") == "traversier"
        assert ms("hov_river", "fr-CA") == "rivière"

    def test_hong_kong_tells_the_hour_as_the_observatory_does(self):
        from linecast._timefmt import fmt_hour_phrase

        assert [fmt_hour_phrase(h, True, "zh-HK") for h in (0, 2, 9, 12, 15, 18, 21)] == [
            "午夜12時",
            "凌晨2時",
            "上午9時",
            "中午12時",
            "下午3時",
            "傍晚6時",
            "晚上9時",
        ]
        # Taiwan keeps the 24-hour hour
        assert fmt_hour_phrase(15, True, "zh-Hant") == "15時"

    def test_french_spaces_the_hour(self):
        from linecast._timefmt import fmt_hour_phrase

        assert fmt_hour_phrase(18, True, "fr") == "18\u00a0h"
        assert fmt_hour_phrase(18, True, "fr-CA") == "18\u00a0h"
        assert fmt_hour_phrase(18, True, "es-ES") == "18:00"
        assert fmt_hour_phrase(18, True, "pt-PT") == "18h"

    def test_spanish_and_portuguese_hours(self):
        """No leading zero in running text, and one o'clock takes the
        singular article, as Greek's does."""
        from linecast._timefmt import fmt_hour_phrase
        from linecast.weather.i18n import _s
        from types import SimpleNamespace as runtime

        assert fmt_hour_phrase(9, True, "es") == "9:00"
        assert fmt_hour_phrase(9, True, "pt") == "9h"
        es, pt_pt = runtime(lang="es"), runtime(lang="pt-PT")
        assert _s("around", es, time="1:00") == "hacia la 1:00"
        assert _s("around", es, time="13:00") == "hacia las 13:00"
        assert _s("around", runtime(lang="es-ES"), time="1:00") == "hacia la 1:00"
        assert _s("around", pt_pt, time="1h") == "por volta da 1h"
        assert _s("around", pt_pt, time="10h") == "por volta das 10h"
        assert _s("around", runtime(lang="el"), time="01:00") == "γύρω στη 01:00"
        assert _s("around", runtime(lang="en"), time="1:00") == "around 1:00"

    def test_providers_take_the_base_language(self):
        from linecast._i18n import accept_language, base_language, geocoder_language
        from linecast.weather.alert_feeds import alert_source

        assert base_language("pt-PT") == "pt" and base_language("pt") == "pt"
        assert geocoder_language("pt-PT") == "pt" and geocoder_language("es") == "es"
        assert accept_language("fr-CA") == "fr-CA,fr" and accept_language("fr") == "fr"
        assert alert_source("CA", "fr-CA") == alert_source("CA", "fr") == "Environnement Canada"


class TestUnitLabels:
    def _runtime(self, lang, metric=True):
        from linecast._runtime import WeatherRuntime

        return WeatherRuntime(
            live=False,
            icons="emoji",
            oneline=False,
            celsius=metric,
            metric=metric,
            shading=False,
            lang=lang,
        )

    def test_the_wind_reads_as_the_language_writes_it(self):
        from linecast.weather.i18n import fmt_wind

        assert fmt_wind(12, self._runtime("en")) == "12km/h"
        assert fmt_wind(12, self._runtime("nl")) == "12\u00a0km/u"
        assert fmt_wind(12, self._runtime("da")) == "12\u00a0m/s"
        assert fmt_wind(12, self._runtime("de")) == "12\u00a0km/h"
        assert fmt_wind(12, self._runtime("ja")) == "12m/s"
        assert fmt_wind(12, self._runtime("ru")) == "12\u00a0м/с"
        assert fmt_wind(12, self._runtime("sv")) == "12\u00a0m/s"
        assert fmt_wind(12, self._runtime("tr")) == "12\u00a0km/sa"
        assert fmt_wind(12, self._runtime("eo")) == "12\u00a0km/h"
        assert fmt_wind(12, self._runtime("uk")) == "12\u00a0м/с"
        assert fmt_wind(12, self._runtime("th")) == "12\u00a0กม./ชม."
        assert fmt_wind(12, self._runtime("tr", metric=False)) == "12\u00a0mph"

    def test_the_rain_and_the_radar_distance_follow(self):
        from linecast.radar.i18n import rs

        assert precip_unit_label(self._runtime("uk")) == "мм"
        assert self._runtime("uk").precip_unit == "mm"
        assert precip_unit_label(self._runtime("fr")) == "mm"
        assert rs("unit_km", "uk") == "км" and rs("unit_km", "fr") == "km"
        near = rs("near", "uk", dist=12, unit=rs("unit_km", "uk"), dir="ПнС", name="Київ")
        assert near == "12 км на ПнС від Київ"


class TestWeatherLocaleImprovements:
    def test_same_temperature_sentences_are_idiomatic(self):
        expected = {
            "fr": "La maximale de demain sera proche de celle d'aujourd'hui",
            "es": "La máxima de mañana será parecida a la de hoy",
            "da": "I morgen bliver den højeste temperatur omtrent som i dag",
            "it": "La massima di domani sarà simile a quella di oggi",
            "nl": "Morgen wordt de maximumtemperatuur ongeveer even hoog als vandaag",
            "pt": "A máxima de amanhã será parecida com a de hoje",
            "sv": "I morgon blir maxtemperaturen ungefär som i dag",
            "fi": "Huomenna ylin lämpötila on suunnilleen sama kuin tänään",
            "ko": "내일 최고기온은 오늘과 비슷하겠습니다",
        }
        daily = {"temperature_2m_max": [20, 21, 22]}
        now = datetime(2026, 8, 24, 15)

        for lang, sentence in expected.items():
            runtime = SimpleNamespace(lang=lang, celsius=True)
            assert comparative_sentence(daily, now, runtime) == sentence

    def test_finnish_comparatives_use_the_weather_case(self):
        runtime = SimpleNamespace(lang="fi", celsius=True)
        now = datetime(2026, 8, 24, 15)

        warmer = comparative_sentence({"temperature_2m_max": [20, 21, 25]}, now, runtime)
        cooler = comparative_sentence({"temperature_2m_max": [20, 21, 17]}, now, runtime)

        assert warmer == "Huomenna ylin lämpötila on 4\u00a0astetta korkeampi kuin tänään"
        assert cooler == "Huomenna ylin lämpötila on 4\u00a0astetta alempi kuin tänään"

    def test_finnish_sets_the_percent_sign_off_with_a_space(self):
        # as its own MOON.illuminated does, so the usage screen's moon
        # line and the views agree with it
        from linecast._i18n import fmt_percent
        from linecast.cli_i18n import cs

        runtime = SimpleNamespace(lang="fi")
        nbsp = "\N{NO-BREAK SPACE}"
        assert fmt_percent(73, runtime) == f"73{nbsp}%"
        assert (
            cs(
                "moon_tonight",
                "fi",
                icon="◕",
                name="Vähenevä kuu",
                percent=fmt_percent(73, runtime),
            )
            == f"◕ Vähenevä kuu, 73{nbsp}% valaistunut"
        )

    def test_standard_german_and_dutch_weekday_abbreviations(self):
        assert DAY_NAMES["de"] == ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
        assert DAY_NAMES["nl"] == ["ma", "di", "wo", "do", "vr", "za", "zo"]

    def test_indonesian_historical_comparison_no_longer_falls_back_to_english(self):
        runtime = SimpleNamespace(lang="id")
        assert _s("hist_near_avg", runtime) == "mendekati rata-rata"
        assert _s("hist_above_avg", runtime, diff="3°") == "3° di atas rata-rata"
        assert _s("hist_below_avg", runtime, diff="3°") == "3° di bawah rata-rata"


class TestJapaneseWeather:
    def test_comparative_sentence_has_no_word_spaces(self):
        runtime = SimpleNamespace(lang="ja", celsius=False)
        daily = {"temperature_2m_max": [70, 80, 80]}

        sentence = comparative_sentence(daily, datetime(2026, 8, 24, 10), runtime)

        assert sentence == "今日の最高気温は昨日より10度高いでしょう"

    def test_partly_cloudy_is_idiomatic(self):
        assert WMO_NAMES_I18N["ja"][2] == "晴れ時々曇り"

    def test_forecast_phrases_use_japanese_grammar(self):
        runtime = SimpleNamespace(lang="ja")
        assert _s("ending", runtime, desc="雨", time="まもなく") == "雨はまもなくやむでしょう"
        assert _s("continuing", runtime, desc="雨") == "雨は一日中続くでしょう"
        assert _s("on_day", runtime, day="火") == "火曜日に"

    def test_same_day_forecast_uses_japanese_hour_suffix(self):
        runtime = SimpleNamespace(lang="ja", use_24h=True)
        now = datetime(2026, 8, 24, 12, 10)
        hourly = {
            "time": [
                "2026-08-24T12:00",
                "2026-08-24T13:00",
                "2026-08-24T14:00",
                "2026-08-24T15:00",
                "2026-08-24T16:00",
                "2026-08-24T17:00",
            ],
            "precipitation_probability": [0, 0, 0, 0, 0, 70],
            "weather_code": [0, 0, 0, 0, 0, 63],
        }

        line = _precipitation_line(hourly, now, runtime)

        # Seventy percent is "likely"; eighty and up would drop the hedge
        assert "17時頃に雨となる見込みです" in line

    def test_past_rain_uses_quantity_term_and_localized_unit(self):
        runtime = SimpleNamespace(lang="ja", metric=False)
        now = datetime(2026, 8, 24, 12)
        hourly = {
            "time": ["2026-08-24T11:00"],
            "precipitation": [0.22],
            "snowfall": [0],
            "weather_code": [63],
        }

        line = _past_precip_line(hourly, now, runtime)

        assert "過去24時間の降水量は0.22インチでした" in line


class TestTwilightDirection:
    """Languages with separate dawn and dusk words get the right one."""

    def test_dawn_and_dusk_words_differ_where_the_language_splits(self):
        from linecast.sunshine.i18n import sky_phase

        expected = {
            "pl": ("świt cywilny", "zmierzch cywilny"),
            "id": ("fajar sipil", "senja sipil"),
            "sv": ("borgerlig gryning", "borgerlig skymning"),
            "fr": ("aube civile", "crépuscule civil"),
            "it": ("alba civile", "crepuscolo civile"),
            "de": ("bürgerliche Morgendämmerung", "bürgerliche Abenddämmerung"),
            "zh": ("民用晨光", "民用昏影"),
            "zh-Hant": ("民用晨光", "民用昏影"),
            "uk": ("цивільний світанок", "цивільні сутінки"),
            "vi": ("bình minh dân dụng", "hoàng hôn dân dụng"),
        }
        for lang, (dawn, dusk) in expected.items():
            runtime = SimpleNamespace(lang=lang)
            assert sky_phase(-4, runtime, morning=True) == dawn
            assert sky_phase(-4, runtime, morning=False) == dusk

    def test_generic_words_stay_put_where_the_language_does_not_split(self):
        from linecast.sunshine.i18n import sky_phase

        for lang in ("en", "fi", "ja", "ko", "no", "da", "is"):
            runtime = SimpleNamespace(lang=lang)
            generic = sky_phase(-4, runtime)
            assert sky_phase(-4, runtime, morning=True) == generic
            assert sky_phase(-4, runtime, morning=False) == generic

    def test_no_direction_keeps_the_generic_name(self):
        from linecast.sunshine.i18n import sky_phase

        assert sky_phase(-4, SimpleNamespace(lang="pl")) == "zmierzch cywilny"
        assert sky_phase(-10, SimpleNamespace(lang="pl"), morning=True) == "świt żeglarski"

    def test_day_and_night_ignore_the_direction(self):
        from linecast.sunshine.i18n import sky_phase

        runtime = SimpleNamespace(lang="pl")
        assert sky_phase(10, runtime, morning=True) == sky_phase(10, runtime)
        assert sky_phase(-30, runtime, morning=False) == sky_phase(-30, runtime)

    def test_polish_and_finnish_nautical_terms_are_standard(self):
        from linecast.sunshine.i18n import sky_phase

        assert sky_phase(-10, SimpleNamespace(lang="pl"), morning=False) == "zmierzch żeglarski"
        assert sky_phase(-10, SimpleNamespace(lang="fi")) == "nauttinen hämärä"


class TestRelativeDays:
    def test_scandinavian_ago_keeps_its_preposition(self):
        """'för … sedan' and 'for … siden' wrap the count on both sides."""
        from linecast.sunshine.i18n import relative_day

        expected = {
            "sv": ("för 1 dag sedan", "för 3 dagar sedan"),
            "da": ("for 1 dag siden", "for 3 dage siden"),
            "no": ("for 1 dag siden", "for 3 dager siden"),
        }
        for lang, (one, three) in expected.items():
            runtime = SimpleNamespace(lang=lang)
            assert relative_day(-1, runtime) == one
            assert relative_day(-3, runtime) == three

    def test_ukrainian_counts_days_in_three_forms(self):
        """1, 21 take one form; 2–4, 22–24 another; 5–20 and 11–14 a third."""
        from linecast.sunshine.i18n import relative_day

        runtime = SimpleNamespace(lang="uk")
        expected = {
            1: "через 1 день",
            2: "через 2 дні",
            5: "через 5 днів",
            11: "через 11 днів",
            21: "через 21 день",
            24: "через 24 дні",
            -1: "1 день тому",
            -3: "3 дні тому",
            -12: "12 днів тому",
        }
        for diff, text in expected.items():
            assert relative_day(diff, runtime) == text, diff

    def test_russian_counts_days_in_three_forms(self):
        from linecast.sunshine.i18n import relative_day

        runtime = SimpleNamespace(lang="ru")
        expected = {
            1: "через 1 день",
            2: "через 2 дня",
            5: "через 5 дней",
            11: "через 11 дней",
            21: "через 21 день",
            24: "через 24 дня",
            -1: "1 день назад",
            -3: "3 дня назад",
            -12: "12 дней назад",
        }
        for diff, text in expected.items():
            assert relative_day(diff, runtime) == text, diff

    def test_czech_counts_one_then_two_to_four_then_the_rest(self):
        """Unlike Russian, 21 and 22 take the plural of five."""
        from linecast.sunshine.i18n import relative_day

        runtime = SimpleNamespace(lang="cs")
        expected = {
            1: "za 1 den",
            2: "za 2 dny",
            4: "za 4 dny",
            5: "za 5 dní",
            21: "za 21 dní",
            22: "za 22 dní",
            -1: "před 1 dnem",
            -3: "před 3 dny",
            -12: "před 12 dny",
        }
        for diff, text in expected.items():
            assert relative_day(diff, runtime) == text, diff

    def test_romanian_puts_de_before_the_noun_from_twenty(self):
        from linecast.sunshine.i18n import relative_day

        runtime = SimpleNamespace(lang="ro")
        expected = {
            1: "peste 1 zi",
            2: "peste 2 zile",
            19: "peste 19 zile",
            20: "peste 20 de zile",
            21: "peste 21 de zile",
            101: "peste 101 zile",
            -1: "acum 1 zi",
            -3: "acum 3 zile",
            -30: "acum 30 de zile",
        }
        for diff, text in expected.items():
            assert relative_day(diff, runtime) == text, diff

    def test_icelandic_counts_every_one_but_eleven_as_one(self):
        # as the forecast's degrees always did: "21 stigi", and now the days
        from linecast._i18n import plural_category
        from linecast.sunshine.i18n import relative_day

        assert [plural_category("is", n) for n in (1, 11, 21, 31, 101, 111, 2, 0, 1.5)] == [
            "one",
            "many",
            "one",
            "one",
            "one",
            "many",
            "many",
            "many",
            "many",
        ]
        runtime = SimpleNamespace(lang="is")
        expected = {
            1: "eftir 1 dag",
            11: "eftir 11 daga",
            21: "eftir 21 dag",
            -21: "fyrir 21 degi",
            -3: "fyrir 3 dögum",
        }
        for diff, text in expected.items():
            assert relative_day(diff, runtime) == text, diff

    def test_the_irish_rule_sets_three_to_six_and_seven_to_ten_apart(self):
        # 1 one, 2 two, 3 to 6 few, 7 to 10 many, the rest and a fraction
        # other, as CLDR draws the lines: "3 chomhad", "7 gcomhad", "20 comhad"
        from linecast._i18n import _SETTINGS, plural_category

        _SETTINGS["xx"] = {"plural": "irish"}
        try:
            counts = (1, 2, 3, 6, 7, 10, 11, 20, 21, 102, 0, 1.5)
            assert [plural_category("xx", n) for n in counts] == [
                "one",
                "two",
                "few",
                "few",
                "many",
                "many",
                "other",
                "other",
                "other",
                "other",
                "other",
                "other",
            ]
        finally:
            del _SETTINGS["xx"]

    def test_the_lithuanian_rule_sets_the_teens_with_the_tens(self):
        # 1 and 21 one, 2 to 9 and 22 to 29 few, 0 and 10 to 20 other,
        # a fraction many, as CLDR draws the lines
        from linecast._i18n import _SETTINGS, plural_category

        _SETTINGS["xx"] = {"plural": "lithuanian"}
        try:
            counts = (1, 21, 101, 2, 9, 22, 29, 0, 10, 11, 12, 19, 20, 30, 111, 1.5)
            assert [plural_category("xx", n) for n in counts] == [
                "one",
                "one",
                "one",
                "few",
                "few",
                "few",
                "few",
                "other",
                "other",
                "other",
                "other",
                "other",
                "other",
                "other",
                "other",
                "many",
            ]
        finally:
            del _SETTINGS["xx"]

    def test_lithuanian_counts_the_teens_with_the_tens(self):
        # "po" takes the genitive, singular after 1 and 21 and plural
        # otherwise; "prieš" the accusative, plural from 2 to 9 but the
        # genitive plural from 10 to 20
        from linecast.sunshine.i18n import relative_day

        runtime = SimpleNamespace(lang="lt")
        expected = {
            1: "po 1 dienos",
            2: "po 2 dienų",
            11: "po 11 dienų",
            21: "po 21 dienos",
            -1: "prieš 1 dieną",
            -3: "prieš 3 dienas",
            -12: "prieš 12 dienų",
            -21: "prieš 21 dieną",
            -22: "prieš 22 dienas",
        }
        for diff, text in expected.items():
            assert relative_day(diff, runtime) == text, diff

    def test_the_moon_counts_romanian_days_the_same_way(self):
        from linecast.moon.i18n import _ms

        runtime = SimpleNamespace(lang="ro")
        assert _ms("in_days", runtime, days="1") == "peste 1 zi"
        assert _ms("in_days", runtime, days="3") == "peste 3 zile"
        assert _ms("in_days", runtime, days="25") == "peste 25 de zile"
        assert _ms("in_days", runtime, days="3.5") == "peste 3.5 zile"
        assert _ms("in_days", runtime=SimpleNamespace(lang="ru"), days="25") == "через 25 д"


class TestMonthAxisLabels:
    def test_french_june_and_july_are_distinct(self):
        from linecast.sunshine.i18n import axis_month_labels

        labels = axis_month_labels(SimpleNamespace(lang="fr"))
        assert labels[5] == "jun"
        assert labels[6] == "jul"

    def test_wide_labels_are_distinct_in_every_language(self):
        """No two months may truncate to the same axis label."""
        from linecast._i18n import MONTHS
        from linecast.sunshine.i18n import _AXIS_MONTHS, axis_month_labels

        for lang in set(MONTHS) | set(_AXIS_MONTHS):
            labels = axis_month_labels(SimpleNamespace(lang=lang))
            assert len(set(labels)) == 12, lang


class TestKoreanMoonNames:
    def test_everyday_phase_words(self):
        from linecast._i18n import MOON_PHASES

        assert MOON_PHASES["ko"] == [
            "삭",
            "초승달",
            "상현달",
            "차오르는 달",
            "보름달",
            "기우는 달",
            "하현달",
            "그믐달",
        ]


class TestMoonPhaseCase:
    # Languages that capitalise only a sentence's first word and its
    # proper nouns; German, and the ones that capitalise the Moon itself
    # (Měsíc, Luna, Ay), are left to their own rules.
    SENTENCE_CASE = (
        "da",
        "es",
        "fi",
        "fr",
        "hu",
        "id",
        "is",
        "it",
        "nl",
        "no",
        "pl",
        "pt",
        "ro",
        "sv",
    )

    def test_phases_in_sentence_case(self):
        from linecast._i18n import MOON_PHASES

        for lang in self.SENTENCE_CASE:
            for name in MOON_PHASES[lang]:
                first, *rest = name.split()
                assert all(word.islower() for word in rest), (lang, name)
