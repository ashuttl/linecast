"""Lithuanian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

The weather's words are the Lithuanian Hydrometeorological Service's
(LHMT, meteo.lt), as its forecasts and its open data's condition names
give them: giedra, mažai debesuota, debesuota su pragiedruliais,
debesuota, apsiniaukę; nedidelis, smarkus; trumpas lietus for showers;
lijundra for freezing rain; juntamoji temperatūra, vėjo gūsiai,
debesuotumas; wind in metres per second and the compass by Lithuanian
letters (Š, R, P, V).  Terms LHMT does not list come from Lithuanian
Wikipedia (dulksna, sniego grūdai, šarma).  The command line speaks as
Lithuanian software does: the infinitive for what a person tells the
program (rodyti, išsaugoti), the polite plural for what it tells them
(Paleiskite, Bandykite dar kartą).  Lithuanian verbs do not change for
number in the third person, so the forecast's templates make the
precipitation their subject and agree with nothing else; a time is said
before the verb ("Apie 15 val. lietus baigsis"), so a sentence never
ends on the abbreviation's full stop.
"""


LANGUAGE_NAME = "Lietuvių"


SETTINGS = {
    "decimal": ",",
    # Lithuanian sets the percent sign off with a space: "40 %"
    "percent": "{n} %",
    "plural": "lithuanian",
    # LHMT gives the wind in metres per second
    "metric_wind": "m/s",
    # The months' first letters would repeat (birželis, balandis;
    # rugpjūtis, rugsėjis), so a narrow axis is numbered
    "numeric_month_axis": True,
}


# CLDR's stand-alone abbreviations, as Lithuanian calendars print them
DAY_NAMES = ["Pr", "An", "Tr", "Kt", "Pn", "Št", "Sk"]


FULL_DAY_NAMES = ["pirmadienis", "antradienis", "trečiadienis", "ketvirtadienis",
                  "penktadienis", "šeštadienis", "sekmadienis"]


# CLDR's abbreviations, which stand for the genitive a date takes
# ("lapkr. 29 d.") as well as the name
MONTHS = ["saus.", "vas.", "kov.", "bal.", "geg.", "birž.",
          "liep.", "rugp.", "rugs.", "spal.", "lapkr.", "gruod."]
# The nominative, for a month heading a calendar: "2026 m. lapkritis"
FULL_MONTHS = ["sausis", "vasaris", "kovas", "balandis", "gegužė", "birželis",
               "liepa", "rugpjūtis", "rugsėjis", "spalis", "lapkritis", "gruodis"]


# A date runs from the year, as Lithuanian writes it: "lapkr. 29 d.",
# and with the year "2026 m. lapkr. 29 d." (moon/i18n.py)
MONTH_DAY = "{month} {day} d."


# As Lithuanian Wikipedia's "Iraniečių kalendorius" lists them, in lower
# case as Lithuanian writes every month; a date takes the genitive
SOLAR_HIJRI_MONTHS = {
    "farvardin": "farvardinas",
    "ordibehesht": "ordibeštas",
    "khordad": "chordadas",
    "tir": "tira",
    "mordad": "mordadas",
    "shahrivar": "šachrivaras",
    "mehr": "mechras",
    "aban": "abanas",
    "azar": "azaras",
    "dey": "dei",
    "bahman": "bachmanas",
    "esfand": "esfandas",
    "farvardin_in_date": "farvardino",
    "ordibehesht_in_date": "ordibešto",
    "khordad_in_date": "chordado",
    "tir_in_date": "tiros",
    "mordad_in_date": "mordado",
    "shahrivar_in_date": "šachrivaro",
    "mehr_in_date": "mechro",
    "aban_in_date": "abano",
    "azar_in_date": "azaro",
    "bahman_in_date": "bachmano",
    "esfand_in_date": "esfando",
}


# The four main phases are VLE's ("Mėnulio fazė"): jaunatis, priešpilnis,
# pilnatis, delčia.  It leaves the phases between them unnamed; these
# say what the Moon is doing, as the Russian file's do
MOON_PHASES = ["Jaunatis", "Augantis pjautuvas", "Priešpilnis", "Augantis Mėnulis",
               "Pilnatis", "Dylantis Mėnulis", "Delčia", "Dylantis pjautuvas"]


HELP = {
    "settings": "nustatymai",
    "save_settings": "Išsaugoti pakeitimus",
    "unsaved": "neišsaugota",
    "saved": "išsaugota",
    "settings_saved": "Išsaugota kaip numatytieji.",
    "hint_colors": "spalvos",
    "hint_mode": "režimas",
    "hint_view": "keisti rodinį",
    "weather_views": "prognozė / mėnuo / metai",
    "month_colors": "temperatūra / nuokrypis nuo vidurkio",
    "history_refresh": "atnaujinti valandinę istoriją",
    "hint_help": "pagalba",
    "key_wheel": "ratukas",
    "key_space": "tarpas",
    "key_hover": "žymeklis",
    "key_click": "spustelėti",
    "key_drag": "vilkti",
    "key_enter": "enter",
    "forecast": "naršyti prognozę",
    "now": "grįžti į dabartį",
    "alert": "skaityti įspėjimą",
    "radar_hover": "įspėjimai, temperatūra ir vėjas",
    "browser": "atverti įspėjimą naršyklėje",
    "refresh": "atnaujinti prognozę",
    "time30": "pastumti laiką 30 minučių",
    "time15": "pastumti laiką 15 minučių",
    "year": "dienos / metų rodinys",
    "bar_colors": "stulpelių spalvos",
    "sun_times": "saulėtekio ir saulėlydžio laikas",
    "turn_moon": "pasukti Mėnulį",
    "hide_text": "slėpti / rodyti tekstą",
    "calendar": "disko / kalendoriaus rodinys",
    "months": "keisti mėnesį",
    "years": "keisti metus",
    "days": "keisti dieną",
    "ends": "pradžia / pabaiga",
    "tide_views": "dienos / mėnesio / metų / sudėties rodinys",
    "tide_views_no_year": "dienos / mėnesio rodinys",
    "tide_times": "vanduo tą valandą",
    "moon_times": "fazė, tekėjimo ir laidos laikas",
    "day": "atverti dieną disko rodinyje",
    "look": "apsidairyti",
    "target": "eiti prie objekto; dar kartą – prie jo tekėjimo",
    "figures": "žvaigždynų figūros / pavadinimai",
    "cultures": "dangaus tradicijos",
    "calendars": "tradiciniai kalendoriai",
    "play_time": "laiko eiga: valanda / diena / savaitė per sekundę",
    "compass": "žiūrėti į Š, ŠR, R, PR, P, PV, V, ŠV",
    "zenith": "žiūrėti tiesiai aukštyn",
    "moon": "žiūrėti į Mėnulį, kai jis virš horizonto",
    "frames": "kadrai po vieną ir pauzė",
    "play": "leisti / pauzė (pauzė grąžina į dabartį)",
    "temperature": "temperatūros sluoksnis",
    "wind": "vėjo sluoksnis",
    "alerts": "įspėjimų sluoksnis",
    "theme": "pasirinkti temą",
    "satellite": "radaras / palydovas",
    "help_title": "klavišai",
    "help_close": "esc užverti",
    "help_pan": "slinkti",
    "help_hover": "atpažinti",
    "help_zoom": "mastelis",
    "help_search": "ieškoti",
    "help_keys": "šis sąrašas",
    "help_quit": "išeiti",
}


