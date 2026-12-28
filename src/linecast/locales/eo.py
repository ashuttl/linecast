"""Esperanto.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Esperanto"


SETTINGS = {
    "decimal": ",",
}


DAY_NAMES = ["lun", "mar", "mer", "ĵaŭ", "ven", "sab", "dim"]


FULL_DAY_NAMES = ["lundo", "mardo", "merkredo", "ĵaŭdo", "vendredo", "sabato", "dimanĉo"]


MONTHS = ["jan", "feb", "mar", "apr", "maj", "jun",
          "jul", "aŭg", "sep", "okt", "nov", "dec"]
FULL_MONTHS = ["januaro", "februaro", "marto", "aprilo", "majo", "junio",
               "julio", "aŭgusto", "septembro", "oktobro", "novembro", "decembro"]


# As Vikipedio's Persa kalendaro writes them
SOLAR_HIJRI_MONTHS = {
    "farvardin": "Farvardin",
    "ordibehesht": "Ordibeheŝt",
    "khordad": "Ĥordad",
    "tir": "Tir",
    "mordad": "Mordad",
    "shahrivar": "Ŝahrivar",
    "mehr": "Mehr",
    "aban": "Aban",
    "azar": "Azar",
    "dey": "Dej",
    "bahman": "Bahman",
    "esfand": "Esfand",
}


MOON_PHASES = ["Novluno", "Kreskanta lunarko", "Unua kvarono", "Kreskanta ĝiba luno",
               "Plenluno", "Malkreskanta ĝiba luno", "Lasta kvarono", "Malkreskanta lunarko"]


HELP = {
    "settings": "agordoj",
    "save_settings": "Konservi ŝanĝojn",
    "unsaved": "ne konservita",
    "saved": "konservita",
    "settings_saved": "Konservita kiel defaŭlto.",
    "hint_colors": "koloroj",
    "hint_mode": "reĝimo",
    "hint_view": "ŝanĝi vidon",
    "weather_views": "prognozo / monato / jaro",
    "month_colors": "temperaturo / devio de la mezumo",
    "history_refresh": "ĝisdatigi horan historion",
    "hint_help": "helpo",
    "key_wheel": "rado",
    "key_space": "spaco",
    "key_hover": "ŝvebo",
    "key_click": "klako",
    "key_drag": "treno",
    "key_enter": "enter",
    "forecast": "foliumi la prognozon",
    "now": "reveni al nun",
    "alert": "legi averton",
    "radar_hover": "legi avertojn, temperaturon kaj venton",
    "browser": "malfermi la averton en la retumilo",
    "refresh": "aktualigi la prognozon",
    "time30": "movi la tempon je 30 minutoj",
    "time15": "movi la tempon je 15 minutoj",
    "year": "taga / jara vido",
    "bar_colors": "koloroj de stangoj",
    "sun_times": "horoj de sunleviĝo kaj sunsubiro",
    "turn_moon": "turni la Lunon",
    "hide_text": "kaŝi / montri la tekston",
    "calendar": "disko / kalendaro",
    "months": "movi je unu monato",
    "years": "movi je unu jaro",
    "days": "movi je unu tago",
    "ends": "komenco / fino",
    "tide_views": "taga / monata / jara / konsista vido",
    "tide_views_no_year": "taga / monata vido",
    "tide_times": "la akvonivelo je tiu horo",
    "moon_times": "fazo kaj horoj de leviĝo / subiro",
    "day": "malfermi la tagon en la diska vido",
    "look": "ĉirkaŭrigardi",
    "target": "al la celo; denove al ĝia leviĝo",
    "figures": "figuroj / nomoj de la konstelacioj",
    "cultures": "ĉielaj tradicioj",
    "calendars": "tradiciaj kalendaroj",
    "play_time": "kuri la tempon: horo / tago / semajno en sekundo",
    "compass": "rigardi al N, NO, O, SO, S, SU, U, NU",
    "zenith": "rigardi rekte supren",
    "moon": "rigardi al la Luno, kiam ĝi estas supre",
    "frames": "paŝi tra la bildoj kaj paŭzi",
    "play": "ludi / paŭzi (paŭzo revenas al nun)",
    "temperature": "temperatura tavolo",
    "wind": "venta tavolo",
    "alerts": "averta tavolo",
    "theme": "elekti etoson",
    "satellite": "radaro / satelito",
    "help_title": "klavoj",
    "help_close": "esc fermi",
    "help_pan": "ŝovi",
    "help_hover": "identigi",
    "help_zoom": "zomi",
    "help_search": "serĉi",
    "help_keys": "ĉi tiu listo",
    "help_quit": "eliri",
}


WEATHER = {
    "month_temperature": "Hora temperaturo",
    "month_departure": "Devio de la hora mezumo de {span}",
    "month_from_average": "{value} rilate al la mezumo",
    "month_at_average": "mezumo",
    "month_estimate": "Lastatempa modela takso",
    "month_repeat": "Ripetita horo: mezumo de ambaŭ valoroj",
    "month_small": "Ĉi tiu vido bezonas almenaŭ {cols} kolumnojn kaj {rows} vicojn.",
    "month_loading": "Ŝargante horan historion…",
    "month_unavailable": "Hora historio ne disponeblas.",
    "month_partial": "Parto de la hora historio ne disponeblas.",
    "month_average": "Mezumo: sama horo, datoj ene de sep tagoj, dek jaroj.",
    "month_rows": "Du tagoj en ĉiu vico ĉe malaltaj terminaloj; ŝvebu por legi ambaŭ.",
    "month_missing": "Mankantaj horoj restas malplenaj; ripetitaj horoj estas mezumataj.",
    "month_extremes": "Dekstra kolumno: plej malalta kaj plej alta hora valoro de ĉiu vico.",
    "today": "Hodiaŭ",
    "today_short": "hod.",
    "forecast_stale": "Ĉi tiu prognozo devenas de {day}; pli novan ne eblis ricevi.",
    "forecast_stale_at": "Ĉi tiu prognozo devenas de {day}; pli novan ne eblis ricevi je {time}.",
    "forecast_fetching": "Ricevas pli novan prognozon…",
    "loading": "Ŝargante",
    "alerts_unavailable": "Ne eblis kontroli avertojn.",
    "alerts_stale": "Avertoj ĝisdatigitaj je {when}; pli novajn ne eblis ricevi.",
    "retry_run": "Rulu denove por reprovi.",
    "retry_key": "Premu r por reprovi.",
    "credit_forecast": "Veterdatumoj: {source}",
    "credit_alerts": "Avertoj: {source}",
    "credit_current": "Nuna vetero: {source}",
    "credit_observed": "Observita je {time} ĉe {place}, {distance} for",
    "precip_inch": "″",
    # Esperanto sets units off with a space: 3 mm, 12 km/h.
    "metric_unit_sep": "\u00a0",
    "feels": "sentiĝas",
    "wind": "Vento",
    "gusts": "ekblovoj",
    "humidity": "Humideco",
    "chance": "probablo {p}",
    "chance_of": "probablo de {what} {p}",
    "amount_between": "{amount} inter {a} kaj {b}",
    "amount_all_day": "{amount} dum la tuta tago",
    "cloud": "Nuboj {p}",
    "heaviest_around": "plej forte ĉirkaŭ {time}",
    "dew_pt": "Rosp.",
    "uv": "UV",
    "aqi": "AQI",
    "until": "ĝis {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Pro la alta humideco sentiĝas pli varme",
    "feels_sun": "Pro la suno sentiĝas pli varme",
    "feels_wind": "Pro la vento sentiĝas pli malvarme",
    "feels_dry": "Pro la seka aero sentiĝas pli malvarme",
    # The weather is impersonal in Esperanto: "estas varme", not
    # "estas varma", so the comparisons are adverbs.
    "same_temp": "proksimume la sama kiel {ref_day}",
    "bit_warmer": "iom pli alta ol {ref_day}",
    "bit_cooler": "iom pli malalta ol {ref_day}",
    "warmer": "pli alta ol {ref_day}",
    "cooler": "pli malalta ol {ref_day}",
    "much_warmer": "multe pli alta ol {ref_day}",
    "much_cooler": "multe pli malalta ol {ref_day}",
    "today_subj": "La hodiaŭa maksimuma temperaturo",
    "tomorrow_subj": "La morgaŭa maksimuma temperaturo",
    "yesterday": "la hieraŭa",
    "today_ref": "la hodiaŭa",
    "will_be": "{subject} estos {comparison}",
    "ending": "{desc} ĉesos {time}",
    "continuing": "{desc} daŭros la tutan tagon",
    "ending_becoming": "{desc} {peak_time} transiros en {peak_art} kaj ĉesos {time}",
    "continuing_becoming": "{desc} {peak_time} transiros en {peak_art} kaj daŭros la tutan tagon",
    "starting": "{desc} verŝajne komenciĝos {time}",
    "starting_becoming": "{desc} verŝajne komenciĝos {time} kaj {peak_time} transiros en {peak_art}",
    "shortly": "baldaŭ",
    "in_about_an_hour": "post ĉirkaŭ unu horo",
    "in_a_couple_hours": "post kelkaj horoj",
    "around": "ĉirkaŭ {time}",
    "around_noon": "ĉirkaŭ tagmezo",
    # Tomorrow's hours, and a span of hours in one day
    "around_tomorrow": "morgaŭ ĉirkaŭ {time}",
    "span_hours": "de {start} ĝis {end}",
    "span_hours_tomorrow": "morgaŭ de {start} ĝis {end}",
    "noon": "tagmezo",
    "midnight": "noktomezo",
    "same_time": "samtempe",
    # After "ĝis", for a deadline the sentence before has named
    "same_time_by": "tiam",
    "overnight": "dum la nokto",
    "early_tomorrow_morning": "morgaŭ frumatene",
    "tomorrow_morning": "morgaŭ matene",
    "tomorrow_afternoon": "morgaŭ posttagmeze",
    "tomorrow_evening": "morgaŭ vespere",
    "on_day": "je {day}",
    "past_precip": "En la lastaj 24\u00a0horoj falis {amt} da {ptype}",
    "snow": "neĝo",
    "rain": "pluvo",
    "mixed_precip": "miksitaj precipitaĵoj",
    "Snow": "Neĝo",
    "Rain": "Pluvo",
    "Mix": "Mikso",
    "alert_unnamed": "Nekonata",
    "q_to_close": "q por fermi",
    "o_to_open": "o por malfermi en la retumilo",
    "scroll": "rulumi",
    "space_to_now": "spaco por reveni al nun",
    "hist_near_avg": "ĉirkaŭ la mezumo",
    "hist_above_avg": "{diff} super la mezumo",
    "hist_below_avg": "{diff} sub la mezumo",
    "avg": "mezumo",
    "of_water": "{amt} da akvo",
    "degrees": "{n}\u00a0gradoj",
    "warmer_by": "je {diff} pli alta ol {ref_day}",
    "cooler_by": "je {diff} pli malalta ol {ref_day}",
    "starting_chance": "{desc} eble komenciĝos {time}",
    "starting_chance_becoming": "{desc} eble komenciĝos {time} kaj {peak_time} transiros en {peak_art}",
    "starting_sure": "{desc} komenciĝos {time}",
    "starting_sure_becoming": "{desc} komenciĝos {time} kaj {peak_time} transiros en {peak_art}",
    "continuing_night": "{desc} daŭros la tutan nokton",
    "continuing_night_becoming": "{desc} {peak_time} transiros en {peak_art} kaj daŭros la tutan nokton",
    "more_later": "{desc} revenos {time}",
    # A snowfall as a sentence gives it, {amount} below
    "snow_about": "proksimume {amt}",
    "snow_about_inch": "proksimume unu colo",
    "snow_under_inch": "malpli ol unu colo",
    "snow_by": "ĝis {time} falos {amount} da neĝo",
    # Before the snow turns to rain, after the sentence that says when
    "snow_first": "unue falos {amount} da neĝo",
    # The total on the sentence about the snow itself.  "Post" would
    # come twice after "ĉesos post kelkaj horoj"
    "snow_more_ending": "{sentence}, kaj ĝis tiam falos ankoraŭ {amount}",
    "snow_more_by": "{sentence}, ankoraŭ {amount} ĝis {time}",
    "snow_in_all": "{sentence}, entute {amount}",
    "fog_ending": "La nebulo malaperos {time}",
    "fog_continuing": "La nebulo daŭros la tutan tagon",
    "fog_continuing_night": "La nebulo daŭros la tutan nokton",
    "fog_starting": "{time} estos nebulo",
    "fog_starting_ending": "{time} estos nebulo, kiu malaperos {end}",
    "then_early_morning": "frumatene",
    "then_morning": "matene",
    "then_later_morning": "pli malfrue matene",
    "then_afternoon": "posttagmeze",
    "then_later_afternoon": "pli malfrue posttagmeze",
    "then_evening": "vespere",
    "then_later_evening": "pli malfrue vespere",
    "this_morning": "ĉi-matene",
    "this_afternoon": "ĉi-posttagmeze",
    "this_evening": "ĉi-vespere",
    "tonight": "ĉi-nokte",
    "sky_clearing": "La ĉielo sereniĝos {time}",
    "sky_clouding": "La ĉielo nubiĝos {time}",
    "on_full_day": "{day}n",
    "rain_next_chance": "{time} eble estos {desc}",
    "rain_next_likely": "{time} verŝajne estos {desc}",
    "rain_next": "{time} estos {desc}",
    "on_two_days": "{first}n kaj {second}n",
    "from_day_to_day": "de {first} ĝis {last}",
    "rain_run_heaviest": "{sentence}, plej forte {day}",
    "tomorrow_and_day": "morgaŭ kaj {second}n",
    "from_tomorrow_to_day": "de morgaŭ ĝis {last}",
    "on_tomorrow": "morgaŭ",
    "rain_run_with": "{sentence}, kun {with} {day}",
    "rain_run_then": "{sentence}, poste {with} {day}",
    "rain_run_heaviest_with": "{sentence}, plej forte {day}, kun {with}",
    "gusts_to": "Ekblovoj atingos {speed} {time}",
    "with_gusts": "{sentence}, kun ekblovoj ĝis {speed}",
    "freeze_tonight": "{time} frostos, kaj la temperaturo falos ĝis {temp}",
    "freeze_light": "{time} frostos",
    "feels_ahead_hot": "{time} la sentata temperaturo altiĝos ĝis {temp}",
    "feels_ahead_hot_humid": "Pro la alta humideco la sentata temperaturo {time} altiĝos ĝis {temp}",
    "feels_ahead_hot_sun": "Pro la suno la sentata temperaturo {time} altiĝos ĝis {temp}",
    "feels_ahead_cold": "{time} la sentata temperaturo malaltiĝos ĝis {temp}",
    "feels_ahead_cold_wind": "Pro la vento la sentata temperaturo {time} malaltiĝos ĝis {temp}",
    "degrees_one": "{n}\u00a0grado",
    "will_be_then": "La maksimuma temperaturo estos {comparison}",
    "high_up_to": "{time} la temperaturo altiĝos ĝis {temp}",
    "high_only_up_to": "{time} la temperaturo altiĝos nur ĝis {temp}",
    "highs_warmer": "{day} varmiĝos",
    "highs_cooler": "{day} malvarmiĝos",
    "highs_much_warmer": "{day} multe varmiĝos",
    "highs_much_cooler": "{day} multe malvarmiĝos",
    "highs_then_cooler": "{change}, poste denove malvarmiĝos {then}",
    "highs_then_warmer": "{change}, poste denove varmiĝos {then}",
    "ending_heavier": "{desc} {peak_time} plifortiĝos kaj ĉesos {time}",
    "continuing_heavier": "{desc} {peak_time} plifortiĝos kaj daŭros la tutan tagon",
    "continuing_night_heavier": "{desc} {peak_time} plifortiĝos kaj daŭros la tutan nokton",
    "starting_heavier": "{desc} verŝajne komenciĝos {time} kaj {peak_time} plifortiĝos",
    "starting_chance_heavier": "{desc} eble komenciĝos {time} kaj {peak_time} plifortiĝos",
    "starting_sure_heavier": "{desc} komenciĝos {time} kaj {peak_time} plifortiĝos",
    # Likely over a span of hours, or in a part of the day, nothing
    # "begins": it occurs.  Sure over a span likewise
    "starting_span": "{desc} verŝajne okazos {time}",
    "starting_span_becoming": "{desc} verŝajne okazos {time} kaj {peak_time} transiros en {peak_art}",
    "starting_span_heavier": "{desc} verŝajne okazos {time} kaj {peak_time} plifortiĝos",
    "starting_sure_span": "{desc} okazos {time}",
    # The end after a start a span could not hold
    "starting_ending": "{sentence}, kaj ĉesos {time}",
}


CONDITIONS = {
    0: "Klara ĉielo", 1: "Plejparte klara", 2: "Parte nuba", 3: "Tute nuba",
    45: "Nebulo", 48: "Prujna nebulo",
    51: "Malforta pluveto", 53: "Pluveto", 55: "Densa pluveto",
    56: "Glacia pluveto", 57: "Glacia pluveto",
    61: "Malforta pluvo", 63: "Pluvo", 65: "Forta pluvo",
    66: "Glacia pluvo", 67: "Glacia pluvo",
    71: "Malforta neĝo", 73: "Neĝo", 75: "Forta neĝo", 77: "Neĝgrajnoj",
    80: "Malfortaj pluvoj", 81: "Pluvoj", 82: "Pluvego",
    85: "Malforta neĝado", 86: "Forta neĝado",
    95: "Fulmotondro", 96: "Fulmotondro", 99: "Fulmotondro",
    "mostly_cloudy": "Plejparte nuba",
}


PRECIP = {
    51: "malforta pluveto", 53: "pluveto", 55: "densa pluveto",
    56: "glacia pluveto", 57: "glacia pluveto",
    61: "malforta pluvo", 63: "pluvo", 65: "forta pluvo",
    66: "glacia pluvo", 67: "glacia pluvo",
    71: "malforta neĝo", 73: "neĝo", 75: "forta neĝo", 77: "neĝgrajnoj",
    80: "malfortaj pluvoj", 81: "pluvoj", 82: "pluvego",
    85: "malforta neĝado", 86: "forta neĝado",
    95: "fulmotondro", 96: "fulmotondro", 99: "fulmotondro",
}


# Esperanto turns one thing into another with "en" and the
# accusative of direction: "transiros en fulmotondron".
PRECIP_PARTITIVES = {
    51: "malfortan pluveton", 53: "pluveton", 55: "densan pluveton",
    56: "glacian pluveton", 57: "glacian pluveton",
    61: "malfortan pluvon", 63: "pluvon", 65: "fortan pluvon",
    66: "glacian pluvon", 67: "glacian pluvon",
    71: "malfortan neĝon", 73: "neĝon", 75: "fortan neĝon", 77: "neĝgrajnojn",
    80: "malfortajn pluvojn", 81: "pluvojn", 82: "pluvegon",
    85: "malfortan neĝadon", 86: "fortan neĝadon",
    95: "fulmotondron", 96: "fulmotondron", 99: "fulmotondron",
}


PRECIP_RUNS = {95: "fulmotondroj", 96: "fulmotondroj", 99: "fulmotondroj"}


LOCATIONS = {
    "locations": "Lokoj",
    "add": "Aldoni lokon",
    "clear": "Forviŝi lastatempajn lokojn",
    "loading": "Ŝargante {name}…",
    "failed": "Ne eblis ŝargi la veteron por {name}. Bonvolu reprovi.",
    "save": "Konservi {name} kiel defaŭlton",
    "saved": "{name} estas la defaŭlta loko por ĉiuj vidoj.",
    "save_failed": "Ne eblis konservi la defaŭltan lokon. Bonvolu reprovi.",
    "place_failed": "Ne eblis ŝargi: {name}. Bonvolu reprovi.",
}


RADAR = {
    "loading": "ŝargas…",
    "hint": "spaco ludi/paŭzi · rulumo/←→ paŝi · +/- zomi · treni / wasd · 1 temp · 2 vento · c etoso · v satelito · q eliri",
    "theme": "etoso",
    "now": "nun",
    "near": "{dist} {unit} {dir} de {name}",
    "compass": "N NO O SO S SU U NU",
    "forecast": "prognozo",
    "echo_pct": "{pct}% eĥo",
    "cloud_pct": "{pct}% nuboj",
    "water": "akvo",
    "radar_unavailable": "radaro ne haveblas ({err})",
    "credit_model": "Precipitaĵa modelo: {source} (ĉi tie sen radaro)",
    "no_frames": "neniuj radaraj bildoj",
}


MAPS = {
    "hint": "wasd · v vido · / serĉi · ? helpo",
    "hint_route": "r itinero · n forviŝi",
    "credit_terrain": "Tereno: {source}",
    "credit_lights": "Lumoj: {source}",
    "credit_clouds": "Nuboj: {source}",
    # Batimetrio, the measuring of the depths of seas and lakes
    "credit_lake_depths": "Batimetrio: {source}",
    "credit_directions": "Itinero: {source}",
    "unavailable": "tereno ne haveblas ({err})",
    "streets_unavailable": "stratmapaj kaheloj ne haveblas ({err})",
    "offline": "neniuj kaheloj",
    "mode_terrain": "tereno",
    "mode_street": "stratoj",
    # The place can be "23 km NO de Boston", so it stands after a colon
    "sun_over": "suno en la zenito: {place}",
    "search_prompt": "serĉi lokon",
    "search_dest_prompt": "serĉi celon",
    "search_origin_prompt": "serĉi deirpunkton",
    "search_hint": "↑↓ elekti · enter iri · esc fermi",
    "search_none": "neniuj trafoj",
    "search_error": "serĉo ne haveblas",
    "dir_wait": "kalkulas itineron…",
    "dir_none": "neniu itinero",
    "dir_unavailable": "itinero ne haveblas",
    "profile_car": "aŭte",
    "profile_bike": "bicikle",
    "profile_foot": "piede",
    "dir_from": "de",
    "dir_to": "al",
    "dir_mode": "maniero",
    "steps_hint": "↑↓ paŝo · esc fermi",
    "help_zoom_pointer": "zomi ĉe la montrilo",
    "help_reset": "reen al la komenco",
    "help_view": "stratoj · tereno",
    "help_labels": "etikedoj kaj linioj",
    "help_sky": "taglumo · nuboj",
    "sky_daylight": "taglumo",
    "sky_clouds": "nuboj",
    "help_spin": "turni la globon",
    "help_directions": "itinero",
    "help_origin": "fiksi deirpunkton",
    "help_profile": "vojaĝmaniero",
    "poi_airport": "flughaveno",
    "poi_peak": "pinto",
    "poi_station": "stacio",
    "poi_hospital": "hospitalo",
    "poi_civic": "publika · lernejo",
    "poi_lodging": "tranoktejo",
    "poi_notable": "muzeo · vidindaĵo",
    "poi_worship": "kultejo",
    "poi_ferry": "pramo · jaĥthaveno",
    "poi_other": "loko",
    "poi_capital": "ĉefurbo",
    "hov_motorway": "aŭtovojo",
    "hov_ramp": "enveturejo",
    "hov_trunk": "ĉefŝoseo",
    "hov_primary": "ĉefa vojo",
    "hov_secondary": "duaranga vojo",
    "hov_minor": "strato",
    "hov_service": "servovojo",
    "hov_path": "pado",
    "hov_rail": "fervojo",
    "hov_transit": "transporta linio",
    "hov_ferry": "pramo",
    "hov_river": "rivero",
    "hov_stream": "rojo",
    "hov_runway": "startleno",
    "hov_taxiway": "rulvojo",
    "hov_border": "landlimo",
    "hov_coast": "marbordo",
    "hov_water": "akvo",
    "hov_park": "parko",
    "hov_building": "konstruaĵo",
    "hov_urban": "urba areo",
}


TIDES = {
    "space_to_now": "spaco por reveni al nun",
    "waves": "Ondoj",
    "swell": "Hulo",
    "water": "Akvo",
    "tide_model": "Tajdmodelo de Open-Meteo",
    "model_point": "Tajdmodelo",
    "station_id": "Stacio {id}",
    "loading": "Ŝargante",
    "no_tides": "Neniu tajda prognozo por {name}.",
    "load_failed": "Ne eblis ŝargi la tajdojn por {name}. Bonvolu reprovi.",
    "high": "Alta tajdo",
    "low": "Malalta tajdo",
    "no_data": "Neniuj tajdaj datumoj",
    "flood_stage": "inunda nivelo",
    "highest_on": "plej alta {h} {date}",
    "predicted": "prognozita",
    "measured": "mezurita",
    "modeled": "modelita",
    "makeup_headline": "Kio movas la tajdon ĉi tie",
    "makeup_twice": "Dufoje tage",
    "makeup_once": "Unufoje tage",
    "makeup_moon": "La Luno",
    "makeup_sun": "La Suno",
    "makeup_distance": "La distanco de la Luno",
    "makeup_moon_tilt": "La deklinacio de la Luno",
    "makeup_sun_tilt": "La deklinacio de la Suno",
    "makeup_key_size": "Ĉiu alto estas duono de la leviĝo de malalta ĝis alta tajdo pro tiu kaŭzo.",
    "makeup_key_gain": "× komparas ĝin kun tiu de la sama kaŭzo en idealigita oceano.",
    "makeup_key_sea": "La formo kaj profundo de la maro ŝanĝas la alton atingatan ĉi tie.",
    "makeup_key_phases": "novluno, plenluno",
    "makeup_mark_near": "p",
    "makeup_key_near": "Luno plej proksima",
    "makeup_key_far": "plej norde, sude",
    "makeup_key_equator": "super la ekvatoro",
}


SUNSHINE = {
    "today": "hodiaŭ",
    "in_day": "post {n} tago",
    "in_days": "post {n} tagoj",
    "day_ago": "antaŭ {n} tago",
    "days_ago": "antaŭ {n} tagoj",
    "sky_night": "nokto",
    "sky_astronomical": "astronomia krepusko",
    "sky_nautical": "naŭtika krepusko",
    "sky_civil": "civila krepusko",
    "sky_day": "tago",
    "midnight_sun": "noktomeza suno",
    "polar_night": "polusa nokto",
    "solar_noon": "suna tagmezo",
    "sunrise": "sunleviĝo",
    "sunset": "sunsubiro",
}


HOURS = {"night": "nokto", "in_time": "post {dur}", "koku": "1 koku", "fast": "fasto",
         "midnight": "noktomezo", "iftar": "iftaro",
         "candles": "kandeloj", "candle_lighting": "ekbruligo de la kandeloj"}


EDO_HOURS = {
    "ake_mutsu": "ses ĉe tagiĝo",
    "ake_mutsu_full": "ses ĉe tagiĝo, la horo de la Kuniklo",
    "asa_itsutsu": "kvin matene",
    "asa_itsutsu_full": "kvin matene, la horo de la Drako",
    "asa_yotsu": "kvar matene",
    "asa_yotsu_full": "kvar matene, la horo de la Serpento",
    "hiru_kokonotsu": "naŭ tagmeze",
    "hiru_kokonotsu_full": "naŭ tagmeze, la horo de la Ĉevalo",
    "hiru_yatsu": "ok tage",
    "hiru_yatsu_full": "ok tage, la horo de la Kapro",
    "yuu_nanatsu": "sep vespere",
    "yuu_nanatsu_full": "sep vespere, la horo de la Simio",
    "kure_mutsu": "ses ĉe krepusko",
    "kure_mutsu_full": "ses ĉe krepusko, la horo de la Koko",
    "yoru_itsutsu": "kvin nokte",
    "yoru_itsutsu_full": "kvin nokte, la horo de la Hundo",
    "yoru_yotsu": "kvar nokte",
    "yoru_yotsu_full": "kvar nokte, la horo de la Porko",
    "yoru_kokonotsu": "naŭ noktomeze",
    "yoru_kokonotsu_full": "naŭ noktomeze, la horo de la Rato",
    "yoru_yatsu": "ok nokte",
    "yoru_yatsu_full": "ok nokte, la horo de la Bovo",
    "akatsuki_nanatsu": "sep antaŭ tagiĝo",
    "akatsuki_nanatsu_full": "sep antaŭ tagiĝo, la horo de la Tigro",
}


MOON = {
    "illuminated": "{pct}% lumigita",
    "age": "tago {age} el {total}",
    "lunar_age": "luna aĝo {age} t",
    "up_now": "Nun supre",
    "above_horizon": "{alt}° super la horizonto",
    "below_horizon": "Sub la horizonto",
    "moonrise": "Lunleviĝo",
    "moonset": "Lunsubiro",
    "in_days": "post {days} t",
    "begins_at_sunset": "komenciĝas ĉe sunsubiro",
    "in_time": "post {dur}",
    "year_day": "Tago {n} el {total}",
    "week_of_summer": "{n}-a semajno de la somero",
    "week_of_winter": "{n}-a semajno de la vintro",
    "light_of_moon": "kreskanta luno",
    "dark_of_moon": "malkreskanta luno",
    "good_for": "Bona por {things}",
    "hold_off": "Ne nun: {things}",
    "light_good": "semi surterajn kulturojn, grefti, transplanti",
    "light_hold": "radikaj kulturoj",
    "dark_good": "radikaj kulturoj, pritondado, sarkado",
    "dark_hold": "semi surterajn kulturojn",
    "solunar_major": "Solunara ĉefa",
    "solunar_minor": "kroma",
    "spring_equinox": "Printempa ekvinokso",
    "summer_solstice": "Somera solstico",
    "autumn_equinox": "Aŭtuna ekvinokso",
    "winter_solstice": "Vintra solstico",
    "lunar_date": "monato {month}, tago {day}",
    "lunar_date_leap": "interkalara monato {month}, tago {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "monato {month}",
    "thai_waxing": "{month} · kreskanta, tago {day}",
    "thai_waning": "{month} · malkreskanta, tago {day}",
    "animal_year": "Jaro de la {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra hodiaŭ",
    # Vikipedio's Islama kalendaro writes the era AH, Anno Hegirae
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Noruzo {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Roŝ Ĥodeŝ {month}",
}


MOON_CALENDARS = {
    "chinese": "ĉina",
    "japanese": "japana",
    "korean": "korea",
    "vietnamese": "vjetnama",
    "thai": "taja",
    "hawaiian": "havaja",
    "samoan": "samoa",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "islama",
    "hebrew": "hebrea",
    "icelandic": "islanda",
    "almanac": "Old Farmer's Almanac",
    "none": "neniu",
}


# Vikipedio's list (Suna periodo), but for three it renders oddly:
# its "vekata de insektoj" (woken by insects) is the waking of insects
# here, "grajno sate" the filling of the grain, and "frosta deveno"
# the fall of hoarfrost.
SOLAR_TERMS = {
    "spring_equinox": "Printempa ekvinokso",
    "clear_and_bright": "Sereno",
    "grain_rain": "Grajna pluvo",
    "start_of_summer": "Komenco de somero",
    "grain_buds": "Pleniĝo de grajnoj",
    "grain_in_ear": "Grajno en aristo",
    "summer_solstice": "Somera solstico",
    "minor_heat": "Malgranda varmo",
    "major_heat": "Granda varmo",
    "start_of_autumn": "Komenco de aŭtuno",
    "end_of_heat": "Limo de varmo",
    "white_dew": "Blanka roso",
    "autumn_equinox": "Aŭtuna ekvinokso",
    "cold_dew": "Malvarma roso",
    "frosts_descent": "Falo de prujno",
    "start_of_winter": "Komenco de vintro",
    "minor_snow": "Malgranda neĝo",
    "major_snow": "Granda neĝo",
    "winter_solstice": "Vintra solstico",
    "minor_cold": "Malgranda malvarmo",
    "major_cold": "Granda malvarmo",
    "start_of_spring": "Komenco de printempo",
    "rain_water": "Pluva akvo",
    "awakening_of_insects": "Vekiĝo de insektoj",
}


# Vikipedio's titles where it has them (Ĉina novjara festo, Lanterna
# festo, Luna festo); the countries' own names elsewhere, as English
# has them
LUNAR_FESTIVALS = {
    "chinese_new_year": "Ĉina novjara festo",
    "lantern_festival": "Lanterna festo",
    "dragon_boat": "Festo de drakaj boatoj",
    "qixi": "Qixi",
    "mid_autumn": "Luna festo",
    "double_ninth": "Chongyang",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Tago de la reĝoj Hùng",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Luna festo",
    "kitchen_gods": "Tago de la kuirejaj dioj",
}


THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Visakha Bucha",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loy Krathong",
    "songkran": "Songkrano",
}


# The counsel itself stays in the Council's English words
PACIFIC_COUNSEL = {
    "source": "Fonto: {site}",
}


ZODIAC = {
    "rat": "Rato",
    "ox": "Bovo",
    "tiger": "Tigro",
    "rabbit": "Kuniklo",
    "dragon": "Drako",
    "snake": "Serpento",
    "horse": "Ĉevalo",
    "goat": "Kapro",
    "monkey": "Simio",
    "rooster": "Koko",
    "dog": "Hundo",
    "pig": "Porko",
}


# Vikipedio's Islama kalendaro, taking its al-aĥir names for the two
# second months
HIJRI_MONTHS = {
    "muharram": "Muharamo",
    "safar": "Safaro",
    "rabi_al_awwal": "Rabi' al-aŭŭal",
    "rabi_al_thani": "Rabi' al-aĥir",
    "jumada_al_ula": "Ĝumada al-ula",
    "jumada_al_thani": "Ĝumada al-aĥira",
    "rajab": "Raĝab",
    "shaban": "Ŝabano",
    "ramadan": "Ramadano",
    "shawwal": "Ŝaŭŭal",
    "dhu_al_qadah": "Dhu al-ka'dah",
    "dhu_al_hijjah": "Dhu al-hiĝĝah",
}


# Eid ul-Fitr, Nokto de la Destino, and Aŝura are Vikipedio's titles;
# its "Islama oferofesto" drops the adjective in an Islamic calendar
HIJRI_OBSERVANCES = {
    "new_year": "Islama novjaro",
    "ashura": "Aŝura",
    "mawlid": "Mawlid",
    "ramadan": "Komenco de Ramadano",
    "qadr": "Nokto de la Destino",
    "eid_fitr": "Eid ul-Fitr",
    "arafah": "Tago de Arafat",
    "eid_adha": "Oferofesto",
}


SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Noruzo",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Jaldao",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Suno", "moon": "Luno",
    "mercury": "Merkuro", "venus": "Venuso", "mars": "Marso",
    "jupiter": "Jupitero", "saturn": "Saturno", "uranus": "Urano",
    "neptune": "Neptuno",
    "facing": "rigardo al {dir}",
    "field_of_view": "{deg}° larĝa",
    "overhead": "en la zenito",
    "planets_none": "neniu planedo supre",
    "star": "stelo",
    "magnitude": "mag. {mag}",
    "search_prompt": "nomo aŭ kataloga numero",
    "search_none": "nenio kun tiu nomo",
    "rises_at": "{name} leviĝas je {time} ĉe {dir}",
    "never_rises": "{name} neniam leviĝas ĉi tie",
    "search_jump": "enter denove por iri al tiu momento",
    "tradition": "tradicio",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "belorusa",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "ĉina",
    "chinese-modern": "ĉina nuntempa",
    "hawaiian": "havaja",
    "indian": "veda",
    "japanese": "japanaj lunaj domoj",
    "mandar": "Mandar",
    "maori": "maoria",
    "mongolian": "mongola",
    "norse": "norena",
    "romanian": "rumana",
    "ruelle": "Ruelle",
    "sami": "samea",
    "siberian": "siberia",
    "tongan": "tonga",
    "tukano": "Tukano",
    "snt": "okcidenta (Sky & Telescope)",
    "rey": "okcidenta (H.A.Rey)",
}


# Vikipedio's Hebrea kalendaro, in lower case as Esperanto writes the
# months
HEBREW_MONTHS = {
    "nisan": "nisano",
    "iyar": "ijaro",
    "sivan": "sivano",
    "tammuz": "tamuzo",
    "av": "abo",
    "elul": "elulo",
    "tishrei": "tiŝrio",
    "cheshvan": "ĥeŝvano",
    "kislev": "kislevo",
    "tevet": "teveto",
    "shevat": "ŝevato",
    "adar": "adaro",
    "adar_2": "adaro II",
    "adar_1": "adaro I",
}


# Vikipedio's titles; Shemini Atzeret and Simchat Torah have none, and
# are transliterated as it writes Hebrew (ŝ, ĥ, c)
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roŝ Haŝana",
    "yom_kippur": "Jom Kipur",
    "sukkot": "Sukoto",
    "shemini_atzeret": "Ŝemini Aceret",
    "simchat_torah": "Simĥat Tora",
    "shemini_atzeret_simchat_torah": "Ŝemini Aceret / Simĥat Tora",
    "hanukkah": "Ĥanuko",
    "tu_bishvat": "Tu Biŝvat",
    "purim": "Purimo",
    "pesach": "Pesaĥo",
    "shavuot": "Ŝavuot",
    "tisha_bav": "Tiŝ'a be'av",
}


# The command line.  A help line names its action in the infinitive,
# as Esperanto software does ("montri ĉi tiun helpmesaĝon kaj eliri");
# what the reader is asked to do is in the imperative ("Rulu").  The
# vocabulary is the file's and PIV's: agordo, dosiero, dosierujo,
# kaŝmemoro, ŝelo; "Defaŭlte:" introduces a default.
CLI = {
    "or_two": "{first} aŭ {last}",
    "or_more": "{rest} aŭ {last}",

    "usage_description": ("linecast {version} — vetero, sunlumo, la Luno, la ĉielo, tajdoj, "
                          "radaro kaj mapoj por la terminalo"),
    "section_commands": "komandoj",
    "section_settings": "agordoj (rulu sole por montri, donu valoron por agordi)",
    "section_housekeeping": "prizorgado",
    "usage_epilog": ("Por unu rulo, opcio anstataŭas agordon: --location \"Québec\" aŭ "
                     "41.88,-87.63, --lang fr, --imperial, --24h. Rulu ajnan komandon kun --help "
                     "por vidi ĝiajn opciojn."),
    "moon_tonight": "{icon} {name}, {percent} lumigita",
    "blurb_weather": "Nuna vetero, la taga kurbo de la temperaturo, la prognozo kaj avertoj",
    "blurb_sunshine": "La arko de la suno trans la ĉielo, de tagiĝo ĝis krepusko, aŭ tra la tuta jaro",
    "blurb_moon": "La Luno, kia ĝi aspektas ĉi-nokte, ĝia leviĝo kaj subiro, kaj monata kalendaro",
    "blurb_sky": "La steloj, planedoj kaj Lakta Vojo super vi, kiel vi vidus ilin",
    "blurb_tides": ("Tajda grafikaĵo de la plej proksima stacio, aŭ de tutmonda modelo, kie "
                    "stacio mankas"),
    "blurb_radar": "Veterradaro sur mapo, la lasta horo kaj la venonta",
    "blurb_maps": "Stratmapoj, ombrigita tereno kaj itineroj",
    "blurb_link": "Mallongaj komandoj weather, moon, … apud linecast",
    "blurb_doctor": "Kie la dosieroj loĝas, kion la terminalo subtenas, kiuj provizantoj respondas",
    "blurb_completion": "Kompletiga skripto por bash, zsh, fish aŭ nushell",
    "blurb_location": "Fiksa loko anstataŭ tiu, kiun sugestas via IP-adreso",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: la unuo por ventrapidoj, kiaj ajn la aliaj unuoj",
    "blurb_clock": "12-hora aŭ 24-hora",
    "blurb_week": "{choices}: la tago, per kiu la semajno komenciĝas en la monata vido de moon",
    "blurb_dewpoint": "{choices}: la rosopunkto kiel pala linio malantaŭ la hora temperaturkurbo",
    "blurb_dates": "{choices}, por skribi datojn (solar-hijri estas la defaŭlto en la persa)",
    "blurb_digits": ("latin (0-9) aŭ native, por skribi nombrojn (native, ۰-۹, estas la "
                     "defaŭlto en la persa)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: la tradicia kalendaro, kiun sekvas la Luno",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong kaj dek sep aliaj, aŭ none: kies "
                      "konstelaciojn la ĉielo desegnas"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili aŭ none: la horoj, "
                    "laŭ kiuj sunshine legas la tagon"),

    "argparse_usage": "uzado: ",
    "argparse_options": "opcioj",
    "argparse_positionals": "poziciaj argumentoj",
    "argparse_error": "{prog}: eraro: {message}",

    "help_flag": "montri ĉi tiun helpmesaĝon kaj eliri",
    "version_flag": "montri la version de la programo kaj eliri",
    "debug_flag": "montri diagnozajn informojn en stderr",

    "view_epilog": "En viva vido, premu ? por la klavoj; Esc fermas la helpon.",
    "group_units_clock_language": "unuoj, horloĝo kaj lingvo",
    "group_units_language": "unuoj kaj lingvo",
    "group_clock_language": "horloĝo kaj lingvo",
    "group_language": "lingvo",
    "group_icons_colors": "piktogramoj kaj koloroj",
    "group_output": "eligo",
    "group_other": "aliaj",

    "location_help": "loko kiel 'lat,lng' aŭ loknomo",
    "celsius_help": "temperaturoj en celsiaj gradoj, kiaj ajn la aliaj unuoj",
    "fahrenheit_help": "temperaturoj en farenhejtaj gradoj, kiaj ajn la aliaj unuoj",
    "kn_knots": "kn (nodoj)",
    "wind_units_help": ("{choices}\nVentrapidoj en ĉi tiu unuo, kiaj ajn la aliaj unuoj. "
                        "Defaŭlte: mph kun imperiaj unuoj; kun metraj, m/s en la lingvoj, kies "
                        "prognozoj uzas ĝin, alie km/h; 'linecast wind' konservas unu"),
    "clock_24_help": "24-hora horloĝo",
    "clock_12_help": "12-hora horloĝo",
    "lang_help": ("{codes}; aŭ regiona varianto: {variants}\nLa lingvo, kiun linecast parolas. "
                  "Defaŭlte: tiu de la terminalo; 'linecast language' konservas unu"),
    "icons_help": ("Nerd Font-glifoj, normaj emoĝioj aŭ simpla Unikodo. Defaŭlte: kion la "
                   "terminalo povas montri; 'linecast icons' konservas unu"),
    "classic_colors_help": "fiksa paletro anstataŭ unu laŭ la koloroj de la terminalo",
    "print_help": "presi unufoje anstataŭ la viva vido",
    "width_help": ("larĝo en ĉeloj aŭ procento de la terminalo, ekz. 80 aŭ 50% "
                   "(implicas --print)"),
    "height_help": ("alto en ĉeloj aŭ procento de la terminalo, ekz. 24 aŭ 50% "
                    "(implicas --print)"),
    "oneline_help": "unu sola linio, por statobreto aŭ invito",
    "prose_help": "presi la prozan prognozon; sekvas --oneline, se kombinita",
    "json_help": "maŝinlegebla JSON-eligo (implicas --print)",
    "search_help": "serĉi lokon kaj eliri",

    "zoom_invalid": "atendis gradojn super 0, ricevis {value}",
    "dimension_invalid": "atendis pozitivan nombron de ĉeloj aŭ procenton (0 < % <= 100)",
    "wind_units_invalid": "atendis {choices}, ricevis {value}",
    "flags_together": "{first} ne kombineblas kun {second}",
    "size_flags_together": "--width kaj --height difinas la grandon de vido; ne uzeblaj kun {flags}",
    "view_flag_refused_today": ("{flag} ne havas eligon {mode} ({flag} estas vido; {mode} "
                                "priskribas la hodiaŭan tagon)"),
    "view_flag_refused_now": ("{flag} ne havas eligon {mode} ({flag} estas vido; {mode} "
                              "priskribas la nunan momenton)"),

    "weather_metric_help": "metraj unuoj: celsiaj gradoj, km/h (m/s en la lingvoj, kiuj uzas ĝin), mm",
    "weather_imperial_help": "imperiaj unuoj: farenhejtaj gradoj, mph, coloj",
    "weather_temp_range_help": ("la skalo de la temperatura grafikaĵo: tipa jaro ĉi tie (climate), "
                                "nur ĉi tiu prognozo (forecast), aŭ -40 ĝis 50°C (world). "
                                "Defaŭlte: auto, t.e. climate, kiam la fenestro estas sufiĉe alta"),
    "weather_no_shading_help": "sen ombrigo de tago kaj nokto malantaŭ la hora grafikaĵo",
    "weather_dewpoint_help": "la rosopunkto kiel pala linio malantaŭ la hora temperaturkurbo",
    "weather_year_help": ("malfermi la jaran vidon: maksimumoj, minimumoj kaj precipitaĵoj kompare "
                          "kun la pasintaj dek jaroj (v alternas inter prognozo / monato / jaro)"),
    "weather_month_help": ("malfermi la horajn temperaturojn de ĉi tiu monato (sagoj foliumas "
                           "monatojn; m alternas inter temperaturo kaj devio)"),
    "weather_month_departure_help": ("malfermi la deviojn de ĉi tiu monato de la dekjara hora "
                                     "mezumo"),

    "tides_metric_help": "altoj en metroj",
    "tides_imperial_help": "altoj en futoj",
    "tides_location_help": ("trovi la plej proksiman stacion al 'lat,lng' aŭ loknomo anstataŭ via "
                            "loko"),
    "tides_station_help": "identigilo aŭ nomo de stacio (iu ajn provizanto)",
    "tides_search_help": "serĉi stacion kaj eliri; sen serĉvorto, same kiel --nearby",
    "tides_nearby_help": "listigi la plej proksimajn tajdajn staciojn kaj eliri",
    "tides_month_help": ("malfermi la monatan vidon: po unu vico por la tajdoj de ĉiu tago "
                         "(v alternas la vidojn)"),
    "tides_year_help": ("malfermi la jaran vidon: prognozitaj tagaj amplitudoj kaj mezuritaj "
                        "ekstremoj, kie haveblaj; postulas fonton kun tutjaraj prognozoj"),
    "tides_makeup_help": ("malfermi tion, kio movas la tajdon: ĝiajn kaŭzojn tra la monato, la "
                          "jaro kaj la longa ciklo de la Luno; postulas fonton kun tutjaraj "
                          "prognozoj"),

    "sunshine_no_text_help": "kaŝi la helpan tekston, tenante la lokon kaj la horloĝon (t alternas)",
    "sunshine_year_help": ("malfermi la jaran vidon: ĉiu tago de la jaro kiel kolumno de taga kaj "
                           "nokta ĉielo (v alternas inter la vidoj)"),
    "sunshine_dst_help": ("en la jara vido, montri horŝanĝojn kiel ŝtupojn, ĉiun tagon en sia "
                          "propra UTC-deŝovo (defaŭlte: la hodiaŭa deŝovo dum la tuta jaro)"),
    "sunshine_hours_help": ("{choices}\nLegas la tagon laŭ la horoj de tradicio. La preĝhoroj laŭ "
                            "nomita konvencio aŭ skolo, ekzemple islamic-mwl, estas listigitaj en "
                            "'linecast hours --help'. Defaŭlte: la propraj de via lingvo, se ĝi "
                            "havas; 'linecast hours' konservas unu"),

    "moon_no_text_help": "kaŝi la tekston de la diska vido (t alternas; la kalendaro ne ŝanĝiĝas)",
    "moon_month_help": ("malfermi la monatan vidon: kalendaro de la lunfazoj de la monato "
                        "(v alternas inter la vidoj)"),
    "moon_calendar_help": ("{choices}\nAldonas tradician kalendaron kaj ĝiajn festojn, aŭ la Old "
                           "Farmer's Almanac. Defaŭlte: la propra kalendaro de via lingvo, se ĝi "
                           "havas; 'linecast calendar' konservas unu"),
    "moon_week_start_help": ("la tago, per kiu la semajno komenciĝas en la monata vido. Defaŭlte: "
                             "tiu, kiun uzas la kalendaroj de via lando; 'linecast week' konservas "
                             "unu"),

    "sky_facing_help": ("kien rigardi: kompasa direkto (N, NE, E, …) aŭ azimuto en gradoj "
                        "(defaŭlte: la Luno, se ĝi estas supre, alie hela planedo, alie sudo)"),
    "sky_at_help": ("malfermi ĉe ĉiela objekto laŭ nomo aŭ kataloga numero (Vega, Jupitero, "
                    "Oriono, M31), zomita por enkadrigi ĝin"),
    "sky_fov_help": ("kiom da gradoj da ĉielo trans la ekrano, 6 ĝis 236 (defaŭlte 110; zomu vive "
                     "per + kaj -)"),
    "sky_culture_help": ("{choices}\nDesegnas la konstelaciojn kaj stelnomojn de alia tradicio "
                         "anstataŭ tiuj de IAU; c paŝas tra ili vive. Defaŭlte: la propra ĉielo de "
                         "via lingvo, se ĝi havas; 'linecast culture' konservas unu"),

    "radar_metric_help": ("metraj unuoj: celsiaj gradoj, km/h (m/s en la lingvoj, kiuj uzas ĝin), "
                          "kilometroj"),
    "radar_imperial_help": "imperiaj unuoj: farenhejtaj gradoj, mph, mejloj",
    "radar_zoom_help": "gradoj de latitudo montrataj de supre ĝis malsupre (defaŭlte 6)",
    "radar_theme_help": ("{choices}\nLa kolorskalo, per kiu pluvo kaj neĝo estas desegnataj; t "
                         "elektas unu vive. Defaŭlte: terminal, skalo farita el la propra paletro "
                         "de via terminalo"),
    "radar_layer_help": ("{choices}\nKion la mapo montras: pluvon kaj neĝon laŭ radaro, aŭ la "
                         "horan satelitan mozaikon de nuboj; S alternas inter ili vive. Defaŭlte: "
                         "radar"),
    "radar_layers_help": ("{choices}\nAldonataj: la temperaturo kiel nuanco kaj la vento kiel "
                          "sagoj; 1 kaj 2 ŝaltas ilin vive. Defaŭlte: neniu"),
    "radar_source_help": ("librewxr, rainviewer aŭ iem (NEXRAD, nur Usono): unu fonto por la "
                          "bildoj, anstataŭ tiu elektita por la loko, por kompari, kion ĉiu "
                          "montras"),

    "maps_metric_help": "metraj unuoj: kilometroj kaj metroj",
    "maps_imperial_help": "imperiaj unuoj: mejloj kaj futoj",
    "maps_no_text_help": "kaŝi la kapon kaj la piedon (t alternas; f regas la etikedojn)",
    "maps_zoom_help": ("gradoj de latitudo montrataj de supre ĝis malsupre (defaŭlte 0.05 en la "
                       "strata vido, 4 en la tereno)"),
    "maps_view_help": ("stratmapo (street), terena reliefo (terrain), aŭ now: la terena globo kun "
                       "taglumo kaj nuboj, malrapide turniĝanta, kun teksto kaj etikedoj kaŝitaj "
                       "(t, f, spaco alternas). Defaŭlte: street"),
    "maps_to_help": "itinero al loko aŭ 'lat,lng' de la deirpunkto",
    "maps_from_help": "itinero de loko aŭ 'lat,lng' (defaŭlte: via loko)",
    "maps_profile_help": "{choices}: kiel vojaĝi la itineron (defaŭlte car)",

    "completion_description": ("Presi kompletigan skripton por la ŝelo, kiu kovras ĉiun komandon, "
                               "opcion kaj la mallongajn nomojn"),
    "completion_epilog": ("Bash kaj zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: konservu la skripton en "
                          "~/.config/nushell/completions kaj ŝargu ĝin per `use` el config.nu; ĝi "
                          "kovras la mallongajn nomojn, kiujn `linecast link` faris ĝis tiam."),
    "completion_shell_help": "bash, zsh, fish aŭ nu (nushell)",
    "completion_unknown_shell": "linecast completion: nekonata ŝelo '{shell}'",
    "completion_shells": "Atendis unu el: {shells}",

    "link_description": "Krei (aŭ forigi) la mallongajn komandojn kiel ligilojn al linecast",
    "link_dir_help": "kien meti la ligilojn (defaŭlte: apud linecast)",
    "link_remove_help": "forigi la ligilojn, kiujn ĉi tiu komando faris",
    "link_in": "en {directory}:",
    "link_linked": "{name}: ligita al linecast",
    "link_copied": "{name}: kopio de linecast",
    "link_kept": "jam ligitaj: {names}",
    "link_refused": ("{name}: io alia estas instalita ĉi tie, lasita netuŝita (anstataŭe uzu "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} ne estas en via PATH.",
    "link_removed": "forigitaj: {names}",
    "link_none_removed": "nenio por forigi",
    "link_not_ours": "{name}: ne ligilo al linecast, lasita netuŝita",
    "link_no_binary": ("linecast link bezonas la instalitan programon linecast; rulu ĝin kiel "
                       "`linecast link`, ne per python -m."),
    "link_not_a_directory": "{directory} ne estas dosierujo.",
    "link_cannot_write": ("Ne eblas skribi en {directory}: {reason}. --dir metas la ligilojn en "
                          "propran dosierujon en via PATH, ekzemple ~/.local/bin."),

    "unknown_command": "linecast: nekonata komando '{command}'",
    "did_you_mean": "Ĉu vi celis '{command}'?",
    "run_help": "Rulu 'linecast --help' por la uzado.",
    "place_not_found": "Neniu loko kongruas kun \"{query}\".",
    "place_off_planet": ("\"{query}\" ne estas sur la planedo: latitudo iras de -90 ĝis 90, kaj "
                         "longitudo de -180 ĝis 180."),
    "search_failed": "Serĉo malsukcesis: {error}",
    "location_unknown": "Ne eblis determini la lokon.",
    "weather_unavailable": "Ne eblis ricevi veterdatumojn.",
    # "aŭ:" padded to the width of "Uzado:"
    "search_usage_flag": "Uzado: {prog} --location LAT,LNG",
    "search_usage_or": "   aŭ: linecast location set LAT,LNG",
    "search_usage": "Uzado: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: nevalida profilo '{profile}' — elektu {choices}",
    "maps_geocoder_unreachable": "maps: ne eblis atingi geokodilon por {flag}",
    "radar_unknown_theme": "Nekonata radara etoso \"{theme}\". Etosoj: {themes}.",
    "radar_unknown_layers": "Nekonata radara tavolo en \"{layers}\". Tavoloj: temp, wind.",
    "radar_unknown_layer": "Nekonata radara tavolo. Tavoloj: radar, satellite.",
    "radar_unknown_source": "Nekonata radara fonto. Fontoj: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "ne direkto: {text}",
    "sky_not_found": "nenio en la ĉielo nomiĝas {name}",
    # After a colon, where "ĉu vi celis Venuso" would want Venuson
    "sky_not_found_near": "nenio en la ĉielo nomiĝas {name}; ĉu vi celis: {near}?",
    "tides_no_station_matching": ("Neniu stacio kongruas kun \"{query}\". Provu `linecast tides "
                                  "--nearby` por listigi la plej proksimajn staciojn."),
    "tides_location_unknown": "Ne eblis determini la lokon por serĉi tajdan stacion.",
    "tides_no_station": ("Neniu tajda stacio ene de 100nm, kaj la tutmonda tajdmodelo ne kovras "
                         "ĉi tiun lokon (enlanda?)."),
    "tides_no_station_try": ("Provu `linecast tides --nearby` por listigi la plej proksimajn "
                             "staciojn, aŭ `linecast tides --station <identigilo aŭ nomo>`."),
    "tides_tidecheck_hint": ("Por pli da stacioj, agordu LINECAST_TIDECHECK_KEY (senpage ĉe "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} ne disponeblas por {station}: ĉi tiu fonto ne havas "
                               "tutjarajn prognozojn; provu --month"),
    "tides_nearest": "Plej proksimaj tajdaj stacioj:",
    "tides_more_stations": "... kaj {n} pliaj",
    "tides_more_stations_one": "... kaj {n} plia",
    "tides_station_hint": "Uzu `linecast tides --station <identigilo aŭ nomo>` por vidi unu.",
    "tidecheck_used": "TideCheck: senpagaj petoj uzitaj hodiaŭ (UTC): {used} el {limit}",
    "tidecheck_spent": ("TideCheck: ĉiuj {limit} senpagaj petoj de hodiaŭ (UTC) estas uzitaj; nur "
                        "kaŝmemoritaj rezultoj, ĝis la kvoto renoviĝos"),
    "tidecheck_sent": "TideCheck: {used} petoj senditaj hodiaŭ (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} peto sendita hodiaŭ (UTC)",

    "doctor_description": ("Montri, kie linecast tenas siajn dosierojn, kion ĝi vidas de la "
                           "terminalo, kaj kiuj provizantoj respondas"),
    "doctor_offline_help": "preterlasi la provojn ĉe la provizantoj",
    "doctor_json_help": "la sama raporto kiel unu JSON-objekto, por cimraportoj",

    "setting_fixed": "fiksita",
    "setting_overridden": "La konservitan agordon ({saved}) superregas {source}.",
    "setting_run_to_fix": "Rulu {commands} por fiksi ĝin.",
    "setting_run_to_fix_one": "Rulu {commands} por fiksi unu.",
    "setting_run_auto_default": "Rulu '{command}' por reveni al la defaŭlto.",
    "setting_run_auto_again": "Rulu '{command}' por denove sekvi la lingvon.",
    "setting_run_auto_instead": "Rulu '{command}' por anstataŭe sekvi la lingvon.",
    "setting_help_show": "montri la nunan agordon {name} (defaŭlta ago)",
    "setting_help_auto_language": "forviŝi la konservitan agordon kaj sekvi la lingvon",
    "config_unsaved": "Ne eblis konservi la agordojn en {path}: {reason}",
    "config_unreadable": "ĝi ne legeblas ({error}); riparu aŭ forigu ĝin, poste reprovu",
    "config_not_object": "ĝi ne enhavas JSON-objekton; riparu aŭ forigu ĝin, poste reprovu",

    "location_description": "Montri aŭ agordi fiksan lokon, kiu superregas IP-geolokigon",
    "location_help_set": "konservi fiksan lokon",
    "location_help_place": "loknomo aŭ 'lat,lng'",
    "location_help_auto": "forviŝi la fiksan lokon kaj uzi IP-geolokigon",
    "location_help_search": "listigi lokojn, kiuj kongruas kun serĉo",
    "location_help_query": "parto de loknomo",
    "location_auto_tag": "auto (IP-geolokigo)",
    "location_run_auto": "Rulu 'linecast location auto' por reveni al IP-geolokigo.",
    "location_set": "Loko agordita al {label} ({latlng})",
    "location_auto": "Loko agordita al auto (IP-geolokigo)",

    "language_description": "Montri aŭ agordi la lingvon, kiun linecast parolas",
    "language_help_action": ("montri la nunan lingvon (defaŭlte), konservi lingvokodon, aŭ auto "
                             "por sekvi la lingvon de la terminalo"),
    # A locale is a lokaĵaro, as the Esperanto desktops call it
    "language_epilog": ("Lingvoj: {codes}; la regionaj variantoj {variants}. Ankaŭ nomo de "
                        "lokaĵaro funkcias (zh-TW estas zh-Hant, pt_BR estas pt), kaj alia "
                        "dulitera kodo estas konservata por la provizantoj, kiuj publikigas en ĝi "
                        "(ekzemple la avertoj de Barato), dum la resto restas en la angla."),
    "language_invalid": "'{value}' ne estas lingvokodo; elektu el {codes}",
    "language_unspoken": ("ne lingvo, kiun linecast parolas, do en la angla, krom kie provizanto "
                          "havas ĝin"),
    "language_default": "defaŭlto",
    "language_pick": "Rulu 'linecast language <code>' por elekti unu el:",
    "language_variants": "aŭ regiona varianto:",
    "language_run_auto": "Rulu 'linecast language auto' por sekvi la lingvon de la terminalo.",
    "language_set": "Lingvo agordita al {code} ({name})",
    "language_auto_locale": "Lingvo agordita al auto ({code} {name}, el {source})",
    "language_auto_english": "Lingvo agordita al auto (angla)",

    "units_description": "Montri aŭ agordi la preferatajn mezurunuojn",
    "units_help_metric": "celsiaj gradoj, km/h (m/s en kelkaj lingvoj), mm kaj metroj ĉie",
    "units_help_imperial": "farenhejtaj gradoj, mph, coloj kaj futoj ĉie",
    "units_help_auto": "forviŝi la konservitajn unuojn kaj uzi tiujn de via lando",
    "units_auto_unknown": "auto: lando nekonata, do metric",
    "units_set_metric": "Unuoj agorditaj al metric (celsiaj gradoj, km/h aŭ m/s, mm, metroj)",
    "units_set_imperial": "Unuoj agorditaj al imperial (farenhejtaj gradoj, mph, coloj, futoj)",
    "units_auto": "Unuoj agorditaj al auto (metric; imperial en Usono)",

    "wind_description": "Montri aŭ agordi la unuon por ventrapidoj en weather kaj radar",
    "wind_help_kmh": "kilometroj hore, kiaj ajn la aliaj unuoj",
    "wind_help_ms": "metroj sekunde, kiaj ajn la aliaj unuoj",
    "wind_help_mph": "mejloj hore, kiaj ajn la aliaj unuoj",
    "wind_help_kn": "nodoj, kiaj ajn la aliaj unuoj",
    "wind_help_auto": "forviŝi la konservitan ventunuon kaj sekvi la unuojn kaj la lingvon",
    "wind_auto_tag": "auto: unuoj {units}, {code}",
    "wind_set": "Ventrapidoj agorditaj al {unit}",
    "wind_auto": "Ventrapidoj agorditaj al auto (sekvas la unuojn kaj la lingvon)",

    "clock_description": "Montri aŭ agordi la preferatan horloĝan stilon (12-hora aŭ 24-hora)",
    "clock_help_12": "12-hora horloĝo ĉie",
    "clock_help_24": "24-hora horloĝo ĉie",
    "clock_help_auto": "forviŝi la konservitan horloĝon kaj uzi tiun de via lando",
    "clock_value": "{n}-hora",
    "clock_auto_unknown": "auto: lando nekonata, do 24-hora",
    "clock_set": "Horloĝo agordita al {n}-hora",
    "clock_auto": "Horloĝo agordita al auto (sekvas la landon)",

    "week_description": ("Montri aŭ agordi la tagon, per kiu la semajno komenciĝas en la monata "
                         "vido de moon"),
    "week_help_monday": "komenci la semajnon per lundo ĉie",
    "week_help_sunday": "komenci la semajnon per dimanĉo ĉie",
    "week_help_saturday": "komenci la semajnon per sabato ĉie",
    "week_help_auto": "forviŝi la konservitan semajnon kaj uzi tiun de via lando",
    "week_auto_unknown": "auto: lando nekonata, do monday",
    "week_set": "La semajno nun komenciĝas per {week}",
    "week_auto": "Semajno agordita al auto (sekvas la landon)",

    "dewpoint_description": "Montri aŭ agordi la linion de la rosopunkto en la hora grafikaĵo",
    "dewpoint_help_off": "sen linio de la rosopunkto en la hora grafikaĵo",
    "dewpoint_help_on": "la rosopunkto kiel pala linio malantaŭ la hora temperaturkurbo",
    "dewpoint_help_auto": "forviŝi la konservitan agordon (defaŭlte off)",
    "dewpoint_set": "Linio de la rosopunkto agordita al {value}",
    "dewpoint_auto": "Linio de la rosopunkto agordita al auto (defaŭlte off)",

    "dates_description": "Montri aŭ agordi la kalendaron, en kiu datoj estas skribataj",
    "dates_help_gregorian": "gregoriaj datoj en ĉiu lingvo",
    "dates_help_solar_hijri": ("datoj laŭ la persa kalendaro, la civila kalendaro de Irano, en ĉiu "
                               "lingvo"),
    "dates_auto_tag": "auto: solar-hijri kun --lang fa, alie gregorian",
    "dates_set": "Datoj agorditaj al la kalendaro {choice} en ĉiu lingvo",
    "dates_auto": "Datoj agorditaj al auto (solar-hijri kun --lang fa, alie gregorian)",

    "digits_description": "Montri aŭ agordi la ciferojn, per kiuj nombroj estas skribataj",
    "digits_help_latin": "0-9 en ĉiu lingvo",
    "digits_help_native": ("la propraj ciferoj de la lingvo (persaj ۰-۹ en la persa); lingvoj sen "
                           "propraj ciferoj restas netuŝitaj"),
    "digits_auto_tag": "auto: la propraj ciferoj de la lingvo, kie ĝi havas ilin, alie 0-9",
    "digits_set_latin": "Ciferoj agorditaj al 0-9 en ĉiu lingvo",
    "digits_set_native": "Ciferoj agorditaj al la propraj de ĉiu lingvo, kie ĝi havas ilin",
    "digits_auto": ("Ciferoj agorditaj al auto (la propraj ciferoj de la lingvo, kie ĝi havas "
                    "ilin, alie 0-9)"),

    "icons_description": "Montri aŭ agordi la preferatan piktogramaron",
    "icons_help_nerd": "Nerd Font-glifoj ĉie (via tiparo devas esti Nerd Font)",
    "icons_help_emoji": "normaj emoĝioj ĉie",
    "icons_help_plain": "simpla Unikodo ĉie",
    "icons_help_auto": "forviŝi la konservitajn piktogramojn kaj detekti ilin laŭ la terminalo",
    "icons_detected": "Detektitaj laŭ la terminalo; tubita eligo ĉiam estas plain.",
    "icons_set_nerd": "Piktogramoj agorditaj al nerd (Nerd Font-glifoj)",
    "icons_set_emoji": "Piktogramoj agorditaj al emoji (normaj emoĝioj)",
    "icons_set_plain": "Piktogramoj agorditaj al plain (simpla Unikodo)",
    "icons_auto": "Piktogramoj agorditaj al auto (detektitaj laŭ la terminalo)",

    "calendar_description": "Montri aŭ agordi la tradician kalendaron, kiun sekvas la Luno",
    "calendar_help_chinese": "农历 — monatoj de novluno ĝis novluno, je UTC+8",
    "calendar_help_japanese": "旧暦 — la samaj reguloj je UTC+9",
    "calendar_help_korean": "음력 — la samaj reguloj je UTC+9",
    "calendar_help_vietnamese": "âm lịch — la samaj reguloj je UTC+7",
    "calendar_help_thai": "จันทรคติไทย — la aritmetiko Suriyayart, kun วันพระ kaj festoj",
    "calendar_help_hawaiian": ("Kaulana Mahina — noktoj kalkulataj de la unua videbla lunarko "
                               "super Hawaiʻi"),
    "calendar_help_samoan": ("Usona Samoo — noktoj kalkulataj de la unua videbla lunarko super "
                             "Pago Pago"),
    "calendar_help_chamorro": "Gvamo — noktoj kalkulataj de la unua videbla lunarko super Hagåtña",
    "calendar_help_refaluwasch": "CNMI — la samaj noktoj, kun la nomoj en CHamoru kaj Refaluwasch kune",
    "calendar_help_islamic": ("Umm al-Qura — la hiĝra dato laŭ la civila regulo de Saŭda Arabio, "
                              "kun Ramadano, la du Eid kaj la aliaj festotagoj"),
    "calendar_help_hebrew": ("Hebrea — la dato laŭ la fiksa kalendaro, kun Roŝ Haŝana, Pesaĥo kaj "
                             "la aliaj festoj"),
    "calendar_help_icelandic": ("Misseristal — la semajnoj de somero kaj vintro de la malnova "
                                "islanda kalendaro, ĝiaj monatoj de Harpa ĝis Einmánuður, kaj ĝiaj "
                                "nomitaj tagoj kaj lunoj"),
    "calendar_help_almanac": "Old Farmer's Almanac — ĝardenado laŭ la luno kaj solunaraj periodoj",
    "calendar_help_none": "neniuj kalendaraj linioj, kia ajn la lingvo",
    "calendar_help_auto": "forviŝi la konservitan kalendaron kaj sekvi la lingvon",
    "calendar_natural": ("chinese kun --lang zh, japanese kun ja, korean kun ko, vietnamese kun "
                         "vi, thai kun th, islamic kun fa, ar aŭ ur, hebrew kun he, icelandic kun is; "
                         "alie none"),
    "calendar_set_none": "Kalendaro malŝaltita; la luna panelo tenas nur la fazajn liniojn",
    "calendar_set_lunisolar": ("Kalendaro agordita al {choice}: la Luno montras sian lunan daton, "
                               "sunan periodon kaj venontan feston en ĉiu lingvo"),
    "calendar_set_hawaiian": ("Kalendaro agordita al {choice}: la Luno nomas ĉiun nokton — la pō "
                              "mahina, ĝian anahulu kaj ĝian konsilon — en ĉiu lingvo"),
    "calendar_set_samoan": ("Kalendaro agordita al {choice}: la Luno nomas ĉiun nokton laŭ la luna "
                            "kalendaro de Usona Samoo — de Masina Fou ĝis Masina Maunā — en ĉiu "
                            "lingvo"),
    "calendar_set_chamorro": ("Kalendaro agordita al {choice}: la Luno nomas ĉiun nokton laŭ la "
                              "luna kalendaro de Gvamo — de Sinahen Håcha ĝis Sinahi — en ĉiu "
                              "lingvo"),
    "calendar_set_refaluwasch": ("Kalendaro agordita al {choice}: la Luno nomas ĉiun nokton laŭ la "
                                 "luna kalendaro de CNMI, la nomon en CHamoru kun tiu en "
                                 "Refaluwasch apude, en ĉiu lingvo"),
    "calendar_set_islamic": ("Kalendaro agordita al {choice}: la Luno montras la hiĝran daton laŭ "
                             "la kalendaro Umm al-Qura, la venontan monaton kaj la venontan "
                             "festotagon en ĉiu lingvo"),
    "calendar_set_hebrew": ("Kalendaro agordita al {choice}: la Luno montras la hebrean daton, la "
                            "venontan monaton kaj la venontan feston en ĉiu lingvo"),
    "calendar_set_icelandic": ("Kalendaro agordita al {choice}: la Luno montras la semajnon de "
                               "somero aŭ vintro, la monaton kaj la nomitajn tagojn kaj lunojn de "
                               "la malnova islanda kalendaro en ĉiu lingvo"),
    "calendar_set_thai": ("Kalendaro agordita al {choice}: la Luno montras sian lunan daton, la "
                          "venontan วันพระ kaj la venontan feston en ĉiu lingvo"),
    "calendar_set_almanac": ("Kalendaro agordita al {choice}: la Luno montras la ĝardenan regulon "
                             "de la Old Farmer's Almanac kaj la solunarajn periodojn de la tago en "
                             "ĉiu lingvo"),
    "calendar_auto": ("Kalendaro agordita al auto (chinese kun --lang zh, japanese kun ja, korean "
                      "kun ko, vietnamese kun vi, thai kun th, islamic kun fa, ar aŭ ur, hebrew kun "
                      "he, icelandic kun is; alie none)"),

    "hours_description": "Montri aŭ agordi la horsistemon, laŭ kiu sunshine legas la tagon",
    "hours_help_halachic": ("la zmanim laŭ la Gr\"a: de sunleviĝo ĝis sunsubiro en dek du partoj, "
                            "kun la markoj de la tago"),
    "hours_help_halachic_mga": ("la zmanim laŭ la Magen Avraham: de alot ĝis tzeit, sepdek du "
                                "minutoj ambaŭflanke"),
    "hours_help_roman": "dek du horae tage, kvar vigiliae nokte",
    "hours_help_japanese": "不定時法 — ses koku de tago kaj ses de nokto, laŭ la sonoriloj de Edo",
    "hours_help_islamic": ("la preĝhoroj, de Fajr ĝis Isha, laŭ la konvencio de la lando, kaj la "
                           "fasto en Ramadano"),
    "hours_help_islamic_hanafi": "same, kun la Asr de la skolo Hanafi",
    "hours_help_islamic_shafii": "same, kun la Asr de la skolo Shafi'i",
    "hours_help_method": "la konvencio de {name}",
    "hours_help_swahili": "svahila tempo: saa 1 asubuhi je la sepa, saa 1 usiku je la sepa vespere",
    "hours_help_none": "neniuj horoj, kia ajn la lingvo",
    "hours_help_auto": "forviŝi la konservitajn horojn kaj sekvi la lingvon",
    "hours_natural": "swahili kun --lang sw, alie none",
    "hours_run_to_choose": "Rulu {commands} por legi la tagon laŭ unu el ili.",
    "hours_run_auto": "Rulu '{command}' por forviŝi la agordon.",
    "hours_set_none": "Horoj malŝaltitaj; sunshine tenas la civilan horloĝon",
    "hours_set_halachic": ("Horoj agorditaj al {choice}: sunshine legas la tagon laŭ la zmanim de "
                           "la Gr\"a: dek du horoj de sunleviĝo ĝis sunsubiro, kaj la markoj de la "
                           "tago de alot ĝis tzeit"),
    "hours_set_halachic_mga": ("Horoj agorditaj al {choice}: sunshine legas la tagon laŭ la zmanim "
                               "de la Magen Avraham: dek du horoj de alot ĝis tzeit, sepdek du "
                               "minutojn antaŭ sunleviĝo kaj post sunsubiro"),
    "hours_set_roman": ("Horoj agorditaj al {choice}: sunshine legas la tagon laŭ la dek du horae "
                        "de la tago kaj la kvar vigiliae de la nokto"),
    "hours_set_japanese": ("Horoj agorditaj al {choice}: sunshine legas la tagon laŭ la ses koku "
                           "de tago kaj de nokto, de 明六つ ĝis 暮六つ, kiel la sonoriloj de Edo "
                           "sonorigis ilin"),
    "hours_set_islamic": ("Horoj agorditaj al {choice}: sunshine legas la tagon laŭ la preĝhoroj, "
                          "de Fajr ĝis Isha, laŭ la konvencio de la lando, kaj montras la faston "
                          "en Ramadano"),
    "hours_set_swahili": ("Horoj agorditaj al {choice}: sunshine legas la tagon laŭ svahila tempo: "
                          "dek du horoj de la sesa matene kaj dek du de la sesa vespere, saa 1 "
                          "asubuhi je la sepa"),
    "hours_set_islamic_hanafi": ("Horoj agorditaj al {choice}: sunshine legas la tagon laŭ la "
                                 "preĝhoroj, kun la pli malfrua Asr de la skolo Hanafi"),
    "hours_set_islamic_shafii": ("Horoj agorditaj al {choice}: sunshine legas la tagon laŭ la "
                                 "preĝhoroj, kun la Asr de la skolo Shafi'i, kia ajn la lando"),
    "hours_set_method": ("Horoj agorditaj al {choice}: sunshine legas la tagon laŭ la preĝhoroj de "
                         "la konvencio de {name}, kia ajn la lando"),
    "hours_auto": "Horoj agorditaj al auto (swahili kun --lang sw, alie none)",

    "culture_description": ("Montri aŭ agordi la ĉielan tradicion, kiun desegnas la komando sky: "
                            "kies konstelaciojn kaj stelnomojn ĝi uzas"),
    "culture_help_none": "la ĉielo de IAU, kia ajn la lingvo",
    "culture_help_auto": "forviŝi la konservitan tradicion kaj sekvi la lingvon",
    "culture_natural": "chinese kun --lang zh; alie la ĉielo de IAU",
    "culture_run_to_fix": ("Rulu 'linecast culture NAME' por fiksi unu; 'linecast culture --help' "
                           "listigas ilin."),
    "culture_set_none": "Tradicio malŝaltita; la ĉielo tenas la konstelaciojn kaj nomojn de IAU",
    # {title} is an adjective ("ĉina") that would need the accusative,
    # or a name, so it stands in brackets
    "culture_set": ("Tradicio agordita al {choice} ({title}): la ĉielo desegnas la konstelaciojn "
                    "kaj stelnomojn de tiu tradicio en ĉiu lingvo"),
    "culture_auto": "Tradicio agordita al auto (chinese kun --lang zh; alie la ĉielo de IAU)",
}


DOCTOR = {
    "paths": "vojoj",
    "terminal": "terminalo",
    "preferences": "preferoj",
    "environment": "medio",
    "providers": "provizantoj",
    "version": "versio",
    "platform": "platformo",
    "install": "instalo",
    "settings": "agordoj",
    "cache": "kaŝmemoro",
    "map_tiles": "mapkaheloj",
    "color": "koloro",
    "size": "grando",
    "icons": "piktogramoj",
    "glyph_check": "glifprovo",
    "glyph_width": "gliflarĝo",
    "theme": "etoso",
    "right_to_left": "dekstre-maldekstre",
    "script_check": "skribprovo",
    "units": "unuoj",
    "wind": "vento",
    "clock": "horloĝo",
    "dewpoint": "rosopunkto",
    "week": "semajno",
    "dates": "datoj",
    "digits": "ciferoj",
    "location": "loko",
    "language": "lingvo",
    "calendar": "kalendaro",
    "culture": "tradicio",
    "hours": "horoj",
    "install_temporary": "provizora (get.sh); `pip install linecast` por konservi ĝin",
    "settings_exists": "ekzistas; {keys}",
    "settings_ignored": "{name} (ignorita)",
    "settings_no_keys": "neniuj ŝlosiloj",
    "not_created": "ankoraŭ ne kreita",
    "cache_exists": "ekzistas; {count} dosieroj, {size}",
    "cache_exists_one": "ekzistas; {count} dosiero, {size}",
    "more_than": "pli ol {count}",
    "cache_writable": "skribebla",
    "cache_not_writable": "NE skribebla ({reason})",
    "map_tiles_size": "{size} el tio (maksimume {cap}, purigata kiam maps startas)",
    "cache_legacy": ("la malnova loko; ~/Library/Caches/linecast transprenos, kiam ĉi tiu estos "
                     "forigita"),
    "size_unknown": "nekonata (ne terminalo)",
    "unset": "neagordita",
    # Agrees with the row's "loko"
    "set": "agordita",
    "not_tty": "stdout ne estas tty",
    "theme_classic": "fiksa paletro (--classic-colors)",
    "theme_probed": "paletro de la terminalo (pridemandita)",
    "theme_not_tty": "fiksa paletro (ne pridemandita: stdout ne estas tty)",
    "theme_no_answer": "fiksa paletro (la terminalo ne respondis al la demando)",
    "theme_tmux": "ene de {name}; plusendo de la terminala paletro postulas tmux 3.6 aŭ pli novan",
    "icons_nerd": "nerd font (ĉi tiu terminalo enhavas la glifojn)",
    "icons_emoji": ("emoji (interaga terminalo; rulu 'linecast icons nerd', se via tiparo estas "
                    "Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout ne estas tty)",
    "icons_plain_console": ("plain (ne estas konate, ĉu ĉi tiu konzolo montras emoĝiojn; 'linecast "
                            "icons' elektas aron)"),
    "glyphs_measured": "la propraj respondoj de ĉi tiu terminalo",
    "glyphs_assumed": "supozitaj; la terminalo ne respondis al la demando",
    "bidi_off": "ne ordigita (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("la terminalo (LINECAST_BIDI=terminal) ordigas ĉiun pecon kaj kunigas "
                          "la literojn, dum linecast aranĝas la tekston"),
    "bidi_terminal_known": ("{terminal} ordigas ĉiun pecon kaj kunigas la literojn, dum linecast "
                            "aranĝas la tekston"),
    "bidi_misplaces": ("{terminal} desegnas tion, kio sekvas dekstre-maldekstran tekston, tro "
                       "dekstren, kaj linecast ne povas korekti tion: por la persa, araba aŭ "
                       "hebrea, uzu alian terminalon"),
    "bidi_reads_backwards": ("se la persa, araba aŭ hebrea legiĝas inverse, la propra dudirekta "
                             "bildigo de la terminalo estas malŝaltita: agordu LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast ordigas kaj kunigas la literojn kaj petas la terminalon desegni "
                      "ilin tiel, kiel ili estas senditaj"),
    "bidi_tmux": ("ene de tmux la peto atingas la eksteran terminalon nur kun 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "tajdoj {units} ({source})",
    "location_auto": "auto (IP-geolokigo)",
    "nothing_set": "nenio agordita",
    "providers_skipped": "preterlasitaj (--offline)",
}

