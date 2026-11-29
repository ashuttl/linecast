"""The command line in the run's language: --lang wherever it is
given, read only when something is printed."""

import io
import sys
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

import pytest

from linecast import __main__ as cli
from linecast import _config, _runtime
from linecast.cli_i18n import CLI, flag_lang, take_lang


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
        assert "[flag]" in out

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

    def test_without_its_own_words_a_language_reads_english(self):
        out, _err, _code = run("--lang", "sw", "--help")
        assert "commands:" in out
