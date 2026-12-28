"""linecast doctor: the report, its JSON form, and what it never shows.

The provider probes are stubbed -- the suite has no network -- and the
cache and settings paths are the private ones tests/conftest.py set.
"""

import importlib
import io
import json
import os
import sys
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

import pytest
from conftest import readonly, unsearchable


def _doctor():
    return importlib.import_module("linecast.doctor")


def _english_report(monkeypatch, lang):
    """The report's labels in English under `lang`: these tests read the
    values and their sources, whatever the language calls the rows."""
    import linecast.cli_i18n as cli_i18n
    monkeypatch.setitem(cli_i18n.DOCTOR, lang, {})
    monkeypatch.setitem(cli_i18n.CLI, lang, {})


def _run(*args, monkeypatch):
    """(exit code, stdout, stderr) of `linecast doctor *args`."""
    cli = importlib.import_module("linecast.__main__")
    monkeypatch.setattr(sys, "argv", ["linecast", "doctor", *args])
    out, err = io.StringIO(), io.StringIO()
    code = 0
    with redirect_stdout(out), redirect_stderr(err):
        try:
            cli.main()
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue(), err.getvalue()


SECTIONS = ("linecast", "paths", "terminal", "preferences", "environment", "providers")


@pytest.fixture
def no_probes(monkeypatch):
    """Every probe answers without a socket: the Open-Meteo hosts are
    up, everything else has timed out.  Returns the (name, url) list."""
    doctor = _doctor()

    def probe(url, timeout=doctor.PROBE_TIMEOUT):
        if "open-meteo" in url:
            return True, "ok (HTTP 404)"
        return False, "timed out"
    monkeypatch.setattr(doctor, "probe", probe)
    return doctor.providers()


class TestOffline:
    def test_every_section_is_there_and_nothing_is_probed(self, monkeypatch):
        doctor = _doctor()
        monkeypatch.setattr(doctor, "probe", lambda *a, **k: pytest.fail("probed"))
        code, out, err = _run("--offline", monkeypatch=monkeypatch)
        assert (code, err) == (0, "")
        for section in SECTIONS:
            assert f"\n{section}\n" in "\n" + out
        assert "skipped (--offline)" in out
        from linecast import __version__
        assert f"  version   {__version__}" in out
        assert "  cache     " in out and "writable" in out
        assert "settings  " in out and "not created yet" in out

    def test_saved_settings_are_described(self, monkeypatch):
        from linecast import _config
        _config.write_config({"units": "metric",
                              "location": {"lat": 43.68, "lng": -70.37,
                                           "label": "Westbrook, Maine", "country": "US"}})
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "(exists; location, units)" in out
        assert "  units      metric (config)" in out
        assert "  location   (set) (config)" in out
        assert "Westbrook" not in out and "43.6800" not in out

    def test_dates_and_digits_name_their_source(self, monkeypatch):
        from linecast import _config
        _config.write_config({"digits": "latin", "dates": "gregorian",
                              "zzz": 1})
        monkeypatch.setenv("LINECAST_LANG", "fa")
        _english_report(monkeypatch, "fa")
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "(exists; dates, digits, zzz)" in out
        assert "  dates      gregorian (config)" in out
        assert "  digits     latin (config)" in out
        monkeypatch.setenv("LINECAST_DIGITS", "native")
        monkeypatch.setenv("LINECAST_DATES", "solar-hijri")
        _, out, _ = _run("--offline", "--json", monkeypatch=monkeypatch)
        prefs = json.loads(out)["preferences"]
        assert (prefs["dates"], prefs["dates_source"]) == (
            "solar-hijri", "LINECAST_DATES")
        assert (prefs["digits"], prefs["digits_source"]) == (
            "native", "LINECAST_DIGITS")

    def test_dates_and_digits_follow_the_language(self, monkeypatch):
        _, out, _ = _run("--offline", "--json", monkeypatch=monkeypatch)
        prefs = json.loads(out)["preferences"]
        assert (prefs["dates"], prefs["dates_source"]) == ("gregorian", "auto")
        assert (prefs["digits"], prefs["digits_source"]) == ("latin", "auto")

    def test_env_overrides_name_their_source(self, monkeypatch):
        monkeypatch.setenv("WEATHER_UNITS", "metric")
        monkeypatch.setenv("TIDES_UNITS", "imperial")
        monkeypatch.setenv("WEATHER_LOCATION", "1.5,2.5")
        monkeypatch.setenv("LINECAST_LANG", "fr")
        _english_report(monkeypatch, "fr")
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "  units      metric (WEATHER_UNITS); tides imperial (TIDES_UNITS)" in out
        assert "  location   (set) (WEATHER_LOCATION)" in out
        assert "  language   fr (LINECAST_LANG)" in out
        assert "  clock      24-hour (auto)" in out
        assert "  week       monday (auto)" in out
        assert "  WEATHER_LOCATION=(set)" in out
        assert "1.5,2.5" not in out

    def test_location_is_masked_in_text_and_json_reports(self, monkeypatch):
        private = "My Home, 43.6770,-70.3712"
        monkeypatch.setenv("WEATHER_LOCATION", private)
        _, text, _ = _run("--offline", monkeypatch=monkeypatch)
        _, as_json, _ = _run("--offline", "--json", monkeypatch=monkeypatch)
        for report in (text, as_json):
            assert private not in report
            assert "43.6770" not in report
            assert "WEATHER_LOCATION" in report


