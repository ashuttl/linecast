import io
import unittest
from contextlib import redirect_stdout

from linecast import _config
from linecast.settings import calendar as calendar_cmd
from test_units import ConfigDirMixin


class CalendarCommandTests(ConfigDirMixin):
    def test_set_saves_and_show_reports_it(self):
        with redirect_stdout(io.StringIO()):
            calendar_cmd._cmd_set("hebrew")
        self.assertEqual(_config.saved("calendar"), "hebrew")

        out = io.StringIO()
        with redirect_stdout(out):
            calendar_cmd._cmd_show()
        self.assertIn("hebrew  [fixed]", out.getvalue())

    def test_the_auto_line_names_every_language_with_a_calendar(self):
        # it said nothing of Arabic's Islamic or Hebrew's Hebrew
        import re
        from linecast._i18n import LANGUAGES, setting
        from linecast.cli_i18n import cs
        # "islamic with fa, ar, or ur": a list runs to the next "with" or ";"
        pairs = re.findall(r"(\w+) with ((?:(?!, \w+ with)[^;])+)", cs("calendar_natural", "en"))
        said = {(cal, lang) for cal, langs in pairs
                for lang in re.findall(r"[\w-]+", langs.replace("--lang", "").replace(" or ", " ")
                                   .replace(",", " "))}
        native = {(setting(code, "calendar"), code.split("-")[0]) for code, _name in LANGUAGES
                  if setting(code, "calendar")}
        self.assertEqual(said, native)

    def test_icelandic_is_a_choice(self):
        out = io.StringIO()
        with redirect_stdout(out):
            calendar_cmd._cmd_set("icelandic")
        self.assertEqual(_config.saved("calendar"), "icelandic")
        self.assertIn("week of summer or winter", out.getvalue())

    def test_none_is_saved_as_a_choice_of_its_own(self):
        """'none' pins the calendar off; it is not the same as auto."""
        with redirect_stdout(io.StringIO()):
            calendar_cmd._cmd_set("none")
        self.assertEqual(_config.saved("calendar"), "none")

        out = io.StringIO()
        with redirect_stdout(out):
            calendar_cmd._cmd_show()
        self.assertIn("none  [fixed]", out.getvalue())

    def test_auto_clears_the_saved_calendar(self):
        with redirect_stdout(io.StringIO()):
            calendar_cmd._cmd_set("islamic")
            calendar_cmd._cmd_auto()
        self.assertIsNone(_config.saved("calendar"))

        out = io.StringIO()
        with redirect_stdout(out):
            calendar_cmd._cmd_show()
        self.assertTrue(out.getvalue().startswith("auto"))

    def test_auto_leaves_the_other_settings_alone(self):
        _config.write_config({"units": "metric", "calendar": "thai"})
        with redirect_stdout(io.StringIO()):
            calendar_cmd._cmd_auto()
        self.assertIsNone(_config.saved("calendar"))
        self.assertEqual(_config.saved("units"), "metric")

    def test_saved_calendar_ignores_junk_values(self):
        _config.write_config({"calendar": "mayan"})
        self.assertIsNone(_config.saved("calendar"))

    def test_every_choice_has_a_confirmation(self):
        """Each name is echoed back in its confirmation, and 'none' says
        the calendar is off."""
        for choice in _config.SETTING["calendar"].choices:
            out = io.StringIO()
            with redirect_stdout(out), self.subTest(choice=choice):
                calendar_cmd._cmd_set(choice)
                self.assertIn("turned off" if choice == "none" else choice,
                              out.getvalue())


if __name__ == "__main__":
    unittest.main()
