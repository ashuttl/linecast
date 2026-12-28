"""Latvian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

The weather's words are those of the Latvian Environment, Geology and
Meteorology Centre (LVĢMC), as its forecasts write them; the terms its
forecasts do not settle come from the State Language Centre's and the
Academy of Sciences' term lists (termini.gov.lv) and from Tēzaurs.lv.
The sky's terms are Ilgonis Vilks's "Astronomijas termini" on
termini.gov.lv.  The interface speaks to its reader with the polite
plural, and an option's help is in the infinitive, as Latvian
command-line tools write them.
"""


LANGUAGE_NAME = "Latviešu"


SETTINGS = {
    "decimal": ",",
    # The percent sign set off by a space: "40 %"
    "percent": "{n} %",
    # One for 1, 21, 31 … but not 11, the plural for the rest, as
    # Icelandic draws the line.  CLDR also names a zero form (0, 10–20,
    # 30 …), but a noun after those numbers is the same plural as after
    # 2–9 ("10 dienas", "pēc 20 dienām"), so it needs no rule of its own.
    "plural": "icelandic",
    # LVĢMC gives the wind in metres per second
    "metric_wind": "m/s",
}


# CLDR's short weekday names
DAY_NAMES = ["Pr", "Ot", "Tr", "Ce", "Pk", "Se", "Sv"]


FULL_DAY_NAMES = ["pirmdiena", "otrdiena", "trešdiena", "ceturtdiena", "piektdiena",
                  "sestdiena", "svētdiena"]


# The abbreviations Latvian writes; March and May are not abbreviated
MONTHS = ["janv.", "febr.", "marts", "apr.", "maijs", "jūn.",
          "jūl.", "aug.", "sept.", "okt.", "nov.", "dec."]
FULL_MONTHS = ["janvāris", "februāris", "marts", "aprīlis", "maijs", "jūnijs",
               "jūlijs", "augusts", "septembris", "oktobris", "novembris", "decembris"]


# As lv.wikipedia's "Irānas kalendārs" lists them, in lower case as
# Latvian writes a month; farvardins as the same page's table spells it.
# A date names the month in the nominative, "1. mehrs 1405", as it
# names a Gregorian one.
SOLAR_HIJRI_MONTHS = {
    "farvardin": "farvardins",
    "ordibehesht": "ordibehešts",
    "khordad": "hordāds",
    "tir": "tīrs",
    "mordad": "mordāds",
    "shahrivar": "šahrīvars",
    "mehr": "mehrs",
    "aban": "ābans",
    "azar": "āzars",
    "dey": "dejs",
    "bahman": "bahmans",
    "esfand": "esfands",
}


# "29. nov.", as Latvian dates the day with its full stop
MONTH_DAY = "{day}. {month}"


# Ilgonis Vilks's terms, with the Moon capitalised as the body
MOON_PHASES = ["Jaunmēness", "Augošs Mēness sirpis", "Pirmais ceturksnis",
               "Augošs nepilns Mēness", "Pilnmēness", "Dilstošs nepilns Mēness",
               "Pēdējais ceturksnis", "Dilstošs Mēness sirpis"]


HELP = {
    "settings": "iestatījumi",
    "save_settings": "Saglabāt izmaiņas",
    "unsaved": "nav saglabāts",
    "saved": "saglabāts",
    "settings_saved": "Saglabāts kā noklusējums.",
    "hint_colors": "krāsas",
    "hint_mode": "režīms",
    "hint_view": "mainīt skatu",
    "weather_views": "prognoze / mēnesis / gads",
    "month_colors": "temperatūra / novirze no vidējā",
    "history_refresh": "atjaunot stundu vēsturi",
    "hint_help": "palīdzība",
    "key_wheel": "ritenītis",
    "key_space": "atstarpe",
    "key_hover": "kursors",
    "key_click": "klikšķis",
    "key_drag": "vilkšana",
    "key_enter": "enter",
    "forecast": "pārlūkot prognozi",
    "now": "atgriezties tagadnē",
    "alert": "lasīt brīdinājumu",
    "radar_hover": "lasīt brīdinājumus, temperatūru un vēju",
    "browser": "atvērt brīdinājumu pārlūkā",
    "refresh": "atjaunot prognozi",
    "time30": "pārvietot laiku par 30 minūtēm",
    "time15": "pārvietot laiku par 15 minūtēm",
    "year": "dienas / gada skats",
    "bar_colors": "stabiņu krāsas",
    "sun_times": "saullēkta un saulrieta laiki",
    "turn_moon": "pagriezt Mēnesi",
    "hide_text": "paslēpt / rādīt tekstu",
    "calendar": "diska / kalendāra skats",
    "months": "pārvietoties par mēnesi",
    "years": "pārvietoties par gadu",
    "days": "pārvietoties par dienu",
    "ends": "sākums / beigas",
    "tide_views": "dienas / mēneša / gada / cēloņu skats",
    "tide_views_no_year": "dienas / mēneša skats",
    "tide_times": "ūdens līmenis tajā stundā",
    "moon_times": "fāze un lēkta / rieta laiki",
    "day": "atvērt dienu diska skatā",
    "look": "skatīties apkārt",
    "target": "uz mērķi; vēlreiz – uz lēkta laiku",
    "figures": "zvaigznāju figūras / nosaukumi",
    "cultures": "zvaigžņu kultūras",
    "calendars": "tradicionālie kalendāri",
    "play_time": "laika gaita: stunda / diena / nedēļa sekundē",
    "compass": "skats uz Z, ZA, A, DA, D, DR, R, ZR",
    "zenith": "skats tieši augšup",
    "moon": "skats uz Mēnesi, kad tas ir debesīs",
    "frames": "pārslēgt kadrus un pauzēt",
    "play": "atskaņot / pauze (pauze atgriež tagadnē)",
    "temperature": "temperatūras slānis",
    "wind": "vēja slānis",
    "alerts": "brīdinājumu slānis",
    "theme": "izvēlēties motīvu",
    "satellite": "radars / satelīts",
    "help_title": "taustiņi",
    "help_close": "esc aizvērt",
    "help_pan": "pārvietot",
    "help_hover": "noteikt",
    "help_zoom": "tālummaiņa",
    "help_search": "meklēt",
    "help_keys": "šis saraksts",
    "help_quit": "iziet",
}