class TestSettingsKeys:
    """The settings line names the keys config.json holds, from the
    table every setting is declared in (_config.SETTINGS)."""

    @staticmethod
    def _valid(setting):
        if setting.name == "location":
            return {"lat": 43.68, "lng": -70.37, "label": "Westbrook", "country": "US"}
        return "fr" if setting.name == "language" else setting.choices[-1]

    def _keys(self, config, monkeypatch, which="settings_keys"):
        from linecast import _config
        _config.write_config(config)
        _, out, _ = _run("--offline", "--json", monkeypatch=monkeypatch)
        return json.loads(out)["paths"][which]

    def test_every_setting_saved_is_named_in_the_help_pages_order(self, monkeypatch):
        from linecast._config import SETTINGS
        config = {setting.name: self._valid(setting) for setting in reversed(SETTINGS)}
        config.update(tidecheck_key="k", aaa=1)
        assert self._keys(config, monkeypatch) == [
            *(setting.name for setting in SETTINGS), "aaa", "tidecheck_key"]

    def test_a_value_no_run_would_use_is_named_as_ignored(self, monkeypatch):
        # the reviewer's case: a bogus calendar was named as if in use,
        # a bogus units hidden; every setting is read the same way now
        from linecast._config import SETTINGS
        config = {setting.name: "bogus" for setting in SETTINGS}
        assert self._keys(config, monkeypatch) == []
        assert self._keys(config, monkeypatch, "settings_ignored") == [
            setting.name for setting in SETTINGS]
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "(exists; location (ignored), " in out
        assert ", calendar (ignored), " in out
        assert "  calendar   none (auto)" in out

    def test_the_ignored_come_after_the_keys_in_use(self, monkeypatch):
        from linecast import _config
        _config.write_config({"units": "metrik", "clock": "24", "tidecheck_key": "k"})
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "(exists; clock, tidecheck_key, units (ignored))" in out

    def test_every_setting_command_is_declared_in_the_table(self):
        # A new `linecast <setting>` that is not in _config.SETTINGS is
        # one doctor would not name, the help page would not list and
        # the completions would not offer
        from linecast._config import SETTING
        package = Path(_doctor().__file__).parent / "settings"
        commands = {path.stem for path in package.glob("*.py")
                    if not path.stem.startswith("_")}
        assert commands == set(SETTING)

    def test_every_key_read_or_saved_is_declared_in_the_table(self):
        # config.json is read through saved() and chosen() and written
        # through remember() and forget(); a key named anywhere else is
        # one a new setting reads behind the table's back
        import ast
        from linecast._config import SETTING
        not_settings = {"tidecheck_key"}   # set by hand; no command saves it
        src = Path(_doctor().__file__).parent
        found = {}
        for path in src.rglob("*.py"):
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                key = None
                if isinstance(node, ast.Call) and node.args:
                    func = node.func
                    name = getattr(func, "id", None) or getattr(func, "attr", None)
                    via_config = (name == "get" and isinstance(func, ast.Attribute)
                                  and isinstance(func.value, ast.Call)
                                  and getattr(func.value.func, "id", None) == "read_config")
                    if name in ("saved", "chosen", "remember", "forget") or via_config:
                        key = node.args[0]
                elif (isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name)
                      and node.value.id == "config"):
                    key = node.slice
                if isinstance(key, ast.Constant) and isinstance(key.value, str):
                    found.setdefault(key.value, path.relative_to(src).as_posix())
        assert "units" in found and "tidecheck_key" in found   # the scan sees them
        stray = {key: where for key, where in found.items()
                 if key not in SETTING and key not in not_settings}
        assert not stray, f"config keys not in _config.SETTINGS: {stray}"


