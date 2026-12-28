"""English: the reference.

Every key any language can have is here, with notes on what it is
for; a key another language leaves out reads in English.
"""


# The language's name in itself, as `linecast language` lists it:
# "English", "Français", "日本語".  Every interface language shows
# the same name, so a reader finds their own language in the list
# whatever the list is in.  CLDR's name for the language in that
# language, capitalised as the language starts an entry in a list or
# a menu.  A regional variant names itself ("Français canadien").
LANGUAGE_NAME = "English"


# How the language writes numbers, times, and durations, and what else
# follows it.  Another language's file lists only the settings where it
# differs from the default each note gives; a regional variant's, only
# where it differs from its base language's.
SETTINGS = {
    # The decimal mark: "11.3 mm", "11,3 mm".  Default ".".
    "decimal": ".",
    # A whole-number percentage, {n} the number: "40%", "%40", "40 %".
    # Default "{n}%".
    "percent": "{n}%",
    # The language's own digits, zero to nine, where it writes numbers
    # in them: "۰۱۲۳۴۵۶۷۸۹".  `linecast digits latin` keeps 0-9.
    # Default None, 0-9.
    "digits": None,
    # True for a language written right to left.  Its strings stay in
    # logical order here; linecast puts each row in display order, and
    # the views run their charts from the right edge.  Default False.
    "rtl": False,
    # Whether a time inside a sentence can be a 12-hour time in the
    # language's own words, as English's "6pm" and Greek's "6 το
    # απόγευμα" are, when the user has chosen the 12-hour clock.  Other
    # languages write the 24-hour clock in running text whatever the
    # country's habit: a French reader looking at Montréal gets "vers
    # 18h", as Environment Canada writes it.  Swahili has a further
    # reason: it counts the hours from dawn, so "saa 1pm" would read as
    # seven in the morning.  Default False.
    "sentence_12h": True,
    # How a duration is written from its parts: days, hours, minutes,
    # and seconds, {v} the number; "join" goes between the parts, and
    # "pad" zero-pads the minutes after an hour.  The default is the
    # unit letters, which read as symbols in any layout ("6h 07m",
    # "2d 4h"); a language whose readers would not read h and m as its
    # own writes the words ("۶ ساعت و ۷ دقیقه").
    "duration": {"d": "{v}d", "h": "{v}h", "m": "{v}m", "s": "{v}s", "join": " ", "pad": True},
    # Which counts take which plural form, as CLDR draws the lines, for
    # the keys with _one, _few, and _many forms: "east_slavic" (Russian,
    # Ukrainian), "polish", "czech", "romanian", "icelandic", "hebrew",
    # "arabic", "welsh", "irish". Arabic and Welsh also use
    # zero, two, and other; Hebrew uses two and other; Irish uses two, few
    # for 3 to 6, many for 7 to 10, and other for the rest. A language that needs
    # Ukrainian), "polish", "czech", "romanian", "icelandic", "lithuanian",
    # "hebrew", "arabic", "welsh". Arabic and Welsh also use
    # zero, two, and other; Hebrew uses two and other; Lithuanian uses
    # other for 0 and 10 to 20, whose noun takes the genitive plural, and
    # many for a fraction. A language that needs
    # a rule of its own can ask for one.  Default "one_many": 1 is one,
    # everything else many.
    "plural": "one_many",
    # The script the language is written in, as the first word of its
    # letters' Unicode names: "CYRILLIC", "ARABIC", "CJK", or a tuple of
    # them for a language written in several, as Japanese is in kanji
    # and kana.  A map place with no name in the language shows its
    # local name when that is in this script, before the Latin
    # transliteration.  Default None, the Latin alphabet.
    "script": None,
    # Whether the sky chart sets constellation names in capitals, a
    # convention of the alphabets that have them.  Default True.
    "capitals": True,
    # Whether the daily forecast lists days by their full names, where
    # the short names would not read in a list.  Default False.
    "list_full_day_names": False,
    # Whether the sun's year chart labels a narrow month axis by number
    # rather than by first letter, where the letters would repeat or
    # mean nothing.  Default False.
    "numeric_month_axis": False,
    # Whether the equinoxes and solstices keep their northern names in
    # the southern hemisphere, where the language names them for the
    # month or the solar term rather than the season.  Default False.
    "absolute_seasons": False,
    # Metric wind speeds: "km/h", or "m/s" where the country's weather
    # service gives them so (Japan, Korea, the Nordic countries, Russia,
    # Ukraine, the Czech Republic).  The Chinese, Greek, and Vietnamese
    # services use the Beaufort scale, which is another thing
    # altogether, so those stay on km/h.  Default "km/h".
    "metric_wind": "km/h",
    # The traditional calendar the moon view shows beside the phase:
    # "chinese", "japanese", "korean", "vietnamese", "thai", "islamic",
    # "hebrew".  Default None.
    "calendar": None,
    # The calendar dates are written in: "gregorian" or "solar_hijri".
    # Default "gregorian".
    "civil_calendar": "gregorian",
    # The traditional hours sunshine reads by default: "swahili".
    # Default None.
    "hours": None,
    # The sky culture the sky chart draws by default: "chinese".
    # Default None, the IAU constellations.
    "sky_culture": None,
}


DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


FULL_DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
# In full, for a title with room for it: "October 2026"
FULL_MONTHS = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]


# The months of the Solar Hijri calendar, Iran's civil calendar, in
# which Persian writes every date and which `linecast dates solar-hijri`
# chooses in any language: the moon's panel and month grid and the
# sunshine year's axis and hover ("1 Mehr 1405").  These are the
# customary English transliterations of فروردین to اسفند.  A language
# whose dates bend the month's name may add the form a date takes under
# the key with "_in_date" ("mehr_in_date": Russian's "1 мехра 1405",
# the genitive); a date reads it, and a month heading a calendar keeps
# the name as it stands.
SOLAR_HIJRI_MONTHS = {
    "farvardin": "Farvardin",
    "ordibehesht": "Ordibehesht",
    "khordad": "Khordad",
    "tir": "Tir",
    "mordad": "Mordad",
    "shahrivar": "Shahrivar",
    "mehr": "Mehr",
    "aban": "Aban",
    "azar": "Azar",
    "dey": "Dey",
    "bahman": "Bahman",
    "esfand": "Esfand",
}


MONTH_DAY = "{month} {day}"


MOON_PHASES = ["New Moon", "Waxing Crescent", "First Quarter", "Waxing Gibbous",
               "Full Moon", "Waning Gibbous", "Last Quarter", "Waning Crescent"]


HELP = {
    # The settings panel: its name, its last row, and what saving says.
    "settings": "settings",
    "save_settings": "Save changes",
    "unsaved": "not saved",
    "saved": "saved",
    "settings_saved": "Saved as default.",
    "hint_colors": "colors",
    # The weather month view's footer hint for m, which switches the chart
    # between hourly temperatures and their departures from the average:
    # a short word for the display mode, not a means of travel
    "hint_mode": "mode",
    # The footer hint for v, which moves on to the app's next view
    "hint_view": "switch view",
    "weather_views": "forecast / month / year view",
    "month_colors": "temperature / departure from average",
    "history_refresh": "refresh hourly history",
    "hint_help": "help",
    "key_wheel": "wheel",
    "key_space": "space",
    "key_hover": "hover",
    "key_click": "click",
    "key_drag": "drag",
    "key_enter": "enter",
    "forecast": "browse forecast",
    "now": "return to now",
    "alert": "read an alert",
    "radar_hover": "read alerts, temperature, and wind",
    "browser": "open alert in browser",
    "refresh": "refresh forecast",
    "time30": "move time by 30 minutes",
    "time15": "move time by 15 minutes",
    "year": "day / year view",
    # The year view's c: it steps the bars through their colorings (warm
    # and cool fringe, temperature colors, plain)
    "bar_colors": "bar colors",
    "sun_times": "sunrise and sunset times",
    "turn_moon": "turn the Moon",
    "hide_text": "hide / show the text",
    "calendar": "disc / calendar view",
    "months": "move by one month",
    "years": "move by one year",
    "days": "move by one day",
    "ends": "start / end",
    "tide_views": "day / month / year / makeup view",
    "tide_views_no_year": "day / month view",
    "tide_times": "the water at that hour",
    "moon_times": "phase and rise / set times",
    "day": "open day in disc view",
    "look": "look around",
    "target": "go to target; again to rising time",
    "figures": "constellation figures / names",
    "cultures": "sky cultures",
    "calendars": "traditional calendars",
    "play_time": "play time: hour / day / week per second",
    "compass": "face N, NE, E, SE, S, SW, W, NW",
    "zenith": "look straight up",
    "moon": "face the Moon when it is up",
    "frames": "step frames and pause",
    "play": "play / pause (pause returns to now)",
    "temperature": "temperature layer",
    "wind": "wind layer",
    "alerts": "alert layer",
    "theme": "choose theme",
    "satellite": "radar / satellite",
    # The panel's own words, and the controls more than one view lists
    "help_title": "keys",
    "help_close": "esc close",
    "help_pan": "pan",
    "help_hover": "identify",
    "help_zoom": "zoom",
    "help_search": "search",
    "help_keys": "this list",
    "help_quit": "quit",
}