WEATHER = {
    "month_temperature": "Stundas temperatūra",
    "month_departure": "Novirze no stundu vidējā ({span})",
    "month_from_average": "{value} no vidējā",
    "month_at_average": "vidējā",
    "month_estimate": "Nesens modeļa novērtējums",
    "month_repeat": "Atkārtota pulksteņa stunda: abu mērījumu vidējais",
    "month_small": "Šim skatam vajag vismaz {cols} kolonnas un {rows} rindas.",
    "month_loading": "Ielādē stundu vēsturi…",
    "month_unavailable": "Stundu vēsture nav pieejama.",
    "month_partial": "Daļa stundu vēstures nav pieejama.",
    "month_average": "Vidējais: tā pati pulksteņa stunda, datumi septiņu dienu robežās, desmit gadi.",
    "month_rows": "Zemos termināļos divas dienas ir vienā rindā; ar kursoru nolasāmas abas.",
    "month_missing": "Trūkstošās stundas paliek tukšas; atkārtotajām stundām ņem vidējo.",
    "month_extremes": "Labā kolonna: zemākais un augstākais stundas mērījums katrā rindā.",
    # The day of the month with its full stop: "Pk 27."
    "day_of_month": "{d}.",
    "today": "Šodien",
    "today_short": "Šod",
    # {day} is a weekday or a date, which "no" would decline, so it
    # stands in brackets
    "forecast_stale": "Šī prognoze ir novecojusi ({day}); jaunāku neizdevās iegūt.",
    "forecast_stale_at": ("Šī prognoze ir novecojusi ({day}); jaunāku neizdevās iegūt plkst. "
                          "{time}."),
    "forecast_fetching": "Iegūst jaunāku prognozi…",
    "loading": "Ielādē",
    "alerts_unavailable": "Brīdinājumus neizdevās pārbaudīt.",
    "alerts_stale": "Brīdinājumi uz {when}; jaunākus neizdevās pārbaudīt.",
    "retry_run": "Palaidiet vēlreiz, lai mēģinātu atkārtoti.",
    "retry_key": "Nospiediet r, lai mēģinātu vēlreiz.",
    "credit_forecast": "Laikapstākļu dati: {source}",
    "credit_alerts": "Brīdinājumi: {source}",
    "credit_current": "Pašreizējie laikapstākļi: {source}",
    "credit_observed": "Novērots plkst. {time}: {place}, {distance} attālumā",
    "metric_unit_sep": " ",
    "precip_inch": "″",
    # The feels-like temperature as Latvian says it, "pēc sajūtām −7°";
    # LVĢMC's tables call it sajūtu temperatūra
    "feels": "pēc sajūtām",
    "wind": "Vējš",
    "gusts": "brāzmas",
    "humidity": "Mitrums",
    # LVĢMC's "Nokrišņu varbūtība"; what falls in the genitive before
    # it, "lietus varbūtība 40 %"
    "chance": "varbūtība {p}",
    "chance_of": "{what} varbūtība {p}",
    "amount_between": "{amount} no {a} līdz {b}",
    "amount_all_day": "{amount} visas dienas garumā",
    # LVĢMC's "Mākoņi" for the total cloud cover
    "cloud": "Mākoņi {p}",
    "heaviest_around": "visvairāk ap {time}",
    "dew_pt": "Rasas punkts",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch_prose": "{n} collas",
    "until": "līdz {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "Mitruma dēļ šķiet siltāk",
    "feels_sun": "Saules dēļ šķiet siltāk",
    "feels_wind": "Vēja dēļ šķiet vēsāk",
    "feels_dry": "Sausā gaisa dēļ šķiet vēsāk",
    "feels_wind_cold": "Vēja dēļ šķiet aukstāk",
    "feels_dry_cold": "Sausā gaisa dēļ šķiet aukstāk",
    # Comparative line.  The subject is always the day's maximum, LVĢMC's
    # maksimālā temperatūra, so the comparison agrees with it, and the
    # other day is the adverb, "nekā vakar"
    "degrees": "{n}°",
    "same_temp": "līdzīga kā {ref_day}",
    "bit_warmer": "nedaudz augstāka nekā {ref_day}",
    "bit_cooler": "nedaudz zemāka nekā {ref_day}",
    "warmer": "augstāka nekā {ref_day}",
    "cooler": "zemāka nekā {ref_day}",
    "much_warmer": "daudz augstāka nekā {ref_day}",
    "much_cooler": "daudz zemāka nekā {ref_day}",
    "warmer_by": "par {diff} augstāka nekā {ref_day}",
    "cooler_by": "par {diff} zemāka nekā {ref_day}",
    "today_subj": "Šodienas maksimālā temperatūra",
    "tomorrow_subj": "Rītdienas maksimālā temperatūra",
    "yesterday": "vakar",
    "today_ref": "šodien",
    "will_be": "{subject} būs {comparison}",
    "will_be_then": "Maksimālā temperatūra būs {comparison}",
    # LVĢMC's "Gaisa temperatūra paaugstināsies līdz …"
    "high_up_to": "{time} temperatūra paaugstināsies līdz {temp}",
    "high_only_up_to": "{time} temperatūra paaugstināsies tikai līdz {temp}",
    "highs_warmer": "{day} kļūs siltāks",
    "highs_cooler": "{day} kļūs vēsāks",
    "highs_much_warmer": "{day} kļūs ievērojami siltāks",
    "highs_much_cooler": "{day} kļūs ievērojami vēsāks",
    "highs_then_cooler": "{change}, bet {then} atkal kļūs vēsāks",
    "highs_then_warmer": "{change}, bet {then} atkal kļūs siltāks",
    # Precipitation line.  A Latvian verb in the third person is the same
    # for one and for many, so what falls is the subject of a verb
    # wherever it can be: LVĢMC's "nokrišņi mitēsies", and its turn,
    # "pāries", with the noun it turns to in the locative ({peak_art},
    # PRECIP_PARTITIVES), "sniegs, kas … pāries lietū".  "Likely" is
    # the adverb "visticamāk", which agrees with nothing.  "A chance"
    # is LVĢMC's "iespējams" and a sure thing its "gaidāms", which agree
    # with the noun, so those templates take a "_pl" form for the
    # masculine plural and a "_fpl" form for the feminine plural
    # (PRECIP_CLASSES).
    "ending": "{desc} mitēsies {time}",
    "continuing": "{desc} turpināsies visu dienu",
    "ending_becoming": "{desc} {peak_time} pāries {peak_art}, un {time} nokrišņi mitēsies",
    "continuing_becoming": ("{desc} {peak_time} pāries {peak_art}, un nokrišņi turpināsies visu "
                            "dienu"),
    "starting": "{desc}, visticamāk, sāksies {time}",
    "starting_becoming": "{desc}, visticamāk, sāksies {time} un {peak_time} pāries {peak_art}",
    "starting_span": "{time}, visticamāk, būs {desc}",
    "starting_span_becoming": "{time}, visticamāk, būs {desc}, kas {peak_time} pāries {peak_art}",
    "starting_span_heavier": "{time}, visticamāk, būs {desc}, kas {peak_time} pastiprināsies",
    "starting_chance": "{time} iespējams {desc}",
    "starting_chance_pl": "{time} iespējami {desc}",
    "starting_chance_fpl": "{time} iespējamas {desc}",
    "starting_chance_becoming": "{time} iespējams {desc}, kas {peak_time} pāries {peak_art}",
    "starting_chance_becoming_pl": "{time} iespējami {desc}, kas {peak_time} pāries {peak_art}",
    "starting_chance_becoming_fpl": "{time} iespējamas {desc}, kas {peak_time} pāries {peak_art}",
    "starting_sure": "{desc} sāksies {time}",
    "starting_sure_becoming": "{desc} sāksies {time} un {peak_time} pāries {peak_art}",
    "continuing_night": "{desc} turpināsies visu nakti",
    "continuing_night_becoming": ("{desc} {peak_time} pāries {peak_art}, un nokrišņi turpināsies "
                                  "visu nakti"),
    # Rain that only turns heavy is the same rain, harder: LVĢMC's
    # "pastiprināsies"
    "ending_heavier": "{desc} {peak_time} pastiprināsies un {time} mitēsies",
    "continuing_heavier": "{desc} {peak_time} pastiprināsies un turpināsies visu dienu",
    "continuing_night_heavier": "{desc} {peak_time} pastiprināsies un turpināsies visu nakti",
    "starting_heavier": "{desc}, visticamāk, sāksies {time} un {peak_time} pastiprināsies",
    "starting_chance_heavier": "{time} iespējams {desc}, kas {peak_time} var pastiprināties",
    "starting_chance_heavier_pl": "{time} iespējami {desc}, kas {peak_time} var pastiprināties",
    "starting_chance_heavier_fpl": "{time} iespējamas {desc}, kas {peak_time} var pastiprināties",
    "starting_sure_heavier": "{desc} sāksies {time} un {peak_time} pastiprināsies",
    # Over a span of hours it is LVĢMC's "gaidāms", which agrees with
    # the noun as "iespējams" does.  The end after a start said apart
    # has a verb that agrees with nothing
    "starting_sure_span": "{time} gaidāms {desc}",
    "starting_sure_span_pl": "{time} gaidāmi {desc}",
    "starting_sure_span_fpl": "{time} gaidāmas {desc}",
    "starting_ending": "{sentence}, bet {time} mitēsies",
    "more_later": "{desc} atsāksies {time}",
    # The amount a sentence gives, {amount} below, as the subject of
    # uzsnigs or alone after "kopā"
    "snow_about": "apmēram {amt}",
    "snow_about_inch": "apmēram colla",
    "snow_under_inch": "mazāk par collu",
    # {time} is a deadline here, the "_by" forms below
    "snow_by": "{time} uzsnigs {amount} sniega",
    "snow_first": "vispirms uzsnigs {amount} sniega",
    "snow_more_ending": "{sentence}, līdz tam uzsnigs vēl {amount}",
    "snow_more_by": "{sentence}, {time} uzsnigs vēl {amount}",
    "snow_in_all": "{sentence}, kopā {amount}",
    # Fog: LVĢMC's migla, which veidojas and izklīst
    "fog_ending": "Migla izklīdīs {time}",
    "fog_continuing": "Migla saglabāsies visu dienu",
    "fog_continuing_night": "Migla saglabāsies visu nakti",
    "fog_starting": "{time} veidosies migla",
    "fog_starting_ending": "{time} veidosies migla, kas {end} izklīdīs",
    "shortly": "drīz",
    "in_about_an_hour": "aptuveni pēc stundas",
    "in_a_couple_hours": "pēc pāris stundām",
    "around": "ap {time}",
    "around_noon": "ap pusdienlaiku",
    # Tomorrow's hours and a span of them, "plkst." said once: "no
    # plkst. 15 līdz 18".  Noon and midnight by their names, in the
    # accusative after "ap", the genitive after "no" and the dative
    # after "līdz"
    "around_tomorrow": "rīt ap {time}",
    "around_noon_tomorrow": "rīt ap pusdienlaiku",
    "around_midnight": "ap pusnakti",
    "span_hours": "no {start} līdz {to}",
    "span_hours_tomorrow": "rīt no {start} līdz {to}",
    "noon_from": "pusdienlaika",
    "noon_to": "pusdienlaikam",
    "midnight_from": "pusnakts",
    "midnight_to": "pusnaktij",
    "same_time": "tad",
    "same_time_by": "līdz tam",
    "same_part_later": "vēlāk",
    "overnight": "naktī",
    "early_tomorrow_morning": "rīt agri no rīta",
    "tomorrow_morning": "rīt no rīta",
    "tomorrow_afternoon": "rīt pēcpusdienā",
    "tomorrow_evening": "rīt vakarā",
    # A weekday says "on" by its own form, written in full in the prose
    # (ON_DAY): "trešdien"
    "on_day": "{day}",
    # LVĢMC's priekšpusdiena and pievakare for the later parts
    "then_early_morning": "agri no rīta",
    "then_morning": "no rīta",
    "then_later_morning": "priekšpusdienā",
    "then_afternoon": "pēcpusdienā",
    "then_later_afternoon": "pievakarē",
    "then_evening": "vakarā",
    "then_later_evening": "vēlāk vakarā",
    "this_morning": "šorīt",
    "this_afternoon": "šopēcpusdien",
    "this_evening": "šovakar",
    "tonight": "šonakt",
    # A part of the day as a deadline, for the snow on the ground by then
    "this_morning_by": "līdz pusdienlaikam",
    "this_afternoon_by": "līdz vakaram",
    "this_evening_by": "līdz vēlam vakaram",
    "tonight_by": "līdz pusnaktij",
    "tomorrow_morning_by": "līdz rītdienas rītam",
    "tomorrow_afternoon_by": "līdz rītdienas pēcpusdienai",
    "tomorrow_evening_by": "līdz rītdienas vakaram",
    # The sky, the week, the wind, the cold, the heat: LVĢMC's "debesis
    # skaidrosies" and "debesis aizklās mākoņi"
    "sky_clearing": "{time} debesis skaidrosies",
    "sky_clouding": "{time} debesis aizklās mākoņi",
    "on_full_day": "{day}",
    "rain_next_chance": "{time} iespējams {desc}",
    "rain_next_chance_pl": "{time} iespējami {desc}",
    "rain_next_chance_fpl": "{time} iespējamas {desc}",
    "rain_next_likely": "{time}, visticamāk, būs {desc}",
    "rain_next": "{time} gaidāms {desc}",
    "rain_next_pl": "{time} gaidāmi {desc}",
    "rain_next_fpl": "{time} gaidāmas {desc}",
    # The days in the week sentence take their forms from DAY_SPANS:
    # "ceturtdien un piektdien", "no sestdienas līdz pirmdienai"
    "on_two_days": "{first} un {second}",
    "from_day_to_day": "no {first} līdz {last}",
    "rain_run_heaviest": "{sentence}, visvairāk {day}",
    "tomorrow_and_day": "rīt un {second}",
    "from_tomorrow_to_day": "no rītdienas līdz {last}",
    "on_tomorrow": "rīt",
    # What else falls is named on its own, with a dash for the verb it
    # shares, so it never has to agree with the run's noun
    "rain_run_with": "{sentence}, {day} arī {with}",
    "rain_run_then": "{sentence}, bet {day} – {with}",
    "rain_run_heaviest_with": "{sentence}, visvairāk {day}, kad būs arī {with}",
    "gusts_to": "{time} vēja brāzmas līdz {speed}",
    "with_gusts": "{sentence}, vēja brāzmas līdz {speed}",
    "freeze_tonight": "{time} sals līdz {temp}",
    "freeze_light": "{time} sals",
    "feels_ahead_hot": "{time} pēc sajūtām būs pat {temp}",
    "feels_ahead_hot_humid": "Mitruma dēļ {time} pēc sajūtām būs pat {temp}",
    "feels_ahead_hot_sun": "Saules dēļ {time} pēc sajūtām būs pat {temp}",
    "feels_ahead_cold": "{time} pēc sajūtām būs pat {temp}",
    "feels_ahead_cold_wind": "Vēja dēļ {time} pēc sajūtām būs pat {temp}",
    # Past precip: what fell in the genitive after its amount, "4,0 mm
    # lietus", "2 cm sniega"
    "past_precip": "Pēdējās 24 stundās nokrita {amt} {ptype}",
    "snow": "sniega",
    "rain": "lietus",
    "mixed_precip": "jauktu nokrišņu",
    # Daily precip types
    "Snow": "Sniegs",
    "Rain": "Lietus",
    "Mix": "Jaukti nokrišņi",
    "alert_unnamed": "Bez nosaukuma",
    # Alert modal hints
    "q_to_close": "q aizvērt",
    "o_to_open": "o atvērt pārlūkā",
    "scroll": "ritināt",
    "space_to_now": "atstarpe – atpakaļ tagadnē",
    # Historical comparison
    "hist_near_avg": "tuvu vidējam",
    "hist_above_avg": "par {diff} virs vidējā",
    "hist_below_avg": "par {diff} zem vidējā",
    "avg": "vid.",
    "of_water": "{amt} ūdens",
}


# LVĢMC's words: skaidrs, mākoņains and apmācies for the sky; lietus,
# stiprs lietus and lietusgāzes, as its warnings name them; sasalstošs
# lietus; īslaicīgs lietus and īslaicīgs sniegs for the lighter showers;
# migla, and sasalstoša migla as its symbols name the fog that leaves
# rime; pērkona negaiss.  Smidzenis (drizzle) is the State Language
# Centre's term and Tēzaurs.lv's, sniega graudi Tēzaurs.lv's
# meteorological term for snow grains.
CONDITIONS = {
    0: "Skaidrs", 1: "Pārsvarā skaidrs", 2: "Daļēji mākoņains", 3: "Apmācies",
    45: "Migla", 48: "Sasalstoša migla",
    51: "Neliels smidzenis", 53: "Smidzenis", 55: "Stiprs smidzenis",
    56: "Sasalstošs smidzenis", 57: "Sasalstošs smidzenis",
    61: "Neliels lietus", 63: "Lietus", 65: "Stiprs lietus",
    66: "Sasalstošs lietus", 67: "Sasalstošs lietus",
    71: "Neliels sniegs", 73: "Sniegs", 75: "Stiprs sniegs", 77: "Sniega graudi",
    80: "Īslaicīgs lietus", 81: "Īslaicīgs lietus", 82: "Stipras lietusgāzes",
    85: "Īslaicīgs sniegs", 86: "Stiprs īslaicīgs sniegs",
    95: "Pērkona negaiss", 96: "Pērkona negaiss", 99: "Pērkona negaiss",
    "mostly_cloudy": "Mākoņains",
}


