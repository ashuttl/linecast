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


# Vicipaedia's Calendarium Persicum names no months, so they keep the
# transliteration English has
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


# Vicipaedia's names (Phasis lunaris): horned, halved, and, where it
# has "in orbem insinuata", the astronomers' gibbosa; crescens for its
# accrescens, as the file says it elsewhere (luna crescente).
MOON_PHASES = ["Luna nova", "Luna crescens corniculata", "Luna crescens dimidiata",
               "Luna crescens gibbosa", "Luna plena", "Luna decrescens gibbosa",
               "Luna decrescens dimidiata", "Luna decrescens corniculata"]


# Commands in the imperative ("quaere", "muta"); MediaWiki's Latin
# interface uses the infinitive instead ("Quaerere")
HELP = {
    "settings": "optiones",
    "save_settings": "Mutationes serva",
    "unsaved": "non servatum",
    "saved": "servatum",
    "settings_saved": "Servatum ut praefinitum.",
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
    "days": "singulis diebus move",
    "ends": "initium / finis",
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
    "calendars": "calendaria tradita",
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
    "month_extremes": "Columna dextra: lectiones horariae minimae et maximae cuiusque versus.",
    "today": "Hodie",
    "today_short": "Hod.",
    # {day} is a day's name or a date, in the nominative, so it stands
    # in brackets rather than after a preposition
    "forecast_stale": "Haec praedictio vetustior est ({day}); recentior accipi non potuit.",
    "forecast_stale_at": ("Haec praedictio vetustior est ({day}); recentior hora {time} "
                          "accipi non potuit."),
    "forecast_fetching": "Praedictio recentior arcessitur…",
    "loading": "Oneratur",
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
    # Over a span of hours the rain is there, it does not begin
    "starting_sure_span": "{desc} {time} erit",
    "starting_sure_span_pl": "{desc} {time} erunt",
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
    # A snowfall as a sentence gives it, {amount} below, always in the
    # nominative: the units come so ("3 unciae") and "minus uncia" has
    # the ablative of comparison.  No verb agrees with it, since it is
    # singular for an inch and plural for the rest: the sum is the
    # subject, or the amount stands alone
    "snow_about": "fere {amt}",
    "snow_about_inch": "fere uncia",
    "snow_under_inch": "minus uncia",
    "snow_by": "summa nivis {time} {amount} erit",
    "snow_first": "primo {amount} nivis",
    "snow_more_ending": "{sentence}, antea {amount} amplius",
    "snow_more_by": "{sentence}, {time} {amount} amplius",
    "snow_in_all": "{sentence}, summa {amount}",
    # The end after a start a span could not hold.  The subject is
    # still the noun the sentence opened with: it turns "in pluviam"
    "starting_ending": "{sentence}, {time} desinet",
    "starting_ending_pl": "{sentence}, {time} desinent",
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
    # Tomorrow's hours, and a span of hours in one day.  "Inter" takes
    # the accusative as "circa" does, so noon and midnight have one
    # form for every slot
    "around_tomorrow": "cras circa {time}",
    "span_hours": "inter {start} et {end}",
    "span_hours_tomorrow": "cras inter {start} et {end}",
    "noon": "meridiem",
    "midnight": "mediam noctem",
    "same_time": "tum",
    # A deadline the sentence before has named: by that time
    "same_time_by": "ad id tempus",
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
    "freeze_light": "{time} gelu erit",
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
    # A monitum whose feed gave it no name
    "alert_unnamed": "Ignotum",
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
    "place_failed": "{name} onerari non potuit. Rursus conare, quaeso.",
}


# The compass letters are the international ones, as Vicipaedia's
# coordinates have them: Latin has no settled abbreviation for the
# eight points, and its names for them are the winds.
RADAR = {
    "loading": "oneratur…",
    "hint": ("spatium age/siste · rota/←→ gradus · +/- amplifica · trahe / wasd · 1 temp · "
             "2 ventus · c thema · v satelles · q exi"),
    "theme": "thema",
    "now": "nunc",
    "near": "{name}: {dist} {unit} ad {dir}",
    "compass": "N NE E SE S SW W NW",
    "forecast": "praedictio",
    "echo_pct": "{pct}% echo",
    "cloud_pct": "{pct}% nubes",
    "water": "aqua",
    "radar_unavailable": "radar deest ({err})",
    # Computed, not observed: the word carries the warning
    "credit_model": "Praecipitatio computata: {source} (radar hic deest)",
    "no_frames": "nullae imagines radar",
}


# Map tiles are tesserae, the tiles of a mosaic
MAPS = {
    "hint": "wasd · v conspectus · / quaere · ? auxilium",
    "hint_route": "r iter · n dele",
    "credit_terrain": "Terra: {source}",
    "credit_lights": "Lumina: {source}",
    "credit_clouds": "Nubes: {source}",
    # The measured depths of the waters, the bathymetry of the sciences
    "credit_lake_depths": "Bathymetria: {source}",
    "credit_directions": "Itinera: {source}",
    "unavailable": "tesserae terrae desunt ({err})",
    "streets_unavailable": "tesserae viarum desunt ({err})",
    "offline": "nullae tesserae",
    "mode_terrain": "terra",
    "mode_street": "viae",
    # The place does not decline and may be "Boston: 23 km ad NE", so it
    # stands in brackets
    "sun_over": "sol ad zenith ({place})",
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
    "water": "Aqua",
    "tide_model": "Exemplar aestuum Open-Meteo",
    "model_point": "Exemplar aestuum",
    "station_id": "Statio {id}",
    "loading": "Oneratur",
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
         "midnight": "media nox", "iftar": "iftar",
         "candles": "candelae", "candle_lighting": "accensio candelarum"}


