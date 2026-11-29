"""Latin.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

The Latin of the international tradition that kept writing about the
weather, the tides, and the sky long after Rome: classical grammar,
and the words that Pliny, Virgil, Newton, the Vatican's Lexicon
Recentis Latinitatis, and Vicipaedia settled on. No macrons;
u and v, and i for the consonant (iam, Ianuarius).

The sentences are assembled from parts, and Latin declines, so the
templates are written for slots that need no case of their own. A
time is an adverb or an ablative of time ("mox", "cras mane", "circa
15:00", "die Veneris"), which stands anywhere. What falls is the
subject, in the nominative, and the verb takes its number from
PRECIP_CLASSES: showers, snow grains, and thunder are plural, and
their templates are the "_pl" forms. A turn into something else is
"in" with the accusative, from PRECIP_PARTITIVES. The days of a span
take their case from DAY_SPANS: "a die Saturni ad diem Lunae". A
place's name cannot be declined, so it stands before a colon or as
the subject.
"""


LANGUAGE_NAME = "Latina"


# Every setting is the default: the decimal point, as Vicipaedia
# writes it; the 24-hour clock in sentences; one and many for plurals;
# the unit letters for a duration, which read as hora and minutum;
# the Gregorian calendar, and no traditional calendar, hours, or sky.
SETTINGS = {}


# The planetary week, which Vicipaedia lists first and the Romance
# weekdays come from; every day is "dies" with its planet's genitive,
# so the abbreviations stay distinct in their first two letters.
DAY_NAMES = ["Lun.", "Mar.", "Mer.", "Iov.", "Ven.", "Sat.", "Sol."]


FULL_DAY_NAMES = ["Dies Lunae", "Dies Martis", "Dies Mercurii", "Dies Iovis", "Dies Veneris",
                  "Dies Saturni", "Dies Solis"]


# The abbreviations Latin calendars have used since Rome
MONTHS = ["Ian.", "Feb.", "Mart.", "Apr.", "Mai.", "Iun.",
          "Iul.", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]
FULL_MONTHS = ["Ianuarius", "Februarius", "Martius", "Aprilis", "Maius", "Iunius",
               "Iulius", "Augustus", "September", "October", "November", "December"]


# Vicipaedia's names (Phasis lunaris): horned, halved, and, where it
# has "in orbem insinuata", the astronomers' gibbosa.
MOON_PHASES = ["Luna nova", "Luna crescens corniculata", "Luna crescens dimidiata",
               "Luna crescens gibbosa", "Luna plena", "Luna decrescens gibbosa",
               "Luna decrescens dimidiata", "Luna decrescens corniculata"]


# Commands in the imperative, as the Latin interface of MediaWiki has
# them ("Quaere", "Muta")
HELP = {
    "hint_colors": "colores",
    "hint_mode": "modus",
    "hint_view": "muta conspectum",
    "weather_views": "praedictio / mensis / annus",
    "month_colors": "temperatura / discrepantia a media",
    "history_refresh": "renova historiam horariam",
    "hint_help": "auxilium",
    "key_wheel": "rota",
    "key_space": "spatium",
    "key_hover": "index",
    "key_click": "ictus",
    "key_drag": "tractus",
    "key_enter": "enter",
    "forecast": "percurre praedictionem",
    "now": "redi ad praesens",
    "alert": "lege monitum",
    "radar_hover": "lege monita, temperaturam, ventum",
    "browser": "aperi monitum in navigatro",
    "refresh": "renova praedictionem",
    "time30": "move tempus 30 minutis",
    "time15": "move tempus 15 minutis",
    "year": "dies / annus",
    "bar_colors": "colores virgarum",
    "sun_times": "horae ortus et occasus solis",
    "turn_moon": "verte Lunam",
    "hide_text": "cela / ostende textum",
    "calendar": "discus / calendarium",
    "months": "singulis mensibus move",
    "years": "singulis annis move",
    # The makeup view is the tide's causes
    "tide_views": "dies / mensis / annus / causae",
    "tide_views_no_year": "dies / mensis",
    "tide_times": "aqua illa hora",
    "moon_times": "phasis et ortus / occasus",
    "day": "aperi diem in disco",
    "look": "circumspice",
    "target": "ad scopum vade; iterum, ad ortum",
    "figures": "figurae / nomina constellationum",
    "cultures": "traditiones caeli",
    "play_time": "tempus currit: hora / dies / hebdomas per secundum",
    "compass": "specta N, NE, E, SE, S, SW, W, NW",
    "zenith": "suspice",
    "moon": "specta Lunam, cum supra horizontem est",
    "frames": "per imagines procede et siste",
    "play": "cursus / pausa (pausa ad praesens reducit)",
    "temperature": "stratum temperaturae",
    "wind": "stratum venti",
    "alerts": "stratum monitorum",
    "theme": "elige thema",
    "satellite": "radar / satelles",
    "help_title": "claves",
    "help_close": "esc claude",
    "help_pan": "move",
    "help_hover": "agnosce",
    "help_zoom": "amplifica",
    "help_search": "quaere",
    "help_keys": "haec tabula",
    "help_quit": "exi",
}