# Every noun here is masculine and singular but sniega graudi (masculine
# plural) and lietusgāzes (feminine plural)
PRECIP = {
    51: "neliels smidzenis", 53: "smidzenis", 55: "stiprs smidzenis",
    56: "sasalstošs smidzenis", 57: "sasalstošs smidzenis",
    61: "neliels lietus", 63: "lietus", 65: "stiprs lietus",
    66: "sasalstošs lietus", 67: "sasalstošs lietus",
    71: "neliels sniegs", 73: "sniegs", 75: "stiprs sniegs", 77: "sniega graudi",
    80: "īslaicīgs lietus", 81: "īslaicīgs lietus", 82: "stipras lietusgāzes",
    85: "īslaicīgs sniegs", 86: "stiprs īslaicīgs sniegs",
    95: "pērkona negaiss", 96: "pērkona negaiss", 99: "pērkona negaiss",
}


PRECIP_CLASSES = {"_fpl": {82}, "_pl": {77}}


# The locative a turn takes, "pāries lietū", "pāries lietusgāzēs"
PRECIP_PARTITIVES = {
    51: "nelielā smidzenī", 53: "smidzenī", 55: "stiprā smidzenī",
    56: "sasalstošā smidzenī", 57: "sasalstošā smidzenī",
    61: "nelielā lietū", 63: "lietū", 65: "stiprā lietū",
    66: "sasalstošā lietū", 67: "sasalstošā lietū",
    71: "nelielā sniegā", 73: "sniegā", 75: "stiprā sniegā", 77: "sniega graudos",
    80: "īslaicīgā lietū", 81: "īslaicīgā lietū", 82: "stiprās lietusgāzēs",
    85: "īslaicīgā sniegā", 86: "stiprā īslaicīgā sniegā",
    95: "pērkona negaisā", 96: "pērkona negaisā", 99: "pērkona negaisā",
}


# A weekday says "on" by its own form, "trešdien", in full where the
# abbreviation would not read in a sentence
ON_DAY = {0: "pirmdien", 1: "otrdien", 2: "trešdien", 3: "ceturtdien", 4: "piektdien",
          5: "sestdien", 6: "svētdien"}


ON_FULL_DAY = {0: "pirmdien", 1: "otrdien", 2: "trešdien", 3: "ceturtdien", 4: "piektdien",
               5: "sestdien", 6: "svētdien"}


# "no" takes the genitive, "līdz" the dative
DAY_SPANS = {
    "and_first": {0: "pirmdien", 1: "otrdien", 2: "trešdien", 3: "ceturtdien", 4: "piektdien",
                  5: "sestdien", 6: "svētdien"},
    "and_second": {0: "pirmdien", 1: "otrdien", 2: "trešdien", 3: "ceturtdien", 4: "piektdien",
                   5: "sestdien", 6: "svētdien"},
    "from": {0: "pirmdienas", 1: "otrdienas", 2: "trešdienas", 3: "ceturtdienas",
             4: "piektdienas", 5: "sestdienas", 6: "svētdienas"},
    "to": {0: "pirmdienai", 1: "otrdienai", 2: "trešdienai", 3: "ceturtdienai",
           4: "piektdienai", 5: "sestdienai", 6: "svētdienai"},
}


# A place name cannot be declined by the template, so it stands after a
# colon or as the apposition of a noun that takes the case
LOCATIONS = {
    "locations": "Vietas",
    "add": "Pievienot vietu",
    "clear": "Notīrīt nesenās vietas",
    "loading": "Ielādē: {name}…",
    "failed": "Neizdevās ielādēt laikapstākļus vietai {name}. Lūdzu, mēģiniet vēlreiz.",
    "save": "Saglabāt kā noklusējumu: {name}",
    "saved": "Noklusējuma vieta visiem skatiem: {name}.",
    "save_failed": "Neizdevās saglabāt noklusējuma vietu. Lūdzu, mēģiniet vēlreiz.",
    "place_failed": "Neizdevās ielādēt: {name}. Lūdzu, mēģiniet vēlreiz.",
}


RADAR = {
    "loading": "ielādē…",
    "hint": ("atstarpe atskaņot/pauze · ritināt/←→ solis · +/- mērogs · vilkt / wasd · "
             "1 temp · 2 vējš · c motīvs · v satelīts · q iziet"),
    "theme": "motīvs",
    "now": "tagad",
    # The place first, as the Czech file has it, so its name stands as
    # it is: "Sigulda, 12 km ZA"
    "near": "{name}, {dist} {unit} {dir}",
    # Ziemeļi, austrumi, dienvidi, rietumi, as Latvian writes the points
    "compass": "Z ZA A DA D DR R ZR",
    "forecast": "prognoze",
    "echo_pct": "{pct} % atstarojuma",
    "cloud_pct": "{pct} % mākoņu",
    "water": "ūdens",
    "radar_unavailable": "radars nav pieejams ({err})",
    "credit_model": "{source} nokrišņu modelis (šeit nav radara)",
    "no_frames": "nav pieejamu radara kadru",
}


MAPS = {
    "hint": "wasd · v skats · / meklēt · ? palīdzība",
    "hint_route": "r maršruts · n notīrīt",
    "credit_terrain": "Reljefs: {source}",
    "credit_lights": "Gaismas: {source}",
    "credit_clouds": "Mākoņi: {source}",
    "credit_lake_depths": "Batimetrija: {source}",
    "credit_directions": "Maršruti {source}",
    "unavailable": "reljefs nav pieejams ({err})",
    "streets_unavailable": "ielu kartes nav pieejamas ({err})",
    "offline": "nav karšu",
    "mode_terrain": "reljefs",
    "mode_street": "ielas",
    # The colon lets a bare sea or place name stand undeclined
    "sun_over": "Saule zenītā: {place}",
    "search_prompt": "meklēt vietas",
    "search_dest_prompt": "meklēt galamērķi",
    "search_origin_prompt": "meklēt sākumpunktu",
    "search_hint": "↑↓ izvēlēties · enter doties · esc aizvērt",
    "search_none": "nav atbilstību",
    "search_error": "meklēšana nav pieejama",
    "dir_wait": "plāno maršrutu…",
    "dir_none": "maršruts nav atrasts",
    "dir_unavailable": "maršruti nav pieejami",
    "profile_car": "ar auto",
    "profile_bike": "ar velosipēdu",
    "profile_foot": "kājām",
    "dir_from": "no",
    "dir_to": "uz",
    "dir_mode": "veids",
    "steps_hint": "↑↓ solis · esc aizvērt",
    "help_zoom_pointer": "tālummaiņa pie kursora",
    "help_reset": "atpakaļ uz sākumu",
    "help_view": "ielas · reljefs",
    "help_labels": "uzraksti un līnijas",
    "help_sky": "dienasgaisma · mākoņi",
    "sky_daylight": "dienasgaisma",
    "sky_clouds": "mākoņi",
    "help_spin": "griezt globusu",
    "help_directions": "maršruts",
    "help_origin": "iestatīt sākumpunktu",
    "help_profile": "pārvietošanās veids",
    "poi_airport": "lidosta",
    "poi_peak": "virsotne",
    "poi_station": "stacija",
    "poi_hospital": "slimnīca",
    "poi_civic": "iestāde · skola",
    "poi_lodging": "naktsmītne",
    "poi_notable": "muzejs · apskates vieta",
    "poi_worship": "dievnams",
    "poi_ferry": "prāmis · jahtu osta",
    "poi_other": "vieta",
    "poi_capital": "galvaspilsēta",
    "hov_motorway": "automaģistrāle",
    "hov_ramp": "uzbrauktuve",
    "hov_trunk": "maģistrāle",
    "hov_primary": "galvenais ceļš",
    "hov_secondary": "otrās šķiras ceļš",
    "hov_minor": "iela",
    "hov_service": "piebrauktuve",
    "hov_path": "taka",
    "hov_rail": "dzelzceļš",
    "hov_transit": "sabiedriskā transporta līnija",
    "hov_ferry": "prāmis",
    "hov_river": "upe",
    "hov_stream": "strauts",
    "hov_runway": "skrejceļš",
    "hov_taxiway": "manevrēšanas ceļš",
    "hov_border": "robeža",
    "hov_coast": "krasta līnija",
    "hov_water": "ūdens",
    "hov_park": "parks",
    "hov_building": "ēka",
    "hov_urban": "apbūve",
}


TIDES = {
    "space_to_now": "atstarpe – atpakaļ tagadnē",
    "waves": "Viļņi",
    # The State Language Centre's term for swell
    "swell": "Viļņošanās",
    "water": "Ūdens",
    "tide_model": "Open-Meteo plūdmaiņu modelis",
    "model_point": "Modeļa punkts",
    "station_id": "Stacija {id}",
    "loading": "Ielādē",
    "no_tides": "Vietai {name} nav plūdmaiņu prognožu.",
    "load_failed": "Neizdevās ielādēt plūdmaiņas vietai {name}. Lūdzu, mēģiniet vēlreiz.",
    # Paisums and bēgums, the tide's two turns
    "high": "Paisums",
    "low": "Bēgums",
    "no_data": "Nav plūdmaiņu datu",
    "flood_stage": "applūšanas līmenis",
    "highest_on": "augstākais {h} {date}",
    "predicted": "prognozēts",
    "measured": "izmērīts",
    "modeled": "modelēts",
    "makeup_headline": "Kas šeit virza plūdmaiņas",
    "makeup_twice": "Divreiz dienā",
    "makeup_once": "Reizi dienā",
    "makeup_moon": "Mēness",
    "makeup_sun": "Saule",
    "makeup_distance": "Mēness attālums",
    "makeup_moon_tilt": "Mēness deklinācija",
    "makeup_sun_tilt": "Saules deklinācija",
    "makeup_key_size": "Katrs augstums ir puse no šī cēloņa svārstības starp bēgumu un paisumu.",
    "makeup_key_gain": "× to salīdzina ar to pašu ieguldījumu ideālā okeānā.",
    "makeup_key_sea": "Jūras forma un dziļums nosaka, cik liels tas šeit kļūst.",
    "makeup_key_phases": "jaunmēness, pilnmēness",
    # p for perigejs
    "makeup_mark_near": "p",
    "makeup_key_near": "Mēness vistuvāk",
    "makeup_key_far": "vistālāk ziemeļos, dienvidos",
    "makeup_key_equator": "virs ekvatora",
}


# "pēc" and "pirms" take the genitive in the singular and the dative in
# the plural: "pēc 1 dienas", "pēc 21 dienas", "pēc 2 dienām"
SUNSHINE = {
    "today": "šodien",
    "in_day": "pēc {n} dienas",
    "in_days": "pēc {n} dienām",
    "day_ago": "pirms {n} dienas",
    "days_ago": "pirms {n} dienām",
    "sky_night": "nakts",
    "sky_astronomical": "astronomiskā krēsla",
    "sky_nautical": "nautiskā krēsla",
    "sky_civil": "civilā krēsla",
    "sky_day": "diena",
    "midnight_sun": "pusnakts Saule",
    "polar_night": "polārā nakts",
    "solar_noon": "patiesā pusdiena",
    "sunrise": "saullēkts",
    "sunset": "saulriets",
}