WEATHER = {
    "month_temperature": "Hourly temperature",
    "month_departure": "Departure from {span} hourly average",
    # The departure legend's chips, coolest first: "−10°C from average",
    # "−5°C", "average", "+5°C", "+10°C".  The first chip says what the
    # numbers are measured from, so they are not read as temperatures;
    # {value} is a signed difference with its unit.  The zero chip is
    # the average itself, the noun month_colors uses.
    "month_from_average": "{value} from average",
    "month_at_average": "average",
    "month_estimate": "Recent model estimate",
    "month_repeat": "Repeated clock hour: mean of both readings",
    "month_small": "This view needs at least {cols} columns and {rows} rows.",
    "month_loading": "Loading hourly history…",
    "month_unavailable": "Hourly history unavailable.",
    "month_partial": "Some hourly history is unavailable.",
    "month_average": "Average: same clock hour, dates within seven days, ten years.",
    "month_rows": "Two days share a row in short terminals; hover reads both.",
    "month_missing": "Missing hours stay blank; repeated clock hours are averaged.",
    "month_extremes": "Right column: lowest and highest hourly readings in each row.",
    # The day of the month after the day's name in the daily forecast,
    # as the language writes it alone; Japanese "日 27" would read as
    # "Sunday, day 27" twice over, so it is "27日".
    "day_of_month": "{d}",
    "today": "Today",
    "today_short": "Tod",
    "forecast_stale": "This forecast is from {day}; a newer one could not be fetched.",
    "forecast_stale_at": ("This forecast is from {day}; a newer one could not be "
                          "fetched at {time}."),
    "forecast_fetching": "Fetching a newer forecast…",
    # The spinner on the terminal while the forecast first loads, before
    # the view is drawn
    "loading": "Loading",
    "alerts_unavailable": "Alerts could not be checked.",
    "alerts_stale": "Alerts as of {when}; could not check for newer ones.",
    "retry_run": "Run again to retry.",
    "retry_key": "Press r to retry.",
    # A data credit, {source} the provider's own name: the weather view's
    # help panel credits the forecast's ("Weather data by Open-Meteo"),
    # and the radar's footer its tiles' ("Weather data by RainViewer",
    # "Weather data by LibreWXR · CC BY 4.0"), so it says weather data
    # in general, not the forecast.
    "credit_forecast": "Weather data by {source}",
    "credit_alerts": "Alerts by {source}",
    "credit_current": "Current conditions by {source}",
    "credit_observed": "Observed at {time} from {place}, {distance} away",
    "metric_unit_sep": "",
    "unit_kmh": "km/h",
    "unit_ms": "m/s",
    "unit_mph": "mph",
    "unit_kn": "kn",
    "unit_mm": "mm",
    # The distance to the reporting station, in the credit line
    "unit_km": "km",
    "unit_mi": "mi",
    "unit_cm": "cm",
    "feels": "feels",
    # Canada's own indices, which stand in for "feels" at a place in
    # Canada: "humidex 34", "wind chill −25".  A language without them
    # shows the feels-like temperature there, as everywhere else.
    "humidex": "humidex",
    "wind_chill": "wind chill",
    "wind": "Wind",
    "gusts": "gusts",
    "humidity": "Humidity",
    "chance": "{p} chance",
    "chance_of": "{p} chance of {what}",
    "amount_between": "{amount} between {a} and {b}",
    "amount_all_day": "{amount} through the day",
    "cloud": "Cloud {p}",
    "heaviest_around": "heaviest around {time}",
    "dew_pt": "Dew pt",
    "uv": "UV",
    "aqi": "AQI",
    "aqhi": "AQHI",
    "precip_inch": "″",
    # Units in running prose, spelled and spaced as a sentence has
    # them: "12 mm of rain", "gusts to 30 mph", "3 inches of snow"
    "metric_unit_sep_prose": "\u00a0",
    "precip_inch_prose": "{n}\u00a0inches",
    # An alert's end: "until Sun 20:00". {time_dat} is the same time
    # with the Turkish dative on it, "Paz 20:00'ye".
    "until": "until {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "The humidity is making it feel warmer",
    "feels_sun": "The sun is making it feel warmer",
    "feels_wind": "The wind is making it feel cooler",
    "feels_dry": "The dry air is making it feel cooler",
    # In cold air the same push is "colder": a person says cooler of
    # a warm day
    "feels_wind_cold": "The wind is making it feel colder",
    "feels_dry_cold": "The dry air is making it feel colder",
    # Comparative line: the day's high against the other day's,
    # "warmer" and "cooler" as a forecaster says it, not the "high …
    # higher" of the literal.
    # Where the language has the "by" forms, the number stands in
    # for "much" and the plain comparison; a small change stays "a
    # bit".
    "degrees": "{n}°",
    "same_temp": "about the same as {ref_day}",
    "bit_warmer": "a bit warmer than {ref_day}",
    "bit_cooler": "a bit cooler than {ref_day}",
    "warmer": "warmer than {ref_day}",
    "cooler": "cooler than {ref_day}",
    "much_warmer": "much warmer than {ref_day}",
    "much_cooler": "much cooler than {ref_day}",
    "warmer_by": "{diff} warmer than {ref_day}",
    "cooler_by": "{diff} cooler than {ref_day}",
    "today_subj": "Today's high",
    "tomorrow_subj": "Tomorrow's high",
    "yesterday": "yesterday's",
    "today_ref": "today's",
    "will_be": "{subject} will be {comparison}",
    # When the sentence before has already said "tomorrow"
    "will_be_then": "The high will be {comparison}",
    # Tomorrow's high, when it is a change from today's and the
    # comparison is still about yesterday: "It will get up to 30°
    # tomorrow afternoon".  A cooler day gets "only" that far.
    "high_up_to": "It will get up to {temp} {time}",
    "high_only_up_to": "It will only get up to {temp} {time}",
    # The next sharp change in the week's highs after tomorrow, and
    # the change back when one follows: "Much cooler on Sunday",
    # "Cooler on Sunday, then warmer again on Monday".  {day} and
    # {then} are the "on Sunday" of the rain sentences; {change} is
    # one of the four sentences above it.
    "highs_warmer": "Warmer {day}",
    "highs_cooler": "Cooler {day}",
    "highs_much_warmer": "Much warmer {day}",
    "highs_much_cooler": "Much cooler {day}",
    "highs_then_cooler": "{change}, then cooler again {then}",
    "highs_then_warmer": "{change}, then warmer again {then}",
    # Precipitation line
    "ending": "{desc} ending {time}",
    "continuing": "{desc} continuing through the day",
    # Rain that is falling now is said to be, and its turn and its end
    # follow: "drizzle now, becoming showers around 9pm, ending
    # overnight".  A turn in rain still to come is a second thing,
    # "then", as a forecaster lists them.
    "ending_becoming": "{desc} now, becoming {peak} {peak_time}, ending {time}",
    "continuing_becoming": "{desc} now, becoming {peak} {peak_time} and lasting through the day",
    "starting": "{desc} likely starting {time}",
    "starting_becoming": "{desc} likely starting {time}, then {peak} {peak_time}",
    # Likely in a part of the day, where "starting" would be one word
    # too many: "light drizzle likely in the evening"
    "starting_span": "{desc} likely {time}",
    "starting_span_becoming": "{desc} likely {time}, then {peak} {peak_time}",
    "starting_span_heavier": "{desc} likely {time}, turning heavy {peak_time}",
    # The hedge follows the odds: a chance below sixty percent, likely
    # below eighty, and none from eighty up.
    "starting_chance": "A chance of {desc} {time}",
    "starting_chance_becoming": "A chance of {desc} {time}, then {peak} {peak_time}",
    "starting_sure": "{desc} starting {time}",
    "starting_sure_becoming": "{desc} starting {time}, then {peak} {peak_time}",
    "continuing_night": "{desc} continuing through the night",
    "continuing_night_becoming": "{desc} now, becoming {peak} {peak_time} and lasting through the night",
    # Rain that only turns heavy is the same rain, harder
    "ending_heavier": "{desc} now, turning heavy {peak_time}, ending {time}",
    "continuing_heavier": "{desc} now, turning heavy {peak_time} and lasting through the day",
    "continuing_night_heavier": "{desc} now, turning heavy {peak_time} and lasting through the night",
    "starting_heavier": "{desc} likely starting {time}, turning heavy {peak_time}",
    "starting_chance_heavier": "A chance of {desc} {time}, turning heavy {peak_time}",
    "starting_sure_heavier": "{desc} starting {time}, turning heavy {peak_time}",
    # Rain still to come that stops inside the day: over a span of
    # hours with no hedge, "rain from 3pm to 6pm", and the end said
    # after a start the span could not hold, "starting soon, ending
    # around 6pm"
    "starting_sure_span": "{desc} {time}",
    "starting_ending": "{sentence}, ending {time}",
    "more_later": "More {desc} {time}",
    # A snowfall as a sentence gives it, {amount} below: "about 3
    # inches", "about 8 cm", and under an inch in words
    "snow_about": "about {amt}",
    "snow_about_inch": "about an inch",
    "snow_under_inch": "less than an inch",
    "snow_by": "{amount} of snow by {time}",
    # Before the snow turns to rain, after the sentence that says when
    "snow_first": "{amount} of snow first",
    # The total on the sentence about the snow itself: falling now and
    # stopping, falling now and going on, and still to come
    "snow_more_ending": "{sentence} after {amount} more",
    "snow_more_by": "{sentence}, {amount} more by {time}",
    "snow_in_all": "{sentence}, {amount} in all",
    # Fog: what it does next when it is already out there, and when it
    # closes in and lifts when it is not
    "fog_ending": "Fog clearing {time}",
    "fog_continuing": "Fog through the day",
    "fog_continuing_night": "Fog through the night",
    "fog_starting": "Fog {time}",
    "fog_starting_ending": "Fog {time}, clearing {end}",
    "shortly": "soon",
    "in_about_an_hour": "in about an hour",
    "in_a_couple_hours": "in a couple hours",
    "around": "around {time}",
    # Midday by its name, in either clock
    "around_noon": "around noon",
    # Tomorrow's hours, for rain and snow inside the day ahead, and a
    # span of hours in one day: "from 3pm to 6pm", "from 7am to noon
    # tomorrow"
    "around_tomorrow": "around {time} tomorrow",
    "span_hours": "from {start} to {end}",
    "span_hours_tomorrow": "from {start} to {end} tomorrow",
    # The same from tomorrow's small hours into its morning, for a
    # language whose day turns at dawn
    "span_hours_overnight": "from {start} to {end} tomorrow",
    "noon": "noon",
    "midnight": "midnight",
    # Where the name does not fit the words around a figure, a language
    # says the whole phrase, and gives the name the form each end of a
    # span takes as "noon_from", "noon_to", "midnight_from" and
    # "midnight_to".  A span's hours are {start} and {end}; {from} and
    # {to} are the same without the word the two share, for "von 7 bis
    # 10 Uhr".
    # A language whose figures take a word that its names do not, or
    # one that changes with the figure, says it with the hour, and
    # leaves it out of the span: Italian "dalle {time}", "alle {time}"
    # and "{start} {end}"
    "hour_from": "{time}",
    "hour_to": "{time}",
    "around_midnight": "around midnight",
    "around_noon_tomorrow": "around noon tomorrow",
    # A part of today the sentence before has just named: "Fog
    # tonight.  Light snow likely then."  And the same part named
    # twice in one sentence: "turning heavy later"
    "same_time": "then",
    # The same after "by": "about 3 inches of snow by then"
    "same_time_by": "then",
    "same_part_later": "later",
    "overnight": "overnight",
    "early_tomorrow_morning": "early tomorrow morning",
    "tomorrow_morning": "tomorrow morning",
    "tomorrow_afternoon": "tomorrow afternoon",
    "tomorrow_evening": "tomorrow evening",
    "on_day": "on {day}",
    # A second time of tomorrow in one sentence, "tomorrow" already
    # said.  A second hour in the part of the day the sentence has
    # already named is later in it, not that part over again.
    "then_early_morning": "early in the morning",
    "then_morning": "in the morning",
    "then_later_morning": "later in the morning",
    "then_afternoon": "in the afternoon",
    "then_later_afternoon": "later in the afternoon",
    "then_evening": "in the evening",
    "then_later_evening": "later in the evening",
    # Parts of today, for things that are not on the hour
    "this_morning": "this morning",
    "this_afternoon": "this afternoon",
    "this_evening": "this evening",
    "tonight": "tonight",
    # The sky, the week, the wind, the cold, the heat
    "sky_clearing": "Clearing {time}",
    "sky_clouding": "Clouding over {time}",
    "on_full_day": "on {day}",
    "rain_next_chance": "A chance of {desc} {time}",
    "rain_next_likely": "{desc} likely {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "on {first} and {second}",
    "from_day_to_day": "from {first} to {last}",
    "rain_run_heaviest": "{sentence}, heaviest {day}",
    "tomorrow_and_day": "tomorrow and {second}",
    "from_tomorrow_to_day": "from tomorrow to {last}",
    "on_tomorrow": "tomorrow",
    "rain_run_with": "{sentence}, with {with} {day}",
    "rain_run_then": "{sentence}, then {with} {day}",
    "rain_run_heaviest_with": "{sentence}, heaviest {day} with {with}",
    "gusts_to": "Gusts to {speed} {time}",
    "with_gusts": "{sentence}, with gusts to {speed}",
    "freeze_tonight": "Temperatures below freezing {time}, down to {temp}",
    # A freeze only a little below freezing goes without its number
    "freeze_light": "Temperatures below freezing {time}",
    # After a sentence about the same part of the day, which the
    # freeze then leaves unnamed
    "freeze_tonight_same": "Temperatures below freezing, down to {temp}",
    "freeze_light_same": "Temperatures below freezing",
    "feels_ahead_hot": "It will feel as hot as {temp} {time}",
    "feels_ahead_hot_humid": "The humidity will make it feel as hot as {temp} {time}",
    "feels_ahead_hot_sun": "The sun will make it feel as hot as {temp} {time}",
    "feels_ahead_cold": "It will feel as cold as {temp} {time}",
    "feels_ahead_cold_wind": "The wind will make it feel as cold as {temp} {time}",
    # The same in Canada, as Environment Canada words it, {value} the
    # index without a degree sign: "Humidex 38 this afternoon"
    "humidex_ahead": "Humidex {value} {time}",
    "wind_chill_ahead": "Wind chill {value} {time}",
    # Past precip
    "past_precip": "{amt} of {ptype} in the last 24 hours",
    "snow": "snow",
    "rain": "rain",
    "mixed_precip": "mixed precipitation",
    # Daily precip types
    "Snow": "Snow",
    "Rain": "Rain",
    "Mix": "Mix",
    # The name on an alert's badge, and on its panel, for a warning whose
    # feed gave it none: "⚠ Unknown". A badge is fitted to the width, so
    # a long word is cut short there.
    "alert_unnamed": "Unknown",
    # Alert modal hints
    "q_to_close": "q to close",
    "o_to_open": "o to open in browser",
    "scroll": "scroll",
    "space_to_now": "space to return to now",
    # Historical comparison
    "hist_near_avg": "near avg",
    "hist_above_avg": "{diff} above avg",
    "hist_below_avg": "{diff} below avg",
    # The year view's label for the ten years' average: "avg 70° / 52°"
    "avg": "avg",
    # Under a snowy day's snowfall in the year view's hover: the water
    # it melted to, which the month's running total adds
    "of_water": "{amt} of water",
}


LOCATIONS = {
    "locations": "Locations",
    "add": "Add location",
    "clear": "Clear recent locations",
    "loading": "Loading {name}…",
    "failed": "Could not load weather for {name}. Please try again.",
    "save": "Save {name} as default",
    "saved": "Saved {name} as the default for all views.",
    "save_failed": "Could not save the default location. Please try again.",
    "place_failed": "Could not load {name}. Please try again.",
}


RADAR = {
    "loading": "loading…",
    "hint": "space play/pause · scroll/←→ step · +/- zoom · drag pan / wasd · 1 temp · 2 wind · c theme · v satellite · q quit",
    "theme": "theme",
    "now": "now",
    "near": "{dist} {unit} {dir} of {name}",
    "unit_km": "km",
    "unit_mi": "mi",
    "compass": "N NE E SE S SW W NW",
    "forecast": "forecast",
    "echo_pct": "{pct}% echo",
    "cloud_pct": "{pct}% cloud",
    # The water's temperature in the chip under the pointer, after the
    # wind and its gusts: "↗ 25km/h  gusts 34km/h  water 9°C". The word
    # a forecast for swimmers or sailors would put before the figure.
    "water": "water",
    "radar_unavailable": "radar unavailable ({err})",
    # The footer's credit where LibreWXR fills the map with its
    # precipitation model, having no radar there: {source} is its name,
    # and " · CC BY 4.0" follows. The parenthesis is a warning, not part
    # of the credit: the rain on the map is computed, not observed.
    # Elsewhere the footer reads WEATHER's credit_forecast. The footer
    # shares the row with the timeline (about 28 columns) and the help
    # hint; at 80 columns the whole credit has about 70, and a credit
    # too long for the row gives way to "LibreWXR · CC BY 4.0" alone.
    "credit_model": "Precipitation model by {source} (no radar here)",
    "no_frames": "no radar frames available",
}


