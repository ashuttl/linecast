"""Welsh.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

A Welsh word changes its first letter after many of the words that
come before it: "glaw", but "siawns o law"; "dydd Llun", but "tan
ddydd Llun"; "Caerdydd", but "o Gaerdydd". The strings are written so
that a slot stands where its word keeps its own form, or takes one
mutation the tables carry: the precipitation nouns have their soft
mutation in PRECIP_PARTITIVES, the days theirs in ON_DAY and the
templates of a span, and a place name stands where nothing mutates it.
A number is written in figures, which do not mutate.
"""


LANGUAGE_NAME = "Cymraeg"


SETTINGS = {
    # CLDR's Welsh rule: a form each for 0, 1, 2, 3, and 6, and one for
    # the rest.  The noun after a number is singular, so the forms differ
    # only where the number mutates it, as two does: "2 ddiwrnod".
    "plural": "welsh",
    # Ch and Rh are single letters, which a one-cell label would cut in
    # half, and four months begin with M.
    "numeric_month_axis": True,
}


# CLDR's abbreviations, the stand-alone ones, as BBC Tywydd has them
DAY_NAMES = ["Llun", "Maw", "Mer", "Iau", "Gwe", "Sad", "Sul"]


FULL_DAY_NAMES = ["Dydd Llun", "Dydd Mawrth", "Dydd Mercher", "Dydd Iau", "Dydd Gwener",
                  "Dydd Sadwrn", "Dydd Sul"]


MONTHS = ["Ion", "Chwef", "Maw", "Ebr", "Mai", "Meh",
          "Gorff", "Awst", "Medi", "Hyd", "Tach", "Rhag"]
FULL_MONTHS = ["Ionawr", "Chwefror", "Mawrth", "Ebrill", "Mai", "Mehefin",
               "Gorffennaf", "Awst", "Medi", "Hydref", "Tachwedd", "Rhagfyr"]


# No Welsh source names these months; the customary transliterations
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


MONTH_DAY = "{day} {month}"


# Welsh Wikipedia's names (Gwedd leuad) for the waxing phases; it
# writes the waning ones several ways, and these say that the Moon is
# "ar ei chil", on the wane.
MOON_PHASES = ["Lleuad newydd", "Lleuad gilgant gynyddol", "Chwarter cyntaf",
               "Lleuad amgrwm gynyddol", "Lleuad lawn", "Lleuad amgrwm ar ei chil",
               "Chwarter olaf", "Lleuad gilgant ar ei chil"]


# Commands as verbnouns, as Welsh software labels them
HELP = {
    "settings": "gosodiadau",
    "save_settings": "Cadw’r newidiadau",
    "unsaved": "heb ei gadw",
    "saved": "wedi’i gadw",
    "settings_saved": "Wedi’i gadw fel rhagosodiad.",
    "hint_colors": "lliwiau",
    "hint_mode": "modd",
    "hint_view": "newid golwg",
    "weather_views": "rhagolwg / mis / blwyddyn",
    "month_colors": "tymheredd / gwyriad o'r cyfartaledd",
    "history_refresh": "adnewyddu'r hanes fesul awr",
    "hint_help": "cymorth",
    "key_wheel": "olwyn",
    "key_space": "bylchwr",
    "key_hover": "hofran",
    "key_click": "clicio",
    "key_drag": "llusgo",
    "key_enter": "enter",
    "forecast": "pori'r rhagolwg",
    "now": "dychwelyd i nawr",
    "alert": "darllen rhybudd",
    "radar_hover": "darllen rhybuddion, tymheredd a gwynt",
    "browser": "agor y rhybudd yn y porwr",
    "refresh": "adnewyddu'r rhagolwg",
    "time30": "symud yr amser fesul 30 munud",
    "time15": "symud yr amser fesul 15 munud",
    "year": "golwg diwrnod / blwyddyn",
    "bar_colors": "lliwiau'r bariau",
    "sun_times": "amseroedd codiad a machlud haul",
    "turn_moon": "troi'r Lleuad",
    "hide_text": "cuddio / dangos y testun",
    "calendar": "golwg disg / calendr",
    "months": "symud fesul mis",
    "years": "symud fesul blwyddyn",
    "days": "symud fesul diwrnod",
    "ends": "dechrau / diwedd",
    "tide_views": "golwg diwrnod / mis / blwyddyn / cyfansoddiad",
    "tide_views_no_year": "golwg diwrnod / mis",
    "tide_times": "y dŵr ar yr awr honno",
    "moon_times": "gwedd ac amseroedd codi / machlud",
    "day": "agor y diwrnod yn y golwg disg",
    "look": "edrych o gwmpas",
    "target": "mynd at y targed; eto i'r amser codi",
    "figures": "ffigurau / enwau'r cytserau",
    "cultures": "diwylliannau'r awyr",
    "calendars": "calendrau traddodiadol",
    "play_time": "chwarae amser: awr / diwrnod / wythnos yr eiliad",
    "compass": "wynebu G, GDdw, Dw, DDdw, D, DOr, Gor, GOr",
    "zenith": "edrych yn syth i fyny",
    "moon": "wynebu'r Lleuad pan fydd i fyny",
    "frames": "camu drwy'r fframiau ac oedi",
    "play": "chwarae / oedi (mae oedi'n dychwelyd i nawr)",
    "temperature": "haen tymheredd",
    "wind": "haen gwynt",
    "alerts": "haen rhybuddion",
    "theme": "dewis thema",
    "satellite": "radar / lloeren",
    "help_title": "bysellau",
    "help_close": "esc cau",
    "help_pan": "symud",
    "help_hover": "adnabod",
    "help_zoom": "chwyddo",
    "help_search": "chwilio",
    "help_keys": "y rhestr hon",
    "help_quit": "gadael",
}


