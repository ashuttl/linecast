"""Machine-readable JSON payload for `weather --json`.

Builds a plain-dict snapshot of the fetched weather data for external
consumers (e.g. a desktop widget). Values are passed through in the units
already baked into the fetch (per WeatherRuntime); missing values become
None rather than raising.
"""

from dataclasses import asdict
from datetime import datetime

from linecast.weather.cover import sky_condition
from linecast.weather.i18n import _wmo_icons, wmo_label
from linecast.weather.narrative import comparative_sentence, narrative_text
from linecast.weather.forecast import (
    FORECAST_SOURCE, _at, forecast_is_old, local_now, sun_crossings,
)
from linecast.weather.alert_feeds import alert_source, alerts_status

SCHEMA_VERSION = 1


def _condition_name(code, runtime):
    if code is None:
        return None
    return wmo_label(code, runtime.lang, default=None)


def _icon(code, runtime):
    if code is None:
        return None
    icons = _wmo_icons(runtime)
    return icons.get(code, icons[0])


def _now_hour_index(times, now):
    """The current hour or the next available one, len(times) if expired."""
    if not times:
        return 0
    floor = now.replace(minute=0, second=0, microsecond=0)
    for i, t in enumerate(times):
        try:
            stamp = datetime.fromisoformat(t)
            # When the clocks go back, wall_clock gives two samples the
            # same stamp. local_now keeps fold set during the second one.
            if now.fold and stamp == floor and _at(times, i + 1) == t:
                return i + 1
            if stamp >= floor:
                return i
        except (TypeError, ValueError):
            continue
    return len(times)