MAPS = {
    # Route distances in the directions panel
    "unit_m": "m",
    "unit_km": "km",
    "unit_ft": "ft",
    "unit_mi": "mi",
    "hint": "wasd · v view · / search · ? help",
    "hint_route": "r directions · n clear",
    # The footer's data credits, and the help panel's: a label in the
    # reader's language, then {source}, the sources' own names and any
    # licence, which stay as they are ("Mapzen/AWS (SRTM, GMTED,
    # ETOPO1)", "© OpenStreetMap contributors", "LibreWXR · CC BY 4.0").
    # The footer strings the credits together on one row with " · ", and
    # drops the longer ones, then the keys' hint, then the credit itself,
    # when the row is too narrow. At 80 columns it shows the terrain
    # credit alone beside the hint: its label, with the space after it,
    # has about 14 columns for that, and about 40 before the credit no
    # longer fits at all. Lights, clouds, and lake depths are credited
    # only on the longest rung, which needs a window of about 160
    # columns. The help panel wraps the terrain and directions credits.
    # credit_directions has no colon in English: "Directions ©
    # OpenStreetMap contributors".
    "credit_terrain": "Terrain: {source}",
    "credit_lights": "Lights: {source}",
    "credit_clouds": "Clouds: {source}",
    "credit_lake_depths": "Lake depths: {source}",
    "credit_directions": "Directions {source}",
    "unavailable": "terrain unavailable ({err})",
    "streets_unavailable": "street tiles unavailable ({err})",
    "offline": "no tiles",
    "mode_terrain": "terrain",
    "mode_street": "street",
    "sun_over": "sun over {place}",
    "search_prompt": "search places",
    "search_dest_prompt": "search destination",
    "search_origin_prompt": "search origin",
    "search_hint": "↑↓ select · enter go · esc close",
    "search_none": "no matches",
    "search_error": "search unavailable",
    "dir_wait": "routing…",
    "dir_none": "no route",
    "dir_unavailable": "directions unavailable",
    "profile_car": "driving",
    "profile_bike": "cycling",
    "profile_foot": "walking",
    "dir_from": "from",
    "dir_to": "to",
    "dir_mode": "mode",
    "steps_hint": "↑↓ step · esc close",
    "help_zoom_pointer": "zoom at pointer",
    "help_reset": "back to start",
    "help_view": "street · terrain",
    "help_labels": "labels & lines",
    "help_sky": "daylight · clouds",
    "sky_daylight": "daylight",
    "sky_clouds": "clouds",
    "help_spin": "spin the globe",
    "help_directions": "directions",
    "help_origin": "set origin",
    "help_profile": "travel mode",
    "poi_airport": "airport",
    "poi_peak": "peak",
    "poi_station": "station",
    "poi_hospital": "hospital",
    "poi_civic": "civic · school",
    "poi_lodging": "lodging",
    "poi_notable": "museum · sight",
    "poi_worship": "place of worship",
    "poi_ferry": "ferry · marina",
    "poi_other": "place",
    "poi_capital": "capital",
    "hov_motorway": "motorway",
    "hov_ramp": "ramp",
    "hov_trunk": "trunk road",
    "hov_primary": "primary road",
    "hov_secondary": "secondary road",
    "hov_minor": "street",
    "hov_service": "service road",
    "hov_path": "path",
    "hov_rail": "railway",
    "hov_transit": "transit line",
    "hov_ferry": "ferry",
    "hov_river": "river",
    "hov_stream": "stream",
    "hov_runway": "runway",
    "hov_taxiway": "taxiway",
    "hov_border": "border",
    "hov_coast": "coastline",
    "hov_water": "water",
    "hov_park": "park",
    "hov_building": "building",
    "hov_urban": "built-up",
}


TIDES = {
    "space_to_now": "space to return to now",
    "waves": "Waves",
    "swell": "Swell",
    # The water temperature the station measured, before the waves in
    # the footer: "Water 7°C · Waves 0.4m @ 3s NNE".
    "water": "Water",
    "tide_model": "Open-Meteo tide model",
    # Where the station's name goes in the header and the one-line
    # summary, for a point the global tide model serves when no place
    # name could be found for it. tide_model, in the footer, names the
    # source; this names the point, so it does not repeat Open-Meteo.
    "model_point": "Tide model",
    # A station's stand-in name in the header and the one-line summary,
    # until its source names it, or when the source gives no name:
    # "Station 8418150". {id} is the source's own code for the station.
    "station_id": "Station {id}",
    # The spinner on the terminal while the station and its tides first
    # load, before the view is drawn
    "loading": "Loading",
    # A wave's period, after its height: "Waves 0.4m @ 3s"
    "period": " @ {s}s",
    # The live view's location menu: a place without tides, or a failed load.
    "no_tides": "No tide predictions for {name}.",
    "load_failed": "Could not load tides for {name}. Please try again.",
    # The one-line summary, `tides --oneline`: high and low tide after
    # their arrows, as a tide table names them: "▲High 2:14p 9.2′
    # ▼Low 8:47p 1.1′".  Short, for a status bar.
    "high": "High",
    "low": "Low",
    # The one-line summary for a station with no tide times to show.
    "no_data": "No tide data",
    # The year view (v): the dotted line where the water starts to flood,
    # the header's highest water of the year and its day ("highest 12.4′
    # Jun 16"), and the hover chip's two rows, the tide tables' heights
    # and the gauge's. Where there is no gauge, the second row is the
    # global model's own heights, tide and weather together: "modeled".
    "flood_stage": "flood stage",
    "highest_on": "highest {h} {date}",
    "predicted": "predicted",
    "measured": "measured",
    "modeled": "modeled",
    # The makeup view (v): the tide's two parts and what raises each. The
    # rows of the table at the left are causes: the Moon's pull and the
    # Sun's, the Moon's changing distance, and each one's declination,
    # which is how far north or south of the equator it stands. The word
    # is exact, and it is one a reader can look up. A language may say
    # it plainly instead ("the Moon off the equator"), but not with its
    # word for tilt where that would be read as the body's own axis. The
    # key under the strips explains the heights, the × figures, and the
    # marks on the axes. Its three sentences are set one to a line, in
    # this order. The ideal ocean is the tide the pull alone would raise
    # on an Earth all ocean, with no shores to shape it; × is the height
    # here over the height there, and may be less than one.
    # makeup_mark_near is the one-letter mark for the Moon's nearest
    # approach (p for perigee).
    # makeup_headline is the view's title, set above it over a rule.
    "makeup_headline": "What moves the tide here",
    "makeup_twice": "Twice a day",
    "makeup_once": "Once a day",
    "makeup_moon": "The Moon",
    "makeup_sun": "The Sun",
    "makeup_distance": "The Moon's distance",
    "makeup_moon_tilt": "The Moon's declination",
    "makeup_sun_tilt": "The Sun's declination",
    "makeup_key_size": "Each height is half the low-to-high swing from that cause.",
    "makeup_key_gain": "× compares it with the same contribution in an ideal ocean.",
    "makeup_key_sea": "The sea's shape and depth change how large it becomes here.",
    "makeup_key_phases": "new, full moon",
    "makeup_mark_near": "p",
    "makeup_key_near": "Moon nearest",
    "makeup_key_far": "farthest north, south",
    "makeup_key_equator": "over the equator",
}


SUNSHINE = {
    "today": "today",
    "in_day": "in {n} day",
    "in_days": "in {n} days",
    "day_ago": "{n} day ago",
    "days_ago": "{n} days ago",
    "sky_night": "night",
    "sky_astronomical": "astronomical twilight",
    "sky_nautical": "nautical twilight",
    "sky_civil": "civil twilight",
    "sky_day": "daylight",
    "midnight_sun": "midnight sun",
    "polar_night": "polar night",
    "solar_noon": "solar noon",
    "sunrise": "sunrise",
    "sunset": "sunset",
}


HOURS = {"night": "night", "in_time": "in {dur}", "koku": "1 koku", "fast": "fast",
         "midnight": "midnight", "iftar": "iftar",
         # The lighting of the Sabbath candles before sunset on Friday, a
         # mark of the halachic hours (`sunshine --hours halachic`): its
         # short name on the marks line, and its name in full for
         # --json.  The other zmanim are names and stay transliterated.
         "candles": "candles", "candle_lighting": "candle lighting",
         # The second half of an Edo koku in the corner's reading,
         # {name} the koku: "morning four ½", "朝四つ半"
         "koku_half": "{name} ½"}


# The Edo hours (`sunshine --hours japanese`): the twelve koku Japan
# kept until 1873, six from dawn to dusk and six from dusk to dawn, each
# named for the strokes of its bell, nine at noon and midnight and one
# fewer each koku after, with the time of day before the count.  Each
# has a short name, for the marks line and the corner's reading, and a
# full name, under its key with "_full", that adds the hour of the
# zodiac animal the koku answers to, for --json and the help.  These
# glosses translate the kanji beside each.
EDO_HOURS = {
    # 明六つ
    "ake_mutsu": "dawn six",
    "ake_mutsu_full": "dawn six, the hour of the Rabbit",
    # 朝五つ
    "asa_itsutsu": "morning five",
    "asa_itsutsu_full": "morning five, the hour of the Dragon",
    # 朝四つ
    "asa_yotsu": "morning four",
    "asa_yotsu_full": "morning four, the hour of the Snake",
    # 昼九つ
    "hiru_kokonotsu": "noon nine",
    "hiru_kokonotsu_full": "noon nine, the hour of the Horse",
    # 昼八つ
    "hiru_yatsu": "day eight",
    "hiru_yatsu_full": "day eight, the hour of the Goat",
    # 夕七つ
    "yuu_nanatsu": "evening seven",
    "yuu_nanatsu_full": "evening seven, the hour of the Monkey",
    # 暮六つ
    "kure_mutsu": "dusk six",
    "kure_mutsu_full": "dusk six, the hour of the Rooster",
    # 夜五つ
    "yoru_itsutsu": "night five",
    "yoru_itsutsu_full": "night five, the hour of the Dog",
    # 夜四つ
    "yoru_yotsu": "night four",
    "yoru_yotsu_full": "night four, the hour of the Pig",
    # 夜九つ
    "yoru_kokonotsu": "midnight nine",
    "yoru_kokonotsu_full": "midnight nine, the hour of the Rat",
    # 夜八つ
    "yoru_yatsu": "night eight",
    "yoru_yatsu_full": "night eight, the hour of the Ox",
    # 暁七つ
    "akatsuki_nanatsu": "daybreak seven",
    "akatsuki_nanatsu_full": "daybreak seven, the hour of the Tiger",
}


# The Islamic prayers (`sunshine --hours islamic`), on the marks line,
# in the corner's countdown, and in --json.  The names are transliterated
# in every language unless the language's own prayer timetables name
# them otherwise, as Indonesian's (Subuh), Turkish's (Öğle), and
# Persian's (اذان ظهر) do; a language with none of its own leaves the
# table out.  A table that has them may also name sunrise, sunset, and
# the Ja'fari midnight of the Iranian timetables as its cards print
# them ("sunrise", "sunset", "midnight"); without, each reads in the
# language's own word, from SUNSHINE and HOURS.  Turkish adds
# "fajr_after_imsak", the morning prayer's name when the table lists
# Imsak apart from it.
PRAYERS = {
    # Shortly before Fajr, when the fast begins, listed in Ramadan
    "imsak": "Imsak",
    # Dawn
    "fajr": "Fajr",
    # Midday
    "dhuhr": "Dhuhr",
    # Afternoon
    "asr": "Asr",
    # Sunset
    "maghrib": "Maghrib",
    # Nightfall
    "isha": "Isha",
}