WEATHER = {
    "month_temperature": "Temperatura horaria",
    "month_departure": "Discrepantia a media horaria annorum {span}",
    "month_from_average": "{value} a media",
    "month_at_average": "media",
    "month_estimate": "Aestimatio recens ex exemplari",
    "month_repeat": "Hora iterata: media utriusque lectionis",
    "month_small": "Hic conspectus saltem {cols} columnas et {rows} versus postulat.",
    "month_loading": "Historia horaria oneratur…",
    "month_unavailable": "Historia horaria deest.",
    "month_partial": "Pars historiae horariae deest.",
    "month_average": "Media: eadem hora, dies septem utrimque, anni decem.",
    "month_rows": "In terminalibus humilibus bini dies singulos versus implent; index ambos legit.",
    "month_missing": "Horae quae desunt vacuae manent; horae iteratae in mediam rediguntur.",
    "month_extremes": "Columna dextra: lectiones horariae minima et maxima cuiusque versus.",
    "today": "Hodie",
    "today_short": "Hod.",
    # {day} is a day's name or a date, in the nominative, so it stands
    # in brackets rather than after a preposition
    "forecast_stale": "Haec praedictio vetustior est ({day}); recentior accipi non potuit.",
    "forecast_stale_at": ("Haec praedictio vetustior est ({day}); recentior hora {time} "
                          "accipi non potuit."),
    "forecast_fetching": "Praedictio recentior arcessitur…",
    "alerts_unavailable": "Monita inspici non potuerunt.",
    "alerts_stale": "Monita usque ad {when} inspecta; recentiora inspici non potuerunt.",
    "retry_run": "Iterum incipe ut rursus temptes.",
    "retry_key": "Preme r ut rursus temptes.",
    # A provider's or a station's name does not decline: after a colon,
    # or beside a noun that carries the case ("in statione Portland")
    "credit_forecast": "Data meteorologica: {source}",
    "credit_alerts": "Monita: {source}",
    "credit_current": "Status praesens: {source}",
    "credit_observed": "Observationes hora {time} in statione {place}, {distance} distante",
    "metric_unit_sep": "\u00a0",
    "feels": "sentitur",
    "wind": "Ventus",
    "gusts": "flatus",
    "humidity": "Humiditas",
    "chance": "probabilitas {p}",
    # {what} is the genitive of the past day's total: "pluviae"
    "chance_of": "probabilitas {what} {p}",
    "amount_between": "{amount} inter {a} et {b}",
    "amount_all_day": "{amount} per totum diem",
    "cloud": "Nubes {p}",
    "heaviest_around": "maxime circa {time}",
    "dew_pt": "Punctum roris",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    # The inch is the uncia, whose name it carries
    "precip_inch_prose": "{n}\u00a0unciae",
    "until": "usque ad {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    # "facit ut ... esse videatur", the clausula Cicero is teased for
    "feels_humid": "Humiditas facit ut calidius esse videatur",
    "feels_sun": "Sol facit ut calidius esse videatur",
    "feels_wind": "Ventus facit ut frigidius esse videatur",
    "feels_dry": "Aer siccus facit ut frigidius esse videatur",
    # The subject is the temperature, feminine, so the comparisons are
    # higher and lower, and the reference day agrees with it:
    # "hesterna", "hodierna".  {diff} is an ablative of the difference.
    "degrees": "{n}°",
    "same_temp": "fere eadem atque {ref_day}",
    "bit_warmer": "paulo altior quam {ref_day}",
    "bit_cooler": "paulo humilior quam {ref_day}",
    "warmer": "altior quam {ref_day}",
    "cooler": "humilior quam {ref_day}",
    "much_warmer": "multo altior quam {ref_day}",
    "much_cooler": "multo humilior quam {ref_day}",
    "warmer_by": "{diff} altior quam {ref_day}",
    "cooler_by": "{diff} humilior quam {ref_day}",
    "today_subj": "Temperatura maxima hodierna",
    "tomorrow_subj": "Temperatura maxima crastina",
    "yesterday": "hesterna",
    "today_ref": "hodierna",
    "will_be": "{subject} erit {comparison}",
    "will_be_then": "Temperatura maxima erit {comparison}",
    "high_up_to": "{time} temperatura ad {temp} ascendet",
    "high_only_up_to": "{time} temperatura non ultra {temp} ascendet",
    # The weather itself is impersonal and neuter: "calidius erit"
    "highs_warmer": "{day} calidius erit",
    "highs_cooler": "{day} frigidius erit",
    "highs_much_warmer": "{day} multo calidius erit",
    "highs_much_cooler": "{day} multo frigidius erit",
    "highs_then_cooler": "{change}, deinde {then} rursus frigidius",
    "highs_then_warmer": "{change}, deinde {then} rursus calidius",
    # Precipitation: the noun is the subject, and the verbs are written
    # so that any of them suits rain, snow, and thunder alike: it is
    # here now (adest), it begins, grows heavier (ingravescit), turns
    # into something else (in ... vertitur), keeps on (perseverat), and
    # stops (desinit).  The plural nouns take the "_pl" forms.
    "ending": "{desc} {time} desinet",
    "ending_pl": "{desc} {time} desinent",
    "continuing": "{desc} per totum diem perseverabit",
    "continuing_pl": "{desc} per totum diem perseverabunt",
    "ending_becoming": "{desc} nunc adest, {peak_time} in {peak_art} vertetur, {time} desinet",
    "ending_becoming_pl": ("{desc} nunc adsunt, {peak_time} in {peak_art} vertentur, "
                           "{time} desinent"),
    "continuing_becoming": ("{desc} nunc adest, {peak_time} in {peak_art} vertetur "
                            "et per totum diem perseverabit"),
    "continuing_becoming_pl": ("{desc} nunc adsunt, {peak_time} in {peak_art} vertentur "
                               "et per totum diem perseverabunt"),
    "starting": "{desc} probabiliter {time} incipiet",
    "starting_pl": "{desc} probabiliter {time} incipient",
    "starting_becoming": ("{desc} probabiliter {time} incipiet, deinde {peak_time} "
                          "in {peak_art} vertetur"),
    "starting_becoming_pl": ("{desc} probabiliter {time} incipient, deinde {peak_time} "
                             "in {peak_art} vertentur"),
    "starting_span": "{desc} probabiliter {time} erit",
    "starting_span_pl": "{desc} probabiliter {time} erunt",
    "starting_span_becoming": ("{desc} probabiliter {time} erit, deinde {peak_time} "
                               "in {peak_art} vertetur"),
    "starting_span_becoming_pl": ("{desc} probabiliter {time} erunt, deinde {peak_time} "
                                  "in {peak_art} vertentur"),
    "starting_span_heavier": "{desc} probabiliter {time} erit et {peak_time} ingravescet",
    "starting_span_heavier_pl": "{desc} probabiliter {time} erunt et {peak_time} ingravescent",
    "starting_chance": "Fortasse {desc} {time} erit",
    "starting_chance_pl": "Fortasse {desc} {time} erunt",
    "starting_chance_becoming": ("Fortasse {desc} {time} erit, deinde {peak_time} "
                                 "in {peak_art} vertetur"),
    "starting_chance_becoming_pl": ("Fortasse {desc} {time} erunt, deinde {peak_time} "
                                    "in {peak_art} vertentur"),
    "starting_sure": "{desc} {time} incipiet",
    "starting_sure_pl": "{desc} {time} incipient",
    "starting_sure_becoming": "{desc} {time} incipiet, deinde {peak_time} in {peak_art} vertetur",
    "starting_sure_becoming_pl": ("{desc} {time} incipient, deinde {peak_time} "
                                  "in {peak_art} vertentur"),
    "continuing_night": "{desc} per totam noctem perseverabit",
    "continuing_night_pl": "{desc} per totam noctem perseverabunt",
    "continuing_night_becoming": ("{desc} nunc adest, {peak_time} in {peak_art} vertetur "
                                  "et per totam noctem perseverabit"),
    "continuing_night_becoming_pl": ("{desc} nunc adsunt, {peak_time} in {peak_art} vertentur "
                                     "et per totam noctem perseverabunt"),
    "ending_heavier": "{desc} nunc adest, {peak_time} ingravescet, {time} desinet",
    "ending_heavier_pl": "{desc} nunc adsunt, {peak_time} ingravescent, {time} desinent",
    "continuing_heavier": ("{desc} nunc adest, {peak_time} ingravescet "
                           "et per totum diem perseverabit"),
    "continuing_heavier_pl": ("{desc} nunc adsunt, {peak_time} ingravescent "
                              "et per totum diem perseverabunt"),
    "continuing_night_heavier": ("{desc} nunc adest, {peak_time} ingravescet "
                                 "et per totam noctem perseverabit"),
    "continuing_night_heavier_pl": ("{desc} nunc adsunt, {peak_time} ingravescent "
                                    "et per totam noctem perseverabunt"),
    "starting_heavier": "{desc} probabiliter {time} incipiet et {peak_time} ingravescet",
    "starting_heavier_pl": "{desc} probabiliter {time} incipient et {peak_time} ingravescent",
    "starting_chance_heavier": "Fortasse {desc} {time} erit et {peak_time} ingravescet",
    "starting_chance_heavier_pl": "Fortasse {desc} {time} erunt et {peak_time} ingravescent",
    "starting_sure_heavier": "{desc} {time} incipiet et {peak_time} ingravescet",
    "starting_sure_heavier_pl": "{desc} {time} incipient et {peak_time} ingravescent",
    "more_later": "{desc} {time} redibit",
    "more_later_pl": "{desc} {time} redibunt",
    # The future perfect says "by": by then so much will have fallen
    "snow_total": "{time} fere {amt} nivis ceciderint",
    "fog_ending": "Nebula {time} discutietur",
    "fog_continuing": "Nebula per totum diem manebit",
    "fog_continuing_night": "Nebula per totam noctem manebit",
    "fog_starting": "Nebula {time} orietur",
    "fog_starting_ending": "Nebula {time} orietur, {end} discutietur",
    # The times are adverbs or ablatives of time, which stand anywhere
    "shortly": "mox",
    "in_about_an_hour": "post horam fere",
    "in_a_couple_hours": "post duas fere horas",
    "around": "circa {time}",
    "around_noon": "circa meridiem",
    "same_time": "tum",
    "same_part_later": "postea",
    "overnight": "noctu",
    "early_tomorrow_morning": "cras primo mane",
    "tomorrow_morning": "cras mane",
    "tomorrow_afternoon": "cras post meridiem",
    "tomorrow_evening": "cras vesperi",
    # ON_DAY gives every day; this is the fallback
    "on_day": "die {day}",
    "then_early_morning": "primo mane",
    "then_morning": "mane",
    "then_later_morning": "propius meridiem",
    "then_afternoon": "post meridiem",
    # The day on the decline
    "then_later_afternoon": "die inclinato",
    "then_evening": "vesperi",
    "then_later_evening": "prima nocte",
    "this_morning": "hodie mane",
    "this_afternoon": "hodie post meridiem",
    "this_evening": "hodie vesperi",
    "tonight": "hac nocte",
    # Virgil's Jupiter, "vultu, quo caelum tempestatesque serenat"
    "sky_clearing": "Caelum {time} serenabitur",
    "sky_clouding": "Caelum {time} nubibus obducetur",
    # ON_FULL_DAY gives every day; this is the fallback
    "on_full_day": "{day}",
    "rain_next_chance": "Fortasse {desc} {time} erit",
    "rain_next_chance_pl": "Fortasse {desc} {time} erunt",
    "rain_next_likely": "{desc} probabiliter {time} erit",
    "rain_next_likely_pl": "{desc} probabiliter {time} erunt",
    "rain_next": "{desc} {time} erit",
    "rain_next_pl": "{desc} {time} erunt",
    "on_two_days": "{first} et {second}",
    "from_day_to_day": "a {first} ad {last}",
    "rain_run_heaviest": "{sentence}, maxime {day}",
    "tomorrow_and_day": "cras et {second}",
    "from_tomorrow_to_day": "a crastino die ad {last}",
    "on_tomorrow": "cras",
    # The clause after a run names its noun alone, the verb understood
    "rain_run_with": "{sentence}, {day} etiam {with}",
    "rain_run_then": "{sentence}, deinde {with} {day}",
    "rain_run_heaviest_with": "{sentence}, maxime {day}, quo die etiam {with}",
    "gusts_to": "Flatus {time} ad {speed} pervenient",
    "with_gusts": "{sentence}, flatibus usque ad {speed}",
    "freeze_tonight": "{time} gelu erit, temperatura usque ad {temp} descendet",
    "feels_ahead_hot": "{time} sentietur calor {temp}",
    "feels_ahead_hot_humid": "Propter humiditatem {time} sentietur calor {temp}",
    "feels_ahead_hot_sun": "Propter solem {time} sentietur calor {temp}",
    "feels_ahead_cold": "{time} sentietur frigus {temp}",
    "feels_ahead_cold_wind": "Propter ventum {time} sentietur frigus {temp}",
    # Past precip: the kind in the genitive, after its amount
    "past_precip": "Proximis 24 horis ceciderunt {amt} {ptype}",
    "snow": "nivis",
    "rain": "pluviae",
    # The freezing codes, which English calls mixed
    "mixed_precip": "pluviae gelidae",
    "Snow": "Nix",
    "Rain": "Pluvia",
    "Mix": "Pluvia gelida",
    "q_to_close": "q: claude",
    "o_to_open": "o: aperi in navigatro",
    # A book was a volumen, rolled
    "scroll": "volve",
    "space_to_now": "spatium: redi ad praesens",
    "hist_near_avg": "prope mediam",
    "hist_above_avg": "{diff} supra mediam",
    "hist_below_avg": "{diff} infra mediam",
    "avg": "media",
    "of_water": "{amt} aquae",
}


