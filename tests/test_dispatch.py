"""argv[0] dispatch: a binary named for a command runs that command.

A distro package ships the short commands as symlinks to the linecast
binary and leaves out any name another package already owns, so the
dispatcher must honour the name it was invoked by before it reads a
single argument.
"""

import importlib
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from unittest import mock

from linecast import __main__ as cli


class Argv0DispatchTests(unittest.TestCase):
    def _dispatch(self, argv0, *args):
        """Run cli.main() with a stubbed import; report what it ran."""
        ran = {}

        def fake_import(name):
            ran["module"] = name
            return mock.Mock(main=lambda: ran.setdefault("argv", list(sys.argv)))

        old_argv = sys.argv
        try:
            sys.argv = [argv0, *args]
            with mock.patch("importlib.import_module", side_effect=fake_import):
                cli.main()
        finally:
            sys.argv = old_argv
        return ran

    def test_symlink_name_runs_the_command(self):
        ran = self._dispatch("/usr/bin/tides", "--print")
        self.assertEqual(ran["module"], "linecast.tides.view")
        self.assertEqual(ran["argv"], ["linecast tides", "--print"])

    def test_symlink_name_with_no_arguments(self):
        ran = self._dispatch("/usr/local/bin/weather")
        self.assertEqual(ran["module"], "linecast.weather.view")
        self.assertEqual(ran["argv"], ["linecast weather"])

    def test_windows_copy_with_exe_suffix(self):
        # os.path splits the directories per-platform; the case and the
        # extension are what the dispatcher itself must absorb.
        ran = self._dispatch("Sunshine.EXE", "--json")
        self.assertEqual(ran["module"], "linecast.sunshine.view")
        self.assertEqual(ran["argv"], ["linecast sunshine", "--json"])

    def test_flags_pass_through_untouched(self):
        # `weather --help` is the weather command's help, not the
        # dispatcher's: the name decides before the arguments do.
        ran = self._dispatch("/usr/bin/weather", "--help")
        self.assertEqual(ran["module"], "linecast.weather.view")
        self.assertEqual(ran["argv"], ["linecast weather", "--help"])

    def test_subcommand_still_dispatches(self):
        ran = self._dispatch("/usr/bin/linecast", "moon", "--oneline")
        self.assertEqual(ran["module"], "linecast.moon.view")
        self.assertEqual(ran["argv"], ["linecast moon", "--oneline"])

    def test_clock_dispatches_and_is_listed_in_help(self):
        ran = self._dispatch("/usr/bin/linecast", "clock", "12")
        self.assertEqual(ran["module"], "linecast.settings.clock")
        self.assertEqual(ran["argv"], ["linecast clock", "12"])
        self.assertIn("linecast clock", self._help_output("/usr/bin/linecast"))

    def test_every_standalone_name_is_a_command(self):
        for name in cli.STANDALONE:
            with self.subTest(name=name):
                ran = self._dispatch(f"/usr/bin/{name}")
                self.assertEqual(ran["module"], cli.COMMANDS[name])

    def _help_output(self, argv0):
        old_argv = sys.argv
        out = StringIO()
        try:
            sys.argv = [argv0]
            with redirect_stdout(out), redirect_stderr(StringIO()):
                with self.assertRaises(SystemExit) as exc:
                    cli.main()
        finally:
            sys.argv = old_argv
        self.assertEqual(exc.exception.code, 0)
        return out.getvalue()

    def _unwrapped_help(self, argv0):
        # argparse wraps the page to the terminal; a sentence is compared
        # on one line
        return " ".join(self._help_output(argv0).split())

    def _expect_help(self, argv0):
        self.assertIn("linecast weather", self._help_output(argv0))

    def test_plain_linecast_is_not_dispatched(self):
        self._expect_help("/usr/bin/linecast")

    def test_utility_names_are_not_dispatched(self):
        # location, units and doctor have no standalone spelling; a
        # binary named for one behaves as plain linecast.
        self._expect_help("/usr/bin/doctor")

    def test_python_m_linecast_is_not_dispatched(self):
        self._expect_help("/somewhere/linecast/__main__.py")

    def test_a_misspelled_command_is_offered_the_nearest(self):
        for typed, said in (("wether", "Did you mean 'linecast weather'?"), ("xyz", None)):
            err = StringIO()
            with mock.patch.object(sys, "argv", ["linecast", typed]), redirect_stderr(err), \
                    self.assertRaises(SystemExit) as exit_:
                cli.main()
            self.assertEqual(exit_.exception.code, 1)
            self.assertEqual(said in err.getvalue() if said else "Did you mean" in err.getvalue(),
                             bool(said))

    def test_help_names_every_command(self):
        out = self._help_output("/usr/bin/linecast")
        for name in (*cli.COMMANDS, "completion"):
            with self.subTest(name=name):
                self.assertIn(f"  linecast {name} ", out)

    def test_help_names_every_language(self):
        from linecast._i18n import LANGUAGE_CODES
        out = self._help_output("/usr/bin/linecast")
        for code in LANGUAGE_CODES:
            with self.subTest(code=code):
                self.assertRegex(out, rf"\b{code}\b")

    def test_help_names_every_calendar(self):
        from linecast._config import SETTING
        out = self._help_output("/usr/bin/linecast")
        for name in SETTING["calendar"].choices:
            with self.subTest(name=name):
                self.assertRegex(out, rf"\b{name}\b")

    def test_each_setting_command_takes_its_settings_choices(self):
        # A command lists its choices with its own words for each, so the
        # list is written out there; it must be the setting's, which the
        # flag and the completions offer too
        from linecast._config import SETTINGS
        for setting in SETTINGS:
            if setting.name in ("location", "language"):
                continue   # a place, and any language code: no list to keep
            with self.subTest(setting=setting.name):
                module = importlib.import_module(f"linecast.settings.{setting.name}")
                with mock.patch.object(module, "run") as run:
                    module.main()
                commands = run.call_args.args[3]
                taken = [name for name, _help in commands]
                self.assertEqual(sorted(taken), sorted(("show", *setting.choices, "auto")))
                self.assertEqual(len(taken), len(set(taken)))

    def test_every_commands_main_ends_a_user_error_as_an_exit(self):
        # Below the mains a failure the user must act on is a
        # _log.UserError; each command's main turns it into its message
        # on stderr and status 1, as sys.exit(message) would
        for name, module_name in cli.COMMANDS.items():
            with self.subTest(command=name):
                main = importlib.import_module(module_name).main
                self.assertTrue(hasattr(main, "__wrapped__"),
                                f"{module_name}.main is not @exits_on_user_error")
        from linecast._log import UserError, exits_on_user_error

        def broken():
            raise UserError("No locations matching \"Nowhereville Q\".")
        with self.assertRaises(SystemExit) as exit_:
            exits_on_user_error(broken)()
        self.assertEqual(exit_.exception.code, 'No locations matching "Nowhereville Q".')

    def test_a_place_no_geocoder_knows_ends_the_run_with_its_line(self):
        from linecast.moon import view
        argv = ["linecast moon", "--print", "--location", "Nowhereville Q"]
        with mock.patch("linecast._geocode.geocode_first", return_value=None), \
                mock.patch.object(sys, "argv", argv), \
                self.assertRaises(SystemExit) as exit_:
            view.main()
        self.assertEqual(exit_.exception.code, 'No locations matching "Nowhereville Q".')

    def test_help_shares_the_commands_own_blurbs(self):
        # `linecast --help` and `linecast weather --help` open with the
        # same line, so the two pages cannot drift
        # (the description is the CLI table's key, read as it prints)
        from linecast._parsers import weather_parser, maps_parser
        from linecast.cli_i18n import cs
        for parser in (weather_parser(), maps_parser()):
            with self.subTest(prog=parser.prog):
                self.assertIn(cs(parser.description, "en"),
                              self._unwrapped_help("/usr/bin/linecast"))

    def test_oneline_is_offered_only_by_the_views_that_have_a_line(self):
        from linecast import _parsers
        for name in ("weather", "sunshine", "moon", "sky", "tides", "radar", "maps"):
            help_page = getattr(_parsers, f"{name}_parser")().format_help()
            with self.subTest(view=name):
                self.assertEqual("--oneline" in help_page, name not in ("radar", "maps"))

    def test_an_alias_works_but_the_help_offers_one_name(self):
        """--emoji is --icons emoji, and --month-temperature is --month:
        both still taken, neither printed beside the name it repeats."""
        from linecast import _parsers
        for name in ("weather", "sunshine", "moon", "sky", "tides", "radar", "maps"):
            parser = getattr(_parsers, f"{name}_parser")()
            with self.subTest(view=name):
                self.assertNotIn("--emoji", parser.format_help())
                self.assertTrue(parser.parse_args(["--emoji"]).emoji)
        weather = _parsers.weather_parser()
        self.assertNotIn("--month-temperature", weather.format_help())
        self.assertIn("--month-departure", weather.format_help())
        self.assertEqual(weather.parse_args(["--month-temperature"]).month, "temperature")
        with redirect_stderr(StringIO()), self.assertRaises(SystemExit):
            weather.parse_args(["--month-temperature", "--year"])

    def test_radar_help_tells_layer_layers_and_theme_apart(self):
        """--layer is the picture, --layers what is added to it, and
        --theme the color scale of the rain, not the terminal's theme."""
        import re
        from linecast import _parsers
        page = re.sub(r"\s+", " ", _parsers.radar_parser().format_help())
        self.assertIn("--layer LAYER radar or satellite What the map shows", page)
        self.assertIn("--layers LAYERS temp, wind, or temp,wind Added to it", page)
        self.assertIn("The color scale rain and snow are drawn in", page)

    def test_tides_help_says_a_bare_search_is_nearby(self):
        import re
        from linecast import _parsers
        page = re.sub(r"\s+", " ", _parsers.tides_parser().format_help())
        self.assertIn("with no query, the same as --nearby", page)

    def test_english_spells_it_color(self):
        """The English text had both spellings; color is the one most of
        it used, and the flags' own (--classic-colors)."""
        from linecast import _parsers
        from linecast.locales import en
        pages = [getattr(_parsers, f"{name}_parser")().format_help()
                 for name in ("weather", "sunshine", "moon", "sky", "tides", "radar", "maps")]
        tables = [value for value in vars(en).values() if isinstance(value, (dict, list, str))]
        doctor = importlib.import_module("linecast.doctor")
        report = doctor.render(doctor.collect(offline=True))
        for text in (*pages, repr(tables), report):
            self.assertNotRegex(text, r"(?i)colour")

    def test_zoom_is_degrees_above_zero(self):
        # the views divide by it: 0 was a ZeroDivisionError, nan a ValueError
        from linecast._parsers import maps_parser, radar_parser
        for parser in (maps_parser(), radar_parser()):
            self.assertEqual(parser.parse_args(["--zoom", "0.5"]).zoom, 0.5)
            for bad in ("0", "-1", "nan", "inf", "abc"):
                with self.subTest(prog=parser.prog, zoom=bad), \
                     redirect_stderr(StringIO()), self.assertRaises(SystemExit):
                    parser.parse_args(["--zoom", bad])

    def test_help_ends_with_the_moon_tonight(self):
        # The one thing the help page can say about the sky without a
        # place or a network: the phase, from the clock alone.
        out = self._help_output("/usr/bin/linecast")
        self.assertRegex(out.rstrip().splitlines()[-1], r"^\S+ \w[\w ]+, \d+% lit$")

    def test_help_survives_the_moon_going_wrong(self):
        with mock.patch("linecast.moon.phase.moon_phase", side_effect=RuntimeError("no sky")):
            out = self._unwrapped_help("/usr/bin/linecast")
        self.assertTrue(out.endswith("Run any command with --help for options."))


