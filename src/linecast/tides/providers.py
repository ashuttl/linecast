"""The tide providers, one record each, and the registry tides/stations.py routes by.

Each provider is a small class whose methods call its module's functions
at call time rather than capturing them at import, so patching a module
function (as the tests do) reaches the provider. Where a provider cannot
do something, its record says so in the method rather than by a flag.
"""

import re
import unicodedata
from datetime import date, datetime, tzinfo
from typing import Any

from linecast.tides import chs
from linecast.tides import hko
from linecast.tides import jma
from linecast.tides import kartverket
from linecast.tides import noaa
from linecast.tides import openmeteo
from linecast.tides import qld
from linecast.tides import ticon
from linecast.tides import tidecheck
from linecast.tides.common import StationMeta
from linecast._log import log_failure

# Full names for the state/territory abbreviations NOAA stations carry, so
# queries like "portland maine" match "PORTLAND, ME".
US_STATE_NAMES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas",
    "CA": "California", "CO": "Colorado", "CT": "Connecticut",
    "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii",
    "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa",
    "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine",
    "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan",
    "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri",
    "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
    "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico",
    "NY": "New York", "NC": "North Carolina", "ND": "North Dakota",
    "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania",
    "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota",
    "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont",
    "VA": "Virginia", "WA": "Washington", "WV": "West Virginia",
    "WI": "Wisconsin", "WY": "Wyoming", "DC": "District of Columbia",
    "PR": "Puerto Rico", "VI": "Virgin Islands", "GU": "Guam",
    "AS": "American Samoa", "MP": "Northern Mariana Islands",
}


def _plain(text):
    """*text* as a keyboard without its accents spells it: Tōkyō as
    tokyo, Ueckermünde as ueckermunde, Tromsø as tromso."""
    decomposed = unicodedata.normalize("NFKD", text.translate(_ASCII_NORWEGIAN))
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch))


def _matches(haystack, tokens):
    """True when every query token appears in a station's searchable
    text, as written or with the accents left off either."""
    plain = _plain(haystack)
    return all(t in haystack or _plain(t) in plain for t in tokens)


def _place_name(lat, lng, label, tag, fallback):
    """The name a stationless provider gives the point it serves: the
    caller's own when it has one, else the reverse geocoder's."""
    if label:
        # The caller geocoded a place name to get here and still has
        # what it was called; reverse-geocoding the coordinates back
        # into a worse version of it helps nobody.
        return label
    try:
        from linecast.sunshine.json import location_label
        return location_label(lat, lng)
    except Exception as exc:
        log_failure(tag, "location label", exc, fallback=f'"{fallback}"')
        return fallback


def _shown(key, **kwargs):
    """A stand-in name in the display language: the providers are asked
    for names without a runtime, so it is the one main() resolved."""
    from linecast._runtime import current_runtime
    from linecast.tides.i18n import ts
    return ts(key, current_runtime(), **kwargs)


def unnamed_station(station_id):
    """What a station is called until its source names it: "Station
    8418150"."""
    return _shown("station_id", id=station_id)


# Norwegian letters as a keyboard without them spells them, so a search
# for "tromso" finds Tromsø
_ASCII_NORWEGIAN = str.maketrans({"æ": "ae", "ø": "o", "å": "a"})


