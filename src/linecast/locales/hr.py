"""Croatian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

The forecast follows the wording of the Croatian Meteorological and
Hydrological Service (DHMZ, meteo.hr): vedro, malo oblačno, umjereno
oblačno, pretežno oblačno, oblačno; rosulja, kiša, snijeg, pljuskovi,
grmljavina; naoblaka, oborina, udari vjetra.  Terms it does not use on
its pages come from Struna, the Croatian terminology base (ledena
rosulja, građanski sumrak, morska mijena, rosište).  The command line
speaks as the Croatian GNU coreutils translation does: a flag's help in
the third person ("prikazuje ovu pomoć i izlazi"), Uporaba, opcija,
naredba, direktorij.
"""


LANGUAGE_NAME = "Hrvatski"


SETTINGS = {
    "decimal": ",",
    # Hrvatski pravopis sets the sign apart from the number: "40 %".
    "percent": "{n} %",
    # CLDR's Croatian rule draws the lines where Russian's does: 1, 21,
    # 31 take the singular (21 dan), 2 to 4 and 22 to 24 the paucal (22
    # dana), the rest, 11 to 14 among them, the genitive plural.
    "plural": "east_slavic",
    # Four months start with s and two with l (siječanj, svibanj, srpanj,
    # studeni; lipanj, listopad), so a narrow axis numbers them.
    "numeric_month_axis": True,
}


DAY_NAMES = ["pon", "uto", "sri", "čet", "pet", "sub", "ned"]


FULL_DAY_NAMES = ["ponedjeljak", "utorak", "srijeda", "četvrtak", "petak", "subota", "nedjelja"]


# The abbreviations of the Croatian locale (glibc's hr_HR); the names
# are the Croatian months, siječanj to prosinac, in the nominative
MONTHS = ["sij", "velj", "ožu", "tra", "svi", "lip",
          "srp", "kol", "ruj", "lis", "stu", "pro"]
FULL_MONTHS = ["siječanj", "veljača", "ožujak", "travanj", "svibanj", "lipanj",
               "srpanj", "kolovoz", "rujan", "listopad", "studeni", "prosinac"]


# Croatian Wikipedia's "Iranski kalendar" names the months in this
# transliteration, which no other Croatian source changes.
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


# A short date is written in numbers, each with its ordinal full stop:
# "29. 11."
MONTH_DAY = "{day}. {mnum}."


# Croatian Wikipedia's "Mjesečeve mijene" names the four quarters
# (mlađak, prva četvrt, uštap, zadnja četvrt); the phases between them
# are described by the crescent and the Moon growing and waning.
MOON_PHASES = ["Mlađak", "Rastući srp", "Prva četvrt", "Rastući Mjesec",
               "Uštap", "Opadajući Mjesec", "Zadnja četvrt", "Opadajući srp"]


# What a key does, in the imperative where it acts, as Croatian
# software labels its buttons
HELP = {
    "settings": "postavke",
    "save_settings": "Spremi promjene",
    "unsaved": "nije spremljeno",
    "saved": "spremljeno",
    "settings_saved": "Spremljeno kao zadano.",
    "hint_colors": "boje",
    "hint_mode": "način",
    "hint_view": "promijeni prikaz",
    "weather_views": "prognoza / mjesec / godina",
    "month_colors": "temperatura / odstupanje od prosjeka",
    "history_refresh": "osvježi povijest po satima",
    "hint_help": "pomoć",
    "key_wheel": "kotačić",
    "key_space": "razmaknica",
    "key_hover": "pokazivač",
    "key_click": "klik",
    "key_drag": "povlačenje",
    "key_enter": "enter",
    "forecast": "pregledaj prognozu",
    "now": "natrag na sadašnjost",
    "alert": "pročitaj upozorenje",
    "radar_hover": "pročitaj upozorenja, temperaturu i vjetar",
    "browser": "otvori upozorenje u pregledniku",
    "refresh": "osvježi prognozu",
    "time30": "pomakni vrijeme za 30 minuta",
    "time15": "pomakni vrijeme za 15 minuta",
    "year": "prikaz dana / godine",
    "bar_colors": "boje stupaca",
    "sun_times": "izlazak i zalazak Sunca",
    "turn_moon": "okreni Mjesec",
    "hide_text": "sakrij / prikaži tekst",
    "calendar": "disk / kalendar",
    "months": "pomak za jedan mjesec",
    "years": "pomak za jednu godinu",
    "days": "pomak za jedan dan",
    "ends": "početak / kraj",
    "tide_views": "prikaz dana / mjeseca / godine / sastava",
    "tide_views_no_year": "prikaz dana / mjeseca",
    "tide_times": "razina mora u taj sat",
    "moon_times": "mijena, izlazak i zalazak",
    "day": "otvori dan u prikazu diska",
    "look": "razgledaj",
    "target": "idi na cilj; ponovno za vrijeme izlaska",
    "figures": "likovi / nazivi zviježđa",
    "cultures": "nebeske tradicije",
    "calendars": "tradicionalni kalendari",
    "play_time": "tijek vremena: sat / dan / tjedan u sekundi",
    "compass": "pogled prema S, SI, I, JI, J, JZ, Z, SZ",
    "zenith": "pogled ravno gore",
    "moon": "pogled prema Mjesecu kad je iznad obzora",
    "frames": "snimku po snimku i pauza",
    "play": "pokreni / pauziraj (pauza vraća na sadašnjost)",
    "temperature": "sloj temperature",
    "wind": "sloj vjetra",
    "alerts": "sloj upozorenja",
    "theme": "odaberi temu",
    "satellite": "radar / satelit",
    "help_title": "tipke",
    "help_close": "esc zatvori",
    "help_pan": "pomakni",
    "help_hover": "prepoznaj",
    "help_zoom": "zum",
    "help_search": "traži",
    "help_keys": "ovaj popis",
    "help_quit": "izlaz",
}