WEATHER = {
    "month_temperature": "Valandinė temperatūra",
    # {span} is the years, "2016–2025": "nuo 2016–2025 m. valandinio vidurkio"
    "month_departure": "Nuokrypis nuo {span} m. valandinio vidurkio",
    "month_from_average": "{value} nuo vidurkio",
    "month_at_average": "vidurkis",
    "month_estimate": "Naujausias modelio įvertis",
    "month_repeat": "Pasikartojanti valanda: abiejų matavimų vidurkis",
    # The counts after a colon, so no noun has to agree with them
    "month_small": "Šiam rodiniui reikia bent tiek stulpelių ir eilučių: {cols} × {rows}.",
    "month_loading": "Įkeliama valandinė istorija…",
    "month_unavailable": "Valandinė istorija nepasiekiama.",
    "month_partial": "Dalis valandinės istorijos nepasiekiama.",
    "month_average": "Vidurkis: ta pati valanda, datos ±7 dienos, dešimt metų.",
    "month_rows": "Žemame terminale dvi dienos vienoje eilutėje; užvedus žymeklį matyti abi.",
    "month_missing": "Trūkstamos valandos lieka tuščios; pasikartojančios suvidurkinamos.",
    "month_extremes": "Dešinysis stulpelis: žemiausia ir aukščiausia valandinė reikšmė eilutėje.",
    "today": "Šiandien",
    "today_short": "Šiand.",
    # {day} is a weekday or a date, which stands in brackets as it is
    "forecast_stale": "Prognozė pasenusi ({day}); naujesnės gauti nepavyko.",
    "forecast_stale_at": "Prognozė pasenusi ({day}); {time} naujesnės gauti nepavyko.",
    "forecast_fetching": "Gaunama naujesnė prognozė…",
    "loading": "Įkeliama",
    "alerts_unavailable": "Nepavyko patikrinti įspėjimų.",
    "alerts_stale": "Įspėjimai: {when}; naujesnių patikrinti nepavyko.",
    "retry_run": "Paleiskite dar kartą, kad bandytumėte iš naujo.",
    "retry_key": "Paspauskite r, kad bandytumėte iš naujo.",
    "credit_forecast": "Orų duomenys: {source}",
    "credit_alerts": "Įspėjimai: {source}",
    "credit_current": "Dabartiniai orai: {source}",
    "credit_observed": "Stebėta {time}: {place}, už {distance}",
    "metric_unit_sep": " ",
    "precip_inch": "″",
    "metric_unit_sep_prose": " ",
    "precip_inch_prose": "{n} col.",
    # LHMT's juntamoji temperatūra
    "feels": "juntama",
    "wind": "Vėjas",
    "gusts": "gūsiai",
    # LHMT's (santykinis oro) drėgnis
    "humidity": "Drėgnis",
    "chance": "tikimybė {p}",
    # {what} is the precipitation in the genitive, as WEATHER's snow,
    # rain and mixed_precip give it: "lietaus tikimybė 40 %"
    "chance_of": "{what} tikimybė {p}",
    "amount_between": "{amount} nuo {a} iki {b}",
    "amount_all_day": "{amount} visą dieną",
    # LHMT's debesuotumas
    "cloud": "Debesuotumas {p}",
    "heaviest_around": "smarkiausiai apie {time}",
    "dew_pt": "Rasos taškas",
    "uv": "UV",
    "aqi": "AQI",
    "until": "iki {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line, in LHMT's juntamoji temperatūra
    "feels_humid": "Dėl drėgmės juntamoji temperatūra aukštesnė",
    "feels_sun": "Dėl saulės juntamoji temperatūra aukštesnė",
    "feels_wind": "Dėl vėjo juntamoji temperatūra žemesnė",
    "feels_dry": "Dėl sauso oro juntamoji temperatūra žemesnė",
    # Comparative line.  A forecaster says it with the adverb, "Rytoj bus
    # 4° šilčiau nei šiandien", which agrees with nothing; {ref_day} is
    # vakar or šiandien.
    "degrees": "{n}°",
    "same_temp": "panašiai kaip {ref_day}",
    "bit_warmer": "šiek tiek šilčiau nei {ref_day}",
    "bit_cooler": "šiek tiek vėsiau nei {ref_day}",
    "warmer": "šilčiau nei {ref_day}",
    "cooler": "vėsiau nei {ref_day}",
    "much_warmer": "gerokai šilčiau nei {ref_day}",
    "much_cooler": "gerokai vėsiau nei {ref_day}",
    "warmer_by": "{diff} šilčiau nei {ref_day}",
    "cooler_by": "{diff} vėsiau nei {ref_day}",
    "today_subj": "Šiandien",
    "tomorrow_subj": "Rytoj",
    "yesterday": "vakar",
    "today_ref": "šiandien",
    "will_be": "{subject} bus {comparison}",
    "will_be_then": "Bus {comparison}",
    "high_up_to": "{time} temperatūra pakils iki {temp}",
    "high_only_up_to": "{time} temperatūra pakils tik iki {temp}",
    "highs_warmer": "{day} atšils",
    "highs_cooler": "{day} atvės",
    "highs_much_warmer": "{day} gerokai atšils",
    "highs_much_cooler": "{day} gerokai atvės",
    "highs_then_cooler": "{change}, o {then} vėl atvės",
    "highs_then_warmer": "{change}, o {then} vėl atšils",
    # Precipitation line.  What falls is the subject, in the nominative,
    # and the verb is the same for one and many ("lietus baigsis",
    # "sniego grūdai baigsis").  What it turns into begins ("prasidės
    # trumpas lietus"), and what comes after it follows a dash, as LHMT's
    # "naktį lietus, dieną – šlapdriba".  The time goes before the verb.
    "ending": "{time} {desc} baigsis",
    "continuing": "{desc} tęsis visą dieną",
    "ending_becoming": "Dabar {desc}, {peak_time} prasidės {peak}, o {time} krituliai baigsis",
    "continuing_becoming": "Dabar {desc}, {peak_time} prasidės {peak}, krituliai tęsis visą dieną",
    "starting": "{time} tikriausiai prasidės {desc}",
    "starting_becoming": "{time} tikriausiai prasidės {desc}, o {peak_time} – {peak}",
    "starting_span": "{time} tikriausiai bus {desc}",
    "starting_span_becoming": "{time} tikriausiai bus {desc}, o {peak_time} – {peak}",
    "starting_span_heavier": "{time} tikriausiai bus {desc}, {peak_time} krituliai sustiprės",
    "starting_chance": "{time} gali prasidėti {desc}",
    "starting_chance_becoming": "{time} gali prasidėti {desc}, o {peak_time} – {peak}",
    "starting_sure": "{time} prasidės {desc}",
    "starting_sure_becoming": "{time} prasidės {desc}, o {peak_time} – {peak}",
    "continuing_night": "{desc} tęsis visą naktį",
    "continuing_night_becoming": ("Dabar {desc}, {peak_time} prasidės {peak}, krituliai tęsis "
                                  "visą naktį"),
    # Rain that only turns heavy is the same rain, harder
    "ending_heavier": "Dabar {desc}, {peak_time} krituliai sustiprės, o {time} baigsis",
    "continuing_heavier": "Dabar {desc}, {peak_time} krituliai sustiprės ir tęsis visą dieną",
    "continuing_night_heavier": "Dabar {desc}, {peak_time} krituliai sustiprės ir tęsis visą naktį",
    "starting_heavier": "{time} tikriausiai prasidės {desc}, {peak_time} krituliai sustiprės",
    "starting_chance_heavier": "{time} gali prasidėti {desc}, {peak_time} krituliai gali sustiprėti",
    "starting_sure_heavier": "{time} prasidės {desc}, {peak_time} krituliai sustiprės",
    # Over a span of hours nothing begins: "nuo 15 val. iki 18 val. bus
    # lietus".  The end after a start said apart keeps its hour before
    # the verb: "…prasidės lietus, apie 23 val. baigsis"
    "starting_sure_span": "{time} bus {desc}",
    "starting_ending": "{sentence}, {time} baigsis",
    "more_later": "{time} vėl prasidės {desc}",
    # The amount a sentence gives, {amount} below.  "Maždaug", as the
    # hour beside it has taken "apie"; the inch stays abbreviated, as
    # {amt} is, and "sniego" still closes the clause after it
    "snow_about": "maždaug {amt}",
    "snow_about_inch": "maždaug 1 col.",
    "snow_under_inch": "mažiau nei 1 col.",
    "snow_by": "{time} iškris {amount} sniego",
    "snow_first": "iš pradžių iškris {amount} sniego",
    "snow_more_ending": "{sentence}, iki tol dar iškris {amount} sniego",
    "snow_more_by": "{sentence}, {time} dar iškris {amount} sniego",
    "snow_in_all": "{sentence}, iš viso iškris {amount} sniego",
    # Fog: LHMT's rūkas, which susidaro and išsisklaido
    "fog_ending": "{time} rūkas išsisklaidys",
    "fog_continuing": "Rūkas laikysis visą dieną",
    "fog_continuing_night": "Rūkas laikysis visą naktį",
    "fog_starting": "{time} susidarys rūkas",
    "fog_starting_ending": "{time} susidarys rūkas, kuris {end} išsisklaidys",
    "shortly": "netrukus",
    "in_about_an_hour": "maždaug po valandos",
    "in_a_couple_hours": "po poros valandų",
    "around": "apie {time}",
    "around_noon": "apie vidurdienį",
    # Tomorrow's hours and a span of them, the hour's word said once:
    # "nuo 15 iki 18 val.".  Noon and midnight by their names, in the
    # accusative after "apie" and the genitive after "nuo" and "iki"
    "around_tomorrow": "rytoj apie {time}",
    "around_noon_tomorrow": "rytoj apie vidurdienį",
    "around_midnight": "apie vidurnaktį",
    "span_hours": "nuo {from} iki {end}",
    "span_hours_tomorrow": "rytoj nuo {from} iki {end}",
    "noon_from": "vidurdienio",
    "noon_to": "vidurdienio",
    "midnight_from": "vidurnakčio",
    "midnight_to": "vidurnakčio",
    "same_time": "tuo metu",
    "same_time_by": "iki tol",
    "same_part_later": "vėliau",
    "overnight": "naktį",
    "early_tomorrow_morning": "rytoj anksti ryte",
    "tomorrow_morning": "rytoj ryte",
    "tomorrow_afternoon": "rytoj po pietų",
    "tomorrow_evening": "rytoj vakare",
    # A weekday alone in the accusative says "on": ON_DAY
    "on_day": "{day}",
    "then_early_morning": "anksti ryte",
    "then_morning": "ryte",
    "then_later_morning": "priešpiet",
    "then_afternoon": "po pietų",
    "then_later_afternoon": "vėlyvą popietę",
    "then_evening": "vakare",
    "then_later_evening": "vėlai vakare",
    "this_morning": "šįryt",
    "this_afternoon": "šiandien po pietų",
    "this_evening": "šįvakar",
    "tonight": "šiąnakt",
    # By a part of the day, for the snow on the ground by then
    "this_morning_by": "iki vidurdienio",
    "this_afternoon_by": "iki vakaro",
    "this_evening_by": "iki nakties",
    "tonight_by": "iki vidurnakčio",
    "tomorrow_morning_by": "iki rytojaus ryto",
    "tomorrow_afternoon_by": "iki rytojaus popietės",
    "tomorrow_evening_by": "iki rytojaus vakaro",
    # The sky, the week, the wind, the cold, the heat
    "sky_clearing": "{time} pragiedrės",
    "sky_clouding": "{time} apsiniauks",
    "on_full_day": "{day}",
    "rain_next_chance": "{time} gali būti {desc}",
    "rain_next_likely": "{time} tikriausiai bus {desc}",
    # LHMT's own shape: "Šeštadienį trumpas lietus"
    "rain_next": "{time} {desc}",
    # The days take their case from DAY_SPANS: "ketvirtadienį ir
    # penktadienį", "nuo ketvirtadienio iki šeštadienio"
    "on_two_days": "{first} ir {second}",
    "from_day_to_day": "nuo {first} iki {last}",
    "rain_run_heaviest": "{sentence}, smarkiausiai {day}",
    "tomorrow_and_day": "rytoj ir {second}",
    "from_tomorrow_to_day": "nuo rytojaus iki {last}",
    "on_tomorrow": "rytoj",
    # {with_art} is the instrumental "su" takes (PRECIP_PARTITIVES)
    "rain_run_with": "{sentence}, {day} su {with_art}",
    "rain_run_then": "{sentence}, o {day} – {with}",
    "rain_run_heaviest_with": "{sentence}, smarkiausiai {day}, su {with_art}",
    "gusts_to": "{time} vėjo gūsiai iki {speed}",
    "with_gusts": "{sentence}, gūsiai iki {speed}",
    "freeze_tonight": "{time} šals, temperatūra nukris iki {temp}",
    "freeze_light": "{time} šals",
    "feels_ahead_hot": "{time} juntamoji temperatūra pakils iki {temp}",
    "feels_ahead_hot_humid": "{time} dėl drėgmės juntamoji temperatūra pakils iki {temp}",
    "feels_ahead_hot_sun": "{time} dėl saulės juntamoji temperatūra pakils iki {temp}",
    "feels_ahead_cold": "{time} juntamoji temperatūra nukris iki {temp}",
    "feels_ahead_cold_wind": "{time} dėl vėjo juntamoji temperatūra nukris iki {temp}",
    # Past precip: the kind in the genitive after the amount, which the
    # chance's tikimybė takes too
    "past_precip": "Per pastarąsias 24 valandas iškrito {amt} {ptype}",
    "snow": "sniego",
    "rain": "lietaus",
    "mixed_precip": "mišrių kritulių",
    # Daily precip types
    "Snow": "Sniegas",
    "Rain": "Lietus",
    "Mix": "Mišrūs",
    # An įspėjimas with no name of its own
    "alert_unnamed": "Nežinomas",
    # Alert modal hints
    "q_to_close": "q – užverti",
    "o_to_open": "o – atverti naršyklėje",
    "scroll": "slinkti",
    "space_to_now": "tarpas – grįžti į dabartį",
    # Historical comparison
    "hist_near_avg": "apie vidurkį",
    "hist_above_avg": "{diff} virš vidurkio",
    "hist_below_avg": "{diff} žemiau vidurkio",
    "avg": "vid.",
    "of_water": "{amt} vandens",
}


# LHMT's names, from meteo.lt's open data and its forecasts: the five
# states of the sky (giedra to apsiniaukę), nedidelis and smarkus,
# trumpas lietus and trumpas sniegas for showers, lijundra for freezing
# rain, which VLE says drizzle forms as well as rain does.  Dulksna,
# sniego grūdai and šarma (rime, of fog freezing) are Lithuanian
# Wikipedia's ("Krituliai", "Šarma").
CONDITIONS = {
    0: "Giedra", 1: "Mažai debesuota", 2: "Debesuota su pragiedruliais", 3: "Apsiniaukę",
    45: "Rūkas", 48: "Rūkas su šarma",
    51: "Nedidelė dulksna", 53: "Dulksna", 55: "Smarki dulksna",
    56: "Lijundra", 57: "Lijundra",
    61: "Nedidelis lietus", 63: "Lietus", 65: "Smarkus lietus",
    66: "Lijundra", 67: "Lijundra",
    71: "Nedidelis sniegas", 73: "Sniegas", 75: "Smarkus sniegas", 77: "Sniego grūdai",
    80: "Trumpas nedidelis lietus", 81: "Trumpas lietus", 82: "Trumpas smarkus lietus",
    85: "Trumpas sniegas", 86: "Trumpas smarkus sniegas",
    95: "Perkūnija", 96: "Perkūnija", 99: "Perkūnija",
    "mostly_cloudy": "Debesuota",
}


# In the nominative, the subject of every precipitation template
PRECIP = {
    51: "nedidelė dulksna", 53: "dulksna", 55: "smarki dulksna",
    56: "lijundra", 57: "lijundra",
    61: "nedidelis lietus", 63: "lietus", 65: "smarkus lietus",
    66: "lijundra", 67: "lijundra",
    71: "nedidelis sniegas", 73: "sniegas", 75: "smarkus sniegas", 77: "sniego grūdai",
    80: "trumpas nedidelis lietus", 81: "trumpas lietus", 82: "trumpas smarkus lietus",
    85: "trumpas sniegas", 86: "trumpas smarkus sniegas",
    95: "perkūnija", 96: "perkūnija", 99: "perkūnija",
}