class TideProvider:
    """What the tides command asks of a source.

    Station IDs are strings the provider recognises: NOAA's seven digits
    (or three capitals and four digits), CHS's 24-hex ObjectIds, QLD's
    station names, HKO's three-letter codes, JMA's "jma:" and a
    two-character code, TICON-4's "ticon:" gauge names, TideCheck's
    slugs, Open-Meteo's "om:lat,lng", Kartverket's "kv:lat,lng". Every
    method takes and returns the shapes the NOAA pipeline was built on:
    (datetime, height_ft) points, (datetime, height_ft, "H"/"L") extremes,
    and NOAA-shaped metadata dicts, whose keys common.StationMeta lists.
    """

    name: str = ""   # the source key: cache names and the --json payload
    tag: str = ""    # suffix on --search and --nearby listing lines
    label: str = ""  # the source's human name: the view's footer
    # The name as the source writes its own, for the display languages
    # it has one in; label stands for the rest (as alert_feeds.AlertFeed)
    names: "dict[str, str]" = {}
    # True for a model with no stations behind it, whose "station" is the
    # requested point: the name it returns is one it made up for that
    # point, so a caller holding a better name should use its own.
    stationless: bool = False
    # The string key for what observed_extremes returns: "measured" for
    # a gauge's record, "modeled" for a model's own heights.
    observed_label: str = "measured"
    # False for a source whose predictions reach only weeks ahead: a
    # year of them is a sliver, so the live view offers the day and the
    # month and no year.
    year_view: bool = True

    def available(self) -> bool:
        """False when the provider needs something the user has not set up."""
        return True

    def footer_label(self, runtime) -> str:
        """The label as the footer shows it: the source's own name, as it
        writes it for a reader of that language where it has such a name,
        and never a translation."""
        from linecast._i18n import base_language, lang_of
        return self.names.get(base_language(lang_of(runtime)), self.label)

    def id_matches(self, text: str) -> bool:
        """True when a --station value looks like one of this provider's IDs."""
        return False

    def name_for_id(self, station_id: str) -> str:
        """Display name for a station given by ID, before metadata arrives."""
        return unnamed_station(station_id)

    def nearest(self, lat: float, lng: float) -> tuple[str | None, str | None]:
        """(station_id, station_name) within range of a point, or (None, None).

        A *stationless* provider takes a further ``label`` keyword: the
        name the caller already holds for the point, which saves it
        working one out.
        """
        raise NotImplementedError

    def search(self, query: str, tokens: list[str]) -> list[dict[str, Any]]:
        """Stations matching a text query as {source, id, name, lat, lng} dicts."""
        return []

    def station_metadata(self, station_id: str) -> StationMeta | None:
        raise NotImplementedError

    def tides_range(self, station_id: str, start_date: date, end_date: date,
                    station_tz: tzinfo | None) -> list[tuple[datetime, float]]:
        raise NotImplementedError

    def hilo_range(self, station_id: str, start_date: date, end_date: date,
                   station_tz: tzinfo | None) -> list[tuple[datetime, float, str]]:
        raise NotImplementedError

    def year_turns(self, station_id: str, year: int,
                   station_tz: tzinfo | None) -> list[tuple[datetime, float, str]]:
        """The high and low waters of the calendar *year*: what the year
        view draws and the makeup view is fitted to.  A source that asks
        for them a month at a time raises when a month did not come, so
        a year cut short is asked for again instead of drawn."""
        return self.hilo_range(station_id, date(year, 1, 1), date(year, 12, 31), station_tz)

    def y_range(self, station_id: str, center_date: date,
                station_tz: tzinfo | None) -> tuple[float, float] | None:
        raise NotImplementedError

    def observed_extremes(self, station_id: str, year: int,
                          today: date) -> dict[date, tuple[float, float]]:
        """{day: (lowest, highest)} the station's gauge measured in *year*
        before *today*, in feet above the datum the predictions are on:
        the year view's pen.  NOAA's and CHS's stations, JMA's own gauges
        and Kartverket's permanent ones report what they measured, and
        Open-Meteo gives its model's own heights (see observed_label); the
        rest predict."""
        return {}

    def flood_stage(self, station_id: str) -> float | None:
        """Where the water starts to flood, in feet above MLLW, or None."""
        return None

    def water_temperature(self, station_id: str) -> float | None:
        """The water temperature the station itself last measured, in
        degrees Celsius, or None.  NOAA's stations with the sensor
        report one; the rest have none to give."""
        return None


# NOAA's station IDs: seven digits, or three capitals and four digits
_NOAA_ID = re.compile(r"[0-9]{7}|[A-Z]{3}[0-9]{4}")


def _noaa_label(station):
    name = station.get("name", "")
    state = station.get("state", "")
    return f"{name}, {state}" if state else name