WEATHER = {
    "month_temperature": "Temperatura po satima",
    "month_departure": "Odstupanje od satnog prosjeka za {span}",
    "month_from_average": "{value} od prosjeka",
    "month_at_average": "prosjek",
    "month_estimate": "Nedavna procjena modela",
    "month_repeat": "Ponovljeni sat: prosjek obaju očitanja",
    # The counts stand free of a noun, which would have to agree with
    # them (54 stupca, 23 retka)
    "month_small": "Najmanja veličina prozora za ovaj prikaz: {cols} × {rows} (stupci × retci).",
    "month_loading": "Učitavanje povijesti po satima…",
    "month_unavailable": "Povijest po satima nije dostupna.",
    "month_partial": "Dio povijesti po satima nije dostupan.",
    "month_average": "Prosjek: isti sat, datumi unutar sedam dana, deset godina.",
    "month_rows": "U niskim terminalima dva dana dijele redak; pokazivač prikazuje oba.",
    "month_missing": "Sati koji nedostaju ostaju prazni; ponovljeni se usrednjuju.",
    "month_extremes": "Desni stupac: najniže i najviše satno očitanje u svakom retku.",
    # A day of the month alone is an ordinal, with its full stop: "pon 28."
    "day_of_month": "{d}.",
    "today": "Danas",
    "today_short": "danas",
    # "od {day}" would decline the weekday (od srijede); the day sits in
    # brackets instead.
    "forecast_stale": "Ova je prognoza zastarjela ({day}); novija se nije mogla dohvatiti.",
    "forecast_stale_at": "Ova je prognoza zastarjela ({day}); novija se u {time} nije mogla dohvatiti.",
    "forecast_fetching": "Dohvaćanje novije prognoze…",
    "loading": "Učitavanje",
    "alerts_unavailable": "Upozorenja se nisu mogla provjeriti.",
    "alerts_stale": "Stanje upozorenja: {when}; novija se nisu mogla provjeriti.",
    "retry_run": "Pokrenite ponovno za novi pokušaj.",
    "retry_key": "Pritisnite r za novi pokušaj.",
    "credit_forecast": "Meteorološki podaci: {source}",
    "credit_alerts": "Upozorenja: {source}",
    "credit_current": "Trenutačno vrijeme: {source}",
    # "na postaji {place}" would decline the station's name; it follows
    # a colon.
    "credit_observed": "Izmjereno u {time}: {place}, {distance} odavde",
    "metric_unit_sep": " ",
    "precip_inch": "″",
    # A decimal amount takes the genitive singular: "0,3 inča"
    "precip_inch_prose": "{n} inča",
    "feels": "osjet",
    "wind": "Vjetar",
    "gusts": "udari",
    "humidity": "Vlažnost",
    "chance": "vjerojatnost {p}",
    # The kind of precipitation is in the genitive after "vjerojatnost"
    # and after an amount alike: kiše, snijega.
    "chance_of": "vjerojatnost {what} {p}",
    "amount_between": "{amount} između {a} i {b}",
    "amount_all_day": "{amount} tijekom dana",
    # DHMZ's word for cloud cover
    "cloud": "Naoblaka {p}",
    # The adverb, which agrees with nothing: "najjače oko 16:00"
    "heaviest_around": "najjače oko {time}",
    "dew_pt": "Rosište",
    "uv": "UV",
    "aqi": "AQI",
    "until": "do {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Zbog vlažnog zraka se čini toplije",
    "feels_sun": "Zbog sunca se čini toplije",
    "feels_wind": "Zbog vjetra se čini svježije",
    "feels_dry": "Zbog suhog zraka se čini svježije",
    "feels_wind_cold": "Zbog vjetra se čini hladnije",
    "feels_dry_cold": "Zbog suhog zraka se čini hladnije",
    # The comparison agrees with "temperatura", feminine; "nego" takes the
    # nominative, so the reference day stands as it is.
    "degrees": "{n}°",
    "same_temp": "približno ista kao {ref_day}",
    "bit_warmer": "malo viša nego {ref_day}",
    "bit_cooler": "malo niža nego {ref_day}",
    "warmer": "viša nego {ref_day}",
    "cooler": "niža nego {ref_day}",
    "much_warmer": "znatno viša nego {ref_day}",
    "much_cooler": "znatno niža nego {ref_day}",
    "warmer_by": "za {diff} viša nego {ref_day}",
    "cooler_by": "za {diff} niža nego {ref_day}",
    "today_subj": "Današnja najviša temperatura",
    "tomorrow_subj": "Sutrašnja najviša temperatura",
    "yesterday": "jučerašnja",
    "today_ref": "današnja",
    "will_be": "{subject} bit će {comparison}",
    "will_be_then": "Najviša temperatura bit će {comparison}",
    "high_up_to": "Temperatura će {time} porasti do {temp}",
    "high_only_up_to": "Temperatura će {time} porasti samo do {temp}",
    "highs_warmer": "{day} toplije",
    "highs_cooler": "{day} hladnije",
    "highs_much_warmer": "{day} znatno toplije",
    "highs_much_cooler": "{day} znatno hladnije",
    "highs_then_cooler": "{change}, a {then} ponovno hladnije",
    "highs_then_warmer": "{change}, a {then} ponovno toplije",
    # Precipitation line.  A verb is in the future (će početi, će
    # prestati), whose auxiliary is the same in the singular and the
    # plural, so the plural showers need no forms of their own; what may
    # fall or will likely fall is DHMZ's verbless "vjerojatno kiša" and
    # "mogućnost za slab snijeg", the noun in the accusative after "za"
    # (PRECIP_PARTITIVES), so no adjective has to agree with it.  A turn
    # is "prijeći u" with the accusative ("prijeći u snijeg"); after a
    # turn, the end is of the precipitation, "oborina će prestati".
    "ending": "{desc} će prestati {time}",
    "continuing": "{desc} će potrajati cijeli dan",
    "ending_becoming": "{desc} će {peak_time} prijeći u {peak_art}, a oborina će prestati {time}",
    "continuing_becoming": "{desc} će {peak_time} prijeći u {peak_art}, a oborina će potrajati cijeli dan",
    "starting": "{desc} će vjerojatno početi {time}",
    "starting_becoming": "{desc} će vjerojatno početi {time}, a {peak_time} prijeći u {peak_art}",
    "starting_span": "{time} vjerojatno {desc}",
    "starting_span_becoming": "{time} vjerojatno {desc}, a {peak_time} {peak}",
    # The subject left out of the second clause, so nothing agrees with it
    "starting_span_heavier": "{time} vjerojatno {desc}, a {peak_time} će se pojačati",
    "starting_chance": "{time} mogućnost za {desc_art}",
    "starting_chance_becoming": "{time} mogućnost za {desc_art}, a {peak_time} za {peak_art}",
    "starting_chance_heavier": "{time} mogućnost za {desc_art}, a {peak_time} i za jaču oborinu",
    "starting_sure": "{desc} će početi {time}",
    "starting_sure_becoming": "{desc} će početi {time}, a {peak_time} prijeći u {peak_art}",
    "starting_sure_heavier": "{desc} će početi {time}, a {peak_time} će se pojačati",
    "continuing_night": "{desc} će potrajati cijelu noć",
    "continuing_night_becoming": "{desc} će {peak_time} prijeći u {peak_art}, a oborina će potrajati cijelu noć",
    "ending_heavier": "{desc} će se {peak_time} pojačati, a prestat će {time}",
    "continuing_heavier": "{desc} će se {peak_time} pojačati i potrajati cijeli dan",
    "continuing_night_heavier": "{desc} će se {peak_time} pojačati i potrajati cijelu noć",
    "starting_heavier": "{desc} će vjerojatno početi {time}, a {peak_time} će se pojačati",
    "more_later": "{time} ponovno {desc}",
    # Over a span of hours nothing "će početi"; and the end is of the
    # precipitation, as in "ending_becoming": the sentence may have
    # turned from one noun to another by then
    "starting_sure_span": "{time} {desc}",
    "starting_ending": "{sentence}, oborina će prestati {time}",
    "snow_about": "oko {amt}",
    "snow_about_inch": "oko jednog inča",
    "snow_under_inch": "manje od jednog inča",
    "snow_by": "{time} će napadati {amount} snijega",
    "snow_first": "najprije će napadati {amount} snijega",
    "snow_more_ending": "{sentence}, a napadat će još {amount}",
    "snow_more_by": "{sentence}, a {time} će napadati još {amount}",
    "snow_in_all": "{sentence}, ukupno {amount}",
    "fog_ending": "Magla će se razići {time}",
    "fog_continuing": "Magla će se zadržati cijeli dan",
    "fog_continuing_night": "Magla će se zadržati cijelu noć",
    "fog_starting": "{time} magla",
    "fog_starting_ending": "{time} magla, a {end} će se razići",
    "shortly": "uskoro",
    "in_about_an_hour": "za otprilike sat vremena",
    "in_a_couple_hours": "za nekoliko sati",
    "around": "oko {time}",
    "around_noon": "oko podneva",
    # "Oko", "od" and "do" all take the genitive, so one form of noon
    # and midnight serves every slot: "od podneva do 14 h"
    "around_tomorrow": "sutra oko {time}",
    # The "h" is said once, after the second hour: "od 7 do 10 h"
    "span_hours": "od {from} do {end}",
    "span_hours_tomorrow": "sutra od {from} do {end}",
    "noon": "podneva",
    "midnight": "ponoći",
    "same_time": "tada",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "do tada",
    "same_part_later": "kasnije",
    "overnight": "tijekom noći",
    # The small hours to eight are "ujutro"; eight to noon "prijepodne"
    "early_tomorrow_morning": "sutra ujutro",
    "tomorrow_morning": "sutra prijepodne",
    "tomorrow_afternoon": "sutra poslijepodne",
    "tomorrow_evening": "sutra navečer",
    # Beyond tomorrow the prose names the day in full, in the accusative
    # after "u"; see ON_DAY.
    "on_day": "u {day}",
    "then_early_morning": "ujutro",
    "then_morning": "prijepodne",
    "then_later_morning": "kasnije prijepodne",
    "then_afternoon": "poslijepodne",
    "then_later_afternoon": "kasnije poslijepodne",
    "then_evening": "navečer",
    "then_later_evening": "kasnije navečer",
    "this_morning": "danas prijepodne",
    "this_afternoon": "danas poslijepodne",
    "this_evening": "večeras",
    "tonight": "noćas",
    # "By" a part of the day: the snow that is down by then
    "this_morning_by": "do podneva",
    "this_afternoon_by": "do večeri",
    "this_evening_by": "tijekom večeri",
    "tonight_by": "do ponoći",
    "tomorrow_morning_by": "do sutra ujutro",
    "tomorrow_afternoon_by": "do sutra navečer",
    "tomorrow_evening_by": "sutra do ponoći",
    # DHMZ's nouns: "postupno razvedravanje", "naoblačenje"
    "sky_clearing": "{time} razvedravanje",
    "sky_clouding": "{time} naoblačenje",
    "on_full_day": "u {day}",
    # The week, in DHMZ's nouns without a verb: "U petak vjerojatno kiša"
    "rain_next_chance": "{time} mogućnost za {desc_art}",
    "rain_next_likely": "{time} vjerojatno {desc}",
    "rain_next": "{time} {desc}",
    "on_two_days": "{first} i {second}",
    "from_day_to_day": "od {first} do {last}",
    # "Najjače", the adverb, rather than an adjective that would have to
    # agree with the first noun of a run whose heaviest day may be of
    # the second
    "rain_run_heaviest": "{sentence}, najjače {day}",
    "tomorrow_and_day": "sutra i {second}",
    "from_tomorrow_to_day": "od sutra do {last}",
    "on_tomorrow": "sutra",
    # "Uz" takes the accusative, as DHMZ's "kiša uz grmljavinu"
    "rain_run_with": "{sentence}, {day} uz {with_art}",
    "rain_run_then": "{sentence}, a zatim {day} {with}",
    "rain_run_heaviest_with": "{sentence}, najjače {day}, uz {with_art}",
    "gusts_to": "{time} udari vjetra do {speed}",
    "with_gusts": "{sentence}, s udarima vjetra do {speed}",
    "freeze_tonight": "{time} temperatura ispod nule, do {temp}",
    "freeze_light": "{time} temperatura ispod nule",
    "feels_ahead_hot": "{time} će se činiti kao da je i {temp}",
    "feels_ahead_hot_humid": "Zbog vlažnog zraka će se {time} činiti kao da je i {temp}",
    "feels_ahead_hot_sun": "Zbog sunca će se {time} činiti kao da je i {temp}",
    "feels_ahead_cold": "{time} će se činiti kao da je i {temp}",
    "feels_ahead_cold_wind": "Zbog vjetra će se {time} činiti kao da je i {temp}",
    "past_precip": "U posljednja 24 sata palo je {amt} {ptype}",
    "snow": "snijega",
    "rain": "kiše",
    "mixed_precip": "mješovite oborine",
    "Snow": "Snijeg",
    "Rain": "Kiša",
    # The kind for freezing drizzle and freezing rain
    "Mix": "Ledena kiša",
    "alert_unnamed": "Nepoznato",
    "q_to_close": "q zatvara",
    "o_to_open": "o otvara u pregledniku",
    "scroll": "pomicanje",
    "space_to_now": "razmaknica: natrag na sadašnjost",
    "hist_near_avg": "blizu prosjeka",
    "hist_above_avg": "{diff} iznad prosjeka",
    "hist_below_avg": "{diff} ispod prosjeka",
    "avg": "prosjek",
    "of_water": "{amt} vode",
}


# DHMZ's states of the sky (vedro, malo, umjereno, pretežno oblačno,
# oblačno); ledena rosulja and zrnati snijeg as Struna and the
# meteorology courses name them; ledena kiša, DHMZ's "kiša koja se
# smrzava, poznatija kao ledena kiša"; inje is rime.
CONDITIONS = {
    0: "Vedro", 1: "Malo oblačno", 2: "Umjereno oblačno", 3: "Oblačno",
    45: "Magla", 48: "Magla s injem",
    51: "Slaba rosulja", 53: "Rosulja", 55: "Jaka rosulja",
    56: "Ledena rosulja", 57: "Ledena rosulja",
    61: "Slaba kiša", 63: "Kiša", 65: "Jaka kiša",
    66: "Ledena kiša", 67: "Ledena kiša",
    71: "Slab snijeg", 73: "Snijeg", 75: "Jak snijeg", 77: "Zrnati snijeg",
    80: "Slabi pljuskovi", 81: "Pljuskovi", 82: "Jaki pljuskovi",
    85: "Snježni pljuskovi", 86: "Jaki snježni pljuskovi",
    95: "Grmljavina", 96: "Grmljavina", 99: "Grmljavina",
    "mostly_cloudy": "Pretežno oblačno",
}


PRECIP = {
    51: "slaba rosulja", 53: "rosulja", 55: "jaka rosulja",
    56: "ledena rosulja", 57: "ledena rosulja",
    61: "slaba kiša", 63: "kiša", 65: "jaka kiša",
    66: "ledena kiša", 67: "ledena kiša",
    71: "slab snijeg", 73: "snijeg", 75: "jak snijeg", 77: "zrnati snijeg",
    80: "slabi pljuskovi", 81: "pljuskovi", 82: "jaki pljuskovi",
    85: "snježni pljuskovi", 86: "jaki snježni pljuskovi",
    95: "grmljavina", 96: "grmljavina", 99: "grmljavina",
}


# The nouns in the accusative, after "za" (mogućnost za kišu), "u"
# (prijeći u snijeg) and "uz" (uz grmljavinu)
PRECIP_PARTITIVES = {
    51: "slabu rosulju", 53: "rosulju", 55: "jaku rosulju",
    56: "ledenu rosulju", 57: "ledenu rosulju",
    61: "slabu kišu", 63: "kišu", 65: "jaku kišu",
    66: "ledenu kišu", 67: "ledenu kišu",
    71: "slab snijeg", 73: "snijeg", 75: "jak snijeg", 77: "zrnati snijeg",
    80: "slabe pljuskove", 81: "pljuskove", 82: "jake pljuskove",
    85: "snježne pljuskove", 86: "jake snježne pljuskove",
    95: "grmljavinu", 96: "grmljavinu", 99: "grmljavinu",
}