class TestTerminalTheme:
    @pytest.mark.parametrize("name", ("tmux 3.5a", "tmux 3.7c", None, "foot(1.28.0)"))
    def test_incomplete_tmux_probe_explains_palette_support(self, monkeypatch, name):
        from linecast.terminal import term, theme

        doctor = _doctor()
        monkeypatch.setenv("TMUX", "/tmp/tmux-test/default,1,0")
        monkeypatch.setattr(doctor, "_is_tty", lambda stream: True)
        monkeypatch.setattr(theme, "theme_available", False)
        monkeypatch.setattr(theme, "theme_legacy_mode", False)
        monkeypatch.setattr(term, "terminal_name", None)

        def glyph_widths(lang="en"):
            # XTVERSION is answered during the width probe, after the
            # colour probe. The report must use this newly learned name.
            monkeypatch.setattr(term, "terminal_name", name)
            return "measured"

        monkeypatch.setattr(doctor, "_collect_glyph_widths", glyph_widths)
        report = doctor.collect(offline=True)
        value = report["terminal"]["theme"]
        assert "did not answer the probe" in value
        assert "terminal palette forwarding requires tmux 3.6 or newer" in value
        expected = name if name and name.startswith("tmux ") else "tmux"
        assert f"inside {expected};" in value
        assert value in doctor.render(report)

    @pytest.mark.parametrize("tty,available,legacy,tmux", (
        (False, False, False, True),
        (True, True, False, True),
        (True, False, True, True),
        (True, False, False, False),
    ))
    def test_tmux_hint_is_only_for_an_unanswered_probe(
            self, monkeypatch, tty, available, legacy, tmux):
        from linecast.terminal import theme

        doctor = _doctor()
        if tmux:
            monkeypatch.setenv("TMUX", "/tmp/tmux-test/default,1,0")
        monkeypatch.setattr(doctor, "_is_tty", lambda stream: tty)
        monkeypatch.setattr(theme, "theme_available", available)
        monkeypatch.setattr(theme, "theme_legacy_mode", legacy)
        assert "palette forwarding" not in doctor._collect_terminal()["theme"]


class TestSecrets:
    def test_a_key_is_shown_as_set(self, monkeypatch):
        monkeypatch.setenv("LINECAST_TIDECHECK_KEY", "abc123secret")
        monkeypatch.setenv("LINECAST_SOME_TOKEN", "tok-xyz")
        monkeypatch.setenv("https_proxy", "http://user:pw@proxy.example:3128/?x=1")
        code, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "  LINECAST_TIDECHECK_KEY=(set)" in out
        assert "  LINECAST_SOME_TOKEN=(set)" in out
        # Windows stores environment names in upper case; the report
        # prints the name as the environment holds it.
        shown = next(k for k in os.environ if k.lower() == "https_proxy")
        assert f"  {shown}=http://proxy.example:3128/?..." in out
        _, as_json, _ = _run("--offline", "--json", monkeypatch=monkeypatch)
        for text in (out, as_json):
            # the userinfo as it would leak, not the bare word "user":
            # the report prints paths, and a login name can contain it
            for leak in ("abc123secret", "tok-xyz", "user:pw@", "pw@", "x=1"):
                assert leak not in text

    def test_a_saved_key_is_named_and_not_shown(self, monkeypatch):
        from linecast import _config
        _config.write_config({"units": "metric", "tidecheck_key": "abc123secret"})
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "(exists; units, tidecheck_key)" in out
        assert "  TideCheck: 0 of 50 free-tier requests used today (UTC)" in out
        _, as_json, _ = _run("--offline", "--json", monkeypatch=monkeypatch)
        for text in (out, as_json):
            assert "abc123secret" not in text

    def test_a_url_override_loses_its_userinfo_and_query(self, no_probes, monkeypatch):
        monkeypatch.setenv("LINECAST_LIBREWXR_URL", "https://alice:pw-1@wxr.example/base?token=abc")
        monkeypatch.setenv("LINECAST_ELEVATION_URL", "https://bob:pw-2@dem.example/tiles/")
        monkeypatch.setenv("LINECAST_TILE_SERVER", "https://carol:pw-3@t.example/x?key=k")
        code, out, err = _run(monkeypatch=monkeypatch)
        _, as_json, _ = _run("--json", monkeypatch=monkeypatch)
        assert (code, err) == (0, "")
        for text in (out, as_json):
            assert "wxr.example" in text and "dem.example" in text and "t.example" in text
            for leak in ("alice:", "pw-1", "bob:", "pw-2", "carol:", "pw-3", "token=abc", "key=k"):
                assert leak not in text
        assert "  LINECAST_LIBREWXR_URL=https://wxr.example/base?..." in out
        assert "  LINECAST_ELEVATION_URL=https://dem.example/tiles/" in out
        assert "  LINECAST_TILE_SERVER=https://t.example/x?..." in out
        hosts = {h["name"]: h for h in json.loads(as_json)["providers"]}
        assert hosts["LibreWXR radar and clouds"]["url"] == "https://wxr.example/"
        assert hosts["AWS terrain tiles"]["url"] == "https://dem.example/tiles/terrarium/0/0/0.png"

    def test_the_probe_gets_the_url_as_configured_and_records_it_redacted(self, monkeypatch):
        doctor = _doctor()
        probed = []

        def probe(url, timeout=doctor.PROBE_TIMEOUT):
            probed.append(url)
            return True, "ok"
        monkeypatch.setattr(doctor, "probe", probe)
        record, = doctor.probe_all([("x", "https://u:p@h.example/t/0.png?k=v")])
        assert probed == ["https://u:p@h.example/t/0.png?k=v"]
        assert record == {"name": "x", "host": "h.example", "url": "https://h.example/t/0.png?...",
                          "ok": True, "status": "ok"}

    def test_an_override_urlsplit_refuses_is_probed_and_reported_as_such(self, monkeypatch):
        monkeypatch.setenv("LINECAST_LIBREWXR_URL", "https://user:pw@[bad")
        hosts = {h["name"]: h for h in _doctor().probe_all(_doctor().providers())}
        record = hosts["LibreWXR radar and clouds"]
        assert (record["host"], record["url"]) == (None, "(unparseable URL)")
        assert record["ok"] is False and record["status"].startswith("bad url (")

    def test_a_proxy_urlsplit_refuses_does_not_end_the_report(self, monkeypatch):
        monkeypatch.setenv("http_proxy", "http://user:pw@[bad")
        code, out, err = _run("--offline", monkeypatch=monkeypatch)
        assert (code, err) == (0, "")
        shown = next(k for k in os.environ if k.lower() == "http_proxy")
        assert f"  {shown}=(unparseable URL)" in out
        assert "pw@" not in out

    def test_unset_variables_are_not_listed(self, monkeypatch):
        monkeypatch.delenv("LINECAST_THEME", raising=False)
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "LINECAST_TIDECHECK_KEY" not in out
        assert "LINECAST_THEME=" not in out


