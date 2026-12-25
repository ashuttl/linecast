"""tides --oneline: the next two high and low tides in one line."""

from linecast._i18n import fmt_decimal
from linecast._timefmt import fmt_time_dt


def tides_oneline(station_name, hilo_data, now_local, runtime, dist_nm=None):
    """Return a compact tide summary line.

    Example: ``Casco Bay ▲High 2:14p 9.2ft ▼Low 8:47p 1.1ft``

    *hilo_data* is a list of ``(datetime, height_ft, type_str)`` tuples where
    ``type_str`` is ``"H"`` or ``"L"``.  *dist_nm* is how far the station
    is from the place, told after its name when it is far.
    """
    from linecast.terminal.color import fg, RESET
    from linecast.terminal.theme import theme_fg, ensure_contrast, theme_bg
    from linecast.tides.i18n import ts
    from linecast.tides.stations import _far_label

    text_rgb = ensure_contrast(theme_fg, theme_bg, minimum=4.5)
    TEXT = fg(*text_rgb)

    parts = []

    if station_name:
        short = station_name.split(",")[0].strip()
        parts.append(f"{TEXT}{short}{_far_label(dist_nm, runtime)}")

    if not hilo_data:
        parts.append(f"{TEXT}{ts('no_data', runtime)}")
        return " ".join(parts) + RESET

    # Find the next two tide events (from now onward)
    upcoming = [(dt, h, t) for dt, h, t in hilo_data if dt >= now_local]
    if len(upcoming) >= 2:
        events = upcoming[:2]
    elif len(upcoming) == 1:
        # One upcoming + the most recent past event
        past = [(dt, h, t) for dt, h, t in hilo_data if dt < now_local]
        if past:
            events = [past[-1], upcoming[0]]
        else:
            events = upcoming[:1]
    else:
        # All past: the predictions have run out, and a time with no date
        # beside it would read as today's
        parts.append(f"{TEXT}{ts('no_data', runtime)}")
        return " ".join(parts) + RESET

    use_24h = runtime.use_24h

    for dt, height_ft, typ in events:
        h_display = runtime.convert_height(height_ft)
        is_high = typ == "H"
        arrow = "\u25b2" if is_high else "\u25bc"
        label = ts("high" if is_high else "low", runtime)
        time_str = fmt_time_dt(dt, use_24h=use_24h)
        height = fmt_decimal(h_display, 1, runtime)
        parts.append(f"{TEXT}{arrow}{label} {time_str} {height}{runtime.height_unit}")

    return " ".join(parts) + RESET
