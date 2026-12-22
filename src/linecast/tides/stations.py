"""Which station a place's tides are read from, and what drawing one takes.

_station_for_location routes a place to a provider and its nearest
station, the country's own service first and Open-Meteo's global model
last.  _station_details and _station_tzinfo read the station's name and
time zone from its metadata, _station_now is the time there, and
_fetch_station fetches everything the chart needs side by side.
_find_matching_stations searches every provider's list by name, for
--station, --search and --nearby.
"""

import re
import threading
from datetime import datetime, timezone, timedelta

from linecast._geo import haversine_nm
from linecast._location import resolve_location
from linecast._plaintext import plain_text
from linecast._log import UserError, log_failure
from linecast.tides.common import Unreachable, zone_info
from linecast.tides import openmeteo
from linecast.tides.marine import fetch_marine
from linecast.tides.tidecheck import budget_line as tidecheck_budget_line
from linecast.tides.providers import (
    CHS, HKO, JMA, KARTVERKET, NOAA, OPENMETEO, PROVIDERS, QLD, TICON, TIDECHECK,
)


# The United States and the territories whose tides NOAA tabulates.
NOAA_COUNTRIES = {"US", "PR", "VI", "GU", "AS", "MP", "UM"}


def _is_qld_lat_lng(lat, lng):
    """Check if coordinates are roughly within Queensland, Australia.

    Queensland spans approximately:
    - Latitude: -10 (Cape York) to -29 (southern border)
    - Longitude: 138 (western border) to 154 (eastern coast)
    """
    return -30 <= lat <= -9 and 137 <= lng <= 155


def _station_for_location(lat, lng, country_code, label="", model=None):
    """Pick a provider and station for a location: (provider, id, name).

    The regional provider for the country goes first (CHS for Canada, QLD
    for Queensland, HKO for Hong Kong, JMA for Japan, Kartverket for
    Norway, Svalbard and Jan Mayen). Then the TICON-4 gauges, which leave
    out the United States and Canada, and NOAA, which may have a station
    in range even when the regional one found nothing (Victoria BC, or an
    outage): in the US and its territories NOAA comes first, and abroad,
    where its stations are few and far apart, a TICON gauge within 30 nm
    does. TideCheck follows when a key is set, and Open-Meteo's global
    model is the last resort, asked ahead of its turn when the lookup is
    slow to settle (_Ahead). (None, None, None) when nothing covers the
    spot, and Unreachable raised when the global model, which has the
    last word on that, could not be asked.

    *label* is the name the geocoder gave the place the user asked for.
    A stationless provider names its pseudo-station by reverse-geocoding
    the point, which is a slower way of getting a worse answer, so the
    label stands in when there is one.  *model* is an _Ahead the caller
    armed for the place before its own lookups, the country's.
    """
    order = []
    if country_code == "CA":
        order.append(CHS)
    elif country_code == "AU" and _is_qld_lat_lng(lat, lng):
        order.append(QLD)
    elif country_code == "HK":
        order.append(HKO)
    elif country_code == "JP":
        order.append(JMA)
    elif country_code in ("NO", "SJ"):
        order.append(KARTVERKET)
    if country_code in NOAA_COUNTRIES or country_code == "CA":
        order += [NOAA, TICON]
    else:
        order += [TICON, NOAA]
    if TIDECHECK.available():
        order.append(TIDECHECK)
    order.append(OPENMETEO)

    unreachable = None
    if model is None:
        model = _Ahead(lat, lng, _AHEAD_S)
    try:
        for provider in order:
            # A provider that raises is passed over like one with no
            # station in reach, so the ones after it, down to the global
            # model, still get their turn.
            try:
                if provider is OPENMETEO:
                    station_id, station_name = provider.nearest(
                        lat, lng, label=label, coverage=model.coverage)
                elif provider.stationless:
                    station_id, station_name = provider.nearest(lat, lng, label=label)
                else:
                    station_id, station_name = provider.nearest(lat, lng)
            except Unreachable as exc:
                log_failure(_provider_tag(provider), "nearest station", exc,
                            fallback="next provider")
                unreachable = exc
                continue
            except Exception as exc:
                log_failure(_provider_tag(provider), "nearest station", exc,
                            fallback="next provider", trace=True)
                continue
            if station_id is not None:
                return provider, station_id, plain_text(station_name)
    finally:
        model.cancel()
    if unreachable is not None:
        raise unreachable
    return None, None, None