# A day beyond tomorrow is named in full in a sentence, in the
# accusative after "u", not by its abbreviation.
ON_DAY = {0: "u ponedjeljak", 1: "u utorak", 2: "u srijedu", 3: "u četvrtak",
          4: "u petak", 5: "u subotu", 6: "u nedjelju"}


ON_FULL_DAY = {0: "u ponedjeljak", 1: "u utorak", 2: "u srijedu", 3: "u četvrtak",
               4: "u petak", 5: "u subotu", 6: "u nedjelju"}


# "U srijedu i u četvrtak", "od subote do ponedjeljka"
DAY_SPANS = {
    "and_first": {0: "u ponedjeljak", 1: "u utorak", 2: "u srijedu", 3: "u četvrtak", 4: "u petak", 5: "u subotu", 6: "u nedjelju"},
    "and_second": {0: "u ponedjeljak", 1: "u utorak", 2: "u srijedu", 3: "u četvrtak", 4: "u petak", 5: "u subotu", 6: "u nedjelju"},
    "from": {0: "ponedjeljka", 1: "utorka", 2: "srijede", 3: "četvrtka", 4: "petka", 5: "subote", 6: "nedjelje"},
    "to": {0: "ponedjeljka", 1: "utorka", 2: "srijede", 3: "četvrtka", 4: "petka", 5: "subote", 6: "nedjelje"},
}


# A place's name would decline after "za" or as an object; it comes
# first, or is the subject.
LOCATIONS = {
    "locations": "Mjesta",
    "add": "Dodaj mjesto",
    "clear": "Obriši nedavna mjesta",
    "loading": "Učitavanje: {name}…",
    "failed": "{name}: vremenska prognoza se nije mogla učitati. Pokušajte ponovno.",
    "save": "Postavi kao zadano: {name}",
    "saved": "{name} je sada zadano mjesto za sve prikaze.",
    "save_failed": "Zadano mjesto se nije moglo spremiti. Pokušajte ponovno.",
    "place_failed": "Učitavanje nije uspjelo: {name}. Pokušajte ponovno.",
}


RADAR = {
    "loading": "učitavanje…",
    "hint": "razmaknica pokreni/pauza · kotačić/←→ korak · +/- zum · povlačenje/wasd pomak · 1 temp. · 2 vjetar · c tema · v satelit · q izlaz",
    "theme": "tema",
    "now": "sada",
    # "12 km SI od Zagreba" would put the genitive on the place name;
    # the place comes first, and the distance after a comma.
    "near": "{name}, {dist} {unit} {dir}",
    # Sjever, sjeveroistok, istok, jugoistok, jug, jugozapad, zapad,
    # sjeverozapad
    "compass": "S SI I JI J JZ Z SZ",
    "forecast": "prognoza",
    "echo_pct": "odjek {pct} %",
    "cloud_pct": "naoblaka {pct} %",
    "water": "voda",
    "radar_unavailable": "radar nije dostupan ({err})",
    "credit_model": "Model oborine: {source} (ovdje nema radara)",
    "no_frames": "nema radarskih snimki",
}


MAPS = {
    "hint": "wasd · v prikaz · / traži · ? pomoć",
    "hint_route": "r ruta · n obriši",
    "credit_terrain": "Reljef: {source}",
    "credit_lights": "Svjetla: {source}",
    "credit_clouds": "Oblaci: {source}",
    "credit_lake_depths": "Batimetrija: {source}",
    "credit_directions": "Rute {source}",
    "unavailable": "reljef nije dostupan ({err})",
    "streets_unavailable": "pločice ulica nisu dostupne ({err})",
    "offline": "nema pločica",
    "mode_terrain": "reljef",
    "mode_street": "ulice",
    # "Sunce nad Tihim oceanom" would decline the place name; the Sun is
    # at the zenith there, and the place follows a colon.
    "sun_over": "Sunce u zenitu: {place}",
    "search_prompt": "traži mjesta",
    "search_dest_prompt": "traži odredište",
    "search_origin_prompt": "traži polazište",
    "search_hint": "↑↓ odabir · enter idi · esc zatvori",
    "search_none": "nema rezultata",
    "search_error": "pretraživanje nije dostupno",
    "dir_wait": "izračun rute…",
    "dir_none": "nema rute",
    "dir_unavailable": "rute nisu dostupne",
    "profile_car": "automobilom",
    "profile_bike": "biciklom",
    "profile_foot": "pješice",
    # Labels before a place's name: after "od" and "do" it would have to
    # decline (od Zagreba); after the questions it stands as it is
    "dir_from": "odakle",
    "dir_to": "kamo",
    "dir_mode": "način",
    "steps_hint": "↑↓ korak · esc zatvori",
    "help_zoom_pointer": "zum na pokazivaču",
    "help_reset": "natrag na početak",
    "help_view": "ulice · reljef",
    "help_labels": "oznake i linije",
    "help_sky": "dnevno svjetlo · oblaci",
    "sky_daylight": "dnevno svjetlo",
    "sky_clouds": "oblaci",
    "help_spin": "okreni globus",
    "help_directions": "ruta",
    "help_origin": "postavi polazište",
    "help_profile": "način putovanja",
    "poi_airport": "zračna luka",
    "poi_peak": "vrh",
    "poi_station": "kolodvor",
    "poi_hospital": "bolnica",
    "poi_civic": "ustanova · škola",
    "poi_lodging": "smještaj",
    "poi_notable": "muzej · znamenitost",
    "poi_worship": "bogomolja",
    "poi_ferry": "trajekt · marina",
    "poi_other": "mjesto",
    "poi_capital": "glavni grad",
    "hov_motorway": "autocesta",
    "hov_ramp": "priključna cesta",
    "hov_trunk": "brza cesta",
    "hov_primary": "glavna cesta",
    "hov_secondary": "sporedna cesta",
    "hov_minor": "ulica",
    "hov_service": "pristupna cesta",
    "hov_path": "staza",
    "hov_rail": "željeznička pruga",
    "hov_transit": "linija javnog prijevoza",
    "hov_ferry": "trajekt",
    "hov_river": "rijeka",
    "hov_stream": "potok",
    "hov_runway": "uzletno-sletna staza",
    "hov_taxiway": "rulna staza",
    "hov_border": "granica",
    "hov_coast": "obala",
    "hov_water": "voda",
    "hov_park": "park",
    "hov_building": "zgrada",
    "hov_urban": "izgrađeno područje",
}


# Morske mijene, as Croatian names the tides (Struna's morska mijena),
# with plima and oseka for high and low water; a station is a postaja,
# and a gauge's station a mareografska postaja.
TIDES = {
    "space_to_now": "razmaknica: natrag na sadašnjost",
    "waves": "Valovi",
    # Mrtvo more is the Croatian sailor's word for swell
    "swell": "Mrtvo more",
    "water": "Voda",
    "tide_model": "Open-Meteo model morskih mijena",
    "model_point": "Model mijena",
    "station_id": "Postaja {id}",
    "loading": "Učitavanje",
    "no_tides": "{name}: nema prognoze morskih mijena.",
    "load_failed": "{name}: morske mijene se nisu mogle učitati. Pokušajte ponovno.",
    "high": "Plima",
    "low": "Oseka",
    "no_data": "Nema podataka o mijenama",
    "flood_stage": "razina poplave",
    "highest_on": "najviše {h} {date}",
    "predicted": "predviđeno",
    "measured": "izmjereno",
    "modeled": "modelirano",
    "makeup_headline": "Što ovdje pokreće morske mijene",
    "makeup_twice": "Dvaput dnevno",
    "makeup_once": "Jednom dnevno",
    "makeup_moon": "Mjesec",
    "makeup_sun": "Sunce",
    "makeup_distance": "Udaljenost Mjeseca",
    "makeup_moon_tilt": "Deklinacija Mjeseca",
    "makeup_sun_tilt": "Deklinacija Sunca",
    "makeup_key_size": "Svaka visina je polovica raspona od oseke do plime koji izaziva taj uzrok.",
    "makeup_key_gain": "× je uspoređuje s istim doprinosom u idealnom oceanu.",
    "makeup_key_sea": "Oblik i dubina mora mijenjaju koliko ona ovdje naraste.",
    "makeup_key_phases": "mlađak, uštap",
    # p for perigej
    "makeup_mark_near": "p",
    "makeup_key_near": "Mjesec najbliže",
    "makeup_key_far": "najsjevernije, najjužnije",
    "makeup_key_equator": "iznad ekvatora",
}


SUNSHINE = {
    "today": "danas",
    # "za" takes the accusative, "dan" for one (and 21) and "dana" for
    # every other count; "prije" the genitive, "dana" for every count.
    "in_day": "za {n} dan",
    "in_days": "za {n} dana",
    "day_ago": "prije {n} dana",
    "days_ago": "prije {n} dana",
    "sky_night": "noć",
    "sky_astronomical": "astronomski sumrak",
    "sky_nautical": "nautički sumrak",
    "sky_civil": "građanski sumrak",
    "sky_day": "dan",
    "midnight_sun": "ponoćno sunce",
    "polar_night": "polarna noć",
    # The moment the Sun crosses the meridian, as Croatian astronomy
    # names it
    "solar_noon": "pravo podne",
    "sunrise": "izlazak Sunca",
    "sunset": "zalazak Sunca",
}


HOURS = {"night": "noć", "in_time": "za {dur}", "koku": "1 koku", "fast": "post",
         "midnight": "ponoć", "iftar": "iftar",
         "candles": "svijeće", "candle_lighting": "paljenje svijeća"}


# The time of day, then the strokes of the bell; the animals as in
# ZODIAC, in the genitive.  昼八つ, around two in the afternoon, is
# "poslijepodne": "dan osam" would read as the eighth day.
EDO_HOURS = {
    "ake_mutsu": "zora šest",
    "ake_mutsu_full": "zora šest, sat Zeca",
    "asa_itsutsu": "jutro pet",
    "asa_itsutsu_full": "jutro pet, sat Zmaja",
    "asa_yotsu": "jutro četiri",
    "asa_yotsu_full": "jutro četiri, sat Zmije",
    "hiru_kokonotsu": "podne devet",
    "hiru_kokonotsu_full": "podne devet, sat Konja",
    "hiru_yatsu": "poslijepodne osam",
    "hiru_yatsu_full": "poslijepodne osam, sat Koze",
    "yuu_nanatsu": "večer sedam",
    "yuu_nanatsu_full": "večer sedam, sat Majmuna",
    "kure_mutsu": "sumrak šest",
    "kure_mutsu_full": "sumrak šest, sat Pijetla",
    "yoru_itsutsu": "noć pet",
    "yoru_itsutsu_full": "noć pet, sat Psa",
    "yoru_yotsu": "noć četiri",
    "yoru_yotsu_full": "noć četiri, sat Svinje",
    "yoru_kokonotsu": "ponoć devet",
    "yoru_kokonotsu_full": "ponoć devet, sat Štakora",
    "yoru_yatsu": "noć osam",
    "yoru_yatsu_full": "noć osam, sat Vola",
    "akatsuki_nanatsu": "svitanje sedam",
    "akatsuki_nanatsu_full": "svitanje sedam, sat Tigra",
}