MOON = {
    "illuminated": "{pct}% illuminated",
    "age": "day {age} of {total}",
    # A language that numbers the days of the Moon as the computus does,
    # luna I to luna XXX, may add "luna", with {n} the day in Roman
    # numerals: Latin's "luna {n}", "luna XVII". It stands before the
    # age in the panel and ends the one-line summary when no calendar
    # does. English has none, and shows the age in days alone.
    "lunar_age": "lunar age {age}d",
    "up_now": "Up now",
    "above_horizon": "{alt}° above the horizon",
    "below_horizon": "Below the horizon",
    "moonrise": "Moonrise",
    "moonset": "Moonset",
    "in_days": "in {days}d",
    "begins_at_sunset": "begins at sunset",
    "in_time": "in {dur}",
    "year_day": "Day {n} of {total}",
    "week_of_summer": "week {n} of summer",
    "week_of_winter": "week {n} of winter",
    "light_of_moon": "light of the moon",
    "dark_of_moon": "dark of the moon",
    "good_for": "Good for {things}",
    "hold_off": "Hold off {things}",
    "light_good": "sowing above-ground crops, grafting, transplanting",
    "light_hold": "root crops",
    "dark_good": "root crops, pruning, weeding",
    "dark_hold": "sowing above-ground crops",
    "solunar_major": "Solunar major",
    "solunar_minor": "minor",
    "spring_equinox": "Spring equinox",
    "summer_solstice": "Summer solstice",
    "autumn_equinox": "Autumn equinox",
    "winter_solstice": "Winter solstice",
    # The lunar date of the Chinese, Japanese, Korean, and Vietnamese
    # calendars, beside the phase and in the month grid's hover chip;
    # {month} and {day} are numbers: "month 8 day 15".  A leap month is
    # the extra month some years take, numbered as the month before it:
    # "leap month 6 day 5".  Chinese and Vietnamese write the date with
    # day names of their own (农历八月十五, rằm tháng 8 âm lịch), which
    # the code builds, so their files leave these out.
    "lunar_date": "month {month} day {day}",
    "lunar_date_leap": "leap month {month} day {day}",
    # The same calendars' first day of a month, in its cell of the month
    # grid, where a few letters fit: "m8", "8月"
    "lunar_month_start": "m{month}",
    # The Thai lunar calendar's date, beside the phase, in the month
    # grid, and in its hover chip.  A month by its number, {month}; in a
    # leap year the eighth month comes twice, and the second is "8/8":
    # "month 9".  The day is counted twice a month, through the waxing
    # half and again through the waning half, so {day} runs 1 to 15, and
    # {month} is the month as written above: "month 9 · waning 4".  Thai
    # writes its own date in Thai numerals, which the code builds, so
    # its file leaves these three out.
    "thai_month": "month {month}",
    "thai_waxing": "{month} · waxing {day}",
    "thai_waning": "{month} · waning {day}",
    # The Thai lunar year, named for its animal in the twelve-year cycle,
    # where the year stands in the panel; {animal} is one of ZODIAC:
    # "Year of the Horse"
    "animal_year": "Year of the {animal}",
    # The Buddhist holy day, kept at each quarter of the Moon: the
    # panel's countdown to the next, and the same on the day itself
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra today",
    # The Islamic (Hijri) date, beside the phase and in the month grid's
    # hover chip; {day} and {year} are numbers, {month} is one of
    # HIJRI_MONTHS (its "_in_date" form where your file has one), and
    # {era} is hijri_era: "23 Ramadan 1447 AH"
    "hijri_date": "{day} {month} {year} {era}",
    # The era the Hijri year is counted in, after the year in the date
    # and in the month grid's title: AH, anno Hegirae
    "hijri_era": "AH",
    # The Hijri months beside the civil month in the month grid's title,
    # "Nov 2026 · Jumada al-Ula – Jumada al-Thani 1448 AH": one month,
    # {month} one of HIJRI_MONTHS as it stands, and two months of one
    # year, {first} and {last}; {year} is a number and {era} is
    # hijri_era.  Two months of two years are two of the first, joined
    # by " – ".  A language that writes the year first (1447年ラマダーン月,
    # 1447 AH ramadán) gives its own order; the rest leave these out and
    # read English's.
    "hijri_title": "{month} {year} {era}",
    "hijri_title_span": "{first} – {last} {year} {era}",
    # The moment the Persian year turns, at the March equinox, which the
    # panel counts down to in the month before Nowruz where the dates are
    # Solar Hijri; {year} is the Solar Hijri year it begins: "Nowruz 1406"
    "year_turn": "Nowruz {year}",
    # The Hebrew date, beside the phase and in the month grid's hover
    # chip; {day} and {year} are numbers and {month} is one of
    # HEBREW_MONTHS (its "_in_date" form where your file has one):
    # "20 Elul 5786".  Hebrew writes its own date in Hebrew letters,
    # which the code builds, so its file leaves it out.
    "hebrew_date": "{day} {month} {year}",
    # The Hebrew months in the month grid's title, as hijri_title and
    # hijri_title_span, with no era: "Tishrei – Cheshvan 5787"
    "hebrew_title": "{month} {year}",
    "hebrew_title_span": "{first} – {last} {year}",
    # The first day of a Hebrew month, before the date in the grid's
    # hover chip; {month} is one of HEBREW_MONTHS: "Rosh Chodesh Elul"
    "rosh_chodesh": "Rosh Chodesh {month}",
}


# The traditional calendars' names, for the list that c opens in the
# moon view, keyed by the choices --calendar takes. Each stands alone and
# agrees with the language's word for a calendar. "none" turns them off.
MOON_CALENDARS = {
    "chinese": "Chinese",
    "japanese": "Japanese",
    "korean": "Korean",
    "vietnamese": "Vietnamese",
    "thai": "Thai",
    "hawaiian": "Hawaiian",
    "samoan": "Samoan",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islamic",
    "hebrew": "Hebrew",
    "icelandic": "Icelandic",
    "almanac": "Old Farmer's Almanac",
    "none": "none",
}


# The twenty-four solar terms, which divide the year by the Sun's
# place: the term in progress and the next one, in the moon panel of
# the Chinese, Japanese, Korean, and Vietnamese calendars, in order
# from the March equinox.  These are the customary English renderings;
# the Chinese name is beside each, and most languages that write about
# the terms have their own.
SOLAR_TERMS = {
    "spring_equinox": "Spring Equinox",        # 春分
    "clear_and_bright": "Clear and Bright",    # 清明
    "grain_rain": "Grain Rain",                # 谷雨
    "start_of_summer": "Start of Summer",      # 立夏
    "grain_buds": "Grain Buds",                # 小满
    "grain_in_ear": "Grain in Ear",            # 芒种
    "summer_solstice": "Summer Solstice",      # 夏至
    "minor_heat": "Minor Heat",                # 小暑
    "major_heat": "Major Heat",                # 大暑
    "start_of_autumn": "Start of Autumn",      # 立秋
    "end_of_heat": "End of Heat",              # 处暑
    "white_dew": "White Dew",                  # 白露
    "autumn_equinox": "Autumn Equinox",        # 秋分
    "cold_dew": "Cold Dew",                    # 寒露
    "frosts_descent": "Frost's Descent",       # 霜降
    "start_of_winter": "Start of Winter",      # 立冬
    "minor_snow": "Minor Snow",                # 小雪
    "major_snow": "Major Snow",                # 大雪
    "winter_solstice": "Winter Solstice",      # 冬至
    "minor_cold": "Minor Cold",                # 小寒
    "major_cold": "Major Cold",                # 大寒
    "start_of_spring": "Start of Spring",      # 立春
    "rain_water": "Rain Water",                # 雨水
    "awakening_of_insects": "Awakening of Insects",  # 惊蛰
}


# The festivals of the Chinese, Japanese, Korean, and Vietnamese
# calendars, kept on lunar dates: the panel counts down to the next,
# and the month grid names each in its day's cell.  Each country's
# festival is its own entry under the name it has there, so China's
# 中秋节 and Vietnam's Tết Trung Thu are two, though they fall on the
# same night.  The name at home and the lunar date are beside each.
LUNAR_FESTIVALS = {
    # China
    "chinese_new_year": "Chinese New Year",    # 春节, 1/1
    "lantern_festival": "Lantern Festival",    # 元宵节, 1/15
    "dragon_boat": "Dragon Boat Festival",     # 端午节, 5/5
    "qixi": "Qixi",                            # 七夕, 7/7
    "mid_autumn": "Mid-Autumn Festival",       # 中秋节, 8/15
    "double_ninth": "Double Ninth",            # 重阳节, 9/9
    # Japan: the two moon-viewing nights, all that stayed on the old
    # calendar when Japan moved its festivals to Gregorian dates in 1873
    "tsukimi": "Tsukimi",                      # 十五夜, 8/15
    "jusanya": "Jūsan'ya",                     # 十三夜, 9/13
    # Korea
    "seollal": "Seollal",                      # 설날, 1/1
    "daeboreum": "Daeboreum",                  # 정월대보름, 1/15
    "dano": "Dano",                            # 단오, 5/5
    "chuseok": "Chuseok",                      # 추석, 8/15
    # Vietnam: the public holidays and the days every household keeps
    "tet": "Tết",                              # Tết Nguyên Đán, 1/1
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",      # Rằm tháng Giêng, 1/15
    "hung_kings": "Hùng Kings' Day",           # Giỗ Tổ Hùng Vương, 3/10
    "tet_doan_ngo": "Tết Đoan Ngọ",            # Tết Đoan Ngọ, 5/5
    "vu_lan": "Vu Lan",                        # Lễ Vu Lan, 7/15
    "tet_trung_thu": "Mid-Autumn Festival",    # Tết Trung Thu, 8/15
    # The Kitchen Gods' departure a week before Tết
    "kitchen_gods": "Kitchen Gods' Day",       # Ông Táo về trời, 12/23
}


# The festivals of the Thai lunar calendar, counted down to in the
# panel and named in their cells of the month grid, with the Thai name
# beside each.  Songkran, the Thai new year, is on 13 April; the rest
# follow the Moon.
THAI_FESTIVALS = {
    "makha": "Makha Bucha",                    # มาฆบูชา
    "visakha": "Visakha Bucha",                # วิสาขบูชา
    "asalha": "Asalha Bucha",                  # อาสาฬหบูชา
    # The start and the end of the rains retreat
    "khao_phansa": "Khao Phansa",              # เข้าพรรษา
    "ok_phansa": "Ok Phansa",                  # ออกพรรษา
    "loy_krathong": "Loy Krathong",            # ลอยกระทง
    "songkran": "Songkran",                    # สงกรานต์
}


# The Hawaiian calendar's counsel, set under the phase in the moon panel
# with `--calendar hawaiian`: the fishing outlook for the anahulu, the
# ten-night span the night falls in, and a note on the nights the
# calendar marks, the four monthly kapu (sacred) periods and the
# unproductive ʻOle nights.  These are the Western Pacific Regional
# Fishery Management Council's words, lightly compressed, from its
# display "Hawaiian Moon Phases and Traditional Natural Resource
# Management": translate them, but add nothing.  The Hawaiian words are
# names and stay as they are: the anahulu (Hoʻonui, Poepoe, Hōʻemi), the
# nights (Kū, ʻOle, Hua, Kāloa, Kāne, Lono), kapu, and lamalama, fishing
# by torchlight.
PACIFIC_COUNSEL = {
    # The waxing span, nights 1 to 10
    "anahulu_hoonui": ("Hoʻonui nights — good lamalama (torching) and net "
                       "fishing in the first half; poor fishing the rest"),
    # The round span, nights 11 to 20
    "anahulu_poepoe": "Poepoe nights — fair to good fishing, near shore and deep sea",
    # The waning span, nights 21 to 30
    "anahulu_hoemi": ("Hōʻemi nights — poor fishing in the first half; the "
                      "second half good at night and in the deep sea"),
    # Hilo to Kūlua, the first four nights
    "kapu_ku": "Kapu Kū — spent at temple; no planting or fishing",
    # The four waxing ʻOle nights and the three waning ones
    "ole": "ʻOle night — low fishing productivity",
    # Mōhalu and Hua
    "kapu_hua": "Kapu Hua — a sacred period",
    # Kāloakūkahi and Kāloakūlua
    "kapu_kaloa": "Kapu Kāloa — certain crops planted, certain kinds of fishing",
    # Kāne, and Lono after it
    "kapu_kane": "Kapu Kāne — fishing and planting restricted",
    "kapu_kane_lono": "Kapu Kāne — prayers and offerings to Lono",
    # The line under the counsel that credits it; {site} is the
    # Council's web address, wpcouncil.org
    "source": "Source: {site}",
}


# The twelve animals of the cycle that names the Thai lunar year, in the
# Thai year's animal_year.  Each is the word as it reads in that
# template's {animal}.
ZODIAC = {
    "rat": "Rat",
    "ox": "Ox",
    "tiger": "Tiger",
    "rabbit": "Rabbit",
    "dragon": "Dragon",
    "snake": "Snake",
    "horse": "Horse",
    "goat": "Goat",
    "monkey": "Monkey",
    "rooster": "Rooster",
    "dog": "Dog",
    "pig": "Pig",
}


# The months of the Islamic (Hijri) calendar, Muharram to Dhu al-Hijjah:
# in the date beside the phase, the panel's coming month, the month
# grid's title, and the corner of each day's cell.  These are the
# customary English transliterations; a language whose own sources write
# the months another way (Ramazan, Şevval) uses its own.  A language
# whose dates bend the month's name may add the form MOON's hijri_date
# takes under the key with "_in_date" ("ramadan_in_date": Russian's
# "16 рамадана", the genitive); everything else keeps the name as it
# stands, and a month the language leaves unbent needs none.
HIJRI_MONTHS = {
    "muharram": "Muharram",
    "safar": "Safar",
    "rabi_al_awwal": "Rabiʻ al-Awwal",
    "rabi_al_thani": "Rabiʻ al-Thani",
    "jumada_al_ula": "Jumada al-Ula",
    "jumada_al_thani": "Jumada al-Thani",
    "rajab": "Rajab",
    "shaban": "Shaʻban",
    "ramadan": "Ramadan",
    "shawwal": "Shawwal",
    "dhu_al_qadah": "Dhu al-Qaʻdah",
    "dhu_al_hijjah": "Dhu al-Hijjah",
}


# The observances of the Islamic calendar, counted down to in the moon
# panel and named in their cells of the month grid.
HIJRI_OBSERVANCES = {
    # 1 Muharram
    "new_year": "Islamic New Year",
    # 10 Muharram
    "ashura": "Ashura",
    # The Prophet's birthday, 12 Rabiʻ al-Awwal
    "mawlid": "Mawlid",
    # 1 Ramadan, the first day of the fast
    "ramadan": "Ramadan begins",
    # The Night of Power, 27 Ramadan
    "qadr": "Laylat al-Qadr",
    # 1 Shawwal, the end of the fast
    "eid_fitr": "Eid al-Fitr",
    # 9 Dhu al-Hijjah
    "arafah": "Day of Arafah",
    # 10 Dhu al-Hijjah
    "eid_adha": "Eid al-Adha",
}


