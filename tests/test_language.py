import glob
import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from linecast import _config
from linecast.settings import language
from linecast._i18n import LANGUAGE_CODES, VARIANTS
from linecast._runtime import RuntimeConfig, resolve_lang
from linecast._parsers import weather_parser


class ConfigDirMixin(unittest.TestCase):
    def setUp(self):
        self._tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmpdir.cleanup)
        patcher = patch.dict(os.environ, {
            "LINECAST_CONFIG_DIR": self._tmpdir.name,
            "LINECAST_CACHE_DIR": self._tmpdir.name,
            "LINECAST_LANG": "",
        })
        patcher.start()
        self.addCleanup(patcher.stop)


class LanguageCommandTests(ConfigDirMixin):
    def test_set_saves_and_show_reports_it(self):
        with redirect_stdout(io.StringIO()):
            language._cmd_set("fr")
        self.assertEqual(_config.saved("language"), "fr")

        out = io.StringIO()
        with redirect_stdout(out):
            language._cmd_show()
        # The tag is in French now that French has the words
        self.assertIn("fr  Français  [", out.getvalue())

    def test_show_names_the_locale_that_decided(self):
        out = io.StringIO()
        with patch.dict(os.environ, {"LANG": "ja_JP.UTF-8"}), redirect_stdout(out):
            language._cmd_show()
        self.assertIn("ja  日本語  [auto: LANG=ja_JP.UTF-8]", out.getvalue())
        self.assertIn("linecast language <code>", out.getvalue())

    def test_auto_reports_what_the_terminal_gives(self):
        with redirect_stdout(io.StringIO()):
            language._cmd_set("fr")
        out = io.StringIO()
        with patch.dict(os.environ, {"LANG": "de_DE.UTF-8"}), redirect_stdout(out):
            language._cmd_auto()
        self.assertIsNone(_config.saved("language"))
        self.assertIn("auto (de Deutsch,", out.getvalue())

        out = io.StringIO()
        with redirect_stdout(out):
            language._cmd_auto()
        self.assertIn("auto (English)", out.getvalue())

    def test_show_lists_every_language_by_default(self):
        out = io.StringIO()
        with redirect_stdout(out):
            language._cmd_show()
        text = out.getvalue()
        self.assertIn("en  English  [default]", text)
        for code in LANGUAGE_CODES:
            self.assertIn(f" {code} ", text)

    def test_every_language_is_listed_under_its_own_name(self):
        from linecast._i18n import LOCALE_CODES, own_name
        names = {code: own_name(code) for code in LOCALE_CODES}
        self.assertTrue(all(names.values()), names)
        self.assertEqual(len(set(names.values())), len(names))
        self.assertEqual((names["ja"], names["fr-CA"], names["fa"]),
                         ("日本語", "Français canadien", "فارسی"))
        self.assertIsNone(own_name("hi"))

    def test_the_list_lines_its_codes_up_by_cells(self):
        # 日本語 is six cells in three characters; the codes in its column
        # still start where ja does, wherever the column breaks
        from linecast.terminal.textwidth import visible_len
        rows = language._grid(LANGUAGE_CODES, 78)
        self.assertTrue(all(visible_len(row) <= 78 for row in rows))
        top = LANGUAGE_CODES.index("ja") // len(rows) * len(rows)
        mate = next(c for c in LANGUAGE_CODES[top:top + len(rows)] if c != "ja")
        ja = next(row for row in rows if " ja " in row)
        other = next(row for row in rows if f" {mate} " in row)
        self.assertEqual(visible_len(ja[:ja.index(" ja ")]),
                         visible_len(other[:other.index(f" {mate} ")]))
        # and every column's codes, down the column, whatever is beside
        # them (a right-to-left name, zh-Hant's long code)
        columns = {}
        for i, code in enumerate(LANGUAGE_CODES):
            row = rows[i % len(rows)]
            columns.setdefault(i // len(rows), set()).add(
                visible_len(row[:row.index(f" {code} ")]))
        self.assertTrue(all(len(starts) == 1 for starts in columns.values()), columns)

    def test_auto_clears_the_saved_language(self):
        with redirect_stdout(io.StringIO()):
            language._cmd_set("de")
            language._cmd_auto()
        self.assertIsNone(_config.saved("language"))

    def test_an_unlisted_code_is_kept_and_described(self):
        # India's alerts come in the state language; the code reaches
        # them while the rest of the app stays in English.
        out = io.StringIO()
        with redirect_stdout(out):
            language._cmd_set("hi")
        self.assertEqual(_config.saved("language"), "hi")
        self.assertIn("English", out.getvalue())

    def test_saved_language_ignores_junk_values(self):
        _config.write_config({"language": "french"})
        self.assertIsNone(_config.saved("language"))
        _config.write_config({"language": 12})
        self.assertIsNone(_config.saved("language"))

    def test_main_rejects_a_word_that_is_not_a_code(self):
        with patch("sys.argv", ["linecast language", "french"]), \
                redirect_stdout(io.StringIO()), \
                patch("sys.stderr", io.StringIO()) as err:
            with self.assertRaises(SystemExit) as cm:
                language.main()
        self.assertEqual(cm.exception.code, 2)
        self.assertIn("is not a language code", err.getvalue())


