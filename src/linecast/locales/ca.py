"""Catalan.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

The standard is central (Barcelona) Catalan.  The weather's words are
the Servei Meteorològic de Catalunya's (Meteocat, "Manual d'estil:
interpretació de les informacions meteorològiques", 2008): the five
states of the sky, pluja, plugim, ruixat and xàfec, feble, moderat and
fort, possible and probable, and the parts of the day.  Terms Meteocat
does not list are the UPC's "Diccionari de meteorologia" (boira
gebradora, calamarsó, ratxa).  The command line follows Softcatalà's
style guide: the singular imperative for what a person tells the
program (mostra, desa), the plural for what the program tells a person
(Executeu, Torneu-ho a provar).  Hours are written as the IEC writes
them, "les 15 h", and the percent sign is spaced, "40 %".
"""


LANGUAGE_NAME = "Català"


SETTINGS = {
    "decimal": ",",
    # The IEC sets the percent sign off with a space: "40 %".
    "percent": "{n} %",
}


# The abbreviations of CLDR and the IEC
DAY_NAMES = ["dl.", "dt.", "dc.", "dj.", "dv.", "ds.", "dg."]


FULL_DAY_NAMES = ["dilluns", "dimarts", "dimecres", "dijous", "divendres", "dissabte", "diumenge"]


MONTHS = ["gen.", "febr.", "març", "abr.", "maig", "juny",
          "jul.", "ag.", "set.", "oct.", "nov.", "des."]
FULL_MONTHS = ["gener", "febrer", "març", "abril", "maig", "juny",
               "juliol", "agost", "setembre", "octubre", "novembre", "desembre"]


# ca.wikipedia's "Calendari persa" writes several of these in forms that
# are not Catalan spelling (Hxordad, Sxahrivar, Dej, Mehri), and no other
# Catalan source lists them, so they keep the customary transliteration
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


# ca.wikipedia's "Fase lunar"; its table names the waxing crescent "Lluna
# nova visible", and its list of the traditional names "Lluna creixent",
# the counterpart of the table's "Lluna minvant"
MOON_PHASES = ["Lluna nova", "Lluna creixent", "Quart creixent", "Lluna creixent gibosa",
               "Lluna plena", "Lluna minvant gibosa", "Quart minvant", "Lluna minvant"]


HELP = {
    "settings": "configuració",
    "save_settings": "Desa els canvis",
    "unsaved": "no desat",
    "saved": "desat",
    "settings_saved": "S’ha desat com a predeterminat.",
    "hint_colors": "colors",
    "hint_mode": "mode",
    "hint_view": "canvia la vista",
    "weather_views": "vista previsió / mes / any",
    "month_colors": "temperatura / diferència respecte a la mitjana",
    "history_refresh": "actualitza l'historial horari",
    "hint_help": "ajuda",
    "key_wheel": "roda",
    "key_space": "espai",
    "key_hover": "punter",
    "key_click": "clic",
    "key_drag": "arrossega",
    "key_enter": "retorn",
    "forecast": "recorre la previsió",
    "now": "torna al present",
    "alert": "llegeix un avís",
    "radar_hover": "llegeix avisos, temperatura i vent",
    "browser": "obre l'avís al navegador",
    "refresh": "actualitza la previsió",
    "time30": "mou el temps 30 minuts",
    "time15": "mou el temps 15 minuts",
    "year": "vista dia / any",
    "bar_colors": "colors de les barres",
    "sun_times": "hores de sortida i posta del sol",
    "turn_moon": "fes girar la Lluna",
    "hide_text": "amaga / mostra el text",
    "calendar": "vista disc / calendari",
    "months": "canvia de mes",
    "years": "canvia d'any",
    "days": "canvia de dia",
    "ends": "inici / final",
    "tide_views": "vista dia / mes / any / composició",
    "tide_views_no_year": "vista dia / mes",
    "tide_times": "l'aigua a aquella hora",
    "moon_times": "fase i hores de sortida / posta",
    "day": "obre el dia a la vista de disc",
    "look": "mira al voltant",
    "target": "ves a l'objecte; de nou, a la seva sortida",
    "figures": "figures / noms de les constel·lacions",
    "cultures": "tradicions del cel",
    "calendars": "calendaris tradicionals",
    "play_time": "fes córrer el temps: hora / dia / setmana per segon",
    "compass": "mira cap a N, NE, E, SE, S, SO, O, NO",
    "zenith": "mira al zenit",
    "moon": "mira cap a la Lluna quan és sobre l'horitzó",
    "frames": "avança fotogrames i posa en pausa",
    "play": "reprodueix / pausa (la pausa torna al present)",
    "temperature": "capa de temperatura",
    "wind": "capa de vent",
    "alerts": "capa d'avisos",
    "theme": "tria el tema",
    "satellite": "radar / satèl·lit",
    "help_title": "tecles",
    "help_close": "esc tanca",
    "help_pan": "desplaça",
    "help_hover": "identifica",
    "help_zoom": "zoom",
    "help_search": "cerca",
    "help_keys": "aquesta llista",
    "help_quit": "surt",
}