# The bell's strokes and the time of day, an adverb or an ablative of
# time; the animals in the genitive, as in ZODIAC
EDO_HOURS = {
    "ake_mutsu": "sex diluculo",
    "ake_mutsu_full": "sex diluculo, hora Leporis",
    "asa_itsutsu": "quinque mane",
    "asa_itsutsu_full": "quinque mane, hora Draconis",
    "asa_yotsu": "quattuor mane",
    "asa_yotsu_full": "quattuor mane, hora Serpentis",
    "hiru_kokonotsu": "novem meridie",
    "hiru_kokonotsu_full": "novem meridie, hora Equi",
    "hiru_yatsu": "octo interdiu",
    "hiru_yatsu_full": "octo interdiu, hora Capri",
    "yuu_nanatsu": "septem vesperi",
    "yuu_nanatsu_full": "septem vesperi, hora Simiae",
    "kure_mutsu": "sex crepusculo",
    "kure_mutsu_full": "sex crepusculo, hora Galli",
    "yoru_itsutsu": "quinque noctu",
    "yoru_itsutsu_full": "quinque noctu, hora Canis",
    "yoru_yotsu": "quattuor noctu",
    "yoru_yotsu_full": "quattuor noctu, hora Porci",
    "yoru_kokonotsu": "novem media nocte",
    "yoru_kokonotsu_full": "novem media nocte, hora Muris",
    "yoru_yatsu": "octo noctu",
    "yoru_yatsu_full": "octo noctu, hora Bovis",
    "akatsuki_nanatsu": "septem ante lucem",
    "akatsuki_nanatsu_full": "septem ante lucem, hora Tigris",
}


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
    "solunar_major": "Solunaria maiora",
    "solunar_minor": "minora",
    "spring_equinox": "Aequinoctium vernum",
    "summer_solstice": "Solstitium aestivum",
    "autumn_equinox": "Aequinoctium autumnale",
    "winter_solstice": "Solstitium hiemale",
    # The lunar date as a date is written, "die XV mensis VIII", with
    # the leap month the intercalary one
    "lunar_date": "die {day} mensis {month}",
    "lunar_date_leap": "die {day} mensis {month} intercalaris",
    "lunar_month_start": "m{month}",
    "thai_month": "mensis {month}",
    # An ablative absolute: "with the Moon waxing, on day 4"
    "thai_waxing": "{month} · luna crescente, die {day}",
    "thai_waning": "{month} · luna decrescente, die {day}",
    # ZODIAC holds the genitives: "Annus Equi"
    "animal_year": "Annus {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra hodie",
    # Vicipaedia's Hijri months decline (Ramadanus), so the month leads
    # in the nominative, as at the head of a table, and the day follows:
    # "Ramadanus 23, 1447 AH".  AH is anno Hegirae, as Vicipaedia has it.
    "hijri_date": "{month} {day}, {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nauruz {year}",
    # The Hebrew months do not decline, so they stand where a date's
    # genitive would: "19 Casleu 5787"
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Rosh Chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "Sinicum",
    "japanese": "Iaponicum",
    "korean": "Coreanum",
    "vietnamese": "Vietnamense",
    "thai": "Thailandicum",
    "hawaiian": "Havaianum",
    "samoan": "Samoanum",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islamicum",
    "hebrew": "Hebraicum",
    "icelandic": "Islandicum",
    "almanac": "Old Farmer's Almanac",
    "none": "nullum",
}


# No Latin list of the solar terms was found.  These are linecast's own
# glosses of the Chinese, with no published Latin source; the equinoxes
# and solstices are in the words the MOON table uses.
SOLAR_TERMS = {
    "spring_equinox": "Aequinoctium vernum",
    "clear_and_bright": "Lux pura",
    "grain_rain": "Pluvia frugum",
    "start_of_summer": "Initium aestatis",
    "grain_buds": "Plenitudo minor",
    "grain_in_ear": "Frumenta aristata",
    "summer_solstice": "Solstitium aestivum",
    "minor_heat": "Calor minor",
    "major_heat": "Calor maior",
    "start_of_autumn": "Initium autumni",
    "end_of_heat": "Finis caloris",
    "white_dew": "Ros albus",
    "autumn_equinox": "Aequinoctium autumnale",
    "cold_dew": "Ros frigidus",
    "frosts_descent": "Descensus pruinae",
    "start_of_winter": "Initium hiemis",
    "minor_snow": "Nix minor",
    "major_snow": "Nix maior",
    "winter_solstice": "Solstitium hiemale",
    "minor_cold": "Frigus minus",
    "major_cold": "Frigus maius",
    "start_of_spring": "Initium veris",
    "rain_water": "Aqua pluvialis",
    "awakening_of_insects": "Excitatio insectorum",
}


# Vicipaedia's names where it has them: Festum anni novi Sinici and
# Festum laternarum (in that article), Annus novus Coreanus and
# Chuseocum sive Festivalia Medii Autumni (Res publica Coreana).
# Elsewhere the name at home, transliterated as Vicipaedia would.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Festum anni novi Sinici",
    "lantern_festival": "Festum laternarum",
    "dragon_boat": "Duanwu",
    "qixi": "Qixi",
    "mid_autumn": "Festivalia Medii Autumni",
    "double_ninth": "Chongyang",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Annus novus Coreanus",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseocum",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Giỗ Tổ Hùng Vương",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Festivalia Medii Autumni",
    "kitchen_gods": "Ông Táo về trời",
}


THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Visakha Bucha",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loy Krathong",
    "songkran": "Songkran",
}


# The counsel itself stays in the Council's English words
PACIFIC_COUNSEL = {
    "source": "Fons: {site}",
}


# Only in animal_year, so each is the genitive.  The rat is mus, as
# 鼠 is either.
ZODIAC = {
    "rat": "Muris",
    "ox": "Bovis",
    "tiger": "Tigris",
    "rabbit": "Leporis",
    "dragon": "Draconis",
    "snake": "Serpentis",
    "horse": "Equi",
    "goat": "Capri",
    "monkey": "Simiae",
    "rooster": "Galli",
    "dog": "Canis",
    "pig": "Porci",
}


# Vicipaedia's Calendarium Islamicum, whose names are the older Latin
# ones (Ramadanus, Dulhigia)
HIJRI_MONTHS = {
    "muharram": "Muhairamus",
    "safar": "Sapharus",
    "rabi_al_awwal": "Rabia prior",
    "rabi_al_thani": "Rabia posterior",
    "jumada_al_ula": "Giumada prior",
    "jumada_al_thani": "Giumada posterior",
    "rajab": "Ragiebus",
    "shaban": "Siabanus",
    "ramadan": "Ramadanus",
    "shawwal": "Sievalus",
    "dhu_al_qadah": "Dulchada",
    "dhu_al_hijjah": "Dulhigia",
}


# Maulid and Festum Sacrificii are Vicipaedia's titles, and Id al-Fitr
# the title it links to; the rest are transliterated, or said in plain
# Latin as English says them
HIJRI_OBSERVANCES = {
    "new_year": "Annus novus Islamicus",
    "ashura": "Ashura",
    "mawlid": "Maulid",
    "ramadan": "Initium Ramadani",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Id al-Fitr",
    "arafah": "Dies Arafat",
    "eid_adha": "Festum Sacrificii",
}


# Nauruz is Vicipaedia's
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nauruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Nox Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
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
    "magnitude": "mag. {mag}",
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