# The Persian year's observances, which the moon panel counts down to
# where the dates are Solar Hijri; the sunshine view also names Yalda
# on its night.  The Persian name and the date are beside each.
SOLAR_HIJRI_OBSERVANCES = {
    # The new year, at the March equinox
    "nowruz": "Nowruz",                        # نوروز, 1 Farvardin
    # The thirteenth day of the new year, spent outdoors
    "sizdah_bedar": "Sizdah Bedar",            # سیزده بدر, 13 Farvardin
    "tirgan": "Tirgan",                        # جشن تیرگان, 13 Tir
    "mehregan": "Mehregan",                    # جشن مهرگان, 10 Mehr
    # The longest night of the year
    "yalda": "Yalda Night",                    # شب یلدا, 30 Azar
    "sadeh": "Sadeh",                          # جشن سده, 10 Bahman
    # The eve of the year's last Wednesday, with its bonfires
    "chaharshanbe_suri": "Chaharshanbe Suri",  # چهارشنبه سوری
}


SKY = {
    "sun": "Sun", "moon": "Moon",
    "mercury": "Mercury", "venus": "Venus", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturn", "uranus": "Uranus",
    "neptune": "Neptune",
    "facing": "facing {dir}",
    "field_of_view": "{deg}° wide",
    "overhead": "overhead",
    "planets_none": "no planets up",
    "star": "star",
    # A star's, planet's or deep-sky object's brightness in the hover
    # chip, {mag} the magnitude, signed for a planet: "mag 4.3",
    # "mag +0.5", "mag −1.5". Short: it shares a line with the catalogue
    # name or the object's size, "M31 · mag 3.4 · 178′ × 63′".
    "magnitude": "mag {mag}",
    "search_prompt": "name or catalog ID",
    "search_none": "nothing by that name",
    "rises_at": "{name} rises at {time} in the {dir}",
    "never_rises": "{name} never rises from here",
    "search_jump": "enter again to go to that moment",
    "tradition": "tradition",
}


# The cultures' titles. A proper name (Boorong, Tukano) stays as it is
# in the Latin-script languages and is transliterated in the others; a
# name that is an adjective (Chinese, Norse) takes the language's own word.
SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "Belarusian",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Chinese",
    "chinese-modern": "Chinese Contemporary",
    "hawaiian": "Hawaiian",
    "indian": "Indian Vedic",
    "japanese": "Japanese Lunar Stations",
    "mandar": "Mandar",
    "maori": "Maori",
    "mongolian": "Mongolian",
    "norse": "Norse",
    "romanian": "Romanian",
    "ruelle": "Ruelle",
    "sami": "Sami",
    "siberian": "Siberian",
    "tongan": "Tongan",
    "tukano": "Tukano",
    "snt": "Western (Sky & Telescope)",
    "rey": "Western (H.A.Rey)",
}


# The months of the Hebrew calendar: in the date beside the phase, the
# panel's coming month, the month grid's title, and the corner of each
# day's cell.  These are the customary transliterations, Nisan to Adar;
# a year that adds a month has two Adars, Adar I and Adar II.  As with
# HIJRI_MONTHS, a language may add the form MOON's hebrew_date takes
# under the key with "_in_date" ("kislev_in_date": "19 кислева").
HEBREW_MONTHS = {
    "nisan": "Nisan",
    "iyar": "Iyar",
    "sivan": "Sivan",
    "tammuz": "Tammuz",
    "av": "Av",
    "elul": "Elul",
    "tishrei": "Tishrei",
    "cheshvan": "Cheshvan",
    "kislev": "Kislev",
    "tevet": "Tevet",
    "shevat": "Shevat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# The holidays of the Hebrew calendar, counted down to in the moon panel
# and named on each of their days in the month grid, by the keys
# hebrew's next_holiday returns.
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh Hashanah",
    "yom_kippur": "Yom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simchat Torah",
    # One day in Israel, so a printed calendar names it with both.
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simchat Torah",
    "hanukkah": "Hanukkah",
    "tu_bishvat": "Tu BiShvat",
    "purim": "Purim",
    "pesach": "Pesach",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha B'Av",
}


