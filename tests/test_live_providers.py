"""Live checks against every provider linecast talks to.

These are the tests that say whether the world still answers: each one
makes a real request and runs the reply through the same code the
commands use, so an outage and a changed feed both show up as a failed
test naming the provider.  They are marked integration, which the
conftest network guard honours, and the ordinary suite leaves them
out; .github/workflows/live.yml runs them once a day and opens an
issue when one fails two days running.  Run them by hand with

    pytest tests/test_live_providers.py -m integration

Most fetchers absorb a failure and hand back a fallback, so a dead
feed can look like a quiet day.  The `failures` fixture turns --debug
on and reads the "<provider>: <operation> failed" lines that
log_failure writes, and every test asserts there were none.

A file its provider has stopped writing fails in neither way: it
answers, in the right shape, with old news.  Where an answer says when
it was written, or what time it is for, a test asks that too.

CHECKED, at the end, names the test for each module that talks to a
provider; test_live_coverage.py, in the ordinary suite, fails when a
module is missing from it.

TideCheck needs a key.  The conftest scrubs LINECAST_TIDECHECK_KEY so
no test can lean on the user's; the live test reads
LINECAST_LIVE_TIDECHECK_KEY instead and skips when it is unset.
"""

import os
import re
from datetime import date, datetime, timedelta, timezone

import pytest

from linecast.weather.alert_feeds import _METEOALARM_SLUGS

pytestmark = pytest.mark.integration

PORTLAND = (43.66, -70.25)          # Portland, Maine: NOAA tides, NWS alerts
HALIFAX = (44.65, -63.57)           # CHS tides, ECCC alerts
BRISBANE = (-27.47, 153.03)         # Queensland tides
HONG_KONG = (22.28, 114.16)         # HKO tides and warnings
VANCOUVER = (49.29, -123.11)        # a CHS gauge still reporting; Halifax's stopped in 2025
TOKYO = (35.65, 139.77)             # JMA tide tables and gauge
BERGEN = (60.398, 5.320)            # Kartverket tides, at its Bergen gauge
PORTLAND_BBOX = (-70.35, 43.60, -70.15, 43.72)   # west, south, east, north
MANHATTAN_BBOX = (-74.02, 40.70, -73.93, 40.80)


@pytest.fixture
def failures(capfd):
    """Switch --debug on for the test and return a callable that lists
    the absorbed failures logged so far."""
    from linecast._log import set_debug
    set_debug(True)

    def collect():
        err = capfd.readouterr().err
        return [line for line in err.splitlines() if " failed" in line]

    yield collect
    set_debug(False)


def _over_cap(line):
    """Whether a logged failure is only a MeteoAlarm JSON feed over the
    cap. The runtime then reads the country's Atom feed, so the line
    says which feed answered, not that none did."""
    return "MeteoAlarm JSON feed failed" in line and "exceeds cap" in line


def _age(when):
    """How long ago an aware datetime, an ISO 8601 text with an offset,
    or a Unix time was. Negative for one to come."""
    from linecast._timefmt import from_iso
    if isinstance(when, (int, float)):
        when = datetime.fromtimestamp(when, timezone.utc)
    elif isinstance(when, str):
        when = from_iso(when)
    return datetime.now(timezone.utc) - when


def _open_meteo_age(data, text):
    """The age of a local time in an Open-Meteo answer."""
    zone = timezone(timedelta(seconds=data["utc_offset_seconds"]))
    return _age(datetime.fromisoformat(text).replace(tzinfo=zone))


def _today_span():
    today = date.today()
    return today, today + timedelta(days=1)


def _last_month():
    """The first and last day of the month before this one."""
    last = date.today().replace(day=1) - timedelta(days=1)
    return last.replace(day=1), last


# ---------------------------------------------------------------------------
# Open-Meteo
# ---------------------------------------------------------------------------
def test_open_meteo_forecast(failures):
    from linecast.weather.forecast import fetch_forecast
    data = fetch_forecast(*PORTLAND)
    assert failures() == []
    assert data is not None
    assert data["current"]["temperature_2m"] is not None
    assert len(data["hourly"]["temperature_2m"]) >= 24 * 7
    assert len(data["daily"]["sunrise"]) >= 7
    assert _open_meteo_age(data, data["current"]["time"]) < timedelta(hours=2)
    # the whole week has numbers in it, not only the hours to come
    assert sum(t is not None for t in data["hourly"]["temperature_2m"]) >= 24 * 7


def test_open_meteo_geocoder(failures):
    from linecast._geocode import geocode_first
    hit = geocode_first("Westbrook, Maine")
    assert failures() == []
    assert hit is not None
    lat, lng, label = hit
    assert 43 < lat < 44 and -71 < lng < -70
    assert "Westbrook" in label


def test_open_meteo_air_quality(failures):
    from linecast.weather.air import fetch_aqi
    data = fetch_aqi(*PORTLAND)
    assert failures() == []
    assert data is not None
    assert data["current"]["us_aqi"] is not None
    assert _open_meteo_age(data, data["current"]["time"]) < timedelta(hours=3)


def test_open_meteo_marine(failures):
    from linecast.tides.marine import fetch_marine, parse_marine_current
    data = fetch_marine(43.55, -70.05)   # a few miles off Cape Elizabeth
    assert failures() == []
    current = parse_marine_current(data)
    assert current is not None
    assert current["wave_height"] is not None
    # it gives the hour nearest now, however far off that is
    assert _open_meteo_age(data, data["hourly"]["time"][0]) < timedelta(days=1, hours=2)
    assert _open_meteo_age(data, data["hourly"]["time"][-1]) < timedelta(0)