CONDITIONS = {
    0: "Serenum", 1: "Plerumque serenum", 2: "Partim nubilum", 3: "Caelum obductum",
    45: "Nebula", 48: "Nebula pruinosa",
    51: "Pluvia tenuissima", 53: "Pluvia tenuis", 55: "Pluvia tenuis densa",
    56: "Pluvia tenuis gelida", 57: "Pluvia tenuis gelida",
    61: "Pluvia levis", 63: "Pluvia", 65: "Pluvia vehemens",
    66: "Pluvia gelida", 67: "Pluvia gelida",
    71: "Nix levis", 73: "Nix", 75: "Nix multa", 77: "Grana nivis",
    80: "Imbres leves", 81: "Imbres", 82: "Imbres vehementes",
    85: "Imbres nivales", 86: "Imbres nivales densi",
    95: "Tonitrua", 96: "Tonitrua", 99: "Tonitrua",
    "mostly_cloudy": "Plerumque nubilum",
}


# Drizzle is Virgil's "tenues pluviae" (Georgics 1.92); showers are
# imbres; thunder is tonitrua, as Cicero and Pliny count it.
PRECIP = {
    51: "pluvia tenuissima", 53: "pluvia tenuis", 55: "pluvia tenuis densa",
    56: "pluvia tenuis gelida", 57: "pluvia tenuis gelida",
    61: "pluvia levis", 63: "pluvia", 65: "pluvia vehemens",
    66: "pluvia gelida", 67: "pluvia gelida",
    71: "nix levis", 73: "nix", 75: "nix multa", 77: "grana nivis",
    80: "imbres leves", 81: "imbres", 82: "imbres vehementes",
    85: "imbres nivales", 86: "imbres nivales densi",
    95: "tonitrua", 96: "tonitrua", 99: "tonitrua",
}


