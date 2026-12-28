"""Show where linecast keeps its files, what it sees of the terminal, and
which providers answer.

Usage: linecast doctor [--offline] [--json]

The report is the first thing to ask for in a bug report: it says which
build is running, where the settings and the cache are and whether the
cache can be written, what the terminal advertised, which preferences
are in force and where each came from, every linecast-related
environment variable (secrets and locations shown as "(set)", URLs
without their userinfo or query), and one line per provider host saying
whether it answered.  Beside the running version it gives the newest
one on PyPI, when PyPI answers.  --offline skips the probes and PyPI;
--json prints the same information as one object with stable keys.

The human page is in the command line's language: its titles, labels
and the phrases that explain a value come from the DOCTOR table, and
the clock and a hidden location are named in it as the settings
commands name them.  The values themselves -- versions, paths,
variables, settings as typed, and where each came from (auto and what
it went by, config for config.json, a variable's name, --lang) -- and
the providers section stay as they are, and so does everything --json
prints.
"""

import json
import os
import platform
import re
import sys
from pathlib import Path

from linecast._parsers import doctor_parser
from linecast._log import exits_on_user_error, set_debug
from linecast.cli_i18n import DOCTOR, counted, cs, ds, own

PROBE_TIMEOUT = 4        # seconds per host; every probe runs at once
_PROBE_GRACE = 1         # seconds past that before a probe is given up on
_WALK_LIMIT = 50_000     # cache entries counted before the walk gives up
_SECRET_WORDS = ("KEY", "TOKEN", "SECRET", "PASSWORD", "LOCATION")
PYPI = "https://pypi.org/pypi/linecast/json"
# What a version may be made of: the answer is printed to a terminal
_VERSION = re.compile(r"[0-9A-Za-z.+!-]{1,40}")
_ENV_NAMES = re.compile(r"^(LINECAST_|WEATHER_|TIDES_|TIDE_STATION$|XDG_.*_HOME$"
                        r"|NO_COLOR$|CLICOLOR)")


# ---------------------------------------------------------------------------
# The providers, each with a URL that answers cheaply
# ---------------------------------------------------------------------------
def _root(url):
    """scheme://host/ of a URL, the port kept and any userinfo dropped:
    an override's credential never reaches the report."""
    from urllib.parse import urlsplit, urlunsplit
    from linecast._http import redact_url
    try:
        parts = urlsplit(url)
    except ValueError:
        return url  # the probe will say what is wrong with it
    return redact_url(urlunsplit((parts.scheme, parts.netloc, "/", "", "")))


def _hostname(url):
    from urllib.parse import urlsplit
    try:
        return urlsplit(url).hostname
    except ValueError:
        return None