WEATHER = {
    "month_temperature": "Temperatura horària",
    "month_departure": "Diferència respecte a la mitjana horària de {span}",
    "month_from_average": "{value} respecte a la mitjana",
    "month_at_average": "mitjana",
    "month_estimate": "Estimació recent del model",
    "month_repeat": "Hora repetida: mitjana de les dues lectures",
    "month_small": "Aquesta vista necessita com a mínim {cols} columnes i {rows} files.",
    "month_loading": "S'està carregant l'historial horari…",
    "month_unavailable": "L'historial horari no està disponible.",
    "month_partial": "Una part de l'historial horari no està disponible.",
    "month_average": "Mitjana: la mateixa hora, dates a menys de set dies, deu anys.",
    "month_rows": "En terminals baixos, dos dies comparteixen fila; el punter els llegeix tots dos.",
    "month_missing": ("Les hores que falten queden en blanc; de les hores repetides se'n fa la "
                      "mitjana."),
    "month_extremes": "Columna dreta: lectures horàries mínima i màxima de cada fila.",
    "day_of_month": "{d}",
    "today": "avui",
    "today_short": "avui",
    # {day} is a weekday or a date: "del dissabte", "del 2026-11-20"
    "forecast_stale": "Aquesta previsió és del {day}; no se n'ha pogut obtenir una de més recent.",
    "forecast_stale_at": ("Aquesta previsió és del {day}; no se n'ha pogut obtenir una de més "
                          "recent a les {time}."),
    "forecast_stale_at_one": ("Aquesta previsió és del {day}; no se n'ha pogut obtenir una de més "
                              "recent a la {time}."),
    "forecast_fetching": "S'està obtenint una previsió més recent…",
    "loading": "S'està carregant",
    "alerts_unavailable": "No s'han pogut consultar els avisos.",
    "alerts_stale": ("Avisos actualitzats per última vegada: {when}; no s'ha pogut comprovar si "
                     "n'hi ha de nous."),
    "retry_run": "Executeu-ho de nou per tornar-ho a provar.",
    "retry_key": "Premeu r per tornar-ho a provar.",
    # A colon, as the map credits have: "de" would have to elide before
    # Open-Meteo, Environment Canada and Aviation Weather Center
    "credit_forecast": "Dades meteorològiques: {source}",
    "credit_alerts": "Avisos: {source}",
    "credit_current": "Condicions actuals: {source}",
    "credit_observed": "Observat a les {time} a {place}, a {distance}",
    "credit_observed_one": "Observat a la {time} a {place}, a {distance}",
    "metric_unit_sep": " ",
    "precip_inch": "″",
    "feels": "sensació",
    "wind": "Vent",
    "gusts": "ratxes",
    "humidity": "Humitat",
    "chance": "{p} de probabilitat",
    "chance_of": "{p} de probabilitat de {what}",
    "amount_between": "{amount} entre {a} i {b}",
    "amount_all_day": "{amount} durant tot el dia",
    "cloud": "Nuvolositat {p}",
    "heaviest_around": "màxim cap a les {time}",
    "heaviest_around_one": "màxim cap a la {time}",
    "dew_pt": "Punt de rosada",
    "uv": "UV",
    # Índex de qualitat de l'aire, as the Balearic government writes it
    "aqi": "IQA",
    "precip_inch_prose": "{n} polzades",
    "until": "fins {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "La humitat augmenta la sensació de calor",
    "feels_sun": "El sol augmenta la sensació de calor",
    "feels_wind": "El vent fa baixar la sensació tèrmica",
    "feels_dry": "L'aire sec fa baixar la sensació tèrmica",
    "feels_wind_cold": "El vent augmenta la sensació de fred",
    "feels_dry_cold": "L'aire sec augmenta la sensació de fred",
    # Comparative line.  The subject is always the day's maximum, la
    # màxima, so the comparison agrees with it; {ref_day} is ahir or
    # avui, both of which elide the "de".
    "degrees": "{n}°",
    "same_temp": "semblant a la d'{ref_day}",
    "bit_warmer": "una mica més alta que la d'{ref_day}",
    "bit_cooler": "una mica més baixa que la d'{ref_day}",
    "warmer": "més alta que la d'{ref_day}",
    "cooler": "més baixa que la d'{ref_day}",
    "much_warmer": "molt més alta que la d'{ref_day}",
    "much_cooler": "molt més baixa que la d'{ref_day}",
    "warmer_by": "{diff} més alta que la d'{ref_day}",
    "cooler_by": "{diff} més baixa que la d'{ref_day}",
    "today_subj": "La màxima d'avui",
    "tomorrow_subj": "La màxima de demà",
    "yesterday": "ahir",
    "today_ref": "avui",
    "will_be": "{subject} serà {comparison}",
    "will_be_then": "La màxima serà {comparison}",
    "high_up_to": "La temperatura pujarà fins a {temp} {time}",
    "high_only_up_to": "La temperatura només pujarà fins a {temp} {time}",
    "highs_warmer": "Les màximes pujaran {day}",
    "highs_cooler": "Les màximes baixaran {day}",
    "highs_much_warmer": "Les màximes pujaran notablement {day}",
    "highs_much_cooler": "Les màximes baixaran notablement {day}",
    "highs_then_cooler": "{change}, i després tornaran a baixar {then}",
    "highs_then_warmer": "{change}, i després tornaran a pujar {then}",
    # Precipitation line.  What falls is the subject, with its article
    # ({desc_def}: "la pluja", "els ruixats"), and its verb takes the
    # "_pl" form for the plural nouns (PRECIP_CLASSES).  What may fall
    # is said with Meteocat's "possible" and "probable", impersonally
    # ("És probable que hi hagi plugim"), so nothing has to agree.  A
    # turn is "es convertirà en", which takes the bare noun.
    "ending": "{desc_def} pararà {time}",
    "ending_pl": "{desc_def} pararan {time}",
    "continuing": "{desc_def} continuarà tot el dia",
    "continuing_pl": "{desc_def} continuaran tot el dia",
    "ending_becoming": "{desc} ara, que es convertirà en {peak} {peak_time} abans de parar {time}",
    "ending_becoming_pl": ("{desc} ara, que es convertiran en {peak} {peak_time} abans de parar "
                           "{time}"),
    "continuing_becoming": ("{desc} ara, que es convertirà en {peak} {peak_time} i durarà tot "
                            "el dia"),
    "continuing_becoming_pl": ("{desc} ara, que es convertiran en {peak} {peak_time} i duraran "
                               "tot el dia"),
    "starting": "És probable que {desc_def} comenci {time}",
    "starting_pl": "És probable que {desc_def} comencin {time}",
    "starting_becoming": ("És probable que {desc_def} comenci {time} i que es converteixi en "
                          "{peak} {peak_time}"),
    "starting_becoming_pl": ("És probable que {desc_def} comencin {time} i que es converteixin en "
                             "{peak} {peak_time}"),
    "starting_span": "És probable que hi hagi {desc} {time}",
    "starting_span_becoming": "És probable que hi hagi {desc} {time}, i després {peak} {peak_time}",
    "starting_span_heavier": "És probable que hi hagi {desc} {time}, que s'intensificarà {peak_time}",
    "starting_span_heavier_pl": ("És probable que hi hagi {desc} {time}, que s'intensificaran "
                                 "{peak_time}"),
    "starting_chance": "És possible que hi hagi {desc} {time}",
    "starting_chance_becoming": ("És possible que hi hagi {desc} {time}, i després {peak} "
                                 "{peak_time}"),
    "starting_sure": "{desc_def} començarà {time}",
    "starting_sure_pl": "{desc_def} començaran {time}",
    "starting_sure_becoming": "{desc_def} començarà {time} i es convertirà en {peak} {peak_time}",
    "starting_sure_becoming_pl": ("{desc_def} començaran {time} i es convertiran en {peak} "
                                  "{peak_time}"),
    "continuing_night": "{desc_def} continuarà tota la nit",
    "continuing_night_pl": "{desc_def} continuaran tota la nit",
    "continuing_night_becoming": ("{desc} ara, que es convertirà en {peak} {peak_time} i durarà "
                                  "tota la nit"),
    "continuing_night_becoming_pl": ("{desc} ara, que es convertiran en {peak} {peak_time} i "
                                     "duraran tota la nit"),
    # Rain that only turns heavy is the same rain, harder
    "ending_heavier": "{desc} ara, que s'intensificarà {peak_time} i pararà {time}",
    "ending_heavier_pl": "{desc} ara, que s'intensificaran {peak_time} i pararan {time}",
    "continuing_heavier": "{desc} ara, que s'intensificarà {peak_time} i continuarà tot el dia",
    "continuing_heavier_pl": "{desc} ara, que s'intensificaran {peak_time} i continuaran tot el dia",
    "continuing_night_heavier": ("{desc} ara, que s'intensificarà {peak_time} i continuarà tota "
                                 "la nit"),
    "continuing_night_heavier_pl": ("{desc} ara, que s'intensificaran {peak_time} i continuaran "
                                    "tota la nit"),
    "starting_heavier": "És probable que {desc_def} comenci {time} i que s'intensifiqui {peak_time}",
    "starting_heavier_pl": ("És probable que {desc_def} comencin {time} i que s'intensifiquin "
                            "{peak_time}"),
    "starting_chance_heavier": ("És possible que hi hagi {desc} {time}, que podria intensificar-se "
                                "{peak_time}"),
    "starting_chance_heavier_pl": ("És possible que hi hagi {desc} {time}, que podrien "
                                   "intensificar-se {peak_time}"),
    "starting_sure_heavier": "{desc_def} començarà {time} i s'intensificarà {peak_time}",
    "starting_sure_heavier_pl": "{desc_def} començaran {time} i s'intensificaran {peak_time}",
    # Over a span of hours nothing begins: "Hi haurà pluja de 15 h a
    # 18 h".  The end of a run still to come is "fins", which agrees
    # with nothing, whatever the rain has turned into by then
    "starting_sure_span": "Hi haurà {desc} {time}",
    "starting_ending": "{sentence}, fins {time}",
    # More of whatever falls, which need not be what fell before it
    "more_later": "Tornarà a haver-hi {desc} {time}",
    # The snowfall as a sentence gives it, {amount} below:
    # "aproximadament" rather than "uns", which would be plural before
    # 1 cm, or "prop de", which would elide before 1 and 11.  "Després
    # de caure'n" keeps "de" away from the amount, which would elide
    # before "aproximadament" and not before "menys"
    "snow_about": "aproximadament {amt}",
    "snow_about_inch": "aproximadament una polzada",
    "snow_under_inch": "menys d'una polzada",
    "snow_by": "{amount} de neu fins {time}",
    "snow_first": "abans, {amount} de neu",
    "snow_more_ending": "{sentence} després de caure'n {amount} més",
    "snow_more_by": "{sentence}, {amount} més fins {time}",
    "snow_in_all": "{sentence}, {amount} en total",
    # Fog: Meteocat's boira, which s'esvaeix
    "fog_ending": "La boira s'esvairà {time}",
    "fog_continuing": "Boira persistent tot el dia",
    "fog_continuing_night": "Boira persistent tota la nit",
    "fog_starting": "Boira {time}",
    "fog_starting_ending": "Boira {time}, que s'esvairà {end}",
    "shortly": "aviat",
    "in_about_an_hour": "d'aquí a més o menys una hora",
    "in_a_couple_hours": "d'aquí a un parell d'hores",
    "around": "cap a les {time}",
    "around_one": "cap a la {time}",
    "around_noon": "cap al migdia",
    # Tomorrow's hours, and noon and midnight by name
    "around_tomorrow": "demà cap a les {time}",
    "around_tomorrow_one": "demà cap a la {time}",
    "around_midnight": "cap a mitjanit",
    "around_noon_tomorrow": "demà cap al migdia",
    # A span of hours in one day, the symbol said once.  Each hour
    # carries its own preposition and article, which one o'clock and
    # the names take differently: "de les 7 a les 10 h", "de la 1 a
    # les 3 h", "del migdia a les 14 h", "de les 21 h a mitjanit"
    "span_hours": "{from} {end}",
    "span_hours_tomorrow": "demà {from} {end}",
    "hour_from": "de les {time}",
    "hour_from_one": "de la {time}",
    "hour_to": "a les {time}",
    "hour_to_one": "a la {time}",
    "noon_from": "del migdia",
    "noon_to": "al migdia",
    "midnight_from": "de mitjanit",
    "midnight_to": "a mitjanit",
    "same_time": "llavors",
    "same_time_by": "llavors",
    "same_part_later": "més tard",
    # Meteocat's parts of the day: matinada (midnight to dawn), matí,
    # migdia, tarda, vespre and nit
    "overnight": "de matinada",
    "early_tomorrow_morning": "demà a primera hora",
    "tomorrow_morning": "demà al matí",
    "tomorrow_afternoon": "demà a la tarda",
    "tomorrow_evening": "demà al vespre",
    # A weekday alone says "on": "dissabte"
    "on_day": "{day}",
    "then_early_morning": "a primera hora del matí",
    "then_morning": "al matí",
    "then_later_morning": "a mig matí",
    "then_afternoon": "a la tarda",
    "then_later_afternoon": "a mitja tarda",
    "then_evening": "al vespre",
    "then_later_evening": "més entrat el vespre",
    "this_morning": "aquest matí",
    "this_afternoon": "aquesta tarda",
    "this_evening": "aquest vespre",
    "tonight": "aquesta nit",
    # The sky, the week, the wind, the cold, the heat
    "sky_clearing": "El cel s'aclarirà {time}",
    "sky_clouding": "El cel es cobrirà {time}",
    "on_full_day": "{day}",
    "rain_next_chance": "És possible que hi hagi {desc} {time}",
    "rain_next_likely": "És probable que hi hagi {desc} {time}",
    "rain_next": "Hi haurà {desc} {time}",
    "on_two_days": "{first} i {second}",
    "from_day_to_day": "de {first} a {last}",
    "rain_run_heaviest": "{sentence}, sobretot {day}",
    "tomorrow_and_day": "demà i {second}",
    "from_tomorrow_to_day": "de demà a {last}",
    "on_tomorrow": "demà",
    "rain_run_with": "{sentence}, amb {with} {day}",
    "rain_run_then": "{sentence}, i després {with} {day}",
    "rain_run_heaviest_with": "{sentence}, sobretot {day}, amb {with}",
    "gusts_to": "Ratxes de fins a {speed} {time}",
    "with_gusts": "{sentence}, amb ratxes de fins a {speed}",
    # After a freeze, whose sentence may have said 'with' already
    "with_gusts_freeze": "{sentence} i ratxes de fins a {speed}",
    # The temperature before "de mínima", so no "de" meets 1° or 11°
    "freeze_tonight": "Glaçada {time}, amb {temp} de mínima",
    "freeze_light": "Glaçada {time}",
    # After a sentence about the same part of the day, which the
    # freeze then leaves unnamed
    "freeze_tonight_same": "Temperatures per sota del punt de congelació, amb {temp} de mínima",
    "freeze_light_same": "Temperatures per sota del punt de congelació",
    "feels_ahead_hot": "La sensació tèrmica pujarà fins a {temp} {time}",
    "feels_ahead_hot_humid": "La humitat farà pujar la sensació tèrmica fins a {temp} {time}",
    "feels_ahead_hot_sun": "El sol farà pujar la sensació tèrmica fins a {temp} {time}",
    "feels_ahead_cold": "La sensació tèrmica baixarà fins a {temp} {time}",
    "feels_ahead_cold_wind": "El vent farà baixar la sensació tèrmica fins a {temp} {time}",
    # Past precip
    "past_precip": "{amt} de {ptype} en les últimes 24 hores",
    "snow": "neu",
    "rain": "pluja",
    "mixed_precip": "precipitació mixta",
    # Daily precip types
    "Snow": "Neu",
    "Rain": "Pluja",
    "Mix": "Mixta",
    # An avís with no name of its own
    "alert_unnamed": "Desconegut",
    # Alert modal hints
    "q_to_close": "q per tancar",
    "o_to_open": "o per obrir-lo al navegador",
    "scroll": "desplaça",
    "space_to_now": "espai per tornar al present",
    # Historical comparison
    "hist_near_avg": "a prop de la mitjana",
    "hist_above_avg": "{diff} per sobre de la mitjana",
    "hist_below_avg": "{diff} per sota de la mitjana",
    "avg": "mitjana",
    "of_water": "{amt} d'aigua",
}