class TestJson:
    def test_parses_with_the_expected_keys(self, monkeypatch):
        code, out, err = _run("--offline", "--json", monkeypatch=monkeypatch)
        assert (code, err) == (0, "")
        report = json.loads(out)
        assert list(report) == [*SECTIONS, "tidecheck_budget"]
        assert set(report["linecast"]) == {
            "version", "pypi_version", "python", "platform", "machine",
            "temporary_install"}
        assert set(report["paths"]) == {
            "settings_file", "settings_exists", "settings_keys", "settings_ignored",
            "cache_dir",
            "cache_exists", "cache_writable", "cache_writable_reason", "cache_files",
            "cache_bytes", "cache_count_complete", "cache_legacy_location",
            "maps_cache_bytes", "maps_cache_limit"}
        assert set(report["terminal"]) == {
            "term", "colorterm", "color_mode", "columns", "lines", "stdout_tty",
            "icons", "theme", "lang", "glyph_widths", "bidi"}
        assert set(report["preferences"]) == {
            "units", "units_source", "tides_units", "tides_units_source",
            "wind", "wind_source",
            "clock", "clock_source", "dewpoint", "dewpoint_source",
            "week", "week_source", "location", "location_source", "language", "language_source",
            "calendar", "calendar_source", "culture", "culture_source",
            "hours", "hours_source", "dates", "dates_source",
            "digits", "digits_source"}
        assert isinstance(report["environment"], dict)
        assert report["providers"] is None
        from linecast._paths import cache_root
        assert report["paths"]["cache_dir"] == str(cache_root())
        assert report["paths"]["cache_writable"] is True

    def test_providers_are_listed_when_probed(self, no_probes, monkeypatch):
        _, out, _ = _run("--json", monkeypatch=monkeypatch)
        hosts = json.loads(out)["providers"]
        assert [h["name"] for h in hosts] == [name for name, _ in no_probes]
        assert {h["status"] for h in hosts} == {"ok (HTTP 404)", "timed out",
                                                "not configured"}
        assert all(set(h) == {"name", "host", "url", "ok", "status"} for h in hosts)
        assert [h["ok"] for h in hosts if h["name"] == "TideCheck tides"] == [None]