HOURS = {"night": "nakts", "in_time": "pēc {dur}", "koku": "1 koku", "fast": "gavēnis",
         "midnight": "pusnakts", "iftar": "iftārs",
         "candles": "sveces", "candle_lighting": "sveču iedegšana"}


# The time of day before the count, as in the Japanese; the animals are
# lv.wikipedia's, from "Ķīniešu Jaunais gads", in the genitive
EDO_HOURS = {
    "ake_mutsu": "ausma seši",
    "ake_mutsu_full": "ausma seši, Zaķa stunda",
    "asa_itsutsu": "rīts pieci",
    "asa_itsutsu_full": "rīts pieci, Pūķa stunda",
    "asa_yotsu": "rīts četri",
    "asa_yotsu_full": "rīts četri, Čūskas stunda",
    "hiru_kokonotsu": "pusdiena deviņi",
    "hiru_kokonotsu_full": "pusdiena deviņi, Zirga stunda",
    "hiru_yatsu": "diena astoņi",
    "hiru_yatsu_full": "diena astoņi, Kazas stunda",
    "yuu_nanatsu": "vakars septiņi",
    "yuu_nanatsu_full": "vakars septiņi, Pērtiķa stunda",
    "kure_mutsu": "krēsla seši",
    "kure_mutsu_full": "krēsla seši, Gaiļa stunda",
    "yoru_itsutsu": "nakts pieci",
    "yoru_itsutsu_full": "nakts pieci, Suņa stunda",
    "yoru_yotsu": "nakts četri",
    "yoru_yotsu_full": "nakts četri, Cūkas stunda",
    "yoru_kokonotsu": "pusnakts deviņi",
    "yoru_kokonotsu_full": "pusnakts deviņi, Žurkas stunda",
    "yoru_yatsu": "nakts astoņi",
    "yoru_yatsu_full": "nakts astoņi, Vērša stunda",
    "akatsuki_nanatsu": "rītausma septiņi",
    "akatsuki_nanatsu_full": "rītausma septiņi, Tīģera stunda",
}


MOON = {
    "illuminated": "{pct} % apgaismots",
    # The age is a fraction of days, so it is counted, not ordered
    "age": "{age} no {total} dienām",
    "lunar_age": "Mēness vecums {age} d.",
    "up_now": "Tagad debesīs",
    "above_horizon": "{alt}° virs horizonta",
    "below_horizon": "Zem horizonta",
    # Ilgonis Vilks's "Mēness lēkts", and its riets
    "moonrise": "Mēness lēkts",
    "moonset": "Mēness riets",
    "in_days": "pēc {days} d.",
    "begins_at_sunset": "sākas saulrietā",
    "in_time": "pēc {dur}",
    "year_day": "{n}. diena no {total}",
    "week_of_summer": "vasaras {n}. nedēļa",
    "week_of_winter": "ziemas {n}. nedēļa",
    "light_of_moon": "augošs Mēness",
    "dark_of_moon": "dilstošs Mēness",
    # The things after a colon, so they stand as a list
    "good_for": "Piemērots: {things}",
    "hold_off": "Nav ieteicams: {things}",
    "light_good": "virszemes kultūru sēšana, potēšana, pārstādīšana",
    "light_hold": "sakņaugi",
    "dark_good": "sakņaugi, apgriešana, ravēšana",
    "dark_hold": "virszemes kultūru sēšana",
    # Each line carries two periods' times, so the words are plural
    "solunar_major": "Lielie solunārie periodi",
    "solunar_minor": "mazie",
    # Ilgonis Vilks's terms
    "spring_equinox": "Pavasara ekvinokcija",
    "summer_solstice": "Vasaras saulgrieži",
    "autumn_equinox": "Rudens ekvinokcija",
    "winter_solstice": "Ziemas saulgrieži",
    "lunar_date": "{month}. mēneša {day}. diena",
    "lunar_date_leap": "{month}. papildmēneša {day}. diena",
    "lunar_month_start": "m{month}",
    "thai_month": "{month}. mēnesis",
    "thai_waxing": "{month} · {day}. augošā diena",
    "thai_waning": "{month} · {day}. dilstošā diena",
    # ZODIAC is in the genitive: "Zirga gads"
    "animal_year": "{animal} gads",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra šodien",
    # A full date runs from the year with its word, as a Gregorian one
    # does ("2026. gada 23. sept."); the day with its full stop and the
    # month in the nominative, as lv.wikipedia's "Islāma kalendārs" dates
    # "1. muharams".  The month names the calendar, so the era is left
    # to the titles.
    "hijri_date": "{year}. gada {day}. {month}",
    "hijri_era": "AH",
    "year_turn": "Novrūzs {year}",
    # As lv.wikipedia's "Hanuka" dates "25. kisļevs", after the year
    "hebrew_date": "{year}. gada {day}. {month}",
    "rosh_chodesh": "Roš Hodeš: {month}",
}


MOON_CALENDARS = {
    "chinese": "Ķīniešu",
    "japanese": "Japāņu",
    "korean": "Korejiešu",
    "vietnamese": "Vjetnamiešu",
    "thai": "Taizemiešu",
    "hawaiian": "Havajiešu",
    "samoan": "Samoāņu",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islāma",
    "hebrew": "Ebreju",
    "icelandic": "Islandiešu",
    "almanac": "Old Farmer's Almanac",
    "none": "nav",
}


# No Latvian source lists the solar terms: lv.wikipedia's "Ķīniešu
# kalendārs" does not name them, and neither the National Encyclopedia
# nor termini.gov.lv has them.  So the twenty that are not equinoxes or
# solstices keep their pinyin, and those four take Ilgonis Vilks's
# terms.
SOLAR_TERMS = {
    "spring_equinox": "Pavasara ekvinokcija",
    "clear_and_bright": "Qingming",
    "grain_rain": "Guyu",
    "start_of_summer": "Lixia",
    "grain_buds": "Xiaoman",
    "grain_in_ear": "Mangzhong",
    "summer_solstice": "Vasaras saulgrieži",
    "minor_heat": "Xiaoshu",
    "major_heat": "Dashu",
    "start_of_autumn": "Liqiu",
    "end_of_heat": "Chushu",
    "white_dew": "Bailu",
    "autumn_equinox": "Rudens ekvinokcija",
    "cold_dew": "Hanlu",
    "frosts_descent": "Shuangjiang",
    "start_of_winter": "Lidong",
    "minor_snow": "Xiaoxue",
    "major_snow": "Daxue",
    "winter_solstice": "Ziemas saulgrieži",
    "minor_cold": "Xiaohan",
    "major_cold": "Dahan",
    "start_of_spring": "Lichun",
    "rain_water": "Yushui",
    "awakening_of_insects": "Jingzhe",
}


# lv.wikipedia's titles: "Ķīniešu Jaunais gads", "Rudens vidus svētki";
# the Dragon Boat Festival as its "Cjui Juaņs" names it, Seollal as its
# "Korejas kalendārs" does, and Chuseok as its "Dienvidkorejas vona"
# does ("Čusoka (Chuseok)").  The Lantern Festival, Qixi and the
# Double Ninth have no Latvian name in any source and take the Latvian
# transcription of the Chinese, as lv.wikipedia writes 栖霞 Cjisja, with
# svētki for 节.  The Japanese, the other Korean and the Vietnamese
# festivals keep their own names; Hùng Kings' Day and the Kitchen Gods'
# day take their Vietnamese names.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Ķīniešu Jaunais gads",
    "lantern_festival": "Juaņsjao svētki",
    "dragon_boat": "Pūķu laivu festivāls",
    "qixi": "Cjisji",
    "mid_autumn": "Rudens vidus svētki",
    "double_ninth": "Čunjana svētki",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Sollals",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Čusoks",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Giỗ Tổ Hùng Vương",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Rudens vidus svētki",
    "kitchen_gods": "Ông Táo",
}


# No Latvian source names the Thai festivals; they keep the Thai names
THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Visakha Bucha",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loy Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Avots: {site}",
}


# In the genitive animal_year's slot takes, capitalised as the label
# begins with it; the animals are lv.wikipedia's, from "Ķīniešu Jaunais
# gads" (žurkas gads, vērša gads … zaķa gads)
ZODIAC = {
    "rat": "Žurkas",
    "ox": "Vērša",
    "tiger": "Tīģera",
    "rabbit": "Zaķa",
    "dragon": "Pūķa",
    "snake": "Čūskas",
    "horse": "Zirga",
    "goat": "Kazas",
    "monkey": "Pērtiķa",
    "rooster": "Gaiļa",
    "dog": "Suņa",
    "pig": "Cūkas",
}


# As lv.wikipedia's "Islāma kalendārs" lists them, in lower case.  Inside
# a date the two rabī and two džumādā are spelled out, as the same page
# dates "12. otrais rabī", so a date never reads "12. 2. rabī"
HIJRI_MONTHS = {
    "muharram": "muharams",
    "safar": "safars",
    "rabi_al_awwal": "1. rabī",
    "rabi_al_awwal_in_date": "pirmais rabī",
    "rabi_al_thani": "2. rabī",
    "rabi_al_thani_in_date": "otrais rabī",
    "jumada_al_ula": "1. džumādā",
    "jumada_al_ula_in_date": "pirmais džumādā",
    "jumada_al_thani": "2. džumādā",
    "jumada_al_thani_in_date": "otrais džumādā",
    "rajab": "radžabs",
    "shaban": "šabans",
    "ramadan": "ramadāns",
    "shawwal": "šauvals",
    "dhu_al_qadah": "du al-kidā",
    "dhu_al_hijjah": "du al-hidžā",
}


# lv.wikipedia's titles "Āšūra", "Maulids", "Dzīru svētki" and
# "Upurēšanas svētki"; Lajlats al-kadrs as its "Islāma kalendārs" lists
# it; the Day of Arafah after Arafata kalns in its "Hādžs"
HIJRI_OBSERVANCES = {
    "new_year": "Islāma Jaunais gads",
    "ashura": "Āšūra",
    "mawlid": "Maulids",
    "ramadan": "Ramadāna sākums",
    "qadr": "Lajlats al-kadrs",
    "eid_fitr": "Dzīru svētki",
    "arafah": "Arafata diena",
    "eid_adha": "Upurēšanas svētki",
}


# lv.wikipedia's "Novrūzs"; Yalda's night in Latvian transcription, and
# the festivals no Latvian source names in the customary transliteration
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Novrūzs",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Jaldas nakts",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Saule", "moon": "Mēness",
    "mercury": "Merkurs", "venus": "Venēra", "mars": "Marss",
    "jupiter": "Jupiters", "saturn": "Saturns", "uranus": "Urāns",
    "neptune": "Neptūns",
    "facing": "virziens: {dir}",
    "field_of_view": "platums {deg}°",
    "overhead": "zenītā",
    "planets_none": "planētas nav redzamas",
    "star": "zvaigzne",
    # The zvaigžņlielums by its international abbreviation, after the
    # number
    "magnitude": "{mag} mag",
    "search_prompt": "nosaukums vai kataloga ID",
    "search_none": "nekā ar šādu nosaukumu",
    "rises_at": "{name} lec plkst. {time}, virziens: {dir}",
    "never_rises": "{name} no šejienes nekad neuzlec",
    "search_jump": "vēlreiz enter, lai pārietu uz to brīdi",
    "tradition": "tradīcija",
}