MOON = {
    "illuminated": "osvijetljeno {pct} %",
    "age": "dan {age} od {total}",
    "lunar_age": "starost Mjeseca {age} d",
    "up_now": "Iznad obzora",
    "above_horizon": "{alt}° iznad obzora",
    "below_horizon": "Ispod obzora",
    "moonrise": "Izlazak Mjeseca",
    "moonset": "Zalazak Mjeseca",
    "in_days": "za {days} d",
    "begins_at_sunset": "počinje zalaskom Sunca",
    "in_time": "za {dur}",
    "year_day": "Dan {n} od {total}",
    "week_of_summer": "{n}. tjedan ljeta",
    "week_of_winter": "{n}. tjedan zime",
    "light_of_moon": "Mjesec u porastu",
    "dark_of_moon": "Mjesec u opadanju",
    "good_for": "Pogodno za: {things}",
    "hold_off": "Odgodite: {things}",
    "light_good": "sjetva nadzemnih kultura, cijepljenje, presađivanje",
    "light_hold": "korjenasto povrće",
    "dark_good": "korjenasto povrće, rezidba, plijevljenje",
    "dark_hold": "sjetva nadzemnih kultura",
    "solunar_major": "Solunarno glavno",
    "solunar_minor": "sporedno",
    # Croatian Wikipedia's "Ravnodnevica" and "Suncostaj"
    "spring_equinox": "Proljetna ravnodnevica",
    "summer_solstice": "Ljetni suncostaj",
    "autumn_equinox": "Jesenska ravnodnevica",
    "winter_solstice": "Zimski suncostaj",
    "lunar_date": "{day}. dan {month}. mjeseca",
    "lunar_date_leap": "{day}. dan prijestupnog {month}. mjeseca",
    "lunar_month_start": "m{month}",
    "thai_month": "{month}. mjesec",
    "thai_waxing": "{month} · {day}. dan u porastu",
    "thai_waning": "{month} · {day}. dan u opadanju",
    # ZODIAC holds the animals in the genitive: "Godina Konja"
    "animal_year": "Godina {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra danas",
    # The day and the year are ordinals, each with its full stop; the
    # month is in the genitive (1. ševvala, 25. kisleva), and the year is
    # the hidžretska godina, h. g.
    "hijri_date": "{day}. {month} {year}. {era}",
    "hijri_era": "h. g.",
    "hijri_title": "{month} {year}. {era}",
    "hijri_title_span": "{first} – {last} {year}. {era}",
    "year_turn": "Novruz {year}.",
    "hebrew_date": "{day}. {month} {year}.",
    "hebrew_title": "{month} {year}.",
    "hebrew_title_span": "{first} – {last} {year}.",
    "rosh_chodesh": "Roš hodeš {month}",
}


MOON_CALENDARS = {
    "chinese": "kineski",
    "japanese": "japanski",
    "korean": "korejski",
    "vietnamese": "vijetnamski",
    "thai": "tajlandski",
    "hawaiian": "havajski",
    "samoan": "samoanski",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "islamski",
    "hebrew": "židovski",
    "icelandic": "islandski",
    "almanac": "Old Farmer's Almanac",
    "none": "nijedan",
}


# Croatian Wikipedia's "Kineski kalendar", whose table gives each term
# its usual Croatian rendering, here in sentence case.  Three of its
# forms are written as standard Croatian writes them: "svijetlo", the
# adjective, for its "vedro i svjetlo"; "ljetna" for its "ljetnja
# dugodnevica"; and "kukaca" for its "buđenje insekata".
SOLAR_TERMS = {
    "spring_equinox": "Proljetna ravnodnevica",
    "clear_and_bright": "Vedro i svijetlo",
    "grain_rain": "Žitne kiše",
    "start_of_summer": "Početak ljeta",
    "grain_buds": "Puno zrno",
    "grain_in_ear": "Žito u klasu",
    "summer_solstice": "Ljetna dugodnevica",
    "minor_heat": "Mala vrućina",
    "major_heat": "Velika vrućina",
    "start_of_autumn": "Početak jeseni",
    "end_of_heat": "Granica vrućine",
    "white_dew": "Bijela rosa",
    "autumn_equinox": "Jesenja ravnodnevica",
    "cold_dew": "Hladna rosa",
    "frosts_descent": "Spuštanje mraza",
    "start_of_winter": "Početak zime",
    "minor_snow": "Mali snijeg",
    "major_snow": "Veliki snijeg",
    "winter_solstice": "Zimska kratkodnevica",
    "minor_cold": "Mala studen",
    "major_cold": "Velika studen",
    "start_of_spring": "Početak proljeća",
    "rain_water": "Kišna voda",
    "awakening_of_insects": "Buđenje kukaca",
}


# Croatian Wikipedia's names where it has them: Kineska nova godina (its
# title), festival svjetiljki (that article's lead), Duan Wu festival
# and Festival sredine jeseni ("Kineski kalendar"), Qixi ("Ljetni
# trokut"), Chuseok and Tết (their titles and "Lunarni kalendar").  The
# others keep the name they have at home, as Croatian writes Chinese in
# pinyin and the Vietnamese names as Vietnamese writes them; Hùng Kings'
# Day and the Kitchen Gods' Day are English glosses, so they take theirs.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Kineska nova godina",
    "lantern_festival": "Festival svjetiljki",
    "dragon_boat": "Festival Duan Wu",
    "qixi": "Qixi",
    "mid_autumn": "Festival sredine jeseni",
    "double_ninth": "Chongyang",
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
    "tet_trung_thu": "Festival sredine jeseni",
    "kitchen_gods": "Ông Táo về trời",
}


# Croatian Wikipedia's "Tajski lunarni kalendar" names them in the Thai
# romanization, as here.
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
    "source": "Izvor: {site}",
}


# In the genitive, for MOON's "Godina {animal}" and the Edo hours; the
# animals as Croatian Wikipedia's "Kineski kalendar" lists them, with its
# koza beside ovca for the goat
ZODIAC = {
    "rat": "Štakora",
    "ox": "Vola",
    "tiger": "Tigra",
    "rabbit": "Zeca",
    "dragon": "Zmaja",
    "snake": "Zmije",
    "horse": "Konja",
    "goat": "Koze",
    "monkey": "Majmuna",
    "rooster": "Pijetla",
    "dog": "Psa",
    "pig": "Svinje",
}


# As Croatian Wikipedia's "Islamski kalendar" spells them, lower-cased as
# Croatian writes every month's name
HIJRI_MONTHS = {
    "muharram": "muharrem",
    "safar": "safer",
    "rabi_al_awwal": "rebiul-evvel",
    "rabi_al_thani": "rebiul-ahir",
    "jumada_al_ula": "džumadel-ula",
    "jumada_al_thani": "džumadel-uhra",
    "rajab": "redžeb",
    "shaban": "ša'ban",
    "ramadan": "ramazan",
    "shawwal": "ševval",
    "dhu_al_qadah": "zul-ka'de",
    "dhu_al_hijjah": "zul-hidždže",
    # Inside a date the month takes the genitive, as the Islamic
    # Community's calendars write it (1. ševvala) and Croatian Wikipedia's
    # "Mevlud" does (12. rebiul-evvela); the names ending in a vowel stay
    # as they are
    "muharram_in_date": "muharrema",
    "safar_in_date": "safera",
    "rabi_al_awwal_in_date": "rebiul-evvela",
    "rabi_al_thani_in_date": "rebiul-ahira",
    "rajab_in_date": "redžeba",
    "shaban_in_date": "ša'bana",
    "ramadan_in_date": "ramazana",
    "shawwal_in_date": "ševvala",
}


# Croatian Wikipedia's titles: Ašura, Mevlud, Ramazanski bajram,
# Kurban-bajram; the new year as hidžretska godina, Lejletul-kadr and
# Arefat as the Islamic Community writes them
HIJRI_OBSERVANCES = {
    "new_year": "Nova hidžretska godina",
    "ashura": "Ašura",
    "mawlid": "Mevlud",
    "ramadan": "Početak ramazana",
    "qadr": "Lejletul-kadr",
    "eid_fitr": "Ramazanski bajram",
    "arafah": "Dan Arefata",
    "eid_adha": "Kurban-bajram",
}


# Croatian Wikipedia names Novruz (its title), Mehregan and Tiragan
# ("Iranski kalendar"); the rest keep their customary names, Yalda
# without the English "Night".
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Novruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tiragan",
    "mehregan": "Mehregan",
    "yalda": "Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Sunce", "moon": "Mjesec",
    "mercury": "Merkur", "venus": "Venera", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturn", "uranus": "Uran",
    "neptune": "Neptun",
    "facing": "pogled prema {dir}",
    "field_of_view": "širina {deg}°",
    "overhead": "u zenitu",
    "planets_none": "nema planeta iznad obzora",
    "star": "zvijezda",
    "magnitude": "{mag} mag",
    "search_prompt": "naziv ili kataloška oznaka",
    "search_none": "ništa pod tim nazivom",
    "rises_at": "{name} izlazi u {time}, smjer {dir}",
    "never_rises": "{name} odavde nikad ne izlazi",
    "search_jump": "enter ponovno za skok na taj trenutak",
    "tradition": "tradicija",
}


# The adjectives agree with "tradicija", as the sky names a culture
SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "bjeloruska",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "kineska",
    "chinese-modern": "kineska suvremena",
    "hawaiian": "havajska",
    "indian": "vedska (Indija)",
    "japanese": "japanske Mjesečeve postaje",
    "mandar": "Mandar",
    "maori": "maorska",
    "mongolian": "mongolska",
    "norse": "nordijska",
    "romanian": "rumunjska",
    "ruelle": "Ruelle",
    "sami": "samijska",
    "siberian": "sibirska",
    "tongan": "tonganska",
    "tukano": "Tukano",
    "snt": "zapadna (Sky & Telescope)",
    "rey": "zapadna (H.A.Rey)",
}