class TestNewestRelease:
    def test_pypis_version_is_beside_the_running_one(self, no_probes, monkeypatch):
        doctor = _doctor()
        monkeypatch.setattr(doctor, "pypi_version", lambda: "99.0.1")
        _, out, _ = _run("--lang", "en", monkeypatch=monkeypatch)
        from linecast import __version__
        assert f"version   {__version__} (PyPI: 99.0.1)" in out
        _, out, _ = _run("--json", monkeypatch=monkeypatch)
        assert json.loads(out)["linecast"]["pypi_version"] == "99.0.1"

    def test_offline_does_not_ask(self, monkeypatch):
        doctor = _doctor()
        monkeypatch.setattr(doctor, "pypi_version", lambda: pytest.fail("asked"))
        _, out, _ = _run("--offline", "--json", monkeypatch=monkeypatch)
        assert json.loads(out)["linecast"]["pypi_version"] is None

    def test_no_answer_leaves_the_version_alone(self, no_probes, monkeypatch):
        doctor = _doctor()
        monkeypatch.setattr(doctor, "pypi_version", lambda: None)
        _, out, _ = _run("--lang", "en", monkeypatch=monkeypatch)
        assert "PyPI" not in out

    def test_a_slow_answer_is_not_waited_for(self, no_probes, monkeypatch):
        import threading
        doctor = _doctor()
        release = threading.Event()
        monkeypatch.setattr(doctor, "pypi_version", lambda: release.wait(30) and "9.9.9")
        monkeypatch.setattr(doctor, "PROBE_TIMEOUT", 0.1)
        monkeypatch.setattr(doctor, "_PROBE_GRACE", 0.1)
        try:
            assert doctor.collect()["linecast"]["pypi_version"] is None
        finally:
            release.set()

    @pytest.mark.parametrize("answer, expected", [
        ({"info": {"version": "2.15.0"}}, "2.15.0"),
        ({"info": {"version": "2.15.0\x1b[31m"}}, None),
        ({"info": {"version": None}}, None),
        ({"info": {}}, None),
        ([], None),
    ])
    def test_only_a_version_is_taken_from_the_answer(self, answer, expected, monkeypatch):
        import linecast._http as http
        monkeypatch.setattr(http, "fetch_json", lambda url, **k: answer)
        assert _doctor().pypi_version() == expected

    def test_an_unreachable_pypi_is_no_answer(self, monkeypatch):
        import linecast._http as http

        def down(url, **k):
            raise OSError("down")
        monkeypatch.setattr(http, "fetch_json", down)
        assert _doctor().pypi_version() is None