WEATHER = {
    "month_temperature": "Tymheredd fesul awr",
    "month_departure": "Gwyriad o'r cyfartaledd fesul awr, {span}",
    "month_from_average": "{value} o'r cyfartaledd",
    "month_at_average": "cyfartaledd",
    "month_estimate": "Amcangyfrif model diweddar",
    "month_repeat": "Awr cloc a ailadroddir: cymedr y ddau ddarlleniad",
    "month_small": "Mae angen o leiaf {cols} colofn a {rows} rhes i ddangos hyn.",
    "month_loading": "Yn llwytho'r hanes fesul awr…",
    "month_unavailable": "Nid yw'r hanes fesul awr ar gael.",
    "month_partial": "Nid yw rhan o'r hanes fesul awr ar gael.",
    "month_average": "Cyfartaledd: yr un awr cloc, dyddiadau o fewn saith diwrnod, deng mlynedd.",
    "month_rows": "Mae dau ddiwrnod yn rhannu rhes mewn terfynellau byr; mae hofran yn darllen y ddau.",
    "month_missing": "Mae oriau coll yn aros yn wag; caiff oriau cloc a ailadroddir eu cyfartalu.",
    "month_extremes": "Colofn dde: y darlleniad isaf a'r uchaf fesul awr ym mhob rhes.",
    "today": "Heddiw",
    "today_short": "Hedd",
    # "O ddydd Llun" would mutate the day, and the day comes abbreviated;
    # it sits in brackets instead.
    "forecast_stale": "Hen ragolwg yw hwn ({day}); nid oedd modd nôl un mwy diweddar.",
    "forecast_stale_at": "Hen ragolwg yw hwn ({day}); nid oedd modd nôl un mwy diweddar am {time}.",
    "forecast_fetching": "Yn nôl rhagolwg mwy diweddar…",
    "alerts_unavailable": "Nid oedd modd gwirio'r rhybuddion.",
    "alerts_stale": "Rhybuddion fel yr oeddent ({when}); nid oedd modd gwirio am rai mwy diweddar.",
    "retry_run": "Rhedwch eto i roi cynnig arall arni.",
    "retry_key": "Pwyswch r i roi cynnig arall arni.",
    "credit_forecast": "Data tywydd gan {source}",
    "credit_alerts": "Rhybuddion gan {source}",
    "credit_current": "Amodau presennol gan {source}",
    # "Yn {place}" would mutate the station's name ("yng Nghaerdydd"); it
    # follows a colon.
    "credit_observed": "Arsylwyd am {time}: {place}, {distance} i ffwrdd",
    "metric_unit_sep": "",
    # Cilometr yr awr and milltir yr awr, as BBC Tywydd abbreviates them
    "unit_kmh": "km/a",
    "unit_mph": "mya",
    "feels": "teimlo fel",
    "wind": "Gwynt",
    "gusts": "hyrddiau",
    "humidity": "Lleithder",
    "chance": "siawns {p}",
    # The kind of precipitation after "o", with its soft mutation: "siawns
    # 40% o law"
    "chance_of": "siawns {p} o {what}",
    "amount_between": "{amount} rhwng {a} a {b}",
    "amount_all_day": "{amount} drwy'r dydd",
    "cloud": "Cwmwl {p}",
    "heaviest_around": "trymaf tua {time}",
    "dew_pt": "Gwlithbwynt",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    "metric_unit_sep_prose": " ",
    # The noun stays singular after a number: "3 modfedd"
    "precip_inch_prose": "{n} modfedd",
    # "Tan {time}" would mutate the day the time begins with, and the day
    # comes abbreviated: the alert "ends" at the time instead.
    "until": "yn dod i ben {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    # "Oerach" is cooler and colder alike, so no "_cold" forms
    "feels_humid": "Mae'r lleithder yn gwneud iddi deimlo'n gynhesach",
    "feels_sun": "Mae'r haul yn gwneud iddi deimlo'n gynhesach",
    "feels_wind": "Mae'r gwynt yn gwneud iddi deimlo'n oerach",
    "feels_dry": "Mae'r aer sych yn gwneud iddi deimlo'n oerach",
    # The comparison is of the high, "tymheredd uchaf", which is higher
    # or lower than the other day's: "4° yn uwch na heddiw".  The degree
    # sign, not the word, which the numbers would mutate ("2 radd").
    "degrees": "{n}°",
    "same_temp": "tua'r un fath â {ref_day}",
    "bit_warmer": "ychydig yn uwch na {ref_day}",
    "bit_cooler": "ychydig yn is na {ref_day}",
    "warmer": "yn uwch na {ref_day}",
    "cooler": "yn is na {ref_day}",
    "much_warmer": "yn llawer uwch na {ref_day}",
    "much_cooler": "yn llawer is na {ref_day}",
    "warmer_by": "{diff} yn uwch na {ref_day}",
    "cooler_by": "{diff} yn is na {ref_day}",
    "today_subj": "tymheredd uchaf heddiw",
    "tomorrow_subj": "tymheredd uchaf yfory",
    "yesterday": "ddoe",
    "today_ref": "heddiw",
    "will_be": "Bydd {subject} {comparison}",
    "will_be_then": "Bydd y tymheredd uchaf {comparison}",
    "high_up_to": "Bydd y tymheredd yn codi i {temp} {time}",
    "high_only_up_to": "Dim ond i {temp} y bydd y tymheredd yn codi {time}",
    "highs_warmer": "Cynhesach {day}",
    "highs_cooler": "Oerach {day}",
    "highs_much_warmer": "Llawer cynhesach {day}",
    "highs_much_cooler": "Llawer oerach {day}",
    "highs_then_cooler": "{change}, yna'n oerach eto {then}",
    "highs_then_warmer": "{change}, yna'n gynhesach eto {then}",
    # Precipitation line.  The noun opens the sentence in its own form,
    # and the verbnouns after "yn" agree with nothing, so one template
    # serves the singular and the plural.  After "o" and after "yn troi'n"
    # the noun takes the soft mutation, from PRECIP_PARTITIVES: "siawns o
    # law", "yn troi'n gawodydd".  After "yna" it keeps its own form.
    "ending": "{desc} yn dod i ben {time}",
    "continuing": "{desc} yn parhau drwy'r dydd",
    "ending_becoming": "{desc} ar hyn o bryd, yn troi'n {peak_art} {peak_time}, ac yn dod i ben {time}",
    "continuing_becoming": "{desc} ar hyn o bryd, yn troi'n {peak_art} {peak_time} ac yn parhau drwy'r dydd",
    "starting": "{desc} yn debygol o ddechrau {time}",
    "starting_becoming": "{desc} yn debygol o ddechrau {time}, yna {peak} {peak_time}",
    "starting_span": "Mae'n debygol y bydd {desc} {time}",
    "starting_span_becoming": "Mae'n debygol y bydd {desc} {time}, yna {peak} {peak_time}",
    "starting_span_heavier": "Mae'n debygol y bydd {desc} {time}, gan drymhau {peak_time}",
    "starting_chance": "Siawns o {desc_art} {time}",
    "starting_chance_becoming": "Siawns o {desc_art} {time}, yna {peak} {peak_time}",
    "starting_sure": "{desc} yn dechrau {time}",
    "starting_sure_becoming": "{desc} yn dechrau {time}, yna {peak} {peak_time}",
    "continuing_night": "{desc} yn parhau drwy'r nos",
    "continuing_night_becoming": "{desc} ar hyn o bryd, yn troi'n {peak_art} {peak_time} ac yn parhau drwy'r nos",
    "ending_heavier": "{desc} ar hyn o bryd, yn trymhau {peak_time}, ac yn dod i ben {time}",
    "continuing_heavier": "{desc} ar hyn o bryd, yn trymhau {peak_time} ac yn parhau drwy'r dydd",
    "continuing_night_heavier": "{desc} ar hyn o bryd, yn trymhau {peak_time} ac yn parhau drwy'r nos",
    "starting_heavier": "{desc} yn debygol o ddechrau {time}, gan drymhau {peak_time}",
    "starting_chance_heavier": "Siawns o {desc_art} {time}, gan drymhau {peak_time}",
    "starting_sure_heavier": "{desc} yn dechrau {time}, gan drymhau {peak_time}",
    # Rain over a span of hours has no "yn dechrau": "glaw o 15:00 tan
    # 18:00".  The end after a start said on its own is a verbnoun, which
    # agrees with nothing: "yn dechrau cyn hir, cyn dod i ben tua 18:00"
    "starting_sure_span": "{desc} {time}",
    "starting_ending": "{sentence}, cyn dod i ben {time}",
    "more_later": "Rhagor o {desc_art} {time}",
    # The amount takes "rhyw", so that "tua" is not said twice beside an
    # hour: "tua 02:00 ar ôl rhyw 7 cm yn rhagor".  "Rhyw" softens:
    # modfedd, "rhyw fodfedd"
    "snow_about": "rhyw {amt}",
    "snow_about_inch": "rhyw fodfedd",
    "snow_under_inch": "llai na modfedd",
    # The deadline is in the "_by" forms below, "erbyn heno"
    "snow_by": "{amount} o eira {time}",
    "snow_first": "{amount} o eira yn gyntaf",
    "snow_more_ending": "{sentence} ar ôl {amount} yn rhagor",
    "snow_more_by": "{sentence}, {amount} yn rhagor {time}",
    "snow_in_all": "{sentence}, {amount} i gyd",
    "fog_ending": "Niwl yn clirio {time}",
    "fog_continuing": "Niwl drwy'r dydd",
    "fog_continuing_night": "Niwl drwy'r nos",
    "fog_starting": "Niwl {time}",
    "fog_starting_ending": "Niwl {time}, yn clirio {end}",
    "shortly": "cyn hir",
    "in_about_an_hour": "ymhen rhyw awr",
    "in_a_couple_hours": "ymhen awr neu ddwy",
    "around": "tua {time}",
    # "Tua" aspirates: canol, chanol
    "around_noon": "tua chanol dydd",
    "around_midnight": "tua chanol nos",
    "around_noon_tomorrow": "tua chanol dydd yfory",
    # Tomorrow's hours and a span of hours.  "O" and "tan" soften where
    # "tua" aspirates: "o ganol dydd", "tan ganol nos"
    "around_tomorrow": "tua {time} yfory",
    "span_hours": "o {start} tan {end}",
    "span_hours_tomorrow": "o {start} tan {end} yfory",
    "noon_from": "ganol dydd",
    "noon_to": "ganol dydd",
    "midnight_from": "ganol nos",
    "midnight_to": "ganol nos",
    "same_time": "bryd hynny",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "erbyn hynny",
    "same_part_later": "yn ddiweddarach",
    "overnight": "dros nos",
    # A time said as an adverb takes the soft mutation: bore, "fore
    # yfory"; prynhawn, "brynhawn yfory"
    "early_tomorrow_morning": "yn gynnar fore yfory",
    "tomorrow_morning": "fore yfory",
    "tomorrow_afternoon": "brynhawn yfory",
    "tomorrow_evening": "nos yfory",
    # The days are in ON_DAY, each with its mutation: "ddydd Llun"
    "on_day": "{day}",
    "then_early_morning": "yn gynnar yn y bore",
    "then_morning": "yn y bore",
    "then_later_morning": "yn hwyrach yn y bore",
    "then_afternoon": "yn y prynhawn",
    "then_later_afternoon": "yn hwyrach yn y prynhawn",
    "then_evening": "gyda'r nos",
    "then_later_evening": "yn hwyrach gyda'r nos",
    # "Heno" is this evening and tonight alike
    "this_morning": "y bore yma",
    "this_afternoon": "y prynhawn yma",
    "this_evening": "heno",
    "tonight": "heno",
    # "By" a part of the day, after "erbyn", which does not mutate
    "this_morning_by": "erbyn y bore yma",
    "this_afternoon_by": "erbyn y prynhawn yma",
    "this_evening_by": "erbyn heno",
    "tonight_by": "erbyn heno",
    "tomorrow_morning_by": "erbyn bore yfory",
    "tomorrow_afternoon_by": "erbyn prynhawn yfory",
    "tomorrow_evening_by": "erbyn nos yfory",
    "sky_clearing": "Yr awyr yn clirio {time}",
    "sky_clouding": "Yn cymylu {time}",
    # The days are in ON_FULL_DAY
    "on_full_day": "{day}",
    "rain_next_chance": "Siawns o {desc_art} {time}",
    "rain_next_likely": "{desc} yn debygol {time}",
    "rain_next": "{desc} {time}",
    # The first day of a pair is an adverb and mutates, the second
    # follows "a" and does not.  A longer run is "between" its ends:
    # "o ddydd Mawrth" after "yn debygol" would read as "likely to".
    # The day's name alone fills each slot (DAY_SPANS).
    "on_two_days": "ddydd {first} a dydd {second}",
    "from_day_to_day": "rhwng dydd {first} a dydd {last}",
    "rain_run_heaviest": "{sentence}, trymaf {day}",
    "tomorrow_and_day": "yfory a dydd {second}",
    "from_tomorrow_to_day": "rhwng yfory a dydd {last}",
    "on_tomorrow": "yfory",
    # "Gyda" aspirates c, p, and t; the storms it comes before begin
    # with s.
    "rain_run_with": "{sentence}, gyda {with} {day}",
    "rain_run_then": "{sentence}, yna {with} {day}",
    "rain_run_heaviest_with": "{sentence}, trymaf {day} gyda {with}",
    "gusts_to": "Hyrddiau hyd at {speed} {time}",
    "with_gusts": "{sentence}, gyda hyrddiau hyd at {speed}",
    "freeze_tonight": "O dan y rhewbwynt {time}, i lawr i {temp}",
    "freeze_light": "O dan y rhewbwynt {time}",
    "feels_ahead_hot": "Bydd hi'n teimlo mor boeth â {temp} {time}",
    "feels_ahead_hot_humid": "Bydd y lleithder yn gwneud iddi deimlo mor boeth â {temp} {time}",
    "feels_ahead_hot_sun": "Bydd yr haul yn gwneud iddi deimlo mor boeth â {temp} {time}",
    "feels_ahead_cold": "Bydd hi'n teimlo mor oer â {temp} {time}",
    "feels_ahead_cold_wind": "Bydd y gwynt yn gwneud iddi deimlo mor oer â {temp} {time}",
    # "Awr" is feminine, so "diwethaf" mutates after it
    "past_precip": "{amt} o {ptype} yn y 24 awr ddiwethaf",
    # After "o", with the soft mutation.  Rain and snow together are
    # "eirlaw", sleet.
    "snow": "eira",
    "rain": "law",
    "mixed_precip": "eirlaw",
    "Snow": "Eira",
    "Rain": "Glaw",
    "Mix": "Eirlaw",
    "q_to_close": "q i gau",
    "o_to_open": "o i agor yn y porwr",
    "scroll": "sgrolio",
    "space_to_now": "bylchwr i ddychwelyd i nawr",
    "hist_near_avg": "tua'r cyfartaledd",
    "hist_above_avg": "{diff} uwchlaw'r cyfartaledd",
    "hist_below_avg": "{diff} islaw'r cyfartaledd",
    "avg": "cyf.",
    "of_water": "{amt} o ddŵr",
    "loading": "Yn llwytho",
    "alert_unnamed": "Anhysbys",
}


CONDITIONS = {
    0: "Clir", 1: "Clir gan mwyaf", 2: "Rhannol gymylog", 3: "Cymylog",
    45: "Niwl", 48: "Niwl rhewllyd",
    51: "Glaw mân ysgafn", 53: "Glaw mân", 55: "Glaw mân trwm",
    56: "Glaw mân rhewllyd", 57: "Glaw mân rhewllyd",
    61: "Glaw ysgafn", 63: "Glaw", 65: "Glaw trwm",
    66: "Glaw rhewllyd", 67: "Glaw rhewllyd",
    71: "Eira ysgafn", 73: "Eira", 75: "Eira trwm", 77: "Eira mân",
    80: "Cawodydd ysgafn", 81: "Cawodydd", 82: "Cawodydd trwm",
    85: "Cawodydd eira", 86: "Cawodydd eira trwm",
    95: "Storm fellt a tharanau", 96: "Storm fellt a tharanau", 99: "Storm fellt a tharanau",
    "mostly_cloudy": "Cymylog gan mwyaf",
}


# Storms are plural in the prose; the header names the one overhead.
PRECIP = {
    51: "glaw mân ysgafn", 53: "glaw mân", 55: "glaw mân trwm",
    56: "glaw mân rhewllyd", 57: "glaw mân rhewllyd",
    61: "glaw ysgafn", 63: "glaw", 65: "glaw trwm",
    66: "glaw rhewllyd", 67: "glaw rhewllyd",
    71: "eira ysgafn", 73: "eira", 75: "eira trwm", 77: "eira mân",
    80: "cawodydd ysgafn", 81: "cawodydd", 82: "cawodydd trwm",
    85: "cawodydd eira", 86: "cawodydd eira trwm",
    95: "stormydd mellt a tharanau", 96: "stormydd mellt a tharanau",
    99: "stormydd mellt a tharanau",
}