def providers():
    """(name, url) for every host a command may talk to, honouring the
    URL overrides.  TideCheck's url is None until a key is configured.
    A 4xx from a host root is still a host that answers.

    Of the alert services, the one for the user's own country is listed,
    where linecast has one: the rest are hosts this user's forecast
    never asks.
    """
    from linecast._location import own_country
    from linecast.maps.builtup import DEFAULT_URL as BUILTUP_URL
    from linecast.maps.elevation import tile_url as elevation_tile_url
    from linecast.maps.route import OSRM_FALLBACK, OSRM_PRIMARY
    from linecast.maps.search import NOMINATIM_URL, PHOTON_URL
    from linecast.radar.tiles import LIBREWXR_DEFAULT_URL
    from linecast.tides.chs import CHS_BASE
    from linecast.tides.hko import HKO_BASE
    from linecast.tides.jma import JMA_BASE
    from linecast.tides.kartverket import KV_BASE
    from linecast.tides.qld import QLD_BASE
    from linecast.tides.tidecheck import TIDECHECK_BASE, is_available
    from linecast.maps.vtiles import DEFAULT_TILEJSON_URL, FALLBACK_TILEJSON_URL
    from linecast.weather.alert_feeds import ALERT_FEEDS
    env = os.environ
    feed = ALERT_FEEDS.get(own_country() or "")
    # Hong Kong's warnings come from the host its tides do, listed below
    alerts = ([(f"{feed.name} alerts", feed.url)]
              if feed is not None and feed.url != _root(HKO_BASE) else [])
    return [
        ("Open-Meteo forecast", "https://api.open-meteo.com/"),
        ("Open-Meteo geocoder", "https://geocoding-api.open-meteo.com/"),
        ("Open-Meteo marine", "https://marine-api.open-meteo.com/"),
        ("Open-Meteo archive", "https://archive-api.open-meteo.com/"),
        ("Open-Meteo air quality", "https://air-quality-api.open-meteo.com/"),
        ("Aviation Weather Center reports", "https://aviationweather.gov/"),
        *alerts,
        ("ipinfo geolocation", "https://ipinfo.io/"),
        ("ipwho geolocation (fallback)", "https://ipwho.is/"),
        ("GeoJS geolocation (fallback)", "https://get.geojs.io/"),
        ("NOAA CO-OPS tides", "https://api.tidesandcurrents.noaa.gov/"),
        ("CHS tides", _root(CHS_BASE)),
        ("Queensland tides", _root(QLD_BASE)),
        ("HKO tides and warnings", _root(HKO_BASE)),
        ("JMA tides", _root(JMA_BASE)),
        ("Kartverket tides", _root(KV_BASE)),
        ("TideCheck tides", _root(TIDECHECK_BASE) if is_available() else None),
        ("IEM radar and warnings", "https://mesonet.agron.iastate.edu/"),
        ("RainViewer radar", "https://api.rainviewer.com/"),
        ("LibreWXR radar and clouds",
         _root(env.get("LINECAST_LIBREWXR_URL") or LIBREWXR_DEFAULT_URL)),
        ("OpenFreeMap streets",
         _root(env.get("LINECAST_VECTOR_TILES_URL") or DEFAULT_TILEJSON_URL)),
        # an override is the user's chosen source and gets no fallback
        ("OSM US streets (fallback)",
         None if env.get("LINECAST_VECTOR_TILES_URL")
         else _root(FALLBACK_TILEJSON_URL)),
        # the bucket root is a listing of every tile; z0 is one small tile
        ("AWS terrain tiles", elevation_tile_url(0, 0, 0)),
        ("built-up raster", _root(env.get("LINECAST_BUILTUP_URL") or BUILTUP_URL)),
        ("Photon search", _root(PHOTON_URL)),
        ("Nominatim search", _root(NOMINATIM_URL) + "status"),
        ("OSRM routing", _root(OSRM_PRIMARY)),
        ("OSRM routing (fallback)", _root(OSRM_FALLBACK)),
    ]


def _tidecheck_budget():
    """Where today's TideCheck requests stand, or None without a key."""
    from linecast.tides.tidecheck import budget_line
    return budget_line()


def probe(url, timeout=PROBE_TIMEOUT):
    """(ok, status) for one host: "ok", or the failure in a word or two.
    An FTP host answers by letting an anonymous user log in.

    Most hosts are asked for their root, which is no page of theirs, and
    many answer it with an error code (Open-Meteo's 400, NOAA's 403):
    the host is reachable, and the status says so, so that the code does
    not read as the trouble.  A host refusing requests (429) or failing
    (5xx) is not ok."""
    import socket
    import ssl
    from linecast._http import HTTPError, fetch_bytes
    try:
        if url.startswith("ftp://"):
            _probe_ftp(url, timeout)
        else:
            fetch_bytes(url, timeout=timeout, limit=1024 * 1024)
        return True, "ok"
    except HTTPError as exc:
        if exc.code == 429:
            return False, "rate limited (HTTP 429)"
        if exc.code >= 500:
            return False, f"server error (HTTP {exc.code})"
        from urllib.parse import urlsplit
        where = " at the root" if urlsplit(url).path in ("", "/") else ""
        return True, f"ok (reachable; HTTP {exc.code}{where})"
    except socket.gaierror:
        return False, "dns failed"
    except (socket.timeout, TimeoutError):
        return False, "timed out"
    except ConnectionRefusedError:
        return False, "refused"
    except ssl.SSLError:
        return False, "tls failed"
    except ValueError as exc:
        if "exceeds cap" in str(exc):
            return True, "ok (large response)"  # it answered, at length
        return False, f"bad url ({exc})"
    except OSError as exc:
        return False, f"unreachable ({type(exc).__name__})"
    except Exception as exc:
        return False, f"failed ({type(exc).__name__})"