# As Croatian Wikipedia's "Židovski kalendar" names them, lower-cased as
# its running text writes them (25. kisleva, mjeseca tišrija); the Roman
# numeral of an ordinal takes its full stop
HEBREW_MONTHS = {
    "nisan": "nisan",
    "iyar": "ijar",
    "sivan": "sivan",
    "tammuz": "tamuz",
    "av": "av",
    "elul": "elul",
    "tishrei": "tišri",
    "cheshvan": "hešvan",
    "kislev": "kislev",
    "tevet": "tevet",
    "shevat": "ševat",
    "adar": "adar",
    "adar_2": "adar II.",
    "adar_1": "adar I.",
    # Inside a date the month takes the genitive, as Croatian Wikipedia's
    # prose writes it (15. nisana, 25. kisleva)
    "nisan_in_date": "nisana",
    "iyar_in_date": "ijara",
    "sivan_in_date": "sivana",
    "tammuz_in_date": "tamuza",
    "av_in_date": "ava",
    "elul_in_date": "elula",
    "tishrei_in_date": "tišrija",
    "cheshvan_in_date": "hešvana",
    "kislev_in_date": "kisleva",
    "tevet_in_date": "teveta",
    "shevat_in_date": "ševata",
    "adar_in_date": "adara",
    "adar_2_in_date": "adara II.",
    "adar_1_in_date": "adara I.",
}


# Croatian Wikipedia's names: Roš hašana and Hanuka (their titles), Jom
# kipur (its redirect), and Sukot, Šmini aceret, Simhat Tora, Pesah and
# Šavuot as "Židovski kalendar" writes them, in sentence case; Tu bišvat
# and Tiša beav in the same transliteration
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roš hašana",
    "yom_kippur": "Jom kipur",
    "sukkot": "Sukot",
    "shemini_atzeret": "Šmini aceret",
    "simchat_torah": "Simhat Tora",
    "shemini_atzeret_simchat_torah": "Šmini aceret / Simhat Tora",
    "hanukkah": "Hanuka",
    "tu_bishvat": "Tu bišvat",
    "purim": "Purim",
    "pesach": "Pesah",
    "shavuot": "Šavuot",
    "tisha_bav": "Tiša beav",
}