# The states of the sky are Meteocat's, by eighths covered: serè, poc
# ennuvolat, mig ennuvolat, molt ennuvolat, cobert.  A ruixat is
# Meteocat's ordinary shower and a xàfec an intense one, which may be
# of snow as well as rain; the UPC's dictionary gives boira gebradora
# for rime fog and calamarsó for snow grains.
CONDITIONS = {
    0: "Serè", 1: "Poc ennuvolat", 2: "Mig ennuvolat", 3: "Cobert",
    45: "Boira", 48: "Boira gebradora",
    51: "Plugim feble", 53: "Plugim", 55: "Plugim fort",
    56: "Plugim gelant", 57: "Plugim gelant",
    61: "Pluja feble", 63: "Pluja", 65: "Pluja forta",
    66: "Pluja gelant", 67: "Pluja gelant",
    71: "Neu feble", 73: "Neu", 75: "Neu forta", 77: "Calamarsó",
    80: "Ruixats febles", 81: "Ruixats", 82: "Xàfecs",
    85: "Ruixats de neu", 86: "Xàfecs de neu",
    95: "Tempesta", 96: "Tempesta", 99: "Tempesta",
    "mostly_cloudy": "Molt ennuvolat",
}


# No noun here begins with a vowel, so "de pluja", "de xàfecs" never
# elide
PRECIP = {
    51: "plugim feble", 53: "plugim", 55: "plugim fort",
    56: "plugim gelant", 57: "plugim gelant",
    61: "pluja feble", 63: "pluja", 65: "pluja forta",
    66: "pluja gelant", 67: "pluja gelant",
    71: "neu feble", 73: "neu", 75: "neu forta", 77: "calamarsó",
    80: "ruixats febles", 81: "ruixats", 82: "xàfecs",
    85: "ruixats de neu", 86: "xàfecs de neu",
    95: "tempestes", 96: "tempestes", 99: "tempestes",
}


PRECIP_CLASSES = {"_pl": {80, 81, 82, 85, 86, 95, 96, 99}}


PRECIP_DEFINITES = {
    51: "el plugim feble", 53: "el plugim", 55: "el plugim fort",
    56: "el plugim gelant", 57: "el plugim gelant",
    61: "la pluja feble", 63: "la pluja", 65: "la pluja forta",
    66: "la pluja gelant", 67: "la pluja gelant",
    71: "la neu feble", 73: "la neu", 75: "la neu forta", 77: "el calamarsó",
    80: "els ruixats febles", 81: "els ruixats", 82: "els xàfecs",
    85: "els ruixats de neu", 86: "els xàfecs de neu",
    95: "les tempestes", 96: "les tempestes", 99: "les tempestes",
}


# The weekday in full in the prose, where the abbreviation would not
# read: "dissabte"
ON_DAY = {0: "dilluns", 1: "dimarts", 2: "dimecres", 3: "dijous", 4: "divendres",
          5: "dissabte", 6: "diumenge"}


LOCATIONS = {
    "locations": "Ubicacions",
    "add": "Afegeix una ubicació",
    "clear": "Esborra les ubicacions recents",
    "loading": "S'està carregant {name}…",
    "failed": "No s'ha pogut carregar el temps per a {name}. Torneu-ho a provar.",
    "save": "Desa {name} com a ubicació per defecte",
    "saved": "{name} és ara la ubicació per defecte de totes les vistes.",
    "save_failed": "No s'ha pogut desar la ubicació per defecte. Torneu-ho a provar.",
    "place_failed": "No s'ha pogut carregar {name}. Torneu-ho a provar.",
}


RADAR = {
    "loading": "s'està carregant…",
    "hint": ("espai reprodueix/pausa · desplaça/←→ pas · +/- zoom · arrossega / wasd · 1 temp · "
             "2 vent · c tema · v satèl·lit · q surt"),
    "theme": "tema",
    "now": "ara",
    # The place first, as the Czech and Russian files have it: "de" would
    # elide before Olot or Andorra, and "al" before E and O
    "near": "{name}, {dist} {unit} {dir}",
    # Oest is O, as the IEC and Optimot write the cardinal points
    "compass": "N NE E SE S SO O NO",
    "forecast": "previsió",
    "echo_pct": "{pct} % d'eco",
    "cloud_pct": "{pct} % de núvols",
    "water": "aigua",
    "radar_unavailable": "radar no disponible ({err})",
    "credit_model": "Model de precipitació: {source} (aquí no hi ha radar)",
    "no_frames": "no hi ha imatges de radar",
}


MAPS = {
    "hint": "wasd · v vista · / cerca · ? ajuda",
    "hint_route": "r ruta · n esborra",
    "credit_terrain": "Relleu: {source}",
    "credit_lights": "Llums: {source}",
    "credit_clouds": "Núvols: {source}",
    "credit_lake_depths": "Batimetria: {source}",
    "credit_directions": "Rutes {source}",
    "unavailable": "relleu no disponible ({err})",
    "streets_unavailable": "tessel·les de carrers no disponibles ({err})",
    "offline": "sense tessel·les",
    "mode_terrain": "relleu",
    "mode_street": "carrers",
    # The colon lets a bare sea or place name stand without an article
    "sun_over": "sol al zenit: {place}",
    "search_prompt": "cerca llocs",
    "search_dest_prompt": "cerca la destinació",
    "search_origin_prompt": "cerca l'origen",
    "search_hint": "↑↓ tria · retorn ves-hi · esc tanca",
    "search_none": "cap resultat",
    "search_error": "cerca no disponible",
    "dir_wait": "s'està calculant la ruta…",
    "dir_none": "cap ruta",
    "dir_unavailable": "rutes no disponibles",
    "profile_car": "en cotxe",
    "profile_bike": "en bicicleta",
    "profile_foot": "a peu",
    "dir_from": "des de",
    "dir_to": "fins a",
    "dir_mode": "mode",
    "steps_hint": "↑↓ pas · esc tanca",
    "help_zoom_pointer": "zoom al punter",
    "help_reset": "torna a l'inici",
    "help_view": "carrers · relleu",
    "help_labels": "etiquetes i línies",
    "help_sky": "llum del dia · núvols",
    "sky_daylight": "llum del dia",
    "sky_clouds": "núvols",
    "help_spin": "fes girar el globus",
    "help_directions": "ruta",
    "help_origin": "fixa l'origen",
    "help_profile": "mitjà de transport",
    "poi_airport": "aeroport",
    "poi_peak": "cim",
    "poi_station": "estació",
    "poi_hospital": "hospital",
    "poi_civic": "equipament · escola",
    "poi_lodging": "allotjament",
    "poi_notable": "museu · lloc d'interès",
    "poi_worship": "lloc de culte",
    "poi_ferry": "ferri · port esportiu",
    "poi_other": "lloc",
    "poi_capital": "capital",
    "hov_motorway": "autopista",
    "hov_ramp": "enllaç",
    "hov_trunk": "via ràpida",
    "hov_primary": "carretera principal",
    "hov_secondary": "carretera secundària",
    "hov_minor": "carrer",
    "hov_service": "via de servei",
    "hov_path": "camí",
    "hov_rail": "ferrocarril",
    "hov_transit": "línia de transport públic",
    "hov_ferry": "ferri",
    "hov_river": "riu",
    "hov_stream": "rierol",
    "hov_runway": "pista",
    "hov_taxiway": "pista de rodatge",
    "hov_border": "frontera",
    "hov_coast": "costa",
    "hov_water": "aigua",
    "hov_park": "parc",
    "hov_building": "edifici",
    "hov_urban": "zona urbana",
}


TIDES = {
    "space_to_now": "espai per tornar al present",
    # Meteocat's onatge, and mar de fons for the swell
    "waves": "Onatge",
    "swell": "Mar de fons",
    "water": "Aigua",
    "tide_model": "Model de marees d'Open-Meteo",
    "model_point": "Model de marees",
    "station_id": "Estació {id}",
    "loading": "S'està carregant",
    "no_tides": "No hi ha prediccions de marea per a {name}.",
    "load_failed": "No s'han pogut carregar les marees per a {name}. Torneu-ho a provar.",
    "high": "Plenamar",
    "low": "Baixamar",
    "no_data": "Sense dades de marea",
    "flood_stage": "nivell d'inundació",
    # The date in brackets: "el 1 gen." would want "l'1"
    "highest_on": "màxim {h} ({date})",
    "predicted": "previst",
    "measured": "mesurat",
    "modeled": "modelitzat",
    "makeup_headline": "Què mou la marea aquí",
    "makeup_twice": "Dues vegades al dia",
    "makeup_once": "Una vegada al dia",
    "makeup_moon": "La Lluna",
    "makeup_sun": "El Sol",
    "makeup_distance": "La distància de la Lluna",
    "makeup_moon_tilt": "La declinació de la Lluna",
    "makeup_sun_tilt": "La declinació del Sol",
    "makeup_key_size": ("Cada altura és la meitat de l'oscil·lació entre baixamar i plenamar "
                        "deguda a aquesta causa."),
    "makeup_key_gain": "× la compara amb la mateixa contribució en un oceà ideal.",
    "makeup_key_sea": "La forma i la fondària del mar canvien la mida que assoleix aquí.",
    "makeup_key_phases": "lluna nova, plena",
    # p for perigeu
    "makeup_mark_near": "p",
    "makeup_key_near": "Lluna més propera",
    "makeup_key_far": "més al nord, al sud",
    "makeup_key_equator": "sobre l'equador",
}


SUNSHINE = {
    "today": "avui",
    "in_day": "d'aquí a {n} dia",
    "in_days": "d'aquí a {n} dies",
    "day_ago": "fa {n} dia",
    "days_ago": "fa {n} dies",
    "sky_night": "nit",
    "sky_astronomical": "crepuscle astronòmic",
    "sky_nautical": "crepuscle nàutic",
    "sky_civil": "crepuscle civil",
    "sky_day": "dia",
    "midnight_sun": "sol de mitjanit",
    "polar_night": "nit polar",
    "solar_noon": "migdia solar",
    "sunrise": "sortida del sol",
    "sunset": "posta de sol",
}


# The axis's three letters, where MONTHS' abbreviations would end in a
# full stop (ag.) or cut maig to "mai" anyway
CHART_MONTHS = ["gen", "feb", "mar", "abr", "mai", "jun",
                "jul", "ag", "set", "oct", "nov", "des"]


HOURS = {"night": "nit", "in_time": "d'aquí a {dur}", "koku": "1 koku", "fast": "dejuni",
         "midnight": "mitjanit", "iftar": "iftar",
         "candles": "espelmes", "candle_lighting": "encesa de les espelmes"}


