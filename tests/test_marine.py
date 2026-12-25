import unittest
from datetime import datetime
from unittest.mock import patch

from linecast.tides import marine
from linecast._runtime import TidesRuntime
from linecast.terminal.textwidth import visible_len


class CompassDirectionTests(unittest.TestCase):
    def test_cardinal_directions(self):
        self.assertEqual(marine._compass_direction(0), "N")
        self.assertEqual(marine._compass_direction(90), "E")
        self.assertEqual(marine._compass_direction(180), "S")
        self.assertEqual(marine._compass_direction(270), "W")
        self.assertEqual(marine._compass_direction(360), "N")

    def test_intercardinal_directions(self):
        self.assertEqual(marine._compass_direction(45), "NE")
        self.assertEqual(marine._compass_direction(135), "SE")
        self.assertEqual(marine._compass_direction(225), "SW")
        self.assertEqual(marine._compass_direction(315), "NW")

    def test_none_returns_empty(self):
        self.assertEqual(marine._compass_direction(None), "")

    def test_sixteen_points_in_the_language(self):
        self.assertEqual(marine._compass_direction(202.5), "SSW")
        self.assertEqual(marine._compass_direction(67.5, "de"), "ONO")
        self.assertEqual(marine._compass_direction(157.5, "nl"), "ZZO")
        self.assertEqual(marine._compass_direction(337.5, "fr"), "NNO")
        self.assertEqual(marine._compass_direction(22.5, "ja"), "北北東")
        self.assertEqual(marine._compass_direction(292.5, "ru"), "ЗСЗ")

    def test_eight_points_where_the_sixteen_are_not_joined(self):
        self.assertEqual(marine._compass_direction(200, "th"), "ใต้")
        self.assertEqual(marine._compass_direction(60, "sw"), "Kas-Mas")


class FetchMarineTests(unittest.TestCase):
    def test_fetch_marine_calls_fetch_json_cached(self):
        fake_data = {"hourly": {"time": ["2026-03-27T12:00"], "wave_height": [1.5]}}

        with patch.object(marine, "fetch_json_cached", return_value=fake_data) as mock_fetch:
            result = marine.fetch_marine(43.66, -70.25)

        self.assertEqual(result, fake_data)
        mock_fetch.assert_called_once()
        call_args = mock_fetch.call_args
        self.assertIn("marine-api.open-meteo.com", call_args.args[2])
        self.assertIn("wave_height", call_args.args[2])
        self.assertEqual(call_args.args[1], 3600)

    def test_fetch_marine_returns_none_on_failure(self):
        with patch.object(marine, "fetch_json_cached", return_value=None):
            result = marine.fetch_marine(43.66, -70.25)

        self.assertIsNone(result)