class ResolveLangTests(ConfigDirMixin):
    def test_swahili_locales_and_saved_language_reach_the_runtime(self):
        for locale in ("sw_TZ.UTF-8", "sw_KE.UTF-8", "sw_UG.UTF-8"):
            self.assertEqual(resolve_lang(None, {"LANG": locale}), ("sw", "LANG"))
        out = io.StringIO()
        with redirect_stdout(out):
            language._cmd_set("sw")
            language._cmd_show()
        self.assertIn("sw  Kiswahili  [", out.getvalue())
        args = weather_parser().parse_args(["--print"])
        self.assertEqual(RuntimeConfig.from_sources(args, environ={}).lang, "sw")

    def test_default_is_english(self):
        self.assertEqual(resolve_lang(None, {}), ("en", "default"))

    def test_config_beats_the_default(self):
        _config.write_config({"language": "fr"})
        self.assertEqual(resolve_lang(None, {}), ("fr", "config"))

    def test_env_beats_config(self):
        _config.write_config({"language": "fr"})
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "de"}),
                         ("de", "LINECAST_LANG"))

    def test_flag_beats_env(self):
        args = weather_parser().parse_args(["--print", "--lang", "ja"])
        self.assertEqual(resolve_lang(args, {"LINECAST_LANG": "de"}), ("ja", "flag"))

    def test_a_locale_names_its_language_in_the_first_two_letters(self):
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "fr-FR"}),
                         ("fr", "LINECAST_LANG"))
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "EN_us"}),
                         ("en", "LINECAST_LANG"))

    def test_bokmal_and_nynorsk_locales_are_norwegian(self):
        # glibc has no no_NO: a Norwegian machine says nb_NO or nn_NO.
        self.assertEqual(resolve_lang(None, {"LANG": "nb_NO.UTF-8"}), ("no", "LANG"))
        self.assertEqual(resolve_lang(None, {"LANG": "nn_NO.UTF-8"}), ("no", "LANG"))
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "nb"}),
                         ("no", "LINECAST_LANG"))
        _config.write_config({"language": "nb"})
        self.assertEqual(resolve_lang(None, {}), ("no", "config"))

    def test_a_code_is_two_ascii_letters(self):
        from linecast._i18n import is_language_code
        self.assertTrue(is_language_code("eo"))
        for value in ("ĝĝ", "e", "eng", "csb_PL", "e1", 7, None):
            self.assertFalse(is_language_code(value), repr(value))

    def test_a_code_may_carry_a_script_or_be_a_locale_s_name(self):
        from linecast._i18n import is_language_code
        for value in ("zh-Hant", "zh-hant", "zh-TW", "zh-tw", "zh-HK", "zh-MO",
                      "fr-CA", "pt_PT", "es-AR", "zh-Hant-TW", "zh_Hant", "zh_Hant_TW",
                      "es-419", "es_419", "fil", "fil_PH", "fil-PH"):
            self.assertTrue(is_language_code(value), value)
        self.assertFalse(is_language_code("fr-CAN"))
        self.assertFalse(is_language_code("fr-"))

    def test_a_region_names_its_variant_and_any_other_the_base(self):
        # Portugal, Spain, and Canada have their own words; every other
        # region of the language reads the base.
        for value, code in (("pt_PT.UTF-8", "pt-PT"), ("pt-pt", "pt-PT"), ("PT_pt", "pt-PT"),
                            ("pt_BR.UTF-8", "pt"), ("pt-BR", "pt"), ("pt", "pt"),
                            ("es_ES", "es-ES"), ("es_MX.UTF-8", "es"), ("es-419", "es"),
                            ("es_AR", "es"), ("fr_CA.UTF-8", "fr-CA"), ("fr-ca", "fr-CA"),
                            ("fr_FR.UTF-8", "fr"), ("fr_BE", "fr"), ("fr_CH", "fr"),
                            ("de_AT", "de"), ("en_GB.UTF-8", "en")):
            self.assertEqual(resolve_lang(None, {"LANG": value}), (code, "LANG"), value)
        for code in VARIANTS:
            self.assertEqual(resolve_lang(None, {"LINECAST_LANG": code}), (code, "LINECAST_LANG"))
            self.assertEqual(resolve_lang(None, {"LINECAST_LANG": code.lower()}),
                             (code, "LINECAST_LANG"))

    def test_every_catalan_locale_reads_catalan(self):
        # Spain, Andorra, France and Sardinia's Alghero, and the Valencian
        # modifier, all read the one Catalan file
        for value in ("ca_ES.UTF-8", "ca_AD.UTF-8", "ca_FR.UTF-8", "ca_IT.UTF-8",
                      "ca_ES@valencia", "ca"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("ca", "LANG"), value)
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "ca-ES"}), ("ca", "LINECAST_LANG"))

    def test_croatian_locales_read_croatian(self):
        # Croatia's and Bosnia and Herzegovina's Croatian locales read the
        # one Croatian file
        for value in ("hr_HR.UTF-8", "hr_BA.UTF-8", "hr"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("hr", "LANG"), value)
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "hr-HR"}), ("hr", "LINECAST_LANG"))

    def test_a_latvian_locale_reads_latvian(self):
        for value in ("lv_LV.UTF-8", "lv_LV", "lv"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("lv", "LANG"), value)
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "lv-LV"}), ("lv", "LINECAST_LANG"))

    def test_an_estonian_locale_reads_estonian(self):
        for value in ("et_EE.UTF-8", "et_EE", "et"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("et", "LANG"), value)
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "et-EE"}), ("et", "LINECAST_LANG"))

    def test_every_irish_locale_reads_irish(self):
        # Ireland's locale, and Northern Ireland's under the United
        # Kingdom, read the one Irish file, as the flag does
        for value in ("ga_IE.UTF-8", "ga_GB", "ga_GB.UTF-8", "ga"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("ga", "LANG"), value)
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "ga-IE"}), ("ga", "LINECAST_LANG"))
        self.assertEqual(resolve_lang(weather_parser().parse_args(["--lang", "ga"]),
                                      {"LANG": "en_IE.UTF-8"}),
                         ("ga", "flag"))

    def test_every_urdu_locale_reads_urdu(self):
        # Pakistan's and India's
        for value in ("ur_PK.UTF-8", "ur_IN", "ur_IN.UTF-8", "ur"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("ur", "LANG"), value)
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "ur-PK"}), ("ur", "LINECAST_LANG"))

    def test_an_ethiopian_locale_reads_amharic(self):
        # glibc's am_ET, and Amharic as LINECAST_LANG or a gettext list
        for value in ("am_ET.UTF-8", "am_ET", "am"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("am", "LANG"), value)
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "am-ET"}), ("am", "LINECAST_LANG"))
        self.assertEqual(resolve_lang(None, {"LANGUAGE": "am:en", "LANG": "de_DE.UTF-8"}),
                         ("am", "LANGUAGE"))

    def test_every_lithuanian_locale_reads_lithuanian(self):
        for value in ("lt_LT.UTF-8", "lt_LT", "lt"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("lt", "LANG"), value)
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "lt-LT"}), ("lt", "LINECAST_LANG"))

    def test_chinese_locales_name_their_script(self):
        # Taiwan, Hong Kong, and Macau write the traditional characters,
        # Hong Kong and Macau with their own words; the mainland and
        # Singapore the simplified.
        for value in ("zh_TW.UTF-8", "zh-Hant", "zh_Hant_TW", "ZH-tw"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("zh-Hant", "LANG"), value)
        for value in ("zh_HK", "zh_MO.UTF-8", "zh_Hant_HK", "zh-hk"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("zh-HK", "LANG"), value)
        for value in ("zh_CN.UTF-8", "zh_SG", "zh-Hans", "zh"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("zh", "LANG"), value)
        self.assertEqual(resolve_lang(None, {"LANGUAGE": "zh_HK:en_US"}), ("zh-HK", "LANGUAGE"))

    def test_filipino_by_any_of_its_codes_reads_tl(self):
        # glibc names Filipino fil_PH and older systems tl_PH; CLDR's code
        # is fil and ISO 639-1's tl.  All of them are the one language, tl.
        for value in ("fil_PH.UTF-8", "fil_PH", "fil", "tl_PH.UTF-8", "tl"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("tl", "LANG"), value)
        for value in ("fil", "FIL", "fil-PH", "tl", "tl-PH"):
            self.assertEqual(resolve_lang(None, {"LINECAST_LANG": value}),
                             ("tl", "LINECAST_LANG"), value)
        args = weather_parser().parse_args(["--print", "--lang", "fil"])
        self.assertEqual(resolve_lang(args, {}), ("tl", "flag"))
        self.assertEqual(resolve_lang(None, {"LANGUAGE": "fil_PH:en", "LANG": "de_DE.UTF-8"}),
                         ("tl", "LANGUAGE"))

    def test_setting_traditional_chinese_by_any_of_its_names(self):
        for value in ("zh-hant", "zh-tw"):
            with redirect_stdout(io.StringIO()):
                language._cmd_set(value)
            self.assertEqual(_config.saved("language"), "zh-Hant", value)
        for value in ("zh-hk", "zh-mo", "zh_Hant_HK"):
            with redirect_stdout(io.StringIO()):
                language._cmd_set(value)
            self.assertEqual(_config.saved("language"), "zh-HK", value)
        with redirect_stdout(io.StringIO()):
            language._cmd_set("zh-tw")
        out = io.StringIO()
        with redirect_stdout(out):
            language._cmd_show()
        self.assertIn("zh-Hant  繁體中文  [", out.getvalue())

    def test_main_takes_every_spelling_lang_takes(self):
        # --lang zh_Hant and --lang es-419 work, so the setting should too.
        for value, code in (("zh_Hant", "zh-Hant"), ("es-419", "es"), ("es_419", "es")):
            with patch("sys.argv", ["linecast language", value]), \
                    redirect_stdout(io.StringIO()):
                language.main()
            self.assertEqual(_config.saved("language"), code, value)

    def test_setting_an_alias_saves_the_language_it_names(self):
        with redirect_stdout(io.StringIO()):
            language._cmd_set("nb")
        self.assertEqual(_config.read_config()["language"], "no")
        for value in ("fil", "fil_PH", "FIL-ph"):
            with patch("sys.argv", ["linecast language", value]), \
                    redirect_stdout(io.StringIO()):
                language.main()
            self.assertEqual(_config.read_config()["language"], "tl", value)

    def test_junk_env_value_falls_through(self):
        _config.write_config({"language": "fr"})
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "7"}), ("fr", "config"))

    def test_the_terminal_locale_decides_when_nothing_is_saved(self):
        self.assertEqual(resolve_lang(None, {"LANG": "de_DE.UTF-8"}), ("de", "LANG"))

    def test_config_beats_the_locale(self):
        _config.write_config({"language": "fr"})
        self.assertEqual(resolve_lang(None, {"LANG": "de_DE.UTF-8"}), ("fr", "config"))

    def test_linecast_lang_beats_the_locale(self):
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "ja", "LANG": "de_DE.UTF-8"}),
                         ("ja", "LINECAST_LANG"))

    def test_locale_variables_in_gettext_order(self):
        env = {"LANG": "de_DE.UTF-8", "LC_MESSAGES": "fr_FR.UTF-8",
               "LC_ALL": "sv_SE.UTF-8", "LANGUAGE": "ja:de"}
        self.assertEqual(resolve_lang(None, env), ("ja", "LANGUAGE"))
        del env["LANGUAGE"]
        self.assertEqual(resolve_lang(None, env), ("sv", "LC_ALL"))
        env["LC_ALL"] = ""
        self.assertEqual(resolve_lang(None, env), ("fr", "LC_MESSAGES"))
        del env["LC_MESSAGES"]
        self.assertEqual(resolve_lang(None, env), ("de", "LANG"))

    def test_a_language_list_skips_entries_that_name_none(self):
        self.assertEqual(resolve_lang(None, {"LANGUAGE": "C:csb_PL:pt_BR"}),
                         ("pt", "LANGUAGE"))

    def test_a_language_list_reads_down_to_a_language_linecast_speaks(self):
        # As gettext reads it: a Basque desktop that falls back to
        # Spanish gets Spanish, a Kazakh one Russian
        for value, code in (("eu:es:en", "es"), ("eu_ES.UTF-8:es_ES", "es-ES"),
                            ("ca:es:en", "ca"), ("bs:hr:en", "hr"),
                            ("ca:es:en", "ca"), ("et:fi:en", "et"),
                            ("ca:es:en", "ca"), ("ga_IE:en_IE", "ga"),
                            ("ca:es:en", "ca"), ("lt:ru:en", "lt"),
                            ("kk:ru", "ru"), ("en_GB:de", "en"), ("sk:cs", "sk")):
            with self.subTest(value=value):
                self.assertEqual(resolve_lang(None, {"LANGUAGE": value, "LANG": "de_DE.UTF-8"}),
                                 (code, "LANGUAGE"))
        # A language with no words here still beats English, for the
        # providers that publish in it
        self.assertEqual(resolve_lang(None, {"LANGUAGE": "hi:en"}), ("hi", "LANGUAGE"))
        self.assertEqual(resolve_lang(None, {"LANGUAGE": "hi"}), ("hi", "LANGUAGE"))

    def test_the_c_and_posix_locales_mean_english(self):
        for value in ("C", "POSIX", "C.UTF-8", "c.utf8", ""):
            with self.subTest(value=value):
                self.assertEqual(resolve_lang(None, {"LANG": value, "LC_ALL": value}),
                                 ("en", "default"))

    def test_the_first_locale_set_decides_even_when_it_names_no_language(self):
        # LC_ALL=C in a script on a German machine asks for plain output,
        # and gettext ignores LANGUAGE under C as well.
        for env in ({"LC_ALL": "C", "LANG": "de_DE.UTF-8"},
                    {"LC_ALL": "C.UTF-8", "LANGUAGE": "de:fr", "LANG": "de_DE.UTF-8"},
                    {"LC_MESSAGES": "POSIX", "LANG": "de_DE.UTF-8"},
                    {"LC_ALL": "csb_PL.UTF-8", "LANG": "de_DE.UTF-8"}):
            with self.subTest(env=env):
                self.assertEqual(resolve_lang(None, env), ("en", "default"))
        self.assertEqual(resolve_lang(None, {"LANGUAGE": "de", "LANG": "en_US.UTF-8"}),
                         ("de", "LANGUAGE"))

    def test_a_three_letter_code_is_not_trimmed_to_two(self):
        # Kashubian's csb_PL is not Czech, nor Tharu's the_NP Thai: a
        # three-letter code no alias names is no language linecast reads
        for value in ("csb_PL.UTF-8", "the_NP", "csb"):
            self.assertEqual(resolve_lang(None, {"LANG": value}), ("en", "default"), value)
        self.assertEqual(resolve_lang(None, {"LINECAST_LANG": "csb"}), ("en", "default"))
        # and fil, the alias, is Filipino, not Finnish
        self.assertEqual(resolve_lang(None, {"LANG": "fil_PH"}), ("tl", "LANG"))

    def test_an_english_locale_is_english_from_the_locale(self):
        self.assertEqual(resolve_lang(None, {"LANG": "en_GB.UTF-8"}), ("en", "LANG"))


class RuntimeLangTests(ConfigDirMixin):
    def test_config_language_reaches_the_runtime(self):
        _config.write_config({"language": "sv"})
        args = weather_parser().parse_args(["--print"])
        self.assertEqual(RuntimeConfig.from_sources(args, environ={}).lang, "sv")

    def test_flag_language_reaches_the_runtime(self):
        args = weather_parser().parse_args(["--print", "--lang", "ko"])
        self.assertEqual(RuntimeConfig.from_sources(args, environ={}).lang, "ko")


class LanguageListTests(unittest.TestCase):
    def test_every_locale_file_is_listed(self):
        # The list in _i18n is the one the command and the help page
        # show, so a language with strings must not be missing from it,
        # and a listed language must have its file.
        here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        found = {os.path.basename(path)[:-3].replace("_", "-")
                 for path in glob.glob(os.path.join(here, "src", "linecast", "locales", "*.py"))}
        found.discard("--init--")
        self.assertEqual(found, set(LANGUAGE_CODES) | set(VARIANTS))

if __name__ == "__main__":
    unittest.main()