# Help lines are lower-case phrases where English's are, and a flag's
# action is in the third person, as Croatian command-line tools write it
# ("prikazuje ovu pomoć i izlazi").  A typed query or name stands in
# Croatian quotation marks; a command to type keeps its straight quotes.
CLI = {
    # Croatian puts no comma before "ili" in a list
    "or_two": "{first} ili {last}",
    "or_more": "{rest} ili {last}",

    "usage_description": ("linecast {version} — vrijeme, Sunce, Mjesec, nebo, morske mijene, "
                          "radar i karte u terminalu"),
    "section_commands": "naredbe",
    "section_settings": "postavke (bez vrijednosti prikazuju postavku, s vrijednošću je spremaju)",
    "section_housekeeping": "održavanje",
    "usage_epilog": ("Za jedno pokretanje opcija zamjenjuje postavku: --location \"Split\" ili "
                     "41.88,-87.63, --lang fr, --imperial, --24h. Opcije svake naredbe ispisuje "
                     "njezin --help."),
    "moon_tonight": "{icon} {name}, osvijetljeno {percent}",
    "blurb_weather": "Vrijeme sada, tijek temperature, prognoza i upozorenja",
    "blurb_sunshine": "Sunčev luk nebom od zore do sumraka, ili cijela godina",
    "blurb_moon": "Mjesec kakav je večeras, izlazak, zalazak i mijene",
    "blurb_sky": "Zvijezde, planeti i Mliječni put nad vama, kako se vide",
    "blurb_tides": "Mijene s najbliže postaje, inače iz globalnog modela",
    "blurb_radar": "Meteorološki radar na karti, protekli i sljedeći sat",
    "blurb_maps": "Karte ulica, sjenčani reljef i rute",
    "blurb_link": "Stvara kratke naredbe weather, moon, … uz linecast",
    "blurb_doctor": "Datoteke, mogućnosti terminala, dostupnost pružatelja",
    "blurb_completion": "Skripta dovršavanja za bash, zsh, fish ili nushell",
    "blurb_location": "Stalno mjesto umjesto onoga koje otkriva vaša IP adresa",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: jedinica brzine vjetra, neovisno o ostalima",
    "blurb_clock": "12-satni ili 24-satni",
    "blurb_week": "{choices}: prvi dan tjedna u kalendaru mijena",
    "blurb_dewpoint": "{choices}: rosište kao blijeda crta iza satne krivulje temperature",
    "blurb_dates": "{choices}: kalendar datuma (na perzijskom je zadan solar-hijri)",
    "blurb_digits": ("latin (0-9) ili native: znamenke brojeva (na perzijskom je zadano native, "
                     "۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: tradicionalni kalendar uz Mjesec",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong i još sedamnaest, ili none: čija "
                      "zviježđa nebo crta"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili ili none: sati u "
                    "kojima sunshine čita dan"),

    "argparse_usage": "uporaba: ",
    "argparse_options": "opcije",
    "argparse_positionals": "pozicijski argumenti",
    "argparse_error": "{prog}: pogreška: {message}",

    "help_flag": "prikazuje ovu pomoć i izlazi",
    "version_flag": "prikazuje verziju programa i izlazi",
    "debug_flag": "ispisuje dijagnostičke podatke na stderr",

    "view_epilog": "U živom prikazu tipka ? prikazuje kontrole; Esc zatvara pomoć.",
    "group_units_clock_language": "jedinice, sat i jezik",
    "group_units_language": "jedinice i jezik",
    "group_clock_language": "sat i jezik",
    "group_language": "jezik",
    "group_icons_colors": "ikone i boje",
    "group_output": "izlaz",
    "group_other": "ostalo",

    "location_help": "mjesto kao 'lat,lng' ili naziv mjesta",
    "celsius_help": "temperature u Celzijevim stupnjevima, neovisno o ostalim jedinicama",
    "fahrenheit_help": "temperature u Fahrenheitovim stupnjevima, neovisno o ostalim jedinicama",
    "kn_knots": "kn (čvorovi)",
    "wind_units_help": ("{choices}\nBrzina vjetra u ovoj jedinici, neovisno o ostalim jedinicama. "
                        "Zadano: mph uz imperijalne jedinice; uz metričke m/s u jezicima čije ih "
                        "prognoze koriste, inače km/h; 'linecast wind' sprema odabir"),
    "clock_24_help": "24-satni prikaz vremena",
    "clock_12_help": "12-satni prikaz vremena",
    "lang_help": ("{codes}; ili regionalna varijanta: {variants}\nJezik kojim linecast govori. "
                  "Zadano: jezik terminala; 'linecast language' sprema odabir"),
    "icons_help": ("Glifovi Nerd Font, standardni emoji ili običan Unicode. Zadano: ono što "
                   "terminal može prikazati; 'linecast icons' sprema odabir"),
    "classic_colors_help": "stalna paleta umjesto palete prilagođene bojama terminala",
    "print_help": "jednokratan ispis umjesto živog prikaza",
    "width_help": ("širina prikaza u ćelijama ili postotku terminala, npr. 80 ili 50% "
                   "(uključuje --print)"),
    "height_help": ("visina prikaza u ćelijama ili postotku terminala, npr. 24 ili 50% "
                    "(uključuje --print)"),
    "oneline_help": "jedan redak, za statusnu traku ili odzivnik",
    "prose_help": "ispisuje prognozu riječima; uz --oneline dolazi nakon tog retka",
    "json_help": "strojno čitljiv izlaz JSON (uključuje --print)",
    "search_help": "traži mjesto i izlazi",

    "zoom_invalid": "očekuju se stupnjevi veći od 0, upisano je {value}",
    "dimension_invalid": "očekuje se pozitivan broj ćelija ili postotak (0 < % <= 100)",
    "wind_units_invalid": "očekuje se {choices}, upisano je {value}",
    "flags_together": "{first} se ne može kombinirati s {second}",
    "size_flags_together": "--width i --height određuju veličinu prikaza; ne mogu se koristiti s {flags}",
    "view_flag_refused_today": ("{flag} nema izlaz {mode} ({flag} je prikaz; {mode} opisuje "
                                "današnji dan)"),
    "view_flag_refused_now": ("{flag} nema izlaz {mode} ({flag} je prikaz; {mode} opisuje "
                              "sadašnji trenutak)"),

    "weather_metric_help": ("metričke jedinice: Celzijevi stupnjevi, km/h (m/s u jezicima koji ih "
                            "koriste), mm"),
    "weather_imperial_help": "imperijalne jedinice: Fahrenheitovi stupnjevi, mph, inči",
    "weather_temp_range_help": ("ljestvica grafa temperature: tipična godina na ovom mjestu "
                                "(climate), samo ova prognoza (forecast) ili od -40 do 50 °C "
                                "(world). Zadano: auto, što je climate kad je prozor dovoljno "
                                "visok"),
    "weather_no_shading_help": "bez sjenčanja dana i noći iza grafa po satima",
    "weather_dewpoint_help": "rosište kao blijeda crta iza satne krivulje temperature",
    "weather_year_help": ("otvara godišnji prikaz: najviše i najniže temperature i oborine u "
                          "usporedbi s proteklih deset godina (v izmjenjuje prognozu / mjesec / "
                          "godinu)"),
    "weather_month_help": ("otvara temperature ovog mjeseca po satima (strelice listaju mjesece; "
                           "m izmjenjuje temperaturu / odstupanje)"),
    "weather_month_departure_help": ("otvara odstupanja ovog mjeseca od desetogodišnjeg prosjeka "
                                     "po satima"),

    "tides_metric_help": "visine u metrima",
    "tides_imperial_help": "visine u stopama",
    "tides_location_help": ("najbliža postaja za 'lat,lng' ili naziv mjesta umjesto vaše "
                            "lokacije"),
    "tides_station_help": "ID ili naziv postaje (bilo koji izvor)",
    "tides_search_help": "traži postaju i izlazi; bez upita isto što i --nearby",
    "tides_nearby_help": "ispisuje najbliže mareografske postaje i izlazi",
    "tides_month_help": ("otvara mjesečni prikaz: redak s mijenama svakog dana (v izmjenjuje "
                         "prikaze)"),
    "tides_year_help": ("otvara godišnji prikaz: predviđeni dnevni rasponi i izmjerene krajnosti, "
                        "gdje postoje; zahtijeva izvor s cjelogodišnjim prognozama"),
    "tides_makeup_help": ("otvara prikaz onoga što pokreće mijene: njihove uzroke kroz mjesec, "
                          "godinu i dugi Mjesečev ciklus; zahtijeva izvor s cjelogodišnjim "
                          "prognozama"),

    "sunshine_no_text_help": "skriva prateći tekst, a ostavlja mjesto i sat (t prebacuje)",
    "sunshine_year_help": ("otvara godišnji prikaz: svaki dan godine kao stupac dnevnog i noćnog "
                           "neba (v izmjenjuje prikaze)"),
    "sunshine_dst_help": ("u godišnjem prikazu prikazuje pomicanje sata kao stube, svaki dan u "
                          "vlastitom pomaku od UTC-a (zadano: današnji pomak cijele godine)"),
    "sunshine_hours_help": ("{choices}\nČita dan u satima neke tradicije. Molitvena vremena po "
                            "imenovanoj konvenciji ili školi, poput islamic-mwl, navodi "
                            "'linecast hours --help'. Zadano: vlastiti sustav vašeg jezika, ako "
                            "ga ima; 'linecast hours' sprema odabir"),

    "moon_no_text_help": "skriva tekst u prikazu diska (t prebacuje; kalendar ostaje)",
    "moon_month_help": ("otvara mjesečni prikaz: kalendar mijena za cijeli mjesec (v izmjenjuje "
                        "prikaze)"),
    "moon_calendar_help": ("{choices}\nDodaje tradicionalni kalendar i njegove blagdane ili Old "
                           "Farmer's Almanac. Zadano: vlastiti kalendar vašeg jezika, ako ga ima; "
                           "'linecast calendar' sprema odabir"),
    "moon_week_start_help": ("dan kojim počinje tjedan u mjesečnom prikazu. Zadano: onaj koji "
                             "koriste kalendari vaše zemlje; 'linecast week' sprema odabir"),

    "sky_facing_help": ("kamo gledati: strana svijeta (N, NE, E, …) ili azimut u stupnjevima "
                        "(zadano: prema Mjesecu ako je iznad obzora, inače prema sjajnom planetu, "
                        "inače prema jugu)"),
    "sky_at_help": ("otvara nebesko tijelo po nazivu ili kataloškoj oznaci (Vega, Jupiter, Orion, "
                    "M31), uvećano tako da stane u prozor"),
    "sky_fov_help": ("koliko stupnjeva neba zauzima širina zaslona, od 6 do 236 (zadano 110; "
                     "uživo zumiraju + i -)"),
    "sky_culture_help": ("{choices}\nCrta zviježđa i imena zvijezda druge tradicije umjesto "
                         "IAU-ovih; c ih izmjenjuje uživo. Zadano: vlastito nebo vašeg jezika, "
                         "ako ga ima; 'linecast culture' sprema odabir"),

    "radar_metric_help": ("metričke jedinice: Celzijevi stupnjevi, km/h (m/s u jezicima koji ih "
                          "koriste), kilometri"),
    "radar_imperial_help": "imperijalne jedinice: Fahrenheitovi stupnjevi, mph, milje",
    "radar_zoom_help": "koliko stupnjeva geografske širine stane od vrha do dna (zadano 6)",
    "radar_theme_help": ("{choices}\nLjestvica boja kojom se crtaju kiša i snijeg; t je bira "
                         "uživo. Zadano: terminal, ljestvica iz vlastite palete vašeg terminala"),
    "radar_layer_help": ("{choices}\nŠto karta prikazuje: kišu i snijeg s radara ili satelitski "
                         "mozaik oblaka po satima; S ih izmjenjuje uživo. Zadano: radar"),
    "radar_layers_help": ("{choices}\nDodaci: temperatura kao nijansa i vjetar kao strelice; 1 i "
                          "2 ih uključuju i isključuju uživo. Zadano: ništa"),
    "radar_source_help": ("librewxr, rainviewer ili iem (NEXRAD, samo SAD): jedan izvor snimki "
                          "umjesto onoga odabranog za mjesto, za usporedbu onoga što svaki "
                          "prikazuje"),

    "maps_metric_help": "metričke jedinice: kilometri i metri",
    "maps_imperial_help": "imperijalne jedinice: milje i stope",
    "maps_no_text_help": "skriva zaglavlje i podnožje (t prebacuje; f upravlja oznakama)",
    # The default is the value as typed, with its point
    "maps_zoom_help": ("koliko stupnjeva geografske širine stane od vrha do dna (zadano 0.05 u "
                       "karti ulica, 4 u reljefu)"),
    # The choices' names in brackets, where the English names them in its
    # own words
    "maps_view_help": ("karta ulica (street), reljef (terrain) ili now: reljefni globus s dnevnim "
                       "svjetlom i oblacima, koji se polako okreće, sa skrivenim tekstom i "
                       "oznakama (t, f, razmaknica prebacuju). Zadano: street"),
    "maps_to_help": "ruta do mjesta ili 'lat,lng' od polazišta",
    "maps_from_help": "ruta od mjesta ili 'lat,lng' (zadano: vaša lokacija)",
    "maps_profile_help": "{choices}: način putovanja na ruti (zadano car)",

    "completion_description": ("Ispisuje skriptu za dovršavanje naredbi u ljusci, za sve "
                               "naredbe, opcije i kratke nazive"),
    "completion_epilog": ("Bash i zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: spremite skriptu u "
                          "~/.config/nushell/completions i učitajte je naredbom `use` iz "
                          "config.nu; obuhvaća kratke nazive koje je `linecast link` dotad "
                          "stvorio."),
    "completion_shell_help": "bash, zsh, fish ili nu (nushell)",
    "completion_unknown_shell": "linecast completion: nepoznata ljuska '{shell}'",
    "completion_shells": "Očekuje se jedna od: {shells}",

    "link_description": "Stvara (ili uklanja) kratke naredbe kao poveznice na linecast",
    "link_dir_help": "kamo staviti poveznice (zadano: uz linecast)",
    "link_remove_help": "uklanja poveznice koje je stvorila ova naredba",
    "link_in": "u direktoriju {directory}:",
    "link_linked": "{name}: poveznica na linecast",
    "link_copied": "{name}: kopija programa linecast",
    "link_kept": "već povezano: {names}",
    "link_refused": ("{name}: ovdje je instalirano nešto drugo, ostavljeno netaknuto (umjesto toga "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "Direktorij {directory} nije u varijabli PATH.",
    "link_removed": "uklonjeno: {names}",
    "link_none_removed": "nema ničega za uklanjanje",
    "link_not_ours": "{name}: nije poveznica na linecast, ostavljeno netaknuto",
    "link_no_binary": ("linecast link treba instalirani program linecast; pokrenite ga kao "
                       "`linecast link`, a ne preko python -m."),
    "link_not_a_directory": "{directory} nije direktorij.",
    "link_cannot_write": ("U direktorij {directory} nije moguće pisati: {reason}. --dir stavlja "
                          "poveznice u vaš vlastiti direktorij iz varijable PATH, primjerice "
                          "~/.local/bin."),

    "unknown_command": "linecast: nepoznata naredba '{command}'",
    "did_you_mean": "Jeste li mislili '{command}'?",
    "run_help": "Za upute pokrenite 'linecast --help'.",
    "place_not_found": "Nema mjesta koja odgovaraju upitu „{query}”.",
    "place_off_planet": ("„{query}” nije na Zemlji: geografska širina ide od -90 do 90, a duljina "
                         "od -180 do 180."),
    "search_failed": "Pretraživanje nije uspjelo: {error}",
    "location_unknown": "Lokacija se nije mogla utvrditi.",
    "weather_unavailable": "Meteorološki podaci se nisu mogli dohvatiti.",
    "search_usage_flag": "Uporaba: {prog} --location LAT,LNG",
    "search_usage_or": "    ili: linecast location set LAT,LNG",
    "search_usage": "Uporaba: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: neispravan profil '{profile}' — odaberite {choices}",
    "maps_geocoder_unreachable": "maps: geokoder nije dostupan za {flag}",
    "radar_unknown_theme": "Nepoznata tema radara „{theme}”. Teme: {themes}.",
    "radar_unknown_layers": "Nepoznat sloj radara u „{layers}”. Slojevi: temp, wind.",
    "radar_unknown_layer": "Nepoznat sloj radara. Slojevi: radar, satellite.",
    "radar_unknown_source": "Nepoznat izvor radara. Izvori: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "nije smjer: {text}",
    "sky_not_found": "na nebu nema ničega pod nazivom {name}",
    # {near} in quotation marks, so it stands in the nominative
    "sky_not_found_near": "na nebu nema ničega pod nazivom {name}; jeste li mislili „{near}”?",
    "tides_no_station_matching": ("Nema postaja koje odgovaraju upitu „{query}”. Najbliže "
                                  "postaje ispisuje `linecast tides --nearby`."),
    "tides_location_unknown": "Nije se mogla utvrditi lokacija za traženje mareografske postaje.",
    "tides_no_station": ("Unutar 100 nautičkih milja nema mareografske postaje, a globalni model "
                         "mijena ovdje nema pokrivenost (unutrašnjost?)."),
    "tides_no_station_try": ("Pokušajte `linecast tides --nearby` za popis najbližih postaja ili "
                             "`linecast tides --station <id ili naziv>`."),
    "tides_tidecheck_hint": ("Za više postaja postavite LINECAST_TIDECHECK_KEY (besplatno na "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} nije dostupan za postaju {station}: ovaj izvor nema "
                               "cjelogodišnje prognoze; pokušajte --month"),
    "tides_nearest": "Najbliže mareografske postaje:",
    # The count stands without a noun, which would have to agree with it
    "tides_more_stations": "... i još {n}",
    "tides_station_hint": "Jednu od njih prikazuje `linecast tides --station <id ili naziv>`.",
    "tidecheck_used": "TideCheck: danas (UTC) iskorišteno {used} od {limit} besplatnih zahtjeva",
    "tidecheck_spent": ("TideCheck: danas (UTC) iskorišteni su svi besplatni zahtjevi ({limit}); do "
                        "obnove samo spremljeni rezultati"),
    # The count after a colon, so the participle need not agree with it
    "tidecheck_sent": "TideCheck: zahtjevi poslani danas (UTC): {used}",

    "doctor_description": ("Prikazuje gdje linecast drži svoje datoteke, što vidi od terminala i "
                           "koji pružatelji odgovaraju"),
    "doctor_offline_help": "preskače provjeru pružatelja",
    "doctor_json_help": "isto izvješće kao jedan JSON objekt, za prijave pogrešaka",

    "setting_fixed": "spremljeno",
    "setting_overridden": "{source} nadjačava spremljenu postavku ({saved}).",
    "setting_run_to_fix": "Za stalnu postavku pokrenite {commands}.",
    "setting_run_to_fix_one": "Za stalnu postavku jedne od mogućnosti pokrenite {commands}.",
    "setting_run_auto_default": "Pokrenite '{command}' za povratak na zadano.",
    "setting_run_auto_again": "Pokrenite '{command}' da bi se postavka ponovno ravnala prema jeziku.",
    "setting_run_auto_instead": ("Pokrenite '{command}' da bi se postavka umjesto toga ravnala "
                                 "prema jeziku."),
    "setting_help_show": "prikazuje trenutačnu postavku {name} (zadano)",
    "setting_help_auto_language": "briše spremljenu postavku i ravna se prema jeziku",
    "config_unsaved": "Postavke se nisu mogle spremiti u {path}: {reason}",
    "config_unreadable": "nije je moguće pročitati ({error}); ispravite je ili uklonite pa pokušajte ponovno",
    "config_not_object": "ne sadrži JSON objekt; ispravite je ili uklonite pa pokušajte ponovno",

    "location_description": ("Prikazuje ili postavlja stalno mjesto koje ima prednost pred "
                             "geolokacijom po IP adresi"),
    "location_help_set": "sprema stalno mjesto",
    "location_help_place": "naziv mjesta ili 'lat,lng'",
    "location_help_auto": "briše stalno mjesto i koristi geolokaciju po IP adresi",
    "location_help_search": "ispisuje mjesta koja odgovaraju upitu",
    "location_help_query": "dio naziva mjesta",
    "location_auto_tag": "auto (geolokacija po IP adresi)",
    "location_run_auto": "Pokrenite 'linecast location auto' za povratak na geolokaciju po IP adresi.",
    "location_set": "Mjesto postavljeno: {label} ({latlng})",
    "location_auto": "Mjesto postavljeno na auto (geolokacija po IP adresi)",

    "language_description": "Prikazuje ili postavlja jezik kojim linecast govori",
    "language_help_action": ("prikazuje trenutačni jezik (zadano), sprema kod jezika ili auto za "
                             "praćenje jezika terminala"),
    "language_epilog": ("Jezici: {codes}; regionalne varijante {variants}. Radi i naziv lokalnih "
                        "postavki (zh-TW je zh-Hant, pt_BR je pt), a drugi dvoslovni kod čuva se "
                        "za pružatelje koji objavljuju na tom jeziku (primjerice indijska "
                        "upozorenja), dok ostatak ostaje na engleskom."),
    "language_invalid": "'{value}' nije kod jezika; odaberite jedan od: {codes}",
    "language_unspoken": "jezik koji linecast ne govori, pa engleski, osim gdje ga ima pružatelj",
    "language_default": "zadano",
    "language_pick": "Pokrenite 'linecast language <code>' i odaberite jedan od jezika:",
    "language_variants": "ili regionalnu varijantu:",
    "language_run_auto": "Pokrenite 'linecast language auto' za praćenje jezika terminala.",
    "language_set": "Jezik postavljen: {code} ({name})",
    "language_auto_locale": "Jezik postavljen na auto ({code} {name}, iz {source})",
    "language_auto_english": "Jezik postavljen na auto (engleski)",

    "units_description": "Prikazuje ili postavlja željene mjerne jedinice",
    "units_help_metric": "Celzijevi stupnjevi, km/h (u nekim jezicima m/s), mm i metri posvuda",
    "units_help_imperial": "Fahrenheitovi stupnjevi, mph, inči i stope posvuda",
    "units_help_auto": "briše spremljene jedinice i koristi jedinice vaše zemlje",
    "units_auto_unknown": "auto: zemlja nepoznata, pa metričke",
    "units_set_metric": "Jedinice postavljene na metričke (Celzijevi stupnjevi, km/h ili m/s, mm, metri)",
    "units_set_imperial": "Jedinice postavljene na imperijalne (Fahrenheitovi stupnjevi, mph, inči, stope)",
    "units_auto": "Jedinice postavljene na auto (metričke; u SAD-u imperijalne)",

    "wind_description": "Prikazuje ili postavlja jedinicu brzine vjetra u prognozi i na radaru",
    "wind_help_kmh": "kilometri na sat, neovisno o ostalim jedinicama",
    "wind_help_ms": "metri u sekundi, neovisno o ostalim jedinicama",
    "wind_help_mph": "milje na sat, neovisno o ostalim jedinicama",
    "wind_help_kn": "čvorovi, neovisno o ostalim jedinicama",
    "wind_help_auto": "briše spremljenu jedinicu vjetra i ravna se prema jedinicama i jeziku",
    # {units} is the choice as typed, metric or imperial
    "wind_auto_tag": "auto: jedinice {units}, {code}",
    "wind_set": "Brzina vjetra postavljena na {unit}",
    "wind_auto": "Brzina vjetra postavljena na auto (ravna se prema jedinicama i jeziku)",

    "clock_description": "Prikazuje ili postavlja željeni prikaz vremena (12-satni ili 24-satni)",
    "clock_help_12": "12-satni prikaz posvuda",
    "clock_help_24": "24-satni prikaz posvuda",
    "clock_help_auto": "briše spremljeni prikaz i koristi onaj vaše zemlje",
    "clock_value": "{n}-satni",
    "clock_auto_unknown": "auto: zemlja nepoznata, pa 24-satni",
    "clock_set": "Prikaz vremena postavljen na {n}-satni",
    "clock_auto": "Prikaz vremena postavljen na auto (ravna se prema zemlji)",

    "week_description": "Prikazuje ili postavlja dan kojim počinje tjedan u kalendaru mijena",
    "week_help_monday": "tjedan posvuda počinje ponedjeljkom",
    "week_help_sunday": "tjedan posvuda počinje nedjeljom",
    "week_help_saturday": "tjedan posvuda počinje subotom",
    "week_help_auto": "briše spremljeni početak tjedna i koristi običaj vaše zemlje",
    "week_auto_unknown": "auto: zemlja nepoznata, pa monday",
    "week_set": "Početak tjedna postavljen na {week}",
    "week_auto": "Početak tjedna postavljen na auto (ravna se prema zemlji)",

    "dewpoint_description": "Prikazuje ili postavlja crtu rosišta na grafu po satima",
    "dewpoint_help_off": "bez crte rosišta na grafu po satima",
    "dewpoint_help_on": "rosište kao blijeda crta iza satne krivulje temperature",
    "dewpoint_help_auto": "briše spremljenu postavku (zadano je off)",
    "dewpoint_set": "Crta rosišta postavljena na {value}",
    "dewpoint_auto": "Crta rosišta postavljena na auto (zadano je off)",

    "dates_description": "Prikazuje ili postavlja kalendar u kojem se pišu datumi",
    "dates_help_gregorian": "gregorijanski datumi u svim jezicima",
    "dates_help_solar_hijri": "datumi solarnog hidžretskog kalendara, građanskog kalendara Irana, u svim jezicima",
    "dates_auto_tag": "auto: solar-hijri uz --lang fa, inače gregorian",
    "dates_set": "Datumi postavljeni na kalendar {choice} u svim jezicima",
    "dates_auto": "Datumi postavljeni na auto (solar-hijri uz --lang fa, inače gregorian)",

    "digits_description": "Prikazuje ili postavlja znamenke kojima se pišu brojevi",
    "digits_help_latin": "0-9 u svim jezicima",
    "digits_help_native": ("vlastite znamenke jezika (perzijske ۰-۹ na perzijskom); jezici bez "
                           "vlastitih znamenaka nisu obuhvaćeni"),
    "digits_auto_tag": "auto: vlastite znamenke jezika gdje ih ima, inače 0-9",
    "digits_set_latin": "Znamenke postavljene na 0-9 u svim jezicima",
    "digits_set_native": "Znamenke postavljene na vlastite znamenke svakog jezika, gdje ih ima",
    "digits_auto": "Znamenke postavljene na auto (vlastite znamenke jezika gdje ih ima, inače 0-9)",

    "icons_description": "Prikazuje ili postavlja željeni skup ikona",
    "icons_help_nerd": "glifovi Nerd Font posvuda (vaš font mora biti Nerd Font)",
    "icons_help_emoji": "standardni emoji posvuda",
    "icons_help_plain": "običan Unicode posvuda",
    "icons_help_auto": "briše spremljene ikone i otkriva ih prema terminalu",
    "icons_detected": "Otkriveno prema terminalu; preusmjereni izlaz uvijek je plain.",
    "icons_set_nerd": "Ikone postavljene na nerd (glifovi Nerd Font)",
    "icons_set_emoji": "Ikone postavljene na emoji (standardni emoji)",
    "icons_set_plain": "Ikone postavljene na plain (običan Unicode)",
    "icons_auto": "Ikone postavljene na auto (otkriveno prema terminalu)",

    "calendar_description": "Prikazuje ili postavlja tradicionalni kalendar uz Mjesec",
    "calendar_help_chinese": "农历 — mjeseci od mlađaka po UTC+8",
    "calendar_help_japanese": "旧暦 — ista pravila po UTC+9",
    "calendar_help_korean": "음력 — ista pravila po UTC+9",
    "calendar_help_vietnamese": "âm lịch — ista pravila po UTC+7",
    "calendar_help_thai": "จันทรคติไทย — računanje Suriyayart, s วันพระ i blagdanima",
    # A place after "nad" would decline; its kind stands before it, so
    # the name stays as it is
    "calendar_help_hawaiian": ("Kaulana Mahina — noći brojene od prvog vidljivog srpa nad "
                               "otočjem Hawaiʻi"),
    "calendar_help_samoan": ("American Samoa — noći brojene od prvog vidljivog srpa nad gradom "
                             "Pago Pago"),
    "calendar_help_chamorro": "Guam — noći brojene od prvog vidljivog srpa nad gradom Hagåtña",
    "calendar_help_refaluwasch": "CNMI — iste noći, imena na jezicima CHamoru i Refaluwasch zajedno",
    "calendar_help_islamic": ("Umm al-Qura — hidžretski datum po građanskom pravilu Saudijske "
                              "Arabije, s ramazanom, bajramima i ostalim blagdanima"),
    # Its own name, as the other calendars' lines open with theirs; the
    # holidays' names after "blagdani", so they stay as they are
    "calendar_help_hebrew": ("Židovski kalendar — datum po stalnom kalendaru, s blagdanima Roš "
                             "hašana, Pesah i ostalima"),
    "calendar_help_icelandic": ("Misseristal — tjedni ljeta i zime staroga islandskog kalendara, "
                                "njegovi mjeseci od Harpa do Einmánuður te imenovani dani i lune"),
    "calendar_help_almanac": "Old Farmer's Almanac — vrtlarenje po Mjesecu i solunarna razdoblja",
    "calendar_help_none": "bez redaka kalendara, neovisno o jeziku",
    "calendar_help_auto": "briše spremljeni kalendar i ravna se prema jeziku",
    "calendar_natural": ("chinese uz --lang zh, japanese uz ja, korean uz ko, vietnamese uz vi, "
                         "thai uz th, islamic uz fa ili ar, hebrew uz he, icelandic uz is; inače "
                         "none"),
    "calendar_set_none": "Kalendar isključen; uz Mjesec ostaju samo retci mijene",
    "calendar_set_lunisolar": ("Kalendar postavljen na {choice}: uz Mjesec se prikazuju lunarni "
                               "datum, solarni termin i sljedeći blagdan u svim jezicima"),
    "calendar_set_hawaiian": ("Kalendar postavljen na {choice}: uz Mjesec se imenuje svaka noć — "
                              "pō mahina, njezin anahulu i savjet — u svim jezicima"),
    "calendar_set_samoan": ("Kalendar postavljen na {choice}: uz Mjesec se imenuje svaka noć po "
                            "lunarnom kalendaru Američke Samoe — od Masina Fou do Masina Maunā — "
                            "u svim jezicima"),
    "calendar_set_chamorro": ("Kalendar postavljen na {choice}: uz Mjesec se imenuje svaka noć po "
                              "lunarnom kalendaru Guama — od Sinahen Håcha do Sinahi — u svim "
                              "jezicima"),
    "calendar_set_refaluwasch": ("Kalendar postavljen na {choice}: uz Mjesec se imenuje svaka noć "
                                 "po lunarnom kalendaru CNMI-ja, ime na jeziku CHamoru uz ime na "
                                 "jeziku Refaluwasch, u svim jezicima"),
    "calendar_set_islamic": ("Kalendar postavljen na {choice}: uz Mjesec se prikazuju hidžretski "
                             "datum po kalendaru Umm al-Qura, sljedeći mjesec i sljedeći blagdan "
                             "u svim jezicima"),
    "calendar_set_hebrew": ("Kalendar postavljen na {choice}: uz Mjesec se prikazuju židovski "
                            "datum, sljedeći mjesec i sljedeći blagdan u svim jezicima"),
    "calendar_set_icelandic": ("Kalendar postavljen na {choice}: uz Mjesec se prikazuju tjedan "
                               "ljeta ili zime, mjesec te imenovani dani i lune staroga "
                               "islandskog kalendara u svim jezicima"),
    "calendar_set_thai": ("Kalendar postavljen na {choice}: uz Mjesec se prikazuju lunarni datum, "
                          "sljedeći วันพระ i sljedeći blagdan u svim jezicima"),
    "calendar_set_almanac": ("Kalendar postavljen na {choice}: uz Mjesec se prikazuju vrtlarsko "
                             "pravilo iz Old Farmer's Almanac i dnevna solunarna razdoblja u svim "
                             "jezicima"),
    "calendar_auto": ("Kalendar postavljen na auto (chinese uz --lang zh, japanese uz ja, korean "
                      "uz ko, vietnamese uz vi, thai uz th, islamic uz fa ili ar, hebrew uz he, "
                      "icelandic uz is; inače none)"),

    # The prayers keep the names the sunshine view shows (Fajr, Asr,
    # Isha), and the schools and authorities theirs (Hanafi, Shafi'i,
    # Magen Avraham)
    "hours_description": "Prikazuje ili postavlja sustav sati u kojima sunshine čita dan",
    "hours_help_halachic": ("zmanim po Gr\"a: od izlaska do zalaska Sunca dvanaest sati, s "
                            "oznakama dana"),
    "hours_help_halachic_mga": ("zmanim po Magen Avraham: od alot do tzeit, sedamdeset dvije "
                                "minute sa svake strane"),
    "hours_help_roman": "dvanaest horae danju, četiri vigiliae noću",
    "hours_help_japanese": "不定時法 — šest koku dana i šest noći, po zvonima razdoblja Edo",
    "hours_help_islamic": ("molitvena vremena, od Fajr do Isha, po konvenciji zemlje, i post u "
                           "ramazanu"),
    "hours_help_islamic_hanafi": "isto, s Asr po školi Hanafi",
    "hours_help_islamic_shafii": "isto, s Asr po školi Shafi'i",
    "hours_help_method": "konvencija {name}",
    "hours_help_swahili": ("svahilsko vrijeme: saa 1 asubuhi u sedam ujutro, saa 1 usiku u sedam "
                           "navečer"),
    "hours_help_none": "bez sati, neovisno o jeziku",
    "hours_help_auto": "briše spremljene sate i ravna se prema jeziku",
    "hours_natural": "swahili uz --lang sw, inače none",
    "hours_run_to_choose": "Za čitanje dana u jednom od njih pokrenite {commands}.",
    "hours_run_auto": "Pokrenite '{command}' za brisanje postavke.",
    "hours_set_none": "Sati isključeni; sunshine zadržava građansko vrijeme",
    "hours_set_halachic": ("Sati postavljeni na {choice}: sunshine čita dan u zmanim po Gr\"a: "
                           "dvanaest sati od izlaska do zalaska Sunca i oznake dana od alot do "
                           "tzeit"),
    "hours_set_halachic_mga": ("Sati postavljeni na {choice}: sunshine čita dan u zmanim po Magen "
                               "Avraham: dvanaest sati od alot do tzeit, sedamdeset dvije minute "
                               "prije izlaska i poslije zalaska Sunca"),
    "hours_set_roman": ("Sati postavljeni na {choice}: sunshine čita dan u dvanaest horae dana i "
                        "četiri vigiliae noći"),
    "hours_set_japanese": ("Sati postavljeni na {choice}: sunshine čita dan u šest koku dana i "
                           "noći, od 明六つ do 暮六つ, kako su ih otkucavala zvona razdoblja Edo"),
    "hours_set_islamic": ("Sati postavljeni na {choice}: sunshine dijeli dan molitvenim vremenima, "
                          "od Fajr do Isha, po konvenciji zemlje, i prikazuje post u ramazanu"),
    "hours_set_swahili": ("Sati postavljeni na {choice}: sunshine čita dan u svahilskom vremenu: "
                          "dvanaest sati od šest ujutro i dvanaest od šest navečer, saa 1 asubuhi "
                          "u sedam"),
    "hours_set_islamic_hanafi": ("Sati postavljeni na {choice}: sunshine dijeli dan molitvenim "
                                 "vremenima s kasnijim Asr škole Hanafi"),
    "hours_set_islamic_shafii": ("Sati postavljeni na {choice}: sunshine dijeli dan molitvenim "
                                 "vremenima s Asr škole Shafi'i, neovisno o zemlji"),
    "hours_set_method": ("Sati postavljeni na {choice}: sunshine dijeli dan molitvenim vremenima "
                         "po konvenciji {name}, neovisno o zemlji"),
    "hours_auto": "Sati postavljeni na auto (swahili uz --lang sw, inače none)",

    "culture_description": ("Prikazuje ili postavlja nebesku tradiciju koju crta naredba sky: čija "
                            "zviježđa i imena zvijezda koristi"),
    "culture_help_none": "nebo IAU-a, neovisno o jeziku",
    "culture_help_auto": "briše spremljenu tradiciju i ravna se prema jeziku",
    "culture_natural": "chinese uz --lang zh; inače nebo IAU-a",
    "culture_run_to_fix": ("Za stalnu postavku jedne od njih pokrenite 'linecast culture NAME'; "
                           "popis ispisuje 'linecast culture --help'."),
    "culture_set_none": "Tradicija isključena; nebo zadržava zviježđa i imena IAU-a",
    # {title} is SKY_CULTURES's adjective, which agrees with "tradicija";
    # it stands in brackets so nothing else need agree with it
    "culture_set": ("Tradicija postavljena na {choice} ({title}): nebo crta njezina zviježđa i "
                    "imena zvijezda u svim jezicima"),
    "culture_auto": "Tradicija postavljena na auto (chinese uz --lang zh; inače nebo IAU-a)",
}