# The peoples in the genitive plural, which stands before a noun as it
# is ("ķīniešu zvaigznāji"); the Blackfoot as lv.wikipedia's "Siksiki"
# names them; the proper names stay as they are
SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "Baltkrievu",
    "blackfoot": "Siksiku",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Ķīniešu",
    "chinese-modern": "Mūsdienu ķīniešu",
    "hawaiian": "Havajiešu",
    "indian": "Indijas vēdu",
    "japanese": "Japāņu Mēness stacijas",
    "mandar": "Mandar",
    "maori": "Maoru",
    "mongolian": "Mongoļu",
    "norse": "Senskandināvu",
    "romanian": "Rumāņu",
    "ruelle": "Ruelle",
    "sami": "Sāmu",
    "siberian": "Sibīrijas",
    "tongan": "Tongiešu",
    "tukano": "Tukano",
    "snt": "Rietumu (Sky & Telescope)",
    "rey": "Rietumu (H.A.Rey)",
}


# In lower case, as lv.wikipedia's "Hanuka" and "Pesahs" write kisļevs,
# tevets and nisans; tišrejs as its "Sukots" writes it, and adars as its
# "Purims".  The months no Latvian page names take the same
# transcription.  A date names the month in the nominative.  The two
# Adars of a leap year are counted as the file counts the two rabī,
# "1. adars" and "2. adars", spelled out inside a date; "adars II" lost
# its last letter in the month grid's corner and read as "adars I".
HEBREW_MONTHS = {
    "nisan": "nisans",
    "iyar": "ijars",
    "sivan": "sivans",
    "tammuz": "tamuzs",
    "av": "avs",
    "elul": "eluls",
    "tishrei": "tišrejs",
    "cheshvan": "hešvans",
    "kislev": "kisļevs",
    "tevet": "tevets",
    "shevat": "ševats",
    "adar": "adars",
    "adar_2": "2. adars",
    "adar_2_in_date": "otrais adars",
    "adar_1": "1. adars",
    "adar_1_in_date": "pirmais adars",
}


# lv.wikipedia's titles, and the names its "Jūdaisms" navigation box
# gives: Roš Hašana, Salīdzināšanas diena, Sukots, Hanuka, Purims,
# Pesahs, and 9. avs for Tisha B'Av; Šavuots as its "Vasarsvētki" writes
# it.  Shemini Atzeret, Simchat Torah and Tu BiShvat have no Latvian
# page and take the Latvian transcription.
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roš Hašana",
    "yom_kippur": "Salīdzināšanas diena",
    "sukkot": "Sukots",
    "shemini_atzeret": "Šmini Aceret",
    "simchat_torah": "Simhat Tora",
    "shemini_atzeret_simchat_torah": "Šmini Aceret / Simhat Tora",
    "hanukkah": "Hanuka",
    "tu_bishvat": "Tu bišvat",
    "purim": "Purims",
    "pesach": "Pesahs",
    "shavuot": "Šavuots",
    "tisha_bav": "9. avs",
}