# The plural nouns, whose verbs are plural
PRECIP_CLASSES = {"_pl": {77, 80, 81, 82, 85, 86, 95, 96, 99}}


# The accusative, after "in" of a turn: "in imbres vertetur"
PRECIP_PARTITIVES = {
    51: "pluviam tenuissimam", 53: "pluviam tenuem", 55: "pluviam tenuem densam",
    56: "pluviam tenuem gelidam", 57: "pluviam tenuem gelidam",
    61: "pluviam levem", 63: "pluviam", 65: "pluviam vehementem",
    66: "pluviam gelidam", 67: "pluviam gelidam",
    71: "nivem levem", 73: "nivem", 75: "nivem multam", 77: "grana nivis",
    80: "imbres leves", 81: "imbres", 82: "imbres vehementes",
    85: "imbres nivales", 86: "imbres nivales densos",
    95: "tonitrua", 96: "tonitrua", 99: "tonitrua",
}


# A day in a sentence is an ablative of time: "die Veneris"
ON_DAY = {0: "die Lunae", 1: "die Martis", 2: "die Mercurii", 3: "die Iovis",
          4: "die Veneris", 5: "die Saturni", 6: "die Solis"}


ON_FULL_DAY = {0: "die Lunae", 1: "die Martis", 2: "die Mercurii", 3: "die Iovis",
               4: "die Veneris", 5: "die Saturni", 6: "die Solis"}