# The command line: what `linecast` prints outside a view.  Command
# names, flags, choices and the placeholders in capitals (PLACE, QUERY,
# LAT,LNG) are typed as they are, so they stay as they are in every
# language, and so does a command quoted inside a sentence ('linecast
# wind km/h').  A help line is wrapped to the terminal, so none has a
# width limit unless its note gives one.
CLI = {
    # The words that join a list of choices, the choices typed as they
    # are: "radar or satellite", "km/h, m/s, mph, or kn".  {first} and
    # {last} are single choices; {rest} is every choice but the last,
    # already joined by ", ".
    "or_two": "{first} or {last}",
    "or_more": "{rest}, or {last}",

    # `linecast` alone, or `linecast --help`: the usage screen.
    # Its first line, under the usage line; {version} is the version
    # number, "2.13.1".
    "usage_description": ("linecast {version} — weather, sunlight, the moon, the sky, "
                          "tides, radar, and maps for the terminal"),
    # The section titles over the three lists of commands.  The second
    # says how a settings command works: alone it shows the setting,
    # given a value it saves it.
    "section_commands": "commands",
    "section_settings": "settings (run alone to show, give a value to set)",
    "section_housekeeping": "housekeeping",
    # The page's last paragraph.  "Québec" and 41.88,-87.63 are examples
    # of a place, by name and by coordinates; a name from your own
    # language's world may stand in for Québec.  The flags stay as they
    # are.
    "usage_epilog": ("For one run, a flag stands in for a setting: --location \"Québec\" "
                     "or 41.88,-87.63, --lang fr, --imperial, --24h. Run any command with "
                     "--help for options."),
    # The line under the page about the Moon tonight: its icon, the
    # phase's name and how much of it is lit, "🌔 Waxing Gibbous, 82% lit".
    # {name} is the phase as MOON_PHASES gives it, in the nominative, so
    # keep it where it can stand as it is; {percent} is the number with
    # the language's percent sign.
    "moon_tonight": "{icon} {name}, {percent} lit",
    # One line for each command, beside its name on the usage screen;
    # a view's line also opens its own --help page.
    "blurb_weather": "Conditions now, the day's temperature curve, the forecast, and alerts",
    "blurb_sunshine": "The sun's arc across the sky, dawn to dusk, or the whole year",
    "blurb_moon": "The moon as it looks tonight, its rise and set, and a month calendar",
    "blurb_sky": "The stars, planets, and Milky Way over you, as you would see them",
    "blurb_tides": "Tide chart from the nearest station, or a global model where there is none",
    "blurb_radar": "Weather radar over a map, the last hour and the next",
    "blurb_maps": "Street maps, hillshaded terrain, and routes",
    # "weather, moon, …" are command names, which stay as they are.
    "blurb_link": "Make weather, moon, … short commands beside linecast",
    "blurb_doctor": "Where files live, what the terminal supports, which providers answer",
    # bash, zsh, fish and nushell are the shells' names.
    "blurb_completion": "Shell completion script for bash, zsh, fish, or nushell",
    # The settings commands' lines.  {choices} is the setting's choices,
    # typed as they are and joined by or_two or or_more ("metric or
    # imperial"); keep it first, where the reader looks for what to
    # type, then what the setting does.
    "blurb_location": "A fixed place, instead of the one your IP address suggests",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: the unit for wind speeds, whatever the other units",
    # The two choices are typed 12 and 24; these are their names.
    "blurb_clock": "12-hour or 24-hour",
    "blurb_week": "{choices}: where the week opens in the moon's month view",
    "blurb_dewpoint": "{choices}: a dim dew point line behind the hourly temperature curve",
    "blurb_dates": "{choices}, for writing dates (solar-hijri is the default in Persian)",
    # latin and native are typed as they are; 0-9 and ۰-۹ are the
    # digits each writes.
    "blurb_digits": ("latin (0-9) or native, for writing numbers (native, ۰-۹, is the "
                     "default in Persian)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: the traditional calendar the moon follows",
    # The five named here are choices, typed as they are; seventeen is
    # how many more there are.
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong, and seventeen more, or "
                      "none: whose constellations the sky draws"),
    # The choices named here are typed as they are; the list leaves out
    # the prayer-time conventions, which `linecast hours --help` lists.
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili, or none: "
                    "the hours sunshine reads the day in"),

    # argparse's own words, printed on every help page and error.  A
    # language without them leaves them to argparse, which writes them
    # in English.  argparse_usage opens the usage line, before the
    # command and its placeholders, and ends in a space.
    "argparse_usage": "usage: ",
    # The section titles argparse gives the flags and arguments no other
    # section takes, followed by a colon.
    "argparse_options": "options",
    "argparse_positionals": "positional arguments",
    # Any section's title, {heading}, as it stands over what the
    # section lists: "options:", "commands:".  Every language that
    # writes a colon straight after the title shares this one, and
    # argparse writes it.
    "argparse_heading": "{heading}:",
    # The error line under the usage line: {prog} is the command
    # ("linecast weather"), {message} what went wrong.  argparse's own
    # messages ("unrecognized arguments: --foo") stay in English inside
    # it; linecast's own are translated.
    "argparse_error": "{prog}: error: {message}",

    # The flags every command shares, in its --help.
    "help_flag": "show this help message and exit",
    "version_flag": "show program's version number and exit",
    "debug_flag": "show diagnostic info on stderr",

    # A view's --help: the line under its options.  ? and Esc are keys.
    "view_epilog": "In a live view, press ? for controls; Esc closes help.",
    # The section titles over a view's flags, each followed by a colon.
    # The first section names what the flags in it set: units, clock and
    # language, as many of them as the view has.
    "group_units_clock_language": "units, clock, and language",
    "group_units_language": "units and language",
    "group_clock_language": "clock and language",
    "group_language": "language",
    "group_icons_colors": "icons and colors",
    "group_output": "output",
    "group_other": "other",

    # The flags most views share.  A help with choices keeps the house
    # shape: {choices} alone on the first line, then one general
    # sentence, then the default; keep the line break after {choices}.
    # The detail of each choice is on the settings command's own page.
    "location_help": "location as 'lat,lng' or place name",
    "celsius_help": "celsius temperatures, whatever the other units",
    "fahrenheit_help": "fahrenheit temperatures, whatever the other units",
    # kn is the unit as typed; knots its name, in the --wind-units
    # choices.
    "kn_knots": "kn (knots)",
    "wind_units_help": ("{choices}\nWind speeds in this unit, whatever the other units. "
                        "Default: mph with imperial units; with metric, m/s in the "
                        "languages whose forecasts use it, else km/h; 'linecast wind' "
                        "saves one"),
    "clock_24_help": "24-hour clock",
    "clock_12_help": "12-hour clock",
    # The house shape, with the codes for {codes} and the regional
    # variants' codes for {variants}.
    "lang_help": ("{codes}; or a regional variant: {variants}\nThe language linecast "
                  "speaks. Default: the terminal's; 'linecast language' saves one"),
    # Nerd Font is a family of fonts; emoji and Unicode as usual.
    "icons_help": ("Nerd Font glyphs, standard emoji, or plain Unicode. Default: what the "
                   "terminal can show; 'linecast icons' saves one"),
    "classic_colors_help": "a fixed palette, instead of one matched to the terminal's colors",
    "print_help": "print once, instead of the live view",
    # 80, 24 and 50% are examples of what the flag takes.
    "width_help": ("rendering width in cells or terminal percentage, e.g. 80 or 50% "
                   "(implies --print)"),
    "height_help": ("rendering height in cells or terminal percentage, e.g. 24 or 50% "
                    "(implies --print)"),
    "oneline_help": "a single line, for a status bar or prompt",
    "prose_help": "print the prose forecast; follows --oneline when combined",
    "json_help": "machine-readable JSON output (implies --print)",
    # --search on weather, radar and maps.
    "search_help": "search for a location and exit",

    # Errors in the flags, after the usage line and argparse_error's
    # "error:".  {value} is what was typed, quoted.
    "zoom_invalid": "expected degrees above 0, got {value}",
    "dimension_invalid": "expected a positive cell count or percentage (0 < % <= 100)",
    # {choices} is the wind units, joined by or_more.
    "wind_units_invalid": "expected {choices}, got {value}",
    # Two flags that cannot go together: "--prose cannot be combined
    # with --json".
    "flags_together": "{first} cannot be combined with {second}",
    # --width and --height with flags that print no view; {flags} is
    # "--prose", or "--oneline or --json" joined by or_two.
    "size_flags_together": "--width and --height size a view; cannot use with {flags}",
    # A flag that opens another view (--year, --month) with one that
    # prints the present moment instead (--json, --oneline, --prose):
    # "--year has no --json output (--year is a view; --json describes
    # today)".  The first is for a view that gives today, the second for
    # one that gives the present moment (moon).
    "view_flag_refused_today": "{flag} has no {mode} output ({flag} is a view; {mode} describes today)",
    "view_flag_refused_now": "{flag} has no {mode} output ({flag} is a view; {mode} describes now)",

    # weather --help.  climate, forecast, world and auto in the
    # temp-range help are its choices, typed as they are; v and m are
    # keys in the live view.
    "weather_metric_help": "metric units: celsius, km/h (m/s in the languages that use it), mm",
    "weather_imperial_help": "imperial units: fahrenheit, mph, inches",
    "weather_temp_range_help": ("the temperature graph's scale: a typical year here (climate), "
                                "this forecast alone (forecast), or -40 to 50°C (world). "
                                "Default: auto, which is climate when the window is tall "
                                "enough for it"),
    "weather_no_shading_help": "no day and night shading behind the hourly graph",
    "weather_dewpoint_help": "a dim dew point line behind the hourly temperature curve",
    "weather_year_help": ("open on the year view: highs, lows and precipitation against the "
                          "past ten years (v cycles forecast / month / year)"),
    "weather_month_help": ("open on this month's hourly temperatures (arrows browse months; "
                           "m switches temperature / departure)"),
    "weather_month_departure_help": "open on this month's departures from the ten-year hourly average",

    # tides --help.  v is the key that changes views.
    "tides_metric_help": "heights in meters",
    "tides_imperial_help": "heights in feet",
    "tides_location_help": ("find the nearest station to 'lat,lng' or a place name instead "
                            "of your location"),
    "tides_station_help": "station ID or name (any provider)",
    "tides_search_help": "search for a station and exit; with no query, the same as --nearby",
    "tides_nearby_help": "list the nearest tide stations and exit",
    "tides_month_help": "open on the month view: a row for each day's tides (v cycles through the views)",
    "tides_year_help": ("open on the year view: predicted daily ranges and measured extremes, "
                        "where available; requires a source with year-round predictions"),
    "tides_makeup_help": ("open on what moves the tide: its causes through the month, year, "
                          "and Moon's long cycle; requires a source with year-round predictions"),

    # sunshine --help.  t and v are keys in the live view.
    "sunshine_no_text_help": "hide supporting text, keeping the location and clock (t toggles)",
    "sunshine_year_help": ("open on the year view: each day of the year as a column of day and "
                           "night sky (v flips between the views)"),
    "sunshine_dst_help": ("in the year view, show clock changes as steps, each day in its own "
                          "UTC offset (default: today's offset all year)"),
    # The house shape.  islamic-mwl is a choice, typed as it is.
    "sunshine_hours_help": ("{choices}\nReads the day in a tradition's hours. The prayer times "
                            "by a named convention or school, such as islamic-mwl, are listed "
                            "in 'linecast hours --help'. Default: your language's own, if any; "
                            "'linecast hours' saves one"),

    # moon --help.  t and v are keys in the live view.
    "moon_no_text_help": "hide the disc view's text (t toggles; calendar unchanged)",
    "moon_month_help": ("open on the month view: a calendar of the month's phases (v flips "
                        "between the views)"),
    # The house shape.  The Old Farmer's Almanac is a book's title.
    "moon_calendar_help": ("{choices}\nAdds a traditional calendar and its festivals, or the "
                           "Old Farmer's Almanac. Default: your language's own calendar, if "
                           "any; 'linecast calendar' saves one"),
    "moon_week_start_help": ("the day the month view's week opens on. Default: whichever your "
                             "country's calendars use; 'linecast week' saves one"),

    # sky --help.  N, NE, E are compass points as typed; Vega, Jupiter,
    # Orion and M31 are examples, which may take your language's names;
    # + and - are keys.
    "sky_facing_help": ("which way to look: a compass point (N, NE, E, …) or a bearing in "
                        "degrees (default: the Moon if it is up, else a bright planet, else "
                        "south)"),
    "sky_at_help": ("open on a sky object by name or catalog ID (Vega, Jupiter, Orion, M31), "
                    "zoomed to frame it"),
    "sky_fov_help": ("how many degrees of sky across the screen, 6 to 236 (default 110; zoom "
                     "live with + and -)"),
    # The house shape.  The IAU is the International Astronomical Union,
    # whose constellations are the default; c is a key.
    "sky_culture_help": ("{choices}\nDraws another tradition's constellations and star names "
                         "in place of the IAU's; c steps through them live. Default: your "
                         "language's own sky, if any; 'linecast culture' saves one"),

    # radar --help.  c, v, 1 and 2 are keys in the live view.
    "radar_metric_help": ("metric units: celsius, km/h (m/s in the languages that use it), "
                          "kilometers"),
    "radar_imperial_help": "imperial units: fahrenheit, mph, miles",
    "radar_zoom_help": "degrees of latitude shown top-to-bottom (default 6)",
    # The house shape; "terminal" is the default theme's name, typed as
    # it is.
    "radar_theme_help": ("{choices}\nThe color scale rain and snow are drawn in; t picks one "
                         "live. Default: terminal, a scale made from your terminal's own palette"),
    "radar_layer_help": ("{choices}\nWhat the map shows: rain and snow from radar, or the "
                         "hourly satellite mosaic of clouds; S switches between them live. "
                         "Default: radar"),
    "radar_layers_help": ("{choices}\nAdded to it: the temperature as a tint and the wind as "
                          "arrows; 1 and 2 toggle them live. Default: neither"),
    # librewxr, rainviewer and iem are the choices, typed as they are;
    # NEXRAD is the US radar network.
    "radar_source_help": ("librewxr, rainviewer, or iem (NEXRAD, US only): one source for the "
                          "frames, instead of the one chosen for the place, to compare what "
                          "each shows"),

    # maps --help.  t, l and r are keys in the live view.
    "maps_metric_help": "metric units: kilometers and meters",
    "maps_imperial_help": "imperial units: miles and feet",
    "maps_no_text_help": "hide the header and footer (t toggles; f controls labels)",
    "maps_zoom_help": ("degrees of latitude shown top-to-bottom (default 0.05 in street view, "
                       "4 in terrain)"),
    # street, terrain and now are the choices, typed as they are.
    "maps_view_help": ("a street map, terrain relief, or now: the terrain globe with daylight "
                       "and clouds, slowly rotating with text and labels hidden (t, f, space "
                       "toggle). Default: street"),
    "maps_to_help": "route to a place or 'lat,lng' from the origin",
    "maps_from_help": "route from a place or 'lat,lng' (default: your location)",
    # {choices} is car, bike, and foot, typed as they are; car is the
    # default.
    "maps_profile_help": "{choices}: how to travel the route (default car)",

    # `linecast completion --help`.  The commands in the last paragraph
    # are typed as they are; nushell's `use` is a command too.  The
    # scripts themselves are the same in every language.
    "completion_description": ("Print a completion script for the shell, covering every "
                               "command, flag, and the short names"),
    "completion_epilog": ("Bash and zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: save the script under "
                          "~/.config/nushell/completions and `use` it from config.nu; it covers "
                          "the short names `linecast link` has made by then."),
    "completion_shell_help": "bash, zsh, fish, or nu (nushell)",
    # A shell linecast has no script for: {shell} as typed, {shells}
    # the ones it has.
    "completion_unknown_shell": "linecast completion: unknown shell '{shell}'",
    "completion_shells": "Expected one of: {shells}",

    # `linecast link`, which makes the short commands (weather, moon, …)
    # as links to linecast.  {name} is a command's name, {names} several,
    # {directory} a directory's path; the alias line and the commands
    # are typed as they are.  PATH is the variable that lists where the
    # shell looks for commands.
    "link_description": "Make (or remove) the short commands as links to linecast",
    "link_dir_help": "where to put the links (default: beside linecast)",
    "link_remove_help": "remove the links this command made",
    # Over the commands it made: "in /usr/local/bin:".
    "link_in": "in {directory}:",
    "link_linked": "{name}: linked to linecast",
    # Where links are not allowed (Windows), a copy is made instead.
    "link_copied": "{name}: copied to linecast",
    "link_kept": "already linked: {names}",
    "link_refused": ("{name}: something else is installed here, left alone (alias "
                     "{name}='linecast {name}' instead)"),
    "link_not_on_path": "{directory} is not on your PATH.",
    "link_removed": "removed: {names}",
    "link_none_removed": "nothing to remove",
    "link_not_ours": "{name}: not a link to linecast, left alone",
    # Run as `python -m linecast link`, there is no binary to link to.
    "link_no_binary": ("linecast link needs the installed linecast binary; run it as `linecast "
                       "link`, not through python -m."),
    "link_not_a_directory": "{directory} is not a directory.",
    # {reason} is the system's, in English; --dir is the flag and
    # ~/.local/bin an example of a directory.
    "link_cannot_write": ("Cannot write in {directory}: {reason}. --dir puts the links in a "
                          "directory of your own on your PATH, such as ~/.local/bin."),

    # Errors a command ends with before a view opens, on stderr.
    # `linecast nosuch`: {command} as typed, and the nearest command,
    # 'linecast weather'.
    "unknown_command": "linecast: unknown command '{command}'",
    "did_you_mean": "Did you mean '{command}'?",
    "run_help": "Run 'linecast --help' for usage.",
    # A place --location, `linecast location`, or a search found
    # nothing; {query} is what was typed.  The second is for a pair of
    # numbers that are no place on Earth.
    "place_not_found": "No locations matching \"{query}\".",
    "place_off_planet": ("\"{query}\" is not on the planet: latitude runs from -90 to 90, and "
                         "longitude from -180 to 180."),
    # The geocoder could not be reached; {error} is why, in English.
    "search_failed": "Search failed: {error}",
    # No place given, and none could be found from the internet address.
    "location_unknown": "Could not determine location.",
    # The forecast could not be fetched and none is saved from before:
    # weather prints this and ends.
    "weather_unavailable": "Could not fetch weather data.",
    # Under the places a --search lists: how to use one.  {prog} is the
    # command ("linecast weather"); LAT,LNG is a placeholder.  The
    # second line's "or:" is set under the first's "Usage:", so the
    # commands start in one column: pad it with spaces to the width of
    # your word for Usage.
    "search_usage_flag": "Usage: {prog} --location LAT,LNG",
    "search_usage_or": "   or: linecast location set LAT,LNG",
    "search_usage": "Usage: linecast location set LAT,LNG",
    # maps: a --profile that is none of the choices ({choices}, typed as
    # they are), and a --to or --from ({flag}) no geocoder could look up.
    "maps_invalid_profile": "maps: invalid profile '{profile}' — choose {choices}",
    "maps_geocoder_unreachable": "maps: could not reach a geocoder for {flag}",
    # radar: a theme, layer or source that is none of the choices; the
    # choices are typed as they are.
    "radar_unknown_theme": "Unknown radar theme \"{theme}\". Themes: {themes}.",
    "radar_unknown_layers": "Unknown radar layer in \"{layers}\". Layers: temp, wind.",
    "radar_unknown_layer": "Unknown radar layer. Layers: radar, satellite.",
    "radar_unknown_source": "Unknown radar source. Sources: librewxr, rainviewer, iem.",
    # sky --facing that is no direction, and --at that names nothing in
    # the sky, with the nearest name where there is one; {text} and
    # {name} are what was typed, quoted.  {near} is not quoted: it is
    # the nearest object's name as the sky shows it in your language,
    # bare and in the nominative ("Venus").  Where your verb would put
    # it in another case or give it an article, quote it or set it
    # after a colon.
    "sky_not_a_direction": "not a direction: {text}",
    "sky_not_found": "nothing in the sky called {name}",
    "sky_not_found_near": "nothing in the sky called {name}; did you mean {near}?",
    # tides.  {query} is what was typed; the commands are typed as they
    # are; 100nm is a hundred nautical miles.
    "tides_no_station_matching": ("No stations matching \"{query}\". Try `linecast tides "
                                  "--nearby` to list the nearest stations."),
    "tides_location_unknown": "Could not determine location for tide station lookup.",
    # Three lines, the second and third indented under the first.
    "tides_no_station": ("No tide station within 100nm, and the global tide model has no "
                         "coverage here (inland?)."),
    "tides_no_station_try": ("Try `linecast tides --nearby` to list the nearest stations, or "
                             "`linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("For more station coverage, set LINECAST_TIDECHECK_KEY (free at "
                             "tidecheck.com)."),
    # --year or --makeup ({flag}) at a station ({station}, its name)
    # whose source predicts no further than a few days.
    "tides_view_unavailable": ("{flag} is unavailable for {station}: this source has no "
                               "year-round predictions; try --month"),
    # `tides --nearby` and `tides --search`: the list's title, the count
    # left off its end ({n}; a count, which may take the plural forms
    # your language has: tides_more_stations_one, _few, _many), and how
    # to open one.  The distance after each station is in unit_km or
    # unit_mi.
    "tides_nearest": "Nearest tide stations:",
    "tides_more_stations": "... and {n} more",
    "tides_station_hint": "Use `linecast tides --station <id or name>` to view one.",
    "unit_km": "km",
    "unit_mi": "mi",
    # Where today's TideCheck requests stand, under the station list
    # (TideCheck is a tide service with a free daily allowance; UTC
    # says when the day turns).  {used} and {limit} are counts and may
    # take the plural forms your language has (tidecheck_used_one, …).
    "tidecheck_used": "TideCheck: {used} of {limit} free-tier requests used today (UTC)",
    "tidecheck_spent": ("TideCheck: all {limit} free-tier requests used today (UTC); cached "
                        "results only until it resets"),
    "tidecheck_sent": "TideCheck: {used} requests sent today (UTC)",

    # doctor --help.
    "doctor_description": ("Show where linecast keeps its files, what it sees of the terminal, "
                           "and which providers answer"),
    "doctor_offline_help": "skip the provider probes",
    "doctor_json_help": "the same report as one JSON object, for bug reports",

    # The settings commands: `linecast units`, `linecast wind`, and the
    # rest.  Run alone, one says what is in force on its first line, the
    # value and, in brackets, where it came from ("m/s  [auto: metric
    # units, ja]", "imperial  [fixed]", "kn  [LINECAST_WIND_UNITS]"),
    # then how to change it.  The value, the choices, the commands and
    # the variables' names are code and stay as they are.  A "tag" key
    # below is what the brackets hold for the default: "auto" opens it
    # as the choice's name, typed as it is.
    #
    # The bracket's word for a value saved by the command.
    "setting_fixed": "fixed",
    # Under the first line when a variable or the flag overrides the
    # saved setting: {saved} is the saved value, {source} the variable's
    # name or --lang.
    "setting_overridden": "The saved setting ({saved}) is overridden by {source}.",
    # How to fix a setting the default chose.  {commands} is the
    # commands, quoted and joined by or_two or or_more: "Run 'linecast
    # units metric' or 'linecast units imperial' to fix it."  The second
    # is for a setting with many choices, of which you would fix one.
    "setting_run_to_fix": "Run {commands} to fix it.",
    "setting_run_to_fix_one": "Run {commands} to fix one.",
    # Under a saved setting: how to clear it.  {command} is the command,
    # 'linecast units auto'.  The default is what the command's own
    # default is (the country's units); again and instead are for the
    # settings whose default follows the language: again when the saved
    # choice turned the feature off, instead when it picked another.
    "setting_run_auto_default": "Run '{command}' to return to the default.",
    "setting_run_auto_again": "Run '{command}' to follow the language again.",
    "setting_run_auto_instead": "Run '{command}' to follow the language instead.",
    # In each settings command's --help, beside show: {name} is the
    # command's name as typed (wind, units, clock), which stays as it is.
    "setting_help_show": "show the current {name} setting (default)",
    # Beside auto in `linecast dates --help` and `linecast digits --help`.
    "setting_help_auto_language": "clear the saved setting and follow the language",
    # Why a setting could not be saved: {path} is config.json's path,
    # {reason} the system's reason or one of the two after it, which
    # say that config.json is there but cannot be read; {error} is the
    # JSON parser's complaint, in English.
    "config_unsaved": "Could not save settings to {path}: {reason}",
    "config_unreadable": "it could not be read ({error}); fix or remove it, then try again",
    "config_not_object": "it does not hold a JSON object; fix or remove it, then try again",

    # `linecast location`.  IP geolocation is the guess at the place
    # from the internet address.  {label} is the place's name as the
    # geocoder gives it, in the nominative (set it after a colon or in
    # apposition where your grammar would bend it), {latlng} its
    # coordinates.
    "location_description": "Show or set a fixed location that overrides IP geolocation",
    "location_help_set": "save a fixed location",
    "location_help_place": "place name or 'lat,lng'",
    "location_help_auto": "clear the fixed location and use IP geolocation",
    "location_help_search": "list places matching a query",
    "location_help_query": "part of a place name",
    "location_auto_tag": "auto (IP geolocation)",
    "location_run_auto": "Run 'linecast location auto' to return to IP geolocation.",
    "location_set": "Location set to {label} ({latlng})",
    "location_auto": "Location set to auto (IP geolocation)",

    # `linecast language`.  {code} is a language's code, {name} its
    # name in itself ("Français", whatever language this is in); a code
    # linecast has no words in is named by language_unspoken, which
    # says the app stays in English but a provider (India's alerts) may
    # publish in it.
    "language_description": "Show or set the language linecast speaks",
    "language_help_action": ("show the current language (default), save a language code, or "
                             "auto to follow the terminal's language"),
    # The page's last paragraph: {codes} and {variants} are the codes.
    # zh-TW, zh-Hant, pt_BR and pt are codes, as typed.
    "language_epilog": ("Languages: {codes}; the regional variants {variants}. A locale's name "
                        "works too (zh-TW is zh-Hant, pt_BR is pt), and another two-letter code "
                        "is kept for the providers that publish in it (India's alerts, for one) "
                        "while the rest stays in English."),
    "language_invalid": "'{value}' is not a language code; choose from {codes}",
    "language_unspoken": "not one linecast speaks, so English except where a provider has it",
    # The bracket's word when nothing chose a language and English is
    # the default.
    "language_default": "default",
    # Over the list of languages, and over the regional variants' part
    # of it; <code> is a placeholder, as typed.  The languages are
    # listed each under its own name (LANGUAGE_NAME), in every language.
    "language_pick": "Run 'linecast language <code>' to pick one of:",
    "language_variants": "or a regional variant:",
    "language_run_auto": "Run 'linecast language auto' to follow the terminal's language.",
    # {code} is the code as typed; {name} the language's name in itself
    # (LANGUAGE_NAME: "Français", "日本語"), the same whatever the
    # interface language, so it stands in brackets as it is.
    "language_set": "Language set to {code} ({name})",
    # {code} and {name} as language_set's; {source} is the variable that
    # gave the terminal's language, LANG.
    "language_auto_locale": "Language set to auto ({code} {name}, from {source})",
    "language_auto_english": "Language set to auto (English)",

    # `linecast units`.  metric and imperial are the choices, as typed;
    # the US is the United States.
    "units_description": "Show or set the preferred measurement units",
    "units_help_metric": "celsius, km/h (m/s in some languages), mm, and meters everywhere",
    "units_help_imperial": "fahrenheit, mph, inches, and feet everywhere",
    "units_help_auto": "clear the saved units and use your country's",
    # The tag when the country could not be found, so the default is
    # metric.
    "units_auto_unknown": "auto: country unknown, so metric",
    "units_set_metric": "Units set to metric (celsius, km/h or m/s, mm, meters)",
    "units_set_imperial": "Units set to imperial (fahrenheit, mph, inches, feet)",
    "units_auto": "Units set to auto (metric; imperial in the US)",

    # `linecast wind`.  km/h, m/s, mph and kn are the choices, as typed.
    "wind_description": "Show or set the unit for wind speeds in weather and radar",
    "wind_help_kmh": "kilometers per hour, whatever the other units",
    "wind_help_ms": "meters per second, whatever the other units",
    "wind_help_mph": "miles per hour, whatever the other units",
    "wind_help_kn": "knots, whatever the other units",
    "wind_help_auto": "clear the saved wind units and follow the units and the language",
    # The tag: the default follows the units ({units}: metric or
    # imperial) and the language ({code}, its code).
    "wind_auto_tag": "auto: {units} units, {code}",
    "wind_set": "Wind speeds set to {unit}",
    "wind_auto": "Wind speeds set to auto (follows the units and the language)",

    # `linecast clock`.  The choices are typed 12 and 24.
    "clock_description": "Show or set the preferred clock style (12-hour or 24-hour)",
    "clock_help_12": "12-hour clock everywhere",
    "clock_help_24": "24-hour clock everywhere",
    "clock_help_auto": "clear the saved clock and use your country's",
    # The value shown for a clock, {n} 12 or 24: "24-hour".
    "clock_value": "{n}-hour",
    "clock_auto_unknown": "auto: country unknown, so 24-hour",
    "clock_set": "Clock set to {n}-hour",
    "clock_auto": "Clock set to auto (follows the country)",

    # `linecast week`: the day the moon's month view starts its weeks
    # on.  monday, sunday and saturday are the choices, as typed.
    "week_description": "Show or set the day the week opens on in the moon's month view",
    "week_help_monday": "open the week on Monday everywhere",
    "week_help_sunday": "open the week on Sunday everywhere",
    "week_help_saturday": "open the week on Saturday everywhere",
    "week_help_auto": "clear the saved week and use your country's",
    "week_auto_unknown": "auto: country unknown, so monday",
    # {week} is the choice, as typed: "Week set to open on sunday".
    "week_set": "Week set to open on {week}",
    "week_auto": "Week set to auto (follows the country)",

    "dewpoint_description": "Show or set whether the hourly graph has a dew point line",
    "dewpoint_help_off": "no dew point line on the hourly graph",
    "dewpoint_help_on": "a dim dew point line behind the hourly temperature curve",
    "dewpoint_help_auto": "clear the saved setting; the line is off by default",
    # {value} is on or off, as typed.
    "dewpoint_set": "Dew point line set to {value}",
    "dewpoint_auto": "Dew point line set to auto (off by default)",

    # `linecast dates`.  gregorian and solar-hijri are the choices, as
    # typed; the Solar Hijri calendar is Iran's civil calendar.
    "dates_description": "Show or set the calendar dates are written in",
    "dates_help_gregorian": "Gregorian dates in every language",
    "dates_help_solar_hijri": "Solar Hijri dates, Iran's civil calendar, in every language",
    "dates_auto_tag": "auto: solar-hijri with --lang fa, gregorian otherwise",
    "dates_set": "Dates set to the {choice} calendar in every language",
    "dates_auto": "Dates set to auto (solar-hijri with --lang fa, gregorian otherwise)",

    # `linecast digits`.  latin and native are the choices, as typed;
    # 0-9 and ۰-۹ are the digits themselves.
    "digits_description": "Show or set the digits numbers are written in",
    "digits_help_latin": "0-9 in every language",
    "digits_help_native": ("the language's own digits (Persian ۰-۹ in Persian); languages "
                           "without their own are unaffected"),
    "digits_auto_tag": "auto: the language's own digits where it has them, 0-9 otherwise",
    "digits_set_latin": "Digits set to 0-9 in every language",
    "digits_set_native": "Digits set to each language's own, where it has them",
    "digits_auto": "Digits set to auto (the language's own digits where it has them, 0-9 otherwise)",

    # `linecast icons`.  nerd, emoji and plain are the choices, as
    # typed; a Nerd Font is a font with extra icons patched in.
    "icons_description": "Show or set the preferred icon set",
    "icons_help_nerd": "Nerd Font glyphs everywhere (your font must be a Nerd Font)",
    "icons_help_emoji": "standard emoji everywhere",
    "icons_help_plain": "plain Unicode everywhere",
    "icons_help_auto": "clear the saved icons and detect from the terminal",
    # Under the first line when the terminal decided.
    "icons_detected": "Detected from the terminal; piped output is always plain.",
    "icons_set_nerd": "Icons set to nerd (Nerd Font glyphs)",
    "icons_set_emoji": "Icons set to emoji (standard emoji)",
    "icons_set_plain": "Icons set to plain (plain Unicode)",
    "icons_auto": "Icons set to auto (detected from the terminal)",

    # `linecast calendar`: the traditional calendar the moon view shows.
    # The choices are typed as they are.  Each calendar's line in
    # --help opens with its own name, in its own script where it has
    # one (农历, 旧暦, 음력, âm lịch, จันทรคติไทย, Kaulana Mahina,
    # Misseristal): keep those names as they are, and the places, the
    # holidays and the months' names too.  UTC+8 is a time zone.
    "calendar_description": "Show or set the traditional calendar the moon follows",
    "calendar_help_chinese": "农历 — months from new moons at UTC+8",
    "calendar_help_japanese": "旧暦 — the same rules at UTC+9",
    "calendar_help_korean": "음력 — the same rules at UTC+9",
    "calendar_help_vietnamese": "âm lịch — the same rules at UTC+7",
    # วันพระ are the Buddhist holy days; Suriyayart is the Thai
    # calendar's arithmetic.
    "calendar_help_thai": "จันทรคติไทย — the Suriyayart arithmetic, with วันพระ and festivals",
    "calendar_help_hawaiian": ("Kaulana Mahina — nights counted from the first visible crescent "
                               "over Hawaiʻi"),
    "calendar_help_samoan": ("American Samoa — nights counted from the first visible crescent "
                             "over Pago Pago"),
    "calendar_help_chamorro": "Guam — nights counted from the first visible crescent over Hagåtña",
    # CHamoru and Refaluwasch are the two languages of the Northern
    # Mariana Islands (CNMI).
    "calendar_help_refaluwasch": "CNMI — the same nights, CHamoru and Refaluwasch names together",
    "calendar_help_islamic": ("Umm al-Qura — the Hijri date by Saudi Arabia's civil rule, with "
                              "Ramadan, the Eids, and the other observances"),
    "calendar_help_hebrew": ("Hebrew — the date by the fixed calendar, with Rosh Hashanah, "
                             "Pesach, and the other holidays"),
    "calendar_help_icelandic": ("Misseristal — the old Icelandic calendar's weeks of summer and "
                                "winter, its months from Harpa to Einmánuður, and its named "
                                "days and moons"),
    # The Old Farmer's Almanac is a book's title; solunar periods are
    # the hours the Moon is said to favour fishing and hunting.
    "calendar_help_almanac": "Old Farmer's Almanac — gardening by the moon and solunar periods",
    "calendar_help_none": "no calendar lines, whatever the language",
    "calendar_help_auto": "clear the saved calendar and follow the language",
    # The tag when the language decides: which calendar comes with which
    # --lang.  The codes and the choices stay as they are.
    "calendar_natural": ("chinese with --lang zh, japanese with ja, korean with ko, vietnamese "
                         "with vi, thai with th, islamic with fa, ar, or ur, hebrew with he, "
                         "icelandic with is; none otherwise"),
    "calendar_set_none": "Calendar turned off; the moon panel keeps the phase lines only",
    # What the moon shows once a calendar is set; {choice} is the
    # choice, as typed.  The lunisolar line is for chinese, japanese,
    # korean and vietnamese.  The pō mahina are the Hawaiian nights of
    # the moon, the anahulu its three ten-night periods; Masina Fou,
    # Masina Maunā, Sinahen Håcha and Sinahi are night names.
    "calendar_set_lunisolar": ("Calendar set to {choice}: the moon shows its lunar date, solar "
                               "term, and next festival in every language"),
    "calendar_set_hawaiian": ("Calendar set to {choice}: the moon names each night — the pō "
                              "mahina, its anahulu, and its counsel — in every language"),
    "calendar_set_samoan": ("Calendar set to {choice}: the moon names each night by the American "
                            "Samoa lunar calendar — Masina Fou to Masina Maunā — in every "
                            "language"),
    "calendar_set_chamorro": ("Calendar set to {choice}: the moon names each night by the Guam "
                              "lunar calendar — Sinahen Håcha to Sinahi — in every language"),
    "calendar_set_refaluwasch": ("Calendar set to {choice}: the moon names each night by the "
                                 "CNMI lunar calendar, the CHamoru name with the Refaluwasch "
                                 "beside it, in every language"),
    "calendar_set_islamic": ("Calendar set to {choice}: the moon shows the Hijri date by the "
                             "Umm al-Qura calendar, the coming month, and the next observance "
                             "in every language"),
    "calendar_set_hebrew": ("Calendar set to {choice}: the moon shows the Hebrew date, the "
                            "coming month, and the next holiday in every language"),
    "calendar_set_icelandic": ("Calendar set to {choice}: the moon shows the week of summer or "
                               "winter, the month, and the named days and moons of the old "
                               "Icelandic calendar in every language"),
    "calendar_set_thai": ("Calendar set to {choice}: the moon shows its lunar date, the coming "
                          "วันพระ, and the next festival in every language"),
    "calendar_set_almanac": ("Calendar set to {choice}: the moon shows the Old Farmer's "
                             "gardening rule and the day's solunar periods in every language"),
    "calendar_auto": ("Calendar set to auto (chinese with --lang zh, japanese with ja, korean "
                      "with ko, vietnamese with vi, thai with th, islamic with fa, ar, or ur, "
                      "hebrew with he, icelandic with is; none otherwise)"),

    # `linecast hours`: the system of hours sunshine reads the day in.
    # The choices are typed as they are.  The zmanim are the halachic
    # times of day; the Gr"a and the Magen Avraham are two authorities,
    # alot and tzeit dawn and nightfall; the horae and vigiliae are the
    # Roman hours and night watches; koku are the Edo hours, 明六つ and
    # 暮六つ the bells at dawn and dusk, 不定時法 the system's Japanese
    # name; Fajr, Asr and Isha are prayers, and Hanafi and Shafi'i
    # schools; "saa 1 asubuhi" is Swahili for seven in the morning.
    # Keep those words as they are, or as your language writes them.
    "hours_description": "Show or set the system of hours sunshine reads the day in",
    "hours_help_halachic": "the zmanim by the Gr\"a: sunrise to sunset in twelve, with the day's marks",
    "hours_help_halachic_mga": ("the zmanim by the Magen Avraham: alot to tzeit, seventy-two "
                                "minutes either side"),
    "hours_help_roman": "twelve horae by day, four vigiliae by night",
    "hours_help_japanese": "不定時法 — six koku of day and six of night, by the Edo bells",
    "hours_help_islamic": ("the prayer times, Fajr to Isha, by the country's convention, and "
                           "the fast in Ramadan"),
    "hours_help_islamic_hanafi": "the same, with the Hanafi Asr",
    "hours_help_islamic_shafii": "the same, with the Shafi'i Asr",
    # Each prayer-time convention's line: {name} is the body whose
    # convention it is, "Muslim World League", in English, which no
    # grammar can bend: let it stand after your word for convention, or
    # in quotes.
    "hours_help_method": "the {name} convention",
    "hours_help_swahili": "Swahili time: saa 1 asubuhi at seven, saa 1 usiku at seven in the evening",
    "hours_help_none": "no hours, whatever the language",
    "hours_help_auto": "clear the saved hours and follow the language",
    # The tag when nothing is saved: the language decides.
    "hours_natural": "swahili with --lang sw, else none",
    # {commands} as setting_run_to_fix's.
    "hours_run_to_choose": "Run {commands} to read the day in one.",
    "hours_run_auto": "Run '{command}' to clear the setting.",
    "hours_set_none": "Hours turned off; sunshine keeps the civil clock",
    # What sunshine shows once hours are set; {choice} is the choice, as
    # typed.
    "hours_set_halachic": ("Hours set to {choice}: sunshine reads the day in the zmanim by the "
                           "Gr\"a: twelve hours from sunrise to sunset, and the day's marks "
                           "from alot to tzeit"),
    "hours_set_halachic_mga": ("Hours set to {choice}: sunshine reads the day in the zmanim by "
                               "the Magen Avraham: twelve hours from alot to tzeit, seventy-two "
                               "minutes either side of the Sun"),
    "hours_set_roman": ("Hours set to {choice}: sunshine reads the day in the twelve horae of "
                        "the day and the four vigiliae of the night"),
    "hours_set_japanese": ("Hours set to {choice}: sunshine reads the day in the six koku of day "
                           "and night, 明六つ to 暮六つ, as the Edo bells struck them"),
    "hours_set_islamic": ("Hours set to {choice}: sunshine reads the day in the prayer times, "
                          "Fajr to Isha, by the country's convention, and the fast in Ramadan"),
    "hours_set_swahili": ("Hours set to {choice}: sunshine reads the day in Swahili time: twelve "
                          "hours from six in the morning and twelve from six in the evening, "
                          "saa 1 asubuhi at seven"),
    "hours_set_islamic_hanafi": ("Hours set to {choice}: sunshine reads the day in the prayer "
                                 "times with the Hanafi school's later Asr"),
    "hours_set_islamic_shafii": ("Hours set to {choice}: sunshine reads the day in the prayer "
                                 "times with the Shafi'i school's Asr, whatever the country"),
    # {name} as hours_help_method's.
    "hours_set_method": ("Hours set to {choice}: sunshine reads the day in the prayer times by "
                         "the {name} convention, whatever the country"),
    "hours_auto": "Hours set to auto (swahili with --lang sw, else none)",

    # `linecast culture`: whose constellations the sky draws.  Each
    # culture's own line in --help is its name from SKY_CULTURES.  The
    # IAU is the International Astronomical Union; NAME is a
    # placeholder, as typed.
    "culture_description": ("Show or set the sky culture the sky command draws: whose "
                            "constellations and star names it uses"),
    "culture_help_none": "the IAU sky, whatever the language",
    "culture_help_auto": "clear the saved culture and follow the language",
    "culture_natural": "chinese with --lang zh; the IAU sky otherwise",
    "culture_run_to_fix": "Run 'linecast culture NAME' to fix one; 'linecast culture --help' lists them.",
    "culture_set_none": "Culture turned off; the sky keeps the IAU constellations and names",
    # {choice} is the choice as typed; {title} the culture's name as
    # SKY_CULTURES gives it in your language, in the nominative
    # ("Norse").  Where your
    # grammar would bend the name, set it apart instead (in quotes,
    # after a colon), so it reads as it stands.
    "culture_set": ("Culture set to {choice}: the sky draws the {title} constellations and star "
                    "names in every language"),
    "culture_auto": "Culture set to auto (chinese with --lang zh; the IAU sky otherwise)",
}