# The nouns with the soft mutation, after "o" and "yn": glaw, "o law";
# cawodydd, "yn troi'n gawodydd".  Eira begins with a vowel and stormydd
# with s, which do not mutate.
PRECIP_PARTITIVES = {
    51: "law mân ysgafn", 53: "law mân", 55: "law mân trwm",
    56: "law mân rhewllyd", 57: "law mân rhewllyd",
    61: "law ysgafn", 63: "law", 65: "law trwm",
    66: "law rhewllyd", 67: "law rhewllyd",
    71: "eira ysgafn", 73: "eira", 75: "eira trwm", 77: "eira mân",
    80: "gawodydd ysgafn", 81: "gawodydd", 82: "gawodydd trwm",
    85: "gawodydd eira", 86: "gawodydd eira trwm",
    95: "stormydd mellt a tharanau", 96: "stormydd mellt a tharanau",
    99: "stormydd mellt a tharanau",
}


# A day in a sentence is an adverb, and takes the soft mutation: "ddydd
# Llun".
ON_DAY = {0: "ddydd Llun", 1: "ddydd Mawrth", 2: "ddydd Mercher", 3: "ddydd Iau",
          4: "ddydd Gwener", 5: "ddydd Sadwrn", 6: "ddydd Sul"}


ON_FULL_DAY = {0: "ddydd Llun", 1: "ddydd Mawrth", 2: "ddydd Mercher", 3: "ddydd Iau",
               4: "ddydd Gwener", 5: "ddydd Sadwrn", 6: "ddydd Sul"}


# The day's name without "dydd", which the templates of a span write
# with the mutation each place takes: "ddydd Iau a dydd Gwener",
# "rhwng dydd Sadwrn a dydd Llun".
DAY_SPANS = {
    "and_first": {0: "Llun", 1: "Mawrth", 2: "Mercher", 3: "Iau", 4: "Gwener", 5: "Sadwrn", 6: "Sul"},
    "and_second": {0: "Llun", 1: "Mawrth", 2: "Mercher", 3: "Iau", 4: "Gwener", 5: "Sadwrn", 6: "Sul"},
    "from": {0: "Llun", 1: "Mawrth", 2: "Mercher", 3: "Iau", 4: "Gwener", 5: "Sadwrn", 6: "Sul"},
    "to": {0: "Llun", 1: "Mawrth", 2: "Mercher", 3: "Iau", 4: "Gwener", 5: "Sadwrn", 6: "Sul"},
}


# A place's name would mutate after "o" or "yn"; it follows a verbnoun
# or "ar gyfer", which leave it as it is.
LOCATIONS = {
    "locations": "Lleoliadau",
    "add": "Ychwanegu lleoliad",
    "clear": "Clirio lleoliadau diweddar",
    "loading": "Yn llwytho {name}…",
    "failed": "Nid oedd modd llwytho'r tywydd ar gyfer {name}. Rhowch gynnig arall arni.",
    "save": "Cadw {name} fel y rhagosodiad",
    "saved": "Cadwyd {name} fel y rhagosodiad ar gyfer pob golwg.",
    "save_failed": "Nid oedd modd cadw'r lleoliad rhagosodedig. Rhowch gynnig arall arni.",
    "place_failed": "Nid oedd modd llwytho {name}. Rhowch gynnig arall arni.",
}


RADAR = {
    "loading": "yn llwytho…",
    "hint": "bylchwr chwarae/oedi · sgrolio/←→ cam · +/- chwyddo · llusgo i symud / wasd · 1 tymheredd · 2 gwynt · c thema · v lloeren · q gadael",
    "theme": "thema",
    "now": "nawr",
    # "12 km i'r GDdw o Gaerdydd" would mutate the place name; the place
    # comes first, and the distance after a colon.
    "near": "{name}: {dist} {unit} i'r {dir}",
    # BBC Tywydd's abbreviations: gogledd, dwyrain, de, gorllewin
    "compass": "G GDdw Dw DDdw D DOr Gor GOr",
    "forecast": "rhagolwg",
    "echo_pct": "{pct}% adlais",
    "cloud_pct": "{pct}% cwmwl",
    "water": "dŵr",
    "radar_unavailable": "radar ddim ar gael ({err})",
    "credit_model": "Model dyodiad gan {source} (dim radar yma)",
    "no_frames": "dim fframiau radar ar gael",
}


MAPS = {
    "hint": "wasd · v golwg · / chwilio · ? cymorth",
    "hint_route": "r cyfarwyddiadau · n clirio",
    "credit_terrain": "Tirwedd: {source}",
    "credit_lights": "Goleuadau: {source}",
    "credit_clouds": "Cymylau: {source}",
    "credit_lake_depths": "Dyfnder llyn: {source}",
    "credit_directions": "Cyfarwyddiadau {source}",
    "unavailable": "tirwedd ddim ar gael ({err})",
    "streets_unavailable": "teils strydoedd ddim ar gael ({err})",
    "offline": "dim teils",
    "mode_terrain": "tirwedd",
    "mode_street": "strydoedd",
    # The place after a colon, as the other languages set it: it may be a
    # sea with its article (Y Cefnfor Tawel), or RADAR.near's "Lewiston:
    # 28 km i'r DDdw", which straight after "uwchben" read as "over
    # Lewiston"
    "sun_over": "haul yn union uwchben: {place}",
    "search_prompt": "chwilio am leoedd",
    "search_dest_prompt": "chwilio am gyrchfan",
    "search_origin_prompt": "chwilio am fan cychwyn",
    "search_hint": "↑↓ dewis · enter mynd · esc cau",
    "search_none": "dim canlyniadau",
    "search_error": "chwilio ddim ar gael",
    "dir_wait": "yn llwybro…",
    "dir_none": "dim llwybr",
    "dir_unavailable": "cyfarwyddiadau ddim ar gael",
    "profile_car": "gyrru",
    "profile_bike": "beicio",
    "profile_foot": "cerdded",
    "dir_from": "o",
    "dir_to": "i",
    "dir_mode": "dull",
    "steps_hint": "↑↓ cam · esc cau",
    "help_zoom_pointer": "chwyddo wrth y pwyntydd",
    "help_reset": "yn ôl i'r dechrau",
    "help_view": "strydoedd · tirwedd",
    "help_labels": "labeli a llinellau",
    "help_sky": "golau dydd · cymylau",
    "sky_daylight": "golau dydd",
    "sky_clouds": "cymylau",
    "help_spin": "troelli'r glôb",
    "help_directions": "cyfarwyddiadau",
    "help_origin": "gosod man cychwyn",
    "help_profile": "dull teithio",
    "poi_airport": "maes awyr",
    "poi_peak": "copa",
    "poi_station": "gorsaf",
    "poi_hospital": "ysbyty",
    "poi_civic": "dinesig · ysgol",
    "poi_lodging": "llety",
    "poi_notable": "amgueddfa · atyniad",
    "poi_worship": "addoldy",
    "poi_ferry": "fferi · marina",
    "poi_other": "lle",
    "poi_capital": "prifddinas",
    "hov_motorway": "traffordd",
    "hov_ramp": "slipffordd",
    "hov_trunk": "cefnffordd",
    "hov_primary": "prif ffordd",
    "hov_secondary": "ffordd eilaidd",
    "hov_minor": "stryd",
    "hov_service": "ffordd wasanaeth",
    "hov_path": "llwybr",
    "hov_rail": "rheilffordd",
    "hov_transit": "llinell drafnidiaeth",
    "hov_ferry": "fferi",
    "hov_river": "afon",
    "hov_stream": "nant",
    "hov_runway": "rhedfa",
    "hov_taxiway": "llwybr tacsïo",
    "hov_border": "ffin",
    "hov_coast": "arfordir",
    "hov_water": "dŵr",
    "hov_park": "parc",
    "hov_building": "adeilad",
    "hov_urban": "ardal adeiledig",
}


TIDES = {
    "space_to_now": "bylchwr i ddychwelyd i nawr",
    "waves": "Tonnau",
    "swell": "Ymchwydd",
    "water": "Dŵr",
    "tide_model": "Model llanw Open-Meteo",
    "model_point": "Model llanw",
    "station_id": "Gorsaf {id}",
    "loading": "Yn llwytho",
    "no_tides": "Dim rhagolygon llanw ar gyfer {name}.",
    "load_failed": "Nid oedd modd llwytho'r llanw ar gyfer {name}. Rhowch gynnig arall arni.",
    # High water and low water, as a Welsh tide table names them
    "high": "Penllanw",
    "low": "Distyll",
    "no_data": "Dim data llanw",
    "flood_stage": "lefel llifogydd",
    "highest_on": "uchaf {h} {date}",
    "predicted": "rhagfynegiad",
    "measured": "mesuriad",
    "modeled": "model",
    "makeup_headline": "Beth sy'n symud y llanw yma",
    "makeup_twice": "Ddwywaith y dydd",
    "makeup_once": "Unwaith y dydd",
    "makeup_moon": "Y Lleuad",
    "makeup_sun": "Yr Haul",
    "makeup_distance": "Pellter y Lleuad",
    # "Gogwydd y Lleuad" would read as a tilted axis; this says off the
    # equator
    "makeup_moon_tilt": "Y Lleuad oddi ar y cyhydedd",
    "makeup_sun_tilt": "Yr Haul oddi ar y cyhydedd",
    "makeup_key_size": "Mae pob uchder yn hanner yr amrediad o ddistyll i benllanw o'r achos hwnnw.",
    "makeup_key_gain": "Mae × yn ei gymharu â'r un cyfraniad mewn cefnfor delfrydol.",
    "makeup_key_sea": "Mae siâp a dyfnder y môr yn newid pa mor fawr yw yma.",
    "makeup_key_phases": "lleuad newydd, lleuad lawn",
    "makeup_mark_near": "p",
    "makeup_key_near": "Lleuad agosaf",
    "makeup_key_far": "pellaf i'r gogledd, i'r de",
    "makeup_key_equator": "uwchben y cyhydedd",
}


SUNSHINE = {
    "today": "heddiw",
    # The noun stays singular after a number, and two mutates it: "2
    # ddiwrnod"
    "in_day": "ymhen {n} diwrnod",
    "in_days": "ymhen {n} diwrnod",
    "in_days_two": "ymhen {n} ddiwrnod",
    "day_ago": "{n} diwrnod yn ôl",
    "days_ago": "{n} diwrnod yn ôl",
    "days_ago_two": "{n} ddiwrnod yn ôl",
    "sky_night": "nos",
    "sky_astronomical": "cyfnos seryddol",
    "sky_nautical": "cyfnos morwrol",
    "sky_civil": "cyfnos sifil",
    # "Cyfnos" is the evening's; the morning's twilight is the dawn,
    # "gwawr", which is feminine and mutates "morwrol"
    "sky_astronomical_dawn": "gwawr seryddol",
    "sky_nautical_dawn": "gwawr forwrol",
    "sky_civil_dawn": "gwawr sifil",
    "sky_day": "golau dydd",
    "midnight_sun": "haul canol nos",
    "polar_night": "noson begynol",
    "solar_noon": "canol dydd solar",
    "sunrise": "codiad haul",
    "sunset": "machlud haul",
}


HOURS = {"night": "nos", "in_time": "ymhen {dur}", "koku": "1 koku", "fast": "ympryd",
         "midnight": "canol nos", "iftar": "iftar",
         "candles": "canhwyllau", "candle_lighting": "cynnau canhwyllau",
         "koku_half": "{name} ½"}