# Two days are each an ablative of time, "die Iovis et die Veneris"; a
# span runs "a die Saturni", ablative, "ad diem Lunae", accusative.
DAY_SPANS = {
    "and_first": {0: "die Lunae", 1: "die Martis", 2: "die Mercurii", 3: "die Iovis",
                  4: "die Veneris", 5: "die Saturni", 6: "die Solis"},
    "and_second": {0: "die Lunae", 1: "die Martis", 2: "die Mercurii", 3: "die Iovis",
                   4: "die Veneris", 5: "die Saturni", 6: "die Solis"},
    "from": {0: "die Lunae", 1: "die Martis", 2: "die Mercurii", 3: "die Iovis",
             4: "die Veneris", 5: "die Saturni", 6: "die Solis"},
    "to": {0: "diem Lunae", 1: "diem Martis", 2: "diem Mercurii", 3: "diem Iovis",
           4: "diem Veneris", 5: "diem Saturni", 6: "diem Solis"},
}


# The place's name is the subject, or stands before a colon
LOCATIONS = {
    "locations": "Loca",
    "add": "Adde locum",
    "clear": "Dele loca recentia",
    "loading": "{name} oneratur…",
    "failed": "{name}: tempestas onerari non potuit. Rursus conare, quaeso.",
    "save": "Serva {name} ut locum praefinitum",
    "saved": "{name} nunc locus praefinitus est omnium conspectuum.",
    "save_failed": "Locus praefinitus servari non potuit. Rursus conare, quaeso.",
}