def test_open_meteo_archive(failures):
    from linecast.weather.historical import fetch_historical
    averages = fetch_historical(*PORTLAND, date.today())
    assert failures() == []
    assert averages is not None
    assert averages.years == 10
    assert averages.avg_high > averages.avg_low


def test_open_meteo_recent_hours(failures):
    """The month view's last week, which the archive has not reached."""
    from linecast.weather.hourly_history import read_recent
    data = read_recent(*PORTLAND, date.today())
    assert failures() == []
    held = [t for t, v in zip(data["hourly"]["time"], data["hourly"]["temperature_2m"])
            if v is not None]
    assert _age(held[0]) > timedelta(days=6) and _age(held[-1]) < timedelta(hours=1)


def test_open_meteo_radar_layers(failures):
    """The temperature, wind and sea over the radar."""
    from linecast.radar.layers import fetch_field, fetch_sea
    field = fetch_field(PORTLAND_BBOX)
    sea = fetch_sea((-70.0, 43.0, -69.0, 43.6))
    assert failures() == []
    now = datetime.now(timezone.utc)
    nearest = field.times[field.nearest_time_idx(now)]
    assert abs(now - nearest) <= timedelta(hours=1)
    # an hour with no number is read as 0.0, so a feed of nulls is all zeros
    assert any(any(point) for point in field.temp)
    assert any(any(point) for point in field.u)
    assert any(t is not None for t in sea.temp)


def test_open_meteo_timezone(failures):
    from linecast._location import place_tzinfo
    zone = place_tzinfo(*PORTLAND)
    assert failures() == []
    assert str(zone) == "America/New_York"


# ---------------------------------------------------------------------------
# Measured, not modeled
# ---------------------------------------------------------------------------
def test_metar_observation(failures):
    """The sky over a station, and what its gauge caught in a day.
    fetch_observation passes over a report more than 90 minutes old."""
    from linecast.weather.observed import (fetch_observation, fetch_station_history,
                                            fetch_station_precipitation)
    seen = fetch_observation(40.64, -73.78)     # JFK, with others in reach
    assert failures() == []
    assert seen, "no recent report from any station around New York"
    history = fetch_station_history(seen["station"])
    fetch_station_precipitation(seen)
    assert failures() == []
    assert len(history) >= 20, f"{seen['station']}: {len(history)} reports in a day"


def test_canada_aqhi(failures):
    """Toronto's community index; a number too old to give is None, and
    the view would then compute one without saying so."""
    from linecast.weather.air import fetch_canada_aqhi
    report = fetch_canada_aqhi(43.65, -79.38)
    assert failures() == []
    assert report, "no current AQHI within reach of Toronto"
    assert report["kind"] == "observed"


def test_noaa_water_temperature(failures):
    """Any of a few stations with a sensor: one may be down for weeks.
    A reading more than three hours old comes back as None."""
    from linecast.tides.noaa import fetch_water_temperature
    read = [fetch_water_temperature(s) for s in ("8418150", "8454000", "8518750", "8638610")]
    assert failures() == []
    assert any(c is not None and -3 < c < 40 for c in read), read


def test_open_meteo_tides(failures):
    from linecast.tides.openmeteo import (fetch_hilo_range_openmeteo,
                                           fetch_station_metadata_openmeteo,
                                           make_station_id)
    station = make_station_id(*PORTLAND)
    meta = fetch_station_metadata_openmeteo(station)
    hilo = fetch_hilo_range_openmeteo(station, *_today_span(), timezone.utc)
    assert failures() == []
    assert meta is not None
    assert len(hilo) >= 3
    assert {t for _, _, t in hilo} <= {"H", "L"}


# ---------------------------------------------------------------------------
# Location
# ---------------------------------------------------------------------------
def test_ipinfo_geolocation(failures):
    from linecast._location import get_location
    lat, lng, country = get_location()
    assert failures() == []
    assert lat is not None and lng is not None
    assert len(country or "") == 2


@pytest.mark.parametrize("provider", ["ipwho.is", "GeoJS"])
def test_geolocation_fallbacks(failures, provider):
    # the second and third opinions, asked directly: get_location would
    # only reach them with ipinfo down
    from linecast._http import fetch_json
    from linecast._location import PROVIDERS
    _name, url, parse = next(p for p in PROVIDERS if p[0] == provider)
    lat, lng, country = parse(
        fetch_json(url, headers={"Accept": "application/json"}, timeout=10))
    assert failures() == []
    assert -90 <= lat <= 90 and -180 <= lng <= 180
    assert len(country) == 2


def test_photon_geocoder_fallback(failures):
    # the geocoder's second source, asked directly: _geocode_query would
    # only reach it with Open-Meteo down
    from linecast._geocode import photon_query
    results = photon_query("Westbrook, Maine")
    assert failures() == []
    assert any(r["admin1"] == "Maine" and r["country_code"] == "US"
               for r in results)


def test_nominatim_reverse(failures):
    from linecast._geocode import reverse_geocode
    name, country, address = reverse_geocode(*PORTLAND)
    assert failures() == []
    assert country == "US"
    assert name
    assert address.get("country_code") == "us"


# ---------------------------------------------------------------------------
# Alerts, one feed per country the router knows
# ---------------------------------------------------------------------------
ALERT_FEEDS = [
    ("US", PORTLAND, "NWS"),
    ("CA", HALIFAX, "Environment Canada"),
    ("DE", (52.52, 13.40), "Bright Sky"),
    ("NO", (59.91, 10.75), "MET Norway"),
    ("IE", (53.35, -6.26), "Met Éireann"),
    ("JP", (35.68, 139.69), "JMA"),
    ("HK", HONG_KONG, "HKO"),
    ("CN", (39.90, 116.40), "CMA"),
    ("NL", (52.37, 4.90), "MeteoAlarm"),
    ("AU", (-37.81, 144.96), "Bureau of Meteorology"),
    ("NZ", (-36.85, 174.76), "MetService"),
    ("IN", (28.61, 77.21), "SACHET"),
]