class _NOAA(TideProvider):
    name = "noaa"
    label = "NOAA"

    def id_matches(self, text):
        # Seven characters, as every station on NOAA's list has: seven
        # digits, or for 379 subordinate stations three capitals and four
        # digits (TEC1603 is Troy, New York).  A shorter number is someone
        # else's, CHS's five-digit station code most likely, which its
        # search finds
        return _NOAA_ID.fullmatch(text) is not None

    def name_for_id(self, station_id):
        for s in (noaa.fetch_all_stations_noaa() or []):
            if str(s.get("id", "")) == station_id:
                return _noaa_label(s)
        return unnamed_station(station_id)

    def nearest(self, lat, lng):
        return noaa.find_nearest_station(lat, lng)

    def search(self, query, tokens):
        found = []
        for s in (noaa.fetch_all_stations_noaa() or []):
            state = s.get("state", "")
            haystack = (
                f"{s.get('id', '')} {s.get('name', '')} {state} "
                f"{US_STATE_NAMES.get(state.upper(), '')}"
            ).lower()
            if _matches(haystack, tokens):
                found.append({
                    "source": self.name, "id": str(s.get("id", "")),
                    "name": _noaa_label(s),
                    "lat": s.get("lat"), "lng": s.get("lng"),
                })
        return found

    def station_metadata(self, station_id):
        return noaa.fetch_station_metadata_noaa(station_id)

    def tides_range(self, station_id, start_date, end_date, station_tz):
        return noaa.fetch_tides_range_with_fallback(
            station_id, start_date, end_date, station_tz)

    def hilo_range(self, station_id, start_date, end_date, station_tz):
        return noaa.fetch_hilo_range(station_id, start_date, end_date, station_tz)

    def year_turns(self, station_id, year, station_tz):
        return noaa.fetch_hilo_range(station_id, date(year, 1, 1), date(year, 12, 31),
                                     station_tz, whole=True)

    def y_range(self, station_id, center_date, station_tz):
        # NOAA serves its predictions in station local time already.
        return noaa.fetch_y_range(station_id, center_date)

    def observed_extremes(self, station_id, year, today):
        return noaa.fetch_observed_extremes(station_id, year, today)

    def flood_stage(self, station_id):
        return noaa.fetch_flood_stage(station_id)

    def water_temperature(self, station_id):
        return noaa.fetch_water_temperature(station_id)


class _CHS(TideProvider):
    name = "chs"
    tag = " (Canada)"
    label = "CHS"

    def id_matches(self, text):
        return chs.is_chs_station_id(text)

    def name_for_id(self, station_id):
        return unnamed_station(station_id[:8])

    def nearest(self, lat, lng):
        return chs.find_nearest_station_chs(lat, lng)

    def search(self, query, tokens):
        found = []
        for s in (chs.fetch_all_stations_chs() or []):
            name = s.get("officialName", "")
            # The five-digit code is how CHS names a station to the
            # public (Halifax is 00490); the API knows it by its ObjectId
            if _matches(f"{name} {s.get('code', '')} canada".lower(), tokens):
                found.append({
                    "source": self.name, "id": str(s.get("id", "")), "name": name,
                    "lat": s.get("latitude"), "lng": s.get("longitude"),
                })
        return found

    def station_metadata(self, station_id):
        return chs.fetch_station_metadata_chs(station_id)

    def tides_range(self, station_id, start_date, end_date, station_tz):
        return chs.fetch_tides_range_chs(station_id, start_date, end_date, station_tz)

    def hilo_range(self, station_id, start_date, end_date, station_tz):
        return chs.fetch_hilo_range_chs(station_id, start_date, end_date, station_tz)

    def y_range(self, station_id, center_date, station_tz):
        return chs.fetch_y_range_chs(station_id, center_date, station_tz)

    def observed_extremes(self, station_id, year, today):
        return chs.fetch_observed_extremes_chs(station_id, year, today)