def _probe_ftp(url, timeout):
    """Log in to an FTP host anonymously and leave."""
    from ftplib import FTP
    with FTP(_hostname(url) or "", timeout=timeout) as ftp:
        ftp.login()


def probe_all(hosts, timeout=PROBE_TIMEOUT):
    """[{name, host, url, ok, status}] with every probe in flight at once
    and one deadline over the lot, so the whole check takes one timeout,
    not one per host.  The probe gets the URL as configured; the record
    carries it redacted.

    The socket timeout bounds the connect and the read, not the name
    lookup before them: with the resolver unreachable, getaddrinfo
    blocks for as long as libc allows.  So the probes run on daemon
    threads that are joined against the deadline and left behind if
    still running -- a worker pool would be joined again at exit, and
    Ctrl-C along with the report would wait on the resolver.
    """
    import threading
    import time
    from linecast._http import redact_url

    def record(name, url, ok, status):
        return {"name": name, "host": _hostname(url), "url": redact_url(url),
                "ok": ok, "status": status}

    results = [None] * len(hosts)

    def one(i, name, url):
        results[i] = record(name, url, *probe(url, timeout))

    threads = []
    for i, (name, url) in enumerate(hosts):
        if url is None:
            results[i] = {"name": name, "host": None, "url": None, "ok": None,
                          "status": "not configured"}
            continue
        thread = threading.Thread(target=one, args=(i, name, url), daemon=True,
                                  name=f"probe-{i}")
        thread.start()
        threads.append(thread)
    deadline = time.monotonic() + timeout + _PROBE_GRACE
    for thread in threads:
        thread.join(max(0.0, deadline - time.monotonic()))
    for i, (name, url) in enumerate(hosts):
        if results[i] is None:
            results[i] = record(name, url, False, "timed out (dns)")
    return results


# ---------------------------------------------------------------------------
# The newest release
# ---------------------------------------------------------------------------
def pypi_version(timeout=PROBE_TIMEOUT):
    """The newest linecast on PyPI, or None when PyPI can't be asked or
    answers with something that is no version.

    PyPI, because it is where every release goes first.  A package
    manager's own copy may trail it by a day or two, so the report
    names the source and leaves the upgrading to whatever installed
    this copy.
    """
    try:
        from linecast._http import fetch_json
        found = fetch_json(PYPI, timeout=timeout)["info"]["version"]
        return found if _VERSION.fullmatch(found) else None
    except Exception:
        return None


def _ask_pypi():
    """Start asking PyPI and return a function that waits out what is
    left of one probe's time and gives the answer, or None.  It runs
    beside the provider probes, on a daemon thread for the reason they
    do, so the report takes no longer for it."""
    import threading
    import time
    answer = []
    thread = threading.Thread(target=lambda: answer.append(pypi_version()),
                              daemon=True, name="pypi")
    thread.start()
    deadline = time.monotonic() + PROBE_TIMEOUT + _PROBE_GRACE

    def result():
        thread.join(max(0.0, deadline - time.monotonic()))
        return answer[0] if answer else None
    return result