# The instrumental, which "su" takes: "su perkūnija"
PRECIP_PARTITIVES = {
    51: "nedidele dulksna", 53: "dulksna", 55: "smarkia dulksna",
    56: "lijundra", 57: "lijundra",
    61: "nedideliu lietumi", 63: "lietumi", 65: "smarkiu lietumi",
    66: "lijundra", 67: "lijundra",
    71: "nedideliu sniegu", 73: "sniegu", 75: "smarkiu sniegu", 77: "sniego grūdais",
    80: "trumpu nedideliu lietumi", 81: "trumpu lietumi", 82: "trumpu smarkiu lietumi",
    85: "trumpu sniegu", 86: "trumpu smarkiu sniegu",
    95: "perkūnija", 96: "perkūnija", 99: "perkūnija",
}


# A weekday in the accusative says "on" by itself, as LHMT writes
# "Pirmadienį be kritulių"; the abbreviation would not read in a sentence
ON_DAY = {0: "pirmadienį", 1: "antradienį", 2: "trečiadienį", 3: "ketvirtadienį",
          4: "penktadienį", 5: "šeštadienį", 6: "sekmadienį"}


ON_FULL_DAY = {0: "pirmadienį", 1: "antradienį", 2: "trečiadienį", 3: "ketvirtadienį",
               4: "penktadienį", 5: "šeštadienį", 6: "sekmadienį"}


# Two days in the accusative; a run from the genitive to the genitive,
# "nuo ketvirtadienio iki šeštadienio"
DAY_SPANS = {
    "and_first": {0: "pirmadienį", 1: "antradienį", 2: "trečiadienį", 3: "ketvirtadienį",
                  4: "penktadienį", 5: "šeštadienį", 6: "sekmadienį"},
    "and_second": {0: "pirmadienį", 1: "antradienį", 2: "trečiadienį", 3: "ketvirtadienį",
                   4: "penktadienį", 5: "šeštadienį", 6: "sekmadienį"},
    "from": {0: "pirmadienio", 1: "antradienio", 2: "trečiadienio", 3: "ketvirtadienio",
             4: "penktadienio", 5: "šeštadienio", 6: "sekmadienio"},
    "to": {0: "pirmadienio", 1: "antradienio", 2: "trečiadienio", 3: "ketvirtadienio",
           4: "penktadienio", 5: "šeštadienio", 6: "sekmadienio"},
}


# A place's name after a colon, where Lithuanian would decline it
LOCATIONS = {
    "locations": "Vietos",
    "add": "Pridėti vietą",
    "clear": "Išvalyti paskutines vietas",
    "loading": "Įkeliama: {name}…",
    "failed": "Nepavyko įkelti orų: {name}. Bandykite dar kartą.",
    "save": "Padaryti numatytąja: {name}",
    "saved": "Numatytoji vieta visuose rodiniuose: {name}.",
    "save_failed": "Nepavyko išsaugoti numatytosios vietos. Bandykite dar kartą.",
    "place_failed": "Nepavyko įkelti: {name}. Bandykite dar kartą.",
}


RADAR = {
    "loading": "įkeliama…",
    "hint": ("tarpas leisti/pauzė · slinkti/←→ žingsnis · +/- mastelis · vilkti / wasd · "
             "1 temp. · 2 vėjas · c tema · v palydovas · q išeiti"),
    "theme": "tema",
    "now": "dabar",
    # The place first, as the Czech and Russian files have it, so its name
    # need not take the genitive: "Vilnius, 12 km ŠR"
    "near": "{name}, {dist} {unit} {dir}",
    # The compass as LHMT writes it: šiaurė, rytai, pietūs, vakarai
    "compass": "Š ŠR R PR P PV V ŠV",
    "forecast": "prognozė",
    "echo_pct": "atspindys {pct} %",
    "cloud_pct": "debesys {pct} %",
    "water": "vanduo",
    "radar_unavailable": "radaras nepasiekiamas ({err})",
    "credit_model": "Kritulių modelis: {source} (čia radaro nėra)",
    "no_frames": "radaro kadrų nėra",
}


MAPS = {
    "hint": "wasd · v rodinys · / paieška · ? pagalba",
    "hint_route": "r maršrutas · n išvalyti",
    "credit_terrain": "Reljefas: {source}",
    "credit_lights": "Šviesos: {source}",
    "credit_clouds": "Debesys: {source}",
    "credit_lake_depths": "Ežerų gyliai: {source}",
    "credit_directions": "Maršrutai: {source}",
    "unavailable": "reljefas nepasiekiamas ({err})",
    "streets_unavailable": "gatvių plytelės nepasiekiamos ({err})",
    "offline": "plytelių nėra",
    "mode_terrain": "reljefas",
    "mode_street": "gatvės",
    # The colon lets a sea's or a place's name stand in the nominative
    "sun_over": "Saulė zenite: {place}",
    "search_prompt": "ieškoti vietų",
    "search_dest_prompt": "ieškoti tikslo",
    "search_origin_prompt": "ieškoti pradžios taško",
    "search_hint": "↑↓ pasirinkti · enter eiti · esc užverti",
    "search_none": "nieko nerasta",
    "search_error": "paieška nepasiekiama",
    "dir_wait": "skaičiuojamas maršrutas…",
    "dir_none": "maršruto nėra",
    "dir_unavailable": "maršrutai nepasiekiami",
    "profile_car": "automobiliu",
    "profile_bike": "dviračiu",
    "profile_foot": "pėsčiomis",
    "dir_from": "iš",
    "dir_to": "į",
    "dir_mode": "būdas",
    "steps_hint": "↑↓ žingsnis · esc užverti",
    "help_zoom_pointer": "mastelis ties žymekliu",
    "help_reset": "grįžti į pradžią",
    "help_view": "gatvės · reljefas",
    "help_labels": "užrašai ir linijos",
    "help_sky": "dienos šviesa · debesys",
    "sky_daylight": "dienos šviesa",
    "sky_clouds": "debesys",
    "help_spin": "sukti gaublį",
    "help_directions": "maršrutas",
    "help_origin": "nustatyti pradžios tašką",
    "help_profile": "keliavimo būdas",
    "poi_airport": "oro uostas",
    "poi_peak": "viršukalnė",
    "poi_station": "stotis",
    "poi_hospital": "ligoninė",
    "poi_civic": "įstaiga · mokykla",
    "poi_lodging": "nakvynė",
    "poi_notable": "muziejus · lankytina vieta",
    "poi_worship": "maldos namai",
    "poi_ferry": "keltas · prieplauka",
    "poi_other": "vieta",
    "poi_capital": "sostinė",
    "hov_motorway": "automagistralė",
    "hov_ramp": "nuovaža",
    "hov_trunk": "greitkelis",
    "hov_primary": "pagrindinis kelias",
    "hov_secondary": "antrinis kelias",
    "hov_minor": "gatvė",
    "hov_service": "privažiavimo kelias",
    "hov_path": "takas",
    "hov_rail": "geležinkelis",
    "hov_transit": "viešojo transporto linija",
    "hov_ferry": "keltas",
    "hov_river": "upė",
    "hov_stream": "upelis",
    "hov_runway": "kilimo ir tūpimo takas",
    "hov_taxiway": "riedėjimo takas",
    "hov_border": "siena",
    "hov_coast": "kranto linija",
    "hov_water": "vanduo",
    "hov_park": "parkas",
    "hov_building": "pastatas",
    "hov_urban": "užstatyta teritorija",
}


# VLE's "potvyniai ir atoslūgiai": the tide is potvynis rising and
# atoslūgis falling, the names of high and low water
TIDES = {
    "space_to_now": "tarpas – grįžti į dabartį",
    "waves": "Bangos",
    "swell": "Mirtoji banga",
    "water": "Vanduo",
    "tide_model": "Open-Meteo potvynių modelis",
    "model_point": "Potvynių modelis",
    "station_id": "Stotis {id}",
    "loading": "Įkeliama",
    "no_tides": "Potvynių prognozės nėra: {name}.",
    "load_failed": "Nepavyko įkelti potvynių: {name}. Bandykite dar kartą.",
    "high": "Potvynis",
    "low": "Atoslūgis",
    "no_data": "Potvynių duomenų nėra",
    "flood_stage": "pavojingas lygis",
    "highest_on": "aukščiausias {h} {date}",
    "predicted": "prognozė",
    "measured": "išmatuota",
    "modeled": "modelis",
    "makeup_headline": "Kas čia sukelia potvynius",
    "makeup_twice": "Du kartus per parą",
    "makeup_once": "Kartą per parą",
    "makeup_moon": "Mėnulis",
    "makeup_sun": "Saulė",
    "makeup_distance": "Mėnulio atstumas",
    # Lithuanian Wikipedia's deklinacija
    "makeup_moon_tilt": "Mėnulio deklinacija",
    "makeup_sun_tilt": "Saulės deklinacija",
    "makeup_key_size": ("Kiekvienas aukštis – pusė tos priežasties sukelto svyravimo nuo "
                        "atoslūgio iki potvynio."),
    "makeup_key_gain": "× lygina jį su tuo pačiu indėliu idealiame vandenyne.",
    "makeup_key_sea": "Jūros forma ir gylis lemia, koks didelis jis čia tampa.",
    "makeup_key_phases": "jaunatis, pilnatis",
    # p for perigėjus
    "makeup_mark_near": "p",
    "makeup_key_near": "Mėnulis arčiausiai",
    "makeup_key_far": "toliausiai šiaurėje, pietuose",
    "makeup_key_equator": "virš pusiaujo",
}


# The twilights are Lithuanian Wikipedia's ("Sutemos"): civilinės,
# navigacinės, astronominės sutemos, which fall in the evening; the
# morning's are prieblanda, the article's word for either end of the day
SUNSHINE = {
    "today": "šiandien",
    "in_day": "po {n} dienos",
    "in_days": "po {n} dienų",
    "day_ago": "prieš {n} dieną",
    "days_ago_few": "prieš {n} dienas",
    "days_ago": "prieš {n} dienų",
    "sky_night": "naktis",
    "sky_astronomical": "astronominė prieblanda",
    "sky_nautical": "navigacinė prieblanda",
    "sky_civil": "civilinė prieblanda",
    "sky_astronomical_dusk": "astronominės sutemos",
    "sky_nautical_dusk": "navigacinės sutemos",
    "sky_civil_dusk": "civilinės sutemos",
    "sky_day": "diena",
    "midnight_sun": "vidurnakčio saulė",
    "polar_night": "poliarinė naktis",
    "solar_noon": "saulės vidurdienis",
    "sunrise": "saulėtekis",
    "sunset": "saulėlydis",
}


# The axis's three letters, where MONTHS' would repeat (rugp., rugs.):
# the older three-letter forms of Lithuanian computing
CHART_MONTHS = ["sau", "vas", "kov", "bal", "geg", "bir",
                "lie", "rgp", "rgs", "spa", "lap", "grd"]


# Iftaras, the meal that ends the fast, as Lithuanian Wikipedia's
# "Ramadanas" names it
HOURS = {"night": "naktis", "in_time": "po {dur}", "koku": "1 koku", "fast": "pasninkas",
         "midnight": "vidurnaktis", "iftar": "iftaras",
         "candles": "žvakės", "candle_lighting": "žvakių uždegimas"}