class ParseMarineCurrentTests(unittest.TestCase):
    def _make_data(self, times, **hourly_fields):
        return {"hourly": {"time": times, **hourly_fields}}

    def test_parses_current_conditions(self):
        data = self._make_data(
            ["2026-03-27T11:00", "2026-03-27T12:00", "2026-03-27T13:00"],
            wave_height=[1.0, 1.5, 2.0],
            wave_period=[7, 8, 9],
            wave_direction=[180, 200, 220],
            swell_wave_height=[0.5, 0.8, 1.0],
            swell_wave_period=[10, 12, 14],
            swell_wave_direction=[250, 260, 270],
        )
        target = datetime(2026, 3, 27, 12, 15)
        result = marine.parse_marine_current(data, target)

        self.assertIsNotNone(result)
        self.assertEqual(result["wave_height"], 1.5)
        self.assertEqual(result["wave_period"], 8)
        self.assertEqual(result["wave_direction"], 200)
        self.assertEqual(result["swell_height"], 0.8)
        self.assertEqual(result["swell_period"], 12)
        self.assertEqual(result["swell_direction"], 260)

    def test_picks_closest_hour(self):
        data = self._make_data(
            ["2026-03-27T11:00", "2026-03-27T12:00"],
            wave_height=[1.0, 2.0],
        )
        # 11:20 is closer to 11:00
        result = marine.parse_marine_current(data, datetime(2026, 3, 27, 11, 20))
        self.assertEqual(result["wave_height"], 1.0)

        # 11:40 is closer to 12:00
        result = marine.parse_marine_current(data, datetime(2026, 3, 27, 11, 40))
        self.assertEqual(result["wave_height"], 2.0)

    def test_an_old_copy_has_no_waves_for_now(self):
        data = self._make_data(["2026-03-27T22:00", "2026-03-27T23:00"], wave_height=[1.0, 2.0])
        late = marine.parse_marine_current(data, datetime(2026, 3, 28, 0, 30))
        self.assertEqual(late["wave_height"], 2.0)
        self.assertIsNone(marine.parse_marine_current(data, datetime(2026, 3, 30, 12, 0)))

    def test_returns_none_for_empty_data(self):
        self.assertIsNone(marine.parse_marine_current(None))
        self.assertIsNone(marine.parse_marine_current({}))
        self.assertIsNone(marine.parse_marine_current({"hourly": {}}))
        self.assertIsNone(marine.parse_marine_current({"hourly": {"time": []}}))

    def test_returns_none_when_all_values_none(self):
        data = self._make_data(
            ["2026-03-27T12:00"],
            wave_height=[None],
            swell_wave_height=[None],
        )
        result = marine.parse_marine_current(data, datetime(2026, 3, 27, 12, 0))
        self.assertIsNone(result)

    def test_handles_missing_swell_data(self):
        data = self._make_data(
            ["2026-03-27T12:00"],
            wave_height=[1.5],
            wave_period=[8],
            wave_direction=[180],
        )
        result = marine.parse_marine_current(data, datetime(2026, 3, 27, 12, 0))
        self.assertIsNotNone(result)
        self.assertEqual(result["wave_height"], 1.5)
        self.assertIsNone(result["swell_height"])


class FormatMarineLineTests(unittest.TestCase):
    def _runtime(self, metric=False, lang="en"):
        return TidesRuntime(live=False, icons="nerd", lang=lang, metric=metric, oneline=False)

    def test_format_waves_and_swell_metric(self):
        marine_info = {
            "wave_height": 1.5,
            "wave_period": 8,
            "wave_direction": 200,
            "swell_height": 0.8,
            "swell_period": 12,
            "swell_direction": 270,
        }
        line = marine.format_marine_line(marine_info, self._runtime(metric=True))
        self.assertIn("Waves", line)
        self.assertIn("1.5m", line)
        self.assertIn("8s", line)
        self.assertIn("SSW", line)
        self.assertIn("Swell", line)
        self.assertIn("0.8m", line)
        self.assertIn("12s", line)
        self.assertIn("W", line)

    def test_heights_take_the_languages_decimal_mark(self):
        marine_info = {"wave_height": 1.5, "wave_period": 8, "wave_direction": 200,
                       "swell_height": None, "swell_period": None, "swell_direction": None}
        line = marine.format_marine_line(marine_info, self._runtime(metric=True, lang="cs"))
        self.assertIn("1,5m", line)

    def test_format_waves_imperial(self):
        marine_info = {
            "wave_height": 1.0,
            "wave_period": 7,
            "wave_direction": 90,
            "swell_height": None,
            "swell_period": None,
            "swell_direction": None,
        }
        line = marine.format_marine_line(marine_info, self._runtime(metric=False))
        self.assertIn("Waves", line)
        # 1.0m = 3.3ft
        self.assertIn("′", line)  # prime (foot symbol)
        self.assertNotIn("Swell", line)

    def test_format_returns_empty_for_none(self):
        self.assertEqual(marine.format_marine_line(None, self._runtime()), "")

    def test_format_respects_language(self):
        marine_info = {
            "wave_height": 1.5,
            "wave_period": 8,
            "wave_direction": 180,
            "swell_height": None,
            "swell_period": None,
            "swell_direction": None,
        }
        line = marine.format_marine_line(marine_info, self._runtime(lang="fr", metric=True))
        self.assertIn("Vagues", line)

        marine_info["wave_direction"] = 250
        line = marine.format_marine_line(marine_info, self._runtime(lang="fr", metric=True))
        self.assertIn("OSO", line)
        marine_info["wave_direction"] = 180

        line = marine.format_marine_line(marine_info, self._runtime(lang="ja", metric=True))
        self.assertIn("波", line)

    def test_zero_swell_height_omitted(self):
        marine_info = {
            "wave_height": 1.0,
            "wave_period": 7,
            "wave_direction": 90,
            "swell_height": 0,
            "swell_period": 10,
            "swell_direction": 270,
        }
        line = marine.format_marine_line(marine_info, self._runtime())
        self.assertNotIn("Swell", line)

    def test_a_narrow_line_leaves_out_the_swell(self):
        # Thai names the points in words: both parts come to 66 columns.
        marine_info = {
            "wave_height": 1.4, "wave_period": 10, "wave_direction": 45,
            "swell_height": 1.4, "swell_period": 9, "swell_direction": 45,
        }
        runtime = self._runtime(lang="th", metric=True)
        wide = marine.format_marine_line(marine_info, runtime, width=80)
        self.assertIn(" · ", wide)
        narrow = marine.format_marine_line(marine_info, runtime, width=60)
        self.assertLessEqual(visible_len(narrow), 60)
        self.assertEqual(narrow, wide.split(" · ")[0])
        self.assertLessEqual(visible_len(
            marine.format_marine_line(marine_info, runtime, width=20)), 20)