class _QLD(TideProvider):
    """Queensland stations are identified by name, so there is no ID form
    to recognise; a name reaches the provider through search."""

    name = "qld"
    tag = " (QLD, Australia)"
    label = "Queensland Open Data"

    def nearest(self, lat, lng):
        return qld.find_nearest_station_qld(lat, lng)

    def search(self, query, tokens):
        found = []
        for s in (qld.fetch_all_stations_qld() or []):
            name = s.get("name", "")
            if _matches(f"{name} qld queensland australia".lower(), tokens):
                found.append({
                    "source": self.name, "id": name, "name": name,
                    "lat": s.get("lat"), "lng": s.get("lng"),
                })
        if not found and tokens:
            # A saved value from the monitoring-feed era ("birkdale")
            # names a site that is gone; offer the gauge nearest it.
            legacy = qld.legacy_station_for_slug(query)
            if legacy:
                found.append({
                    "source": self.name, "id": legacy["name"],
                    "name": legacy["name"],
                    "lat": legacy.get("lat"), "lng": legacy.get("lng"),
                })
        return found

    def station_metadata(self, station_id):
        return qld.fetch_station_metadata_qld(station_id)

    def tides_range(self, station_id, start_date, end_date, station_tz):
        return qld.fetch_tides_range_qld(station_id, start_date, end_date, station_tz)

    def hilo_range(self, station_id, start_date, end_date, station_tz):
        return qld.fetch_hilo_range_qld(station_id, start_date, end_date, station_tz)

    def y_range(self, station_id, center_date, station_tz):
        return qld.fetch_y_range_qld(station_id, center_date, station_tz)


class _HKO(TideProvider):
    """Hong Kong Observatory: a fixed list of thirteen stations, so the
    search and the nearest lookup need no network."""

    name = "hko"
    tag = " (Hong Kong)"
    label = "Hong Kong Observatory"
    names = {"zh": "香港天文台", "zh-Hant": "香港天文台"}

    def id_matches(self, text):
        return hko.is_hko_station_id(text)

    def name_for_id(self, station_id):
        return hko.STATION_BY_ID[station_id.upper()]["name"]

    def nearest(self, lat, lng):
        return hko.find_nearest_station_hko(lat, lng)

    def search(self, query, tokens):
        found = []
        for s in hko.STATIONS:
            name = s["name"]
            if _matches(f"{name} hong kong hk".lower(), tokens):
                found.append({
                    "source": self.name, "id": s["id"], "name": name,
                    "lat": s["lat"], "lng": s["lng"],
                })
        return found

    def station_metadata(self, station_id):
        return hko.fetch_station_metadata_hko(station_id)

    def tides_range(self, station_id, start_date, end_date, station_tz):
        return hko.fetch_tides_range_hko(station_id, start_date, end_date, station_tz)

    def hilo_range(self, station_id, start_date, end_date, station_tz):
        return hko.fetch_hilo_range_hko(station_id, start_date, end_date, station_tz)

    def y_range(self, station_id, center_date, station_tz):
        return hko.fetch_y_range_hko(station_id, center_date, station_tz)


class _JMA(TideProvider):
    """Japan Meteorological Agency: a fixed list of its tide-table
    stations, so the search and the nearest lookup need no network.
    Each has a Japanese name and a romanized one, and the search reads
    both."""

    name = "jma"
    tag = " (Japan)"
    label = "Japan Meteorological Agency"
    names = {"ja": "気象庁"}

    def id_matches(self, text):
        return jma.is_jma_station_id(text)

    def name_for_id(self, station_id):
        return jma.display_name(jma.STATION_BY_CODE[jma.station_code(station_id)])

    def nearest(self, lat, lng):
        return jma.find_nearest_station_jma(lat, lng)

    def search(self, query, tokens):
        found = []
        for s in jma.STATIONS:
            if _matches(f"{s['name']} {s['name_ja']} japan jp 日本".lower(), tokens):
                found.append({
                    "source": self.name, "id": f"{jma.ID_PREFIX}{s['id']}",
                    "name": jma.display_name(s), "lat": s["lat"], "lng": s["lng"],
                })
        return found

    def station_metadata(self, station_id):
        return jma.fetch_station_metadata_jma(station_id)

    def tides_range(self, station_id, start_date, end_date, station_tz):
        return jma.fetch_tides_range_jma(station_id, start_date, end_date, station_tz)

    def hilo_range(self, station_id, start_date, end_date, station_tz):
        return jma.fetch_hilo_range_jma(station_id, start_date, end_date, station_tz)

    def y_range(self, station_id, center_date, station_tz):
        return jma.fetch_y_range_jma(station_id, center_date, station_tz)

    def observed_extremes(self, station_id, year, today):
        return jma.fetch_observed_extremes_jma(station_id, year, today)