CLI = {
    "or_two": "{first} vai {last}",
    "or_more": "{rest} vai {last}",

    # The usage screen
    "usage_description": ("linecast {version} — laikapstākļi, saules gaisma, Mēness, debesis, "
                          "plūdmaiņas, radars un kartes terminālim"),
    "section_commands": "komandas",
    "section_settings": "iestatījumi (bez vērtības parāda, ar vērtību saglabā)",
    "section_housekeeping": "uzturēšana",
    # Kuldīga stands in for Québec
    "usage_epilog": ("Vienai palaišanai iestatījuma vietā der opcija: --location \"Kuldīga\" "
                     "vai 41.88,-87.63, --lang fr, --imperial, --24h. Ar --help jebkura "
                     "komanda parāda savas opcijas."),
    "moon_tonight": "{icon} {name}, {percent} apgaismots",
    "blurb_weather": "Laiks tagad, temperatūras līkne, prognoze, brīdinājumi",
    "blurb_sunshine": "Saules loks no ausmas līdz krēslai vai viss gads",
    "blurb_moon": "Mēness, kāds tas ir šonakt, lēkts, riets un kalendārs",
    "blurb_sky": "Zvaigznes, planētas un Piena Ceļš jūsu debesīs",
    "blurb_tides": "Plūdmaiņas no tuvākās stacijas, citur no globālā modeļa",
    "blurb_radar": "Laikapstākļu radars uz kartes: pēdējā stunda un nākamā",
    "blurb_maps": "Ielu kartes, ēnots reljefs un maršruti",
    "blurb_link": "Īsās komandas weather, moon, … blakus linecast",
    "blurb_doctor": "Faili, termināļa iespējas un pakalpojumu pieejamība",
    "blurb_completion": "Čaulas pabeigšanas skripts bash, zsh, fish vai nushell",
    "blurb_location": "Fiksēta vieta, nevis tā, ko norāda jūsu IP adrese",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: vēja ātruma mērvienība neatkarīgi no citām",
    "blurb_clock": "12 stundu vai 24 stundu",
    "blurb_week": "{choices}: nedēļas sākums Mēness mēneša skatā",
    "blurb_dewpoint": "{choices}: rasas punkts kā blāva līnija aiz stundu temperatūras līknes",
    "blurb_dates": "{choices}, datumu rakstībai (persiešu valodā noklusējums ir solar-hijri)",
    "blurb_digits": ("latin (0-9) vai native, skaitļu rakstībai (persiešu valodā noklusējums ir "
                     "native, ۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: tradicionālais kalendārs Mēness skatā",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong un vēl septiņpadsmit vai none: "
                      "kuras tradīcijas zvaigznājus zīmē debesis"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili vai none: stundas, "
                    "kurās sunshine rāda dienu"),

    # argparse's own words
    "argparse_usage": "lietojums: ",
    "argparse_options": "opcijas",
    "argparse_positionals": "pozicionālie argumenti",
    "argparse_error": "{prog}: kļūda: {message}",

    # The flags every command shares
    "help_flag": "parādīt šo palīdzības ziņojumu un iziet",
    "version_flag": "parādīt programmas versiju un iziet",
    "debug_flag": "rādīt diagnostikas informāciju stderr",

    # A view's --help
    "view_epilog": "Interaktīvajā skatā nospiediet ?, lai redzētu vadību; Esc aizver palīdzību.",
    "group_units_clock_language": "mērvienības, pulkstenis un valoda",
    "group_units_language": "mērvienības un valoda",
    "group_clock_language": "pulkstenis un valoda",
    "group_language": "valoda",
    "group_icons_colors": "ikonas un krāsas",
    "group_output": "izvade",
    "group_other": "citas",

    # The flags most views share
    "location_help": "atrašanās vieta kā 'lat,lng' vai vietas nosaukums",
    "celsius_help": "temperatūra Celsija grādos neatkarīgi no citām mērvienībām",
    "fahrenheit_help": "temperatūra Fārenheita grādos neatkarīgi no citām mērvienībām",
    "kn_knots": "kn (mezgli)",
    "wind_units_help": ("{choices}\nVēja ātrums šajā mērvienībā neatkarīgi no citām. "
                        "Noklusējums: mph ar imperiālajām mērvienībām; ar metriskajām m/s "
                        "valodās, kuru prognozes to lieto, citādi km/h; 'linecast wind' "
                        "saglabā izvēli"),
    "clock_24_help": "24 stundu pulkstenis",
    "clock_12_help": "12 stundu pulkstenis",
    "lang_help": ("{codes}; vai reģionālais variants: {variants}\nValoda, kurā runā linecast. "
                  "Noklusējums: termināļa valoda; 'linecast language' saglabā izvēli"),
    "icons_help": ("Nerd Font glifi, standarta emocijzīmes vai vienkāršs Unicode. Noklusējums: "
                   "tas, ko terminālis spēj parādīt; 'linecast icons' saglabā izvēli"),
    "classic_colors_help": "fiksēta palete, nevis termināļa krāsām pielāgota",
    "print_help": "izdrukāt vienreiz, nevis atvērt interaktīvo skatu",
    "width_help": ("attēlojuma platums šūnās vai procentos no termināļa, piem., 80 vai 50% "
                   "(nozīmē --print)"),
    "height_help": ("attēlojuma augstums šūnās vai procentos no termināļa, piem., 24 vai 50% "
                    "(nozīmē --print)"),
    "oneline_help": "viena rinda statusa joslai vai uzvednei",
    "prose_help": "izdrukāt prognozi vārdos; kopā ar --oneline seko tai",
    "json_help": "mašīnlasāma JSON izvade (nozīmē --print)",
    "search_help": "meklēt vietu un iziet",

    # Errors in the flags
    "zoom_invalid": "gaidīti grādi virs 0, saņemts {value}",
    "dimension_invalid": "gaidīts pozitīvs šūnu skaits vai procenti (0 < % <= 100)",
    "wind_units_invalid": "gaidīts {choices}, saņemts {value}",
    "flags_together": "{first} nevar lietot kopā ar {second}",
    "size_flags_together": "--width un --height nosaka skata izmēru; tos nevar lietot ar {flags}",
    "view_flag_refused_today": "{flag} nav {mode} izvades ({flag} ir skats; {mode} apraksta šodienu)",
    "view_flag_refused_now": ("{flag} nav {mode} izvades ({flag} ir skats; {mode} apraksta "
                              "pašreizējo brīdi)"),

    # weather --help
    "weather_metric_help": ("metriskās mērvienības: Celsija grādi, km/h (m/s valodās, kas to "
                            "lieto), mm"),
    "weather_imperial_help": "imperiālās mērvienības: Fārenheita grādi, mph, collas",
    "weather_temp_range_help": ("temperatūras grafika skala: šejienes tipisks gads (climate), tikai "
                                "šī prognoze (forecast) vai no -40 līdz 50 °C (world). "
                                "Noklusējums: auto, kas ir climate, ja logs ir pietiekami augsts"),
    "weather_no_shading_help": "bez dienas un nakts ēnojuma aiz stundu grafika",
    "weather_dewpoint_help": "rasas punkts kā blāva līnija aiz stundu temperatūras līknes",
    "weather_year_help": ("atvērt gada skatu: maksimālā un minimālā temperatūra un nokrišņi "
                          "salīdzinājumā ar pēdējiem desmit gadiem (v pārslēdz prognozi / "
                          "mēnesi / gadu)"),
    "weather_month_help": ("atvērt šī mēneša stundu temperatūras (bultiņas pārlūko mēnešus; m "
                           "pārslēdz temperatūru / novirzi)"),
    "weather_month_departure_help": "atvērt šī mēneša novirzes no desmit gadu stundu vidējā",

    # tides --help
    "tides_metric_help": "augstums metros",
    "tides_imperial_help": "augstums pēdās",
    "tides_location_help": ("atrast tuvāko staciju pie 'lat,lng' vai vietas nosaukuma, nevis pie "
                            "jūsu atrašanās vietas"),
    "tides_station_help": "stacijas ID vai nosaukums (jebkurš avots)",
    "tides_search_help": "meklēt staciju un iziet; bez vaicājuma tas pats, kas --nearby",
    "tides_nearby_help": "uzskaitīt tuvākās plūdmaiņu stacijas un iziet",
    "tides_month_help": ("atvērt mēneša skatu: katras dienas plūdmaiņas savā rindā (v pārslēdz "
                         "skatus)"),
    "tides_year_help": ("atvērt gada skatu: prognozētās dienas amplitūdas un izmērītie "
                        "ekstrēmi, kur tie ir pieejami; vajadzīgs avots ar visa gada prognozēm"),
    "tides_makeup_help": ("atvērt to, kas virza plūdmaiņas: to cēloņus mēneša, gada un Mēness "
                          "ilgā cikla gaitā; vajadzīgs avots ar visa gada prognozēm"),

    # sunshine --help
    "sunshine_no_text_help": "paslēpt papildu tekstu, paturot vietu un pulksteni (t pārslēdz)",
    "sunshine_year_help": ("atvērt gada skatu: katra gada diena kā dienas un nakts debesu "
                           "stabiņš (v pārslēdz skatus)"),
    "sunshine_dst_help": ("gada skatā rādīt pulksteņa maiņas kā pakāpienus, katru dienu tās UTC "
                          "nobīdē (noklusējums: šodienas nobīde visu gadu)"),
    "sunshine_hours_help": ("{choices}\nRāda dienu kādas tradīcijas stundās. Lūgšanu laiki pēc "
                            "noteiktas konvencijas vai skolas, piemēram, islamic-mwl, ir "
                            "uzskaitīti 'linecast hours --help'. Noklusējums: jūsu valodas "
                            "stundas, ja tādas ir; 'linecast hours' saglabā izvēli"),

    # moon --help
    "moon_no_text_help": "paslēpt diska skata tekstu (t pārslēdz; kalendārs nemainās)",
    "moon_month_help": ("atvērt mēneša skatu: mēneša Mēness fāžu kalendārs (v pārslēdz "
                        "skatus)"),
    "moon_calendar_help": ("{choices}\nPievieno tradicionālu kalendāru un tā svētkus vai Old "
                           "Farmer's Almanac. Noklusējums: jūsu valodas kalendārs, ja tāds ir; "
                           "'linecast calendar' saglabā izvēli"),
    "moon_week_start_help": ("diena, ar kuru sākas nedēļa mēneša skatā. Noklusējums: tā, ko "
                             "lieto jūsu valsts kalendāri; 'linecast week' saglabā izvēli"),

    # sky --help
    "sky_facing_help": ("kurp skatīties: debess puse (N, NE, E, …) vai azimuts grādos "
                        "(noklusējums: Mēness, ja tas ir debesīs, citādi spoža planēta, citādi "
                        "dienvidi)"),
    "sky_at_help": ("atvērt debess objektu pēc nosaukuma vai kataloga ID (Vega, Jupiters, "
                    "Orions, M31), pietuvinātu tā, lai tas ietilptu"),
    "sky_fov_help": ("cik grādu debess ekrāna platumā, no 6 līdz 236 (noklusējums 110; "
                     "tālummaiņa skatā ar + un -)"),
    "sky_culture_help": ("{choices}\nZīmē citas tradīcijas zvaigznājus un zvaigžņu nosaukumus "
                         "IAU zvaigznāju vietā; c tos pārslēdz skatā. Noklusējums: jūsu valodas "
                         "debesis, ja tādas ir; 'linecast culture' saglabā izvēli"),

    # radar --help
    "radar_metric_help": ("metriskās mērvienības: Celsija grādi, km/h (m/s valodās, kas to "
                          "lieto), kilometri"),
    "radar_imperial_help": "imperiālās mērvienības: Fārenheita grādi, mph, jūdzes",
    "radar_zoom_help": "parādītie platuma grādi no augšas līdz apakšai (noklusējums 6)",
    "radar_theme_help": ("{choices}\nKrāsu skala, kurā zīmē lietu un sniegu; t to izvēlas "
                         "skatā. Noklusējums: terminal, skala no jūsu termināļa paletes"),
    "radar_layer_help": ("{choices}\nKo rāda karte: lietu un sniegu no radara vai satelītu "
                         "mākoņu mozaīku katru stundu; S tos pārslēdz skatā. Noklusējums: radar"),
    "radar_layers_help": ("{choices}\nPapildus: temperatūra kā tonējums un vējš kā bultiņas; 1 "
                          "un 2 tos ieslēdz un izslēdz skatā. Noklusējums: neviens"),
    "radar_source_help": ("librewxr, rainviewer vai iem (NEXRAD, tikai ASV): viens kadru avots, "
                          "nevis vietai izvēlētais, lai salīdzinātu, ko rāda katrs"),

    # maps --help
    "maps_metric_help": "metriskās mērvienības: kilometri un metri",
    "maps_imperial_help": "imperiālās mērvienības: jūdzes un pēdas",
    "maps_no_text_help": "paslēpt galveni un kājeni (t pārslēdz; f pārvalda uzrakstus)",
    "maps_zoom_help": ("parādītie platuma grādi no augšas līdz apakšai (noklusējums 0.05 ielu "
                       "skatā, 4 reljefa skatā)"),
    "maps_view_help": ("ielu karte, reljefs vai now: reljefa globuss ar dienasgaismu un "
                       "mākoņiem, kas lēni griežas, bez teksta un uzrakstiem (t, f, atstarpe pārslēdz). "
                       "Noklusējums: street"),
    "maps_to_help": "maršruts uz vietu vai 'lat,lng' no sākumpunkta",
    "maps_from_help": "maršruts no vietas vai 'lat,lng' (noklusējums: jūsu atrašanās vieta)",
    "maps_profile_help": "{choices}: kā veikt maršrutu (noklusējums car)",

    # linecast completion --help
    "completion_description": ("Izdrukāt čaulas pabeigšanas skriptu, kas aptver katru komandu, "
                               "opciju un īsos nosaukumus"),
    "completion_epilog": ("Bash un zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: saglabājiet skriptu mapē "
                          "~/.config/nushell/completions un ielādējiet to ar `use` no "
                          "config.nu; tas aptver tos īsos nosaukumus, ko `linecast link` līdz "
                          "tam ir izveidojis."),
    "completion_shell_help": "bash, zsh, fish vai nu (nushell)",
    "completion_unknown_shell": "linecast completion: nezināma čaula '{shell}'",
    "completion_shells": "Gaidīta viena no: {shells}",

    # linecast link
    "link_description": "Izveidot (vai noņemt) īsās komandas kā saites uz linecast",
    "link_dir_help": "kur likt saites (noklusējums: blakus linecast)",
    "link_remove_help": "noņemt šīs komandas izveidotās saites",
    "link_in": "mapē {directory}:",
    "link_linked": "{name}: saite uz linecast",
    "link_copied": "{name}: linecast kopija",
    "link_kept": "saites jau ir: {names}",
    "link_refused": ("{name}: šeit ir instalēts kas cits, tas atstāts neskarts (tā vietā alias "
                     "{name}='linecast {name}')"),
    "link_not_on_path": "{directory} nav jūsu PATH.",
    "link_removed": "noņemtas: {names}",
    "link_none_removed": "nav ko noņemt",
    "link_not_ours": "{name}: nav saite uz linecast, atstāts neskarts",
    "link_no_binary": ("linecast link vajadzīga instalētā linecast izpildāmā datne; palaidiet to "
                       "kā `linecast link`, nevis caur python -m."),
    "link_not_a_directory": "{directory} nav direktorijs.",
    "link_cannot_write": ("Nevar rakstīt mapē {directory}: {reason}. Ar --dir saites var likt "
                          "savā mapē, kas ir jūsu PATH, piemēram, ~/.local/bin."),

    # Errors a command ends with
    "unknown_command": "linecast: nezināma komanda '{command}'",
    "did_you_mean": "Vai domājāt '{command}'?",
    "run_help": "Palaidiet 'linecast --help', lai redzētu lietojumu.",
    "place_not_found": "Nav vietu, kas atbilst \"{query}\".",
    "place_off_planet": ("\"{query}\" nav uz šīs planētas: platums ir no -90 līdz 90, garums no "
                         "-180 līdz 180."),
    "search_failed": "Meklēšana neizdevās: {error}",
    "location_unknown": "Neizdevās noteikt atrašanās vietu.",
    "weather_unavailable": "Neizdevās iegūt laikapstākļu datus.",
    # "vai:" padded to the width of "Lietojums:"
    "search_usage_flag": "Lietojums: {prog} --location LAT,LNG",
    "search_usage_or": "      vai: linecast location set LAT,LNG",
    "search_usage": "Lietojums: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: nederīgs profils '{profile}' — izvēlieties {choices}",
    "maps_geocoder_unreachable": "maps: neizdevās sazināties ar ģeokodētāju opcijai {flag}",
    "radar_unknown_theme": "Nezināms radara motīvs \"{theme}\". Motīvi: {themes}.",
    "radar_unknown_layers": "Nezināms radara slānis \"{layers}\". Slāņi: temp, wind.",
    "radar_unknown_layer": "Nezināms radara slānis. Slāņi: radar, satellite.",
    "radar_unknown_source": "Nezināms radara avots. Avoti: librewxr, rainviewer, iem.",
    # {near} after a colon, so it stands as the sky names it
    "sky_not_a_direction": "nav virziens: {text}",
    "sky_not_found": "debesīs nav nekā ar nosaukumu {name}",
    "sky_not_found_near": "debesīs nav nekā ar nosaukumu {name}; vai domājāt: {near}?",
    "tides_no_station_matching": ("Nav staciju, kas atbilst \"{query}\". Izmēģiniet `linecast "
                                  "tides --nearby`, lai uzskaitītu tuvākās stacijas."),
    "tides_location_unknown": "Neizdevās noteikt atrašanās vietu plūdmaiņu stacijas meklēšanai.",
    "tides_no_station": ("100 jūras jūdžu attālumā nav plūdmaiņu stacijas, un globālais "
                         "plūdmaiņu modelis šo vietu neaptver (iekšzeme?)."),
    "tides_no_station_try": ("Izmēģiniet `linecast tides --nearby`, lai uzskaitītu tuvākās "
                             "stacijas, vai `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Plašākam staciju pārklājumam iestatiet LINECAST_TIDECHECK_KEY (bez "
                             "maksas vietnē tidecheck.com)."),
    "tides_view_unavailable": ("{flag} nav pieejams stacijai {station}: šim avotam nav visa gada "
                               "prognožu; izmēģiniet --month"),
    "tides_nearest": "Tuvākās plūdmaiņu stacijas:",
    "tides_more_stations": "... un vēl {n}",
    "tides_station_hint": "Lai skatītu kādu, lietojiet `linecast tides --station <id or name>`.",
    # A number ending in 1, but not 11, takes the singular
    "tidecheck_used": "TideCheck: šodien izmantoti {used} no {limit} bezmaksas pieprasījumiem (UTC)",
    "tidecheck_used_one": ("TideCheck: šodien izmantots {used} no {limit} bezmaksas "
                           "pieprasījumiem (UTC)"),
    "tidecheck_spent": ("TideCheck: šodien izmantoti visi {limit} bezmaksas pieprasījumi (UTC); "
                        "līdz atjaunošanai tikai kešatmiņā saglabātie rezultāti"),
    "tidecheck_sent": "TideCheck: šodien nosūtīti {used} pieprasījumi (UTC)",
    "tidecheck_sent_one": "TideCheck: šodien nosūtīts {used} pieprasījums (UTC)",

    # doctor --help
    "doctor_description": ("Parādīt, kur linecast glabā savus failus, ko tas redz no termināļa un "
                           "kuri pakalpojumi atbild"),
    "doctor_offline_help": "izlaist pakalpojumu pārbaudes",
    "doctor_json_help": "tas pats pārskats kā viens JSON objekts kļūdu ziņojumiem",

    # The settings commands
    "setting_fixed": "fiksēts",
    "setting_overridden": "Saglabāto iestatījumu ({saved}) aizstāj {source}.",
    "setting_run_to_fix": "Palaidiet {commands}, lai to fiksētu.",
    "setting_run_to_fix_one": "Palaidiet {commands}, lai fiksētu vienu no tiem.",
    "setting_run_auto_default": "Palaidiet '{command}', lai atgrieztos pie noklusējuma.",
    "setting_run_auto_again": "Palaidiet '{command}', lai atkal sekotu valodai.",
    "setting_run_auto_instead": "Palaidiet '{command}', lai tā vietā sekotu valodai.",
    "setting_help_show": "parādīt pašreizējo {name} iestatījumu (noklusējums)",
    "setting_help_auto_language": "notīrīt saglabāto iestatījumu un sekot valodai",
    "config_unsaved": "Neizdevās saglabāt iestatījumus failā {path}: {reason}",
    "config_unreadable": "to neizdevās nolasīt ({error}); izlabojiet vai izdzēsiet to un mēģiniet vēlreiz",
    "config_not_object": "tas nesatur JSON objektu; izlabojiet vai izdzēsiet to un mēģiniet vēlreiz",

    # linecast location; {label} after a colon, as it stands
    "location_description": "Parādīt vai iestatīt fiksētu atrašanās vietu, kas aizstāj IP ģeolokāciju",
    "location_help_set": "saglabāt fiksētu atrašanās vietu",
    "location_help_place": "vietas nosaukums vai 'lat,lng'",
    "location_help_auto": "notīrīt fiksēto vietu un lietot IP ģeolokāciju",
    "location_help_search": "uzskaitīt vietas, kas atbilst vaicājumam",
    "location_help_query": "vietas nosaukuma daļa",
    "location_auto_tag": "auto (IP ģeolokācija)",
    "location_run_auto": "Palaidiet 'linecast location auto', lai atgrieztos pie IP ģeolokācijas.",
    "location_set": "Atrašanās vieta iestatīta: {label} ({latlng})",
    "location_auto": "Atrašanās vieta iestatīta uz auto (IP ģeolokācija)",

    # linecast language
    "language_description": "Parādīt vai iestatīt valodu, kurā runā linecast",
    "language_help_action": ("parādīt pašreizējo valodu (noklusējums), saglabāt valodas kodu vai "
                             "auto, lai sekotu termināļa valodai"),
    "language_epilog": ("Valodas: {codes}; reģionālie varianti: {variants}. Der arī lokalizācijas "
                        "nosaukums (zh-TW ir zh-Hant, pt_BR ir pt), un cits divburtu kods tiek "
                        "saglabāts pakalpojumiem, kas tajā publicē (piemēram, Indijas "
                        "brīdinājumiem), bet viss pārējais paliek angliski."),
    "language_invalid": "'{value}' nav valodas kods; izvēlieties no {codes}",
    "language_unspoken": "linecast šo valodu nerunā, tāpēc angliski, izņemot to, kas pakalpojumam ir šajā valodā",
    "language_default": "noklusējums",
    "language_pick": "Palaidiet 'linecast language <code>', lai izvēlētos kādu no šīm:",
    "language_variants": "vai reģionālo variantu:",
    "language_run_auto": "Palaidiet 'linecast language auto', lai sekotu termināļa valodai.",
    "language_set": "Valoda iestatīta uz {code} ({name})",
    "language_auto_locale": "Valoda iestatīta uz auto ({code} {name}, no {source})",
    "language_auto_english": "Valoda iestatīta uz auto (angļu)",

    # linecast units
    "units_description": "Parādīt vai iestatīt vēlamās mērvienības",
    "units_help_metric": "Celsija grādi, km/h (dažās valodās m/s), mm un metri visur",
    "units_help_imperial": "Fārenheita grādi, mph, collas un pēdas visur",
    "units_help_auto": "notīrīt saglabātās mērvienības un lietot jūsu valsts mērvienības",
    "units_auto_unknown": "auto: valsts nav zināma, tāpēc metriskās",
    "units_set_metric": "Mērvienības iestatītas uz metric (Celsija grādi, km/h vai m/s, mm, metri)",
    "units_set_imperial": "Mērvienības iestatītas uz imperial (Fārenheita grādi, mph, collas, pēdas)",
    "units_auto": "Mērvienības iestatītas uz auto (metriskās; ASV imperiālās)",

    # linecast wind
    "wind_description": "Parādīt vai iestatīt vēja ātruma mērvienību laikapstākļos un radarā",
    "wind_help_kmh": "kilometri stundā neatkarīgi no citām mērvienībām",
    "wind_help_ms": "metri sekundē neatkarīgi no citām mērvienībām",
    "wind_help_mph": "jūdzes stundā neatkarīgi no citām mērvienībām",
    "wind_help_kn": "mezgli neatkarīgi no citām mērvienībām",
    "wind_help_auto": "notīrīt saglabāto vēja mērvienību un sekot mērvienībām un valodai",
    "wind_auto_tag": "auto: {units} mērvienības, {code}",
    "wind_set": "Vēja ātrums iestatīts uz {unit}",
    "wind_auto": "Vēja ātrums iestatīts uz auto (seko mērvienībām un valodai)",

    # linecast clock
    "clock_description": "Parādīt vai iestatīt vēlamo pulksteņa formātu (12 vai 24 stundu)",
    "clock_help_12": "12 stundu pulkstenis visur",
    "clock_help_24": "24 stundu pulkstenis visur",
    "clock_help_auto": "notīrīt saglabāto pulksteni un lietot jūsu valsts formātu",
    "clock_value": "{n} stundu",
    "clock_auto_unknown": "auto: valsts nav zināma, tāpēc 24 stundu",
    "clock_set": "Pulkstenis iestatīts uz {n} stundu formātu",
    "clock_auto": "Pulkstenis iestatīts uz auto (seko valstij)",

    # linecast week
    "week_description": "Parādīt vai iestatīt dienu, ar kuru sākas nedēļa Mēness mēneša skatā",
    "week_help_monday": "sākt nedēļu ar pirmdienu visur",
    "week_help_sunday": "sākt nedēļu ar svētdienu visur",
    "week_help_saturday": "sākt nedēļu ar sestdienu visur",
    "week_help_auto": "notīrīt saglabāto nedēļu un lietot jūsu valsts paradumu",
    "week_auto_unknown": "auto: valsts nav zināma, tāpēc monday",
    "week_set": "Nedēļas sākums iestatīts uz {week}",
    "week_auto": "Nedēļa iestatīta uz auto (seko valstij)",

    "dewpoint_description": "Parādīt vai iestatīt rasas punkta līniju stundu grafikā",
    "dewpoint_help_off": "bez rasas punkta līnijas stundu grafikā",
    "dewpoint_help_on": "rasas punkts kā blāva līnija aiz stundu temperatūras līknes",
    "dewpoint_help_auto": "notīrīt saglabāto iestatījumu (pēc noklusējuma off)",
    "dewpoint_set": "Rasas punkta līnija iestatīta uz {value}",
    "dewpoint_auto": "Rasas punkta līnija iestatīta uz auto (pēc noklusējuma off)",

    # linecast dates; Saules hidžra as lv.wikipedia's "Irānas kalendārs"
    # names Iran's civil calendar
    "dates_description": "Parādīt vai iestatīt kalendāru, kurā raksta datumus",
    "dates_help_gregorian": "Gregora kalendāra datumi visās valodās",
    "dates_help_solar_hijri": "Saules hidžras datumi, Irānas civilais kalendārs, visās valodās",
    "dates_auto_tag": "auto: solar-hijri ar --lang fa, citādi gregorian",
    "dates_set": "Datumi iestatīti uz {choice} kalendāru visās valodās",
    "dates_auto": "Datumi iestatīti uz auto (solar-hijri ar --lang fa, citādi gregorian)",

    # linecast digits
    "digits_description": "Parādīt vai iestatīt ciparus, kuros raksta skaitļus",
    "digits_help_latin": "0-9 visās valodās",
    "digits_help_native": ("valodas pašas cipari (persiešu valodā ۰-۹); valodas bez saviem "
                           "cipariem tas neietekmē"),
    "digits_auto_tag": "auto: valodas pašas cipari, ja tādi ir, citādi 0-9",
    "digits_set_latin": "Cipari iestatīti uz 0-9 visās valodās",
    "digits_set_native": "Cipari iestatīti uz katras valodas pašas cipariem, ja tādi ir",
    "digits_auto": "Cipari iestatīti uz auto (valodas pašas cipari, ja tādi ir, citādi 0-9)",

    # linecast icons
    "icons_description": "Parādīt vai iestatīt vēlamo ikonu kopu",
    "icons_help_nerd": "Nerd Font glifi visur (jūsu fontam jābūt Nerd Font)",
    "icons_help_emoji": "standarta emocijzīmes visur",
    "icons_help_plain": "vienkāršs Unicode visur",
    "icons_help_auto": "notīrīt saglabātās ikonas un noteikt tās pēc termināļa",
    "icons_detected": "Noteikts pēc termināļa; izvade caur konveijeru vienmēr ir plain.",
    "icons_set_nerd": "Ikonas iestatītas uz nerd (Nerd Font glifi)",
    "icons_set_emoji": "Ikonas iestatītas uz emoji (standarta emocijzīmes)",
    "icons_set_plain": "Ikonas iestatītas uz plain (vienkāršs Unicode)",
    "icons_auto": "Ikonas iestatītas uz auto (nosaka pēc termināļa)",

    # linecast calendar
    "calendar_description": "Parādīt vai iestatīt tradicionālo kalendāru Mēness skatā",
    "calendar_help_chinese": "农历 — mēneši no jaunmēnešiem pēc UTC+8",
    "calendar_help_japanese": "旧暦 — tie paši noteikumi pēc UTC+9",
    "calendar_help_korean": "음력 — tie paši noteikumi pēc UTC+9",
    "calendar_help_vietnamese": "âm lịch — tie paši noteikumi pēc UTC+7",
    "calendar_help_thai": "จันทรคติไทย — Suriyayart aritmētika ar วันพระ un svētkiem",
    "calendar_help_hawaiian": ("Kaulana Mahina — naktis, skaitot no pirmā redzamā sirpja virs "
                               "Hawaiʻi"),
    "calendar_help_samoan": ("American Samoa — naktis, skaitot no pirmā redzamā sirpja virs Pago "
                             "Pago"),
    "calendar_help_chamorro": "Guam — naktis, skaitot no pirmā redzamā sirpja virs Hagåtña",
    "calendar_help_refaluwasch": "CNMI — tās pašas naktis ar CHamoru un Refaluwasch nosaukumiem kopā",
    "calendar_help_islamic": ("Umm al-Qura — hidžras datums pēc Saūda Arābijas civilā noteikuma, "
                              "ar ramadānu, Dzīru un Upurēšanas svētkiem un citām atzīmējamām "
                              "dienām"),
    "calendar_help_hebrew": ("Ebreju — datums pēc fiksētā kalendāra, ar Roš Hašanu, Pesahu un "
                             "citiem svētkiem"),
    "calendar_help_icelandic": ("Misseristal — vecā Islandes kalendāra vasaras un ziemas nedēļas, "
                                "tā mēneši no Harpa līdz Einmánuður, tā nosauktās dienas un "
                                "mēness nosaukumi"),
    "calendar_help_almanac": "Old Farmer's Almanac — dārzkopība pēc Mēness un solunārie periodi",
    "calendar_help_none": "bez kalendāra rindām neatkarīgi no valodas",
    "calendar_help_auto": "notīrīt saglabāto kalendāru un sekot valodai",
    "calendar_natural": ("chinese ar --lang zh, japanese ar ja, korean ar ko, vietnamese ar vi, "
                         "thai ar th, islamic ar fa vai ar, hebrew ar he, icelandic ar is; citādi "
                         "none"),
    "calendar_set_none": "Kalendārs izslēgts; Mēness panelī paliek tikai fāzes rindas",
    "calendar_set_lunisolar": ("Kalendārs iestatīts uz {choice}: Mēness skats visās valodās rāda "
                               "mēness kalendāra datumu, saules periodu un nākamos svētkus"),
    "calendar_set_hawaiian": ("Kalendārs iestatīts uz {choice}: Mēness skats visās valodās nosauc "
                              "katru nakti — pō mahina, tās anahulu un padomu"),
    "calendar_set_samoan": ("Kalendārs iestatīts uz {choice}: Mēness skats visās valodās nosauc "
                            "katru nakti pēc Amerikas Samoa mēness kalendāra — no Masina Fou līdz "
                            "Masina Maunā"),
    "calendar_set_chamorro": ("Kalendārs iestatīts uz {choice}: Mēness skats visās valodās nosauc "
                              "katru nakti pēc Guamas mēness kalendāra — no Sinahen Håcha līdz "
                              "Sinahi"),
    "calendar_set_refaluwasch": ("Kalendārs iestatīts uz {choice}: Mēness skats visās valodās "
                                 "nosauc katru nakti pēc CNMI mēness kalendāra, CHamoru nosaukumu "
                                 "ar Refaluwasch nosaukumu blakus"),
    "calendar_set_islamic": ("Kalendārs iestatīts uz {choice}: Mēness skats visās valodās rāda "
                             "hidžras datumu pēc Umm al-Qura kalendāra, nākamo mēnesi un nākamo "
                             "atzīmējamo dienu"),
    "calendar_set_hebrew": ("Kalendārs iestatīts uz {choice}: Mēness skats visās valodās rāda "
                            "ebreju kalendāra datumu, nākamo mēnesi un nākamos svētkus"),
    "calendar_set_icelandic": ("Kalendārs iestatīts uz {choice}: Mēness skats visās valodās rāda "
                               "vasaras vai ziemas nedēļu, mēnesi un vecā Islandes kalendāra "
                               "nosauktās dienas un mēness nosaukumus"),
    "calendar_set_thai": ("Kalendārs iestatīts uz {choice}: Mēness skats visās valodās rāda "
                          "mēness kalendāra datumu, nākamo วันพระ un nākamos svētkus"),
    "calendar_set_almanac": ("Kalendārs iestatīts uz {choice}: Mēness skats visās valodās rāda "
                             "Old Farmer's Almanac dārzkopības likumu un dienas solunāros periodus"),
    "calendar_auto": ("Kalendārs iestatīts uz auto (chinese ar --lang zh, japanese ar ja, korean "
                      "ar ko, vietnamese ar vi, thai ar th, islamic ar fa vai ar, hebrew ar he, "
                      "icelandic ar is; citādi none)"),

    # linecast hours; {name}, the body's English name, after a colon
    "hours_description": "Parādīt vai iestatīt stundu sistēmu, kurā sunshine rāda dienu",
    "hours_help_halachic": ("zmanim pēc Gr\"a: no saullēkta līdz saulrietam divpadsmit daļās, ar "
                            "dienas atzīmēm"),
    "hours_help_halachic_mga": ("zmanim pēc Magen Avraham: no alot līdz tzeit, septiņdesmit divas "
                                "minūtes katrā pusē"),
    "hours_help_roman": "divpadsmit horae dienā, četras vigiliae naktī",
    "hours_help_japanese": "不定時法 — seši koku dienā un seši naktī, pēc Edo zvaniem",
    "hours_help_islamic": ("lūgšanu laiki no Fajr līdz Isha pēc valsts konvencijas un gavēnis "
                           "ramadānā"),
    "hours_help_islamic_hanafi": "tas pats ar Hanafi skolas Asr",
    "hours_help_islamic_shafii": "tas pats ar Shafi'i skolas Asr",
    "hours_help_method": "konvencija: {name}",
    "hours_help_swahili": ("svahili laiks: saa 1 asubuhi ir septiņos, saa 1 usiku ir septiņos "
                           "vakarā"),
    "hours_help_none": "bez stundām neatkarīgi no valodas",
    "hours_help_auto": "notīrīt saglabātās stundas un sekot valodai",
    "hours_natural": "swahili ar --lang sw, citādi none",
    "hours_run_to_choose": "Palaidiet {commands}, lai rādītu dienu kādā no tām.",
    "hours_run_auto": "Palaidiet '{command}', lai notīrītu iestatījumu.",
    "hours_set_none": "Stundas izslēgtas; sunshine rāda parasto pulksteni",
    "hours_set_halachic": ("Stundas iestatītas uz {choice}: sunshine rāda dienas zmanim pēc Gr\"a: "
                           "divpadsmit stundas no saullēkta līdz saulrietam un dienas atzīmes no "
                           "alot līdz tzeit"),
    "hours_set_halachic_mga": ("Stundas iestatītas uz {choice}: sunshine rāda dienas zmanim pēc "
                               "Magen Avraham: divpadsmit stundas no alot līdz tzeit, septiņdesmit "
                               "divas minūtes katrā Saules pusē"),
    "hours_set_roman": ("Stundas iestatītas uz {choice}: sunshine rāda dienu romiešu stundās: "
                        "divpadsmit dienas horae un četras nakts vigiliae"),
    "hours_set_japanese": ("Stundas iestatītas uz {choice}: sunshine rāda dienu Edo stundās: seši "
                           "dienas un seši nakts koku, no 明六つ līdz 暮六つ, kā tos sita Edo "
                           "zvani"),
    "hours_set_islamic": ("Stundas iestatītas uz {choice}: sunshine rāda dienu lūgšanu laikos no "
                          "Fajr līdz Isha pēc valsts konvencijas un gavēni ramadānā"),
    "hours_set_swahili": ("Stundas iestatītas uz {choice}: sunshine rāda dienu svahili laikā: "
                          "divpadsmit stundas no sešiem rītā un divpadsmit no sešiem vakarā, saa 1 "
                          "asubuhi ir septiņos"),
    "hours_set_islamic_hanafi": ("Stundas iestatītas uz {choice}: sunshine rāda dienu lūgšanu "
                                 "laikos ar Hanafi skolas vēlāko Asr"),
    "hours_set_islamic_shafii": ("Stundas iestatītas uz {choice}: sunshine rāda dienu lūgšanu "
                                 "laikos ar Shafi'i skolas Asr neatkarīgi no valsts"),
    "hours_set_method": ("Stundas iestatītas uz {choice}: sunshine rāda dienu lūgšanu laikos "
                         "neatkarīgi no valsts; konvencija: {name}"),
    "hours_auto": "Stundas iestatītas uz auto (swahili ar --lang sw, citādi none)",

    # linecast culture; {title} in brackets, as SKY_CULTURES gives it
    "culture_description": ("Parādīt vai iestatīt zvaigžņu kultūru, ko zīmē komanda sky: kuras "
                            "tradīcijas zvaigznājus un zvaigžņu nosaukumus tā lieto"),
    "culture_help_none": "IAU debesis neatkarīgi no valodas",
    "culture_help_auto": "notīrīt saglabāto kultūru un sekot valodai",
    "culture_natural": "chinese ar --lang zh; citādi IAU debesis",
    "culture_run_to_fix": ("Palaidiet 'linecast culture NAME', lai fiksētu kādu; 'linecast culture "
                           "--help' tās uzskaita."),
    "culture_set_none": "Kultūra izslēgta; debesīs paliek IAU zvaigznāji un nosaukumi",
    "culture_set": ("Kultūra iestatīta uz {choice} ({title}): debesis visās valodās zīmē tās "
                    "zvaigznājus un zvaigžņu nosaukumus"),
    "culture_auto": "Kultūra iestatīta uz auto (chinese ar --lang zh; citādi IAU debesis)",
}