if __name__ == "__main__":
    unittest.main()


class ScriptModeStdlibShadowTests(unittest.TestCase):
    def test_a_reader_that_closes_early_is_not_an_error(self):
        """`linecast ... | head` ends with EPIPE on stdout; the run exits
        quietly, with nothing on stderr, and not a second time from the
        interpreter flushing the same broken pipe on its way out."""
        import os
        import subprocess
        import sys
        from pathlib import Path

        src = Path(__file__).resolve().parent.parent / "src"
        read_end, write_end = os.pipe()
        os.close(read_end)   # the reader is gone before a byte is written
        try:
            result = subprocess.run(
                [sys.executable, "-m", "linecast", "--help"],
                stdin=subprocess.DEVNULL, stdout=write_end, stderr=subprocess.PIPE,
                text=True, env=dict(os.environ, PYTHONPATH=str(src)), timeout=60,
            )
        finally:
            os.close(write_end)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")

    def test_ctrl_c_before_the_view_starts_is_not_a_traceback(self):
        """Ctrl-C while a view is still fetching, or during --print,
        exits 130 with nothing on stderr, whichever view it is."""
        def interrupted(name):
            return mock.Mock(main=mock.Mock(side_effect=KeyboardInterrupt))

        stderr = StringIO()
        old_argv = sys.argv
        try:
            sys.argv = ["linecast", "moon", "--print"]
            with mock.patch("importlib.import_module", side_effect=interrupted), \
                 redirect_stderr(stderr), self.assertRaises(SystemExit) as exit_:
                cli.main()
        finally:
            sys.argv = old_argv
        self.assertEqual(exit_.exception.code, 130)
        self.assertEqual(stderr.getvalue(), "")

    def test_running_a_command_file_directly_keeps_the_stdlib_calendar(self):
        """python src/linecast/__main__.py must not shadow stdlib modules.

        Running a file inside the package as a script puts the package
        directory itself first on sys.path, so a module named after a
        standard library one (the calendar command was briefly
        calendar.py) breaks every `import calendar` in the package.
        """
        import subprocess
        import sys
        from pathlib import Path

        package = Path(__file__).resolve().parent.parent / "src" / "linecast"
        code = (
            "import sys; sys.path.insert(0, r'%s'); "
            "import calendar; calendar.isleap(2026)" % package
        )
        result = subprocess.run(
            [sys.executable, "-c", code], capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