# The time of day, then the bell's count, as a label names its number
# ("Rhan pump"): "pump y bore" would read as five o'clock.  The animals
# take the mutation of the article, as in ZODIAC: "awr y Ddraig".
EDO_HOURS = {
    "ake_mutsu": "gwawr chwech",
    "ake_mutsu_full": "gwawr chwech, awr y Gwningen",
    "asa_itsutsu": "bore pump",
    "asa_itsutsu_full": "bore pump, awr y Ddraig",
    "asa_yotsu": "bore pedwar",
    "asa_yotsu_full": "bore pedwar, awr y Neidr",
    "hiru_kokonotsu": "canol dydd naw",
    "hiru_kokonotsu_full": "canol dydd naw, awr y Ceffyl",
    "hiru_yatsu": "dydd wyth",
    "hiru_yatsu_full": "dydd wyth, awr yr Afr",
    "yuu_nanatsu": "noswaith saith",
    "yuu_nanatsu_full": "noswaith saith, awr y Mwnci",
    "kure_mutsu": "cyfnos chwech",
    "kure_mutsu_full": "cyfnos chwech, awr y Ceiliog",
    "yoru_itsutsu": "nos pump",
    "yoru_itsutsu_full": "nos pump, awr y Ci",
    "yoru_yotsu": "nos pedwar",
    "yoru_yotsu_full": "nos pedwar, awr y Mochyn",
    "yoru_kokonotsu": "canol nos naw",
    "yoru_kokonotsu_full": "canol nos naw, awr y Llygoden Fawr",
    "yoru_yatsu": "nos wyth",
    "yoru_yatsu_full": "nos wyth, awr yr Ych",
    "akatsuki_nanatsu": "toriad dydd saith",
    "akatsuki_nanatsu_full": "toriad dydd saith, awr y Teigr",
}


MOON = {
    # The Moon is feminine: "wedi'i goleuo"
    "illuminated": "{pct}% wedi'i goleuo",
    "age": "diwrnod {age} o {total}",
    "lunar_age": "oed y lleuad {age}d",
    "up_now": "I fyny nawr",
    "above_horizon": "{alt}° uwchben y gorwel",
    "below_horizon": "O dan y gorwel",
    "moonrise": "Codiad y lleuad",
    "moonset": "Machlud y lleuad",
    "in_days": "ymhen {days}d",
    "begins_at_sunset": "yn dechrau ar fachlud haul",
    "in_time": "ymhen {dur}",
    "year_day": "Diwrnod {n} o {total}",
    "week_of_summer": "wythnos {n} yr haf",
    "week_of_winter": "wythnos {n} y gaeaf",
    # The halves of the month as Welsh country lore names them, the
    # Moon's increase and its weakness
    "light_of_moon": "cynnydd y lleuad",
    "dark_of_moon": "gwendid y lleuad",
    "good_for": "Da ar gyfer {things}",
    "hold_off": "Gwell gohirio {things}",
    "light_good": "hau cnydau uwchben y ddaear, impio, trawsblannu",
    "light_hold": "gwreiddlysiau",
    "dark_good": "gwreiddlysiau, tocio, chwynnu",
    "dark_hold": "hau cnydau uwchben y ddaear",
    "solunar_major": "Solunar: prif gyfnod",
    "solunar_minor": "cyfnod llai",
    "spring_equinox": "Cyhydnos y gwanwyn",
    "summer_solstice": "Heuldro'r haf",
    "autumn_equinox": "Cyhydnos yr hydref",
    "winter_solstice": "Heuldro'r gaeaf",
    "lunar_date": "mis {month} diwrnod {day}",
    "lunar_date_leap": "mis naid {month} diwrnod {day}",
    "lunar_month_start": "m{month}",
    # The halves of the month as light_of_moon and dark_of_moon name them
    "thai_month": "mis {month}",
    "thai_waxing": "{month} · cynnydd {day}",
    "thai_waning": "{month} · gwendid {day}",
    # ZODIAC holds each animal after its article, mutated as the article
    # asks: "Blwyddyn y Ddraig"
    "animal_year": "Blwyddyn {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra heddiw",
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Rosh Chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "Tsieineaidd",
    "japanese": "Japaneaidd",
    "korean": "Coreaidd",
    "vietnamese": "Fietnamaidd",
    "thai": "Thai",
    "hawaiian": "Hawaiaidd",
    "samoan": "Samoaidd",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islamaidd",
    "hebrew": "Hebreaidd",
    "icelandic": "Islandaidd",
    "almanac": "Old Farmer's Almanac",
    "none": "dim",
}


# Welsh has no names of its own for the terms; they are in pinyin, as
# the Chinese is transliterated, and the equinoxes and solstices take the
# names MOON gives them
SOLAR_TERMS = {
    "spring_equinox": "Cyhydnos y gwanwyn",
    "clear_and_bright": "Qingming",
    "grain_rain": "Guyu",
    "start_of_summer": "Lixia",
    "grain_buds": "Xiaoman",
    "grain_in_ear": "Mangzhong",
    "summer_solstice": "Heuldro'r haf",
    "minor_heat": "Xiaoshu",
    "major_heat": "Dashu",
    "start_of_autumn": "Liqiu",
    "end_of_heat": "Chushu",
    "white_dew": "Bailu",
    "autumn_equinox": "Cyhydnos yr hydref",
    "cold_dew": "Hanlu",
    "frosts_descent": "Shuangjiang",
    "start_of_winter": "Lidong",
    "minor_snow": "Xiaoxue",
    "major_snow": "Daxue",
    "winter_solstice": "Heuldro'r gaeaf",
    "minor_cold": "Xiaohan",
    "major_cold": "Dahan",
    "start_of_spring": "Lichun",
    "rain_water": "Yushui",
    "awakening_of_insects": "Jingzhe",
}


# The Welsh Government's guidance on religious festivals (Y Flwyddyn
# Newydd Tsieineaidd) and Bangor University's Confucius Institute (Gŵyl
# Cychod y Ddraig, Gŵyl Canol yr Hydref).  The Korean, Japanese, and
# Vietnamese names stand as they are; the festivals no Welsh source names
# read as in English.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Y Flwyddyn Newydd Tsieineaidd",
    "lantern_festival": "Lantern Festival",
    "dragon_boat": "Gŵyl Cychod y Ddraig",
    "qixi": "Qixi",
    "mid_autumn": "Gŵyl Canol yr Hydref",
    "double_ninth": "Double Ninth",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Hùng Kings' Day",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Gŵyl Canol yr Hydref",
    "kitchen_gods": "Kitchen Gods' Day",
}


# The Welsh Government's guidance has Visakha Puja, Asalha Puja and Loy
# Krathong; the rest keep their Thai names
THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Visakha Puja",
    "asalha": "Asalha Puja",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loy Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Ffynhonnell: {site}",
}


# After the article, which mutates a feminine noun, for animal_year:
# "Blwyddyn y Ddraig", "Blwyddyn y Gwningen".  The names are Welsh
# Wikipedia's (its Chinese New Year entries), but for the goat, which it
# gives as Dafad, the sheep: the Thai year's animal is the goat.
ZODIAC = {
    "rat": "y Llygoden Fawr",
    "ox": "yr Ych",
    "tiger": "y Teigr",
    "rabbit": "y Gwningen",
    "dragon": "y Ddraig",
    "snake": "y Neidr",
    "horse": "y Ceffyl",
    "goat": "yr Afr",
    "monkey": "y Mwnci",
    "rooster": "y Ceiliog",
    "dog": "y Ci",
    "pig": "y Mochyn",
}


# No Welsh source lists these months; the customary transliterations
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


# The Welsh Government's guidance on religious festivals
HIJRI_OBSERVANCES = {
    "new_year": "Blwyddyn Newydd Islamaidd",
    "ashura": "Ashura",
    "mawlid": "Mawlid an-Nabi",
    "ramadan": "Dechrau Ramadan",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Eid al-Fitr",
    "arafah": "Dydd Arafah",
    "eid_adha": "Eid al-Adha",
}


SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Noson Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


# The planets share their names with the days: Mercher, Gwener, Mawrth,
# Iau, Sadwrn
SKY = {
    "sun": "Haul", "moon": "Lleuad",
    "mercury": "Mercher", "venus": "Gwener", "mars": "Mawrth",
    "jupiter": "Iau", "saturn": "Sadwrn", "uranus": "Wranws",
    "neptune": "Neifion",
    "facing": "yn wynebu'r {dir}",
    "field_of_view": "{deg}° o led",
    "overhead": "uwchben",
    "planets_none": "dim planedau i'w gweld",
    "star": "seren",
    "magnitude": "mag {mag}",
    "search_prompt": "enw neu ID catalog",
    "search_none": "dim byd o'r enw hwnnw",
    "rises_at": "Mae {name} yn codi am {time} yn y {dir}",
    "never_rises": "Nid yw {name} byth yn codi o'r fan hon",
    "search_jump": "enter eto i fynd i'r foment honno",
    "tradition": "traddodiad",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "Belarwsaidd",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Tsieineaidd",
    "chinese-modern": "Tsieineaidd cyfoes",
    "hawaiian": "Hawaiaidd",
    "indian": "Fedaidd Indiaidd",
    "japanese": "Gorsafoedd lleuad Japan",
    "mandar": "Mandar",
    "maori": "Māori",
    "mongolian": "Mongolaidd",
    "norse": "Llychlynnaidd",
    "romanian": "Rwmanaidd",
    "ruelle": "Ruelle",
    "sami": "Sami",
    "siberian": "Siberaidd",
    "tongan": "Tongaidd",
    "tukano": "Tukano",
    "snt": "Gorllewinol (Sky & Telescope)",
    "rey": "Gorllewinol (H.A.Rey)",
}


# Welsh Wikipedia's spellings (Calendr Hebreaidd)
HEBREW_MONTHS = {
    "nisan": "Nisan",
    "iyar": "Iyar",
    "sivan": "Sifan",
    "tammuz": "Tamws",
    "av": "Af",
    "elul": "Elwl",
    "tishrei": "Tishrei",
    "cheshvan": "Marcheshfan",
    "kislev": "Cislef",
    "tevet": "Tefet",
    "shevat": "Shfat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# The Welsh Government's guidance on religious festivals, and TermCymru's
# Y Pasg Iddewig
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh Hashanah",
    "yom_kippur": "Yom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simchat Torah",
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simchat Torah",
    "hanukkah": "Hanukkah",
    "tu_bishvat": "Tu BiShvat",
    "purim": "Purim",
    "pesach": "Y Pasg Iddewig",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha B'Av",
}