class _TICON(TideProvider):
    """Gauges around the world from TICON-4's harmonic constants. The list
    is bundled, so the search and the nearest lookup need no network, and
    the predictions are computed here, for any date."""

    name = "ticon"
    tag = " (TICON-4)"
    label = "TICON-4"

    def id_matches(self, text):
        return ticon.is_ticon_station_id(text)

    def name_for_id(self, station_id):
        station = ticon.station_by_id(station_id)
        return ticon.display_name(station) if station else unnamed_station(station_id)

    def nearest(self, lat, lng):
        return ticon.find_nearest_station_ticon(lat, lng)

    def search(self, query, tokens):
        found = []
        for s in ticon.stations():
            haystack = f"{s['name']} {s['region']} {s['country']}".lower()
            if _matches(haystack, tokens):
                found.append({
                    "source": self.name, "id": ticon.PREFIX + s["id"],
                    "name": ticon.display_name(s), "lat": s["lat"], "lng": s["lng"],
                })
        return found

    def station_metadata(self, station_id):
        return ticon.fetch_station_metadata_ticon(station_id)

    def tides_range(self, station_id, start_date, end_date, station_tz):
        return ticon.fetch_tides_range_ticon(station_id, start_date, end_date, station_tz)

    def hilo_range(self, station_id, start_date, end_date, station_tz):
        return ticon.fetch_hilo_range_ticon(station_id, start_date, end_date, station_tz)

    def y_range(self, station_id, center_date, station_tz):
        return ticon.fetch_y_range_ticon(station_id, center_date, station_tz)


class _TideCheck(TideProvider):
    """Optional: inert without a key."""

    name = "tidecheck"
    tag = " (TideCheck)"
    label = "TideCheck"
    year_view = False   # the API serves the next 30 days and no more

    def available(self):
        return tidecheck.is_available()

    def id_matches(self, text):
        # Without a key the slug is just text, and the search path will
        # say so
        return tidecheck.is_available() and tidecheck.is_tidecheck_station_id(text)

    def nearest(self, lat, lng):
        return tidecheck.find_nearest_station_tidecheck(lat, lng)

    def search(self, query, tokens):
        # The search runs server-side, so an empty query (--nearby) has
        # nothing to send; results carry coordinates like any other
        # provider's stations.
        if not tokens or not tidecheck.is_available():
            return []
        return [{
            "source": self.name, "id": str(s.get("id", "")),
            "name": s.get("name", ""),
            "lat": s.get("lat"), "lng": s.get("lng"),
        } for s in tidecheck.search_stations_tidecheck(query)]

    def station_metadata(self, station_id):
        return tidecheck.fetch_station_metadata_tidecheck(station_id)

    def tides_range(self, station_id, start_date, end_date, station_tz):
        return tidecheck.fetch_tides_range_tidecheck(
            station_id, start_date, end_date, station_tz)

    def hilo_range(self, station_id, start_date, end_date, station_tz):
        return tidecheck.fetch_hilo_range_tidecheck(
            station_id, start_date, end_date, station_tz)

    def y_range(self, station_id, center_date, station_tz):
        return tidecheck.fetch_y_range_tidecheck(station_id, center_date, station_tz)


class _OpenMeteo(TideProvider):
    """The global tide model: no stations, so nothing to search, and the
    "station" is the location itself, labelled with the place's name."""

    name = "openmeteo"
    label = "Open-Meteo tide model"
    stationless = True
    observed_label = "modeled"

    def id_matches(self, text):
        return openmeteo.is_openmeteo_station_id(text)

    def footer_label(self, runtime):
        # Not a name but a description, so it is translated.
        from linecast.tides.i18n import ts
        return ts("tide_model", runtime)

    def name_for_id(self, station_id):
        return _shown("model_point")

    def nearest(self, lat, lng, label="", coverage=None):
        """*coverage* answers as find_nearest_openmeteo does, for a
        caller that has asked the model already (tides/stations.py
        asks it ahead of its turn on a network that is slow to answer)."""
        station_id, _ = (coverage or openmeteo.find_nearest_openmeteo)(lat, lng)
        if station_id is None:
            return None, None
        return station_id, _place_name(lat, lng, label, "tides/open-meteo",
                                       _shown("model_point"))

    def station_metadata(self, station_id):
        return openmeteo.fetch_station_metadata_openmeteo(station_id)

    def tides_range(self, station_id, start_date, end_date, station_tz):
        return openmeteo.fetch_tides_range_openmeteo(
            station_id, start_date, end_date, station_tz)

    def hilo_range(self, station_id, start_date, end_date, station_tz):
        return openmeteo.fetch_hilo_range_openmeteo(
            station_id, start_date, end_date, station_tz)

    def y_range(self, station_id, center_date, station_tz):
        return openmeteo.fetch_y_range_openmeteo(station_id, center_date, station_tz)

    def observed_extremes(self, station_id, year, today):
        return openmeteo.fetch_modeled_extremes_openmeteo(station_id, year, today)