# The compass letters are the international ones, as Vicipaedia's
# coordinates have them: Latin has no settled abbreviation for the
# eight points, and its names for them are the winds.
RADAR = {
    "loading": "oneratur…",
    "hint": ("spatium age/siste · rota/←→ gradus · +/- amplifica · trahe / wasd · c temp · "
             "W ventus · t thema · S satelles · q exi"),
    "theme": "thema",
    "now": "nunc",
    "near": "{name}: {dist} {unit} ad {dir}",
    "compass": "N NE E SE S SW W NW",
    "forecast": "praedictio",
    "echo_pct": "{pct}% echo",
    "cloud_pct": "{pct}% nubes",
    "radar_unavailable": "radar deest ({err})",
    "no_frames": "nullae imagines radar",
}


# Map tiles are tesserae, the tiles of a mosaic
MAPS = {
    "hint": "wasd · v conspectus · / quaere · ? auxilium",
    "hint_route": "D iter · n dele",
    "unavailable": "tesserae terrae desunt ({err})",
    "streets_unavailable": "tesserae viarum desunt ({err})",
    "offline": "nullae tesserae",
    "mode_terrain": "terra",
    "mode_street": "viae",
    "sun_over": "sol supra {place}",
    "search_prompt": "quaere loca",
    "search_dest_prompt": "quaere finem itineris",
    "search_origin_prompt": "quaere initium itineris",
    "search_hint": "↑↓ elige · enter i · esc claude",
    "search_none": "nihil inventum",
    "search_error": "inquisitio deest",
    "dir_wait": "iter computatur…",
    "dir_none": "nullum iter",
    "dir_unavailable": "itinera desunt",
    "profile_car": "autocineto",
    "profile_bike": "birota",
    "profile_foot": "pedibus",
    "dir_from": "unde",
    "dir_to": "quo",
    "dir_mode": "modus",
    "steps_hint": "↑↓ gradus · esc claude",
    "help_zoom_pointer": "amplifica ad indicem",
    "help_reset": "redi ad initium",
    "help_view": "viae · terra",
    "help_labels": "nomina et lineae",
    "help_sky": "lux diei · nubes",
    "sky_daylight": "lux diei",
    "sky_clouds": "nubes",
    "help_spin": "verte globum",
    "help_directions": "iter",
    "help_origin": "pone initium",
    "help_profile": "modus itineris",
    "poi_airport": "aeroportus",
    "poi_peak": "cacumen",
    "poi_station": "statio",
    "poi_hospital": "valetudinarium",
    "poi_civic": "aedificium publicum · schola",
    "poi_lodging": "deversorium",
    "poi_notable": "museum · res visenda",
    "poi_worship": "aedes sacra",
    "poi_ferry": "traiectus · portus",
    "poi_other": "locus",
    "poi_capital": "caput",
    "hov_motorway": "via autocinetica",
    "hov_ramp": "accessus",
    "hov_trunk": "via regia",
    "hov_primary": "via primaria",
    "hov_secondary": "via secundaria",
    "hov_minor": "via",
    "hov_service": "via ministerii",
    "hov_path": "semita",
    "hov_rail": "ferrivia",
    "hov_transit": "linea vecturae publicae",
    "hov_ferry": "traiectus",
    "hov_river": "flumen",
    "hov_stream": "rivus",
    "hov_runway": "cursus aeroplanorum",
    "hov_taxiway": "via ad cursum",
    "hov_border": "confinium",
    "hov_coast": "ora maritima",
    "hov_water": "aqua",
    "hov_park": "hortus publicus",
    "hov_building": "aedificium",
    "hov_urban": "loca aedificata",
}


