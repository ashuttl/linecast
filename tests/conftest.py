"""Keep the suite in a private home, with the network switched off.

Everything here applies to unittest.TestCase files and pytest-style
files alike (pytest runs autouse fixtures for both).

The environment is set at module level, before any test module is
collected, because the test modules import linecast at collection time
and some of it reads the environment once, at import. The cache directory is
shared by the whole session on purpose, so the basemap marshal (about
7 MB) is built once rather than once per test; the config directory is
fresh for every test, so a saved location or units can never leak
from one test into the next.

A test that genuinely needs the network or the real home marks itself
@pytest.mark.integration; see pyproject.toml.
"""

import http.client
import json
import os
import socket
import sys
import tempfile
import threading
from contextlib import contextmanager
from pathlib import Path
from unittest.mock import patch

import pytest

# The package source, for a test that starts a child Python: pytest puts
# it on sys.path itself (pyproject.toml), but a child needs PYTHONPATH.
SRC = str(Path(__file__).resolve().parent.parent / "src")

# The home this user actually has, taken before the private one is
# announced: Windows has no pwd module to ask later.
REAL_HOME = Path.home()

_SESSION = tempfile.TemporaryDirectory(prefix="linecast-tests-")
SESSION_ROOT = Path(_SESSION.name)
HOME = SESSION_ROOT / "home"
CACHE_HOME = SESSION_ROOT / "cache"
CONFIG_HOME = SESSION_ROOT / "config"
for _dir in (HOME, CACHE_HOME, CONFIG_HOME):
    _dir.mkdir()

# The session-wide values: LINECAST_CONFIG_DIR is replaced per test.
SESSION_ENV = {
    "HOME": str(HOME),
    "XDG_CACHE_HOME": str(CACHE_HOME),
    "XDG_CONFIG_HOME": str(CONFIG_HOME),
    "LINECAST_CACHE_DIR": str(CACHE_HOME / "linecast"),
    "LINECAST_CONFIG_DIR": str(CONFIG_HOME / "linecast"),
    # No test spawns the live map's build interpreter (maps.worker) by
    # the way: a child left behind by one test would take the builds a
    # later test in the same process had patched to run here.  The
    # worker's own tests turn it on for themselves.
    "LINECAST_MAPS_WORKER": "0",
}
if sys.platform == "win32":
    # expanduser reads USERPROFILE here, never HOME.
    SESSION_ENV["USERPROFILE"] = str(HOME)
os.environ.update(SESSION_ENV)

# Every variable linecast reads that would change what a test sees,
# beyond the LINECAST_ ones, which _scrubbed() takes by prefix.
SCRUBBED = (
    "WEATHER_UNITS", "TIDES_UNITS", "WEATHER_LOCATION", "WEATHER_NO_SHADING",
    "TIDE_STATION",
    # the locale decides the language when nothing else does
    "LANGUAGE", "LC_ALL", "LC_MESSAGES", "LANG",
    # a probe waits longer for an answer over SSH; the tests are not
    "SSH_CONNECTION", "SSH_TTY", "SSH_CLIENT",
    "NO_COLOR", "CLICOLOR", "CLICOLOR_FORCE", "COLUMNS", "LINES",
    # icon-set detection: a dev running tests inside WezTerm or kitty
    # must see the same "plain" default CI sees
    "TERM_PROGRAM", "KITTY_WINDOW_ID",
    # who orders right-to-left text
    "TMUX",
)

# The LINECAST_ variables the harness keeps: the private home above,
# and its own switches (tests/test_completion.py, test_live_providers.py).
_KEPT = {*SESSION_ENV, "LINECAST_REQUIRE_SHELLS"}


def _scrubbed():
    """SCRUBBED, and every LINECAST_ variable the harness did not set:
    a setting in the developer's shell (LINECAST_CELL_ASPECT, say) must
    not reach a test, and a new variable is covered without a list."""
    return [*SCRUBBED, *(name for name in os.environ
                         if name.startswith("LINECAST_") and name not in _KEPT
                         and not name.startswith("LINECAST_LIVE_"))]