class _Kartverket(TideProvider):
    """Kartverket, for Norway: a prediction for any point on the coast,
    so the point is the station, as with Open-Meteo's model. The search
    lists the permanent gauges, as points where they stand, since those
    are the places whose water is measured as well as predicted."""

    name = "kartverket"
    tag = " (Norway)"
    label = "Kartverket"
    stationless = True

    def id_matches(self, text):
        return kartverket.is_kartverket_station_id(text)

    def name_for_id(self, station_id):
        gauge = kartverket.gauge_at(station_id)
        if gauge is not None:
            return gauge["name"]
        coords = kartverket.parse_station_id(station_id)
        if coords is None:
            return unnamed_station(station_id)
        lat, lng = coords
        return _place_name(lat, lng, "", "tides/kartverket", f"{lat:.4f}, {lng:.4f}")

    def nearest(self, lat, lng, label=""):
        station_id = kartverket.find_point_kartverket(lat, lng)
        if station_id is None:
            return None, None
        return station_id, _place_name(lat, lng, label, "tides/kartverket",
                                       f"{lat:.4f}, {lng:.4f}")

    def search(self, query, tokens):
        found = []
        for g in kartverket.GAUGES:
            name = g["name"].lower()
            where = "norway norge" + (" svalbard" if g["lat"] >= 74 else "")
            if _matches(f"{name} {name.translate(_ASCII_NORWEGIAN)} {where}", tokens):
                found.append({
                    "source": self.name,
                    "id": kartverket.make_station_id(g["lat"], g["lng"]),
                    "name": g["name"], "lat": g["lat"], "lng": g["lng"],
                })
        return found

    def station_metadata(self, station_id):
        return kartverket.fetch_station_metadata_kartverket(station_id)

    def tides_range(self, station_id, start_date, end_date, station_tz):
        return kartverket.fetch_tides_range_kartverket(
            station_id, start_date, end_date, station_tz)

    def hilo_range(self, station_id, start_date, end_date, station_tz):
        return kartverket.fetch_hilo_range_kartverket(
            station_id, start_date, end_date, station_tz)

    def y_range(self, station_id, center_date, station_tz):
        return kartverket.fetch_y_range_kartverket(station_id, center_date, station_tz)

    def observed_extremes(self, station_id, year, today):
        return kartverket.fetch_observed_extremes_kartverket(station_id, year, today)


NOAA = _NOAA()
CHS = _CHS()
QLD = _QLD()
HKO = _HKO()
JMA = _JMA()
KARTVERKET = _Kartverket()
TICON = _TICON()
TIDECHECK = _TideCheck()
OPENMETEO = _OpenMeteo()

# In search order: among stations at equal distance the listing keeps it.
PROVIDERS = {p.name: p for p in (NOAA, CHS, QLD, HKO, JMA, KARTVERKET, TICON, TIDECHECK,
                                  OPENMETEO)}


def provider_for_id(text: str) -> TideProvider | None:
    """The provider whose station IDs look like *text*, or None.

    Most specific first: the "om:", "kv:", "jma:" and "ticon:" prefixes,
    then CHS's 24-character hex ObjectId (which can happen to be all
    digits), then HKO's codes (letters, one with a digit; never all
    digits), then NOAA's seven characters, then TideCheck's hyphenated slugs
    (only once a key is set).  CHS's five-digit station codes are none
    of these: the search finds them.
    """
    for provider in (OPENMETEO, KARTVERKET, JMA, TICON, CHS, HKO, NOAA, TIDECHECK):
        if provider.id_matches(text):
            return provider
    return None