# The time of day in the genitive before the count, so that "ryto penki"
# is not read as the clock's five in the morning; the animals as in
# ZODIAC
EDO_HOURS = {
    "ake_mutsu": "aušros šeši",
    "ake_mutsu_full": "aušros šeši, Kiškio valanda",
    "asa_itsutsu": "ryto penki",
    "asa_itsutsu_full": "ryto penki, Drakono valanda",
    "asa_yotsu": "ryto keturi",
    "asa_yotsu_full": "ryto keturi, Gyvatės valanda",
    "hiru_kokonotsu": "vidurdienio devyni",
    "hiru_kokonotsu_full": "vidurdienio devyni, Arklio valanda",
    "hiru_yatsu": "dienos aštuoni",
    "hiru_yatsu_full": "dienos aštuoni, Avies valanda",
    "yuu_nanatsu": "vakaro septyni",
    "yuu_nanatsu_full": "vakaro septyni, Beždžionės valanda",
    "kure_mutsu": "sutemų šeši",
    "kure_mutsu_full": "sutemų šeši, Gaidžio valanda",
    "yoru_itsutsu": "nakties penki",
    "yoru_itsutsu_full": "nakties penki, Šuns valanda",
    "yoru_yotsu": "nakties keturi",
    "yoru_yotsu_full": "nakties keturi, Kiaulės valanda",
    "yoru_kokonotsu": "vidurnakčio devyni",
    "yoru_kokonotsu_full": "vidurnakčio devyni, Žiurkės valanda",
    "yoru_yatsu": "nakties aštuoni",
    "yoru_yatsu_full": "nakties aštuoni, Jaučio valanda",
    "akatsuki_nanatsu": "brėkšmos septyni",
    "akatsuki_nanatsu_full": "brėkšmos septyni, Tigro valanda",
}


MOON = {
    "illuminated": "apšviesta {pct} %",
    "age": "diena {age} iš {total}",
    "lunar_age": "Mėnulio amžius {age} d.",
    "up_now": "Dabar virš horizonto",
    "above_horizon": "{alt}° virš horizonto",
    "below_horizon": "Po horizontu",
    "moonrise": "Mėnulio tekėjimas",
    "moonset": "Mėnulio laida",
    "in_days": "po {days} d.",
    "begins_at_sunset": "prasideda saulei leidžiantis",
    "in_time": "po {dur}",
    "year_day": "Diena {n} iš {total}",
    "week_of_summer": "vasaros {n} savaitė",
    "week_of_winter": "žiemos {n} savaitė",
    "light_of_moon": "augantis Mėnulis",
    "dark_of_moon": "dylantis Mėnulis",
    # The things after a colon, as infinitives
    "good_for": "Tinka: {things}",
    "hold_off": "Netinka: {things}",
    "light_good": "sėti tai, kas auga virš žemės, skiepyti, persodinti",
    "light_hold": "sodinti šakniavaisius",
    "dark_good": "sodinti šakniavaisius, genėti, ravėti",
    "dark_hold": "sėti tai, kas auga virš žemės",
    "solunar_major": "Didysis solunarinis periodas",
    "solunar_minor": "mažasis",
    # Lithuanian Wikipedia's "Lygiadienis" and "Saulėgrįža"
    "spring_equinox": "Pavasario lygiadienis",
    "summer_solstice": "Vasaros saulėgrįža",
    "autumn_equinox": "Rudens lygiadienis",
    "winter_solstice": "Žiemos saulėgrįža",
    # The month and the day by number, as Lithuanian abbreviates them;
    # keliamasis mėnuo is Lithuanian Wikipedia's leap month ("Kinų
    # kalendorius")
    "lunar_date": "{month} mėn. {day} d.",
    "lunar_date_leap": "keliamasis {month} mėn. {day} d.",
    "lunar_month_start": "m{month}",
    "thai_month": "{month} mėn.",
    "thai_waxing": "{month} · augančio Mėnulio {day} d.",
    "thai_waning": "{month} · dylančio Mėnulio {day} d.",
    # ZODIAC holds the animals in the genitive: "Arklio metai"
    "animal_year": "{animal} metai",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra šiandien",
    # A date runs from the year, its month in the genitive (the
    # "_in_date" forms), as "44 m. pr. Kr. kovo 15 d." does: "1447 A.H.
    # ramadano 23 d."; A.H. is Lithuanian Wikipedia's era for the Hijri
    # year ("Musulmonų kalendorius")
    "hijri_date": "{year} {era} {month} {day} d.",
    "hijri_era": "A.H.",
    "hijri_title": "{year} {era} {month}",
    "hijri_title_span": "{year} {era} {first} – {last}",
    # Lithuanian Wikipedia's Novrūzas
    "year_turn": "Novrūzas {year}",
    "hebrew_date": "{year} m. {month} {day} d.",
    "hebrew_title": "{year} m. {month}",
    "hebrew_title_span": "{year} m. {first} – {last}",
    # The month in the nominative after the colon
    "rosh_chodesh": "Roš Chodeš: {month}",
}


MOON_CALENDARS = {
    "chinese": "kinų",
    "japanese": "japonų",
    "korean": "korėjiečių",
    "vietnamese": "vietnamiečių",
    "thai": "tajų",
    "hawaiian": "havajiečių",
    "samoan": "samojiečių",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "islamo",
    "hebrew": "hebrajų",
    "icelandic": "islandų",
    "almanac": "Old Farmer's Almanac",
    "none": "nėra",
}


# The terms as Lithuanian Wikipedia's "Kinų kalendorius" translates them;
# it gives none for 小满 and 处暑, which keep their pinyin
SOLAR_TERMS = {
    "spring_equinox": "Pavasario lygiadienis",
    "clear_and_bright": "Tyrumas ir šviesa",
    "grain_rain": "Grūdų lietus",
    "start_of_summer": "Vasaros pradžia",
    "grain_buds": "Xiaoman",
    "grain_in_ear": "Sėklos varpose",
    "summer_solstice": "Vasaros saulėgrįža",
    "minor_heat": "Mažieji karščiai",
    "major_heat": "Didieji karščiai",
    "start_of_autumn": "Rudens pradžia",
    "end_of_heat": "Chushu",
    "white_dew": "Baltoji rasa",
    "autumn_equinox": "Rudens lygiadienis",
    "cold_dew": "Šaltoji rasa",
    "frosts_descent": "Šalna",
    "start_of_winter": "Žiemos pradžia",
    "minor_snow": "Mažasis sniegas",
    "major_snow": "Didysis sniegas",
    "winter_solstice": "Žiemos saulėgrįža",
    "minor_cold": "Mažasis šaltis",
    "major_cold": "Didysis šaltis",
    "start_of_spring": "Pavasario pradžia",
    "rain_water": "Lietaus vanduo",
    "awakening_of_insects": "Vabzdžių pabudimas",
}


# The Chinese festivals as Lithuanian Wikipedia names them: "Kinų
# naujieji metai", "Drakono valčių šventė" and "Rudens vidurio šventė"
# are article titles, "Žibintų festivalis" and "Chrizantemų šventė" (for
# 重阳) are "Kinų kalendorius"'s, and "Čisi" is "Tanabata"'s name for the
# festival it comes from.  The Kitchen Gods' day is the same table's
# "Virtuvės dievo šventė" (12.23, Táo Quân in its Vietnamese column).
# The Japanese, Korean and Vietnamese festivals have no Lithuanian names
# and keep their own; Hùng Kings' Day takes its Vietnamese name.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Kinų naujieji metai",
    "lantern_festival": "Žibintų festivalis",
    "dragon_boat": "Drakono valčių šventė",
    "qixi": "Čisi",
    "mid_autumn": "Rudens vidurio šventė",
    "double_ninth": "Chrizantemų šventė",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Giỗ Tổ Hùng Vương",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Rudens vidurio šventė",
    "kitchen_gods": "Virtuvės dievo šventė",
}


# No Lithuanian source names the Thai festivals; they keep the Thai
# romanization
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
    "source": "Šaltinis: {site}",
}


# In the genitive, for MOON's "{animal} metai" and the Edo hours; the
# animals are Lithuanian Wikipedia's "Kinų kalendorius"'s (kiškis, avis)
ZODIAC = {
    "rat": "Žiurkės",
    "ox": "Jaučio",
    "tiger": "Tigro",
    "rabbit": "Kiškio",
    "dragon": "Drakono",
    "snake": "Gyvatės",
    "horse": "Arklio",
    "goat": "Avies",
    "monkey": "Beždžionės",
    "rooster": "Gaidžio",
    "dog": "Šuns",
    "pig": "Kiaulės",
}


# Mucharamas, radžabas, šabanas, ramadanas, šavalas and zul chidža are
# VLE's ("Ašūra", "hidžra", "ramadanas", "radžabas", "Id al Fitras",
# "Id al Adcha"), in lower case as Lithuanian writes the months, and take
# the genitive in a date.  No Lithuanian source names the other six, so
# they keep the international transliteration, as English writes them,
# and do not decline; in a date "mėn." (mėnesio) carries the genitive for
# them, as VLE writes "mucharamo mėn. 10 d.": "1448 A.H. Safar mėn. 12 d."
HIJRI_MONTHS = {
    "muharram": "mucharamas",
    "safar": "Safar",
    "rabi_al_awwal": "Rabiʻ al-Awwal",
    "rabi_al_thani": "Rabiʻ al-Thani",
    "jumada_al_ula": "Jumada al-Ula",
    "jumada_al_thani": "Jumada al-Thani",
    "rajab": "radžabas",
    "shaban": "šabanas",
    "ramadan": "ramadanas",
    "shawwal": "šavalas",
    "dhu_al_qadah": "Dhu al-Qaʻdah",
    "dhu_al_hijjah": "zul chidža",
    "muharram_in_date": "mucharamo",
    "safar_in_date": "Safar mėn.",
    "rabi_al_awwal_in_date": "Rabiʻ al-Awwal mėn.",
    "rabi_al_thani_in_date": "Rabiʻ al-Thani mėn.",
    "jumada_al_ula_in_date": "Jumada al-Ula mėn.",
    "jumada_al_thani_in_date": "Jumada al-Thani mėn.",
    "rajab_in_date": "radžabo",
    "shaban_in_date": "šabano",
    "ramadan_in_date": "ramadano",
    "shawwal_in_date": "šavalo",
    "dhu_al_qadah_in_date": "Dhu al-Qaʻdah mėn.",
    "dhu_al_hijjah_in_date": "zul chidžos",
}


# VLE's headwords in its "Didžiausios musulmonų šventės": Ašūra,
# Maulidas, Id al Fitras, Id al Adcha; Didybės naktis is its "Ramadanas"'s
# name for Lailat al-kadr.  The new year is said as VLE says the Jewish
# one ("judėjų Naujieji metai").
HIJRI_OBSERVANCES = {
    "new_year": "Musulmonų Naujieji metai",
    "ashura": "Ašūra",
    "mawlid": "Maulidas",
    "ramadan": "Ramadano pradžia",
    "qadr": "Didybės naktis",
    "eid_fitr": "Id al Fitras",
    "arafah": "Arafato diena",
    "eid_adha": "Id al Adcha",
}


# Lithuanian Wikipedia's "Novrūzas" names Novrūzas, Sizdah Bedar and
# Čaharšanbe Suri; Tirgan, Mehregan and Sadeh have no Lithuanian names
# and keep the customary transliteration
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Novrūzas",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Jaldos naktis",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Čaharšanbe Suri",
}


SKY = {
    "sun": "Saulė", "moon": "Mėnulis",
    "mercury": "Merkurijus", "venus": "Venera", "mars": "Marsas",
    "jupiter": "Jupiteris", "saturn": "Saturnas", "uranus": "Uranas",
    "neptune": "Neptūnas",
    "facing": "kryptis {dir}",
    "field_of_view": "{deg}° pločio",
    "overhead": "zenite",
    "planets_none": "planetų nematyti",
    "star": "žvaigždė",
    # Ryškis, Lithuanian astronomy's word for magnitude ("Spindesys")
    "magnitude": "ryšk. {mag}",
    "search_prompt": "pavadinimas arba katalogo ID",
    "search_none": "tokio pavadinimo nėra",
    "rises_at": "{name} teka {time}, kryptis {dir}",
    "never_rises": "{name} iš čia niekada nepateka",
    "search_jump": "dar kartą enter – pereiti į tą akimirką",
    "tradition": "tradicija",
}