@pytest.mark.parametrize("country, point, provider", ALERT_FEEDS,
                         ids=[f[2] for f in ALERT_FEEDS])
def test_alerts(failures, country, point, provider):
    from linecast.weather.alert_feeds import fetch_alerts
    alerts = fetch_alerts(*point, country_code=country, address={})
    assert [f for f in failures() if not _over_cap(f)] == [], provider
    assert alerts.status == "ok", f"{provider}: {alerts.status} as of {alerts.fetched_at}"
    for alert in alerts:
        assert alert.get("event") or alert.get("headline"), alert


# ---------------------------------------------------------------------------
# Alerts: the feeds are still being written
# ---------------------------------------------------------------------------
# JMA moved its warnings to a new file on 28 May 2026 and left the old
# one up, so it went on answering with that day's warnings, and every
# check above passed for seven months (#186). These ask how old the
# newest entry is. The feeds here cover enough ground that something is
# always being issued. The services asked by the point can be quiet
# there for weeks, so NATIONAL_FEEDS asks them for the whole country.
# MeteoAlarm's and the Bureau of Meteorology's are asked further down.
# Hong Kong's answer in fair weather is {}, which says nothing of when;
# it is held against the Observatory's own current report.


def _jma_times(data):
    # a list of reports; one report alone in the file JMA left behind
    for report in data if isinstance(data, list) else [data]:
        yield report.get("reportDatetime")


def _cma_times(data):
    from linecast.weather.alert_feeds.cma import _parse_cma_issuetime
    body = data["data"]
    for entry in (body.get("provinceAlarms") or []) + body["page"]["list"]:
        issued = _parse_cma_issuetime(entry.get("issuetime"))
        yield issued and f"{issued}+08:00"


def _sachet_times(data):
    from linecast.weather.alert_feeds.sachet import _sachet_datetime
    for entry in data:
        yield _sachet_datetime(entry.get("effective_start_time"))


# provider: (module, the parser its raw answer goes to, the times in
# that answer, the points to ask for, the most days between entries).
# JMA's files are one to an office: four, from Hokkaido to Okinawa. Its
# river file is not timed here: it is empty when no river is high.
WRITTEN_FEEDS = {
    "JMA": ("jma", "_parse_jma", _jma_times,
            [(43.06, 141.35), (35.68, 139.69), (31.60, 130.56), (26.21, 127.68)], 7),
    "CMA": ("cma", "_parse_cma_data", _cma_times, [(39.90, 116.40)], 3),
    # a point at sea, so that no alert's own file is fetched
    "SACHET": ("sachet", "_sachet_feed", _sachet_times, [(0.0, 60.0)], 3),
}


def newest_entry(provider, monkeypatch, tmp_path):
    """The latest time in what the runtime reads from a provider, or
    None when it holds none."""
    from importlib import import_module
    from linecast._timefmt import from_iso
    name, parser, times, points, _days = WRITTEN_FEEDS[provider]
    feed = import_module(f"linecast.weather.alert_feeds.{name}")
    parse, answers = getattr(feed, parser), []

    def recorded(data, *args, **kwargs):
        answers.append(data)
        return parse(data, *args, **kwargs)

    monkeypatch.setattr(feed, parser, recorded)
    # only parsed alerts are cached, so a cached answer would show no times
    monkeypatch.setenv("LINECAST_CACHE_DIR", str(tmp_path))
    for point in points:
        feed.fetch(*point, address={})
    return max((from_iso(t) for data in answers for t in times(data) if t), default=None)


@pytest.mark.parametrize("provider", WRITTEN_FEEDS)
def test_alert_feed_is_still_written(failures, monkeypatch, tmp_path, provider):
    newest = newest_entry(provider, monkeypatch, tmp_path)
    assert failures() == []
    assert newest, f"{provider}: no entry says when it was issued"
    days = WRITTEN_FEEDS[provider][-1]
    assert datetime.now(timezone.utc) - newest < timedelta(days=days), (
        f"{provider}: nothing new since {newest.isoformat()}")


def _newest(times):
    return max((t for t in times if t), key=lambda t: -_age(t), default=None)


# provider: (the service the runtime asks, without the point; the times
# in its answer; the most days since the newest). The limits are loose:
# a feed that has stopped passes them within two weeks, and none was
# more than half a day old when they were set, in December 2026.
NATIONAL_FEEDS = {
    "NWS": ("https://api.weather.gov/alerts/active?status=actual",
            lambda data: [f["properties"].get("sent") for f in data["features"]], 1),
    "Environment Canada": (
        "https://api.weather.gc.ca/collections/weather-alerts/items?f=json&limit=1000",
        lambda data: [f["properties"].get("publication_datetime")
                      for f in data["features"]], 5),
    "Bright Sky": ("https://api.brightsky.dev/alerts",
                   lambda data: [a.get("effective") for a in data["alerts"]], 10),
    "MET Norway": ("https://api.met.no/weatherapi/metalerts/2.0/current.json",
                   lambda data: [data.get("lastChange")], 14),
}


@pytest.mark.parametrize("provider", NATIONAL_FEEDS)
def test_national_alert_feed_is_still_written(provider):
    from linecast._http import fetch_json
    url, times, days = NATIONAL_FEEDS[provider]
    newest = _newest(times(fetch_json(url, timeout=30)))
    if provider == "Bright Sky" and newest is None:
        pytest.skip("nothing in force anywhere in Germany")
    assert newest, f"{provider}: no entry says when it was issued"
    assert _age(newest) < timedelta(days=days), f"{provider}: nothing new since {newest}"