# Open-Meteo's model has the last word on every place, and asking it is
# the longest wait in the lookup: last year's hours, with twenty seconds
# to come.  A lookup still going after this long asks it ahead, beside
# the providers before it, so a network that has stopped answering costs
# that wait once rather than after all the others; a lookup that ends
# sooner, from the cache or with a station found, never asks it.  The
# requests it waits on come back in about half a second.
_AHEAD_S = 2.0


class _Ahead:
    """The model's coverage check for a place, started on a thread of its
    own once *after* seconds have passed, unless its turn came first."""

    def __init__(self, lat, lng, after):
        self._place = (lat, lng)
        self._asked = None      # the check's Future; False once it is too late
        self._lock = threading.Lock()
        self._timer = threading.Timer(after, self._ask)
        self._timer.daemon = True
        self._timer.start()

    def _ask(self):
        from linecast._fanout import Fanout
        with self._lock:
            if self._asked is None:
                self._asked = Fanout().submit(openmeteo.find_nearest_openmeteo,
                                              *self._place)

    def cancel(self):
        """Ask nothing that has not been asked already."""
        self._timer.cancel()

    def coverage(self, lat, lng):
        """find_nearest_openmeteo's answer for the place: the check asked
        ahead, waited for, or else asked now."""
        self.cancel()
        with self._lock:
            asked = self._asked
            self._asked = asked or False
        if not asked:
            return openmeteo.find_nearest_openmeteo(lat, lng)
        return asked.result()


def _station_details(provider, station_id, station_name):
    """The station's metadata, its display name, and its time zone."""
    station_meta = provider.station_metadata(station_id)
    if station_meta:
        # a station's name is the provider's text, never its escape sequences
        station_meta = {key: plain_text(value) for key, value in station_meta.items()}
        meta_name = station_meta.get("name", "")
        meta_state = station_meta.get("state", "")
        if meta_name:
            station_name = f"{meta_name}, {meta_state}" if meta_state else meta_name
    return station_meta, station_name, _station_tzinfo(station_meta)


# A station farther than this is named with its distance: 29 miles, 46 km.
# Nearer, its tide is much like the place's own, and the figure is clutter.
_FAR_NM = 25


def _station_distance(provider, station_meta, lat, lng):
    """How far the station is from the place it was found for, in nautical
    miles, or None: no place was asked about, the station's position is not
    known, or the source is a model, with no station to be far away."""
    if provider.stationless or lat is None or lng is None:
        return None
    try:
        return haversine_nm(float(lat), float(lng),
                            float(station_meta["lat"]), float(station_meta["lng"]))
    except (KeyError, TypeError, ValueError):
        return None


def _in_units(dist_nm, metric):
    """A distance in kilometres or in miles."""
    return dist_nm * (1.852 if metric else 1.15078)


def _far_label(dist_nm, runtime):
    """" (62 mi)" to follow the name of a station that far off, and
    nothing after one that is near, or whose distance is not known."""
    if dist_nm is None or dist_nm <= _FAR_NM:
        return ""
    from linecast._i18n import lang_of
    from linecast.cli_i18n import cs
    unit = cs("unit_km" if runtime.metric else "unit_mi", lang_of(runtime))
    return f" ({_in_units(dist_nm, runtime.metric):.0f} {unit})"


def _fetch_waves(station_meta):
    """The marine model's answer for the station's place, or None: the
    waves are optional, and never take the tides view down with them."""
    try:
        lat = station_meta.get("lat") if station_meta else None
        lng = station_meta.get("lng") if station_meta else None
        if lat is not None and lng is not None:
            return fetch_marine(float(lat), float(lng))
    except Exception as exc:
        log_failure("marine/open-meteo", "marine fetch", exc,
                    fallback="no marine line")
    return None


def _with_water(marine_data, water):
    """The marine data, carrying the station's water temperature if it
    measured one."""
    if water is None:
        return marine_data
    return {**(marine_data or {}), "water_temperature": water}


def _fetch_conditions(provider, station_id, station_meta):
    """The footer's conditions afresh, as _fetch_station's marine_data."""
    return _with_water(_fetch_waves(station_meta), provider.water_temperature(station_id))


