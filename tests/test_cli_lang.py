"""The command line in the run's language: --lang wherever it is
given, read only when something is printed."""

import io
import sys
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

import pytest

from linecast import __main__ as cli
from linecast import _config, _runtime
from linecast.cli_i18n import CLI, DOCTOR, flag_lang, take_lang


def run(*argv):
    """`linecast *argv*`: (stdout, stderr, exit code)."""
    out, err = io.StringIO(), io.StringIO()
    code = 0
    with mock.patch.object(sys, "argv", ["linecast", *argv]), \
            redirect_stdout(out), redirect_stderr(err):
        try:
            cli.main()
        except SystemExit as exit_:
            code = exit_.code
    return out.getvalue(), err.getvalue(), code


@pytest.fixture
def japanese():
    """A stand-in Japanese CLI table: the words a test looks for."""
    CLI["ja"] = {"blurb_weather": "天気の画面", "section_commands": "コマンド"}
    yield
    del CLI["ja"]


class TestScan:
    def test_the_last_lang_wins_in_either_spelling(self):
        assert flag_lang(["--print", "--lang", "ja"]) == "ja"
        assert flag_lang(["--lang=fr", "--lan", "de"]) == "de"
        assert flag_lang(["--lang"]) is None
        assert flag_lang(["--", "--lang", "ja"]) is None

    def test_taking_it_off_leaves_the_rest(self):
        assert take_lang(["km/h", "--lang", "ja"]) == (["km/h"], "ja")
        assert take_lang(["--lang=fr", "set", "Kyoto"]) == (["set", "Kyoto"], "fr")
        assert take_lang(["show"]) == (["show"], None)
        assert take_lang(["--lang"]) == (["--lang"], None)


class TestDispatch:
    def test_before_a_view_it_is_handed_to_the_views_own_flag(self):
        seen = {}

        def capture(name):
            return mock.Mock(main=lambda: seen.update(argv=list(sys.argv)))
        with mock.patch("importlib.import_module", side_effect=capture):
            run("--lang", "ja", "moon", "--print")
        assert seen["argv"] == ["linecast moon", "--lang", "ja", "--print"]
        assert _runtime.LANG_FLAG is None

    def test_a_settings_command_never_sees_it_but_the_run_does(self):
        seen = {}

        def capture(name):
            return mock.Mock(main=lambda: seen.update(
                argv=list(sys.argv), lang=_runtime.resolve_lang(None)))
        with mock.patch("importlib.import_module", side_effect=capture):
            run("wind", "km/h", "--lang", "ja")
        assert seen["argv"] == ["linecast wind", "km/h"]
        assert seen["lang"] == ("ja", "flag")
        # and the next run starts without it
        with mock.patch("importlib.import_module", side_effect=capture):
            run("wind")
        assert seen["lang"] != ("ja", "flag")

    def test_language_saves_its_argument_not_the_runs_language(self):
        run("language", "ja", "--lang", "fr")
        assert _config.saved("language") == "ja"
        _config.write_config({})
        out, _err, _code = run("language", "--lang", "ja")
        assert _config.saved("language") is None
        assert "[--lang]" in out

    def test_doctor_takes_it(self):
        out, err, code = run("doctor", "--offline", "--json", "--lang", "ja")
        assert code == 0, err
        assert '"language_source": "flag"' in out