class TestProviders:
    def test_each_host_reports_ok_or_the_failure(self, no_probes, monkeypatch):
        code, out, err = _run(monkeypatch=monkeypatch)
        assert (code, err) == (0, "")
        lines = out.split("\nproviders\n", 1)[1].splitlines()
        assert len(lines) == len(no_probes)
        up = [ln for ln in lines if ln.endswith("  ok (HTTP 404)")]
        down = [ln for ln in lines if ln.endswith("  timed out")]
        assert len(up) == 5 and all("open-meteo" in ln for ln in up)
        assert len(down) == len(lines) - 6   # every other host but TideCheck
        assert any("nominatim.openstreetmap.org" in ln for ln in down)

    def test_tidecheck_needs_a_key(self, no_probes, monkeypatch):
        _, out, _ = _run(monkeypatch=monkeypatch)
        assert "TideCheck tides" in out and "not configured" in out
        monkeypatch.setenv("LINECAST_TIDECHECK_KEY", "k")
        _, out, _ = _run(monkeypatch=monkeypatch)
        line = next(ln for ln in out.splitlines() if "TideCheck tides" in ln)
        assert "tidecheck.com" in line and "not configured" not in line
        assert "of 50 free-tier requests used today" in out

    def test_tidecheck_budget_is_off_without_a_key(self, no_probes, monkeypatch):
        monkeypatch.delenv("LINECAST_TIDECHECK_KEY", raising=False)
        _, out, _ = _run(monkeypatch=monkeypatch)
        assert "free-tier requests" not in out
        _, out, _ = _run("--json", monkeypatch=monkeypatch)
        assert json.loads(out)["tidecheck_budget"] is None

    @pytest.mark.parametrize("country, name, url", [
        ("US", "US National Weather Service alerts", "https://api.weather.gov/"),
        ("DE", "DWD alerts", "https://api.brightsky.dev/"),
        ("FR", "MeteoAlarm alerts", "https://feeds.meteoalarm.org/"),
        ("IN", "SACHET alerts", "https://sachet.ndma.gov.in/"),
    ])
    def test_the_alerts_are_probed_for_the_users_own_country(self, monkeypatch,
                                                             country, name, url):
        from linecast import _location
        monkeypatch.setattr(_location, "own_country", lambda: country)
        hosts = dict(_doctor().providers())
        assert hosts[name] == url
        assert [n for n in hosts if n.endswith(" alerts")] == [name]

    def test_no_country_or_one_without_alerts_lists_none(self, monkeypatch):
        from linecast import _location
        for country in (None, "BR"):
            monkeypatch.setattr(_location, "own_country", lambda c=country: c)
            assert not [n for n, _url in _doctor().providers() if n.endswith(" alerts")]

    def test_hong_kong_s_warnings_share_the_tides_row(self, monkeypatch):
        from linecast import _location
        monkeypatch.setattr(_location, "own_country", lambda: "HK")
        urls = [url for _name, url in _doctor().providers()]
        assert urls.count("https://data.weather.gov.hk/") == 1

    def test_the_airport_reports_are_probed(self):
        hosts = dict(_doctor().providers())
        assert hosts["Aviation Weather Center reports"] == "https://aviationweather.gov/"

    def test_overrides_are_honoured(self, no_probes, monkeypatch):
        monkeypatch.setenv("LINECAST_LIBREWXR_URL", "https://wxr.example:8443/base")
        monkeypatch.setenv("LINECAST_VECTOR_TILES_URL", "https://tiles.example/planet.json")
        monkeypatch.setenv("LINECAST_ELEVATION_URL", "https://dem.example/tiles/")
        hosts = {h["name"]: h["url"] for h in _doctor().probe_all(_doctor().providers())}
        assert hosts["LibreWXR radar and clouds"] == "https://wxr.example:8443/"
        assert hosts["OpenFreeMap streets"] == "https://tiles.example/"
        assert hosts["AWS terrain tiles"] == "https://dem.example/tiles/terrarium/0/0/0.png"

    def test_a_hung_lookup_does_not_hold_the_report(self, monkeypatch):
        # the socket timeout never reaches getaddrinfo; the deadline does
        import threading
        import time
        doctor = _doctor()
        release = threading.Event()

        def stuck(url, timeout=doctor.PROBE_TIMEOUT):
            release.wait(5)
            return True, "ok"
        monkeypatch.setattr(doctor, "probe", stuck)
        monkeypatch.setattr(doctor, "_PROBE_GRACE", 0.1)
        started = time.monotonic()
        try:
            hosts = doctor.probe_all([("a", "https://a.example/"), ("none", None),
                                      ("b", "https://b.example/x?y=1")], timeout=0.2)
            elapsed = time.monotonic() - started
        finally:
            release.set()
        assert elapsed < 0.2 + 0.1 + 1
        assert [h["status"] for h in hosts] == ["timed out (dns)", "not configured",
                                                "timed out (dns)"]
        assert hosts[2] == {"name": "b", "host": "b.example", "url": "https://b.example/x?...",
                            "ok": False, "status": "timed out (dns)"}

    def test_probe_names_the_failure(self):
        # the socket is blocked by conftest: an OSError, not a traceback
        ok, status = _doctor().probe("https://api.example/", timeout=1)
        assert ok is False
        assert status.startswith("unreachable (")
        ok, status = _doctor().probe("gopher://api.example/", timeout=1)
        assert (ok, status[:8]) == (False, "bad url ")
        # an FTP host is asked over FTP, the Bureau of Meteorology's way
        ok, status = _doctor().probe("ftp://api.example/", timeout=1)
        assert ok is False
        assert status.startswith("unreachable (")


    @pytest.mark.parametrize("url,code,expected", [
        # a host's root is no page of its own, and many answer it with an
        # error code: the host is up, and the status must not read as
        # though it were not
        ("https://api.open-meteo.com/", 400, (True, "ok (reachable; HTTP 400 at the root)")),
        ("https://api.tidesandcurrents.noaa.gov/", 403,
         (True, "ok (reachable; HTTP 403 at the root)")),
        ("https://nominatim.openstreetmap.org/status", 404, (True, "ok (reachable; HTTP 404)")),
        ("https://nominatim.openstreetmap.org/status", 429,
         (False, "rate limited (HTTP 429)")),
        ("https://api.open-meteo.com/", 503, (False, "server error (HTTP 503)")),
    ])
    def test_an_http_status_says_what_it_means(self, monkeypatch, url, code, expected):
        from linecast import _http

        def fetch_bytes(url, **_kw):
            raise _http.HTTPError(url, code, "nope")
        monkeypatch.setattr(_http, "fetch_bytes", fetch_bytes)
        assert _doctor().probe(url, timeout=1) == expected