# This runs before any test module imports linecast, and it matters for
# LINECAST_THEME above all, which terminal.theme reads once, at import.
# Unset, with no terminal to probe, terminal.theme settles on the
# fallback palette with theme_legacy_mode False: the mode the stored
# snapshots were rendered in and the one tests/test_theme_reload.py
# needs. A value inherited from the shell (off, classic) would fix the
# other palette for the whole session.
for _name in _scrubbed():
    os.environ.pop(_name, None)


def _proxy_names():
    """Every *_proxy variable, whatever its case: _http._proxied() sends
    every fetch down urllib's path when one is set, which changes what
    a failed fetch raises. A test that wants a proxy sets one itself."""
    return [name for name in os.environ if name.lower().endswith("_proxy")]


for _name in _proxy_names():
    del os.environ[_name]


@pytest.fixture(autouse=True)
def _private_home(monkeypatch, tmp_path):
    """Re-assert the private home for every test.

    Some tests clear os.environ wholesale; with HOME gone, Path.home()
    would fall back to the passwd entry, which is the real home. Patching
    Path.home closes that door too.
    """
    for name, value in SESSION_ENV.items():
        monkeypatch.setenv(name, value)
    config_dir = tmp_path / "config"
    config_dir.mkdir()
    monkeypatch.setenv("LINECAST_CONFIG_DIR", str(config_dir))
    for name in (*_scrubbed(), *_proxy_names()):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: HOME))
    # The right-to-left pass is set up per language by set_current; a
    # test that ran a Persian command must not leave it Persian.
    from linecast.terminal import bidi as _bidi
    _bidi.configure("en", {})
    _bidi.set_mirror(False)
    # __main__.main records the name it was run as; a test that ran it
    # must not leave `linecast link` believing it was installed there.
    # Nor may a test that ran a command's main() leave its runtime as the
    # one every later render helper reads.
    from linecast import _runtime
    monkeypatch.setattr(_runtime, "INVOKED_AS", None)
    monkeypatch.setattr(_runtime, "_current", None)
    # Nor the --lang it took off a settings command's line.
    monkeypatch.setattr(_runtime, "LANG_FLAG", None)
    monkeypatch.setattr(_runtime, "ARGS", None)
    # Nor what one chose in a view's settings panel.
    from linecast import _config
    _config.SESSION.clear()
    # Nor may a test whose fake terminal answered the width probe leave
    # its name (XTVERSION) as the terminal every later test is run in:
    # bidi and doctor read it to decide who orders right-to-left text.
    from linecast.terminal import term as _term
    monkeypatch.setattr(_term, "terminal_name", None)
    # A lookup that failed (the network is off here) holds the next ones
    # back for a minute; a test must not inherit another's hold.
    from linecast import _geocode
    monkeypatch.setattr(_geocode, "_failed_at", None)
    from linecast.tides import noaa as _noaa
    monkeypatch.setattr(_noaa, "_unanswered_at", None)
    # Nor the zone another test's lookup found for a place, nor the one
    # a radar main() was told to tell its times in.
    from linecast import _location
    monkeypatch.setattr(_location, "_zones", {})
    from linecast.radar import ui as _radar_ui
    monkeypatch.setattr(_radar_ui, "_zone", None)


# ---------------------------------------------------------------------------
# Directories this process may not write or search
# ---------------------------------------------------------------------------
def _restrict(path, mode, access, what):
    if sys.platform == "win32":
        pytest.skip("directory modes do not deny access on Windows")
    if os.geteuid() == 0:
        pytest.skip("root is not refused by directory modes")
    path.chmod(mode)
    if os.access(path, access):
        path.chmod(0o755)
        pytest.skip(f"chmod does not deny {what} on this filesystem")


def readonly(path):
    """Make `path` read-only, or skip when this process would not notice
    (root, or a filesystem that ignores directory modes). The caller
    puts the mode back so tmp_path can be cleaned up."""
    _restrict(path, 0o555, os.W_OK, "writes")