class TestPrinted:
    def test_the_usage_screen_speaks_a_leading_lang(self, japanese):
        out, _err, _code = run("--lang", "ja")
        assert "コマンド:" in out
        assert "天気の画面" in out

    def test_a_views_help_speaks_its_own_lang_wherever_it_stands(self, japanese):
        out, _err, code = run("weather", "--help", "--lang", "ja")
        assert code == 0
        assert "天気の画面" in out

    def test_an_error_has_argparses_frame_in_the_language(self):
        CLI["ja"] = {"argparse_usage": "使い方: ", "argparse_error": "{prog}: エラー: {message}",
                     "zoom_invalid": "0 より大きい度数（{value}）",
                     "argparse_options": "オプション"}
        try:
            _out, err, code = run("radar", "--zoom", "0", "--lang", "ja")
            assert code == 2
            assert err.startswith("使い方: linecast radar [options]\n")
            assert "linecast radar: エラー: argument --zoom: 0 より大きい度数（'0'）" in err
            out, _err, _code = run("doctor", "--help", "--lang", "ja")
            assert "オプション:" in out
            assert out.startswith("使い方: ")
        finally:
            del CLI["ja"]

    def test_in_english_argparse_writes_its_own_frame(self):
        _out, err, code = run("radar", "--zoom", "0")
        assert code == 2
        assert err.startswith("usage: linecast radar [options]\n")
        assert "linecast radar: error: argument --zoom: expected degrees above 0, got '0'" in err

    def test_a_settings_command_describes_and_speaks_the_runs_language(self):
        CLI["ja"] = {"wind_auto_tag": "auto: {units}単位・{code}",
                     "setting_run_to_fix": "固定するには {commands}",
                     "or_more": "{rest}、{last}", "wind_set": "風速の単位: {unit}"}
        try:
            out, _err, _code = run("wind", "--lang", "ja")
            # m/s, as Japanese forecasts give it, and said in Japanese
            assert out.startswith("m/s  [auto: metric単位・ja]\n")
            assert ("固定するには 'linecast wind km/h', 'linecast wind m/s', "
                    "'linecast wind mph'、'linecast wind kn'") in out
            out, _err, _code = run("--lang", "ja", "wind", "kn")
            assert out == "風速の単位: kn\n"
        finally:
            del CLI["ja"]

    def test_doctors_page_speaks_it_and_its_json_does_not(self):
        DOCTOR["ja"] = {"preferences": "設定", "units": "単位", "nothing_set": "なし",
                        "location_auto": "自動（IP による位置）"}
        try:
            out, _err, _code = run("doctor", "--offline", "--lang", "ja")
            assert "\n設定\n" in out
            assert "  単位       metric (auto)" in out
            assert "自動（IP による位置）" in out
            out, _err, _code = run("doctor", "--offline", "--json", "--lang", "ja")
            assert '"location": "auto (IP geolocation)"' in out
        finally:
            del DOCTOR["ja"]

    def test_errors_before_a_view_speak_the_runs_language(self):
        CLI["ja"] = {"unknown_command": "linecast: 「{command}」というコマンドはありません",
                     "did_you_mean": "もしかして「{command}」？",
                     "radar_unknown_layer": "レーダーの層が違います: radar, satellite"}
        try:
            _out, err, code = run("--lang", "ja", "wether")
            assert code == 1
            assert err.startswith("linecast: 「wether」というコマンドはありません\n"
                                  "もしかして「linecast weather」？\n")
            _out, err, code = run("radar", "--layer", "fog", "--lang", "ja")
            assert (code, err) == (2, "レーダーの層が違います: radar, satellite\n")
        finally:
            del CLI["ja"]

    def test_a_section_title_takes_the_languages_colon(self):
        out, _err, _code = run("doctor", "--help", "--lang", "fr")
        assert "\noptions\u00a0:\n" in out
        out, _err, _code = run("--lang", "fr")
        assert "\ncommandes\u00a0:\n" in out
        out, _err, _code = run("doctor", "--help", "--lang", "zh")
        assert "\n选项：\n" in out
        # argparse's own colon where the language writes one straight on
        english, _err, _code = run("doctor", "--help")
        assert "\noptions:\n" in english
        out, _err, _code = run("doctor", "--help", "--lang", "de")
        assert out.count(":\n") == english.count(":\n")

    def test_without_its_own_words_a_language_reads_english(self):
        CLI["sw"] = {}
        try:
            out, _err, _code = run("--lang", "sw", "--help")
            assert "commands:" in out
        finally:
            del CLI["sw"]