class FormatHeightTests(unittest.TestCase):
    def _runtime(self, metric=False):
        return TidesRuntime(live=False, icons="nerd", lang="en", metric=metric, oneline=False)

    def test_metric_height(self):
        self.assertEqual(marine._format_height(1.5, self._runtime(metric=True)), "1.5m")

    def test_imperial_height(self):
        result = marine._format_height(1.0, self._runtime(metric=False))
        self.assertIn("3.3", result)
        self.assertIn("′", result)


if __name__ == "__main__":
    unittest.main()


class WaterTemperatureTests(unittest.TestCase):
    """What the station's own sensor read rides in the marine data and
    leads the line (issue #169)."""

    def _runtime(self, metric=True, lang="en"):
        return TidesRuntime(live=False, icons="nerd", lang=lang, metric=metric, oneline=False)

    def test_it_is_read_beside_the_waves(self):
        data = {"hourly": {"time": ["2026-03-27T12:00"], "wave_height": [1.5]},
                "water_temperature": 7.4}
        result = marine.parse_marine_current(data, datetime(2026, 3, 27, 12, 0))
        self.assertEqual(result["wave_height"], 1.5)
        self.assertEqual(result["water_temperature"], 7.4)

    def test_it_stands_alone_where_the_model_has_no_waves(self):
        result = marine.parse_marine_current({"water_temperature": 7.4})
        self.assertEqual(result["water_temperature"], 7.4)
        self.assertIsNone(result["wave_height"])
        self.assertEqual(marine.format_marine_line(result, self._runtime()), "Water 7°C")

    def test_it_leads_the_line(self):
        info = {"wave_height": 1.5, "wave_period": 8, "wave_direction": 200,
                "water_temperature": 7.4}
        self.assertEqual(marine.format_marine_line(info, self._runtime()),
                         "Water 7°C · Waves 1.5m @ 8s SSW")

    def test_fahrenheit_with_imperial_units(self):
        line = marine.format_marine_line({"water_temperature": 7.4},
                                         self._runtime(metric=False))
        self.assertEqual(line, "Water 45°F")

    def test_the_word_is_the_languages(self):
        line = marine.format_marine_line({"water_temperature": 7.4},
                                         self._runtime(lang="fr"))
        self.assertEqual(line, "Eau 7°C")

    def test_waves_without_it_read_as_before(self):
        info = {"wave_height": 1.5, "wave_period": 8, "wave_direction": 200}
        self.assertEqual(marine.format_marine_line(info, self._runtime()),
                         "Waves 1.5m @ 8s SSW")