def test_cma_list_is_whole():
    """The list says how many warnings it holds; the page asked for must
    hold them all, as the ones left out are in force and go unsaid."""
    from linecast._http import fetch_json
    from linecast.weather.alert_feeds.cma import _CMA_URL
    page = fetch_json(_CMA_URL, timeout=20)["data"]["page"]
    assert page["count"] == len(page["list"])


def test_cma_kinds_have_names():
    """A kind with no name is shown in Chinese to everyone. A province
    may coin one for the day, so a few are let by."""
    from linecast._http import fetch_json
    from linecast.weather.alert_feeds import cma
    page = fetch_json(cma._CMA_URL, timeout=20)["data"]["page"]
    kinds = [m.group(1) for e in page["list"]
             if (m := re.search("发布(.+?)[红橙黄蓝]色预警", e.get("title") or ""))]
    assert kinds
    unnamed = [kind for kind in kinds if kind not in cma._CMA_WARNING_NAMES]
    assert len(unnamed) <= len(kinds) / 20, sorted(set(unnamed))


def test_hko_warnings_match_the_current_report():
    """The Observatory's current weather report is timed, and lists the
    warnings in force in words. When it has any, the warnings feed must
    too, and linecast must know at least one of their kinds."""
    from linecast._http import fetch_json
    from linecast.weather.alert_feeds import hko
    report = fetch_json("https://data.weather.gov.hk/weatherAPI/opendata/"
                        "weather.php?dataType=rhrread&lang=en", timeout=15)
    assert _age(report["updateTime"]) < timedelta(hours=3), report["updateTime"]
    warnings = fetch_json(hko.HKO_WARNINGS_URL.format(lang="en"), timeout=15)
    if report["warningMessage"]:
        assert hko._parse_hko_warnsum(warnings), (report["warningMessage"], warnings)


def test_met_eireann_warnings_are_not_all_over():
    """Ireland can be quiet for weeks, so an empty answer passes. One
    that holds only warnings that ended days ago has stopped."""
    from linecast._http import fetch_json
    from linecast.weather.alert_feeds import _alert_expiry
    from linecast.weather.alert_feeds.meteireann import _parse_meteireann
    data = fetch_json("https://prodapi.metweb.ie/warnings", timeout=15)
    assert "national" in data["warnings"]
    ends = [_alert_expiry(a) for a in _parse_meteireann(data, "")]
    assert not ends or any(end is None or _age(end) < timedelta(days=2) for end in ends), ends


def test_metservice_feed_is_still_written():
    """The feed says when it was made, with or without warnings in it."""
    from email.utils import parsedate_to_datetime
    from xml.etree import ElementTree
    from linecast._http import fetch_bytes
    from linecast.weather.alert_feeds.metservice import _METSERVICE_FEED_URL
    root = ElementTree.fromstring(fetch_bytes(_METSERVICE_FEED_URL, timeout=15))
    made = parsedate_to_datetime(root.findtext("channel/pubDate"))
    assert _age(made) < timedelta(days=1), f"made {made}"


def test_sachet_alert_files(failures):
    """An alert's own CAP file, asked for from the middle of the alert
    that has the longest to run."""
    from linecast._http import fetch_json
    from linecast.weather.alert_feeds import sachet
    entries = [e for e in fetch_json(sachet._SACHET_FEED_URL, timeout=20)
               if e.get("identifier") and sachet._sachet_datetime(e.get("effective_end_time"))]
    assert entries
    entry = min(entries, key=lambda e: _age(sachet._sachet_datetime(e["effective_end_time"])))
    alert = sachet._sachet_alert_from_cap(entry, "en")
    assert failures() == []
    assert alert and alert["event"] and alert["expires"]


# MeteoAlarm's feeds keep a warning for about six days past its end, so
# a country with nothing in force has a feed that empties. One that
# holds only warnings older than that has stopped.
_METEOALARM_KEPT = timedelta(days=10)


def meteoalarm_stopped(feed, now):
    """When the last warning in a MeteoAlarm feed ended, if that is too
    long ago for the feed to be still written; None for a live feed."""
    from linecast.weather.alert_feeds import _alert_expiry
    ends = [end for w in feed.get("warnings", [])
            for info in w.get("alert", {}).get("info", [])
            if (end := _alert_expiry(info))]
    return max(ends) if ends and now - max(ends) > _METEOALARM_KEPT else None


# ---------------------------------------------------------------------------
# MeteoAlarm: every feed's warnings can still be placed
# ---------------------------------------------------------------------------
# A warning with no CAP polygon is matched by a geocode against the
# region file baked into the wheel, and that file only knows the codes
# the feeds filed when it was baked. A feed that moves to a new NUTS
# edition, or starts filing a code type the file lacks, would fall back
# to matching on the area name without a word; this asks every feed,
# every day, whether the file still places all of it.


@pytest.mark.parametrize("country, slug", sorted(_METEOALARM_SLUGS.items()),
                         ids=sorted(_METEOALARM_SLUGS))