# The time of day before the count, as in the Japanese, so that "matí
# cinc" is not read as the clock's "les cinc del matí"
EDO_HOURS = {
    "ake_mutsu": "alba sis",
    "ake_mutsu_full": "alba sis, l'hora del conill",
    "asa_itsutsu": "matí cinc",
    "asa_itsutsu_full": "matí cinc, l'hora del drac",
    "asa_yotsu": "matí quatre",
    "asa_yotsu_full": "matí quatre, l'hora de la serp",
    "hiru_kokonotsu": "migdia nou",
    "hiru_kokonotsu_full": "migdia nou, l'hora del cavall",
    "hiru_yatsu": "dia vuit",
    "hiru_yatsu_full": "dia vuit, l'hora de la cabra",
    "yuu_nanatsu": "tarda set",
    "yuu_nanatsu_full": "tarda set, l'hora del mico",
    "kure_mutsu": "capvespre sis",
    "kure_mutsu_full": "capvespre sis, l'hora del gall",
    "yoru_itsutsu": "nit cinc",
    "yoru_itsutsu_full": "nit cinc, l'hora del gos",
    "yoru_yotsu": "nit quatre",
    "yoru_yotsu_full": "nit quatre, l'hora del porc",
    "yoru_kokonotsu": "mitjanit nou",
    "yoru_kokonotsu_full": "mitjanit nou, l'hora de la rata",
    "yoru_yatsu": "nit vuit",
    "yoru_yatsu_full": "nit vuit, l'hora del bou",
    "akatsuki_nanatsu": "matinada set",
    "akatsuki_nanatsu_full": "matinada set, l'hora del tigre",
}


MOON = {
    "illuminated": "{pct} % il·luminada",
    "age": "dia {age} de {total}",
    "lunar_age": "edat lunar {age} d",
    "up_now": "Visible ara",
    "above_horizon": "{alt}° sobre l'horitzó",
    "below_horizon": "Sota l'horitzó",
    "moonrise": "Sortida de la Lluna",
    "moonset": "Posta de la Lluna",
    "in_days": "d'aquí a {days} d",
    "begins_at_sunset": "comença a la posta de sol",
    "in_time": "d'aquí a {dur}",
    "year_day": "Dia {n} de {total}",
    "week_of_summer": "setmana {n} de l'estiu",
    "week_of_winter": "setmana {n} de l'hivern",
    # The almanac's halves of the month, as Catalan gardeners name them
    "light_of_moon": "lluna creixent",
    "dark_of_moon": "lluna minvant",
    "good_for": "Bo per a {things}",
    "hold_off": "Eviteu {things}",
    "light_good": "sembrar el que creix sobre terra, empeltar, trasplantar",
    "light_hold": "els cultius d'arrel",
    "dark_good": "cultius d'arrel, podar, desherbar",
    "dark_hold": "sembrar el que creix sobre terra",
    "solunar_major": "Període solunar major",
    "solunar_minor": "menor",
    # ca.wikipedia's "Equinocci" and "Solstici"
    "spring_equinox": "Equinocci de primavera",
    "summer_solstice": "Solstici d'estiu",
    "autumn_equinox": "Equinocci de tardor",
    "winter_solstice": "Solstici d'hivern",
    "lunar_date": "mes {month}, dia {day}",
    "lunar_date_leap": "mes {month} intercalar, dia {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "mes {month}",
    "thai_waxing": "{month} · dia {day} creixent",
    "thai_waning": "{month} · dia {day} minvant",
    # ZODIAC carries the "de la" / "del": "Any del Cavall", as
    # ca.wikipedia's "Astrologia xinesa" writes "l'any del Cavall"
    "animal_year": "Any {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra avui",
    # No Hijri month begins with a vowel, so the "de" never elides:
    # "23 de ramadà de 1447 AH", as ca.wikipedia's "Ràjab" writes "28 de
    # ràjab del 1342 AH"
    "hijri_date": "{day} de {month} de {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nowruz {year}",
    # HEBREW_MONTHS' "_in_date" forms carry the "de", or "d'" before a
    # vowel: "20 d'Elul de 5786"
    "hebrew_date": "{day} {month} de {year}",
    # ca.wikipedia's "Roix Hodeix"
    "rosh_chodesh": "Roix Hodeix {month}",
}


MOON_CALENDARS = {
    "chinese": "xinès",
    "japanese": "japonès",
    "korean": "coreà",
    "vietnamese": "vietnamita",
    "thai": "tailandès",
    "hawaiian": "hawaià",
    "samoan": "samoà",
    "chamorro": "chamorro",
    "refaluwasch": "refaluwasch",
    "islamic": "islàmic",
    "hebrew": "hebreu",
    "icelandic": "islandès",
    "almanac": "Old Farmer's Almanac",
    "none": "cap",
}


# No Catalan source lists the solar terms: ca.wikipedia's "Astrologia
# xinesa" tables them in characters and pinyin only, and the
# Generalitat's "Guia d'estil per al tractament de mots xinesos en
# català" (2021) names Qingming and Dongzhi only as festivals.  So the
# twenty that are not equinoxes or solstices keep their pinyin, as
# ca.wikipedia's "Primavera" writes Lichun, Chunfen and Lixia.
SOLAR_TERMS = {
    "spring_equinox": "Equinocci de primavera",
    "clear_and_bright": "Qingming",
    "grain_rain": "Guyu",
    "start_of_summer": "Lixia",
    "grain_buds": "Xiaoman",
    "grain_in_ear": "Mangzhong",
    "summer_solstice": "Solstici d'estiu",
    "minor_heat": "Xiaoshu",
    "major_heat": "Dashu",
    "start_of_autumn": "Liqiu",
    "end_of_heat": "Chushu",
    "white_dew": "Bailu",
    "autumn_equinox": "Equinocci de tardor",
    "cold_dew": "Hanlu",
    "frosts_descent": "Shuangjiang",
    "start_of_winter": "Lidong",
    "minor_snow": "Xiaoxue",
    "major_snow": "Daxue",
    "winter_solstice": "Solstici d'hivern",
    "minor_cold": "Xiaohan",
    "major_cold": "Dahan",
    "start_of_spring": "Lichun",
    "rain_water": "Yushui",
    "awakening_of_insects": "Jingzhe",
}


# The Chinese festivals as the Generalitat's style guide for Chinese
# words names them (ch. 9, "Calendari i festes"), which ca.wikipedia
# follows for the Mid-Autumn Festival and the New Year; the guide
# rejects Wikipedia's "Festival dels Fanalets".  The Vietnamese New Year
# is ca.wikipedia's "Any Nou Vietnamita".  The Japanese, Korean and other
# Vietnamese festivals have no Catalan names and keep their own, as
# ca.wikipedia's "Calendari coreà" writes Seollal and Chuseok; Hùng
# Kings' Day and the Kitchen Gods' day take their Vietnamese names.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Any Nou Xinès",
    "lantern_festival": "Festa dels Fanalets",
    "dragon_boat": "Festa de les Barques de Drac",
    "qixi": "Festa del Doble Set",
    "mid_autumn": "Festa de la Mitja Tardor",
    "double_ninth": "Festa del Doble Yang",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Any Nou Vietnamita",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Giỗ Tổ Hùng Vương",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Festa de la Mitja Tardor",
    "kitchen_gods": "Ông Táo",
}


# The Thai names, as ca.wikipedia's "Tailàndia" and "Vassa" write them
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
    "source": "Font: {site}",
}


# In the form animal_year's slot takes, with the capital ca.wikipedia
# gives the animal there; the animals are its "Calendari xinès"'s
ZODIAC = {
    "rat": "de la Rata",
    "ox": "del Bou",
    "tiger": "del Tigre",
    "rabbit": "del Conill",
    "dragon": "del Drac",
    "snake": "de la Serp",
    "horse": "del Cavall",
    "goat": "de la Cabra",
    "monkey": "del Mico",
    "rooster": "del Gall",
    "dog": "del Gos",
    "pig": "del Porc",
}


# As ca.wikipedia's "Calendari musulmà" lists them, in lower case
HIJRI_MONTHS = {
    "muharram": "muhàrram",
    "safar": "sàfar",
    "rabi_al_awwal": "rabí al-àwwal",
    "rabi_al_thani": "rabí al-àkhir",
    "jumada_al_ula": "jumada al-ula",
    "jumada_al_thani": "jumada al-àkhira",
    "rajab": "ràjab",
    "shaban": "xaban",
    "ramadan": "ramadà",
    "shawwal": "xawwal",
    "dhu_al_qadah": "dhu-l-qada",
    "dhu_al_hijjah": "dhu-l-hijja",
}


# ca.wikipedia's titles: "Cap d'any musulmà", "Aixura", "Màwlid an-Nabí",
# "Nit del Destí", "Id al-Fitr", "Dia d'Arafa", and the first name in
# the lead of "Festa del sacrifici"; the start of the fast as "Ramadà"'s
# caption "Dia d'inici del Ramadà" has it
HIJRI_OBSERVANCES = {
    "new_year": "Cap d'any musulmà",
    "ashura": "Aixura",
    "mawlid": "Màwlid an-Nabí",
    "ramadan": "Inici del Ramadà",
    "qadr": "Nit del Destí",
    "eid_fitr": "Id al-Fitr",
    "arafah": "Dia d'Arafa",
    "eid_adha": "Id al-Ad·ha",
}


# ca.wikipedia's "Nowruz", and the names its articles on Persian
# astronomy and on the Iranian New Year use; Sadeh and Chaharshanbe Suri
# have none in Catalan and keep the customary transliteration
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah be-dar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Nit de Yaldā",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Sol", "moon": "Lluna",
    "mercury": "Mercuri", "venus": "Venus", "mars": "Mart",
    "jupiter": "Júpiter", "saturn": "Saturn", "uranus": "Urà",
    "neptune": "Neptú",
    # "Cap a l'E" would want its article to elide; "direcció" takes none
    "facing": "direcció {dir}",
    "field_of_view": "{deg}° d'amplada",
    "overhead": "al zenit",
    "planets_none": "cap planeta visible",
    "star": "estrella",
    "magnitude": "mag {mag}",
    "search_prompt": "nom o identificador de catàleg",
    "search_none": "res amb aquest nom",
    "rises_at": "{name} surt a les {time}, direcció {dir}",
    "never_rises": "{name} no surt mai des d'aquí",
    "search_jump": "retorn de nou per anar a aquell moment",
    "tradition": "tradició",
}