# Vicipaedia's Calendarium Hebraicum, whose names are the Latin Bible's
# spellings of the Hebrew months (Casleu, Tebeth, Sabat)
HEBREW_MONTHS = {
    "nisan": "Nisan",
    "iyar": "Iar",
    "sivan": "Sivan",
    "tammuz": "Thammuz",
    "av": "Ab",
    "elul": "Elul",
    "tishrei": "Tisri",
    "cheshvan": "Hesuan",
    "kislev": "Casleu",
    "tevet": "Tebeth",
    "shevat": "Sabat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# The festivals' Hebrew names, as Vicipaedia transliterates them in its
# Feriae Iudaicae (but Pesach with one s, where it has Pessach), not
# the Latin Bible's names for them (Pascha, Scenopegia, Encaenia)
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh ha-Shana",
    "yom_kippur": "Iom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shmini Azeret",
    "simchat_torah": "Simchat Tora",
    "shemini_atzeret_simchat_torah": "Shmini Azeret / Simchat Tora",
    "hanukkah": "Chanukka",
    "tu_bishvat": "Tu biShevat",
    "purim": "Purim",
    "pesach": "Pesach",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha beAv",
}


# The command line.  What the reader does is in the imperative, as in
# HELP ("hoc auxilium ostende et exi"); what a command does is said of
# it in the third person.  The words are those of MediaWiki's Latin
# messages and of Vicipaedia where they have one: iussum for a command
# (Vicipaedia's "interpretatio iussorum"), optio, praeferentiae for
# settings, fasciculus for a file
# (MediaWiki's File namespace), nexus for a link, auxilium, error,
# praefinitus for a default (as in LOCATIONS).  The rest are coined and
# listed in the sweep's report: promptuarium for the cache, a store
# from which things come out ready to hand; testa for the shell;
# directorium; exitus for output.
CLI = {
    "or_two": "{first} vel {last}",
    "or_more": "{rest} vel {last}",

    "usage_description": ("linecast {version} — tempestas, lux solis, Luna, caelum, aestus maris, "
                          "radar, tabulae geographicae in terminali"),
    "section_commands": "iussa",
    "section_settings": "praeferentiae (iussum solum ostendit, valore addito servat)",
    "section_housekeeping": "administratio",
    "usage_epilog": ("Ad unum cursum optio vicem praeferentiae gerit: --location \"Québec\" vel "
                     "41.88,-87.63, --lang fr, --imperial, --24h. Quodvis iussum cum --help "
                     "optiones suas ostendit."),
    "moon_tonight": "{icon} {name}, {percent} illuminata",
    "blurb_weather": "Tempestas praesens, temperatura per diem, praedictio, monita",
    "blurb_sunshine": "Arcus solis per caelum, ab aurora ad crepusculum, vel per totum annum",
    "blurb_moon": "Luna qualis hac nocte videtur, ortus eius et occasus, calendarium mensis",
    "blurb_sky": "Stellae, planetae, Via Lactea supra te, ut oculis apparent",
    "blurb_tides": "Aestus maris ex statione proxima, vel ex exemplari universali ubi nulla est",
    "blurb_radar": "Radar tempestatis in tabula, hora praeterita et ventura",
    "blurb_maps": "Tabulae viarum, terrae forma umbris expressa, itinera",
    "blurb_link": "Iussa brevia weather, moon, … iuxta linecast facit",
    "blurb_doctor": "Ubi fasciculi sint, quid terminale sustineat, qui fontes respondeant",
    "blurb_completion": "Scriptum complendi pro bash, zsh, fish vel nushell",
    "blurb_location": "Locus fixus pro eo quem inscriptio IP indicat",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: unitas celeritatis venti, quaecumque sunt ceterae unitates",
    "blurb_clock": "horologium 12 vel 24 horarum",
    "blurb_week": "{choices}: quo die hebdomas incipiat in calendario mensis Lunae",
    "blurb_dewpoint": "{choices}: punctum roris linea pallida post curvam horariam temperaturae",
    "blurb_dates": "{choices}, ad dies scribendos (solar-hijri in lingua Persica praefinitum est)",
    "blurb_digits": ("latin (0-9) vel native, ad numeros scribendos (native, ۰-۹, in lingua "
                     "Persica praefinitum est)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: calendarium traditum quod Luna sequitur",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong et septendecim aliae, vel none: "
                      "cuius traditionis constellationes caelum pingat"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili vel none: quibus "
                    "horis sunshine diem dividat"),

    "argparse_usage": "usus: ",
    "argparse_options": "optiones",
    "argparse_positionals": "argumenta positionalia",
    "argparse_error": "{prog}: error: {message}",

    "help_flag": "hoc auxilium ostende et exi",
    "version_flag": "versionem programmatis ostende et exi",
    "debug_flag": "nuntia diagnostica in stderr ostende",

    "view_epilog": "In conspectu vivo preme ? ut claves videas; Esc auxilium claudit.",
    "group_units_clock_language": "unitates, horologium, lingua",
    "group_units_language": "unitates et lingua",
    "group_clock_language": "horologium et lingua",
    "group_language": "lingua",
    "group_icons_colors": "icones et colores",
    "group_output": "exitus",
    "group_other": "alia",

    "location_help": "locus ut 'lat,lng' vel nomen loci",
    "celsius_help": "gradus Celsii, quaecumque sunt ceterae unitates",
    "fahrenheit_help": "gradus Fahrenheit, quaecumque sunt ceterae unitates",
    "kn_knots": "kn (nodi)",
    "wind_units_help": ("{choices}\nCeleritas venti hac unitate, quaecumque sunt ceterae "
                        "unitates. Praefinitum: mph cum unitatibus imperialibus; cum metricis, m/s "
                        "in linguis quarum praedictiones ea utuntur, ceteroqui km/h; 'linecast "
                        "wind' unam servat"),
    "clock_24_help": "horologium 24 horarum",
    "clock_12_help": "horologium 12 horarum",
    "lang_help": ("{codes}; vel varietas regionalis: {variants}\nLingua qua linecast loquitur. "
                  "Praefinitum: lingua terminalis; 'linecast language' unam servat"),
    "icons_help": ("signa Nerd Font, emoji communia vel Unicode simplex. Praefinitum: quod "
                   "terminale ostendere potest; 'linecast icons' unum genus servat"),
    "classic_colors_help": "colores fixi, non ad colores terminalis accommodati",
    "print_help": "semel imprime, non conspectum vivum",
    "width_help": ("latitudo in cellulis vel in centesimis terminalis, e.g. 80 vel 50% "
                   "(implicat --print)"),
    "height_help": ("altitudo in cellulis vel in centesimis terminalis, e.g. 24 vel 50% "
                    "(implicat --print)"),
    "oneline_help": "versus unus, pro taenia status vel invitatione ad iussa",
    "prose_help": "praedictionem verbis expressam imprime; post --oneline sequitur, si coniunguntur",
    "json_help": "exitus JSON machinis legendus (implicat --print)",
    "search_help": "locum quaere et exi",

    "zoom_invalid": "exspectabantur gradus supra 0, datum est {value}",
    "dimension_invalid": "exspectabatur numerus cellularum positivus vel centesimae (0 < % <= 100)",
    "wind_units_invalid": "exspectabatur {choices}, datum est {value}",
    "flags_together": "{first} cum {second} coniungi non potest",
    "size_flags_together": ("--width et --height magnitudinem conspectus definiunt; cum {flags} "
                            "adhiberi non possunt"),
    "view_flag_refused_today": ("{flag} exitum {mode} non habet ({flag} conspectus est; {mode} "
                                "diem hodiernum describit)"),
    "view_flag_refused_now": ("{flag} exitum {mode} non habet ({flag} conspectus est; {mode} "
                              "momentum praesens describit)"),

    "weather_metric_help": "unitates metricae: gradus Celsii, km/h (m/s in linguis quae eo utuntur), mm",
    "weather_imperial_help": "unitates imperiales: gradus Fahrenheit, mph, unciae",
    "weather_temp_range_help": ("scala graphidis temperaturae: annus hic solitus (climate), haec "
                                "praedictio sola (forecast), vel a -40 ad 50°C (world). "
                                "Praefinitum: auto, id est climate, ubi fenestra satis alta est"),
    "weather_no_shading_help": "sine umbris diei et noctis post graphidem horariam",
    "weather_dewpoint_help": "punctum roris linea pallida post curvam horariam temperaturae",
    "weather_year_help": ("aperi in conspectu anni: maximae, minimae, praecipitationes cum decem "
                          "annis praeteritis comparatae (v inter praedictionem, mensem, annum vertit)"),
    "weather_month_help": ("aperi in temperaturis horariis huius mensis (sagittae menses "
                           "percurrunt; m inter temperaturam et discrepantiam vertit)"),
    "weather_month_departure_help": ("aperi in discrepantiis huius mensis a media horaria decem "
                                     "annorum"),

    "tides_metric_help": "altitudines in metris",
    "tides_imperial_help": "altitudines in pedibus",
    "tides_location_help": ("stationem quaere proximam ad 'lat,lng' vel nomen loci, non ad locum "
                            "tuum"),
    "tides_station_help": "numerus vel nomen stationis (quilibet fons)",
    "tides_search_help": "stationem quaere et exi; sine quaesito, idem ac --nearby",
    "tides_nearby_help": "stationes aestuum proximas enumera et exi",
    "tides_month_help": ("aperi in conspectu mensis: versus pro aestibus cuiusque diei (v "
                         "conspectus vertit)"),
    "tides_year_help": ("aperi in conspectu anni: amplitudines cotidianae praedictae et extrema "
                        "observata, ubi praesto sunt; fontem postulat qui per totum annum praedicit"),
    "tides_makeup_help": ("aperi in causis aestus: quid eum per mensem, annum, longumque Lunae "
                          "cyclum moveat; fontem postulat qui per totum annum praedicit"),

    "sunshine_no_text_help": "textum adiunctum cela, loco et horologio servatis (t vertit)",
    "sunshine_year_help": ("aperi in conspectu anni: quisque dies anni ut columna caeli diurni et "
                           "nocturni (v inter conspectus vertit)"),
    "sunshine_dst_help": ("in conspectu anni mutationes horarum ut gradus ostende, quemque diem in "
                          "sua differentia UTC (praefinitum: hodierna differentia per totum annum)"),
    "sunshine_hours_help": ("{choices}\nDiem horis alicuius traditionis dividit. Tempora precum "
                            "secundum certam conventionem vel scholam, ut islamic-mwl, in "
                            "'linecast hours --help' enumerantur. Praefinitum: horae linguae tuae, "
                            "si quas habet; 'linecast hours' unas servat"),

    "moon_no_text_help": "textum conspectus disci cela (t vertit; calendarium manet)",
    "moon_month_help": ("aperi in conspectu mensis: calendarium phasium mensis (v inter "
                        "conspectus vertit)"),
    "moon_calendar_help": ("{choices}\nCalendarium traditum eiusque festa addit, vel Old Farmer's "
                           "Almanac. Praefinitum: calendarium linguae tuae, si quod habet; "
                           "'linecast calendar' unum servat"),
    "moon_week_start_help": ("dies quo hebdomas in conspectu mensis incipit. Praefinitum: quem "
                             "calendaria regionis tuae adhibent; 'linecast week' unum servat"),

    "sky_facing_help": ("quo spectes: punctum cardinale (N, NE, E, …) vel azimuth in gradibus "
                        "(praefinitum: Luna, si supra horizontem est, aliter planeta clarus, "
                        "aliter meridies)"),
    "sky_at_help": ("aperi ad rem caelestem nomine vel numero catalogi designatam (Vega, Iuppiter, "
                    "Orion, M31), ita amplificatam ut tota appareat"),
    "sky_fov_help": ("quot gradus caeli fenestra in latitudinem complectatur, a 6 ad 236 "
                     "(praefinitum 110; + et - in conspectu vivo amplificant)"),
    "sky_culture_help": ("{choices}\nConstellationes et nomina stellarum alterius traditionis pro "
                         "eis IAU pingit; c eas in conspectu vivo percurrit. Praefinitum: caelum "
                         "linguae tuae, si quod habet; 'linecast culture' unam servat"),

    "radar_metric_help": ("unitates metricae: gradus Celsii, km/h (m/s in linguis quae eo "
                          "utuntur), chiliometra"),
    "radar_imperial_help": "unitates imperiales: gradus Fahrenheit, mph, miliaria",
    "radar_zoom_help": "gradus latitudinis a summo ad imum ostensi (praefinitum 6)",
    "radar_theme_help": ("{choices}\nScala colorum qua pluvia et nix pinguntur; t unam in "
                         "conspectu vivo eligit. Praefinitum: terminal, scala ex coloribus ipsius "
                         "terminalis facta"),
    "radar_layer_help": ("{choices}\nQuid tabula ostendat: pluviam et nivem ex radar, vel "
                         "imaginem nubium horariam ex satellite; S inter eas in conspectu vivo "
                         "vertit. Praefinitum: radar"),
    "radar_layers_help": ("{choices}\nAdduntur: temperatura ut color et ventus ut sagittae; 1 et "
                          "2 ea in conspectu vivo vertunt. Praefinitum: neutrum"),
    "radar_source_help": ("librewxr, rainviewer vel iem (NEXRAD, in Civitatibus Foederatis "
                          "tantum): unus fons imaginum, pro eo qui loco electus est, ut conferas "
                          "quid quisque ostendat"),

    "maps_metric_help": "unitates metricae: chiliometra et metra",
    "maps_imperial_help": "unitates imperiales: miliaria et pedes",
    "maps_no_text_help": "caput et calcem cela (t vertit; f nomina regit)",
    "maps_zoom_help": ("gradus latitudinis a summo ad imum ostensi (praefinitum 0.05 in conspectu "
                       "viarum, 4 in terra)"),
    "maps_view_help": ("tabula viarum (street), forma terrae (terrain), vel now: globus terrae cum "
                       "luce diei et nubibus, lente se vertens, textu et nominibus celatis (t, f, "
                       "spatium vertunt). Praefinitum: street"),
    "maps_to_help": "iter ad locum vel 'lat,lng' ab initio itineris",
    "maps_from_help": "iter a loco vel 'lat,lng' (praefinitum: locus tuus)",
    "maps_profile_help": "{choices}: quo modo iter fiat (praefinitum car)",

    "completion_description": ("Scriptum complendi pro testa imprime, quod omnia iussa, optiones, "
                               "nomina brevia complectitur"),
    "completion_epilog": ("Bash et zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: scriptum in "
                          "~/.config/nushell/completions serva et ex config.nu per `use` adhibe; "
                          "nomina brevia complectitur quae `linecast link` ad id tempus fecit."),
    "completion_shell_help": "bash, zsh, fish vel nu (nushell)",
    "completion_unknown_shell": "linecast completion: testa ignota '{shell}'",
    "completion_shells": "Exspectabatur una ex his: {shells}",

    "link_description": "Iussa brevia ut nexus ad linecast fac (vel remove)",
    "link_dir_help": "quo nexus ponantur (praefinitum: iuxta linecast)",
    "link_remove_help": "nexus ab hoc iusso factos remove",
    "link_in": "in {directory}:",
    "link_linked": "{name}: nexus ad linecast",
    "link_copied": "{name}: exemplar linecast",
    "link_kept": "iam nexa: {names}",
    "link_refused": ("{name}: aliud hic institutum est, intactum relictum (pro eo adhibe alias "
                     "{name}='linecast {name}')"),
    "link_not_on_path": "{directory} in PATH tuo non est.",
    "link_removed": "remota: {names}",
    "link_none_removed": "nihil removendum",
    "link_not_ours": "{name}: non est nexus ad linecast, intactum relictum",
    "link_no_binary": ("linecast link programma linecast institutum postulat; id ut `linecast "
                       "link` voca, non per python -m."),
    "link_not_a_directory": "{directory} directorium non est.",
    "link_cannot_write": ("In {directory} scribi non potest: {reason}. --dir nexus in directorio "
                          "tuo ponit quod in PATH est, ut ~/.local/bin."),

    "unknown_command": "linecast: iussum ignotum '{command}'",
    "did_you_mean": "Fortasse '{command}' voluisti?",
    "run_help": "'linecast --help' usum ostendit.",
    "place_not_found": "Nullus locus cum \"{query}\" congruit.",
    "place_off_planet": ("\"{query}\" in orbe terrarum non est: latitudo a -90 ad 90 patet, "
                         "longitudo a -180 ad 180."),
    "search_failed": "Inquisitio defecit: {error}",
    "location_unknown": "Locus definiri non potuit.",
    "weather_unavailable": "Data meteorologica accipi non potuerunt.",
    # "vel:" padded to the width of "Usus:"
    "search_usage_flag": "Usus: {prog} --location LAT,LNG",
    "search_usage_or": " vel: linecast location set LAT,LNG",
    "search_usage": "Usus: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: modus ignotus '{profile}' — elige {choices}",
    "maps_geocoder_unreachable": "maps: nullum ministerium locorum ad {flag} quaerendum attingi potuit",
    "radar_unknown_theme": "Thema radar ignotum \"{theme}\". Themata: {themes}.",
    "radar_unknown_layers": "Stratum radar ignotum in \"{layers}\". Strata: temp, wind.",
    "radar_unknown_layer": "Stratum radar ignotum. Strata: radar, satellite.",
    "radar_unknown_source": "Fons radar ignotus. Fontes: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "non est directio: {text}",
    "sky_not_found": "nihil in caelo appellatur {name}",
    # The name after a colon, where "Venus voluisti" would want Venerem
    "sky_not_found_near": "nihil in caelo appellatur {name}; fortasse hoc voluisti: {near}?",
    "tides_no_station_matching": ("Nulla statio cum \"{query}\" congruit. Tempta `linecast tides "
                                  "--nearby` ut stationes proximas enumeres."),
    "tides_location_unknown": "Locus ad stationem aestuum quaerendam definiri non potuit.",
    # Inland is "in mediterraneis", the inland parts
    "tides_no_station": ("Nulla statio aestuum intra 100nm, et exemplar aestuum universale hunc "
                         "locum non tegit (in mediterraneis?)."),
    "tides_no_station_try": ("Tempta `linecast tides --nearby` ut stationes proximas enumeres, vel "
                             "`linecast tides --station <numerus vel nomen>`."),
    "tides_tidecheck_hint": ("Ut plures stationes habeas, pone LINECAST_TIDECHECK_KEY (gratis apud "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} praesto non est pro statione {station}: hic fons per totum "
                               "annum non praedicit; tempta --month"),
    "tides_nearest": "Stationes aestuum proximae:",
    "tides_more_stations": "... et {n} aliae",
    "tides_more_stations_one": "... et {n} alia",
    "tides_station_hint": "Ut unam aspicias, adhibe `linecast tides --station <numerus vel nomen>`.",
    "tidecheck_used": "TideCheck: postulata gratuita hodie (UTC) adhibita: {used} ex {limit}",
    "tidecheck_spent": ("TideCheck: omnia {limit} postulata gratuita hodie (UTC) adhibita sunt; "
                        "donec renoventur, sola responsa servata"),
    "tidecheck_sent": "TideCheck: {used} postulata hodie (UTC) missa",
    "tidecheck_sent_one": "TideCheck: {used} postulatum hodie (UTC) missum",

    "doctor_description": ("Ostende ubi linecast fasciculos suos servet, quid de terminali videat, "
                           "qui fontes respondeant"),
    "doctor_offline_help": "noli fontes interrogare",
    "doctor_json_help": "eadem relatio ut unum obiectum JSON, ad errores nuntiandos",

    "setting_fixed": "servatum",
    "setting_overridden": "Praeferentia servata ({saved}) a {source} vincitur.",
    "setting_run_to_fix": "Voca {commands} ut eam figas.",
    "setting_run_to_fix_one": "Voca {commands} ut unum figas.",
    "setting_run_auto_default": "Voca '{command}' ut ad praefinitum redeas.",
    "setting_run_auto_again": "Voca '{command}' ut linguam rursus sequaris.",
    "setting_run_auto_instead": "Voca '{command}' ut linguam potius sequaris.",
    "setting_help_show": "praeferentiam {name} praesentem ostende (praefinitum)",
    "setting_help_auto_language": "praeferentiam servatam dele et linguam sequere",
    "config_unsaved": "Praeferentiae in {path} servari non potuerunt: {reason}",
    "config_unreadable": "legi non potuit ({error}); eum corrige vel remove, deinde rursus tempta",
    "config_not_object": "obiectum JSON non continet; eum corrige vel remove, deinde rursus tempta",

    "location_description": ("Ostende vel pone locum fixum, qui locum ex inscriptione IP "
                             "coniectum vincit"),
    "location_help_set": "locum fixum serva",
    "location_help_place": "nomen loci vel 'lat,lng'",
    "location_help_auto": "locum fixum dele et locum ex inscriptione IP adhibe",
    "location_help_search": "loca quaesito congruentia enumera",
    "location_help_query": "pars nominis loci",
    "location_auto_tag": "auto (ex inscriptione IP)",
    "location_run_auto": "Voca 'linecast location auto' ut ad locum ex inscriptione IP redeas.",
    "location_set": "Locus positus: {label} ({latlng})",
    "location_auto": "Locus positus: auto (ex inscriptione IP)",

    "language_description": "Ostende vel pone linguam qua linecast loquitur",
    "language_help_action": ("linguam praesentem ostende (praefinitum), signum linguae serva, vel "
                             "auto ut linguam terminalis sequaris"),
    "language_epilog": ("Linguae: {codes}; varietates regionales {variants}. Nomen 'locale' quoque "
                        "valet (zh-TW est zh-Hant, pt_BR est pt), et aliud signum duarum "
                        "litterarum servatur fontibus qui ea lingua edunt (ut monitis Indiae), "
                        "dum cetera Anglice manent."),
    "language_invalid": "'{value}' signum linguae non est; elige ex {codes}",
    "language_unspoken": "lingua quam linecast non loquitur, ergo Anglice, nisi ubi fons eam habet",
    "language_default": "praefinitum",
    "language_pick": "Voca 'linecast language <code>' ut unam ex his eligas:",
    "language_variants": "vel varietas regionalis:",
    "language_run_auto": "Voca 'linecast language auto' ut linguam terminalis sequaris.",
    "language_set": "Lingua posita: {code} ({name})",
    "language_auto_locale": "Lingua posita: auto ({code} {name}, ex {source})",
    "language_auto_english": "Lingua posita: auto (Anglica)",

    "units_description": "Ostende vel pone unitates mensurae praelatas",
    "units_help_metric": "gradus Celsii, km/h (m/s in quibusdam linguis), mm, metra ubique",
    "units_help_imperial": "gradus Fahrenheit, mph, unciae, pedes ubique",
    "units_help_auto": "unitates servatas dele et eas regionis tuae adhibe",
    "units_auto_unknown": "auto: regio ignota, ergo metric",
    "units_set_metric": "Unitates positae: metric (gradus Celsii, km/h vel m/s, mm, metra)",
    "units_set_imperial": "Unitates positae: imperial (gradus Fahrenheit, mph, unciae, pedes)",
    "units_auto": "Unitates positae: auto (metric; imperial in Civitatibus Foederatis)",

    "wind_description": "Ostende vel pone unitatem celeritatis venti in weather et radar",
    "wind_help_kmh": "chiliometra per horam, quaecumque sunt ceterae unitates",
    "wind_help_ms": "metra per secundum, quaecumque sunt ceterae unitates",
    "wind_help_mph": "miliaria per horam, quaecumque sunt ceterae unitates",
    "wind_help_kn": "nodi, quaecumque sunt ceterae unitates",
    "wind_help_auto": "unitatem venti servatam dele et unitates linguamque sequere",
    "wind_auto_tag": "auto: unitates {units}, {code}",
    "wind_set": "Celeritas venti posita: {unit}",
    "wind_auto": "Celeritas venti posita: auto (unitates linguamque sequitur)",

    "clock_description": "Ostende vel pone horologii formam praelatam (12 vel 24 horarum)",
    "clock_help_12": "horologium 12 horarum ubique",
    "clock_help_24": "horologium 24 horarum ubique",
    "clock_help_auto": "horologium servatum dele et id regionis tuae adhibe",
    "clock_value": "{n} horarum",
    "clock_auto_unknown": "auto: regio ignota, ergo 24 horarum",
    "clock_set": "Horologium positum: {n} horarum",
    "clock_auto": "Horologium positum: auto (regionem sequitur)",

    "week_description": "Ostende vel pone diem quo hebdomas in calendario mensis Lunae incipit",
    "week_help_monday": "hebdomas ubique a die Lunae incipit",
    "week_help_sunday": "hebdomas ubique a die Solis incipit",
    "week_help_saturday": "hebdomas ubique a die Saturni incipit",
    "week_help_auto": "hebdomadem servatam dele et eam regionis tuae adhibe",
    "week_auto_unknown": "auto: regio ignota, ergo monday",
    "week_set": "Initium hebdomadis positum: {week}",
    "week_auto": "Hebdomas posita: auto (regionem sequitur)",

    "dewpoint_description": "Ostende vel pone lineam puncti roris in graphide horaria",
    "dewpoint_help_off": "sine linea puncti roris in graphide horaria",
    "dewpoint_help_on": "punctum roris linea pallida post curvam horariam temperaturae",
    "dewpoint_help_auto": "praeferentiam servatam dele (praefinitum: off)",
    "dewpoint_set": "Linea puncti roris posita: {value}",
    "dewpoint_auto": "Linea puncti roris posita: auto (praefinitum: off)",

    "dates_description": "Ostende vel pone calendarium quo dies scribuntur",
    "dates_help_gregorian": "dies Gregoriani in omni lingua",
    "dates_help_solar_hijri": ("dies calendarii Persici, quod civile Iraniae est, in omni "
                               "lingua"),
    "dates_auto_tag": "auto: solar-hijri cum --lang fa, ceteroqui gregorian",
    "dates_set": "Dies positi: calendarium {choice} in omni lingua",
    "dates_auto": "Dies positi: auto (solar-hijri cum --lang fa, ceteroqui gregorian)",

    "digits_description": "Ostende vel pone notas quibus numeri scribuntur",
    "digits_help_latin": "0-9 in omni lingua",
    "digits_help_native": ("notae ipsius linguae (Persicae ۰-۹ in lingua Persica); linguae sine "
                           "notis propriis non mutantur"),
    "digits_auto_tag": "auto: notae ipsius linguae, ubi eas habet, ceteroqui 0-9",
    "digits_set_latin": "Notae positae: 0-9 in omni lingua",
    "digits_set_native": "Notae positae: cuiusque linguae propriae, ubi eas habet",
    "digits_auto": "Notae positae: auto (notae ipsius linguae, ubi eas habet, ceteroqui 0-9)",

    "icons_description": "Ostende vel pone genus iconum praelatum",
    "icons_help_nerd": "signa Nerd Font ubique (forma litterarum tua Nerd Font esse debet)",
    "icons_help_emoji": "emoji communia ubique",
    "icons_help_plain": "Unicode simplex ubique",
    "icons_help_auto": "icones servatas dele et ex terminali cognosce",
    "icons_detected": "Ex terminali cognitae; exitus per tubum semper plain est.",
    "icons_set_nerd": "Icones positae: nerd (signa Nerd Font)",
    "icons_set_emoji": "Icones positae: emoji (emoji communia)",
    "icons_set_plain": "Icones positae: plain (Unicode simplex)",
    "icons_auto": "Icones positae: auto (ex terminali cognitae)",

    "calendar_description": "Ostende vel pone calendarium traditum quod Luna sequitur",
    "calendar_help_chinese": "农历 — menses a noviluniis numerati, hora UTC+8",
    "calendar_help_japanese": "旧暦 — eaedem regulae, hora UTC+9",
    "calendar_help_korean": "음력 — eaedem regulae, hora UTC+9",
    "calendar_help_vietnamese": "âm lịch — eaedem regulae, hora UTC+7",
    "calendar_help_thai": "จันทรคติไทย — ratio Suriyayart, cum วันพระ et festis",
    "calendar_help_hawaiian": ("Kaulana Mahina — noctes a prima luna corniculata supra Hawaiʻi "
                               "visa numeratae"),
    "calendar_help_samoan": ("Samoa Americana — noctes a prima luna corniculata supra Pago Pago "
                             "visa numeratae"),
    "calendar_help_chamorro": ("Guama — noctes a prima luna corniculata supra Hagåtña visa "
                               "numeratae"),
    "calendar_help_refaluwasch": "CNMI — eaedem noctes, nominibus CHamoru et Refaluwasch coniunctis",
    "calendar_help_islamic": ("Umm al-Qura — dies Hegirae secundum regulam civilem Arabiae "
                              "Sauditae, cum Ramadano, utroque festo Id, ceterisque sollemnibus"),
    "calendar_help_hebrew": ("Hebraicum — dies secundum calendarium fixum, cum Rosh ha-Shana, "
                             "Pesach, ceterisque festis"),
    "calendar_help_icelandic": ("Misseristal — hebdomades aestatis et hiemis calendarii Islandici "
                                "antiqui, menses eius ab Harpa ad Einmánuður, dies lunaeque "
                                "nominibus propriis"),
    "calendar_help_almanac": "Old Farmer's Almanac — hortorum cultura secundum Lunam et tempora solunaria",
    "calendar_help_none": "nulli versus calendarii, quaecumque est lingua",
    "calendar_help_auto": "calendarium servatum dele et linguam sequere",
    "calendar_natural": ("chinese cum --lang zh, japanese cum ja, korean cum ko, vietnamese cum "
                         "vi, thai cum th, islamic cum fa, ar vel ur, hebrew cum he, icelandic cum is; "
                         "ceteroqui none"),
    "calendar_set_none": "Calendarium remotum; tabula Lunae solos versus phasium servat",
    # The choice stands beside the noun it names, and the colon opens
    # what the Moon then shows
    "calendar_set_lunisolar": ("Calendarium {choice} positum: Luna diem lunarem, terminum solarem, "
                               "festum proximum in omni lingua ostendit"),
    "calendar_set_hawaiian": ("Calendarium {choice} positum: Luna singulas noctes nominat — pō "
                              "mahina, anahulu eius, consilium eius — in omni lingua"),
    "calendar_set_samoan": ("Calendarium {choice} positum: Luna singulas noctes secundum "
                            "calendarium lunare Samoae Americanae nominat — a Masina Fou ad Masina "
                            "Maunā — in omni lingua"),
    "calendar_set_chamorro": ("Calendarium {choice} positum: Luna singulas noctes secundum "
                              "calendarium lunare Guamae nominat — a Sinahen Håcha ad Sinahi — in "
                              "omni lingua"),
    "calendar_set_refaluwasch": ("Calendarium {choice} positum: Luna singulas noctes secundum "
                                 "calendarium lunare CNMI nominat, nomine CHamoru cum nomine "
                                 "Refaluwasch iuxta posito, in omni lingua"),
    "calendar_set_islamic": ("Calendarium {choice} positum: Luna diem Hegirae secundum calendarium "
                             "Umm al-Qura, mensem venientem, sollemne proximum in omni lingua "
                             "ostendit"),
    "calendar_set_hebrew": ("Calendarium {choice} positum: Luna diem Hebraicum, mensem venientem, "
                            "festum proximum in omni lingua ostendit"),
    "calendar_set_icelandic": ("Calendarium {choice} positum: Luna hebdomadem aestatis vel hiemis, "
                               "mensem, dies lunasque nominatas calendarii Islandici antiqui in "
                               "omni lingua ostendit"),
    "calendar_set_thai": ("Calendarium {choice} positum: Luna diem lunarem, proximum วันพระ, festum "
                          "proximum in omni lingua ostendit"),
    "calendar_set_almanac": ("Calendarium {choice} positum: Luna regulam hortensem Old Farmer's "
                             "Almanac et tempora solunaria diei in omni lingua ostendit"),
    "calendar_auto": ("Calendarium auto positum (chinese cum --lang zh, japanese cum ja, korean "
                      "cum ko, vietnamese cum vi, thai cum th, islamic cum fa, ar vel ur, hebrew cum "
                      "he, icelandic cum is; ceteroqui none)"),

    # The Roman hours are horae and vigiliae in their own language.  An
    # hour of the clock is written in digits: "hora septima" would be
    # the Roman seventh hour, past noon.
    "hours_description": "Ostende vel pone rationem horarum qua sunshine diem dividit",
    "hours_help_halachic": ("zmanim secundum Gr\"a: ab ortu ad occasum solis in duodecim, cum notis "
                            "diei"),
    "hours_help_halachic_mga": ("zmanim secundum Magen Avraham: ab alot ad tzeit, septuaginta "
                                "duobus minutis utrimque"),
    "hours_help_roman": "duodecim horae diei, quattuor vigiliae noctis",
    "hours_help_japanese": "不定時法 — sex koku diei et sex noctis, secundum campanas Edo",
    "hours_help_islamic": ("tempora precum, a Fajr ad Isha, secundum conventionem regionis, et "
                           "ieiunium in Ramadano"),
    "hours_help_islamic_hanafi": "eadem, cum Asr scholae Hanafi",
    "hours_help_islamic_shafii": "eadem, cum Asr scholae Shafi'i",
    "hours_help_method": "conventio {name}",
    "hours_help_swahili": "tempus Suahelicum: saa 1 asubuhi est 7:00, saa 1 usiku est 19:00",
    "hours_help_none": "nullae horae, quaecumque est lingua",
    "hours_help_auto": "horas servatas dele et linguam sequere",
    "hours_natural": "swahili cum --lang sw, ceteroqui none",
    "hours_run_to_choose": "Voca {commands} ut diem una ex his rationibus dividas.",
    "hours_run_auto": "Voca '{command}' ut praeferentiam deleas.",
    "hours_set_none": "Horae remotae; sunshine horologium civile servat",
    "hours_set_halachic": ("Horae {choice} positae: sunshine diem in zmanim secundum Gr\"a dividit: "
                           "duodecim horae ab ortu ad occasum solis, et notae diei ab alot ad "
                           "tzeit"),
    "hours_set_halachic_mga": ("Horae {choice} positae: sunshine diem in zmanim secundum Magen "
                               "Avraham dividit: duodecim horae ab alot ad tzeit, septuaginta "
                               "duobus minutis ante ortum et post occasum solis"),
    "hours_set_roman": ("Horae {choice} positae: sunshine diem in duodecim horas diei et quattuor "
                        "vigilias noctis dividit"),
    "hours_set_japanese": ("Horae {choice} positae: sunshine diem in sex koku diei et sex noctis "
                           "dividit, a 明六つ ad 暮六つ, ut campanae Edo sonabant"),
    "hours_set_islamic": ("Horae {choice} positae: sunshine diem secundum tempora precum dividit, "
                          "a Fajr ad Isha, secundum conventionem regionis, et ieiunium in Ramadano "
                          "ostendit"),
    "hours_set_swahili": ("Horae {choice} positae: sunshine diem tempore Suahelico dividit: "
                          "duodecim horae a 6:00 et duodecim a 18:00, saa 1 asubuhi est 7:00"),
    "hours_set_islamic_hanafi": ("Horae {choice} positae: sunshine diem secundum tempora precum "
                                 "dividit, cum Asr seriore scholae Hanafi"),
    "hours_set_islamic_shafii": ("Horae {choice} positae: sunshine diem secundum tempora precum "
                                 "dividit, cum Asr scholae Shafi'i, quaecumque est regio"),
    "hours_set_method": ("Horae {choice} positae: sunshine diem secundum tempora precum "
                         "conventionis {name} dividit, quaecumque est regio"),
    "hours_auto": "Horae auto positae (swahili cum --lang sw, ceteroqui none)",

    "culture_description": ("Ostende vel pone traditionem caeli quam iussum sky pingit: cuius "
                            "constellationes et nomina stellarum adhibeat"),
    "culture_help_none": "caelum IAU, quaecumque est lingua",
    "culture_help_auto": "traditionem servatam dele et linguam sequere",
    "culture_natural": "chinese cum --lang zh; ceteroqui caelum IAU",
    "culture_run_to_fix": ("Voca 'linecast culture NAME' ut unam figas; 'linecast culture --help' "
                           "eas enumerat."),
    "culture_set_none": "Traditio remota; caelum constellationes et nomina IAU servat",
    # {title} is a feminine adjective in the nominative ("Sinica"), so
    # it stands in brackets
    "culture_set": ("Traditio {choice} ({title}) posita: caelum constellationes eius et nomina "
                    "stellarum in omni lingua pingit"),
    "culture_auto": "Traditio auto posita (chinese cum --lang zh; ceteroqui caelum IAU)",
}