# ---------------------------------------------------------------------------
# The cache directory
# ---------------------------------------------------------------------------
def cache_writable(root):
    """(writable, reason) by creating and removing a file under root.

    A root that does not exist yet is created for the test and removed
    again, level by level, so nothing is left behind.
    """
    created = []
    path = Path(root)
    try:
        missing = []
        probe = path
        while not probe.exists():
            missing.append(probe)
            if probe.parent == probe:
                break
            probe = probe.parent
        for level in reversed(missing):
            level.mkdir()
            created.append(level)
        marker = path / f".doctor-{os.getpid()}.tmp"
        marker.write_bytes(b"")
        marker.unlink()
        return True, ""
    except OSError as exc:
        return False, exc.strerror or type(exc).__name__
    finally:
        for level in reversed(created):
            try:
                level.rmdir()
            except OSError:
                pass


def cache_usage(root, limit=_WALK_LIMIT):
    """(files, bytes, complete): a bounded walk of the cache."""
    files = size = 0
    stack = [str(root)]
    while stack:
        try:
            with os.scandir(stack.pop()) as entries:
                for entry in entries:
                    if entry.is_dir(follow_symlinks=False):
                        stack.append(entry.path)
                        continue
                    try:
                        size += entry.stat(follow_symlinks=False).st_size
                    except OSError:
                        continue
                    files += 1
                    if files >= limit:
                        return files, size, False
        except OSError:
            continue
    return files, size, True


def _human(n, lang="en"):
    """A size in bytes as *lang* writes it: "3.1 MB", "3,1 Mo".  The
    report's digits are 0-9 in every language, so a language whose own
    digits have their own decimal mark (Arabic's ٫) takes the point, as
    its views do with `linecast digits latin`."""
    from linecast._i18n import setting
    for unit in ("unit_b", "unit_kb", "unit_mb", "unit_gb"):
        if n < 1000 or unit == "unit_gb":
            break
        n /= 1000
    mark = setting(lang, "decimal") if setting(lang, "digits") is None else "."
    number = f"{n:.0f}" if unit == "unit_b" else f"{n:.1f}".replace(".", mark)
    return f"{number} {ds(unit, lang)}"


# ---------------------------------------------------------------------------
# Collecting the report
# ---------------------------------------------------------------------------
def _collect_paths():
    from linecast._config import SETTING, SETTINGS, config_file, read_config
    from linecast._paths import cache_root
    settings = config_file()
    # os.path, not Path.exists/is_dir: before Python 3.14 those raise
    # on a parent this process cannot search, which is one of the
    # setups the report exists to describe
    settings_exists = os.path.exists(settings)
    keys, ignored = [], []
    if settings_exists:
        # The settings the file holds and a run would use, in the order
        # the help page lists them, then the keys that are no setting's;
        # apart from them, the settings it holds that no run can read
        config = read_config()
        for setting in SETTINGS:
            if setting.name in config:
                used = setting.read(config[setting.name]) is not None
                (keys if used else ignored).append(setting.name)
        keys.extend(sorted(key for key in config if key not in SETTING))
    root = cache_root()
    exists = os.path.isdir(root)
    writable, reason = cache_writable(root)
    files, size, complete = cache_usage(root) if exists else (0, 0, True)
    # Map tiles are the part that grows without being asked to, and the
    # only part under a cap, so doctor reports it separately.
    from linecast.maps.tile_cache import cache_limit_bytes
    maps_root = root / "maps"
    _mfiles, maps_size, _mcomplete = (
        cache_usage(maps_root) if os.path.isdir(maps_root) else (0, 0, True))
    legacy = (sys.platform == "darwin"
              and root == Path.home() / ".cache" / "linecast")
    return {
        "settings_file": str(settings),
        "settings_exists": settings_exists,
        "settings_keys": keys,
        "settings_ignored": ignored,
        "cache_dir": str(root),
        "cache_exists": exists,
        "cache_writable": writable,
        "cache_writable_reason": reason,
        "cache_files": files,
        "cache_bytes": size,
        "cache_count_complete": complete,
        "cache_legacy_location": legacy,
        "maps_cache_bytes": maps_size,
        "maps_cache_limit": cache_limit_bytes(),
    }