def test_meteoalarm_feed_is_placed(failures, country, slug):
    from linecast.weather.alert_feeds.meteoalarm import _fetch_feed, _region_keys
    from linecast.weather.alert_feeds.cap import cap_polygons
    # as the runtime reads it: a JSON feed over the cap gives way to the
    # Atom feed, which says so in the log and is no failure
    feed = _fetch_feed(slug, 15)
    assert [f for f in failures() if not _over_cap(f)] == []
    stopped = meteoalarm_stopped(feed, datetime.now(timezone.utc))
    assert not stopped, f"{country}: the last warning in the feed ended {stopped}"
    unplaced = {}
    for w in feed.get("warnings", []):
        for info in w.get("alert", {}).get("info", []):
            for area in info.get("area", []):
                if cap_polygons(area) or _region_keys([area]):
                    continue
                codes = " ".join(f"{g.get('valueName')}/{g.get('value')}"
                                 for g in area.get("geocode") or []) or "(no geocode)"
                unplaced[codes] = unplaced.get(codes, 0) + 1
    assert not unplaced, (
        f"{country}: {sum(unplaced.values())} areas the region file cannot place: "
        + "; ".join(f"{n} x [{codes}]" for codes, n in sorted(unplaced.items())[:12]))


# ---------------------------------------------------------------------------
# Bureau of Meteorology: every land warning can still be placed
# ---------------------------------------------------------------------------
# A warning is placed by the district codes of the forecast location
# nearest the point. A district the table no longer carries, or a land
# warning filed under a code of a new kind, would never be shown; this
# asks, of the warnings in force, whether the table still knows every
# forecast and fire weather district they name. Marine, flood and
# tsunami warnings are filed by zone and catchment, and are not placed.

# Districts the Bureau's forecast locations leave empty, so no point
# resolves to them and a warning for one alone is never shown. Known,
# and left alone: NT_FW016 is Simpson East, in the Simpson Desert.
_BOM_EMPTY_DISTRICTS = {"NT_FW016"}


def test_bom_warnings_are_placed(failures):
    from ftplib import FTP
    from xml.etree import ElementTree
    from linecast.weather.alert_feeds import bom
    from linecast.weather.alert_feeds.cap import local_tag
    locations = bom._locations(15)
    assert failures() == [] and locations
    known = {code for _lat, _lng, codes in locations for code in codes.split()}
    known |= _BOM_EMPTY_DISTRICTS
    unknown, sent = set(), []
    with FTP(bom._FTP_HOST, timeout=15) as ftp:
        ftp.login()
        names = ftp.nlst(f"{bom._WARNINGS_DIR}*.cap.xml")
        for name in names:
            root = ElementTree.fromstring(bom._retrieve(ftp, name, bom._CAP_BYTES))
            sent += [el.text for el in root if local_tag(el.tag) == "sent"]
            for el in root.iter():
                if local_tag(el.tag) == "value" and (el.text or "").count("_") == 1:
                    code = el.text.strip()
                    if code.split("_")[1][:2] in ("PW", "FW") and code not in known:
                        unknown.add(f"{code} ({name.rsplit('/', 1)[-1]})")
    assert not unknown, f"districts the forecast locations do not carry: {sorted(unknown)}"
    newest = _newest(sent)
    assert newest, "no warnings anywhere in Australia, or none says when it was sent"
    assert _age(newest) < timedelta(days=5), f"nothing new since {newest}"


# ---------------------------------------------------------------------------
# Tides
# ---------------------------------------------------------------------------
def _check_hilo(hilo):
    assert len(hilo) >= 4       # today's and tomorrow's
    assert all(isinstance(dt, datetime) for dt, _, _ in hilo)
    assert {t for _, _, t in hilo} <= {"H", "L"}


# Some services publish a year at a time. Three weeks ahead is far enough
# to hear of a missing year before it starts.
TIDES_AHEAD = [
    ("noaa", "fetch_hilo_range", PORTLAND),
    ("chs", "fetch_hilo_range_chs", HALIFAX),
    ("jma", "fetch_hilo_range_jma", TOKYO),
    ("hko", "fetch_hilo_range_hko", HONG_KONG),
    ("qld", "fetch_hilo_range_qld", BRISBANE),
    ("kartverket", "fetch_hilo_range_kartverket", BERGEN),
]


@pytest.mark.parametrize("name, fetch, point", TIDES_AHEAD, ids=[t[0] for t in TIDES_AHEAD])
def test_tides_three_weeks_ahead(failures, name, fetch, point):
    from importlib import import_module
    module = import_module(f"linecast.tides.{name}")
    if name == "noaa":
        station = "8418150"
    elif name == "kartverket":
        station = module.find_point_kartverket(*point)
    else:
        station, _name = getattr(module, f"find_nearest_station_{name}")(*point)
    day = date.today() + timedelta(days=21)
    hilo = getattr(module, fetch)(station, day, day + timedelta(days=1), timezone.utc)
    assert failures() == []
    assert len(hilo) >= 4, f"{len(hilo)} tides from {day}"


# Gauges with no place in GAUGE_COORDS, so never offered as the nearest,
# and gauges placed there that Queensland no longer predicts for.
_QLD_UNPLACED = {
    "Booby Island", "Bugatti Reef Outer", "Cairns Beacon C1", "Goods Island",
    "Half Tide Tug Harbour", "Leggatt Island", "No 2 Beacon Weipa", "Palm Cove",
    "Port Office Brisbane River", "Red Island Point Bamaga", "Skardon River Offshore",
}
_QLD_ENDED = {"Military Jetty Pumicestone Passage"}


def test_queensland_gauges(failures):
    """Every gauge listed is one linecast can place, and has the year
    that is on three weeks from now."""
    from linecast.tides.qld import fetch_all_stations_qld
    gauges = fetch_all_stations_qld()
    assert failures() == []
    year = str((date.today() + timedelta(days=21)).year)
    unplaced = {g["name"] for g in gauges if g["lat"] is None}
    ended = {g["name"] for g in gauges if g["lat"] is not None and year not in g["years"]}
    assert not unplaced - _QLD_UNPLACED, f"gauges with no place: {sorted(unplaced - _QLD_UNPLACED)}"
    assert not ended - _QLD_ENDED, f"gauges without {year}: {sorted(ended - _QLD_ENDED)}"