def unsearchable(path):
    """Take every permission off `path`, so a stat of anything below it
    is refused, or skip when this process would not notice."""
    _restrict(path, 0o000, os.X_OK, "searches")


@contextmanager
def answering(answer):
    """Every JSON fetch answers `answer`, or `answer(url)` when it is
    callable, with the cache out of the way: nothing is read from it
    and nothing kept. For a provider's parser, driven through its cached
    fetch as a cold start would drive it; patched at fetch_bytes, so a
    provider that brings its own fetch_json is answered too."""
    from linecast import _http

    def fetch_bytes(url, *args, **kwargs):
        payload = answer(url) if callable(answer) else answer
        return json.dumps(payload).encode()

    with patch.object(_http, "fetch_bytes", side_effect=fetch_bytes), \
         patch.object(_http, "read_cache", return_value=None), \
         patch.object(_http, "read_stale", return_value=None), \
         patch.object(_http, "write_cache"):
        yield


SNAPSHOTS = Path(__file__).parent / "snapshots"


def assert_snapshot(name, text):
    """Compare *text* with tests/snapshots/*name*.

    A missing snapshot is written, and the test passes: that is how a
    new view gets one, and how a deliberate change to a view is taken
    (delete the file, run the test, read the diff). Under CI a missing
    snapshot fails instead, so a file deleted by accident cannot pass.
    """
    path = SNAPSHOTS / name
    if not path.exists():
        if os.environ.get("CI"):
            pytest.fail(f"tests/snapshots/{name} is missing: run the test "
                        "locally to write it, and commit it")
        SNAPSHOTS.mkdir(exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return
    assert text == path.read_text(encoding="utf-8"), (
        f"Snapshot mismatch for {name}. Delete tests/snapshots/{name} "
        "and re-run to update.")


def _blocked(*args, **kwargs):
    raise OSError("network blocked by tests/conftest.py; "
                  "mark the test @pytest.mark.integration to allow it")


@pytest.fixture
def keep_radar_source():
    """The radar source in use before the test is in use after it, so
    a test can put its own in with radar.frames.use()."""
    from linecast.radar import frames
    before = frames.source()
    yield
    frames.use(before)


@pytest.fixture(autouse=True)
def _no_network(request, monkeypatch):
    """Refuse every outbound connection unless the test is marked."""
    if request.node.get_closest_marker("integration"):
        return
    monkeypatch.setattr(socket.socket, "connect", _blocked)
    monkeypatch.setattr(socket.socket, "connect_ex", _blocked)
    monkeypatch.setattr(socket, "create_connection", _blocked)
    monkeypatch.setattr(http.client.HTTPConnection, "connect", _blocked)


@pytest.fixture(autouse=True)
def _no_stray_loads(_no_network):
    """A loader's thread may not outlive the test that started it.

    A non-blocking load runs on a thread of its own (terminal.scenes,
    maps.loaders), and one left running reaches into the tests after
    it: it calls whatever the modules' names point at by then, which
    may be another test's stand-ins, and it may meet the network in
    the gap between one test's block and the next's. The loaders name
    their threads "... load". Any started by the test are joined here,
    while its network block still holds, so a load that was only ever
    going to fail does so now; one still running after that fails the
    test.
    """
    before = set(threading.enumerate())
    yield
    for thread in threading.enumerate():
        if thread in before or not thread.name.endswith(" load"):
            continue
        thread.join(5.0)
        if thread.is_alive():
            pytest.fail(f"the test left a {thread.name!r} thread running")


@pytest.fixture(autouse=True)
def _no_stray_climate(monkeypatch):
    """A weather view opened without a climate scale does not go and get
    one.

    It asks the archive on a thread of its own, 20 seconds after it
    opens. By then the test that opened it is long over, and the request
    reaches whatever another test has put in place of the fetchers.
    test_weather_climate_retry.py, which tests the asking, overrides this.
    """
    from linecast.weather.live import WeatherApp
    monkeypatch.setattr(WeatherApp, "_start_climate", lambda self, delay=0: None)