DOCTOR = {
    "paths": "loca",
    "terminal": "terminale",
    "preferences": "praeferentiae",
    "environment": "ambitus",
    "providers": "fontes",
    "version": "versio",
    "platform": "systema",
    "install": "institutio",
    "settings": "configuratio",
    "cache": "promptuarium",
    "map_tiles": "tesserae",
    "color": "color",
    "size": "magnitudo",
    "icons": "icones",
    "glyph_check": "specimen signorum",
    "glyph_width": "latitudo signorum",
    "theme": "thema",
    "right_to_left": "sinistrorsum",
    "script_check": "specimen scripturae",
    "units": "unitates",
    "wind": "ventus",
    "clock": "horologium",
    "dewpoint": "punctum roris",
    "week": "hebdomas",
    "dates": "dies",
    "digits": "numeri",
    "location": "locus",
    "language": "lingua",
    "calendar": "calendarium",
    "culture": "traditio",
    "hours": "horae",
    "install_temporary": "temporaria (get.sh); `pip install linecast` ut servetur",
    "settings_exists": "adest; {keys}",
    "settings_ignored": "{name} (neglectum)",
    "settings_no_keys": "nullae claves",
    "not_created": "nondum creatum",
    "cache_exists": "adest; {count} fasciculi, {size}",
    "cache_exists_one": "adest; {count} fasciculus, {size}",
    "more_than": "plus quam {count}",
    "cache_writable": "scribi potest",
    "cache_not_writable": "scribi NON potest ({reason})",
    "map_tiles_size": "{size} ex eo (summum {cap}, purgatur cum maps incipit)",
    "cache_legacy": "locus vetus; ~/Library/Caches/linecast succedet postquam hic remotus erit",
    "size_unknown": "ignota (non terminale)",
    "unset": "non positum",
    # Agrees with the row's "locus"
    "set": "positus",
    "not_tty": "stdout non est tty",
    "theme_classic": "colores fixi (--classic-colors)",
    "theme_probed": "colores terminalis (interrogati)",
    "theme_not_tty": "colores fixi (non interrogati: stdout non est tty)",
    "theme_no_answer": "colores fixi (terminale interrogatum non respondit)",
    "theme_tmux": "intra {name}; colores terminalis transmittit tantum tmux 3.6 vel recentior",
    "icons_nerd": "nerd font (hoc terminale signa secum habet)",
    "icons_emoji": ("emoji (terminale interactivum; voca 'linecast icons nerd' si forma litterarum "
                    "tua Nerd Font est)"),
    "icons_plain_not_tty": "plain (stdout non est tty)",
    "icons_plain_console": ("plain (haec consola emoji pingere non scitur; 'linecast icons' genus "
                            "eligit)"),
    "glyphs_measured": "responsa ipsius terminalis",
    "glyphs_assumed": "coniecta; terminale interrogatum non respondit",
    "bidi_off": "non ordinatum (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminale (LINECAST_BIDI=terminal) quamque partem ordinat litterasque "
                          "iungit, linecast autem versus disponit"),
    "bidi_terminal_known": ("{terminal} quamque partem ordinat litterasque iungit, linecast autem "
                            "versus disponit"),
    "bidi_misplaces": ("{terminal} quae scripturam sinistrorsum currentem sequuntur nimis "
                       "dextrorsum pingit, quod linecast corrigere non potest: ad linguam "
                       "Persicam, Arabicam, Hebraicam aliud terminale adhibe"),
    "bidi_reads_backwards": ("si lingua Persica, Arabica vel Hebraica retrorsum legitur, ordinatio "
                             "bidi ipsius terminalis exstincta est: pone LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast litteras ordinat et iungit, et terminale rogat ut eas sicut missae "
                      "sunt pingat"),
    "bidi_tmux": ("intra tmux rogatio ad terminale exterius pervenit tantum cum 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "aestus {units} ({source})",
    "location_auto": "auto (ex inscriptione IP)",
    "nothing_set": "nihil positum",
    "providers_skipped": "omissi (--offline)",
}