# Adjectives agree with "el cel", the sky each draws; the proper names
# stay as they are
SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "bielorús",
    "blackfoot": "peus negres",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "xinès",
    "chinese-modern": "xinès contemporani",
    "hawaiian": "hawaià",
    "indian": "vèdic",
    "japanese": "mansions lunars japoneses",
    "mandar": "Mandar",
    "maori": "maori",
    "mongolian": "mongol",
    "norse": "nòrdic",
    "romanian": "romanès",
    "ruelle": "Ruelle",
    "sami": "sami",
    "siberian": "siberià",
    "tongan": "tongà",
    "tukano": "Tukano",
    "snt": "occidental (Sky & Telescope)",
    "rey": "occidental (H.A.Rey)",
}


# As ca.wikipedia's "Calendari hebreu" lists them, with the capital its
# list gives them; a leap year's two are its "adar àlef" and "adar bet".
# Inside a date a month takes "de", or "d'" before a vowel or mute h, as
# the same page writes "1r d'elul" and "el mes d'heixvan"
HEBREW_MONTHS = {
    "nisan": "Nissan",
    "nisan_in_date": "de Nissan",
    "iyar": "Iar",
    "iyar_in_date": "de Iar",
    "sivan": "Sivan",
    "sivan_in_date": "de Sivan",
    "tammuz": "Tammuz",
    "tammuz_in_date": "de Tammuz",
    "av": "Av",
    "av_in_date": "d'Av",
    "elul": "Elul",
    "elul_in_date": "d'Elul",
    "tishrei": "Tixrí",
    "tishrei_in_date": "de Tixrí",
    "cheshvan": "Heixvan",
    "cheshvan_in_date": "d'Heixvan",
    "kislev": "Quisleu",
    "kislev_in_date": "de Quisleu",
    "tevet": "Tevet",
    "tevet_in_date": "de Tevet",
    "shevat": "Xevat",
    "shevat_in_date": "de Xevat",
    "adar": "Adar",
    "adar_in_date": "d'Adar",
    "adar_2": "Adar bet",
    "adar_2_in_date": "d'Adar bet",
    "adar_1": "Adar àlef",
    "adar_1_in_date": "d'Adar àlef",
}


# ca.wikipedia's titles
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roix ha-Xanà",
    "yom_kippur": "Yom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Xeminí Atséret",
    "simchat_torah": "Simhat Torà",
    "shemini_atzeret_simchat_torah": "Xeminí Atséret / Simhat Torà",
    "hanukkah": "Hanukkà",
    "tu_bishvat": "Tu bi-Xevat",
    "purim": "Purim",
    "pesach": "Péssah",
    "shavuot": "Xavuot",
    "tisha_bav": "Tixà be-Av",
}