class TestCacheDirectory:
    def test_the_writable_check_leaves_the_directory_clean(self, tmp_path):
        root = tmp_path / "cache"
        root.mkdir()
        (root / "keep.json").write_text("{}")
        assert _doctor().cache_writable(root) == (True, "")
        assert sorted(p.name for p in root.iterdir()) == ["keep.json"]

    def test_a_missing_directory_is_created_and_removed_again(self, tmp_path):
        root = tmp_path / "deeper" / "cache"
        assert _doctor().cache_writable(root) == (True, "")
        assert not root.exists()
        assert not root.parent.exists()

    def test_an_unwritable_cache_is_reported_not_fatal(self, tmp_path, monkeypatch):
        root = tmp_path / "readonly"
        root.mkdir()
        readonly(root)
        monkeypatch.setenv("LINECAST_CACHE_DIR", str(root))
        try:
            code, out, err = _run("--offline", monkeypatch=monkeypatch)
            assert (code, err) == (0, "")
            assert (f"  cache     {root}  (exists; 0 files, 0 B; "
                    "NOT writable (Permission denied))") in out
            _, as_json, _ = _run("--offline", "--json", monkeypatch=monkeypatch)
            paths = json.loads(as_json)["paths"]
            assert paths["cache_writable"] is False
            assert paths["cache_writable_reason"] == "Permission denied"
        finally:
            root.chmod(0o755)

    def test_paths_under_an_unsearchable_parent_are_reported_not_fatal(
            self, tmp_path, monkeypatch):
        # Path.exists and Path.is_dir raise PermissionError here before
        # Python 3.14; the report must say "not writable", not die
        locked = tmp_path / "locked"
        locked.mkdir()
        unsearchable(locked)
        cache, config = locked / "cache", locked / "config"
        monkeypatch.setenv("LINECAST_CACHE_DIR", str(cache))
        monkeypatch.setenv("LINECAST_CONFIG_DIR", str(config))
        try:
            code, out, err = _run("--offline", monkeypatch=monkeypatch)
            assert (code, err) == (0, "")
            assert (f"  cache     {cache}  (not created yet; "
                    "NOT writable (Permission denied))") in out
            assert f"  settings  {config / 'config.json'}  (not created yet)" in out
            _, as_json, _ = _run("--offline", "--json", monkeypatch=monkeypatch)
            paths = json.loads(as_json)["paths"]
            assert (paths["cache_exists"], paths["cache_writable"]) == (False, False)
            assert paths["cache_writable_reason"] == "Permission denied"
            assert paths["settings_exists"] is False
        finally:
            locked.chmod(0o755)

    def test_usage_counts_files_and_bytes(self, tmp_path):
        (tmp_path / "a").mkdir()
        (tmp_path / "a" / "x.png").write_bytes(b"x" * 10)
        (tmp_path / "y.json").write_bytes(b"y" * 5)
        assert _doctor().cache_usage(tmp_path) == (2, 15, True)
        assert _doctor().cache_usage(tmp_path, limit=1) == (1, 10, False) or \
            _doctor().cache_usage(tmp_path, limit=1) == (1, 5, False)

    def test_the_macos_legacy_note(self, monkeypatch, tmp_path):
        home = tmp_path / "home"
        (home / ".cache" / "linecast").mkdir(parents=True)
        monkeypatch.setattr(Path, "home", classmethod(lambda cls: home))
        monkeypatch.delenv("LINECAST_CACHE_DIR")
        monkeypatch.delenv("XDG_CACHE_HOME")
        monkeypatch.setattr(sys, "platform", "darwin")
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "the older location; ~/Library/Caches/linecast takes over" in out
        _, as_json, _ = _run("--offline", "--json", monkeypatch=monkeypatch)
        assert json.loads(as_json)["paths"]["cache_legacy_location"] is True


class TestFlags:
    def test_version_and_help(self, monkeypatch):
        from linecast import __version__
        code, out, err = _run("--version", monkeypatch=monkeypatch)
        assert (code, out, err) == (0, f"linecast {__version__}\n", "")
        code, out, err = _run("--help", monkeypatch=monkeypatch)
        assert code == 0 and "--offline" in out and "--json" in out

    def test_the_dispatcher_lists_it(self, monkeypatch):
        cli = importlib.import_module("linecast.__main__")
        assert cli.COMMANDS["doctor"] == "linecast.doctor"
        from linecast._commands import help_text
        assert "  linecast doctor " in help_text("0")


class TestRightToLeft:
    def test_says_who_orders_the_text(self):
        from linecast.doctor import _collect_bidi
        assert _collect_bidi({}).startswith("linecast orders")
        assert "LINECAST_BIDI=terminal" in _collect_bidi({"LINECAST_BIDI": "terminal"})

    def test_names_what_to_change_in_konsole_and_tmux(self):
        from linecast.doctor import _collect_bidi
        assert _collect_bidi({"KONSOLE_VERSION": "250401"}).startswith("Konsole orders")
        assert "LINECAST_BIDI=linecast" in _collect_bidi({"KONSOLE_VERSION": "250401"})
        assert "allow-passthrough" in _collect_bidi({"TMUX": "/tmp/tmux-1000/default,1,0"})

    def test_says_apple_terminal_misplaces_the_text(self):
        from linecast.doctor import _collect_bidi
        text = _collect_bidi({"TERM_PROGRAM": "Apple_Terminal"})
        assert text.startswith("Terminal.app orders")
        assert "another terminal" in text


