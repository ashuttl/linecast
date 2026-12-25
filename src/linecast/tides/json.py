"""Machine-readable JSON payload for `tides --json`.

Builds a plain-dict snapshot of tide predictions for external consumers
(e.g. a desktop widget). Heights arrive in feet (the internal unit for all
providers) and are converted per TidesRuntime; times are minute-precision
local ISO strings in station time. A missing station yields a payload with
null/empty fields rather than an error.
"""

from linecast._timefmt import iso_minutes

SCHEMA_VERSION = 1

MAX_EVENTS = 6
SERIES_PAST_HOURS = 6
SERIES_FUTURE_HOURS = 24
SERIES_STEP_MINUTES = 30


def build_payload(station_name, runtime, now_local, predictions, hilo,
                  station_id=None, source=None, tz_name=None, location=None,
                  dist_nm=None):
    """Build the `tides --json` payload dict from preloaded data.

    predictions: [(dt, height_ft)] sorted; hilo: [(dt, height_ft, "H"|"L")].
    Either may be None/empty — the payload degrades to nulls and [].
    dist_nm: how far the station is from the place, in nautical miles.
    """
    from linecast.tides.chart import as_instant, has_height, hours_after, interp_height
    from linecast.tides.stations import _in_units

    predictions = predictions or []
    hilo = hilo or []
    convert = runtime.convert_height

    # A naive now beside aware data (a station whose metadata gave no
    # zone, with predictions that carry one) cannot be compared with it.
    # The naive now is machine time, so the same instant read in the
    # data's zone is the honest fix.
    if now_local.tzinfo is None:
        for dt, *_rest in (*predictions[:1], *hilo[:1]):
            if dt.tzinfo is not None:
                now_local = now_local.astimezone(dt.tzinfo)
                break

    # as instants in time order, once, as the chart's window keeps them:
    # each step's height is then read by the hours that pass, and quickly
    predictions = sorted(((as_instant(t), h) for t, h in predictions), key=lambda p: p[0])

    events = []
    for dt, height, typ in sorted(hilo):
        if dt >= now_local and len(events) < MAX_EVENTS:
            events.append({
                "kind": "high" if typ == "H" else "low",
                "time": iso_minutes(dt),
                "height": round(convert(height), 2),
            })

    series = []
    if predictions:
        first, last = predictions[0][0], predictions[-1][0]
        # Stepped by the hours that pass, not by the clock, so the hour
        # the clocks repeat is read twice and the hour they skip is not
        steps = (SERIES_PAST_HOURS + SERIES_FUTURE_HOURS) * 60 // SERIES_STEP_MINUTES
        for k in range(steps + 1):
            t = hours_after(now_local, k * SERIES_STEP_MINUTES / 60 - SERIES_PAST_HOURS)
            if first <= t <= last:
                series.append({
                    "time": iso_minutes(t),
                    "height": round(convert(interp_height(t, predictions)), 2),
                })
    now_height = (round(convert(interp_height(now_local, predictions)), 2)
                  if has_height(now_local, predictions) else None)

    return {
        "schema": SCHEMA_VERSION,
        "location": location or station_name or "",
        "timezone": tz_name or None,
        "fetched_at": iso_minutes(now_local),
        "station": station_name or None,
        "units": {
            "height": "m" if runtime.metric else "ft",
            "distance": "km" if runtime.metric else "mi",
        },
        "events": events,
        "series": series,
        "now_height": now_height,
        # Extras a widget would want: which provider and station served this.
        "station_id": station_id or None,
        "source": source or None,
        # From the place asked about; null for a station asked for by name
        "station_distance": (None if dist_nm is None
                             else round(_in_units(dist_nm, runtime.metric), 1)),
    }