CLI = {
    "or_two": "{first} o {last}",
    "or_more": "{rest} o {last}",

    # The usage screen
    "usage_description": ("linecast {version} — el temps, la llum del sol, la Lluna, el cel, les "
                          "marees, el radar i els mapes al terminal"),
    "section_commands": "ordres",
    "section_settings": "configuració (sense valor, la mostra; amb un valor, la desa)",
    "section_housekeeping": "manteniment",
    "usage_epilog": ("Per a una sola execució, una opció substitueix la configuració: --location "
                     "\"Sant Cugat\" o 41.88,-87.63, --lang fr, --imperial, --24h. Executeu "
                     "qualsevol ordre amb --help per veure'n les opcions."),
    "moon_tonight": "{icon} {name}, {percent} il·luminada",
    "blurb_weather": "Temps actual, corba de temperatura, previsió i avisos",
    "blurb_sunshine": "L'arc del sol, de l'alba al capvespre, o l'any sencer",
    "blurb_moon": "Lluna d'aquesta nit, sortida i posta, calendari del mes",
    "blurb_sky": "Estrelles, planetes i Via Làctia tal com es veuen",
    "blurb_tides": "Marees de l'estació més propera, o d'un model global",
    "blurb_radar": "Radar sobre un mapa: l'última hora i la propera",
    "blurb_maps": "Mapes de carrers, relleu ombrejat i rutes",
    "blurb_link": "Ordres curtes weather, moon, … al costat de linecast",
    "blurb_doctor": "Els fitxers, el terminal i quins proveïdors responen",
    "blurb_completion": "Script de compleció per a bash, zsh, fish o nushell",
    "blurb_location": "Un lloc fix, en comptes del que suggereix l'adreça IP",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: la unitat del vent, siguin quines siguin les altres",
    "blurb_clock": "12 hores o 24 hores",
    "blurb_week": "{choices}: el dia en què comença la setmana a la vista mensual de la Lluna",
    "blurb_dewpoint": ("{choices}: el punt de rosada en una línia tènue darrere la corba horària "
                       "de temperatura"),
    "blurb_dates": "{choices}, per escriure les dates (solar-hijri és el valor per defecte en persa)",
    "blurb_digits": ("latin (0-9) o native, per escriure els nombres (native, ۰-۹, és el valor "
                     "per defecte en persa)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: el calendari tradicional que segueix la Lluna",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong i disset més, o none: de quina "
                      "tradició són les constel·lacions que dibuixa el cel"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili o none: les hores "
                    "amb què sunshine compta el dia"),

    # argparse's own words
    "argparse_usage": "ús: ",
    "argparse_options": "opcions",
    "argparse_positionals": "arguments posicionals",
    "argparse_error": "{prog}: error: {message}",

    "help_flag": "mostra aquest missatge d'ajuda i surt",
    "version_flag": "mostra el número de versió del programa i surt",
    "debug_flag": "mostra informació de diagnòstic a stderr",

    "view_epilog": "En una vista interactiva, premeu ? per veure els controls; Esc tanca l'ajuda.",
    "group_units_clock_language": "unitats, rellotge i llengua",
    "group_units_language": "unitats i llengua",
    "group_clock_language": "rellotge i llengua",
    "group_language": "llengua",
    "group_icons_colors": "icones i colors",
    "group_output": "sortida",
    "group_other": "altres",

    # The flags most views share
    "location_help": "ubicació com a 'lat,lng' o nom d'un lloc",
    "celsius_help": "temperatures en graus Celsius, siguin quines siguin les altres unitats",
    "fahrenheit_help": "temperatures en graus Fahrenheit, siguin quines siguin les altres unitats",
    "kn_knots": "kn (nusos)",
    "wind_units_help": ("{choices}\nVelocitat del vent en aquesta unitat, siguin quines siguin les "
                        "altres unitats. Per defecte: mph amb unitats imperials; amb les "
                        "mètriques, m/s en les llengües on les previsions la fan servir i, si no, "
                        "km/h; 'linecast wind' en desa una"),
    "clock_24_help": "rellotge de 24 hores",
    "clock_12_help": "rellotge de 12 hores",
    "lang_help": ("{codes}; o una variant regional: {variants}\nLa llengua en què parla linecast. "
                  "Per defecte: la del terminal; 'linecast language' en desa una"),
    "icons_help": ("glifs Nerd Font, emojis estàndard o Unicode simple. Per defecte: el que pugui "
                   "mostrar el terminal; 'linecast icons' en desa un joc"),
    "classic_colors_help": "una paleta fixa, en lloc d'una adaptada als colors del terminal",
    "print_help": "imprimeix una sola vegada, en lloc d'obrir la vista interactiva",
    "width_help": ("amplada de la sortida en cel·les o en percentatge del terminal, p. ex. 80 o "
                   "50% (implica --print)"),
    "height_help": ("alçada de la sortida en cel·les o en percentatge del terminal, p. ex. 24 o "
                    "50% (implica --print)"),
    "oneline_help": "una sola línia, per a una barra d'estat o l'indicador d'ordres",
    "prose_help": "imprimeix la previsió en prosa; amb --oneline, va després d'aquesta línia",
    "json_help": "sortida JSON llegible per màquina (implica --print)",
    "search_help": "cerca una ubicació i surt",

    # Errors in the flags
    "zoom_invalid": "s'esperaven graus per sobre de 0; s'ha rebut {value}",
    "dimension_invalid": "s'esperava un nombre positiu de cel·les o un percentatge (0 < % <= 100)",
    "wind_units_invalid": "s'esperava {choices}; s'ha rebut {value}",
    "flags_together": "{first} no es pot combinar amb {second}",
    "size_flags_together": ("--width i --height donen mida a una vista; no es poden fer servir "
                            "amb {flags}"),
    "view_flag_refused_today": ("{flag} no té sortida {mode} ({flag} és una vista; {mode} descriu "
                                "el dia d'avui)"),
    "view_flag_refused_now": ("{flag} no té sortida {mode} ({flag} és una vista; {mode} descriu "
                              "el moment actual)"),

    # weather --help
    "weather_metric_help": ("unitats mètriques: graus Celsius, km/h (m/s en les llengües que la "
                            "fan servir), mm"),
    "weather_imperial_help": "unitats imperials: graus Fahrenheit, mph, polzades",
    "weather_temp_range_help": ("l'escala del gràfic de temperatura: un any típic aquí (climate), "
                                "només aquesta previsió (forecast) o de -40 a 50 °C (world). Per "
                                "defecte: auto, que és climate quan la finestra és prou alta"),
    "weather_no_shading_help": "sense l'ombrejat de dia i nit darrere el gràfic horari",
    "weather_dewpoint_help": ("el punt de rosada en una línia tènue darrere la corba horària de "
                              "temperatura"),
    "weather_year_help": ("obre a la vista anual: màximes, mínimes i precipitació comparades amb "
                          "els darrers deu anys (v alterna previsió / mes / any)"),
    "weather_month_help": ("obre a les temperatures horàries d'aquest mes (les fletxes canvien de "
                           "mes; m alterna temperatura / diferència)"),
    "weather_month_departure_help": ("obre a les diferències d'aquest mes respecte a la mitjana "
                                     "horària de deu anys"),

    # tides --help
    "tides_metric_help": "altures en metres",
    "tides_imperial_help": "altures en peus",
    "tides_location_help": ("cerca l'estació més propera a 'lat,lng' o a un lloc, en lloc de la "
                            "ubicació actual"),
    "tides_station_help": "identificador o nom de l'estació (de qualsevol proveïdor)",
    "tides_search_help": "cerca una estació i surt; sense text de cerca, equival a --nearby",
    "tides_nearby_help": "llista les estacions de marea més properes i surt",
    "tides_month_help": ("obre a la vista mensual: una fila amb les marees de cada dia (v recorre "
                         "les vistes)"),
    "tides_year_help": ("obre a la vista anual: amplituds diàries previstes i extrems mesurats, on "
                        "n'hi hagi; requereix una font amb prediccions per a tot l'any"),
    "tides_makeup_help": ("obre a la vista de composició: què mou la marea al llarg del mes, de "
                          "l'any i del llarg cicle de la Lluna; requereix una font amb prediccions "
                          "per a tot l'any"),

    # sunshine --help
    "sunshine_no_text_help": ("amaga el text de suport i manté la ubicació i el rellotge (t "
                              "l'alterna)"),
    "sunshine_year_help": ("obre a la vista anual: cada dia de l'any com una columna de cel de dia "
                           "i de nit (v alterna entre les vistes)"),
    "sunshine_dst_help": ("a la vista anual, mostra els canvis d'hora com a esglaons, cada dia amb "
                          "la seva diferència respecte a UTC (per defecte: la d'avui tot l'any)"),
    "sunshine_hours_help": ("{choices}\nCompta el dia segons les hores d'una tradició. Els "
                            "horaris de pregària segons una convenció o escola concreta, com "
                            "islamic-mwl, es llisten a 'linecast hours --help'. Per defecte: les "
                            "pròpies de la llengua, si en té; 'linecast hours' en desa unes"),

    # moon --help
    "moon_no_text_help": ("amaga el text de la vista de disc (t l'alterna; el calendari no "
                          "canvia)"),
    "moon_month_help": ("obre a la vista mensual: un calendari de les fases del mes (v alterna "
                        "entre les vistes)"),
    "moon_calendar_help": ("{choices}\nAfegeix un calendari tradicional i les seves festes, o "
                           "l'Old Farmer's Almanac. Per defecte: el calendari propi de la "
                           "llengua, si en té; 'linecast calendar' en desa un"),
    "moon_week_start_help": ("el dia en què comença la setmana a la vista mensual. Per defecte: "
                             "el que fan servir els calendaris del país; 'linecast week' en desa "
                             "un"),

    # sky --help
    "sky_facing_help": ("cap on mirar: un punt cardinal (N, NE, E, …) o un rumb en graus (per "
                        "defecte: la Lluna si és sobre l'horitzó; si no, un planeta brillant; si "
                        "no, el sud)"),
    "sky_at_help": ("obre en un objecte del cel pel nom o l'identificador de catàleg (Vega, "
                    "Júpiter, Orion, M31), amb el zoom ajustat per enquadrar-lo"),
    "sky_fov_help": ("quants graus de cel abasta la pantalla, de 6 a 236 (per defecte 110; + i - "
                     "canvien el zoom a la vista)"),
    "sky_culture_help": ("{choices}\nDibuixa les constel·lacions i els noms d'estrelles d'una "
                         "altra tradició en lloc dels de la UAI; c les recorre a la vista. Per "
                         "defecte: el cel propi de la llengua, si en té; 'linecast culture' en "
                         "desa una"),

    # radar --help
    "radar_metric_help": ("unitats mètriques: graus Celsius, km/h (m/s en les llengües que la "
                          "fan servir), quilòmetres"),
    "radar_imperial_help": "unitats imperials: graus Fahrenheit, mph, milles",
    "radar_zoom_help": "graus de latitud que es mostren de dalt a baix (per defecte 6)",
    "radar_theme_help": ("{choices}\nL'escala de colors amb què es dibuixen la pluja i la neu; t "
                         "en tria una a la vista. Per defecte: terminal, una escala feta amb la "
                         "paleta pròpia del terminal"),
    "radar_layer_help": ("{choices}\nQuè mostra el mapa: la pluja i la neu del radar, o el mosaic "
                         "horari de núvols per satèl·lit; S alterna entre tots dos a la vista. "
                         "Per defecte: radar"),
    "radar_layers_help": ("{choices}\nCapes afegides: la temperatura com un tint i el vent com a "
                          "fletxes; 1 i 2 les alternen a la vista. Per defecte: cap"),
    "radar_source_help": ("librewxr, rainviewer o iem (NEXRAD, només als EUA): una sola font per "
                          "a les imatges, en lloc de la triada per al lloc, per comparar què "
                          "mostra cadascuna"),

    # maps --help
    "maps_metric_help": "unitats mètriques: quilòmetres i metres",
    "maps_imperial_help": "unitats imperials: milles i peus",
    "maps_no_text_help": "amaga la capçalera i el peu (t l'alterna; f controla les etiquetes)",
    "maps_zoom_help": ("graus de latitud que es mostren de dalt a baix (per defecte 0.05 a la "
                       "vista de carrers, 4 a la de relleu)"),
    "maps_view_help": ("street (un mapa de carrers), terrain (el relleu del terreny) o now: el "
                       "globus en relleu amb la llum del dia i els núvols, girant a poc a poc i "
                       "sense text ni etiquetes (t, f, espai els alternen). Per defecte: street"),
    "maps_to_help": "ruta fins a un lloc o 'lat,lng' des de l'origen",
    "maps_from_help": "ruta des d'un lloc o 'lat,lng' (per defecte: la ubicació actual)",
    "maps_profile_help": "{choices}: com es recorre la ruta (per defecte car)",

    # linecast completion --help
    "completion_description": ("Imprimeix un script de compleció per a l'intèrpret d'ordres, que "
                               "cobreix cada ordre, cada opció i els noms curts"),
    "completion_epilog": ("Bash i zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: deseu l'script a "
                          "~/.config/nushell/completions i carregueu-lo amb `use` des de "
                          "config.nu; cobreix els noms curts que `linecast link` hagi creat fins "
                          "aleshores."),
    "completion_shell_help": "bash, zsh, fish o nu (nushell)",
    "completion_unknown_shell": "linecast completion: intèrpret d'ordres desconegut «{shell}»",
    "completion_shells": "S'esperava un d'aquests: {shells}",

    # linecast link
    "link_description": "Crea (o elimina) les ordres curtes com a enllaços a linecast",
    "link_dir_help": "on posar els enllaços (per defecte: al costat de linecast)",
    "link_remove_help": "elimina els enllaços que ha creat aquesta ordre",
    "link_in": "a {directory}:",
    "link_linked": "{name}: enllaçat a linecast",
    "link_copied": "{name}: còpia de linecast",
    "link_kept": "ja enllaçats: {names}",
    "link_refused": ("{name}: aquí hi ha instal·lada una altra cosa, no s'hi toca (feu servir "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} no és al PATH.",
    "link_removed": "eliminats: {names}",
    "link_none_removed": "no hi ha res a eliminar",
    "link_not_ours": "{name}: no és un enllaç a linecast, no s'hi toca",
    "link_no_binary": ("linecast link necessita el binari de linecast instal·lat; executeu-lo com "
                       "a `linecast link`, no mitjançant python -m."),
    "link_not_a_directory": "{directory} no és un directori.",
    "link_cannot_write": ("No es pot escriure a {directory}: {reason}. --dir posa els enllaços en "
                          "un directori propi que sigui al PATH, com ara ~/.local/bin."),

    # Errors a command ends with
    "unknown_command": "linecast: ordre desconeguda «{command}»",
    "did_you_mean": "Volíeu dir '{command}'?",
    "run_help": "Executeu 'linecast --help' per veure'n l'ús.",
    "place_not_found": "No hi ha cap ubicació que coincideixi amb «{query}».",
    "place_off_planet": ("«{query}» no és al planeta: la latitud va de -90 a 90, i la longitud de "
                         "-180 a 180."),
    "search_failed": "La cerca ha fallat: {error}",
    "location_unknown": "No s'ha pogut determinar la ubicació.",
    "weather_unavailable": "No s'han pogut obtenir les dades meteorològiques.",
    "search_usage_flag": "Ús: {prog} --location LAT,LNG",
    "search_usage_or": " o: linecast location set LAT,LNG",
    "search_usage": "Ús: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: perfil no vàlid «{profile}» — trieu {choices}",
    "maps_geocoder_unreachable": "maps: no s'ha pogut contactar amb cap geocodificador per a {flag}",
    "radar_unknown_theme": "Tema de radar desconegut: «{theme}». Temes: {themes}.",
    "radar_unknown_layers": "Capa de radar desconeguda a «{layers}». Capes: temp, wind.",
    "radar_unknown_layer": "Capa de radar desconeguda. Capes: radar, satellite.",
    "radar_unknown_source": "Font de radar desconeguda. Fonts: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "no és una direcció: {text}",
    "sky_not_found": "no hi ha res al cel que es digui {name}",
    "sky_not_found_near": "no hi ha res al cel que es digui {name}; volíeu dir {near}?",
    "tides_no_station_matching": ("No hi ha cap estació que coincideixi amb «{query}». Proveu "
                                  "`linecast tides --nearby` per llistar les estacions més "
                                  "properes."),
    "tides_location_unknown": ("No s'ha pogut determinar la ubicació per cercar una estació de "
                               "marea."),
    "tides_no_station": ("No hi ha cap estació de marea a menys de 100 milles nàutiques, i el "
                         "model global de marees no cobreix aquesta zona (és terra endins?)."),
    "tides_no_station_try": ("Proveu `linecast tides --nearby` per llistar les estacions més "
                             "properes, o `linecast tides --station <id o nom>`."),
    "tides_tidecheck_hint": ("Per cobrir més estacions, definiu LINECAST_TIDECHECK_KEY (gratuïta a "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} no està disponible per a {station}: aquesta font no té "
                               "prediccions per a tot l'any; proveu --month"),
    "tides_nearest": "Estacions de marea més properes:",
    "tides_more_stations": "... i {n} més",
    "tides_station_hint": "Feu servir `linecast tides --station <id o nom>` per veure'n una.",
    "tidecheck_used": ("TideCheck: {used} de {limit} sol·licituds del pla gratuït utilitzades avui "
                       "(UTC)"),
    "tidecheck_spent": ("TideCheck: s'han utilitzat avui les {limit} sol·licituds del pla gratuït "
                        "(UTC); només resultats de la memòria cau fins que es reiniciï"),
    "tidecheck_sent": "TideCheck: {used} sol·licituds enviades avui (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} sol·licitud enviada avui (UTC)",

    # doctor --help
    "doctor_description": ("Mostra on desa linecast els fitxers, què veu del terminal i quins "
                           "proveïdors responen"),
    "doctor_offline_help": "omet les consultes als proveïdors",
    "doctor_json_help": "el mateix informe com un objecte JSON, per als informes d'errors",

    # The settings commands.  "X definit com a {value}" keeps the value
    # as typed, after a "com a" that takes no article.
    "setting_fixed": "fixat",
    "setting_overridden": "{source} substitueix la configuració desada ({saved}).",
    "setting_run_to_fix": "Executeu {commands} per fixar-la.",
    # Only the calendar's line reads this one: un calendari
    "setting_run_to_fix_one": "Executeu {commands} per fixar-ne un.",
    "setting_run_auto_default": "Executeu '{command}' per tornar al valor per defecte.",
    "setting_run_auto_again": "Executeu '{command}' perquè torni a decidir-ho la llengua.",
    "setting_run_auto_instead": "Executeu '{command}' perquè ho decideixi la llengua.",
    # In apposition to "l'ordre", since "de" would elide before icons
    "setting_help_show": "mostra la configuració actual de l'ordre {name} (per defecte)",
    "setting_help_auto_language": "esborra la configuració desada i segueix la llengua",
    "config_unsaved": "No s'ha pogut desar la configuració a {path}: {reason}",
    "config_unreadable": ("no s'ha pogut llegir ({error}); corregiu-lo o elimineu-lo i torneu-ho "
                          "a provar"),
    "config_not_object": ("no conté cap objecte JSON; corregiu-lo o elimineu-lo i torneu-ho a "
                          "provar"),

    # linecast location
    "location_description": ("Mostra o defineix una ubicació fixa que substitueix la "
                             "geolocalització per IP"),
    "location_help_set": "desa una ubicació fixa",
    "location_help_place": "nom d'un lloc o 'lat,lng'",
    "location_help_auto": "esborra la ubicació fixa i fa servir la geolocalització per IP",
    "location_help_search": "llista els llocs que coincideixen amb una cerca",
    "location_help_query": "part del nom d'un lloc",
    "location_auto_tag": "auto (geolocalització per IP)",
    "location_run_auto": "Executeu 'linecast location auto' per tornar a la geolocalització per IP.",
    "location_set": "Ubicació definida com a {label} ({latlng})",
    "location_auto": "Ubicació definida com a auto (geolocalització per IP)",

    # linecast language
    "language_description": "Mostra o defineix la llengua en què parla linecast",
    "language_help_action": ("mostra la llengua actual (per defecte), desa un codi de llengua, o "
                             "auto per seguir la llengua del terminal"),
    "language_epilog": ("Llengües: {codes}; les variants regionals: {variants}. També val el nom "
                        "d'una configuració regional (zh-TW és zh-Hant, pt_BR és pt), i qualsevol "
                        "altre codi de dues lletres es desa per als proveïdors que publiquen en "
                        "aquella llengua (els avisos de l'Índia, per exemple), mentre que la resta "
                        "continua en anglès."),
    "language_invalid": "«{value}» no és un codi de llengua; trieu entre {codes}",
    "language_unspoken": "no és una llengua de linecast: en anglès, excepte on un proveïdor l'ofereixi",
    "language_default": "per defecte",
    "language_pick": "Executeu 'linecast language <code>' per triar-ne una:",
    "language_variants": "o una variant regional:",
    "language_run_auto": "Executeu 'linecast language auto' per seguir la llengua del terminal.",
    "language_set": "Llengua definida com a {code} ({name})",
    "language_auto_locale": "Llengua definida com a auto ({code} {name}, segons {source})",
    "language_auto_english": "Llengua definida com a auto (anglès)",

    # linecast units
    "units_description": "Mostra o defineix les unitats de mesura preferides",
    "units_help_metric": "graus Celsius, km/h (m/s en algunes llengües), mm i metres a tot arreu",
    "units_help_imperial": "graus Fahrenheit, mph, polzades i peus a tot arreu",
    "units_help_auto": "esborra les unitats desades i fa servir les del país",
    "units_auto_unknown": "auto: país desconegut, per tant metric",
    "units_set_metric": "Unitats definides com a metric (graus Celsius, km/h o m/s, mm, metres)",
    "units_set_imperial": ("Unitats definides com a imperial (graus Fahrenheit, mph, polzades, "
                           "peus)"),
    "units_auto": "Unitats definides com a auto (mètriques; imperials als EUA)",

    # linecast wind
    "wind_description": "Mostra o defineix la unitat de la velocitat del vent a weather i radar",
    "wind_help_kmh": "quilòmetres per hora, siguin quines siguin les altres unitats",
    "wind_help_ms": "metres per segon, siguin quines siguin les altres unitats",
    "wind_help_mph": "milles per hora, siguin quines siguin les altres unitats",
    "wind_help_kn": "nusos, siguin quines siguin les altres unitats",
    "wind_help_auto": "esborra la unitat de vent desada i segueix les unitats i la llengua",
    "wind_auto_tag": "auto: unitats {units}, {code}",
    "wind_set": "Velocitat del vent definida com a {unit}",
    "wind_auto": "Velocitat del vent definida com a auto (segueix les unitats i la llengua)",

    # linecast clock
    "clock_description": "Mostra o defineix el format d'hora preferit (12 o 24 hores)",
    "clock_help_12": "rellotge de 12 hores a tot arreu",
    "clock_help_24": "rellotge de 24 hores a tot arreu",
    "clock_help_auto": "esborra el rellotge desat i fa servir el del país",
    "clock_value": "{n} hores",
    "clock_auto_unknown": "auto: país desconegut, per tant 24 hores",
    "clock_set": "Rellotge definit com a {n} hores",
    "clock_auto": "Rellotge definit com a auto (segueix el país)",

    # linecast week
    "week_description": ("Mostra o defineix el dia en què comença la setmana a la vista mensual "
                         "de la Lluna"),
    "week_help_monday": "la setmana comença el dilluns a tot arreu",
    "week_help_sunday": "la setmana comença el diumenge a tot arreu",
    "week_help_saturday": "la setmana comença el dissabte a tot arreu",
    "week_help_auto": "esborra la setmana desada i fa servir la del país",
    "week_auto_unknown": "auto: país desconegut, per tant monday",
    "week_set": "Inici de setmana definit com a {week}",
    "week_auto": "Inici de setmana definit com a auto (segueix el país)",

    "dewpoint_description": ("Mostra o defineix si el gràfic horari porta la línia del punt de "
                             "rosada"),
    "dewpoint_help_off": "sense la línia del punt de rosada al gràfic horari",
    "dewpoint_help_on": ("el punt de rosada en una línia tènue darrere la corba horària de "
                         "temperatura"),
    "dewpoint_help_auto": "esborra el valor desat (off per defecte)",
    "dewpoint_set": "Línia del punt de rosada definida com a {value}",
    "dewpoint_auto": "Línia del punt de rosada definida com a auto (off per defecte)",

    # linecast dates
    "dates_description": "Mostra o defineix el calendari en què s'escriuen les dates",
    "dates_help_gregorian": "dates gregorianes en totes les llengües",
    "dates_help_solar_hijri": "dates del calendari persa, el civil de l'Iran, en totes les llengües",
    "dates_auto_tag": "auto: solar-hijri amb --lang fa, gregorian en els altres casos",
    "dates_set": "Dates definides en el calendari {choice}, en totes les llengües",
    "dates_auto": ("Dates definides com a auto (solar-hijri amb --lang fa, gregorian en els altres "
                   "casos)"),

    # linecast digits
    "digits_description": "Mostra o defineix les xifres amb què s'escriuen els nombres",
    "digits_help_latin": "0-9 en totes les llengües",
    "digits_help_native": ("les xifres pròpies de la llengua (۰-۹ en persa); les llengües sense "
                           "xifres pròpies no canvien"),
    "digits_auto_tag": "auto: les xifres pròpies de la llengua on en tingui; si no, 0-9",
    "digits_set_latin": "Xifres definides com a 0-9 en totes les llengües",
    "digits_set_native": "Xifres definides: les pròpies de cada llengua, on en tingui",
    "digits_auto": ("Xifres definides com a auto (les pròpies de la llengua on en tingui; si no, "
                    "0-9)"),

    # linecast icons
    "icons_description": "Mostra o defineix el joc d'icones preferit",
    "icons_help_nerd": "glifs Nerd Font a tot arreu (el tipus de lletra ha de ser una Nerd Font)",
    "icons_help_emoji": "emojis estàndard a tot arreu",
    "icons_help_plain": "Unicode simple a tot arreu",
    "icons_help_auto": "esborra les icones desades i les detecta segons el terminal",
    "icons_detected": "Detectat segons el terminal; la sortida redirigida sempre és plain.",
    "icons_set_nerd": "Icones definides com a nerd (glifs Nerd Font)",
    "icons_set_emoji": "Icones definides com a emoji (emojis estàndard)",
    "icons_set_plain": "Icones definides com a plain (Unicode simple)",
    "icons_auto": "Icones definides com a auto (detectades segons el terminal)",

    # linecast calendar
    "calendar_description": "Mostra o defineix el calendari tradicional que segueix la Lluna",
    "calendar_help_chinese": "农历 — mesos que comencen amb la lluna nova a UTC+8",
    "calendar_help_japanese": "旧暦 — les mateixes regles a UTC+9",
    "calendar_help_korean": "음력 — les mateixes regles a UTC+9",
    "calendar_help_vietnamese": "âm lịch — les mateixes regles a UTC+7",
    "calendar_help_thai": "จันทรคติไทย — l'aritmètica Suriyayart, amb els วันพระ i les festes",
    "calendar_help_hawaiian": ("Kaulana Mahina — nits comptades des del primer creixent visible "
                               "sobre Hawaiʻi"),
    "calendar_help_samoan": ("Samoa Nord-americana — nits comptades des del primer creixent "
                             "visible sobre Pago Pago"),
    "calendar_help_chamorro": ("Guam — nits comptades des del primer creixent visible sobre "
                               "Hagåtña"),
    "calendar_help_refaluwasch": ("CNMI — les mateixes nits, amb els noms en chamorro i en "
                                  "refaluwasch junts"),
    "calendar_help_islamic": ("Umm al-Qura — la data de l'hègira segons la regla civil de "
                              "l'Aràbia Saudita, amb el Ramadà, els dos Id i les altres "
                              "celebracions"),
    "calendar_help_hebrew": ("Hebreu — la data segons el calendari fix, amb Roix ha-Xanà, Péssah "
                             "i les altres festes"),
    "calendar_help_icelandic": ("Misseristal — les setmanes d'estiu i d'hivern de l'antic "
                                "calendari islandès, els seus mesos de Harpa a Einmánuður, i els "
                                "seus dies i llunes amb nom"),
    "calendar_help_almanac": ("Old Farmer's Almanac — la jardineria segons la Lluna i els períodes "
                              "solunars"),
    "calendar_help_none": "sense línies de calendari, sigui quina sigui la llengua",
    "calendar_help_auto": "esborra el calendari desat i segueix la llengua",
    "calendar_natural": ("chinese amb --lang zh, japanese amb ja, korean amb ko, vietnamese amb "
                         "vi, thai amb th, islamic amb fa, ar o ur, hebrew amb he, icelandic amb is; "
                         "none en els altres casos"),
    "calendar_set_none": ("Calendari desactivat; el panell de la Lluna només mostra les línies de "
                          "la fase"),
    "calendar_set_lunisolar": ("Calendari definit com a {choice}: la Lluna mostra la data lunar, "
                               "el terme solar i la festa següent en totes les llengües"),
    "calendar_set_hawaiian": ("Calendari definit com a {choice}: la Lluna anomena cada nit (el pō "
                              "mahina, el seu anahulu i el seu consell) en totes les llengües"),
    "calendar_set_samoan": ("Calendari definit com a {choice}: la Lluna anomena cada nit segons el "
                            "calendari lunar de la Samoa Nord-americana (de Masina Fou a Masina "
                            "Maunā) en totes les llengües"),
    "calendar_set_chamorro": ("Calendari definit com a {choice}: la Lluna anomena cada nit segons "
                              "el calendari lunar de Guam (de Sinahen Håcha a Sinahi) en totes les "
                              "llengües"),
    "calendar_set_refaluwasch": ("Calendari definit com a {choice}: la Lluna anomena cada nit "
                                 "segons el calendari lunar de les CNMI, amb el nom en chamorro i "
                                 "el nom en refaluwasch al costat, en totes les llengües"),
    "calendar_set_islamic": ("Calendari definit com a {choice}: la Lluna mostra la data de "
                             "l'hègira segons el calendari Umm al-Qura, el mes següent i la "
                             "propera celebració en totes les llengües"),
    "calendar_set_hebrew": ("Calendari definit com a {choice}: la Lluna mostra la data hebrea, el "
                            "mes següent i la propera festa en totes les llengües"),
    "calendar_set_icelandic": ("Calendari definit com a {choice}: la Lluna mostra la setmana "
                               "d'estiu o d'hivern, el mes, i els dies i les llunes amb nom de "
                               "l'antic calendari islandès en totes les llengües"),
    "calendar_set_thai": ("Calendari definit com a {choice}: la Lluna mostra la data lunar, el "
                          "proper วันพระ i la propera festa en totes les llengües"),
    "calendar_set_almanac": ("Calendari definit com a {choice}: la Lluna mostra la regla de "
                             "jardineria de l'Old Farmer's Almanac i els períodes solunars del dia "
                             "en totes les llengües"),
    "calendar_auto": ("Calendari definit com a auto (chinese amb --lang zh, japanese amb ja, "
                      "korean amb ko, vietnamese amb vi, thai amb th, islamic amb fa, ar o ur, hebrew "
                      "amb he, icelandic amb is; none en els altres casos)"),

    # linecast hours
    "hours_description": "Mostra o defineix el sistema d'hores amb què sunshine compta el dia",
    "hours_help_halachic": ("els zmanim segons el Gr\"a: de la sortida a la posta del sol en dotze "
                            "parts, amb les marques del dia"),
    "hours_help_halachic_mga": ("els zmanim segons el Magen Avraham: d'alot a tzeit, setanta-dos "
                                "minuts a cada banda"),
    "hours_help_roman": "dotze horae de dia, quatre vigiliae de nit",
    "hours_help_japanese": "不定時法 — sis koku de dia i sis de nit, per les campanes d'Edo",
    "hours_help_islamic": ("els horaris de pregària, de Fajr a Isha, segons la convenció del país, "
                           "i el dejuni durant el Ramadà"),
    "hours_help_islamic_hanafi": "el mateix, amb l'Asr de l'escola Hanafi",
    "hours_help_islamic_shafii": "el mateix, amb l'Asr de l'escola Shafi'i",
    # {name} is the body's name in English, so it stands in quotes
    "hours_help_method": "la convenció «{name}»",
    "hours_help_swahili": ("l'hora suahili: saa 1 asubuhi a les set, saa 1 usiku a les set del "
                           "vespre"),
    "hours_help_none": "sense hores, sigui quina sigui la llengua",
    "hours_help_auto": "esborra les hores desades i segueix la llengua",
    "hours_natural": "swahili amb --lang sw; si no, none",
    "hours_run_to_choose": "Executeu {commands} per comptar el dia en un d'aquests sistemes.",
    "hours_run_auto": "Executeu '{command}' per esborrar la configuració.",
    "hours_set_none": "Hores desactivades; sunshine manté el rellotge civil",
    "hours_set_halachic": ("Hores definides com a {choice}: sunshine compta el dia en els zmanim "
                           "segons el Gr\"a, dotze hores de la sortida a la posta del sol, i les "
                           "marques del dia d'alot a tzeit"),
    "hours_set_halachic_mga": ("Hores definides com a {choice}: sunshine compta el dia en els "
                               "zmanim segons el Magen Avraham, dotze hores d'alot a tzeit, "
                               "setanta-dos minuts a cada banda del sol"),
    "hours_set_roman": ("Hores definides com a {choice}: sunshine compta el dia en les dotze horae "
                        "del dia i les quatre vigiliae de la nit"),
    "hours_set_japanese": ("Hores definides com a {choice}: sunshine compta el dia en els sis koku "
                           "del dia i de la nit, de 明六つ a 暮六つ, tal com els tocaven les "
                           "campanes d'Edo"),
    "hours_set_islamic": ("Hores definides com a {choice}: sunshine compta el dia en els horaris "
                          "de pregària, de Fajr a Isha, segons la convenció del país, i el dejuni "
                          "durant el Ramadà"),
    "hours_set_swahili": ("Hores definides com a {choice}: sunshine compta el dia en l'hora "
                          "suahili, dotze hores des de les sis del matí i dotze des de les sis "
                          "del vespre, saa 1 asubuhi a les set"),
    "hours_set_islamic_hanafi": ("Hores definides com a {choice}: sunshine compta el dia en els "
                                 "horaris de pregària amb l'Asr més tardà de l'escola Hanafi"),
    "hours_set_islamic_shafii": ("Hores definides com a {choice}: sunshine compta el dia en els "
                                 "horaris de pregària amb l'Asr de l'escola Shafi'i, sigui quin "
                                 "sigui el país"),
    "hours_set_method": ("Hores definides com a {choice}: sunshine compta el dia en els horaris de "
                         "pregària segons la convenció «{name}», sigui quin sigui el país"),
    "hours_auto": "Hores definides com a auto (swahili amb --lang sw; si no, none)",

    # linecast culture
    "culture_description": ("Mostra o defineix la tradició del cel que dibuixa l'ordre sky: les "
                            "constel·lacions i els noms d'estrelles que fa servir"),
    "culture_help_none": "el cel de la UAI, sigui quina sigui la llengua",
    "culture_help_auto": "esborra la tradició desada i segueix la llengua",
    "culture_natural": "chinese amb --lang zh; si no, el cel de la UAI",
    "culture_run_to_fix": ("Executeu 'linecast culture NAME' per fixar-ne una; 'linecast culture "
                           "--help' les llista."),
    "culture_set_none": ("Tradició desactivada; el cel manté les constel·lacions i els noms de la "
                         "UAI"),
    # {title} stands in brackets, as it is
    "culture_set": ("Tradició definida com a {choice} ({title}): el cel dibuixa les seves "
                    "constel·lacions i els seus noms d'estrelles en totes les llengües"),
    "culture_auto": "Tradició definida com a auto (chinese amb --lang zh; si no, el cel de la UAI)",
}


