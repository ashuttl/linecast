"""Daily weather row rendering."""

from datetime import datetime
from typing import NamedTuple

from linecast.terminal import theme as _theme
from linecast._i18n import fmt_decimal, fmt_percent, setting, table_for
from linecast.terminal.color import bg, color_mode, fg, RESET, BOLD
from linecast.terminal.textwidth import pad, visible_len
from linecast._runtime import WeatherRuntime, current_runtime
from linecast.weather.cover import sky_condition
from linecast.weather.i18n import _s, _wmo_icons, fmt_wind, precip_unit_label, wmo_label
from linecast._i18n import DAY_NAMES, FULL_DAY_NAMES
from linecast.weather.forecast import _at, local_now
from linecast.weather.style import (
    DIM, MUTED, TEXT, WIND_COLOR, _knockout_ink, _precip_color, _precip_type, _temp_color,
)


_USE_BG_FILL = color_mode() != "none"


# The temperature bar stops shrinking here; below it the row sheds its
# detail columns instead.
MIN_BAR_W = 10
# A bar this wide has room to spell out "Rain" and "Wind" beside it.
FULL_LABEL_BAR_W = 30


def render_daily(data, width, runtime=None, now=None):
    """Daily forecast with temperature range bars.

    `now` is the local time where the forecast is for; the first row is
    labelled "Today" only when it is today by that clock, and by its
    weekday like the rest when the forecast is from an earlier day."""
    return render_daily_mapped(data, width, runtime, now)[0]


def _day_of_month(stamp, lang):
    """The day of the month of an ISO date, as the reader's dates are
    written: the Solar Hijri day where they are Solar Hijri (Persian, by
    default), whose months begin around the Gregorian 21st, else the
    Gregorian day."""
    from linecast.astro.calendars.civil import SOLAR_HIJRI, civil_calendar
    if civil_calendar(lang) == SOLAR_HIJRI:
        from linecast.astro.calendars.solar_hijri import solar_hijri_date
        try:
            return str(solar_hijri_date(datetime.fromisoformat(stamp[:10]).date())[2])
        except ValueError:
            pass
    return stamp[8:10].lstrip("0")