def _fetch_station(provider, station_id, station_meta, station_tz, live):
    """Everything the view draws for a station, fetched side by side:
    (fetch_start, fetch_end, y_range, marine_data, predictions, hilo).

    Live mode pre-fetches ~7 days in each direction; the static view
    needs today and its neighbours. Only the metadata was a dependency;
    the y-axis range (fixed from historical hilo data), the marine
    conditions, and the predictions themselves are independent, so a
    cold start costs one round trip. The water temperature the station
    measured, where it measures one, rides in the marine data under
    "water_temperature". The fetches run on daemon threads,
    so Ctrl-C does not wait for one stuck in its timeout.
    """
    from linecast._fanout import Fanout

    today = _station_now(station_meta).date()
    days = 7 if live else 1
    fetch_start = today - timedelta(days=days)
    fetch_end = today + timedelta(days=days)
    fanout = Fanout()
    fut_y_range = fanout.submit(provider.y_range, station_id, today, station_tz)
    fut_marine = fanout.submit(_fetch_waves, station_meta)
    fut_water = fanout.submit(provider.water_temperature, station_id)
    fut_preds = fanout.submit(provider.tides_range, station_id,
                              fetch_start, fetch_end, station_tz)
    fut_hilo = fanout.submit(provider.hilo_range, station_id,
                             fetch_start, fetch_end, station_tz)
    tag = _provider_tag(provider)
    y_range = fanout.settle(fut_y_range, "y-range", tag=tag, note="auto-scaled axis")
    marine_data = fanout.settle(fut_marine, "marine", tag=tag, note="no marine line")
    water = fanout.settle(fut_water, "water temperature", tag=tag,
                          note="no water temperature")
    marine_data = _with_water(marine_data, water)
    preds = fanout.settle(fut_preds, "predictions", tag=tag, note="no tide data")
    hilo = fanout.settle(fut_hilo, "hi/lo", tag=tag, note="no high/low markers")
    return fetch_start, fetch_end, y_range, marine_data, preds, hilo


# NOAA's zone abbreviations, standard and summer time alike, and the
# zone each stands for; the four that turn on the state or on whether
# the station keeps summer time are settled in _abbr_zone.
_ABBR_ZONES = {
    **dict.fromkeys(("CST", "CDT"), "America/Chicago"),
    **dict.fromkeys(("PST", "PDT"), "America/Los_Angeles"),
    **dict.fromkeys(("AKST", "AKDT"), "America/Anchorage"),
    **dict.fromkeys(("HST", "HDT"), "Pacific/Honolulu"),
    "CHST": "Pacific/Guam",
    "SST": "Pacific/Pago_Pago",
}


def _abbr_zone(tz_abbr, state, observedst):
    """The IANA zone for a NOAA station's abbreviation, or None."""
    if tz_abbr in ("EST", "EDT"):
        return "America/Puerto_Rico" if state in ("PR", "VI") else "America/New_York"
    if tz_abbr in ("MST", "MDT"):
        return "America/Phoenix" if not observedst or state == "AZ" else "America/Denver"
    if tz_abbr in ("HAST", "HADT"):
        # NOAA's name for the Aleutians west of 169.5°W, which keep
        # summer time; Hawaii does not
        return "America/Adak" if observedst else "Pacific/Honolulu"
    if tz_abbr in ("AST", "ADT"):
        return "America/Halifax" if observedst else "America/Puerto_Rico"
    return _ABBR_ZONES.get(tz_abbr)


def _station_tzinfo(meta):
    """Resolve a station timezone to tzinfo using metadata and safe fallbacks."""
    if not meta:
        return None

    # CHS stations provide IANA timezone directly
    tz_code = meta.get("timeZoneCode")
    if tz_code:
        try:
            return zone_info(tz_code)
        except Exception as exc:
            log_failure("tz", f"lookup of {tz_code}", exc, fallback="abbreviation mapping")

    tz_abbr = str(meta.get("timezone_abbr", "")).upper()
    state = str(meta.get("state", "")).upper()
    observedst = bool(meta.get("observedst", False))

    if tz_abbr in ("UTC", "GMT", "Z"):
        return timezone.utc
    zone_name = _abbr_zone(tz_abbr, state, observedst)

    if zone_name:
        try:
            from zoneinfo import ZoneInfo
            return ZoneInfo(zone_name)
        except Exception as exc:
            log_failure("tz", f"lookup of {zone_name}", exc, fallback="fixed offset")

    # Fallback: fixed offset from metadata (less precise around DST boundaries)
    corr = meta.get("timezonecorr")
    if corr is None:
        return None
    try:
        return timezone(timedelta(hours=float(corr)))
    except (TypeError, ValueError, OverflowError) as exc:
        log_failure("tz", "offset from metadata", exc, fallback="no timezone")
        return None