class TestTheLanguagesPunctuation:
    def test_two_phrases_in_a_row_are_joined_the_languages_way(self, monkeypatch):
        from linecast.cli_i18n import ds
        from linecast.doctor import _collect_bidi
        konsole = {"KONSOLE_VERSION": "250401"}
        assert _collect_bidi(konsole) == (ds("bidi_terminal_known", "en", terminal="Konsole")
                                          + "; " + ds("bidi_reads_backwards", "en"))
        # Greek's ; is its question mark
        assert _collect_bidi(konsole, "el") == (
            ds("bidi_terminal_known", "el", terminal="Konsole") + " · "
            + ds("bidi_reads_backwards", "el"))
        # France spaces the semicolon and Quebec does not; Persian and
        # Arabic have their own, and Chinese and Japanese the full width
        assert [ds("joiner", lang) for lang in ("fr", "fr-CA", "fa", "ar", "zh", "zh-HK", "ja")] \
            == ["\N{NO-BREAK SPACE}; ", "; ", "؛ ", "؛ ", "；", "；", "；"]
        # and the JSON is English's
        monkeypatch.setenv("KONSOLE_VERSION", "250401")
        _, out, _ = _run("--offline", "--json", "--lang", "el", monkeypatch=monkeypatch)
        assert json.loads(out)["terminal"]["bidi"] == _collect_bidi(konsole)

    def test_the_words_among_the_preferences_are_the_languages(self, monkeypatch):
        import linecast.cli_i18n as cli_i18n
        monkeypatch.setitem(cli_i18n.CLI, "ja", {"clock_value": "{n}時間制"})
        monkeypatch.setitem(cli_i18n.DOCTOR, "ja", {"set": "設定済み"})
        monkeypatch.setenv("WEATHER_LOCATION", "1.5,2.5")
        _, out, _ = _run("--offline", "--lang", "ja", monkeypatch=monkeypatch)
        assert "  clock      24時間制 (auto)" in out
        assert "  location   (設定済み) (WEATHER_LOCATION)" in out
        # where each came from is code: the flag by its name
        assert "  language   ja (--lang)" in out
        _, out, _ = _run("--offline", "--json", "--lang", "ja", monkeypatch=monkeypatch)
        prefs = json.loads(out)["preferences"]
        assert (prefs["clock"], prefs["location"], prefs["language_source"]) == (
            "24-hour", "(set)", "flag")

    def test_sizes_and_counts_are_written_the_languages_way(self, monkeypatch):
        doctor = _doctor()
        assert doctor._human(512) == "512 B"
        assert doctor._human(3_140_000) == "3.1 MB"
        assert doctor._human(3_140_000, "el") == "3,1 MB"
        assert doctor._human(3_140_000, "fr") == "3,1 Mo"
        assert doctor._human(0, "fr") == "0 o"
        assert doctor._human(3_140_000, "ar") == "3.1 MB"      # with 0-9, not ٫
        Path(os.environ["LINECAST_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
        monkeypatch.setattr(doctor, "cache_usage", lambda root, **k: (1204, 3_140_000, True))
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "1,204 files, 3.1 MB" in out
        _, out, _ = _run("--offline", "--lang", "fr", monkeypatch=monkeypatch)
        assert "1\u00a0204 fichiers, 3,1 Mo" in out
        _, out, _ = _run("--offline", "--json", "--lang", "fr", monkeypatch=monkeypatch)
        paths = json.loads(out)["paths"]
        assert (paths["cache_files"], paths["cache_bytes"]) == (1204, 3_140_000)

    def test_a_count_cut_short_takes_the_form_of_the_number_shown(self, monkeypatch):
        # The walk stops at its limit, which is the number "more than"
        # prints, so the noun agrees with it
        doctor = _doctor()
        Path(os.environ["LINECAST_CACHE_DIR"]).mkdir(parents=True, exist_ok=True)
        monkeypatch.setattr(doctor, "cache_usage",
                            lambda root, **k: (doctor._WALK_LIMIT, 3_140_000, False))
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert "more than 50,000 files" in out
        _, out, _ = _run("--offline", "--lang", "cs", monkeypatch=monkeypatch)
        assert "více než 50 000 souborů" in out

    def test_the_wind_default_is_tagged_as_the_wind_command_tags_it(self, monkeypatch):
        from linecast.cli_i18n import cs
        _, out, _ = _run("--offline", "--json", "--lang", "cs", monkeypatch=monkeypatch)
        prefs = json.loads(out)["preferences"]
        assert prefs["wind_source"] == f"auto: {prefs['units']}, cs"     # --json as it was
        _, out, _ = _run("--offline", "--lang", "cs", monkeypatch=monkeypatch)
        tag = cs("wind_auto_tag", "cs", units=prefs["units"], code="cs")
        assert f"{prefs['wind']} ({tag})" in out
        # English keeps its own shorter tag
        _, out, _ = _run("--offline", monkeypatch=monkeypatch)
        assert f"({'auto: ' + prefs['units']}, en)" in out