def render_daily_mapped(data, width, runtime=None, now=None):
    """render_daily's lines, with where each row's parts sit.

    Returns (lines, spans): one dict per line, holding the day's index into
    the daily arrays and, under "cols", the 0-based [start, end) columns of
    each part present: "day" (name, icon, and condition), "bar", "rain" (the odds and
    the amount together), "wind".  The live view's hover chip reads them."""
    if runtime is None:
        runtime = current_runtime(WeatherRuntime)
    if now is None:
        now = local_now(data)
    daily = data.get("daily", {})
    times = daily.get("time", [])
    hi_temps = daily.get("temperature_2m_max", [])
    lo_temps = daily.get("temperature_2m_min", [])
    daily = {**daily, "weather_code": day_codes(data, runtime)}
    wmo_codes = daily["weather_code"]
    cover_means = daily.get("cloud_cover_mean") or []

    lines = []
    spans = []

    # With past_days=1: 0=yesterday, 1=today, 2+=forecast
    # Show today (1) through end for scale, display 2+ as forecast rows
    display_end = min(len(times), 8)
    if display_end < 3:
        return lines, spans

    # Common temperature scale across today + all forecast days.  A day
    # can have a null high or low; it is left out of the scale, and below
    # it gets no row, there being no bar to draw.
    all_lo = [lo_temps[i] for i in range(1, display_end)
              if i < len(lo_temps) and lo_temps[i] is not None]
    all_hi = [hi_temps[i] for i in range(1, display_end)
              if i < len(hi_temps) and hi_temps[i] is not None]
    if not all_lo or not all_hi:
        return lines, spans

    # The bars keep the week's own scale whatever --temp-range says: on
    # the location's they shrink to slivers, and the curve above already
    # shows the week against it.
    scale_min = min(all_lo)
    scale_max = max(all_hi)

    # Measure widest right-side detail columns across all days for alignment
    lang = runtime.lang
    day_name_list = table_for(FULL_DAY_NAMES if setting(lang, "list_full_day_names")
                              else DAY_NAMES, lang)
    day_col_w = max(visible_len(n) for n in day_name_list + [_s("today_short", runtime)])
    left_prefix_w = day_col_w + 2 + 2 + 2  # "day  ic  "
    # A window too narrow even for a bare bar has no room for these rows,
    # and a row wider than the window wraps and shifts the whole dashboard.
    if width < left_prefix_w + MIN_BAR_W:
        return lines, spans
    # The condition in words beside its icon, named as the icon draws it.
    # The words go first as the window narrows: the icon says the same.
    conditions = [sky_condition(_at(wmo_codes, i) or 0, _at(cover_means, i))
                  for i in range(display_end)]
    labels = [wmo_label(c, lang) for c in conditions]
    label_w = max(visible_len(labels[i]) for i in range(1, display_end))
    dates = [""] + [_s("day_of_month", runtime, d=_day_of_month(times[i], lang))
                    if len(times[i]) >= 10 else ""
                    for i in range(1, display_end)]
    date_w = max(visible_len(d) for d in dates)
    day_raw = [_day_details(daily, i, runtime) for i in range(1, display_end)]

    columns, label_w, date_w, left_prefix_w = _fit_columns(
        day_raw, width, left_prefix_w, label_w, date_w, runtime)
    if date_w:
        day_col_w += date_w + 1
    bar_w = max(MIN_BAR_W, width - left_prefix_w - columns.right_w)

    # Ensure outside labels always fit
    max_lo_label = max(len(f"{round(lo)}°") for lo in all_lo)
    max_hi_label = max(len(f"{round(hi)}°") for hi in all_hi)
    inner_w = bar_w - 1 - max_lo_label - max_hi_label
    if inner_w < 1:
        inner_w = 1
    actual_range = max(scale_max - scale_min, 1)
    deg_per_char = actual_range / max(inner_w, 1)
    scale_min = scale_min - max_lo_label * deg_per_char
    scale_max = scale_max + max_hi_label * deg_per_char
    scale_range = max(scale_max - scale_min, 1)

    icons = _wmo_icons(runtime)

    today = now.date().isoformat()
    for i in range(1, display_end):
        is_today = i == 1 and times[i] == today
        if is_today:
            # the word in full where the column has room, as the dates give it
            day_name = _s("today", runtime)
            if visible_len(day_name) > day_col_w:
                day_name = _s("today_short", runtime)
        else:
            try:
                dt = datetime.fromisoformat(times[i])
                day_name = day_name_list[dt.weekday()]
            except Exception:
                day_name = "???"
        if date_w and not is_today:
            day_name += (" " * (day_col_w - date_w - visible_len(day_name))
                         + pad(dates[i], date_w, '>'))
        day_name = day_name + " " * (day_col_w - visible_len(day_name))
        if is_today:
            day_name = f"{BOLD}{day_name}{RESET}{TEXT}"

        wmo = _at(wmo_codes, i) or 0
        icon = icons.get(conditions[i], icons[0])
        if label_w:
            icon += f"  {pad(labels[i], label_w)}"
        # A calm day's condition recedes, so the days with weather in them
        # stand out.  Calm is a day with nothing for the columns to the
        # right: no odds, no amount, no wind, even where they have been
        # dropped for width.
        raw = day_raw[i - 1]
        if not (raw.amount or raw.odds or raw.wind):
            icon = f"{MUTED}{icon}{TEXT}"
        hi = _at(hi_temps, i)
        lo = _at(lo_temps, i)
        if hi is None or lo is None:
            continue

        bar = _temp_bar(lo, hi, scale_min, scale_range, bar_w, runtime)

        # Build the line with aligned right-side columns
        line = f"{TEXT}{day_name}  {icon}  {bar}"
        bar_start = visible_len(day_name) + 2 + visible_len(icon) + 2
        cols = {"day": (0, bar_start), "bar": (bar_start, bar_start + bar_w)}
        cursor = bar_start + bar_w

        precip_s, prob_s, wind_s = columns.details[i - 1]
        pcolor = _precip_color(wmo)
        # Pad by terminal columns, not code points: CJK labels are double-width.
        # The odds and the amount are one part, "rain": they answer as one.
        rain = []
        if columns.prob_w:
            line += f"  {pcolor}{pad(prob_s, columns.prob_w, '>')}"
            if prob_s:
                rain.append((cursor + 2, cursor + 2 + columns.prob_w))
            cursor += 2 + columns.prob_w
        if columns.precip_w:
            if columns.shared and wind_s and not precip_s:
                line += f"  {WIND_COLOR}{pad(wind_s, columns.precip_w)}"
                cols["wind"] = (cursor + 2, cursor + 2 + columns.precip_w)
            else:
                line += f"  {pcolor}{pad(precip_s, columns.precip_w)}"
                if precip_s:
                    rain.append((cursor + 2, cursor + 2 + columns.precip_w))
            cursor += 2 + columns.precip_w
        if rain:
            cols["rain"] = (rain[0][0], rain[-1][1])
        if columns.wind_w and not columns.shared:
            line += f"  {WIND_COLOR}{pad(wind_s, columns.wind_w)}"
            if wind_s:
                cols["wind"] = (cursor + 2, cursor + 2 + columns.wind_w)
            cursor += 2 + columns.wind_w

        lines.append(f"{line}{RESET}")
        spans.append({"index": i, "cols": cols})

    return lines, spans