class TestCost:
    def test_building_a_parser_reads_no_words(self, monkeypatch):
        """A run that prints no help resolves no language and loads no
        locale file for the command line: the parsers hold keys, read
        when a page is printed."""
        import linecast._i18n as i18n
        from linecast import _parsers
        from linecast.link import link_parser
        monkeypatch.setattr(i18n, "_locales", {})
        asked = []
        monkeypatch.setattr(_runtime, "resolve_lang",
                            lambda *a, **k: asked.append(a) or ("en", "default"))
        for name in ("weather", "sunshine", "moon", "sky", "tides", "radar", "maps",
                     "doctor"):
            getattr(_parsers, f"{name}_parser")()
        link_parser()
        assert i18n._locales == {}
        assert asked == []

    def test_a_help_built_from_choices_keeps_its_shape(self):
        """The choices on their own first line, then the sentence: the
        shape every language's text for such a help keeps."""
        from linecast.locales import en
        shaped = [key for key, text in en.CLI.items() if text.startswith("{choices}\n")]
        assert "wind_units_help" in shaped
        for code in _i18n_codes():
            table = CLI.get(code) or {}
            for key in shaped:
                if key in table:
                    assert table[key].startswith("{choices}\n"), (code, key)


def _i18n_codes():
    from linecast._i18n import LOCALE_CODES
    return LOCALE_CODES


class _Terminal(io.StringIO):
    def isatty(self):
        return True


class TestRightToLeft:
    LINE = "  --24h                 ساعت ۲۴ و 41.88"

    def test_on_a_terminal_the_runs_are_ordered_and_the_digits_kept(self, monkeypatch):
        from linecast.terminal.bidi import TERMINAL_EXPLICIT, TERMINAL_IMPLICIT, printed
        monkeypatch.delenv("LINECAST_BIDI", raising=False)
        out = printed(self.LINE, "fa", _Terminal())
        assert out.startswith(TERMINAL_EXPLICIT + "  --24h ")
        assert out.endswith(TERMINAL_IMPLICIT)
        assert "41.88" in out and "--24h" in out        # no Persian digits put in
        assert "ساعت" not in out                         # ordered and joined

    def test_a_pipe_gets_it_as_it_is(self):
        from linecast.terminal.bidi import printed
        assert printed(self.LINE, "fa", io.StringIO()) == self.LINE
        assert printed("usage: linecast", "fa", _Terminal()) == "usage: linecast"

    def test_a_terminal_that_orders_text_itself_is_not_asked_to_stop(self, monkeypatch):
        from linecast.terminal.bidi import TERMINAL_EXPLICIT, printed
        monkeypatch.setenv("LINECAST_BIDI", "terminal")
        out = printed(self.LINE, "fa", _Terminal())
        assert TERMINAL_EXPLICIT not in out
        assert "ساعت" in out                             # left in logical order, isolated

    def test_the_views_own_settings_are_kept(self):
        from linecast.terminal import bidi
        bidi.configure("fa", {})
        before = (bidi._ui_rtl, bidi._digits)
        bidi.printed(self.LINE, "en", _Terminal())
        assert (bidi._ui_rtl, bidi._digits) == before


def drawn(text, lang="fa", mode="linecast"):
    """*text* as printed() sends it to a terminal under LINECAST_BIDI=*mode*."""
    from linecast.terminal.bidi import printed
    return printed(text, lang, _Terminal(), {"LINECAST_BIDI": mode})


LRM = "\u200e"