# The command line.  Help lines are verbnouns, as Welsh software writes
# them ("dangos y neges gymorth hon a gadael"), and instructions the
# -wch imperative, as WEATHER's are.  A slotted code word, path, or name
# follows a colon or a verbnoun, or stands as the subject, where nothing
# mutates it: "Unedau wedi'u gosod: metric", not "wedi'u gosod i
# fetric".  A count is followed by "o" and the plural, which every
# number takes ("12 o ffeiliau"), and one by the singular.
CLI = {
    "or_two": "{first} neu {last}",
    "or_more": "{rest} neu {last}",

    "usage_description": ("linecast {version} — y tywydd, golau'r haul, y lleuad, yr awyr, y "
                          "llanw, radar a mapiau ar gyfer y derfynell"),
    "section_commands": "gorchmynion",
    "section_settings": "gosodiadau (rhedwch ar ei ben ei hun i ddangos, rhowch werth i'w osod)",
    "section_housekeeping": "cynnal a chadw",
    "usage_epilog": ("Am un rhediad, mae dewisiad yn cymryd lle gosodiad: --location \"Caerdydd\" "
                     "neu 41.88,-87.63, --lang fr, --imperial, --24h. Rhedwch unrhyw orchymyn "
                     "gyda --help i weld ei ddewisiadau."),
    "moon_tonight": "{icon} {name}, {percent} wedi'i goleuo",
    "blurb_weather": "Y tywydd nawr, tymheredd y dydd, y rhagolwg a rhybuddion",
    "blurb_sunshine": "Llwybr yr haul, o'r wawr i'r cyfnos, neu'r flwyddyn gyfan",
    "blurb_moon": "Y lleuad fel y mae heno, ei chodiad a'i machlud, a chalendr mis",
    "blurb_sky": "Y sêr, y planedau a'r Llwybr Llaethog uwch eich pen, fel y'u gwelwch",
    "blurb_tides": "Siart llanw o'r orsaf agosaf, neu fodel byd-eang lle nad oes un",
    "blurb_radar": "Radar tywydd dros fap, yr awr ddiwethaf a'r nesaf",
    "blurb_maps": "Mapiau strydoedd, tirwedd gysgodol a llwybrau",
    "blurb_link": "Gwneud weather, moon, … yn orchmynion byr ger linecast",
    "blurb_doctor": "Ble mae'r ffeiliau, gallu'r derfynell, a pha ddarparwyr sy'n ateb",
    "blurb_completion": "Sgript cwblhau ar gyfer bash, zsh, fish neu nushell",
    "blurb_location": "Lleoliad sefydlog, yn lle'r un y mae eich cyfeiriad IP yn ei awgrymu",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: yr uned ar gyfer cyflymder gwynt, beth bynnag yw'r unedau eraill",
    "blurb_clock": "Cloc 12 awr neu 24 awr",
    "blurb_week": "{choices}: lle mae'r wythnos yn dechrau yng ngolwg mis y lleuad",
    "blurb_dewpoint": ("{choices}: y gwlithbwynt yn llinell wan y tu ôl i gromlin y tymheredd "
                       "fesul awr"),
    "blurb_dates": "{choices}, ar gyfer ysgrifennu dyddiadau (solar-hijri yw'r rhagosodiad ym Mherseg)",
    "blurb_digits": ("latin (0-9) neu native, ar gyfer ysgrifennu rhifau (native, ۰-۹, yw'r "
                     "rhagosodiad ym Mherseg)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: y calendr traddodiadol y mae'r lleuad yn ei ddilyn",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong, a dau ar bymtheg arall, neu none: "
                      "pa ddiwylliant y mae'r awyr yn dangos ei gytserau"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili, neu none: yr oriau "
                    "y mae sunshine yn darllen y dydd ynddynt"),

    "argparse_usage": "defnydd: ",
    "argparse_options": "dewisiadau",
    "argparse_positionals": "argiwmentau safleol",
    "argparse_error": "{prog}: gwall: {message}",

    "help_flag": "dangos y neges gymorth hon a gadael",
    "version_flag": "dangos rhif fersiwn y rhaglen a gadael",
    "debug_flag": "dangos gwybodaeth ddiagnostig ar stderr",

    "view_epilog": "Mewn golwg byw, pwyswch ? i weld y rheolyddion; mae Esc yn cau'r cymorth.",
    "group_units_clock_language": "unedau, cloc ac iaith",
    "group_units_language": "unedau ac iaith",
    "group_clock_language": "cloc ac iaith",
    "group_language": "iaith",
    "group_icons_colors": "eiconau a lliwiau",
    "group_output": "allbwn",
    "group_other": "arall",

    "location_help": "lleoliad fel 'lat,lng' neu enw lle",
    "celsius_help": "tymereddau mewn graddau Celsius, beth bynnag yw'r unedau eraill",
    "fahrenheit_help": "tymereddau mewn graddau Fahrenheit, beth bynnag yw'r unedau eraill",
    "kn_knots": "kn (notiau)",
    "wind_units_help": ("{choices}\nCyflymder gwynt yn yr uned hon, beth bynnag yw'r unedau eraill. "
                        "Rhagosodiad: mph gydag unedau imperial; gydag unedau metrig, m/s yn yr "
                        "ieithoedd y mae eu rhagolygon yn ei defnyddio, neu km/h fel arall; mae "
                        "'linecast wind' yn cadw un"),
    "clock_24_help": "cloc 24 awr",
    "clock_12_help": "cloc 12 awr",
    "lang_help": ("{codes}; neu amrywiad rhanbarthol: {variants}\nYr iaith y mae linecast yn ei "
                  "siarad. Rhagosodiad: iaith y derfynell; mae 'linecast language' yn cadw un"),
    "icons_help": ("glyffau Nerd Font, emoji safonol neu Unicode plaen. Rhagosodiad: yr hyn y gall "
                   "y derfynell ei ddangos; mae 'linecast icons' yn cadw un"),
    "classic_colors_help": "palet sefydlog, yn lle un sy'n cyd-fynd â lliwiau'r derfynell",
    "print_help": "argraffu unwaith, yn lle'r golwg byw",
    "width_help": ("lled mewn celloedd neu ganran o'r derfynell, e.e. 80 neu 50% (yn gosod --print "
                   "hefyd)"),
    "height_help": ("uchder mewn celloedd neu ganran o'r derfynell, e.e. 24 neu 50% (yn gosod "
                    "--print hefyd)"),
    "oneline_help": "un llinell, ar gyfer bar statws neu anogwr",
    "prose_help": "argraffu'r rhagolwg mewn rhyddiaith; yn dilyn --oneline o'u cyfuno",
    "json_help": "allbwn JSON darllenadwy gan beiriant (yn gosod --print hefyd)",
    "search_help": "chwilio am leoliad a gadael",

    "zoom_invalid": "disgwylid graddau uwchlaw 0, cafwyd {value}",
    "dimension_invalid": "disgwylid nifer cadarnhaol o gelloedd neu ganran (0 < % <= 100)",
    "wind_units_invalid": "disgwylid {choices}, cafwyd {value}",
    "flags_together": "ni ellir cyfuno {first} â {second}",
    "size_flags_together": ("mae --width a --height yn pennu maint golwg; ni ellir eu defnyddio "
                            "gyda {flags}"),
    "view_flag_refused_today": ("nid oes allbwn {mode} gan {flag} (golwg yw {flag}; mae {mode} yn "
                                "disgrifio heddiw)"),
    "view_flag_refused_now": ("nid oes allbwn {mode} gan {flag} (golwg yw {flag}; mae {mode} yn "
                              "disgrifio'r foment hon)"),

    "weather_metric_help": "unedau metrig: celsius, km/a (m/s yn yr ieithoedd sy'n ei ddefnyddio), mm",
    "weather_imperial_help": "unedau imperial: fahrenheit, mya, modfeddi",
    "weather_temp_range_help": ("graddfa graff y tymheredd: blwyddyn nodweddiadol yma (climate), y "
                                "rhagolwg hwn yn unig (forecast), neu -40 i 50°C (world). "
                                "Rhagosodiad: auto, sef climate pan fo'r ffenestr yn ddigon tal"),
    "weather_no_shading_help": "dim cysgod dydd a nos y tu ôl i'r graff fesul awr",
    "weather_dewpoint_help": "y gwlithbwynt yn llinell wan y tu ôl i gromlin y tymheredd fesul awr",
    "weather_year_help": ("agor ar olwg y flwyddyn: y tymereddau uchaf ac isaf a'r dyodiad o'u "
                          "cymharu â'r deng mlynedd diwethaf (mae v yn cylchdroi rhwng rhagolwg / "
                          "mis / blwyddyn)"),
    "weather_month_help": ("agor ar dymereddau fesul awr y mis hwn (mae'r saethau'n pori'r "
                           "misoedd; mae m yn newid rhwng tymheredd / gwyriad)"),
    "weather_month_departure_help": ("agor ar wyriadau'r mis hwn o'r cyfartaledd deng mlynedd "
                                     "fesul awr"),

    "tides_metric_help": "uchder mewn metrau",
    "tides_imperial_help": "uchder mewn troedfeddi",
    "tides_location_help": ("dod o hyd i'r orsaf agosaf at 'lat,lng' neu enw lle, yn lle eich "
                            "lleoliad chi"),
    "tides_station_help": "ID neu enw'r orsaf (unrhyw ddarparwr)",
    "tides_search_help": "chwilio am orsaf a gadael; heb ymholiad, yr un fath â --nearby",
    "tides_nearby_help": "rhestru'r gorsafoedd llanw agosaf a gadael",
    "tides_month_help": ("agor ar olwg y mis: rhes ar gyfer llanw pob dydd (mae v yn cylchdroi "
                         "drwy'r golygon)"),
    "tides_year_help": ("agor ar olwg y flwyddyn: yr amrediad dyddiol a ragfynegwyd a'r eithafion a "
                        "fesurwyd, lle maent ar gael; mae angen ffynhonnell â rhagfynegiadau drwy'r "
                        "flwyddyn"),
    "tides_makeup_help": ("agor ar yr hyn sy'n symud y llanw: ei achosion drwy'r mis, y flwyddyn a "
                          "chylchred hir y Lleuad; mae angen ffynhonnell â rhagfynegiadau drwy'r "
                          "flwyddyn"),

    "sunshine_no_text_help": "cuddio'r testun ategol, gan gadw'r lleoliad a'r cloc (mae t yn toglo)",
    "sunshine_year_help": ("agor ar olwg y flwyddyn: pob dydd o'r flwyddyn yn golofn o awyr dydd a "
                           "nos (mae v yn newid rhwng y golygon)"),
    "sunshine_dst_help": ("yng ngolwg y flwyddyn, dangos newidiadau'r cloc fel grisiau, pob dydd yn "
                          "ei wrthbwyso UTC ei hun (rhagosodiad: gwrthbwyso heddiw drwy'r "
                          "flwyddyn)"),
    "sunshine_hours_help": ("{choices}\nDarllen y dydd yn ôl oriau traddodiad. Mae'r amseroedd "
                            "gweddi yn ôl confensiwn neu ysgol benodol, fel islamic-mwl, wedi'u "
                            "rhestru yn 'linecast hours --help'. Rhagosodiad: rhai eich iaith chi, "
                            "os oes rhai; mae 'linecast hours' yn cadw un"),

    "moon_no_text_help": "cuddio testun y golwg disg (mae t yn toglo; y calendr heb newid)",
    "moon_month_help": ("agor ar olwg y mis: calendr o weddau'r lleuad yn ystod y mis (mae v yn "
                        "newid rhwng y golygon)"),
    "moon_calendar_help": ("{choices}\nYchwanegu calendr traddodiadol a'i wyliau, neu'r Old "
                           "Farmer's Almanac. Rhagosodiad: calendr eich iaith chi, os oes un; mae "
                           "'linecast calendar' yn cadw un"),
    "moon_week_start_help": ("y dydd y mae wythnos golwg y mis yn dechrau arno. Rhagosodiad: yr un "
                             "a ddefnyddir gan galendrau eich gwlad; mae 'linecast week' yn cadw "
                             "un"),

    "sky_facing_help": ("i ba gyfeiriad i edrych: pwynt cwmpawd (N, NE, E, …) neu gyfeiriant mewn "
                        "graddau (rhagosodiad: y Lleuad os yw i fyny, neu blaned ddisglair, neu'r "
                        "de)"),
    "sky_at_help": ("agor ar wrthrych yn yr awyr wrth ei enw neu ei ID catalog (Vega, Iau, Orion, "
                    "M31), wedi'i chwyddo i'w fframio"),
    "sky_fov_help": ("sawl gradd o awyr ar draws y sgrin, 6 i 236 (rhagosodiad 110; chwyddo'n fyw "
                     "gyda + a -)"),
    "sky_culture_help": ("{choices}\nLlunio cytserau ac enwau sêr traddodiad arall yn lle rhai'r "
                         "IAU; mae c yn camu drwyddynt yn fyw. Rhagosodiad: awyr eich iaith chi, os "
                         "oes un; mae 'linecast culture' yn cadw un"),

    "radar_metric_help": ("unedau metrig: celsius, km/a (m/s yn yr ieithoedd sy'n ei ddefnyddio), "
                          "cilometrau"),
    "radar_imperial_help": "unedau imperial: fahrenheit, mya, milltiroedd",
    "radar_zoom_help": "graddau lledred o'r brig i'r gwaelod (rhagosodiad 6)",
    "radar_theme_help": ("{choices}\nY raddfa liw ar gyfer glaw ac eira; mae t yn dewis un yn fyw. "
                         "Rhagosodiad: terminal, graddfa a wnaed o balet eich terfynell chi"),
    "radar_layer_help": ("{choices}\nBeth mae'r map yn ei ddangos: glaw ac eira o'r radar, neu "
                         "fosaig lloeren fesul awr o'r cymylau; mae S yn newid rhyngddynt yn fyw. "
                         "Rhagosodiad: radar"),
    "radar_layers_help": ("{choices}\nWedi'u hychwanegu ato: y tymheredd fel arlliw a'r gwynt fel "
                          "saethau; mae 1 a 2 yn eu toglo'n fyw. Rhagosodiad: dim un"),
    "radar_source_help": ("librewxr, rainviewer neu iem (NEXRAD, UDA yn unig): un ffynhonnell ar "
                          "gyfer y fframiau, yn lle'r un a ddewiswyd ar gyfer y lle, i gymharu'r "
                          "hyn y mae pob un yn ei ddangos"),

    "maps_metric_help": "unedau metrig: cilometrau a metrau",
    "maps_imperial_help": "unedau imperial: milltiroedd a throedfeddi",
    "maps_no_text_help": "cuddio'r pennyn a'r troedyn (mae t yn toglo; mae f yn rheoli'r labeli)",
    "maps_zoom_help": ("graddau lledred o'r brig i'r gwaelod (rhagosodiad 0.05 yn y golwg "
                       "strydoedd, 4 yn y dirwedd)"),
    "maps_view_help": ("map strydoedd, tirwedd mewn cerfwedd, neu now: glôb y dirwedd gyda golau "
                       "dydd a chymylau, yn troi'n araf heb destun na labeli (mae t, f, bylchwr yn "
                       "toglo). Rhagosodiad: street"),
    "maps_to_help": "llwybr i le neu 'lat,lng' o'r man cychwyn",
    "maps_from_help": "llwybr o le neu 'lat,lng' (rhagosodiad: eich lleoliad chi)",
    "maps_profile_help": "{choices}: sut i deithio'r llwybr (rhagosodiad car)",

    "completion_description": ("Argraffu sgript cwblhau ar gyfer y gragen, sy'n cynnwys pob "
                               "gorchymyn, pob dewisiad a'r enwau byr"),
    "completion_epilog": ("Bash a zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: cadwch y sgript o dan "
                          "~/.config/nushell/completions a'i llwytho o config.nu gyda `use`; mae'n "
                          "cynnwys yr enwau byr y mae `linecast link` wedi'u gwneud erbyn hynny."),
    "completion_shell_help": "bash, zsh, fish neu nu (nushell)",
    "completion_unknown_shell": "linecast completion: cragen anhysbys '{shell}'",
    "completion_shells": "Disgwylid un o: {shells}",

    "link_description": "Gwneud (neu dynnu) y gorchmynion byr fel dolenni i linecast",
    "link_dir_help": "ble i roi'r dolenni (rhagosodiad: wrth ymyl linecast)",
    "link_remove_help": "tynnu'r dolenni a wnaeth y gorchymyn hwn",
    # "Yn" would nasalise a path that began with a letter (C:\); the
    # directory follows its noun instead
    "link_in": "yn y cyfeiriadur {directory}:",
    "link_linked": "{name}: wedi'i gysylltu â linecast",
    "link_copied": "{name}: wedi'i gopïo o linecast",
    "link_kept": "eisoes wedi'u cysylltu: {names}",
    "link_refused": ("{name}: mae rhywbeth arall wedi'i osod yma, wedi'i adael fel y mae "
                     "(defnyddiwch alias {name}='linecast {name}' yn lle hynny)"),
    "link_not_on_path": "Nid yw {directory} ar eich PATH.",
    "link_removed": "wedi'u tynnu: {names}",
    "link_none_removed": "dim byd i'w dynnu",
    "link_not_ours": "{name}: nid yw'n ddolen i linecast, wedi'i adael fel y mae",
    "link_no_binary": ("Mae angen y rhaglen linecast wedi'i gosod ar linecast link; rhedwch y "
                       "gorchymyn fel `linecast link`, nid drwy python -m."),
    "link_not_a_directory": "Nid yw {directory} yn gyfeiriadur.",
    "link_cannot_write": ("Methu ysgrifennu yn y cyfeiriadur {directory}: {reason}. Mae --dir yn "
                          "rhoi'r dolenni yn eich cyfeiriadur eich hun ar eich PATH, fel "
                          "~/.local/bin."),

    "unknown_command": "linecast: gorchymyn anhysbys '{command}'",
    "did_you_mean": "Oeddech chi'n golygu '{command}'?",
    "run_help": "Rhedwch 'linecast --help' i weld sut i'w ddefnyddio.",
    "place_not_found": "Dim lleoliadau yn cyfateb i \"{query}\".",
    "place_off_planet": ("Nid yw \"{query}\" ar y blaned: mae lledred yn rhedeg o -90 i 90, a "
                         "hydred o -180 i 180."),
    "search_failed": "Methodd y chwilio: {error}",
    "location_unknown": "Nid oedd modd canfod y lleoliad.",
    "weather_unavailable": "Nid oedd modd nôl data'r tywydd.",
    "search_usage_flag": "Defnydd: {prog} --location LAT,LNG",
    "search_usage_or": "    neu: linecast location set LAT,LNG",
    "search_usage": "Defnydd: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: proffil annilys '{profile}' — y dewisiadau: {choices}",
    "maps_geocoder_unreachable": "maps: methu cyrraedd gwasanaeth geogodio ar gyfer {flag}",
    "radar_unknown_theme": "Thema radar anhysbys \"{theme}\". Themâu: {themes}.",
    "radar_unknown_layers": "Haen radar anhysbys yn \"{layers}\". Haenau: temp, wind.",
    "radar_unknown_layer": "Haen radar anhysbys. Haenau: radar, satellite.",
    "radar_unknown_source": "Ffynhonnell radar anhysbys. Ffynonellau: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "nid yw'n gyfeiriad: {text}",
    "sky_not_found": "dim byd yn yr awyr o'r enw {name}",
    "sky_not_found_near": "dim byd yn yr awyr o'r enw {name}; oeddech chi'n golygu {near}?",
    "tides_no_station_matching": ("Dim gorsafoedd yn cyfateb i \"{query}\". Rhowch gynnig ar "
                                  "`linecast tides --nearby` i restru'r gorsafoedd agosaf."),
    "tides_location_unknown": "Nid oedd modd canfod y lleoliad i chwilio am orsaf lanw.",
    # Milltir fôr, the nautical mile
    "tides_no_station": ("Dim gorsaf lanw o fewn 100 milltir fôr, ac nid yw'r model llanw "
                         "byd-eang yn cyrraedd yma (yn y mewndir?)."),
    "tides_no_station_try": ("Rhowch gynnig ar `linecast tides --nearby` i restru'r gorsafoedd "
                             "agosaf, neu `linecast tides --station <id neu enw>`."),
    "tides_tidecheck_hint": ("I gael mwy o orsafoedd, gosodwch LINECAST_TIDECHECK_KEY (am ddim yn "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("Nid yw {flag} ar gael ar gyfer {station}: nid oes gan y ffynhonnell "
                               "hon ragfynegiadau drwy'r flwyddyn; rhowch gynnig ar --month"),
    "tides_nearest": "Gorsafoedd llanw agosaf:",
    "tides_more_stations": "... a {n} arall",
    "tides_station_hint": "Defnyddiwch `linecast tides --station <id neu enw>` i weld un.",
    "unit_km": "km",
    "unit_mi": "mi",
    # The noun after the limit is singular, as after any number: "50 cais"
    "tidecheck_used": "TideCheck: {used} o'r {limit} cais am ddim wedi'u defnyddio heddiw (UTC)",
    "tidecheck_spent": ("TideCheck: pob un o'r {limit} cais am ddim wedi'u defnyddio heddiw (UTC); "
                        "canlyniadau o'r storfa yn unig nes iddo ailosod"),
    "tidecheck_sent": "TideCheck: {used} o geisiadau wedi'u hanfon heddiw (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} cais wedi'i anfon heddiw (UTC)",

    "doctor_description": ("Dangos lle mae linecast yn cadw ei ffeiliau, beth mae'n ei weld o'r "
                           "derfynell, a pha ddarparwyr sy'n ateb"),
    "doctor_offline_help": "hepgor y profion ar y darparwyr",
    "doctor_json_help": "yr un adroddiad fel un gwrthrych JSON, ar gyfer adroddiadau nam",

    "setting_fixed": "sefydlog",
    "setting_overridden": "Mae {source} yn diystyru'r gosodiad a gadwyd ({saved}).",
    "setting_run_to_fix": "I'w osod yn sefydlog, rhedwch {commands}.",
    "setting_run_to_fix_one": "I osod un yn sefydlog, rhedwch {commands}.",
    "setting_run_auto_default": "Rhedwch '{command}' i ddychwelyd i'r rhagosodiad.",
    "setting_run_auto_again": "Rhedwch '{command}' i ddilyn yr iaith eto.",
    "setting_run_auto_instead": "Rhedwch '{command}' i ddilyn yr iaith yn lle hynny.",
    "setting_help_show": "dangos y gosodiad presennol ar gyfer {name} (rhagosodiad)",
    "setting_help_auto_language": "clirio'r gosodiad a gadwyd a dilyn yr iaith",
    "config_unsaved": "Nid oedd modd cadw'r gosodiadau ({path}): {reason}",
    "config_unreadable": ("nid oedd modd darllen y ffeil ({error}); trwsiwch neu ddilëwch hi, yna "
                          "rhowch gynnig arall arni"),
    "config_not_object": ("nid yw'r ffeil yn cynnwys gwrthrych JSON; trwsiwch neu ddilëwch hi, yna "
                          "rhowch gynnig arall arni"),

    "location_description": "Dangos neu osod lleoliad sefydlog sy'n diystyru geoleoliad IP",
    "location_help_set": "cadw lleoliad sefydlog",
    "location_help_place": "enw lle neu 'lat,lng'",
    "location_help_auto": "clirio'r lleoliad sefydlog a defnyddio geoleoliad IP",
    "location_help_search": "rhestru lleoedd sy'n cyfateb i ymholiad",
    "location_help_query": "rhan o enw lle",
    "location_auto_tag": "auto (geoleoliad IP)",
    "location_run_auto": "Rhedwch 'linecast location auto' i ddychwelyd i'r geoleoliad IP.",
    "location_set": "Lleoliad wedi'i osod: {label} ({latlng})",
    "location_auto": "Lleoliad wedi'i osod: auto (geoleoliad IP)",

    "language_description": "Dangos neu osod yr iaith y mae linecast yn ei siarad",
    "language_help_action": ("dangos yr iaith bresennol (rhagosodiad), cadw cod iaith, neu auto i "
                             "ddilyn iaith y derfynell"),
    "language_epilog": ("Ieithoedd: {codes}; yr amrywiadau rhanbarthol {variants}. Mae enw locale "
                        "yn gweithio hefyd (zh-TW yw zh-Hant, pt_BR yw pt), a chedwir cod dwy "
                        "lythyren arall ar gyfer y darparwyr sy'n cyhoeddi yn yr iaith "
                        "honno (rhybuddion India, er enghraifft) tra bo'r gweddill yn Saesneg."),
    "language_invalid": "Nid yw '{value}' yn god iaith; dewiswch o blith {codes}",
    "language_unspoken": "nid yw'n un o ieithoedd linecast, felly Saesneg ac eithrio lle mae gan ddarparwr hi",
    "language_default": "rhagosodiad",
    "language_pick": "Rhedwch 'linecast language <code>' i ddewis un o'r rhain:",
    "language_variants": "neu amrywiad rhanbarthol:",
    "language_run_auto": "Rhedwch 'linecast language auto' i ddilyn iaith y derfynell.",
    "language_set": "Iaith wedi'i gosod: {code} ({name})",
    "language_auto_locale": "Iaith wedi'i gosod: auto ({code} {name}, o {source})",
    "language_auto_english": "Iaith wedi'i gosod: auto (Saesneg)",

    "units_description": "Dangos neu osod yr unedau mesur dewisol",
    "units_help_metric": "celsius, km/a (m/s mewn rhai ieithoedd), mm, a metrau ym mhobman",
    "units_help_imperial": "fahrenheit, mya, modfeddi, a throedfeddi ym mhobman",
    "units_help_auto": "clirio'r unedau a gadwyd a defnyddio rhai eich gwlad",
    "units_auto_unknown": "auto: gwlad anhysbys, felly metrig",
    "units_set_metric": "Unedau wedi'u gosod: metrig (celsius, km/a neu m/s, mm, metrau)",
    "units_set_imperial": "Unedau wedi'u gosod: imperial (fahrenheit, mya, modfeddi, troedfeddi)",
    "units_auto": "Unedau wedi'u gosod: auto (metrig; imperial yn UDA)",

    "wind_description": "Dangos neu osod yr uned ar gyfer cyflymder gwynt yn weather a radar",
    "wind_help_kmh": "cilometrau yr awr, beth bynnag yw'r unedau eraill",
    "wind_help_ms": "metrau yr eiliad, beth bynnag yw'r unedau eraill",
    "wind_help_mph": "milltiroedd yr awr, beth bynnag yw'r unedau eraill",
    "wind_help_kn": "notiau, beth bynnag yw'r unedau eraill",
    "wind_help_auto": "clirio'r uned gwynt a gadwyd a dilyn yr unedau a'r iaith",
    "wind_auto_tag": "auto: unedau {units}, {code}",
    "wind_set": "Cyflymder gwynt wedi'i osod: {unit}",
    "wind_auto": "Cyflymder gwynt wedi'i osod: auto (yn dilyn yr unedau a'r iaith)",

    "clock_description": "Dangos neu osod arddull ddewisol y cloc (12 awr neu 24 awr)",
    "clock_help_12": "cloc 12 awr ym mhobman",
    "clock_help_24": "cloc 24 awr ym mhobman",
    "clock_help_auto": "clirio'r cloc a gadwyd a defnyddio un eich gwlad",
    "clock_value": "{n} awr",
    "clock_auto_unknown": "auto: gwlad anhysbys, felly 24 awr",
    "clock_set": "Cloc wedi'i osod: {n} awr",
    "clock_auto": "Cloc wedi'i osod: auto (yn dilyn y wlad)",

    "week_description": ("Dangos neu osod y dydd y mae'r wythnos yn dechrau arno yng ngolwg mis y "
                         "lleuad"),
    "week_help_monday": "dechrau'r wythnos ar ddydd Llun ym mhobman",
    "week_help_sunday": "dechrau'r wythnos ar ddydd Sul ym mhobman",
    "week_help_saturday": "dechrau'r wythnos ar ddydd Sadwrn ym mhobman",
    "week_help_auto": "clirio'r wythnos a gadwyd a defnyddio un eich gwlad",
    "week_auto_unknown": "auto: gwlad anhysbys, felly monday",
    "week_set": "Wythnos wedi'i gosod i ddechrau ar: {week}",
    "week_auto": "Wythnos wedi'i gosod: auto (yn dilyn y wlad)",

    "dewpoint_description": "Dangos neu osod a oes llinell gwlithbwynt ar y graff fesul awr",
    "dewpoint_help_off": "dim llinell gwlithbwynt ar y graff fesul awr",
    "dewpoint_help_on": "y gwlithbwynt yn llinell wan y tu ôl i gromlin y tymheredd fesul awr",
    "dewpoint_help_auto": "clirio'r gosodiad a gadwyd (off yw'r rhagosodiad)",
    "dewpoint_set": "Llinell gwlithbwynt wedi'i gosod: {value}",
    "dewpoint_auto": "Llinell gwlithbwynt wedi'i gosod: auto (off yw'r rhagosodiad)",

    "dates_description": "Dangos neu osod y calendr ar gyfer ysgrifennu dyddiadau",
    "dates_help_gregorian": "dyddiadau Gregoraidd ym mhob iaith",
    "dates_help_solar_hijri": "dyddiadau'r calendr Hijri solar, calendr sifil Iran, ym mhob iaith",
    "dates_auto_tag": "auto: solar-hijri gyda --lang fa, gregorian fel arall",
    "dates_set": "Calendr dyddiadau wedi'i osod ym mhob iaith: {choice}",
    "dates_auto": "Dyddiadau wedi'u gosod: auto (solar-hijri gyda --lang fa, gregorian fel arall)",

    "digits_description": "Dangos neu osod y digidau ar gyfer ysgrifennu rhifau",
    "digits_help_latin": "0-9 ym mhob iaith",
    "digits_help_native": ("digidau'r iaith ei hun (۰-۹ Perseg ym Mherseg); nid yw ieithoedd heb "
                           "rai eu hunain yn newid"),
    "digits_auto_tag": "auto: digidau'r iaith ei hun lle mae ganddi rai, 0-9 fel arall",
    "digits_set_latin": "Digidau wedi'u gosod: 0-9 ym mhob iaith",
    "digits_set_native": "Digidau wedi'u gosod: rhai pob iaith ei hun, lle mae ganddi rai",
    "digits_auto": "Digidau wedi'u gosod: auto (digidau'r iaith ei hun lle mae ganddi rai, 0-9 fel arall)",

    "icons_description": "Dangos neu osod eich hoff set eiconau",
    "icons_help_nerd": "glyffau Nerd Font ym mhobman (rhaid i'ch ffont fod yn Nerd Font)",
    "icons_help_emoji": "emoji safonol ym mhobman",
    "icons_help_plain": "Unicode plaen ym mhobman",
    "icons_help_auto": "clirio'r eiconau a gadwyd a'u canfod o'r derfynell",
    "icons_detected": ("Wedi'u canfod o'r derfynell; mae allbwn drwy bibell bob amser yn defnyddio "
                       "plain."),
    "icons_set_nerd": "Eiconau wedi'u gosod: nerd (glyffau Nerd Font)",
    "icons_set_emoji": "Eiconau wedi'u gosod: emoji (emoji safonol)",
    "icons_set_plain": "Eiconau wedi'u gosod: plain (Unicode plaen)",
    "icons_auto": "Eiconau wedi'u gosod: auto (wedi'u canfod o'r derfynell)",

    # The places follow "uwchben", which leaves them as they are; after
    # "dros" Pago Pago would mutate
    "calendar_description": "Dangos neu osod y calendr traddodiadol y mae'r lleuad yn ei ddilyn",
    "calendar_help_chinese": "农历 — misoedd o'r lleuad newydd ar UTC+8",
    "calendar_help_japanese": "旧暦 — yr un rheolau ar UTC+9",
    "calendar_help_korean": "음력 — yr un rheolau ar UTC+9",
    "calendar_help_vietnamese": "âm lịch — yr un rheolau ar UTC+7",
    "calendar_help_thai": "จันทรคติไทย — rhifyddeg Suriyayart, gyda วันพระ a gwyliau",
    "calendar_help_hawaiian": ("Kaulana Mahina — nosweithiau wedi'u cyfrif o'r cilgant gweladwy "
                               "cyntaf uwchben Hawaiʻi"),
    "calendar_help_samoan": ("American Samoa — nosweithiau wedi'u cyfrif o'r cilgant gweladwy "
                             "cyntaf uwchben Pago Pago"),
    "calendar_help_chamorro": ("Guam — nosweithiau wedi'u cyfrif o'r cilgant gweladwy cyntaf "
                               "uwchben Hagåtña"),
    "calendar_help_refaluwasch": "CNMI — yr un nosweithiau, gydag enwau CHamoru a Refaluwasch gyda'i gilydd",
    "calendar_help_islamic": ("Umm al-Qura — y dyddiad Hijri yn ôl rheol sifil Sawdi Arabia, gyda "
                              "Ramadan, Eid al-Fitr, Eid al-Adha a'r dyddiau gŵyl eraill"),
    "calendar_help_hebrew": ("Y calendr Hebreaidd — y dyddiad yn ôl y calendr sefydlog, gyda Rosh "
                             "Hashanah, y Pasg Iddewig a'r gwyliau eraill"),
    "calendar_help_icelandic": ("Misseristal — wythnosau haf a gaeaf yr hen galendr Islandaidd, ei "
                                "fisoedd o Harpa i Einmánuður, a'i ddyddiau a'i leuadau a enwir"),
    "calendar_help_almanac": "Old Farmer's Almanac — garddio yn ôl y lleuad a chyfnodau solunar",
    "calendar_help_none": "dim llinellau calendr, beth bynnag fo'r iaith",
    "calendar_help_auto": "clirio'r calendr a gadwyd a dilyn yr iaith",
    "calendar_natural": ("chinese gyda --lang zh, japanese gyda ja, korean gyda ko, vietnamese gyda "
                         "vi, thai gyda th, islamic gyda fa, ar neu ur, hebrew gyda he, icelandic gyda "
                         "is; none fel arall"),
    "calendar_set_none": "Calendr wedi'i ddiffodd; mae panel y lleuad yn cadw'r llinellau gwedd yn unig",
    # The night names stand between dashes, not after "i", which would
    # mutate them
    "calendar_set_lunisolar": ("Calendr wedi'i osod: {choice} — mae'r lleuad yn dangos ei dyddiad "
                               "lleuadol, y term solar a'r ŵyl nesaf ym mhob iaith"),
    "calendar_set_hawaiian": ("Calendr wedi'i osod: {choice} — mae'r lleuad yn enwi pob noson ym "
                              "mhob iaith, gyda'r pō mahina, yr anahulu a'r cyngor"),
    "calendar_set_samoan": ("Calendr wedi'i osod: {choice} — mae'r lleuad yn enwi pob noson yn ôl "
                            "calendr lleuad American Samoa (Masina Fou–Masina Maunā) ym mhob "
                            "iaith"),
    "calendar_set_chamorro": ("Calendr wedi'i osod: {choice} — mae'r lleuad yn enwi pob noson yn ôl "
                              "calendr lleuad Guam (Sinahen Håcha–Sinahi) ym mhob iaith"),
    "calendar_set_refaluwasch": ("Calendr wedi'i osod: {choice} — mae'r lleuad yn enwi pob noson yn "
                                 "ôl calendr lleuad CNMI, yr enw CHamoru gyda'r enw Refaluwasch "
                                 "wrth ei ochr, ym mhob iaith"),
    "calendar_set_islamic": ("Calendr wedi'i osod: {choice} — mae'r lleuad yn dangos y dyddiad Hijri "
                             "yn ôl calendr Umm al-Qura, y mis nesaf a'r ŵyl nesaf ym mhob iaith"),
    "calendar_set_hebrew": ("Calendr wedi'i osod: {choice} — mae'r lleuad yn dangos y dyddiad "
                            "Hebreaidd, y mis nesaf a'r ŵyl nesaf ym mhob iaith"),
    "calendar_set_icelandic": ("Calendr wedi'i osod: {choice} — mae'r lleuad yn dangos wythnos yr haf "
                               "neu'r gaeaf, y mis, a'r dyddiau a'r lleuadau a enwir yn yr hen "
                               "galendr Islandaidd, ym mhob iaith"),
    "calendar_set_thai": ("Calendr wedi'i osod: {choice} — mae'r lleuad yn dangos ei dyddiad "
                          "lleuadol, y วันพระ nesaf a'r ŵyl nesaf ym mhob iaith"),
    "calendar_set_almanac": ("Calendr wedi'i osod: {choice} — mae'r lleuad yn dangos rheol yr Old "
                             "Farmer's Almanac ar gyfer garddio a chyfnodau solunar y dydd ym mhob "
                             "iaith"),
    "calendar_auto": ("Calendr wedi'i osod: auto (chinese gyda --lang zh, japanese gyda ja, korean "
                      "gyda ko, vietnamese gyda vi, thai gyda th, islamic gyda fa, ar neu ur, hebrew "
                      "gyda he, icelandic gyda is; none fel arall)"),

    # Alot and tzeit take the article, "o'r alot i'r tzeit": after a bare
    # "i" or "a" tzeit would mutate
    "hours_description": "Dangos neu osod y system oriau y mae sunshine yn darllen y dydd ynddi",
    "hours_help_halachic": ("y zmanim yn ôl y Gr\"a: o godiad haul i fachlud haul yn ddeuddeg, gyda "
                            "nodau'r dydd"),
    "hours_help_halachic_mga": ("y zmanim yn ôl y Magen Avraham: o'r alot i'r tzeit, 72 munud cyn "
                                "codiad haul ac ar ôl machlud haul"),
    "hours_help_roman": "deuddeg o horae yn y dydd, pedwar o vigiliae yn y nos",
    "hours_help_japanese": "不定時法 — chwe koku o ddydd a chwe koku o nos, yn ôl clychau Edo",
    "hours_help_islamic": ("yr amseroedd gweddi, Fajr i Isha, yn ôl confensiwn y wlad, a'r ympryd "
                           "yn Ramadan"),
    "hours_help_islamic_hanafi": "yr un peth, gydag Asr Hanafi",
    "hours_help_islamic_shafii": "yr un peth, gydag Asr Shafi'i",
    "hours_help_method": "confensiwn: {name}",
    "hours_help_swahili": "amser Swahili: saa 1 asubuhi am saith y bore, saa 1 usiku am saith yr hwyr",
    "hours_help_none": "dim oriau, beth bynnag fo'r iaith",
    "hours_help_auto": "clirio'r oriau a gadwyd a dilyn yr iaith",
    "hours_natural": "swahili gyda --lang sw, none fel arall",
    "hours_run_to_choose": "I ddarllen y dydd yn un ohonynt, rhedwch {commands}.",
    "hours_run_auto": "Rhedwch '{command}' i glirio'r gosodiad.",
    "hours_set_none": "Oriau wedi'u diffodd; mae sunshine yn cadw'r cloc sifil",
    "hours_set_halachic": ("Oriau wedi'u gosod: {choice} — mae sunshine yn darllen y dydd yn y "
                           "zmanim yn ôl y Gr\"a: deuddeg awr o godiad haul i fachlud haul, a "
                           "nodau'r dydd o'r alot i'r tzeit"),
    "hours_set_halachic_mga": ("Oriau wedi'u gosod: {choice} — mae sunshine yn darllen y dydd yn y "
                               "zmanim yn ôl y Magen Avraham: deuddeg awr o'r alot i'r tzeit, 72 "
                               "munud cyn codiad haul ac ar ôl machlud haul"),
    "hours_set_roman": ("Oriau wedi'u gosod: {choice} — mae sunshine yn darllen y dydd yn ôl "
                        "deuddeg o horae'r dydd a phedwar o vigiliae'r nos"),
    "hours_set_japanese": ("Oriau wedi'u gosod: {choice} — mae sunshine yn darllen y dydd yn ôl chwe "
                           "koku y dydd a'r nos, 明六つ i 暮六つ, fel y'u trawyd gan glychau Edo"),
    "hours_set_islamic": ("Oriau wedi'u gosod: {choice} — mae sunshine yn darllen y dydd yn ôl yr "
                          "amseroedd gweddi, Fajr i Isha, yn ôl confensiwn y wlad, a'r ympryd yn "
                          "Ramadan"),
    "hours_set_swahili": ("Oriau wedi'u gosod: {choice} — mae sunshine yn darllen y dydd yn amser "
                          "Swahili: deuddeg awr o chwech y bore a deuddeg o chwech yr hwyr, saa 1 "
                          "asubuhi am saith"),
    "hours_set_islamic_hanafi": ("Oriau wedi'u gosod: {choice} — mae sunshine yn darllen y dydd yn "
                                 "ôl yr amseroedd gweddi, gydag Asr diweddarach ysgol Hanafi"),
    "hours_set_islamic_shafii": ("Oriau wedi'u gosod: {choice} — mae sunshine yn darllen y dydd yn "
                                 "ôl yr amseroedd gweddi, gydag Asr ysgol Shafi'i, beth bynnag fo'r "
                                 "wlad"),
    "hours_set_method": ("Oriau wedi'u gosod: {choice} — mae sunshine yn darllen y dydd yn ôl "
                         "amseroedd gweddi confensiwn penodol, beth bynnag fo'r wlad: {name}"),
    "hours_auto": "Oriau wedi'u gosod: auto (swahili gyda --lang sw, none fel arall)",

    "culture_description": ("Dangos neu osod diwylliant yr awyr ar gyfer y gorchymyn sky: pa "
                            "gytserau ac enwau sêr y mae'n eu defnyddio"),
    "culture_help_none": "awyr yr IAU, beth bynnag fo'r iaith",
    "culture_help_auto": "clirio'r diwylliant a gadwyd a dilyn yr iaith",
    "culture_natural": "chinese gyda --lang zh; awyr yr IAU fel arall",
    "culture_run_to_fix": ("Rhedwch 'linecast culture NAME' i osod un; mae 'linecast culture "
                           "--help' yn eu rhestru."),
    "culture_set_none": "Diwylliant wedi'i ddiffodd; mae'r awyr yn cadw cytserau ac enwau'r IAU",
    "culture_set": ("Diwylliant wedi'i osod: {choice} — mae'r awyr yn dangos cytserau ac enwau sêr "
                    "y traddodiad hwn ym mhob iaith: {title}"),
    "culture_auto": "Diwylliant wedi'i osod: auto (chinese gyda --lang zh; awyr yr IAU fel arall)",
}


DOCTOR = {
    "paths": "llwybrau",
    "terminal": "terfynell",
    "preferences": "dewisiadau",
    "environment": "amgylchedd",
    "providers": "darparwyr",
    "version": "fersiwn",
    "platform": "platfform",
    "install": "gosodiad",
    "settings": "gosodiadau",
    "cache": "storfa",
    "map_tiles": "teils map",
    "color": "lliw",
    "size": "maint",
    "icons": "eiconau",
    "glyph_check": "prawf glyffau",
    "glyph_width": "lled glyffau",
    "theme": "thema",
    "right_to_left": "de i'r chwith",
    "script_check": "prawf sgript",
    "units": "unedau",
    "wind": "gwynt",
    "clock": "cloc",
    "dewpoint": "gwlithbwynt",
    "week": "wythnos",
    "dates": "dyddiadau",
    "digits": "digidau",
    "location": "lleoliad",
    "language": "iaith",
    "calendar": "calendr",
    "culture": "diwylliant",
    "hours": "oriau",
    "install_temporary": "dros dro (get.sh); `pip install linecast` i'w gadw",
    "settings_exists": "yn bodoli; {keys}",
    "settings_ignored": "{name} (anwybyddwyd)",
    "settings_no_keys": "dim allweddi",
    "not_created": "ddim yn bodoli eto",
    "cache_exists": "yn bodoli; {count} o ffeiliau, {size}",
    "cache_exists_one": "yn bodoli; {count} ffeil, {size}",
    "more_than": "dros {count}",
    "cache_writable": "ysgrifenadwy",
    "cache_not_writable": "NID yw'n ysgrifenadwy ({reason})",
    "map_tiles_size": "{size} o hynny (uchafswm {cap}, wedi'i docio pan fydd maps yn cychwyn)",
    "cache_legacy": ("yr hen leoliad; mae ~/Library/Caches/linecast yn cymryd drosodd pan fydd hwn "
                     "wedi'i dynnu"),
    "size_unknown": "anhysbys (nid terfynell)",
    "unset": "heb ei osod",
    # Agrees with the row's "lleoliad" (masculine), as heb ei osod
    "set": "wedi'i osod",
    "not_tty": "nid tty yw stdout",
    "theme_classic": "palet sefydlog (--classic-colors)",
    "theme_probed": "palet y derfynell (wedi'i holi)",
    "theme_not_tty": "palet sefydlog (heb holi: nid tty yw stdout)",
    "theme_no_answer": "palet sefydlog (ni atebodd y derfynell)",
    "theme_tmux": "o fewn {name}; mae angen tmux 3.6 neu ddiweddarach i anfon palet y derfynell ymlaen",
    "icons_nerd": "nerd font (mae'r derfynell hon yn cynnwys y glyffau)",
    "icons_emoji": ("emoji (terfynell ryngweithiol; rhedwch 'linecast icons nerd' os yw eich ffont "
                    "yn Nerd Font)"),
    "icons_plain_not_tty": "plain (nid tty yw stdout)",
    "icons_plain_console": ("plain (nid yw'n hysbys bod y consol hwn yn dangos emoji; mae 'linecast "
                            "icons' yn dewis set)"),
    "glyphs_measured": "atebion y derfynell hon ei hun",
    "glyphs_assumed": "tybiedig; ni atebodd y derfynell",
    "bidi_off": "heb ei drefnu (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("y derfynell (LINECAST_BIDI=terminal) sy'n trefnu pob darn ac yn uno'r "
                          "llythrennau, tra bo linecast yn gosod y cynllun"),
    "bidi_terminal_known": ("{terminal} sy'n trefnu pob darn ac yn uno'r llythrennau, tra bo "
                            "linecast yn gosod y cynllun"),
    "bidi_misplaces": ("mae {terminal} yn dangos yr hyn sy'n dilyn testun de-i-chwith yn rhy bell i'r "
                       "dde, ac ni all linecast gywiro hynny: ar gyfer Perseg, Arabeg neu Hebraeg, "
                       "defnyddiwch derfynell arall"),
    "bidi_reads_backwards": ("os yw Perseg, Arabeg neu Hebraeg yn darllen tuag yn ôl, mae rendro bidi "
                             "y derfynell ei hun wedi'i ddiffodd: gosodwch LINECAST_BIDI=linecast"),
    "bidi_linecast": ("mae linecast yn trefnu ac yn uno'r llythrennau, ac yn gofyn i'r derfynell eu "
                      "dangos fel y'u hanfonwyd"),
    "bidi_tmux": ("o fewn tmux, dim ond gyda 'set -g allow-passthrough on' y mae'r cais yn cyrraedd "
                  "y derfynell allanol"),
    "tides_units": "llanw {units} ({source})",
    "location_auto": "auto (geoleoliad IP)",
    "nothing_set": "dim wedi'i osod",
    "providers_skipped": "wedi'u hepgor (--offline)",
}