# The peoples' names in the genitive plural, as Lithuanian names a
# people's sky ("kinų dangus"); the proper names stay as they are
SKY_CULTURES = {
    "anutan": "Anutos",
    "belarusian": "baltarusių",
    "blackfoot": "juodakojų",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "kinų",
    "chinese-modern": "kinų (šiuolaikinis)",
    "hawaiian": "havajiečių",
    "indian": "indų (vedų)",
    "japanese": "japonų Mėnulio stotys",
    "mandar": "Mandar",
    "maori": "maorių",
    "mongolian": "mongolų",
    "norse": "senovės skandinavų",
    "romanian": "rumunų",
    "ruelle": "Ruelle",
    "sami": "samių",
    "siberian": "Sibiro tautų",
    "tongan": "tongiečių",
    "tukano": "Tukano",
    "snt": "vakarų (Sky & Telescope)",
    "rey": "vakarų (H.A.Rey)",
}


# Nisanas, sivanas, tišrei, kislevas, tevetas, adaras and ve-adaras (the
# second Adar) are VLE's (its "Pesachas", "Šavuotas", "Sukotas",
# "Chanuka", "Purimas"); "Adaras I" is Lithuanian Wikipedia's ("Hebrajų
# kalendorius"), and so is elulas ("5369 m. Elulo 18 d.", "Maharalas iš
# Prahos").  These are in lower case, as Lithuanian writes the months,
# and take the genitive in a date, as VLE's "nisano 15 dieną"; tišrei
# does not decline ("tišrei mėnesio").  No Lithuanian source names Iyar,
# Tammuz, Av, Cheshvan or Shevat, so they keep the international
# transliteration, as English writes them, and do not decline; in a date
# "mėn." carries the genitive for them: "5787 m. Cheshvan mėn. 19 d."
HEBREW_MONTHS = {
    "nisan": "nisanas",
    "iyar": "Iyar",
    "sivan": "sivanas",
    "tammuz": "Tammuz",
    "av": "Av",
    "elul": "elulas",
    "tishrei": "tišrei",
    "cheshvan": "Cheshvan",
    "kislev": "kislevas",
    "tevet": "tevetas",
    "shevat": "Shevat",
    "adar": "adaras",
    "adar_2": "ve-adaras",
    "adar_1": "adaras I",
    "nisan_in_date": "nisano",
    "iyar_in_date": "Iyar mėn.",
    "sivan_in_date": "sivano",
    "tammuz_in_date": "Tammuz mėn.",
    "av_in_date": "Av mėn.",
    "elul_in_date": "elulo",
    "cheshvan_in_date": "Cheshvan mėn.",
    "kislev_in_date": "kislevo",
    "tevet_in_date": "teveto",
    "shevat_in_date": "Shevat mėn.",
    "adar_in_date": "adaro",
    "adar_2_in_date": "ve-adaro",
    "adar_1_in_date": "adaro I",
}


# VLE's headwords in its "Didžiausios judėjų šventės" and its "Sukotas"
# (Šmini Aceret); Tu bi-Švat and Tiša be-Av, which it does not list, are
# spelled as it spells Roš ha-Šana
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roš Hašana",
    "yom_kippur": "Jom Kipuras",
    "sukkot": "Sukotas",
    "shemini_atzeret": "Šmini Aceret",
    "simchat_torah": "Simchat Tora",
    "shemini_atzeret_simchat_torah": "Šmini Aceret / Simchat Tora",
    "hanukkah": "Chanuka",
    "tu_bishvat": "Tu bi-Švat",
    "purim": "Purimas",
    "pesach": "Pesachas",
    "shavuot": "Šavuotas",
    "tisha_bav": "Tiša be-Av",
}