def test_noaa_tides(failures):
    from linecast.tides.noaa import fetch_hilo_range, fetch_station_metadata_noaa
    meta = fetch_station_metadata_noaa("8418150")
    hilo = fetch_hilo_range("8418150", *_today_span(), timezone.utc)
    assert failures() == []
    assert meta and "Portland" in meta.get("name", "")
    _check_hilo(hilo)


def test_noaa_gauge(failures):
    """What the year view's pen is drawn from: the verified highs and
    lows, the six-minute levels since, and the flood level."""
    from linecast.tides.noaa import fetch_flood_stage, fetch_observed_extremes
    today = date.today()
    # In its first weeks a year has few days behind it: ask for the last
    year = today.year if today.month > 2 else today.year - 1
    days = fetch_observed_extremes("8418150", year, today)
    flood = fetch_flood_stage("8418150")
    assert failures() == []
    assert len(days) > 30 and all(lo < hi for lo, hi in days.values())
    if year == today.year:
        # verified days from long ago, and preliminary ones from lately
        assert min(days) < today - timedelta(days=45)
        assert max(days) > today - timedelta(days=14)
    # Portland floods at 12.0 ft over MLLW
    assert flood is not None and 10 < flood < 14


def test_chs_tides(failures):
    from linecast.tides.chs import (fetch_hilo_range_chs, fetch_station_metadata_chs,
                                     find_nearest_station_chs)
    station, _name = find_nearest_station_chs(*HALIFAX)
    assert station, "no CHS station near Halifax"
    meta = fetch_station_metadata_chs(station)
    hilo = fetch_hilo_range_chs(station, *_today_span(), timezone.utc)
    assert failures() == []
    assert meta and meta.get("name")
    _check_hilo(hilo)


def test_chs_gauge(failures):
    """One month of what a gauge measured, and the holdings that say
    which months it has; a year would be a dozen paced requests."""
    from linecast._http import fetch_json
    from linecast.tides import chs
    station, _name = chs.find_nearest_station_chs(*VANCOUVER)
    assert station, "no CHS station near Vancouver"
    series = chs._series_id(station, "wlo")
    held = chs._holdings(fetch_json(f"{chs.CHS_BASE}/stations/{station}/holdings", timeout=10))
    first, last = _last_month()
    month = chs._observed_month(station, first, last, timezone.utc, True, fetch_json)
    assert failures() == []
    assert series and held.get(series), "the gauge has no water level series"
    assert month and month["to"] == last.isoformat()
    assert sum(v is not None for v in month["m"]) > len(month["m"]) / 2


def test_jma_tides(failures):
    from linecast.tides.jma import (fetch_hilo_range_jma, fetch_station_metadata_jma,
                                     find_nearest_station_jma)
    station, _name = find_nearest_station_jma(*TOKYO)
    assert station, "no JMA station near Tokyo"
    meta = fetch_station_metadata_jma(station)
    hilo = fetch_hilo_range_jma(station, *_today_span(), timezone.utc)
    assert failures() == []
    assert meta and meta.get("name")
    _check_hilo(hilo)


def test_jma_station_list_is_ours():
    """JMA lists its tide stations again each year. When one comes or
    goes, rerun scripts/build_jma_tide_stations.py."""
    from linecast._http import fetch_bytes
    from linecast.tides import jma
    page = fetch_bytes("https://www.data.jma.go.jp/kaiyou/db/tide/suisan/station.php",
                       timeout=20).decode("utf-8")
    listed = set()
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", page, flags=re.S):
        cells = [re.sub(r"<[^>]+>", "", c).strip()
                 for c in re.findall(r"<td[^>]*>(.*?)</td>", row, flags=re.S)]
        # a station's row opens with its number in the list, then its code
        if len(cells) > 4 and cells[0].isdigit():
            listed.add(cells[1])
    ours = {station[0] for station in jma._TABLE}
    assert listed == ours, f"new: {sorted(listed - ours)}, gone: {sorted(ours - listed)}"


def test_jma_gauge(failures):
    """A month of the gauge's heights, and the deviations that put them
    on the tide table's datum."""
    from linecast.tides import jma
    station, _name = jma.find_nearest_station_jma(*TOKYO)
    code = jma.station_code(station)
    assert code in jma.GAUGES
    first, _last = _last_month()
    predicted = jma._fetch_year(code, first.year)
    lines, final = jma._observed_month(code, first.year, first.month, date.today())
    offset = jma._datum_offset(code, first.year, first.month, final, lines, predicted)
    assert failures() == []
    assert predicted
    assert any(cm is not None for line in lines for cm in jma._hourly(line))
    assert offset is not None


def test_kartverket_tides(failures):
    from linecast.tides.kartverket import (fetch_hilo_range_kartverket,
                                            fetch_tides_range_kartverket,
                                            find_point_kartverket)
    station = find_point_kartverket(*BERGEN)
    assert station, "Kartverket predicts no tide at Bergen"
    hilo = fetch_hilo_range_kartverket(station, *_today_span(), timezone.utc)
    heights = fetch_tides_range_kartverket(station, *_today_span(), timezone.utc)
    assert failures() == []
    _check_hilo(hilo)
    assert len(heights) > 100       # ten minutes apart


def test_kartverket_gauge(failures):
    from linecast.tides import kartverket
    today = date.today()
    days = kartverket._observed(kartverket.GAUGE_BY_CODE["BGO"],
                                today - timedelta(days=7), today, 3600)
    assert failures() == []
    assert len(days) >= 5 and all(lo < hi for lo, hi in days.values())