DOCTOR = {
    "paths": "camins",
    "terminal": "terminal",
    "preferences": "preferències",
    "environment": "entorn",
    "providers": "proveïdors",
    "version": "versió",
    "platform": "plataforma",
    "install": "instal·lació",
    "settings": "configuració",
    "cache": "memòria cau",
    "map_tiles": "tessel·les",
    "color": "color",
    "size": "mida",
    "icons": "icones",
    "glyph_check": "prova de glifs",
    "glyph_width": "amplada dels glifs",
    "theme": "tema",
    "right_to_left": "dreta a esquerra",
    "script_check": "prova d'alfabets",
    "units": "unitats",
    "wind": "vent",
    "clock": "rellotge",
    "dewpoint": "punt de rosada",
    "week": "setmana",
    "dates": "dates",
    "digits": "xifres",
    "location": "ubicació",
    "language": "llengua",
    "calendar": "calendari",
    "culture": "tradició",
    "hours": "hores",
    "install_temporary": "temporal (get.sh); `pip install linecast` per conservar-lo",
    "settings_exists": "existeix; {keys}",
    "settings_ignored": "{name} (ignorada)",
    "settings_no_keys": "sense claus",
    "not_created": "encara no creat",
    "cache_exists": "existeix; {count} fitxers, {size}",
    "cache_exists_one": "existeix; {count} fitxer, {size}",
    "more_than": "més de {count}",
    "cache_writable": "amb permís d'escriptura",
    "cache_not_writable": "SENSE permís d'escriptura ({reason})",
    "map_tiles_size": "{size} d'aquest total (límit {cap}, es neteja quan s'inicia maps)",
    "cache_legacy": ("la ubicació antiga; ~/Library/Caches/linecast passa a fer-se servir quan "
                     "s'elimina aquesta"),
    "size_unknown": "desconeguda (no és un terminal)",
    # A variable
    "unset": "no definida",
    # Agrees with the row's "ubicació"
    "set": "definida",
    "not_tty": "stdout no és un tty",
    "theme_classic": "paleta fixa (--classic-colors)",
    "theme_probed": "paleta del terminal (consultada)",
    "theme_not_tty": "paleta fixa (sense consultar: stdout no és un tty)",
    "theme_no_answer": "paleta fixa (el terminal no ha respost a la consulta)",
    "theme_tmux": ("dins de {name}; per reenviar la paleta del terminal cal tmux 3.6 o "
                   "posterior"),
    "icons_nerd": "nerd font (aquest terminal porta els glifs)",
    "icons_emoji": ("emoji (terminal interactiu; executeu 'linecast icons nerd' si el tipus de "
                    "lletra és una Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout no és un tty)",
    "icons_plain_console": ("plain (no se sap si aquesta consola dibuixa emojis; 'linecast icons' "
                            "tria un joc)"),
    "glyphs_measured": "respostes d'aquest terminal",
    "glyphs_assumed": "suposada; el terminal no ha respost a la consulta",
    "bidi_off": "sense ordenar (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("el terminal (LINECAST_BIDI=terminal) ordena cada fragment i uneix les "
                          "lletres, on linecast el col·loca"),
    "bidi_terminal_known": ("{terminal} ordena cada fragment i uneix les lletres, on linecast el "
                            "col·loca"),
    "bidi_misplaces": ("{terminal} dibuixa massa a la dreta el que segueix el text de dreta a "
                       "esquerra, i linecast no ho pot corregir: per al persa, l'àrab o l'hebreu, "
                       "feu servir un altre terminal"),
    "bidi_reads_backwards": ("si el persa, l'àrab o l'hebreu es llegeixen al revés, la "
                             "representació bidi pròpia del terminal està desactivada: definiu "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast ordena i uneix les lletres, i demana al terminal que les dibuixi "
                      "tal com les envia"),
    "bidi_tmux": ("dins de tmux, la petició només arriba al terminal exterior amb 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "marees {units} ({source})",
    "location_auto": "auto (geolocalització per IP)",
    "nothing_set": "res definit",
    "providers_skipped": "omès (--offline)",
}