def _collect_terminal(lang="en"):
    import shutil
    from linecast.terminal import color as _color
    from linecast.terminal import term as _term
    from linecast.terminal import theme as _theme
    from linecast._runtime import RuntimeConfig, resolve_icons
    env = os.environ
    _theme.ensure_theme_loaded()  # no OSC probe unless stdout is a tty
    glyph_widths = _collect_glyph_widths(lang)  # also asks XTVERSION for the terminal's name
    theme_env = env.get("LINECAST_THEME", "").strip()
    tty = _is_tty(sys.stdout)
    if theme_env:
        theme = f"{theme_env} (LINECAST_THEME)"
    elif _theme.theme_legacy_mode:
        theme = ds("theme_classic", lang)
    elif _theme.theme_available:
        theme = ds("theme_probed", lang)
    elif not tty:
        theme = ds("theme_not_tty", lang)
    else:
        theme = ds("theme_no_answer", lang)
    if env.get("TMUX") and tty and not _theme.theme_available and not _theme.theme_legacy_mode:
        name = _term.terminal_name or "tmux"
        if not name.startswith("tmux "):
            name = "tmux"
        theme += ds("joiner", lang) + ds("theme_tmux", lang, name=name)
    size = shutil.get_terminal_size(fallback=(0, 0))
    runtime = RuntimeConfig.defaults()
    icon_set, icon_source = resolve_icons(None, env)
    if icon_source != "auto":
        icons = f"{icon_set} ({icon_source})"
    elif icon_set == "nerd":
        icons = ds("icons_nerd", lang)
    elif icon_set == "emoji":
        icons = ds("icons_emoji", lang)
    elif not tty:
        icons = ds("icons_plain_not_tty", lang)
    else:
        icons = ds("icons_plain_console", lang)
    return {
        "term": env.get("TERM", ""),
        "colorterm": env.get("COLORTERM", ""),
        "color_mode": _color.color_mode(),
        "columns": size.columns,
        "lines": size.lines,
        "stdout_tty": _is_tty(sys.stdout),
        "icons": icons,
        "theme": theme,
        "lang": runtime.lang,
        "glyph_widths": glyph_widths,
        "bidi": _collect_bidi(env, lang),
    }


def _collect_bidi(env, lang="en"):
    """Who puts right-to-left text in order, and what to change if it
    reads backwards in this terminal."""
    from linecast.terminal import bidi as _bidi
    mode = _bidi.bidi_mode(env)
    if mode == "off":
        return ds("bidi_off", lang)
    if mode == "terminal":
        known = None if env.get("LINECAST_BIDI") else _bidi.orders_text_itself(env)
        if known is None:
            text = ds("bidi_terminal_set", lang)
        else:
            text = ds("bidi_terminal_known", lang, terminal=known)
        if known in _bidi.MISPLACES_TEXT:
            return text + ds("joiner", lang) + ds("bidi_misplaces", lang, terminal=known)
        return text + ds("joiner", lang) + ds("bidi_reads_backwards", lang)
    text = ds("bidi_linecast", lang)
    if env.get("TMUX"):
        text += ds("joiner", lang) + ds("bidi_tmux", lang)
    return text


def _collect_glyph_widths(lang="en"):
    """How wide the terminal draws the glyphs linecast lays its rows out from."""
    from linecast.terminal.textwidth import (calibrate_from_terminal, measured_widths,
                                     probe_glyphs, visible_len)
    calibrate_from_terminal()
    cells = "  ".join(f"{text} {visible_len(text)}" for _name, text in probe_glyphs())
    if measured_widths():
        return f"{cells}  ({ds('glyphs_measured', lang)})"
    return f"{cells}  ({ds('glyphs_assumed', lang)})"