def test_queensland_tides(failures):
    from linecast.tides.qld import (fetch_hilo_range_qld, fetch_station_metadata_qld,
                                     find_nearest_station_qld)
    station, _name = find_nearest_station_qld(*BRISBANE)
    assert station, "no Queensland station near Brisbane"
    meta = fetch_station_metadata_qld(station)
    hilo = fetch_hilo_range_qld(station, *_today_span(), timezone.utc)
    assert failures() == []
    assert meta and meta.get("name")
    _check_hilo(hilo)


def test_hko_tides(failures):
    from linecast.tides.hko import (fetch_hilo_range_hko, fetch_station_metadata_hko,
                                     find_nearest_station_hko)
    station, _name = find_nearest_station_hko(*HONG_KONG)
    assert station, "no HKO station near Hong Kong"
    meta = fetch_station_metadata_hko(station)
    hilo = fetch_hilo_range_hko(station, *_today_span(), timezone.utc)
    assert failures() == []
    assert meta and meta.get("name")
    _check_hilo(hilo)


def test_tidecheck_tides(failures, monkeypatch):
    key = os.environ.get("LINECAST_LIVE_TIDECHECK_KEY", "").strip()
    if not key:
        pytest.skip("LINECAST_LIVE_TIDECHECK_KEY is not set")
    monkeypatch.setenv("LINECAST_TIDECHECK_KEY", key)
    from linecast.tides.tidecheck import (fetch_hilo_range_tidecheck,
                                           find_nearest_station_tidecheck)
    station, _name = find_nearest_station_tidecheck(*PORTLAND)
    assert station, "no TideCheck station near Portland"
    hilo = fetch_hilo_range_tidecheck(station, *_today_span(), timezone.utc)
    assert failures() == []
    _check_hilo(hilo)


# ---------------------------------------------------------------------------
# Radar and clouds
# ---------------------------------------------------------------------------
def _check_newest(frames, hours):
    assert frames, "no frames"
    newest = max(f["time"] for f in frames)
    assert _age(newest) < timedelta(hours=hours), f"the newest frame is {_age(newest)} old"


def test_librewxr_radar_index(failures):
    from linecast.radar.tiles import fetch_index, librewxr_provider
    index = fetch_index(librewxr_provider(0))
    assert failures() == []
    assert index.get("host")
    _check_newest(index["radar"]["past"], 2)


def test_librewxr_clouds(failures):
    from linecast.maps import globe_now
    from linecast.radar.tiles import fetch_index
    index = fetch_index(globe_now._provider())
    assert failures() == []
    frames = (index.get("satellite") or {}).get("infrared") or []
    _check_newest(frames, 6)
    assert frames[-1].get("path")


def test_rainviewer_radar_index(failures):
    from linecast.radar.tiles import fetch_index, rainviewer_provider
    index = fetch_index(rainviewer_provider())
    assert failures() == []
    assert index.get("host")
    _check_newest(index["radar"]["past"], 2)


def test_iem_radar_frame(failures):
    from linecast.radar.sources import IEMSource
    source = IEMSource(3)
    frames = source.current_frames()
    assert frames
    width, height, rgba = source.frame_rgba(PORTLAND_BBOX, 40, 10, frames[-1])
    assert failures() == []
    assert width > 0 and height > 0
    assert len(rgba) == width * height * 4


def test_iem_draws_the_rain(failures):
    """A frame IEM does not have is blank, so a retired layer would look
    like a clear sky: over the whole country there is always an echo."""
    from linecast.radar.iem import fetch_frame, is_empty
    when = datetime.now(timezone.utc).replace(second=0, microsecond=0) - timedelta(minutes=30)
    when -= timedelta(minutes=when.minute % 5)
    _w, _h, rgba = fetch_frame((-125.0, 25.0, -67.0, 49.0), 240, 120, when)
    assert failures() == []
    assert not is_empty(rgba), "no echo anywhere in the lower 48"


def test_iem_warnings_of_a_known_day(failures):
    """27 April 2011, the worst of that outbreak. The country can go a
    day with no warning, so the present cannot say the feed is read."""
    from linecast.radar.warnings import warnings_at
    warnings = warnings_at(datetime(2011, 4, 27, 22, 0, tzinfo=timezone.utc))
    assert failures() == []
    assert any("Tornado" in info["name"] for _sev, _color, _rings, info in warnings)


def test_iem_mosaic_is_current():
    """The frame times are worked out from the clock, and a frame IEM
    has not drawn is blank, like one with no rain: ask the mosaic."""
    from linecast._http import fetch_json
    meta = fetch_json("https://mesonet.agron.iastate.edu/data/gis/images/4326/"
                      "USCOMP/n0q_0.json", timeout=15)["meta"]
    assert _age(meta["valid"]) < timedelta(hours=2), f"the mosaic is from {meta['valid']}"


def test_iem_warnings(failures):
    from linecast.radar.warnings import warnings_at
    warnings = warnings_at(datetime.now(timezone.utc))
    assert failures() == []
    assert isinstance(warnings, list)
    for _sev, _color, rings, info in warnings:
        assert rings and isinstance(info, dict)


# ---------------------------------------------------------------------------
# Maps
# ---------------------------------------------------------------------------
def test_openfreemap_tiles(failures):
    from linecast.maps.vtiles import fetch_tile, tile_info, tiles_for_bbox
    info = tile_info()
    assert failures() == []
    assert info is not None
    template, version, maxzoom = info
    built = datetime.strptime(version[:8], "%Y%m%d").replace(tzinfo=timezone.utc)
    assert _age(built) < timedelta(days=45), f"the map was last built {built.date()}"
    assert "{z}" in template and maxzoom >= 10
    keys = tiles_for_bbox(PORTLAND_BBOX, 10)
    assert keys
    data = fetch_tile(*keys[0])
    assert failures() == []
    assert data, "empty or missing tile over Portland"