# `linecast doctor`, the report to paste into a bug report.  Its titles,
# its row labels and the phrases that explain a value are translated;
# the values themselves (versions, paths, variables and their values,
# the settings and where each came from, "auto: US", "metric
# (LINECAST_UNITS)") and the providers section stay as they are, and
# `doctor --json` is English throughout.  The labels are padded to the
# longest, so keep them short; a phrase may be as long as it needs.
DOCTOR = {
    # The section titles; the first section's is linecast's name.
    "paths": "paths",
    "terminal": "terminal",
    "preferences": "preferences",
    "environment": "environment",
    "providers": "providers",
    # The row labels.  The preferences' rows are the settings, one a
    # row, by what each sets (units, wind speeds, the clock, the week's
    # first day, the calendar dates are written in, the digits).
    "version": "version",
    "platform": "platform",
    "install": "install",
    "settings": "settings",
    "cache": "cache",
    "map_tiles": "map tiles",
    "color": "color",
    "size": "size",
    "icons": "icons",
    # A row showing one glyph of each icon set, and the row under it the
    # cells each takes.
    "glyph_check": "glyph check",
    "glyph_width": "glyph width",
    "theme": "theme",
    "right_to_left": "right to left",
    # A row showing a word of Persian and of Hebrew, to see whether the
    # font has the letters.
    "script_check": "script check",
    "units": "units",
    "wind": "wind",
    "clock": "clock",
    "dewpoint": "dew point",
    "week": "week",
    "dates": "dates",
    "digits": "digits",
    "location": "location",
    "language": "language",
    "calendar": "calendar",
    "culture": "culture",
    "hours": "hours",
    # A copy of linecast run from get.sh without installing it; `pip
    # install linecast` is a command.
    "install_temporary": "temporary (get.sh); `pip install linecast` to keep it",
    # After the settings file's path, in brackets: the settings it holds
    # ({keys}, their names, as code), one a run cannot read ({name}
    # (ignored)), or none.
    "settings_exists": "exists; {keys}",
    "settings_ignored": "{name} (ignored)",
    "settings_no_keys": "no keys",
    # After a path, in brackets: the file or directory is not there yet.
    "not_created": "not created yet",
    # After the cache directory's path, in brackets: how many files and
    # how many bytes it holds ({size}: "3.1 MB"), and whether linecast
    # can write in it; {reason} is the system's, in English.  The count
    # takes the plural forms your language has (cache_exists_one,
    # _few, _many), {count} the number written out ("1,204", or
    # more_than's).
    "cache_exists": "exists; {count} files, {size}",
    "more_than": "more than {count}",
    # The units of a size in bytes, by powers of 1000: bytes, kilobytes,
    # megabytes, gigabytes.  Every language that writes these symbols
    # shares them; French writes octets (o, ko, Mo, Go).
    "unit_b": "B",
    "unit_kb": "kB",
    "unit_mb": "MB",
    "unit_gb": "GB",
    "cache_writable": "writable",
    "cache_not_writable": "NOT writable ({reason})",
    # The map tiles' share of the cache, {size} of {cap} at most, which
    # is trimmed back when `linecast maps` starts.
    "map_tiles_size": "{size} of that (cap {cap}, swept when maps starts)",
    # On a Mac, a cache left in the old place: the new place,
    # ~/Library/Caches/linecast, takes over once it is removed.
    "cache_legacy": "the older location; ~/Library/Caches/linecast takes over once this one is removed",
    "size_unknown": "unknown (not a terminal)",
    # In brackets, for a variable that is not set.
    "unset": "unset",
    # In brackets, the location row's value when a place is saved or a
    # variable gives one: the report keeps the place itself private.
    "set": "set",
    # In brackets after the color mode: output is going to a pipe or a
    # file, not a terminal.
    "not_tty": "stdout is not a tty",
    # Which colors the views draw in: the terminal's own palette, read
    # by asking the terminal (a probe), or a fixed palette, and why.
    # --classic-colors is a flag.
    "theme_classic": "fixed palette (--classic-colors)",
    "theme_probed": "terminal palette (probed)",
    "theme_not_tty": "fixed palette (not probed: stdout is not a tty)",
    "theme_no_answer": "fixed palette (the terminal did not answer the probe)",
    # After one of those, inside tmux; {name} is "tmux" or "tmux 3.5a".
    "theme_tmux": "inside {name}; terminal palette forwarding requires tmux 3.6 or newer",
    # Which icons the views use, chosen from the terminal; nerd, emoji
    # and plain are the icon sets' names, and the commands are code.
    "icons_nerd": "nerd font (this terminal bundles the glyphs)",
    "icons_emoji": "emoji (interactive terminal; run 'linecast icons nerd' if your font is a Nerd Font)",
    "icons_plain_not_tty": "plain (stdout is not a tty)",
    "icons_plain_console": "plain (this console is not known to draw emoji; 'linecast icons' picks a set)",
    # After the glyph widths, in brackets: measured by asking the
    # terminal, or assumed.
    "glyphs_measured": "this terminal's own answers",
    "glyphs_assumed": "assumed; the terminal did not answer the probe",
    # Who puts right-to-left text in order on screen: linecast, or the
    # terminal ({terminal}, its name: Konsole, Terminal.app), and what
    # to do if it reads backwards.  LINECAST_BIDI=... are settings to
    # type; the set -g line is a tmux command.  A sentence after the
    # first follows it after joiner (below).
    "bidi_off": "not ordered (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("the terminal (LINECAST_BIDI=terminal) orders each piece and joins "
                          "the letters, where linecast lays it out"),
    "bidi_terminal_known": ("{terminal} orders each piece and joins the letters, where linecast "
                            "lays it out"),
    "bidi_misplaces": ("{terminal} draws what follows right-to-left text too far right, which "
                       "linecast cannot correct: for Persian, Arabic, or Hebrew, use another "
                       "terminal"),
    "bidi_reads_backwards": ("if Persian, Arabic, or Hebrew reads backwards, the terminal's own "
                             "bidi rendering is off: set LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast orders and joins the letters, and asks the terminal to draw "
                      "them as sent"),
    "bidi_tmux": ("inside tmux the request reaches the outer terminal only with 'set -g "
                  "allow-passthrough on'"),
    # Tides take their own units where they differ: "tides imperial
    # (TIDES_UNITS)", {units} and {source} as code.
    "tides_units": "tides {units} ({source})",
    # Between two phrases in one row, "3.6 MB; writable": a semicolon
    # and a space.  Every language that writes it so shares this one; a
    # language whose semicolon reads otherwise (Greek's ; is its question
    # mark) carries its own.
    "joiner": "; ",
    # The location row when no place is saved: found from the internet
    # address.
    "location_auto": "auto (IP geolocation)",
    # Under environment when no variable linecast reads is set.
    "nothing_set": "nothing set",
    # Under providers with --offline, which skips asking them.
    "providers_skipped": "skipped (--offline)",
}