# A flag's help is an infinitive phrase, as Lithuanian software writes a
# command (rodyti, išsaugoti); what the program asks of a person is the
# polite plural (Paleiskite).  A typed query or name stands in
# Lithuanian quotation marks; a command to type keeps its straight
# quotes.  A count stands after a colon, where it would make its noun
# agree.
CLI = {
    # No comma before "arba"
    "or_two": "{first} arba {last}",
    "or_more": "{rest} arba {last}",

    "usage_description": ("linecast {version} – orai, saulės šviesa, Mėnulis, dangus, potvyniai, "
                          "radaras ir žemėlapiai terminale"),
    "section_commands": "komandos",
    "section_settings": "nuostatos (be reikšmės parodo, su reikšme išsaugo)",
    "section_housekeeping": "priežiūra",
    "usage_epilog": ("Vienam paleidimui nuostatą pakeičia parinktis: --location "
                     "\"Kudirkos Naumiestis\" arba 41.88,-87.63, --lang fr, --imperial, --24h. "
                     "Kiekvienos komandos parinktis parodo --help."),
    "moon_tonight": "{icon} {name}, apšviesta {percent}",
    "blurb_weather": "Orai dabar, dienos temperatūra, prognozė ir įspėjimai",
    "blurb_sunshine": "Saulės lankas nuo aušros iki sutemų arba visi metai",
    "blurb_moon": "Šios nakties Mėnulis, tekėjimas, laida ir kalendorius",
    "blurb_sky": "Žvaigždės, planetos ir Paukščių Takas virš jūsų",
    "blurb_tides": "Artimiausios stoties potvyniai arba pasaulinis modelis",
    "blurb_radar": "Orų radaras žemėlapyje: praėjusi ir kita valanda",
    "blurb_maps": "Gatvių žemėlapiai, šešėliuotas reljefas ir maršrutai",
    "blurb_link": "Trumposios komandos weather, moon, … šalia linecast",
    "blurb_doctor": "Kur failai, ką gali terminalas, kurie teikėjai atsako",
    "blurb_completion": "Užbaigimo scenarijus: bash, zsh, fish arba nushell",
    "blurb_location": "Fiksuota vieta vietoj tos, kurią rodo IP adresas",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: vėjo greičio vienetas, nepaisant kitų",
    "blurb_clock": "12 valandų arba 24 valandų",
    "blurb_week": "{choices}: savaitės pradžia Mėnulio mėnesio rodinyje",
    "blurb_dewpoint": "{choices}: rasos taškas blankia linija už valandinės temperatūros kreivės",
    "blurb_dates": "{choices}, datoms rašyti (persų kalboje numatytasis solar-hijri)",
    "blurb_digits": ("latin (0-9) arba native, skaičiams rašyti (persų kalboje numatytasis "
                     "native, ۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: tradicinis kalendorius prie Mėnulio",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong ir dar septyniolika arba none: "
                      "kieno žvaigždynus piešia dangus"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili arba none: "
                    "kokiomis valandomis sunshine skaičiuoja dieną"),

    # argparse's own words
    "argparse_usage": "naudojimas: ",
    "argparse_options": "parinktys",
    "argparse_positionals": "poziciniai argumentai",
    "argparse_error": "{prog}: klaida: {message}",

    "help_flag": "rodyti šį pagalbos tekstą ir išeiti",
    "version_flag": "rodyti programos versiją ir išeiti",
    "debug_flag": "rašyti diagnostinę informaciją į stderr",

    "view_epilog": "Interaktyviame rodinyje ? parodo valdymą; Esc užveria pagalbą.",
    "group_units_clock_language": "vienetai, laikrodis ir kalba",
    "group_units_language": "vienetai ir kalba",
    "group_clock_language": "laikrodis ir kalba",
    "group_language": "kalba",
    "group_icons_colors": "piktogramos ir spalvos",
    "group_output": "išvestis",
    "group_other": "kita",

    "location_help": "vieta kaip 'lat,lng' arba vietovės pavadinimas",
    "celsius_help": "temperatūra Celsijaus laipsniais, nepaisant kitų vienetų",
    "fahrenheit_help": "temperatūra Farenheito laipsniais, nepaisant kitų vienetų",
    "kn_knots": "kn (mazgai)",
    "wind_units_help": ("{choices}\nVėjo greitis šiais vienetais, nepaisant kitų vienetų. "
                        "Numatytasis: su imperiniais vienetais mph; su metriniais m/s kalbose, "
                        "kurių prognozės juos naudoja, kitur km/h; 'linecast wind' išsaugo "
                        "pasirinkimą"),
    "clock_24_help": "24 valandų laikrodis",
    "clock_12_help": "12 valandų laikrodis",
    "lang_help": ("{codes}; arba regioninis variantas: {variants}\nKalba, kuria rašo linecast. "
                  "Numatytoji: terminalo kalba; 'linecast language' išsaugo pasirinkimą"),
    "icons_help": ("Nerd Font glifai, standartiniai jaustukai arba paprastas Unicode. "
                   "Numatytasis: tai, ką gali rodyti terminalas; 'linecast icons' išsaugo "
                   "pasirinkimą"),
    "classic_colors_help": "fiksuota paletė vietoj pritaikytos prie terminalo spalvų",
    "print_help": "išvesti vieną kartą vietoj interaktyvaus rodinio",
    "width_help": ("išvesties plotis langeliais arba terminalo pločio procentais, pvz., 80 arba "
                   "50% (kartu įjungia --print)"),
    "height_help": ("išvesties aukštis langeliais arba terminalo aukščio procentais, pvz., 24 "
                    "arba 50% (kartu įjungia --print)"),
    "oneline_help": "viena eilutė būsenos juostai arba komandų eilutės raginimui",
    "prose_help": "išvesti prognozę žodžiais; su --oneline – po ta eilute",
    "json_help": "mašinai skaitoma JSON išvestis (kartu įjungia --print)",
    "search_help": "ieškoti vietos ir išeiti",

    "zoom_invalid": "tikėtasi daugiau nei 0 laipsnių, gauta {value}",
    "dimension_invalid": "tikėtasi teigiamo langelių skaičiaus arba procentų (0 < % <= 100)",
    "wind_units_invalid": "tikėtasi {choices}, gauta {value}",
    "flags_together": "{first} negalima naudoti kartu su {second}",
    "size_flags_together": ("--width ir --height nustato rodinio dydį; jų negalima naudoti su "
                            "{flags}"),
    "view_flag_refused_today": ("{flag} neturi {mode} išvesties ({flag} yra rodinys; {mode} "
                                "aprašo šią dieną)"),
    "view_flag_refused_now": ("{flag} neturi {mode} išvesties ({flag} yra rodinys; {mode} "
                              "aprašo dabartį)"),

    "weather_metric_help": ("metriniai vienetai: Celsijaus laipsniai, km/h (m/s kalbose, kurios "
                            "juos naudoja), mm"),
    "weather_imperial_help": "imperiniai vienetai: Farenheito laipsniai, mph, coliai",
    "weather_temp_range_help": ("temperatūros grafiko skalė: tipiški šios vietos metai (climate), "
                                "tik ši prognozė (forecast) arba nuo -40 iki 50 °C (world). "
                                "Numatytoji: auto, t. y. climate, kai langas tam pakankamai "
                                "aukštas"),
    "weather_no_shading_help": "be dienos ir nakties šešėlių už valandinio grafiko",
    "weather_dewpoint_help": "rasos taškas blankia linija už valandinės temperatūros kreivės",
    "weather_year_help": ("atverti metų rodinį: aukščiausia ir žemiausia temperatūra bei "
                          "krituliai, palyginti su pastaraisiais dešimčia metų (v perjungia "
                          "prognozę / mėnesį / metus)"),
    "weather_month_help": ("atverti šio mėnesio valandines temperatūras (rodyklės keičia mėnesį; "
                           "m perjungia temperatūrą / nuokrypį)"),
    "weather_month_departure_help": ("atverti šio mėnesio nuokrypius nuo dešimties metų "
                                     "valandinio vidurkio"),

    "tides_metric_help": "aukščiai metrais",
    "tides_imperial_help": "aukščiai pėdomis",
    "tides_location_help": ("rasti artimiausią stotį prie 'lat,lng' arba vietovės, o ne prie "
                            "jūsų vietos"),
    "tides_station_help": "stoties ID arba pavadinimas (bet kurio teikėjo)",
    "tides_search_help": "ieškoti stoties ir išeiti; be užklausos – tas pats kaip --nearby",
    "tides_nearby_help": "išvardyti artimiausias potvynių stotis ir išeiti",
    "tides_month_help": ("atverti mėnesio rodinį: kiekvienos dienos potvyniai eilutėje (v "
                         "perjungia rodinius)"),
    "tides_year_help": ("atverti metų rodinį: prognozuojamos paros amplitudės ir išmatuoti "
                        "kraštutiniai lygiai, kur jų yra; reikia šaltinio su prognozėmis "
                        "visiems metams"),
    "tides_makeup_help": ("atverti, kas sukelia potvynius: jų priežastys per mėnesį, metus ir "
                          "ilgąjį Mėnulio ciklą; reikia šaltinio su prognozėmis visiems metams"),

    "sunshine_no_text_help": ("slėpti papildomą tekstą, paliekant vietą ir laikrodį (t "
                              "perjungia)"),
    "sunshine_year_help": ("atverti metų rodinį: kiekviena metų diena kaip dienos ir nakties "
                           "dangaus stulpelis (v perjungia rodinius)"),
    "sunshine_dst_help": ("metų rodinyje rodyti laiko keitimą laipteliais, kiekvieną dieną su "
                          "jos UTC poslinkiu (numatytasis: šiandienos poslinkis visus metus)"),
    "sunshine_hours_help": ("{choices}\nDiena skaičiuojama pagal tradicijos valandas. Maldų "
                            "laikai pagal konkretų metodą ar mokyklą, pvz., islamic-mwl, "
                            "išvardyti 'linecast hours --help'. Numatytosios: jūsų kalbos, jei "
                            "ji turi savas; 'linecast hours' išsaugo pasirinkimą"),

    "moon_no_text_help": "slėpti disko rodinio tekstą (t perjungia; kalendorius nekinta)",
    "moon_month_help": ("atverti mėnesio rodinį: mėnesio fazių kalendorius (v perjungia "
                        "rodinius)"),
    "moon_calendar_help": ("{choices}\nPrideda tradicinį kalendorių ir jo šventes arba Old "
                           "Farmer's Almanac. Numatytasis: jūsų kalbos kalendorius, jei toks "
                           "yra; 'linecast calendar' išsaugo pasirinkimą"),
    "moon_week_start_help": ("diena, nuo kurios prasideda savaitė mėnesio rodinyje. "
                             "Numatytoji: ta, kurią naudoja jūsų šalies kalendoriai; "
                             "'linecast week' išsaugo pasirinkimą"),

    "sky_facing_help": ("kur žiūrėti: pasaulio kryptis (N, NE, E, …) arba azimutas laipsniais "
                        "(numatytasis: į Mėnulį, jei jis virš horizonto, kitaip į ryškią "
                        "planetą, kitaip į pietus)"),
    "sky_at_help": ("atverti dangaus objektą pagal pavadinimą arba katalogo ID (Vega, "
                    "Jupiteris, Orion, M31), priartintą, kad tilptų"),
    "sky_fov_help": ("kiek dangaus laipsnių telpa ekrano plotyje, nuo 6 iki 236 (numatytasis "
                     "110; mastelį keičia + ir -)"),
    # TAS, Tarptautinė astronomijos sąjunga
    "sky_culture_help": ("{choices}\nPiešia kitos tradicijos žvaigždynus ir žvaigždžių vardus "
                         "vietoj TAS; c juos perjungia. Numatytoji: jūsų kalbos dangus, jei toks "
                         "yra; 'linecast culture' išsaugo pasirinkimą"),

    "radar_metric_help": ("metriniai vienetai: Celsijaus laipsniai, km/h (m/s kalbose, kurios "
                          "juos naudoja), kilometrai"),
    "radar_imperial_help": "imperiniai vienetai: Farenheito laipsniai, mph, mylios",
    "radar_zoom_help": "kiek platumos laipsnių rodoma iš viršaus į apačią (numatytasis 6)",
    "radar_theme_help": ("{choices}\nSpalvų skalė, kuria piešiamas lietus ir sniegas; t ją "
                         "parenka. Numatytoji: terminal – skalė iš jūsų terminalo paletės"),
    "radar_layer_help": ("{choices}\nKą rodo žemėlapis: radaro lietų ir sniegą arba valandinę "
                         "palydovinę debesų mozaiką; S juos perjungia. Numatytasis: radar"),
    "radar_layers_help": ("{choices}\nPapildomai: temperatūra kaip atspalvis ir vėjas kaip "
                          "rodyklės; 1 ir 2 juos perjungia. Numatytasis: nė vienas"),
    "radar_source_help": ("librewxr, rainviewer arba iem (NEXRAD, tik JAV): vienas kadrų "
                          "šaltinis vietoj parinkto vietai, kad būtų galima palyginti, ką rodo "
                          "kiekvienas"),

    "maps_metric_help": "metriniai vienetai: kilometrai ir metrai",
    "maps_imperial_help": "imperiniai vienetai: mylios ir pėdos",
    "maps_no_text_help": "slėpti antraštę ir poraštę (t perjungia; f valdo užrašus)",
    "maps_zoom_help": ("kiek platumos laipsnių rodoma iš viršaus į apačią (numatytasis 0.05 "
                       "gatvių rodinyje, 4 reljefo)"),
    "maps_view_help": ("street (gatvių žemėlapis), terrain (reljefas) arba now: reljefo gaublys "
                       "su dienos šviesa ir debesimis, lėtai besisukantis, be teksto ir užrašų "
                       "(t, f, tarpas perjungia). Numatytasis: street"),
    "maps_to_help": "maršrutas iki vietos arba 'lat,lng' nuo pradžios taško",
    "maps_from_help": "maršrutas nuo vietos arba 'lat,lng' (numatytasis: jūsų vieta)",
    "maps_profile_help": "{choices}: kaip keliauti maršrutu (numatytasis car)",

    "completion_description": ("Išvesti apvalkalo užbaigimo scenarijų, apimantį visas komandas, "
                               "parinktis ir trumpuosius pavadinimus"),
    "completion_epilog": ("Bash ir zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: įrašykite scenarijų į "
                          "~/.config/nushell/completions ir įkelkite jį su `use` iš config.nu; "
                          "jis apima trumpuosius pavadinimus, kuriuos iki tol sukūrė "
                          "`linecast link`."),
    "completion_shell_help": "bash, zsh, fish arba nu (nushell)",
    "completion_unknown_shell": "linecast completion: nežinomas apvalkalas „{shell}“",
    "completion_shells": "Tikėtasi vieno iš: {shells}",

    "link_description": "Sukurti (arba pašalinti) trumpąsias komandas kaip nuorodas į linecast",
    "link_dir_help": "kur dėti nuorodas (numatytasis: šalia linecast)",
    "link_remove_help": "pašalinti šios komandos sukurtas nuorodas",
    "link_in": "kataloge {directory}:",
    "link_linked": "{name}: susieta su linecast",
    "link_copied": "{name}: linecast kopija",
    "link_kept": "jau susieta: {names}",
    "link_refused": ("{name}: čia įdiegta kažkas kita, palikta nepakeista (vietoj to: alias "
                     "{name}='linecast {name}')"),
    "link_not_on_path": "Katalogo {directory} nėra jūsų PATH.",
    "link_removed": "pašalinta: {names}",
    "link_none_removed": "nėra ką pašalinti",
    "link_not_ours": "{name}: ne nuoroda į linecast, palikta nepakeista",
    "link_no_binary": ("linecast link reikia įdiegtos linecast programos; paleiskite kaip "
                       "`linecast link`, ne per python -m."),
    "link_not_a_directory": "{directory} nėra katalogas.",
    "link_cannot_write": ("Negalima rašyti kataloge {directory}: {reason}. --dir įdeda nuorodas "
                          "į jūsų katalogą, esantį PATH, pvz., ~/.local/bin."),

    "unknown_command": "linecast: nežinoma komanda „{command}“",
    "did_you_mean": "Ar turėjote omenyje '{command}'?",
    "run_help": "Paleiskite 'linecast --help', kad pamatytumėte, kaip naudoti.",
    "place_not_found": "Vietų, atitinkančių „{query}“, nerasta.",
    "place_off_planet": ("„{query}“ nėra Žemėje: platuma būna nuo -90 iki 90, o ilguma – nuo "
                         "-180 iki 180."),
    "search_failed": "Paieška nepavyko: {error}",
    "location_unknown": "Nepavyko nustatyti vietos.",
    "weather_unavailable": "Nepavyko gauti orų duomenų.",
    "search_usage_flag": "Naudojimas: {prog} --location LAT,LNG",
    "search_usage_or": "      arba: linecast location set LAT,LNG",
    "search_usage": "Naudojimas: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: netinkamas profilis „{profile}“ – pasirinkite {choices}",
    "maps_geocoder_unreachable": "maps: nepavyko pasiekti geokoderio parinkčiai {flag}",
    "radar_unknown_theme": "Nežinoma radaro tema „{theme}“. Temos: {themes}.",
    "radar_unknown_layers": "Nežinomas radaro sluoksnis tarp „{layers}“. Sluoksniai: temp, wind.",
    "radar_unknown_layer": "Nežinomas radaro sluoksnis. Sluoksniai: radar, satellite.",
    "radar_unknown_source": "Nežinomas radaro šaltinis. Šaltiniai: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "ne kryptis: {text}",
    # "pavadinimu" keeps the name in the nominative; {near} after a colon
    "sky_not_found": "danguje nėra nieko pavadinimu {name}",
    "sky_not_found_near": "danguje nėra nieko pavadinimu {name}; gal turėjote omenyje: {near}?",
    "tides_no_station_matching": ("Stočių, atitinkančių „{query}“, nėra. `linecast tides "
                                  "--nearby` išvardys artimiausias stotis."),
    "tides_location_unknown": "Nepavyko nustatyti vietos potvynių stočiai rasti.",
    "tides_no_station": ("100 jūrmylių spinduliu nėra potvynių stoties, o pasaulinis potvynių "
                         "modelis šios vietos neapima (žemyno gilumoje?)."),
    "tides_no_station_try": ("Išbandykite `linecast tides --nearby`, kad pamatytumėte "
                             "artimiausias stotis, arba `linecast tides --station <id arba "
                             "pavadinimas>`."),
    "tides_tidecheck_hint": ("Daugiau stočių: nustatykite LINECAST_TIDECHECK_KEY (nemokamai "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} negalimas stočiai {station}: šis šaltinis neturi "
                               "prognozių visiems metams; išbandykite --month"),
    "tides_nearest": "Artimiausios potvynių stotys:",
    "tides_more_stations": "... ir dar {n}",
    "tides_station_hint": ("Naudokite `linecast tides --station <id arba pavadinimas>`, kad "
                           "pamatytumėte vieną."),
    "tidecheck_used": "TideCheck: šiandien (UTC) panaudota nemokamo plano užklausų: {used} iš {limit}",
    "tidecheck_spent": ("TideCheck: šiandien (UTC) panaudotos visos nemokamo plano užklausos "
                        "({limit}); iki atnaujinimo – tik podėlio rezultatai"),
    "tidecheck_sent": "TideCheck: šiandien (UTC) išsiųsta užklausų: {used}",

    "doctor_description": ("Rodyti, kur linecast laiko failus, ką mato terminale ir kurie "
                           "teikėjai atsako"),
    "doctor_offline_help": "praleisti teikėjų patikras",
    "doctor_json_help": "ta pati ataskaita kaip vienas JSON objektas, klaidų pranešimams",

    # The settings commands.  "X nustatyta: {value}" keeps the value as
    # typed, after the colon.
    "setting_fixed": "fiksuota",
    "setting_overridden": "Išsaugotą nuostatą ({saved}) nustelbia {source}.",
    "setting_run_to_fix": "Paleiskite {commands}, kad ją užfiksuotumėte.",
    "setting_run_to_fix_one": "Paleiskite {commands}, kad užfiksuotumėte vieną.",
    "setting_run_auto_default": "Paleiskite '{command}', kad grįžtumėte prie numatytosios.",
    "setting_run_auto_again": "Paleiskite '{command}', kad nuostata vėl sektų kalbą.",
    "setting_run_auto_instead": "Paleiskite '{command}', kad nuostata sektų kalbą.",
    "setting_help_show": "rodyti dabartinę nuostatą {name} (numatytasis veiksmas)",
    "setting_help_auto_language": "išvalyti išsaugotą nuostatą ir sekti kalbą",
    "config_unsaved": "Nepavyko įrašyti nuostatų į {path}: {reason}",
    "config_unreadable": ("jo nepavyko perskaityti ({error}); pataisykite arba pašalinkite jį ir "
                          "bandykite dar kartą"),
    "config_not_object": ("jame nėra JSON objekto; pataisykite arba pašalinkite jį ir bandykite "
                          "dar kartą"),

    "location_description": "Rodyti arba nustatyti fiksuotą vietą, kuri nustelbia IP geolokaciją",
    "location_help_set": "išsaugoti fiksuotą vietą",
    "location_help_place": "vietovės pavadinimas arba 'lat,lng'",
    "location_help_auto": "išvalyti fiksuotą vietą ir naudoti IP geolokaciją",
    "location_help_search": "išvardyti užklausą atitinkančias vietas",
    "location_help_query": "vietovės pavadinimo dalis",
    "location_auto_tag": "auto (IP geolokacija)",
    "location_run_auto": "Paleiskite 'linecast location auto', kad grįžtumėte prie IP geolokacijos.",
    "location_set": "Vieta nustatyta: {label} ({latlng})",
    "location_auto": "Vieta nustatyta: auto (IP geolokacija)",

    "language_description": "Rodyti arba nustatyti kalbą, kuria rašo linecast",
    "language_help_action": ("rodyti dabartinę kalbą (numatytasis veiksmas), išsaugoti kalbos "
                             "kodą arba auto – sekti terminalo kalbą"),
    "language_epilog": ("Kalbos: {codes}; regioniniai variantai: {variants}. Tinka ir lokalės "
                        "pavadinimas (zh-TW yra zh-Hant, pt_BR yra pt), o kitas dviejų raidžių "
                        "kodas išsaugomas teikėjams, kurie juo skelbia (pvz., Indijos "
                        "įspėjimams), nors visa kita lieka angliškai."),
    "language_invalid": "„{value}“ nėra kalbos kodas; rinkitės iš {codes}",
    "language_unspoken": "linecast šia kalba nerašo, todėl angliškai, išskyrus tai, ką teikėjas turi",
    "language_default": "numatytoji",
    "language_pick": "Paleiskite 'linecast language <code>', kad pasirinktumėte vieną iš:",
    "language_variants": "arba regioninį variantą:",
    "language_run_auto": "Paleiskite 'linecast language auto', kad būtų sekama terminalo kalba.",
    "language_set": "Kalba nustatyta: {code} ({name})",
    "language_auto_locale": "Kalba nustatyta: auto ({code} {name}, iš {source})",
    "language_auto_english": "Kalba nustatyta: auto (anglų)",

    "units_description": "Rodyti arba nustatyti pageidaujamus matavimo vienetus",
    "units_help_metric": "Celsijaus laipsniai, km/h (kai kuriose kalbose m/s), mm ir metrai visur",
    "units_help_imperial": "Farenheito laipsniai, mph, coliai ir pėdos visur",
    "units_help_auto": "išvalyti išsaugotus vienetus ir naudoti jūsų šalies",
    "units_auto_unknown": "auto: šalis nežinoma, todėl metric",
    "units_set_metric": "Vienetai nustatyti: metric (Celsijaus laipsniai, km/h arba m/s, mm, metrai)",
    "units_set_imperial": "Vienetai nustatyti: imperial (Farenheito laipsniai, mph, coliai, pėdos)",
    "units_auto": "Vienetai nustatyti: auto (metriniai; JAV – imperiniai)",

    "wind_description": "Rodyti arba nustatyti vėjo greičio vienetą komandose weather ir radar",
    "wind_help_kmh": "kilometrai per valandą, nepaisant kitų vienetų",
    "wind_help_ms": "metrai per sekundę, nepaisant kitų vienetų",
    "wind_help_mph": "mylios per valandą, nepaisant kitų vienetų",
    "wind_help_kn": "mazgai, nepaisant kitų vienetų",
    "wind_help_auto": "išvalyti išsaugotą vėjo vienetą ir sekti vienetus bei kalbą",
    "wind_auto_tag": "auto: vienetai {units}, {code}",
    "wind_set": "Vėjo greitis nustatytas: {unit}",
    "wind_auto": "Vėjo greitis nustatytas: auto (seka vienetus ir kalbą)",

    "clock_description": "Rodyti arba nustatyti pageidaujamą laikrodžio formatą (12 ar 24 valandų)",
    "clock_help_12": "12 valandų laikrodis visur",
    "clock_help_24": "24 valandų laikrodis visur",
    "clock_help_auto": "išvalyti išsaugotą laikrodį ir naudoti jūsų šalies",
    "clock_value": "{n} valandų",
    "clock_auto_unknown": "auto: šalis nežinoma, todėl 24 valandų",
    "clock_set": "Laikrodis nustatytas: {n} valandų",
    "clock_auto": "Laikrodis nustatytas: auto (seka šalį)",

    "week_description": ("Rodyti arba nustatyti, nuo kurios dienos prasideda savaitė Mėnulio "
                         "mėnesio rodinyje"),
    "week_help_monday": "savaitė visur prasideda pirmadienį",
    "week_help_sunday": "savaitė visur prasideda sekmadienį",
    "week_help_saturday": "savaitė visur prasideda šeštadienį",
    "week_help_auto": "išvalyti išsaugotą savaitės pradžią ir naudoti jūsų šalies",
    "week_auto_unknown": "auto: šalis nežinoma, todėl monday",
    "week_set": "Savaitės pradžia nustatyta: {week}",
    "week_auto": "Savaitės pradžia nustatyta: auto (seka šalį)",

    "dewpoint_description": "Rodyti arba nustatyti rasos taško liniją valandiniame grafike",
    "dewpoint_help_off": "be rasos taško linijos valandiniame grafike",
    "dewpoint_help_on": "rasos taškas blankia linija už valandinės temperatūros kreivės",
    "dewpoint_help_auto": "išvalyti išsaugotą nuostatą (numatytoji – off)",
    "dewpoint_set": "Rasos taško linija nustatyta: {value}",
    "dewpoint_auto": "Rasos taško linija nustatyta: auto (numatytoji – off)",

    "dates_description": "Rodyti arba nustatyti kalendorių, kuriuo rašomos datos",
    "dates_help_gregorian": "Grigaliaus kalendoriaus datos visomis kalbomis",
    "dates_help_solar_hijri": ("Saulės hidžros datos, Irano civilinis kalendorius, visomis "
                               "kalbomis"),
    "dates_auto_tag": "auto: solar-hijri su --lang fa, kitaip gregorian",
    "dates_set": "Datos nustatytos: kalendorius {choice} visomis kalbomis",
    "dates_auto": "Datos nustatytos: auto (solar-hijri su --lang fa, kitaip gregorian)",

    "digits_description": "Rodyti arba nustatyti, kokiais skaitmenimis rašomi skaičiai",
    "digits_help_latin": "0-9 visomis kalbomis",
    "digits_help_native": ("kalbos savi skaitmenys (persų kalboje ۰-۹); kalboms be savų "
                           "skaitmenų tai neturi įtakos"),
    "digits_auto_tag": "auto: kalbos savi skaitmenys, kur jie yra, kitaip 0-9",
    "digits_set_latin": "Skaitmenys nustatyti: 0-9 visomis kalbomis",
    "digits_set_native": "Skaitmenys nustatyti: kiekvienos kalbos savi, kur jie yra",
    "digits_auto": "Skaitmenys nustatyti: auto (kalbos savi skaitmenys, kur jie yra, kitaip 0-9)",

    "icons_description": "Rodyti arba nustatyti pageidaujamą piktogramų rinkinį",
    "icons_help_nerd": "Nerd Font glifai visur (šriftas turi būti Nerd Font)",
    "icons_help_emoji": "standartiniai jaustukai visur",
    "icons_help_plain": "paprastas Unicode visur",
    "icons_help_auto": "išvalyti išsaugotas piktogramas ir parinkti pagal terminalą",
    "icons_detected": "Parinkta pagal terminalą; peradresuota išvestis visada plain.",
    "icons_set_nerd": "Piktogramos nustatytos: nerd (Nerd Font glifai)",
    "icons_set_emoji": "Piktogramos nustatytos: emoji (standartiniai jaustukai)",
    "icons_set_plain": "Piktogramos nustatytos: plain (paprastas Unicode)",
    "icons_auto": "Piktogramos nustatytos: auto (parenkamos pagal terminalą)",

    "calendar_description": "Rodyti arba nustatyti tradicinį kalendorių, kurį rodo Mėnulis",
    "calendar_help_chinese": "农历 – mėnesiai nuo jaunačių UTC+8",
    "calendar_help_japanese": "旧暦 – tos pačios taisyklės UTC+9",
    "calendar_help_korean": "음력 – tos pačios taisyklės UTC+9",
    "calendar_help_vietnamese": "âm lịch – tos pačios taisyklės UTC+7",
    "calendar_help_thai": "จันทรคติไทย – Suriyayart aritmetika, su วันพระ ir šventėmis",
    "calendar_help_hawaiian": ("Kaulana Mahina – naktys skaičiuojamos nuo pirmojo matomo "
                               "pjautuvo virš Hawaiʻi"),
    "calendar_help_samoan": ("Amerikos Samoa – naktys skaičiuojamos nuo pirmojo matomo "
                             "pjautuvo virš Pago Pago"),
    "calendar_help_chamorro": ("Guamas – naktys skaičiuojamos nuo pirmojo matomo pjautuvo virš "
                               "Hagåtña"),
    "calendar_help_refaluwasch": ("CNMI – tos pačios naktys, kartu CHamoru ir Refaluwasch "
                                  "pavadinimai"),
    "calendar_help_islamic": ("Umm al-Qura – hidžros data pagal Saudo Arabijos civilinę "
                              "taisyklę, su ramadanu, abiem Id ir kitomis šventėmis"),
    "calendar_help_hebrew": ("Hebrajų kalendorius – data pagal fiksuotą kalendorių, su Roš "
                             "Hašana, Pesachu ir kitomis šventėmis"),
    "calendar_help_icelandic": ("Misseristal – senojo islandų kalendoriaus vasaros ir žiemos "
                                "savaitės, jo mėnesiai nuo Harpa iki Einmánuður ir pavadintos "
                                "dienos bei mėnuliai"),
    "calendar_help_almanac": ("Old Farmer's Almanac – sodininkystė pagal Mėnulį ir solunariniai "
                              "periodai"),
    "calendar_help_none": "jokių kalendoriaus eilučių, nepaisant kalbos",
    "calendar_help_auto": "išvalyti išsaugotą kalendorių ir sekti kalbą",
    "calendar_natural": ("chinese su --lang zh, japanese su ja, korean su ko, vietnamese su vi, "
                         "thai su th, islamic su fa arba ar, hebrew su he, icelandic su is; "
                         "kitaip none"),
    "calendar_set_none": "Kalendorius išjungtas; Mėnulio skydelis rodo tik fazės eilutes",
    "calendar_set_lunisolar": ("Kalendorius nustatytas: {choice}; Mėnulis rodo mėnulio "
                               "kalendoriaus datą, saulės terminą ir artimiausią šventę visomis "
                               "kalbomis"),
    "calendar_set_hawaiian": ("Kalendorius nustatytas: {choice}; Mėnulis pavadina kiekvieną "
                              "naktį – pō mahina, jos anahulu ir patarimą – visomis kalbomis"),
    "calendar_set_samoan": ("Kalendorius nustatytas: {choice}; Mėnulis pavadina kiekvieną "
                            "naktį pagal Amerikos Samoa mėnulio kalendorių – nuo Masina Fou iki "
                            "Masina Maunā – visomis kalbomis"),
    "calendar_set_chamorro": ("Kalendorius nustatytas: {choice}; Mėnulis pavadina kiekvieną "
                              "naktį pagal Guamo mėnulio kalendorių – nuo Sinahen Håcha iki "
                              "Sinahi – visomis kalbomis"),
    "calendar_set_refaluwasch": ("Kalendorius nustatytas: {choice}; Mėnulis pavadina kiekvieną "
                                 "naktį pagal CNMI mėnulio kalendorių, CHamoru pavadinimą su "
                                 "Refaluwasch šalia, visomis kalbomis"),
    "calendar_set_islamic": ("Kalendorius nustatytas: {choice}; Mėnulis rodo hidžros datą "
                             "pagal Umm al-Qura kalendorių, ateinantį mėnesį ir artimiausią "
                             "šventę visomis kalbomis"),
    "calendar_set_hebrew": ("Kalendorius nustatytas: {choice}; Mėnulis rodo hebrajų datą, "
                            "ateinantį mėnesį ir artimiausią šventę visomis kalbomis"),
    "calendar_set_icelandic": ("Kalendorius nustatytas: {choice}; Mėnulis rodo vasaros ar "
                               "žiemos savaitę, mėnesį ir pavadintas senojo islandų kalendoriaus "
                               "dienas bei mėnulius visomis kalbomis"),
    "calendar_set_thai": ("Kalendorius nustatytas: {choice}; Mėnulis rodo mėnulio kalendoriaus "
                          "datą, ateinantį วันพระ ir artimiausią šventę visomis kalbomis"),
    "calendar_set_almanac": ("Kalendorius nustatytas: {choice}; Mėnulis rodo Old Farmer's "
                             "Almanac sodininkystės taisyklę ir dienos solunarinius periodus "
                             "visomis kalbomis"),
    "calendar_auto": ("Kalendorius nustatytas: auto (chinese su --lang zh, japanese su ja, korean "
                      "su ko, vietnamese su vi, thai su th, islamic su fa arba ar, hebrew su he, "
                      "icelandic su is; kitaip none)"),

    "hours_description": "Rodyti arba nustatyti valandų sistemą, kuria sunshine skaičiuoja dieną",
    "hours_help_halachic": ("zmanim pagal Gr\"a: nuo saulėtekio iki saulėlydžio dvylika valandų, "
                            "su dienos žymomis"),
    "hours_help_halachic_mga": ("zmanim pagal Magen Avraham: nuo alot iki tzeit, po "
                                "septyniasdešimt dvi minutes iš abiejų pusių"),
    "hours_help_roman": "dvylika horae dieną, keturios vigiliae naktį",
    "hours_help_japanese": "不定時法 – šeši dienos ir šeši nakties koku, pagal Edo varpus",
    "hours_help_islamic": ("maldų laikai, nuo Fajr iki Isha, pagal šalies metodą, ir pasninkas "
                           "per ramadaną"),
    "hours_help_islamic_hanafi": "tas pats, su Hanafi mokyklos Asr",
    "hours_help_islamic_shafii": "tas pats, su Shafi'i mokyklos Asr",
    # {name} is the body's name in English, which stands in quotes
    "hours_help_method": "metodas „{name}“",
    "hours_help_swahili": ("suahilių laikas: saa 1 asubuhi yra septinta ryto, saa 1 usiku – "
                           "septinta vakaro"),
    "hours_help_none": "jokių valandų, nepaisant kalbos",
    "hours_help_auto": "išvalyti išsaugotas valandas ir sekti kalbą",
    "hours_natural": "swahili su --lang sw, kitaip none",
    "hours_run_to_choose": "Paleiskite {commands}, kad diena būtų skaičiuojama pagal vieną iš jų.",
    "hours_run_auto": "Paleiskite '{command}', kad išvalytumėte nuostatą.",
    "hours_set_none": "Valandos išjungtos; sunshine rodo civilinį laikrodį",
    "hours_set_halachic": ("Valandos nustatytos: {choice}; sunshine skaičiuoja dieną pagal "
                           "Gr\"a zmanim: dvylika valandų nuo saulėtekio iki saulėlydžio ir dienos "
                           "žymos nuo alot iki tzeit"),
    "hours_set_halachic_mga": ("Valandos nustatytos: {choice}; sunshine skaičiuoja dieną pagal "
                               "Magen Avraham zmanim: dvylika valandų nuo alot iki tzeit, po "
                               "septyniasdešimt dvi minutes iš abiejų Saulės pusių"),
    "hours_set_roman": ("Valandos nustatytos: {choice}; sunshine skaičiuoja dieną pagal dvylika "
                        "dienos horae ir keturias nakties vigiliae"),
    "hours_set_japanese": ("Valandos nustatytos: {choice}; sunshine skaičiuoja dieną pagal šešis "
                           "dienos ir nakties koku, nuo 明六つ iki 暮六つ, kaip juos mušė Edo "
                           "varpai"),
    "hours_set_islamic": ("Valandos nustatytos: {choice}; sunshine skaičiuoja dieną pagal "
                          "maldų laikus, nuo Fajr iki Isha, pagal šalies metodą, ir rodo pasninką per "
                          "ramadaną"),
    "hours_set_swahili": ("Valandos nustatytos: {choice}; sunshine skaičiuoja dieną pagal "
                          "suahilių laiką: dvylika valandų nuo šeštos ryto ir dvylika nuo šeštos vakaro, "
                          "saa 1 asubuhi yra septinta"),
    "hours_set_islamic_hanafi": ("Valandos nustatytos: {choice}; sunshine skaičiuoja dieną pagal "
                                 "maldų laikus su vėlesniu Hanafi mokyklos Asr"),
    "hours_set_islamic_shafii": ("Valandos nustatytos: {choice}; sunshine skaičiuoja dieną pagal "
                                 "maldų laikus su Shafi'i mokyklos Asr, nepaisant šalies"),
    "hours_set_method": ("Valandos nustatytos: {choice}; sunshine skaičiuoja dieną pagal maldų "
                         "laikus, metodą „{name}“, nepaisant šalies"),
    "hours_auto": "Valandos nustatytos: auto (swahili su --lang sw, kitaip none)",

    "culture_description": ("Rodyti arba nustatyti dangaus tradiciją, kurią piešia komanda sky: "
                            "kieno žvaigždynus ir žvaigždžių vardus ji naudoja"),
    "culture_help_none": "TAS dangus, nepaisant kalbos",
    "culture_help_auto": "išvalyti išsaugotą tradiciją ir sekti kalbą",
    "culture_natural": "chinese su --lang zh; kitaip TAS dangus",
    "culture_run_to_fix": ("Paleiskite 'linecast culture NAME', kad užfiksuotumėte vieną; jas "
                           "išvardija 'linecast culture --help'."),
    "culture_set_none": "Tradicija išjungta; dangus rodo TAS žvaigždynus ir vardus",
    # {title} stands in brackets, as SKY_CULTURES gives it
    "culture_set": ("Tradicija nustatyta: {choice} ({title}); dangus piešia jos žvaigždynus ir "
                    "žvaigždžių vardus visomis kalbomis"),
    "culture_auto": "Tradicija nustatyta: auto (chinese su --lang zh; kitaip TAS dangus)",
}