def test_osmus_streets_fallback(failures):
    # the street tiles' second source, asked directly: fetch_tile would
    # only reach it with OpenFreeMap down
    from linecast._http import MAX_BODY_BYTES, fetch_bytes, fetch_json, gunzip_limited
    from linecast.maps.mvt import decode_tile
    from linecast.maps.vtiles import FALLBACK_TILEJSON_URL, tiles_for_bbox
    tj = fetch_json(FALLBACK_TILEJSON_URL, timeout=10)
    template = tj["tiles"][0]
    assert "{z}" in template
    z, x, y = tiles_for_bbox(PORTLAND_BBOX, 10)[0]
    url = (template.replace("{z}", str(z))
           .replace("{x}", str(x)).replace("{y}", str(y)))
    data = fetch_bytes(url, headers={"Accept-Encoding": "gzip"}, timeout=15)
    if data[:2] == b"\x1f\x8b":
        data = gunzip_limited(data, MAX_BODY_BYTES)
    layers = decode_tile(data)
    assert failures() == []
    assert "water" in layers and "transportation" in layers


def test_aws_terrain_tiles(failures):
    from linecast.maps.elevation import elevation_grid
    grid = elevation_grid(PORTLAND_BBOX, 16, 8)
    assert failures() == []
    samples = [v for row in grid for v in row if v is not None]
    assert samples, "no elevation samples arrived"
    assert -100 < max(samples) < 1000


def test_builtup_raster(failures):
    from linecast.maps.builtup import builtup_grid
    grid = builtup_grid(MANHATTAN_BBOX, 16, 8)
    assert failures() == []
    assert max(max(row) for row in grid) > 0, "Manhattan reads as unbuilt"


def test_photon_search(failures):
    from linecast.maps.search import photon_search
    results = photon_search("Westbrook", *PORTLAND, zoom=10)
    assert failures() == []
    assert results
    assert any("Westbrook" in r.name for r in results)


def test_nominatim_search(failures):
    from linecast.maps.search import nominatim_search
    results = nominatim_search("Westbrook, Maine")
    assert failures() == []
    assert results
    assert any("Westbrook" in r.name for r in results)


def test_osrm_route(failures):
    from linecast.maps.route import route
    found = route("car", PORTLAND, (43.677, -70.371))   # to Westbrook
    assert failures() == []
    assert len(found.coords) > 10
    assert found.distance_m > 5000


def test_osrm_fallback():
    # the second router, asked directly: route would only reach it with
    # the first down
    from linecast.maps import route
    path = "-70.25,43.66;-70.371,43.677" + route._QUERY
    found = route._parse(route._fetch(route.OSRM_FALLBACK + path, 15), "car")
    assert len(found.coords) > 10


# ---------------------------------------------------------------------------
# The newest release
# ---------------------------------------------------------------------------
def test_pypi_version():
    from linecast.doctor import pypi_version
    assert pypi_version()


# ---------------------------------------------------------------------------
# What is checked
# ---------------------------------------------------------------------------
# Each module that talks to a provider, and the tests above that ask it.
# The alert services are here by way of ALERT_FEEDS.
CHECKED = {
    "_geocode": ["test_open_meteo_geocoder", "test_photon_geocoder_fallback",
                 "test_nominatim_reverse"],
    "_location": ["test_ipinfo_geolocation", "test_geolocation_fallbacks",
                  "test_open_meteo_timezone"],
    "doctor": ["test_pypi_version"],
    "maps.builtup": ["test_builtup_raster"],
    "maps.elevation": ["test_aws_terrain_tiles"],
    "maps.route": ["test_osrm_route", "test_osrm_fallback"],
    "maps.search": ["test_photon_search", "test_nominatim_search"],
    "maps.vtiles": ["test_openfreemap_tiles", "test_osmus_streets_fallback"],
    "radar.iem": ["test_iem_radar_frame", "test_iem_draws_the_rain",
                  "test_iem_mosaic_is_current"],
    "radar.layers": ["test_open_meteo_radar_layers"],
    "radar.tiles": ["test_librewxr_radar_index", "test_librewxr_clouds",
                    "test_rainviewer_radar_index"],
    "radar.warnings": ["test_iem_warnings", "test_iem_warnings_of_a_known_day"],
    "tides.chs": ["test_chs_tides", "test_chs_gauge"],
    "tides.hko": ["test_hko_tides"],
    "tides.jma": ["test_jma_tides", "test_jma_gauge", "test_jma_station_list_is_ours"],
    "tides.kartverket": ["test_kartverket_tides", "test_kartverket_gauge"],
    "tides.marine": ["test_open_meteo_marine"],
    "tides.noaa": ["test_noaa_tides", "test_noaa_gauge", "test_noaa_water_temperature"],
    "tides.openmeteo": ["test_open_meteo_tides"],
    "tides.qld": ["test_queensland_tides", "test_queensland_gauges"],
    "tides.tidecheck": ["test_tidecheck_tides"],
    "weather.air": ["test_open_meteo_air_quality", "test_canada_aqhi"],
    "weather.forecast": ["test_open_meteo_forecast"],
    "weather.historical": ["test_open_meteo_archive"],
    "weather.hourly_history": ["test_open_meteo_recent_hours"],
    "weather.observed": ["test_metar_observation"],
}