def _is_tty(stream):
    try:
        return bool(stream.isatty())
    except Exception:
        return False


def _collect_preferences(lang="en"):
    from linecast._config import SETTING, saved_location
    from linecast._location import own_country
    from linecast._runtime import (
        resolve_clock, resolve_dewpoint, resolve_units, resolve_week_start)
    env = os.environ
    country = own_country()

    def units(legacy_env):
        value, source = resolve_units(None, env, legacy_env, country)
        if source == "auto" and country:
            source = f"auto: {country}"
        return value, source

    weather, weather_source = units("WEATHER_UNITS")
    tides, tides_source = units("TIDES_UNITS")
    clock, clock_source = resolve_clock(None, env, country)
    week, week_source = resolve_week_start(None, env, country)
    if week_source == "auto" and country:
        week_source = f"auto: {country}"
    dewpoint, dewpoint_source = resolve_dewpoint(None, env)
    var = SETTING["location"].env
    override = env.get(var, "").strip()
    loc = saved_location()
    if override:
        location, location_source = "(set)", var
    elif loc is not None:
        location, location_source = "(set)", "config"
    else:
        location, location_source = ds("location_auto", lang), "auto"
    from linecast._runtime import resolve_lang, resolve_wind_units
    language, language_source = resolve_lang(None, env)
    wind, wind_source = resolve_wind_units(None, env, weather == "metric", language)
    if wind_source == "auto":
        wind_source = f"auto: {weather}, {language}"
    from linecast.astro.calendars.lunisolar import resolve_calendar
    from linecast.astro.hours import resolve_hours
    from linecast.sky.catalogue import resolve_culture

    def in_force(resolver):
        """What the resolver picks with no flag, "none" for none, and
        where it came from, naming the language where that chose."""
        value, source = resolver(None, language)
        if source == "auto" and value:
            source = f"auto: {language}"
        return value or "none", source

    calendar, calendar_source = in_force(resolve_calendar)
    culture, culture_source = in_force(resolve_culture)
    hours, hours_source = in_force(resolve_hours)
    from linecast.terminal.bidi import resolve_digits
    from linecast.astro.calendars.civil import SOLAR_HIJRI, resolve_dates
    dates, dates_source = resolve_dates(language, env)
    dates = "solar-hijri" if dates == SOLAR_HIJRI else "gregorian"
    digits, digits_source = resolve_digits(language, env)
    return {
        "units": weather,
        "units_source": weather_source,
        "tides_units": tides,
        "tides_units_source": tides_source,
        "wind": wind,
        "wind_source": wind_source,
        "clock": f"{clock}-hour",
        "clock_source": clock_source,
        "dewpoint": dewpoint,
        "dewpoint_source": dewpoint_source,
        "week": week,
        "week_source": week_source,
        "location": location,
        "location_source": location_source,
        "language": language,
        "language_source": language_source,
        "calendar": calendar,
        "calendar_source": calendar_source,
        "culture": culture,
        "culture_source": culture_source,
        "hours": hours,
        "hours_source": hours_source,
        "dates": dates,
        "dates_source": dates_source,
        "digits": digits,
        "digits_source": digits_source,
    }


def _collect_environment():
    """Every variable linecast reads that is set, secrets as "(set)" and
    any URL -- a proxy, an override, whatever else has a scheme --
    without its userinfo or query."""
    from linecast._http import redact_url
    shown = {}
    for name in sorted(os.environ):
        value = os.environ[name]
        low = name.lower()
        if not (_ENV_NAMES.match(name) or low.endswith("_proxy")):
            continue
        if any(word in name.upper() for word in _SECRET_WORDS):
            shown[name] = "(set)"
        elif (low.endswith(("_proxy", "_url")) and low != "no_proxy") or "://" in value:
            shown[name] = redact_url(value)
        else:
            shown[name] = value
    return shown