# The tide is aestus maris, Pliny's and Newton's
TIDES = {
    "space_to_now": "spatium: redi ad praesens",
    "waves": "Undae",
    "swell": "Fluctus",
    "tide_model": "Exemplar aestuum Open-Meteo",
    "no_tides": "{name}: aestus non praedicuntur.",
    "load_failed": "{name}: aestus onerari non potuerunt. Rursus conare, quaeso.",
    "high": "Aestus summus",
    "low": "Aestus imus",
    "no_data": "Data aestuum nulla",
    "flood_stage": "limes inundationis",
    "highest_on": "altitudo maxima {h}, {date}",
    "predicted": "praedictio",
    "measured": "mensura",
    "modeled": "exemplar",
    # Virgil's question of the tides, "qua vi maria alta tumescant"
    # (Georgics 2.479), asked of this one sea
    "makeup_headline": "Qua vi mare hic tumescat",
    "makeup_twice": "Bis in die",
    "makeup_once": "Semel in die",
    "makeup_moon": "Luna",
    "makeup_sun": "Sol",
    "makeup_distance": "Distantia Lunae",
    "makeup_moon_tilt": "Declinatio Lunae",
    "makeup_sun_tilt": "Declinatio Solis",
    "makeup_key_size": "Quaeque altitudo dimidium est intervalli ab imo ad summum ex ea causa.",
    "makeup_key_gain": "× eam confert cum parte eiusdem causae in oceano ideali.",
    "makeup_key_sea": "Forma et profunditas maris mutant quanta hic fiat.",
    "makeup_key_phases": "novilunium, plenilunium",
    "makeup_mark_near": "p",
    "makeup_key_near": "Luna proxima",
    "makeup_key_far": "maxime ad septentriones, ad meridiem",
    "makeup_key_equator": "super aequatorem",
}