DOCTOR = {
    "paths": "keliai",
    "terminal": "terminalas",
    "preferences": "nuostatos",
    "environment": "aplinka",
    "providers": "teikėjai",
    "version": "versija",
    "platform": "platforma",
    "install": "diegimas",
    # The settings file's row, beside the preferences' section, nuostatos
    "settings": "konfigūracija",
    # Podėlis, the Lithuanian word for a cache
    "cache": "podėlis",
    "map_tiles": "plytelės",
    "color": "spalvos",
    "size": "dydis",
    "icons": "piktogramos",
    "glyph_check": "glifų patikra",
    "glyph_width": "glifų plotis",
    "theme": "tema",
    # "iš dešinės į kairę" would widen the column; the row says who
    # orders right-to-left writing
    "right_to_left": "rašymo kryptis",
    "script_check": "rašto patikra",
    "units": "vienetai",
    "wind": "vėjas",
    "clock": "laikrodis",
    "dewpoint": "rasos taškas",
    "week": "savaitė",
    "dates": "datos",
    "digits": "skaitmenys",
    "location": "vieta",
    "language": "kalba",
    "calendar": "kalendorius",
    "culture": "tradicija",
    "hours": "valandos",
    "install_temporary": "laikinas (get.sh); `pip install linecast`, kad liktų",
    "settings_exists": "yra; {keys}",
    "settings_ignored": "{name} (nepaisoma)",
    "settings_no_keys": "raktų nėra",
    "not_created": "dar nesukurta",
    "cache_exists": "yra; {count} failų, {size}",
    "cache_exists_one": "yra; {count} failas, {size}",
    "cache_exists_few": "yra; {count} failai, {size}",
    "more_than": "daugiau nei {count}",
    "cache_writable": "galima rašyti",
    "cache_not_writable": "rašyti NEGALIMA ({reason})",
    "map_tiles_size": "iš jų {size} (riba {cap}, valoma paleidžiant maps)",
    "cache_legacy": "senoji vieta; ~/Library/Caches/linecast perims, kai ši bus pašalinta",
    "size_unknown": "nežinomas (ne terminalas)",
    # A variable, kintamasis
    "unset": "nenustatytas",
    # Agrees with the row's "vieta"
    "set": "nustatyta",
    "not_tty": "stdout nėra tty",
    "theme_classic": "fiksuota paletė (--classic-colors)",
    "theme_probed": "terminalo paletė (užklausta)",
    "theme_not_tty": "fiksuota paletė (neužklausta: stdout nėra tty)",
    "theme_no_answer": "fiksuota paletė (terminalas neatsakė į užklausą)",
    "theme_tmux": "{name} viduje; terminalo paletei perduoti reikia tmux 3.6 ar naujesnio",
    "icons_nerd": "nerd font (šis terminalas turi glifus)",
    "icons_emoji": ("emoji (interaktyvus terminalas; paleiskite 'linecast icons nerd', jei jūsų "
                    "šriftas – Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout nėra tty)",
    "icons_plain_console": ("plain (nežinoma, ar ši konsolė piešia jaustukus; 'linecast icons' "
                            "parenka rinkinį)"),
    "glyphs_measured": "paties terminalo atsakymai",
    "glyphs_assumed": "numanoma; terminalas neatsakė į užklausą",
    "bidi_off": "netvarkoma (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminalas (LINECAST_BIDI=terminal) sutvarko kiekvieną dalį ir "
                          "sujungia raides ten, kur jas išdėsto linecast"),
    "bidi_terminal_known": ("{terminal} sutvarko kiekvieną dalį ir sujungia raides ten, kur jas "
                            "išdėsto linecast"),
    "bidi_misplaces": ("{terminal} tai, kas eina po teksto iš dešinės į kairę, piešia per toli "
                       "dešinėje, o linecast to pataisyti negali: persų, arabų ar hebrajų kalbai "
                       "naudokite kitą terminalą"),
    "bidi_reads_backwards": ("jei persų, arabų ar hebrajų tekstas skaitomas atbulai, terminalo "
                             "dvikryptis atvaizdavimas išjungtas: nustatykite "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast sutvarko ir sujungia raides ir prašo terminalo piešti jas taip, "
                      "kaip išsiųstos"),
    "bidi_tmux": ("tmux viduje užklausa pasiekia išorinį terminalą tik su 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "potvyniai {units} ({source})",
    "location_auto": "auto (IP geolokacija)",
    "nothing_set": "nieko nenustatyta",
    "providers_skipped": "praleista (--offline)",
}