def build_payload(data, location_name, country_code, runtime,
                  alerts=None, aqi_data=None, historical=None, now=None):
    """Build the `weather --json` payload dict from preloaded data."""
    data = data or {}
    if now is None:
        now = local_now(data)

    current = data.get("current") or {}
    cur_code = current.get("weather_code")
    cur_condition = sky_condition(cur_code, current.get("cloud_cover"))
    hourly = data.get("hourly") or {}
    # Precipitation goes out as Open-Meteo stamps it, at the end of the
    # hour it falls in
    sent = {**hourly, **(data.get("hourly_as_sent") or {})}
    daily = data.get("daily") or {}

    # Hourly: everything from the current hour to the end of the forecast
    # (consumers window/scroll as they like). Arrays start at midnight
    # yesterday (past_days=1), so locate "now" first.
    h_times = hourly.get("time") or []
    start = _now_hour_index(h_times, now)
    hourly_out = []
    for i in range(start, len(h_times)):
        code = _at(sent.get("weather_code"), i)
        condition = sky_condition(code, _at(hourly.get("cloud_cover"), i))
        hourly_out.append({
            "time": _at(h_times, i),
            "temperature": _at(hourly.get("temperature_2m"), i),
            "feels_like": _at(hourly.get("apparent_temperature"), i),
            "precipitation_probability": _at(sent.get("precipitation_probability"), i),
            "precipitation": _at(sent.get("precipitation"), i),
            "snowfall": _at(sent.get("snowfall"), i),
            "weather_code": code,
            "icon": _icon(condition, runtime),
            "condition": _condition_name(condition, runtime),
            "wind_speed": _at(hourly.get("wind_speed_10m"), i),
            "wind_gusts": _at(hourly.get("wind_gusts_10m"), i),
            "wind_direction": _at(hourly.get("wind_direction_10m"), i),
            "humidity": _at(hourly.get("relative_humidity_2m"), i),
            "dew_point": _at(hourly.get("dew_point_2m"), i),
            "uv_index": _at(hourly.get("uv_index"), i),
            "cloud_cover": _at(hourly.get("cloud_cover"), i),
            **_canadian(hourly, i),
        })

    # A stale cache still carries useful predictions, but its index 1
    # is the fetch date, not necessarily today.
    d_times = daily.get("time") or []
    today = now.date().isoformat()
    start = next((i for i, day in enumerate(d_times) if day >= today), len(d_times))
    today_index = start if _at(d_times, start) == today else -1
    today_sun = sun_crossings(daily, today_index)
    daily_out = []
    for i in range(start, min(start + 7, len(d_times))):
        code = _at(daily.get("weather_code"), i)
        sunrise, sunset = sun_crossings(daily, i)
        condition = sky_condition(code, _at(daily.get("cloud_cover_mean"), i))
        daily_out.append({
            "date": _at(d_times, i),
            "high": _at(daily.get("temperature_2m_max"), i),
            "low": _at(daily.get("temperature_2m_min"), i),
            "precipitation_probability": _at(daily.get("precipitation_probability_max"), i),
            "precipitation": _at(daily.get("precipitation_sum"), i),
            "weather_code": code,
            "icon": _icon(condition, runtime),
            "condition": _condition_name(condition, runtime),
            "sunrise": sunrise,
            "sunset": sunset,
            "wind_speed": _at(daily.get("wind_speed_10m_max"), i),
            "wind_gusts": _at(daily.get("wind_gusts_10m_max"), i),
        })

    aqi_out = None
    if aqi_data and isinstance(aqi_data, dict):
        aqi_current = aqi_data.get("current") or {}
        aqi_out = {
            "us_aqi": aqi_current.get("us_aqi"),
            "european_aqi": aqi_current.get("european_aqi"),
            "pm2_5": aqi_current.get("pm2_5"),
            "pm10": aqi_current.get("pm10"),
        }
        india_value = aqi_current.get("india_aqi")
        if india_value is not None:
            from linecast.weather.air import india_aqi_category
            aqi_out["india_aqi"] = round(india_value)
            aqi_out["india_aqi_category"] = india_aqi_category(india_value)
        aqhi = aqi_current.get("aqhi")
        if aqhi is not None:
            from linecast.weather.air import aqhi_category
            aqi_out["aqhi"] = aqhi
            aqi_out["aqhi_category"] = aqhi_category(aqhi)
            computed = aqi_current.get("aqhi_source") == "computed"
            aqi_out["aqhi_source"] = FORECAST_SOURCE if computed else alert_source("CA")

    # An old forecast means every fetch since has failed and the cache
    # stood in; the TUI says so under the header.
    stale = forecast_is_old(data, now)

    return {
        "schema": SCHEMA_VERSION,
        "location": location_name or "",
        "country_code": country_code or None,
        "timezone": data.get("timezone") or None,
        "fetched_at": current.get("time"),
        "stale": stale,
        "summary": comparative_sentence(daily, now, runtime) or None,
        # The paragraph under the TUI's graph, as it reads there
        "narrative": narrative_text(data, now, runtime) or None,
        "units": {
            "temperature": runtime.temp_unit,
            "wind": runtime.wind_unit,
            "precipitation": runtime.precip_unit,
            # Open-Meteo gives snowfall in cm, or inches with the rain
            "snowfall": "cm" if runtime.metric else runtime.precip_unit,
        },
        "current": {
            "time": current.get("time"),
            "temperature": current.get("temperature_2m"),
            "feels_like": current.get("apparent_temperature"),
            "humidity": current.get("relative_humidity_2m"),
            "dew_point": current.get("dew_point_2m"),
            "wind_speed": current.get("wind_speed_10m"),
            "wind_gusts": current.get("wind_gusts_10m"),
            "weather_code": cur_code,
            "condition": _condition_name(cur_condition, runtime),
            "icon": _icon(cur_condition, runtime),
            "observed": current.get("observed"),
            **_canadian(current),
        },
        "today": {
            "high": _at(daily.get("temperature_2m_max"), today_index),
            "low": _at(daily.get("temperature_2m_min"), today_index),
            "sunrise": today_sun[0],
            "sunset": today_sun[1],
            "precipitation_probability": _at(daily.get("precipitation_probability_max"),
                                             today_index),
            "precipitation": _at(daily.get("precipitation_sum"), today_index),
        },
        "hourly": hourly_out,
        "daily": daily_out,
        "alerts": list(alerts or []),
        # Whether that list is the provider's answer: "ok" (it answered,
        # empty or not), "stale" (it did not, and the copy from
        # fetched_at stands in; or it did, with nothing issued since
        # fetched_at, too long ago for a feed still written),
        # "unavailable" (it did not, and there is no copy), or
        # "unsupported" (no feed for the country).
        "alerts_status": alerts_status(alerts),
        "aqi": aqi_out,
        "historical": asdict(historical) if historical is not None else None,
        "sources": {
            "forecast": FORECAST_SOURCE,
            "air_quality": FORECAST_SOURCE,
            "alerts": alert_source(country_code),
        },
    }


def _canadian(record, i=None):
    """Canada's humidex and wind chill, for a place that has them
    (weather.humidex); null where Environment Canada would not report
    one, and absent elsewhere."""
    return {key: record[key] if i is None else _at(record[key], i)
            for key in ("humidex", "wind_chill") if key in record}