# Pedro Nunes's De crepusculis (1542) has crepusculum for both
# twilights, the morning's and the evening's
SUNSHINE = {
    "today": "hodie",
    "in_day": "post {n} diem",
    "in_days": "post {n} dies",
    "day_ago": "abhinc {n} diem",
    "days_ago": "abhinc {n} dies",
    "sky_night": "nox",
    "sky_astronomical": "crepusculum astronomicum",
    "sky_nautical": "crepusculum nauticum",
    "sky_civil": "crepusculum civile",
    "sky_day": "dies",
    "midnight_sun": "sol mediae noctis",
    "polar_night": "nox polaris",
    "solar_noon": "meridies verus",
    "sunrise": "ortus solis",
    "sunset": "occasus solis",
}


HOURS = {"night": "nox", "in_time": "post {dur}", "koku": "1 koku", "fast": "ieiunium",
         "midnight": "media nox", "iftar": "iftar"}


MOON = {
    "illuminated": "{pct}% illuminata",
    "age": "dies {age} ex {total}",
    # The day of the Moon, as Bede and the Martyrology number it
    "luna": "luna {n}",
    "lunar_age": "aetas Lunae {age} d",
    "up_now": "Nunc in caelo",
    "above_horizon": "{alt}° supra horizontem",
    "below_horizon": "Infra horizontem",
    "moonrise": "Ortus Lunae",
    "moonset": "Occasus Lunae",
    "in_days": "post {days} d",
    "begins_at_sunset": "incipit occasu solis",
    "in_time": "post {dur}",
    "year_day": "Dies {n} ex {total}",
    "week_of_summer": "hebdomas {n} aestatis",
    "week_of_winter": "hebdomas {n} hiemis",
    # The almanac's planting by the Moon is Pliny's and Columella's
    # before it was the almanac's: sow in the waxing Moon
    "light_of_moon": "luna crescens",
    "dark_of_moon": "luna decrescens",
    "good_for": "Tempus idoneum: {things}",
    "hold_off": "Differ: {things}",
    "light_good": "sementis frugum quae supra terram crescunt, insitio, translatio",
    "light_hold": "radices esculentae",
    "dark_good": "radices esculentae, putatio, runcatio",
    "dark_hold": "sementis frugum quae supra terram crescunt",
    "solunar_major": "Solunaris maior",
    "solunar_minor": "minor",
    "spring_equinox": "Aequinoctium vernum",
    "summer_solstice": "Solstitium aestivum",
    "autumn_equinox": "Aequinoctium autumnale",
    "winter_solstice": "Solstitium hiemale",
}


SKY = {
    "sun": "Sol", "moon": "Luna",
    "mercury": "Mercurius", "venus": "Venus", "mars": "Mars",
    "jupiter": "Iuppiter", "saturn": "Saturnus", "uranus": "Uranus",
    "neptune": "Neptunus",
    "facing": "ad {dir} spectans",
    "field_of_view": "campus {deg}°",
    "overhead": "ad zenith",
    "planets_none": "nulli planetae in caelo",
    "star": "stella",
    "search_prompt": "nomen vel numerus catalogi",
    "search_none": "nihil eo nomine",
    "rises_at": "{name} hora {time} oritur, ad {dir}",
    "never_rises": "{name} hinc numquam oritur",
    "search_jump": "enter iterum: i ad illud tempus",
    "tradition": "traditio",
}


# Feminine, with traditio. The peoples' adjectives are Vicipaedia's
# (Lingua Ruthenica Alba, Maoriana, Nordica antiqua); a proper name
# without a Latin form stays as it is. The Japanese lunar stations are
# the mansiones Lunae of medieval astronomy.
SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "Ruthenica Alba",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Sinica",
    "chinese-modern": "Sinica hodierna",
    "hawaiian": "Havaiana",
    "indian": "Indica Vedica",
    "japanese": "Mansiones Lunae Iaponicae",
    "mandar": "Mandar",
    "maori": "Maoriana",
    "mongolian": "Mongolica",
    "norse": "Nordica antiqua",
    "romanian": "Dacoromanica",
    "ruelle": "Ruelle",
    "sami": "Samica",
    "siberian": "Sibirica",
    "tongan": "Tongana",
    "tukano": "Tukano",
    "snt": "Occidentalis (Sky & Telescope)",
    "rey": "Occidentalis (H.A.Rey)",
}