DOCTOR = {
    "paths": "putanje",
    "terminal": "terminal",
    "preferences": "postavke",
    "environment": "okruženje",
    "providers": "pružatelji",
    "version": "verzija",
    "platform": "platforma",
    "install": "instalacija",
    "settings": "postavke",
    "cache": "predmemorija",
    "map_tiles": "pločice karata",
    "color": "boje",
    "size": "veličina",
    "icons": "ikone",
    "glyph_check": "provjera glifova",
    "glyph_width": "širina glifova",
    "theme": "tema",
    "right_to_left": "zdesna nalijevo",
    "script_check": "provjera pisma",
    "units": "jedinice",
    "wind": "vjetar",
    "clock": "sat",
    "dewpoint": "rosište",
    "week": "tjedan",
    "dates": "datumi",
    "digits": "znamenke",
    "location": "lokacija",
    "language": "jezik",
    "calendar": "kalendar",
    "culture": "tradicija",
    "hours": "sati",
    "install_temporary": "privremena (get.sh); `pip install linecast` je zadržava",
    "settings_exists": "postoji; {keys}",
    "settings_ignored": "{name} (zanemareno)",
    "settings_no_keys": "bez ključeva",
    "not_created": "još nije stvoreno",
    # One file and five or more read "datoteka", two to four "datoteke"
    "cache_exists": "postoji; {count} datoteka, {size}",
    "cache_exists_few": "postoji; {count} datoteke, {size}",
    "more_than": "više od {count}",
    "cache_writable": "dopušteno pisanje",
    "cache_not_writable": "pisanje NIJE dopušteno ({reason})",
    "map_tiles_size": "od toga {size} (najviše {cap}, čisti se kad se pokrene maps)",
    "cache_legacy": "starija lokacija; ~/Library/Caches/linecast preuzima ulogu kad se ova ukloni",
    "size_unknown": "nepoznata (nije terminal)",
    "unset": "nije postavljeno",
    "set": "postavljeno",
    "not_tty": "stdout nije tty",
    "theme_classic": "stalna paleta (--classic-colors)",
    "theme_probed": "paleta terminala (provjereno upitom)",
    "theme_not_tty": "stalna paleta (bez upita: stdout nije tty)",
    "theme_no_answer": "stalna paleta (terminal nije odgovorio na upit)",
    "theme_tmux": "unutar {name}; prosljeđivanje palete terminala traži tmux 3.6 ili noviji",
    "icons_nerd": "nerd font (ovaj terminal sadrži glifove)",
    "icons_emoji": ("emoji (interaktivni terminal; ako je vaš font Nerd Font, pokrenite 'linecast "
                    "icons nerd')"),
    "icons_plain_not_tty": "plain (stdout nije tty)",
    "icons_plain_console": ("plain (za ovu konzolu nije poznato da crta emoji; skup bira "
                            "'linecast icons')"),
    "glyphs_measured": "vlastiti odgovori ovog terminala",
    "glyphs_assumed": "pretpostavljeno; terminal nije odgovorio na upit",
    "bidi_off": "bez slaganja (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminal (LINECAST_BIDI=terminal) slaže svaki dio i spaja slova, a "
                          "linecast ih raspoređuje"),
    "bidi_terminal_known": "{terminal} slaže svaki dio i spaja slova, a linecast ih raspoređuje",
    "bidi_misplaces": ("{terminal} crta ono što slijedi tekst zdesna nalijevo predaleko udesno, "
                       "što linecast ne može ispraviti: za perzijski, arapski ili hebrejski "
                       "koristite drugi terminal"),
    "bidi_reads_backwards": ("ako se perzijski, arapski ili hebrejski čita unatrag, vlastito "
                             "dvosmjerno iscrtavanje terminala je isključeno: postavite "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast slaže i spaja slova te traži od terminala da ih nacrta kako su "
                      "poslana"),
    "bidi_tmux": ("unutar tmuxa zahtjev stiže do vanjskog terminala samo uz 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "mijene {units} ({source})",
    "location_auto": "auto (geolokacija po IP adresi)",
    "nothing_set": "ništa nije postavljeno",
    "providers_skipped": "preskočeno (--offline)",
}