def collect(offline=False, lang="en"):
    """The whole report as one dict; the keys are the JSON contract.
    The phrases that explain a value are in *lang*, English for --json."""
    from linecast import __version__
    newest = (lambda: None) if offline else _ask_pypi()
    report = {
        "linecast": {
            "version": __version__,
            "pypi_version": None,
            "python": platform.python_version(),
            "platform": sys.platform,
            "machine": platform.machine(),
            "temporary_install": bool(os.environ.get("LINECAST_TEMP")),
        },
        "paths": _collect_paths(),
        "terminal": _collect_terminal(lang),
        "preferences": _collect_preferences(lang),
        "environment": _collect_environment(),
        "providers": None if offline else probe_all(providers()),
        "tidecheck_budget": _tidecheck_budget(),
    }
    report["linecast"]["pypi_version"] = newest()
    return report


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------
def _section(title, rows):
    from linecast.terminal.textwidth import pad, visible_len
    width = max((visible_len(label) for label, _ in rows), default=0)
    lines = [title]
    for label, value in rows:
        lines.append(f"  {pad(label, width)}  {value}")
    return lines


def render(report, lang="en"):
    """The report as aligned plain text, its titles, labels and phrases
    in *lang*."""
    def say(key, /, **kwargs):
        return ds(key, lang, **kwargs)

    lc = report["linecast"]
    paths = report["paths"]
    term = report["terminal"]
    prefs = report["preferences"]
    # PyPI's newest beside the running one, the same or not: its being
    # there says the question was asked
    newest = f" (PyPI: {lc['pypi_version']})" if lc.get("pypi_version") else ""
    rows = [
        (say("version"), lc["version"] + newest),
        ("python", lc["python"]),
        (say("platform"), f"{lc['platform']} {lc['machine']}"),
    ]
    if lc["temporary_install"]:
        rows.append((say("install"), say("install_temporary")))
    out = _section("linecast", rows)

    if paths["settings_exists"]:
        keys = ", ".join([*paths["settings_keys"],
                          *(say("settings_ignored", name=key)
                            for key in paths["settings_ignored"])])
        keys = keys or say("settings_no_keys")
        settings = f"{paths['settings_file']}  ({say('settings_exists', keys=keys)})"
    else:
        settings = f"{paths['settings_file']}  ({say('not_created')})"
    if paths["cache_exists"]:
        from linecast.maps.style import fmt_whole
        count = fmt_whole(paths["cache_files"], lang)
        if not paths["cache_count_complete"]:
            count = say("more_than", count=count)
        state = counted(DOCTOR, "cache_exists", lang, paths["cache_files"],
                        count=count, size=_human(paths["cache_bytes"], lang))
    else:
        state = say("not_created")
    if paths["cache_writable"]:
        state += say("joiner") + say("cache_writable")
    else:
        state += say("joiner") + say("cache_not_writable", reason=paths["cache_writable_reason"])
    cache = f"{paths['cache_dir']}  ({state})"
    rows = [(say("settings"), settings), (say("cache"), cache)]
    if paths["cache_exists"] and paths["maps_cache_bytes"]:
        rows.append((say("map_tiles"),
                     say("map_tiles_size", size=_human(paths["maps_cache_bytes"], lang),
                         cap=_human(paths["maps_cache_limit"], lang))))
    if paths["cache_legacy_location"]:
        rows.append(("", say("cache_legacy")))
    out += [""] + _section(say("paths"), rows)

    size = (f"{term['columns']}x{term['lines']}" if term["columns"]
            else say("size_unknown"))
    unset = f"({say('unset')})"
    rows = [
        ("TERM", term["term"] or unset),
        ("COLORTERM", term["colorterm"] or unset),
        (say("color"), term["color_mode"]
         + ("" if term["stdout_tty"] else f" ({say('not_tty')})")),
        (say("size"), size),
        (say("icons"), term["icons"]),
        # one glyph from each set; whichever renders as a box is missing
        (say("glyph_check"), "nerd \U000F0599  emoji ☀️  plain ☀"),
        # the columns each of those takes, which is what rows are laid
        # out from: a glyph drawn wider than this wraps the row it is on
        (say("glyph_width"), term.get("glyph_widths", "")),
        (say("theme"), term["theme"]),
        (say("right_to_left"), term.get("bidi", "")),
        # joined letters read from the right; boxes mean the font has no
        # Arabic or Hebrew, and a monospace one such as Vazir Code does
        (say("script_check"), "سلام · שלום"),
    ]
    out += [""] + _section(say("terminal"), rows)

    units = f"{prefs['units']} ({prefs['units_source']})"
    if (prefs["tides_units"], prefs["tides_units_source"]) != (
            prefs["units"], prefs["units_source"]):
        units += say("joiner") + say("tides_units", units=prefs["tides_units"],
                            source=prefs["tides_units_source"])
    # The words among the values, as the settings commands say them;
    # --json keeps "24-hour", "(set)" and "flag"
    clock = cs("clock_value", lang, n=prefs["clock"].removesuffix("-hour"))
    location = f"({say('set')})" if prefs["location"] == "(set)" else prefs["location"]
    language_source = ("--lang" if prefs["language_source"] == "flag"
                       else prefs["language_source"])
    # The wind's default is tagged as `linecast wind` tags it, in a
    # language with words for it; English keeps "auto: imperial, en"
    wind_source = prefs["wind_source"]
    if wind_source.startswith("auto:") and own("wind_auto_tag", lang):
        wind_source = cs("wind_auto_tag", lang, units=prefs["units"], code=prefs["language"])
    rows = [
        (say("units"), units),
        (say("wind"), f"{prefs['wind']} ({wind_source})"),
        (say("clock"), f"{clock} ({prefs['clock_source']})"),
        (say("dewpoint"), f"{prefs['dewpoint']} ({prefs['dewpoint_source']})"),
        (say("week"), f"{prefs['week']} ({prefs['week_source']})"),
        (say("dates"), f"{prefs['dates']} ({prefs['dates_source']})"),
        (say("digits"), f"{prefs['digits']} ({prefs['digits_source']})"),
        (say("location"), location
         + ("" if prefs["location_source"] == "auto"
            else f" ({prefs['location_source']})")),
        (say("language"), f"{prefs['language']} ({language_source})"),
        (say("calendar"), f"{prefs['calendar']} ({prefs['calendar_source']})"),
        (say("culture"), f"{prefs['culture']} ({prefs['culture_source']})"),
        (say("hours"), f"{prefs['hours']} ({prefs['hours_source']})"),
    ]
    out += [""] + _section(say("preferences"), rows)

    env = report["environment"]
    out += ["", say("environment")]
    if env:
        out += [f"  {name}={value}" for name, value in env.items()]
    else:
        out.append(f"  ({say('nothing_set')})")

    hosts = report["providers"]
    out += ["", say("providers")]
    if hosts is None:
        out.append(f"  {say('providers_skipped')}")
    else:
        width = max(len(h["name"]) for h in hosts)
        hwidth = max(len(h["host"] or "") for h in hosts)
        for h in hosts:
            out.append(f"  {h['name']:<{width}}  {h['host'] or '':<{hwidth}}  {h['status']}")
    if report.get("tidecheck_budget"):
        out.append(f"  {report['tidecheck_budget']}")
    return "\n".join(out)


@exits_on_user_error
def main():
    args = doctor_parser().parse_args()
    if args.debug:
        set_debug(True)
    if args.json_mode:
        print(json.dumps(collect(offline=args.offline), ensure_ascii=False, indent=2))
    else:
        from linecast._commands import say
        from linecast._runtime import cli_lang
        lang = cli_lang()
        say(render(collect(offline=args.offline, lang=lang), lang), lang)


if __name__ == "__main__":
    main()