class _Details(NamedTuple):
    """A day's figures for the columns right of its bar, as text; each
    is "" when the day has none worth showing."""
    amount: str   # the precipitation: 0.25″, or a snowy day's snow
    odds: str     # its chance, over 25%
    wind: str     # the day's strongest wind, over 25 km/h
    kind: str     # what falls: the word for rain, snow, or a mix


def _day_details(daily, i, runtime):
    """Day `i`'s _Details, from the daily series."""
    # a null is a day the model has no figure for: nothing to show
    precip_i = _at(daily.get("precipitation_sum"), i) or 0
    prob_i = _at(daily.get("precipitation_probability_max"), i) or 0
    wind_i = _at(daily.get("wind_speed_10m_max"), i) or 0
    wmo_i = _at(daily.get("weather_code"), i) or 0
    precip_amt = ""
    ptype = ""
    # 0.04" is 1 mm, so the same rain earns a row in either unit.  A
    # tenth of an inch is 2.5 mm, too coarse to name amounts that
    # small honestly, so inches take a second decimal under one.
    snow_i = _at(daily.get("snowfall_sum"), i) or 0
    if precip_i >= (1 if runtime.metric else 0.04):
        ptype = _s(_precip_type(wmo_i), runtime)
        if _precip_type(wmo_i) == "Snow" and daily.get("snowfall_sum"):
            # A snowy day's amount is the snow, as it lies, not the
            # water it melts to: "Snow 3.5″", not "Snow 0.50″"
            precip_amt = fmt_day_snow(snow_i, runtime)
        elif runtime.metric:
            sep = _s("metric_unit_sep", runtime)
            precip_amt = f"{precip_i:.0f}{sep}{precip_unit_label(runtime)}"
        else:
            unit = _s('precip_inch', runtime)
            precip_amt = fmt_decimal(precip_i, 1 if precip_i >= 1 else 2, runtime) + unit
    prob_s = fmt_percent(prob_i, runtime) if prob_i > 25 else ""
    wind_amt = (
        fmt_wind(wind_i, runtime)
        if runtime.wind_kmh(wind_i) > 25
        else ""
    )
    return _Details(precip_amt, prob_s, wind_amt, ptype)


class _Columns(NamedTuple):
    """The detail columns right of the bars: each day's text for them,
    and each column's width, 0 where no day has anything in it."""
    details: list     # (amount, odds, wind) per day, as the row prints them
    precip_w: int
    prob_w: int
    wind_w: int
    right_w: int      # all of them, with the gaps before them
    shared: bool      # rain and wind in one column


def _measure_details(days, shared, compact, runtime, dropped=()):
    """The _Columns for `days` (their _Details).  Full, the amount is
    named ("Rain 0.25″") and so is the wind; `compact` leaves the words
    off, the colored amount and its unit being context enough.  The
    fields in `dropped` are left empty."""
    details = []
    mp, mpr, mw = 0, 0, 0
    for precip_amt, prob_s, wind_amt, ptype in days:
        if "precip" in dropped:
            precip_amt = ""
        if "prob" in dropped:
            prob_s = ""
        if "wind" in dropped:
            wind_amt = ""
        if compact:
            precip_s = precip_amt
            wind_s = wind_amt
        else:
            precip_s = f"{ptype} {precip_amt}" if precip_amt else ""
            wind_s = f"{_s('wind', runtime)} {wind_amt}" if wind_amt else ""
        details.append((precip_s, prob_s, wind_s))
        if precip_s:
            mp = max(mp, visible_len(precip_s))
        if prob_s:
            mpr = max(mpr, visible_len(prob_s))
        if wind_s:
            mw = max(mw, visible_len(wind_s))
    if shared:
        mp = mw = max(mp, mw)
    right_w = 0
    if mpr:
        right_w += 2 + mpr
    if mp:
        right_w += 2 + mp
    if mw and not shared:
        right_w += 2 + mw
    return _Columns(details, mp, mpr, mw, right_w, shared)