def _provider_tag(provider):
    """The provider's name in the debug log."""
    return {"openmeteo": "tides/open-meteo"}.get(provider.name, f"tides/{provider.name}")


def _station_now(meta, series=None):
    """Current datetime in station local time when possible.

    *series* is the station's data, a list of tuples that start with a
    datetime.  When the metadata gives no zone but the data is aware
    (CHS and TideCheck answer in UTC and convert, and a cached row
    keeps its offset), "now" is taken in the data's zone: a naive now
    beside aware predictions cannot be compared with them at all, and
    the view would fall over rather than draw.
    """
    tz = _station_tzinfo(meta)
    if tz is None and series:
        tz = series[0][0].tzinfo
    if tz is not None:
        return datetime.now(tz)
    return datetime.now()


def _find_matching_stations(query, cli_location=None):
    """Match stations across all providers by tokenized name/state search.

    Every word of *query* must appear somewhere in a station's searchable
    text — name, state abbreviation, full state name, or country — so
    multi-word queries like "portland maine" work.  Commas part words
    too, so a name as --nearby prints it ("PORTLAND, ME") finds it.

    Returns a list of dicts {source, id, name, dist_nm}, sorted by distance
    from the current location when one is known (alphabetically otherwise),
    with a station called exactly *query* first: a name copied from
    --nearby is that station, and not a nearer one with the words in it.

    An empty query matches every station, so callers can list the nearest
    stations by passing "".
    """
    tokens = [t for t in re.split(r"[\s,]+", query.lower()) if t]

    candidates = []
    for provider in PROVIDERS.values():
        try:
            candidates.extend(provider.search(query, tokens))
        except Exception as exc:
            log_failure(_provider_tag(provider), "station search", exc,
                        fallback="its stations left out", trace=True)

    here_lat, here_lng, _country = resolve_location(cli_location)
    for c in candidates:
        c["name"] = plain_text(c.get("name", ""))
        try:
            c["dist_nm"] = haversine_nm(
                here_lat, here_lng, float(c.pop("lat")), float(c.pop("lng")))
        except (TypeError, ValueError):
            c.pop("lat", None)
            c.pop("lng", None)
            c["dist_nm"] = None
    if here_lat is not None:
        candidates.sort(
            key=lambda c: (c["dist_nm"] is None, c["dist_nm"] or 0.0, c["name"]))
    else:
        candidates.sort(key=lambda c: c["name"])
    named = query.strip().casefold()
    candidates.sort(key=lambda c: c["name"].casefold() != named)

    return candidates


def _search_stations(query, metric=False, limit=20, cli_location=None, lang="en"):
    """Print stations matching *query* (all stations when empty), nearest
    first, in *lang*."""
    from linecast._commands import say
    from linecast.cli_i18n import CLI, counted, cs
    nearby = not query.strip()
    matches = _find_matching_stations(query, cli_location=cli_location)

    # The bundled gauges always answer an empty query, so only a search
    # finds nothing
    if not matches and not nearby:
        # as a --station that finds nothing ends: on stderr, status 1
        raise UserError(cs("tides_no_station_matching", lang, query=query))

    if nearby:
        matches = [c for c in matches if c["dist_nm"] is not None] or matches
        say(cs("tides_nearest", lang), lang)

    for c in matches[:limit]:
        left = c["name"] if c["id"] == c["name"] else f"{c['id']}  {c['name']}"
        dist = ""
        if c["dist_nm"] is not None:
            if metric:
                dist = f" — {_in_units(c['dist_nm'], True):.0f} {cs('unit_km', lang)}"
            else:
                dist = f" — {_in_units(c['dist_nm'], False):.0f} {cs('unit_mi', lang)}"
        say(f"  {left}{dist}{PROVIDERS[c['source']].tag}", lang)

    if len(matches) > limit:
        more = len(matches) - limit
        say("  " + counted(CLI, "tides_more_stations", lang, more, n=more), lang)
    print()
    say(cs("tides_station_hint", lang), lang)
    budget = tidecheck_budget_line(lang)
    if budget:
        print(budget)