class TestTypedInRightToLeft:
    """What a person types keeps the order it is typed in, inside
    right-to-left text: drawn so by linecast, and marked at each end for
    a terminal that orders the text itself."""

    def test_a_flag_keeps_its_dashes_on_the_left(self):
        text = "--prose را نمی\u200cتوان با --oneline به کار برد؛ chinese با --lang zh"
        out = drawn(text)
        assert "--prose" in out and "--oneline" in out
        assert "prose--" not in out and "oneline--" not in out
        assert "--lang zh" in out                   # a flag and its value, one run
        out = drawn(text, mode="terminal")
        assert f"{LRM}--prose{LRM}" in out and f"{LRM}--oneline{LRM}" in out
        # written onto the Arabic "and"
        assert "--height" in drawn("يحدد --width و--height حجم العرض", "ar")

    def test_a_quoted_command_reads_as_typed(self):
        out = drawn("برای انتخاب یکی از این\u200cها، 'linecast language <code>' را اجرا کنید:")
        assert "'linecast language <code>'" in out
        out = drawn("(به\u200cجای آن: alias sky='linecast sky')")
        assert "alias sky='linecast sky'" in out
        out = drawn("ב־'linecast hours --help'.", "he", "terminal")
        assert f"{LRM}'linecast hours --help'{LRM}" in out

    def test_a_comparison_keeps_its_order(self):
        text = "مقدار مورد انتظار: تعداد مثبتی از خانه\u200cها یا درصد (0 < % <= 100)"
        out = drawn(text)
        assert "(0 < % <= 100)" in out
        assert "=>" not in out
        assert f"{LRM}(0 < % <= 100){LRM}" in drawn(text, mode="terminal")

    def test_a_hyphenated_code_is_one_word(self):
        text = "زبان: zh-Hant یا fr-CA؛ تاریخ solar-hijri؛ گزینهٔ --no-shading و -h"
        out = drawn(text)
        for code in ("zh-Hant", "fr-CA", "solar-hijri", "--no-shading", "-h"):
            assert code in out
        out = drawn(text, mode="terminal")
        assert f"{LRM}zh-Hant" not in out and f"zh{LRM}" not in out   # a hyphen is not a flag
        assert f"{LRM}--no-shading{LRM}" in out and f"{LRM}-h{LRM}" in out

    def test_a_number_is_not_a_flag(self):
        out = drawn("یا 41.88,-87.63 و ۰-۹", mode="terminal")
        assert f"{LRM}41.88,-87.63{LRM}" in out
        assert f"{LRM}-87" not in out and f"{LRM}-۹" not in out

    def test_left_to_right_languages_are_left_alone(self):
        for mode in ("linecast", "terminal"):
            assert LRM not in drawn("--lang fa (فارسی), --prose", "en", mode)
            assert RLM not in drawn("latin (0-9) or native, for writing numbers (native, ۰-۹)",
                                    "en", mode)


RLM = "‏"


class TestPersianDigitsAfterLatin:
    """Persian digits are European numbers to the algorithm, which a
    Latin word before them would take into its own left-to-right run
    (W7); a right-to-left mark keeps them in the right-to-left text."""

    def test_a_digit_after_a_latin_word_stays_on_its_left(self):
        text = "latin (0-9) یا native، برای نوشتن عددها (پیش‌فرض فارسی: native، ۰ تا ۹)"
        out = drawn(text)
        assert "۰ ،native" in out and "native، ۰" not in out
        assert "latin (0-9)" in out                          # typed digits untouched
        assert f"native، {RLM}۰ تا ۹" in drawn(text, mode="terminal")

    def test_a_range_takes_one_mark_and_stays_one_number(self):
        for text, lang in (("(native، ۰-۹، هو الافتراضي في الفارسية)", "ar"),
                           ("(native, ۰-۹, הוא ברירת המחדל בפרסית)", "he")):
            assert "۰-۹ ," in drawn(text, lang).replace("،", ",")
            marked = drawn(text, lang, "terminal")
            assert f"{RLM}۰-۹" in marked and marked.count(RLM) == 1

    def test_digits_after_right_to_left_text_are_left_alone(self):
        for text in ("در فارسی، ۰ تا ۹", "یا 41.88,-87.63 و ۰-۹", "--24h  ساعت ۲۴"):
            assert RLM not in drawn(text, mode="terminal")