def _fit_columns(days, width, prefix_w, label_w, date_w, runtime):
    """The rows' detail columns, and the widths of the condition and the
    date beside the icon, as they fit `width`: (columns, label_w, date_w,
    prefix_w), a width 0 where its part was given up, and prefix_w the
    cells left of the bar with the parts kept."""
    # Rain and wind share a column when no day shows both: the amount then
    # sits where the wind would, and the row has one fewer column to fit.
    shared = not any(day.amount and day.wind for day in days)

    # What the bar can spare over FULL_LABEL_BAR_W goes to words, and as
    # the window narrows they give way in turn: first "Rain" and "Wind",
    # whose colored amounts and units carry the meaning on their own,
    # then the condition, whose icon says the same, then the date.
    for compact, with_label, with_date in ((False, True, True), (True, True, True),
                                           (True, False, True), (True, False, False)):
        columns = _measure_details(days, shared, compact, runtime)
        extra = (label_w + 2) * with_label + (date_w + 1) * with_date
        if width - prefix_w - extra - columns.right_w >= FULL_LABEL_BAR_W:
            break
    label_w *= with_label
    date_w *= with_date
    prefix_w += (label_w + 2 if label_w else 0) + (date_w + 1 if date_w else 0)

    # Narrower still: the bar will not shrink past its floor, so the detail
    # columns go one at a time -- wind, then the odds, then the amount --
    # rather than have the row run off the edge and wrap onto the next.
    dropped = []
    for field in ("wind", "prob", "precip"):
        if prefix_w + MIN_BAR_W + columns.right_w <= width:
            break
        dropped.append(field)
        columns = _measure_details(days, shared, True, runtime, dropped)
    return columns, label_w, date_w, prefix_w


def _temp_bar(lo, hi, scale_min, scale_range, bar_w, runtime):
    """A day's range from `lo` to `hi` as a bar `bar_w` cells wide on the
    week's scale, filled in the temperatures' colors, with the low and
    the high knocked out of it where they fit and beside it where not."""
    # The scale was padded so the week's lowest low sits exactly its
    # label's width in; float error can land it at 2.9999…, and a
    # plain int() would then push the label off the left edge.
    lo_pos = int(round((lo - scale_min) / scale_range * (bar_w - 1), 9))
    hi_pos = int(round((hi - scale_min) / scale_range * (bar_w - 1), 9))
    hi_pos = max(hi_pos, lo_pos + 1)  # at least 1 char wide

    lo_label = f"{round(lo)}°"
    hi_label = f"{round(hi)}°"
    lo_len = len(lo_label)
    hi_len = len(hi_label)
    filled_w = hi_pos - lo_pos + 1

    # Decide label placement: inside (knocked out) or outside
    both_inside = filled_w >= lo_len + hi_len + 2
    hi_inside = not both_inside and filled_w >= hi_len + 1
    lo_inside = both_inside

    lo_r, lo_g, lo_b = _temp_color(lo, runtime)
    hi_r, hi_g, hi_b = _temp_color(hi, runtime)

    # A label knocked out of the bar reads against the fill, not the
    # page: dark over a warm bar, white over a cold one's deep blue.
    # The ink is picked once per label, from the fill at the label's
    # middle cell, so a number never changes color part-way through.
    span = max(1, hi_pos - lo_pos)
    lo_mid = lo + (hi - lo) * (lo_len / 2) / span
    hi_mid = lo + (hi - lo) * (filled_w - hi_len / 2) / span
    lo_ink = fg(*_knockout_ink(_temp_color(lo_mid, runtime)))
    hi_ink = fg(*_knockout_ink(_temp_color(hi_mid, runtime)))

    cells = []
    for bx in range(bar_w):
        if lo_pos <= bx <= hi_pos:
            t_frac = (bx - lo_pos) / max(1, hi_pos - lo_pos)
            temp_at = lo + (hi - lo) * t_frac
            r, g, b = _temp_color(temp_at, runtime)
            rel = bx - lo_pos
            if lo_inside and rel < lo_len:
                cells.append((lo_label[rel], f"{bg(r, g, b)}{lo_ink}{BOLD}"))
            elif both_inside and rel >= filled_w - hi_len:
                hi_idx = rel - (filled_w - hi_len)
                cells.append((hi_label[hi_idx], f"{bg(r, g, b)}{hi_ink}{BOLD}"))
            elif hi_inside and not both_inside and rel >= filled_w - hi_len:
                hi_idx = rel - (filled_w - hi_len)
                cells.append((hi_label[hi_idx], f"{bg(r, g, b)}{hi_ink}{BOLD}"))
            else:
                # Background-painted cells avoid seam artifacts between block glyphs.
                if _USE_BG_FILL:
                    cells.append((" ", f"{bg(r, g, b)}"))
                else:
                    cells.append(("\u2588", f"{fg(r, g, b)}"))
        else:
            cells.append(("\u2500", f"{DIM}"))

    # Overlay outside labels adjacent to filled region
    if not lo_inside:
        label_start = lo_pos - lo_len
        if label_start >= 0:
            for j, ch in enumerate(lo_label):
                cells[label_start + j] = (ch, f"{fg(lo_r, lo_g, lo_b)}")
    if not (both_inside or hi_inside):
        label_start = hi_pos + 1
        if label_start + hi_len <= bar_w:
            for j, ch in enumerate(hi_label):
                cells[label_start + j] = (ch, f"{fg(hi_r, hi_g, hi_b)}")

    return "".join(f"{prefix}{ch}{RESET}" for ch, prefix in cells)