DOCTOR = {
    "paths": "ceļi",
    "terminal": "terminālis",
    "preferences": "izvēles",
    "environment": "vide",
    "providers": "pakalpojumi",
    "version": "versija",
    "platform": "platforma",
    "install": "instalācija",
    "settings": "iestatījumi",
    "cache": "kešatmiņa",
    "map_tiles": "kartes",
    "color": "krāsas",
    "size": "izmērs",
    "icons": "ikonas",
    "glyph_check": "glifu pārbaude",
    "glyph_width": "glifu platums",
    "theme": "motīvs",
    "right_to_left": "teksta virziens",
    "script_check": "rakstu pārbaude",
    "units": "mērvienības",
    "wind": "vējš",
    "clock": "pulkstenis",
    "dewpoint": "rasas punkts",
    "week": "nedēļa",
    "dates": "datumi",
    "digits": "cipari",
    "location": "vieta",
    "language": "valoda",
    "calendar": "kalendārs",
    "culture": "kultūra",
    "hours": "stundas",
    "install_temporary": "pagaidu (get.sh); `pip install linecast`, lai to paturētu",
    "settings_exists": "ir; {keys}",
    "settings_ignored": "{name} (ignorēts)",
    "settings_no_keys": "nav atslēgu",
    "not_created": "vēl nav izveidots",
    "cache_exists": "ir; {count} faili, {size}",
    "cache_exists_one": "ir; {count} fails, {size}",
    "more_than": "vairāk nekā {count}",
    "cache_writable": "rakstāms",
    "cache_not_writable": "NAV rakstāms ({reason})",
    "map_tiles_size": "{size} no tā (ierobežojums {cap}, tīra, kad sākas maps)",
    "cache_legacy": "vecā atrašanās vieta; ~/Library/Caches/linecast stāsies tās vietā, kad šī būs izdzēsta",
    "size_unknown": "nav zināms (nav terminālis)",
    "unset": "nav iestatīts",
    "set": "iestatīts",
    "not_tty": "stdout nav tty",
    "theme_classic": "fiksēta palete (--classic-colors)",
    "theme_probed": "termināļa palete (noskaidrota)",
    "theme_not_tty": "fiksēta palete (nav noskaidrota: stdout nav tty)",
    "theme_no_answer": "fiksēta palete (terminālis neatbildēja uz vaicājumu)",
    "theme_tmux": "{name} iekšienē; termināļa paletes pārsūtīšanai vajadzīgs tmux 3.6 vai jaunāks",
    "icons_nerd": "nerd font (šajā terminālī glifi ir iekļauti)",
    "icons_emoji": "emoji (interaktīvs terminālis; palaidiet 'linecast icons nerd', ja jūsu fonts ir Nerd Font)",
    "icons_plain_not_tty": "plain (stdout nav tty)",
    "icons_plain_console": ("plain (nav zināms, ka šī konsole zīmē emocijzīmes; 'linecast icons' "
                            "izvēlas kopu)"),
    "glyphs_measured": "paša termināļa atbildes",
    "glyphs_assumed": "pieņemts; terminālis neatbildēja uz vaicājumu",
    "bidi_off": "nav sakārtots (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminālis (LINECAST_BIDI=terminal) sakārto katru daļu un savieno "
                          "burtus, bet izkārtojumu veido linecast"),
    "bidi_terminal_known": ("{terminal} sakārto katru daļu un savieno burtus, bet izkārtojumu "
                            "veido linecast"),
    "bidi_misplaces": ("{terminal} zīmē to, kas seko tekstam no labās uz kreiso, pārāk tālu pa "
                       "labi, un linecast to nevar labot: persiešu, arābu vai ivrita tekstam "
                       "lietojiet citu termināli"),
    "bidi_reads_backwards": ("ja persiešu, arābu vai ivrita teksts lasās otrādi, termināļa paša "
                             "bidi attēlošana ir izslēgta: iestatiet LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast sakārto un savieno burtus un lūdz termināli tos zīmēt tā, kā tie "
                      "nosūtīti"),
    "bidi_tmux": ("tmux iekšienē pieprasījums sasniedz ārējo termināli tikai ar 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "plūdmaiņas {units} ({source})",
    "location_auto": "auto (IP ģeolokācija)",
    "nothing_set": "nekas nav iestatīts",
    "providers_skipped": "izlaists (--offline)",
}