# Open-Meteo's snowfall is seven times the snow's water: 7 cm of snow to
# 10 mm of water, 3.5 in to 0.5 in.
SNOW_PER_WATER = 7


def snow_water(snow, runtime):
    """The water in a snowfall, in the precipitation's unit (mm from cm)."""
    return (snow or 0) / SNOW_PER_WATER * (10 if runtime.metric else 1)


def mostly_snow(snow, water, runtime):
    """Whether snow, melted, is at least half of an amount of water: a
    day given as the depth of its snow rather than its water.  A day
    coded as snow for a flurry in a day of rain is still its rain."""
    melted = snow_water(snow, runtime)
    return melted > 0 and 2 * melted >= (water or 0)


# With this much snow in it a day is called snow however much rain comes
# with it: an inch, 2.5 cm.
_SNOW_TO_NAME_CM = 2.5

# The rain as hard as each kind of snow, for a day of rain whose hours
# are not there to say how hard it rains.
_RAIN_FOR_SNOW = {71: 61, 73: 63, 75: 65, 77: 61, 85: 80, 86: 82}


def day_codes(data, runtime):
    """Each day's weather code, with a day of rain called rain.

    Open-Meteo gives a day the highest code among its hours, and snow's
    codes are above rain's, so an hour of wet snow after an inch of rain
    makes the whole day "Light snow".  A day coded as snow keeps its code
    when the snow is at least half of the water (mostly_snow) or an inch
    deep, and otherwise takes the highest code of its hours of rain or
    ice.  With no such hour it is snow after all."""
    daily, hourly = data.get("daily") or {}, data.get("hourly") or {}
    codes = list(daily.get("weather_code") or [])
    snowfall = daily.get("snowfall_sum")
    if not snowfall:
        # A forecast cached before the snowfall was asked for
        return codes
    for i, code in enumerate(codes):
        water = _at(daily.get("precipitation_sum"), i) or 0
        snow = _at(snowfall, i) or 0
        depth_cm = snow if runtime.metric else snow * 2.54
        if (code not in _RAIN_FOR_SNOW or not water or mostly_snow(snow, water, runtime)
                or depth_cm >= _SNOW_TO_NAME_CM):
            continue
        day = _at(daily.get("time"), i)
        wet = [c for t, c in zip(hourly.get("time") or [], hourly.get("weather_code") or [])
               if day and str(t).startswith(day) and c is not None and c >= 51]
        rain = [c for c in wet if c not in _RAIN_FOR_SNOW]
        if rain:
            codes[i] = max(rain)
        elif not wet:
            codes[i] = _RAIN_FOR_SNOW[code]
    return codes


def fmt_day_snow(snow, runtime):
    """A snowy day's snow, or "" for less than the tenth it is given to."""
    return fmt_snow_amount(snow, runtime) if snow >= 0.05 else ""


def fmt_snow_amount(amount, runtime):
    """A depth of snow with its unit: centimetres, or inches where the
    rain is in inches, as Open-Meteo gives snowfall.  A tenth under ten."""
    places = 0 if amount >= 10 else 1
    if runtime.metric:
        return (f"{fmt_decimal(amount, places, runtime)}{_s('metric_unit_sep', runtime)}"
                f"{_s('unit_cm', runtime)}")
    return fmt_decimal(amount, places, runtime) + _s("precip_inch", runtime)


def fmt_precip_amount(amount, runtime):
    """An amount of precipitation with its unit, as the daily rows show it."""
    if runtime.metric:
        return (f"{fmt_decimal(amount, 1, runtime)}{_s('metric_unit_sep', runtime)}"
                f"{precip_unit_label(runtime)}")
    unit = _s("precip_inch", runtime)
    return fmt_decimal(amount, 1 if amount >= 1 else 2, runtime) + unit

_theme.track_imports(globals(), "linecast.weather.style")
