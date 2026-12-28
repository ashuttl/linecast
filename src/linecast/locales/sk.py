"""Slovak.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

The forecast prose follows the wording of the Slovak Hydrometeorological
Institute (SHMÚ): jasno, polojasno, oblačno, zamračené; mrholenie, dážď,
sneženie, prehánky, búrky; ráno, dopoludnia, popoludní, večer, v noci.
"""


LANGUAGE_NAME = "Slovenčina"


SETTINGS = {
    "decimal": ",",
    # Unlike Czech, Slovak spaces the sign whether it stands for the
    # noun or the adjective: "40 %", "40 % roztok" (STN 01 6910).
    "percent": "{n}\u00a0%",
    # CLDR's Slovak rule is the Czech one: 1, then 2 to 4, then the rest.
    "plural": "czech",
    # SHMÚ gives the wind in metres per second, with km/h in brackets:
    # "slabý vietor do 5 m/s (20 km/h)".
    "metric_wind": "m/s",
}


DAY_NAMES = ["po", "ut", "st", "št", "pi", "so", "ne"]


FULL_DAY_NAMES = ["pondelok", "utorok", "streda", "štvrtok", "piatok", "sobota", "nedeľa"]


# The nominative abbreviations, as CLDR's stand-alone forms have them
MONTHS = ["jan", "feb", "mar", "apr", "máj", "jún",
          "júl", "aug", "sep", "okt", "nov", "dec"]
FULL_MONTHS = ["január", "február", "marec", "apríl", "máj", "jún",
               "júl", "august", "september", "október", "november", "december"]


# Slovak transcribes Persian as it does in Nourúz, Mehregán and Jaldá,
# the forms Slovak Wikipedia uses; the months are lower-cased, as Slovak
# writes every month's name
SOLAR_HIJRI_MONTHS = {
    "farvardin": "farvardín",
    "ordibehesht": "ordíbehešt",
    "khordad": "chordád",
    "tir": "tír",
    "mordad": "mordád",
    "shahrivar": "šahrívar",
    "mehr": "mehr",
    "aban": "ábán",
    "azar": "ázar",
    "dey": "dej",
    "bahman": "bahman",
    "esfand": "esfand",
    # Inside a date the month is in the genitive, as with the Islamic
    # and Hebrew months; dej is left as it is
    "farvardin_in_date": "farvardínu",
    "ordibehesht_in_date": "ordíbeheštu",
    "khordad_in_date": "chordádu",
    "tir_in_date": "tíru",
    "mordad_in_date": "mordádu",
    "shahrivar_in_date": "šahrívaru",
    "mehr_in_date": "mehru",
    "aban_in_date": "ábánu",
    "azar_in_date": "ázaru",
    "bahman_in_date": "bahmanu",
    "esfand_in_date": "esfandu",
}


MONTH_DAY = "{day}. {month}"


MOON_PHASES = ["Nov", "Dorastajúci kosák", "Prvá štvrť", "Dorastajúci Mesiac",
               "Spln", "Ubúdajúci Mesiac", "Posledná štvrť", "Ubúdajúci kosák"]


# Commands in the infinitive, as Slovak software labels them
HELP = {
    "settings": "nastavenia",
    "save_settings": "Uložiť zmeny",
    "unsaved": "neuložené",
    "saved": "uložené",
    "settings_saved": "Uložené ako predvolené.",
    "hint_colors": "farby",
    "hint_mode": "režim",
    "hint_view": "prepnúť zobrazenie",
    "weather_views": "predpoveď / mesiac / rok",
    "month_colors": "teplota / odchýlka od priemeru",
    "history_refresh": "obnoviť hodinovú históriu",
    "hint_help": "pomocník",
    "key_wheel": "koliesko",
    "key_space": "medzerník",
    # Microsoft's Slovak for hovering is "ukázať" (myšou na)
    "key_hover": "ukázanie",
    "key_click": "kliknutie",
    "key_drag": "ťahanie",
    "key_enter": "enter",
    "forecast": "prechádzať predpoveď",
    "now": "späť na súčasnosť",
    "alert": "prečítať výstrahu",
    "radar_hover": "prečítať výstrahy, teplotu a vietor",
    "browser": "otvoriť výstrahu v prehliadači",
    "refresh": "obnoviť predpoveď",
    "time30": "posunúť čas o 30 minút",
    "time15": "posunúť čas o 15 minút",
    "year": "zobrazenie dňa / roka",
    "bar_colors": "farby stĺpcov",
    "sun_times": "časy východu a západu slnka",
    "turn_moon": "otočiť Mesiac",
    "hide_text": "skryť / zobraziť text",
    "calendar": "kotúč / kalendár",
    "months": "o mesiac dopredu alebo dozadu",
    "years": "o rok dopredu alebo dozadu",
    "days": "o deň dopredu alebo dozadu",
    "ends": "začiatok / koniec",
    "tide_views": "zobrazenie dňa / mesiaca / roka / zloženia",
    "tide_views_no_year": "zobrazenie dňa / mesiaca",
    "tide_times": "hladina v tú hodinu",
    "moon_times": "fáza a časy východu / západu",
    "day": "otvoriť deň v zobrazení kotúča",
    "look": "rozhliadnuť sa",
    "target": "k cieľu; znova k času východu",
    "figures": "obrazce / názvy súhvezdí",
    "cultures": "tradície oblohy",
    "calendars": "tradičné kalendáre",
    "play_time": "chod času: hodina / deň / týždeň za sekundu",
    "compass": "pohľad na S, SV, V, JV, J, JZ, Z, SZ",
    "zenith": "pohľad priamo nahor",
    "moon": "pohľad na Mesiac, keď je nad obzorom",
    "frames": "krokovať snímky a pozastaviť",
    "play": "prehrať / pozastaviť (pauza vráti na súčasnosť)",
    "temperature": "vrstva teploty",
    "wind": "vrstva vetra",
    "alerts": "vrstva výstrah",
    "theme": "zvoliť motív",
    "satellite": "radar / družica",
    "help_title": "klávesy",
    "help_close": "esc zavrieť",
    "help_pan": "posunúť",
    "help_hover": "identifikovať",
    "help_zoom": "priblížiť / oddialiť",
    "help_search": "hľadať",
    "help_keys": "tento zoznam",
    "help_quit": "ukončiť",
}


WEATHER = {
    "month_temperature": "Hodinová teplota",
    "month_departure": "Odchýlka od hodinového priemeru {span}",
    "month_from_average": "{value} od priemeru",
    "month_at_average": "priemer",
    "month_estimate": "Nedávny modelový odhad",
    "month_repeat": "Opakovaná hodina: priemer oboch hodnôt",
    "month_small": "Tento pohľad vyžaduje aspoň {cols} stĺpcov a {rows} riadkov.",
    "month_loading": "Načítava sa hodinová história…",
    "month_unavailable": "Hodinová história nie je dostupná.",
    "month_partial": "Časť hodinovej histórie nie je dostupná.",
    "month_average": "Priemer: rovnaká hodina, dátumy do siedmich dní, desať rokov.",
    "month_rows": "Dva dni na riadok v nízkych termináloch; ukázaním zobrazíte oba.",
    "month_missing": "Chýbajúce hodiny zostávajú prázdne; opakované sa priemerujú.",
    "month_extremes": "Pravý stĺpec: najnižšia a najvyššia hodinová hodnota každého riadka.",
    # A day of the month alone is an ordinal, with its full stop: "po 28."
    "day_of_month": "{d}.",
    "today": "Dnes",
    "today_short": "dnes",
    # "z {day}" would decline the weekday (zo stredy); the day sits
    # in brackets instead.
    "forecast_stale": "Táto predpoveď je zastaraná ({day}); novšiu sa nepodarilo získať.",
    "forecast_stale_at": "Táto predpoveď je zastaraná ({day}); novšiu sa o {time} nepodarilo získať.",
    "forecast_fetching": "Získava sa novšia predpoveď…",
    "loading": "Načítava sa",
    "alerts_unavailable": "Výstrahy sa nepodarilo overiť.",
    "alerts_stale": "Stav výstrah: {when}; novšie sa nepodarilo získať.",
    "retry_run": "Pre nový pokus spustite znova.",
    "retry_key": "Pre nový pokus stlačte r.",
    "credit_forecast": "Údaje o počasí: {source}",
    "credit_alerts": "Výstrahy: {source}",
    "credit_current": "Aktuálne počasie: {source}",
    # "na stanici {place}" would decline the station's name; it follows
    # a colon.
    "credit_observed": "Pozorované o {time}: {place}, {distance} odtiaľto",
    "metric_unit_sep": "\u00a0",
    "unit_kmh": "km/h",
    "unit_ms": "m/s",
    "unit_mph": "mph",
    "unit_mm": "mm",
    "unit_km": "km",
    "unit_mi": "mi",
    "unit_cm": "cm",
    "feels": "pocitovo",
    "wind": "Vietor",
    "gusts": "nárazy",
    "humidity": "Vlhkosť",
    "chance": "pravdepodobnosť {p}",
    # The kind of precipitation takes the genitive after
    # "pravdepodobnosť" and after an amount alike: dažďa, snehu.
    "chance_of": "pravdepodobnosť {what} {p}",
    "amount_between": "{amount} medzi {a} a {b}",
    "amount_all_day": "{amount} počas dňa",
    "cloud": "Oblačnosť {p}",
    # The adverb, which agrees with nothing: "najsilnejšie okolo 16:00"
    "heaviest_around": "najsilnejšie okolo {time}",
    "dew_pt": "Rosný bod",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    "until": "do {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    # One verb for cooler and colder alike, so no "_cold" forms
    "feels_humid": "Vysoká vlhkosť zvyšuje pocitovú teplotu",
    "feels_sun": "Slnko zvyšuje pocitovú teplotu",
    "feels_wind": "Vietor znižuje pocitovú teplotu",
    "feels_dry": "Suchý vzduch znižuje pocitovú teplotu",
    # The comparison agrees with "teplota", feminine; "o" takes the
    # accusative: o 1 stupeň, o 2 stupne, o 5 stupňov.
    "degrees": "{n}\u00a0stupňov",
    "degrees_one": "{n}\u00a0stupeň",
    "degrees_few": "{n}\u00a0stupne",
    "same_temp": "približne rovnaká ako {ref_day}",
    "bit_warmer": "o niečo vyššia ako {ref_day}",
    "bit_cooler": "o niečo nižšia ako {ref_day}",
    "warmer": "vyššia ako {ref_day}",
    "cooler": "nižšia ako {ref_day}",
    "much_warmer": "oveľa vyššia ako {ref_day}",
    "much_cooler": "oveľa nižšia ako {ref_day}",
    "warmer_by": "o {diff} vyššia ako {ref_day}",
    "cooler_by": "o {diff} nižšia ako {ref_day}",
    "today_subj": "Dnešná najvyššia teplota",
    "tomorrow_subj": "Zajtrajšia najvyššia teplota",
    "yesterday": "včerajšia",
    "today_ref": "dnešná",
    "will_be": "{subject} bude {comparison}",
    "will_be_then": "Najvyššia teplota bude {comparison}",
    "high_up_to": "{time} teplota vystúpi až na {temp}",
    "high_only_up_to": "{time} teplota vystúpi len na {temp}",
    "highs_warmer": "{day} sa oteplí",
    "highs_cooler": "{day} sa ochladí",
    "highs_much_warmer": "{day} sa výrazne oteplí",
    "highs_much_cooler": "{day} sa výrazne ochladí",
    "highs_then_cooler": "{change}, potom sa {then} opäť ochladí",
    "highs_then_warmer": "{change}, potom sa {then} opäť oteplí",
    # Precipitation line.  The verbs are in the future, which does not
    # mark gender, so only the plural nouns (prehánky, búrky, snehové
    # zrná) need a form of their own, "_pl".  What sets in comes last,
    # where Slovak puts new information: "Okolo 16:00 sa
    # pravdepodobne začne dážď", with the "sa" of a thing that begins
    # by itself.  A turn is "prejde do" and the genitive: "prejde do
    # dažďa".  After a turn, the end is of the precipitation, "zrážky
    # ustanú", as SHMÚ's "ustávanie zrážok".
    "ending": "{desc} ustane {time}",
    "ending_pl": "{desc} ustanú {time}",
    "continuing": "{desc} potrvá celý deň",
    "continuing_pl": "{desc} potrvajú celý deň",
    "ending_becoming": "{desc} {peak_time} prejde {peak_art} a zrážky ustanú {time}",
    "ending_becoming_pl": "{desc} {peak_time} prejdú {peak_art} a zrážky ustanú {time}",
    "continuing_becoming": "{desc} {peak_time} prejde {peak_art} a zrážky potrvajú celý deň",
    "continuing_becoming_pl": "{desc} {peak_time} prejdú {peak_art} a zrážky potrvajú celý deň",
    "starting": "{time} sa pravdepodobne začne {desc}",
    "starting_pl": "{time} sa pravdepodobne začnú {desc}",
    "starting_becoming": "{time} sa pravdepodobne začne {desc} a {peak_time} prejde {peak_art}",
    "starting_becoming_pl": "{time} sa pravdepodobne začnú {desc} a {peak_time} prejdú {peak_art}",
    # In a part of the day, the noun alone, as SHMÚ writes it: "Večer
    # pravdepodobne slabé mrholenie"
    "starting_span": "{time} pravdepodobne {desc}",
    "starting_span_becoming": "{time} pravdepodobne {desc}, {peak_time} {peak}",
    "starting_span_heavier": "{time} pravdepodobne {desc}, {peak_time} zosilnie",
    "starting_span_heavier_pl": "{time} pravdepodobne {desc}, {peak_time} zosilnejú",
    "starting_chance": "{time} možno {desc}",
    "starting_chance_becoming": "{time} možno {desc}, {peak_time} {peak}",
    "starting_chance_heavier": "{time} možno {desc}, {peak_time} môže zosilnieť",
    "starting_chance_heavier_pl": "{time} možno {desc}, {peak_time} môžu zosilnieť",
    "starting_sure": "{time} sa začne {desc}",
    "starting_sure_pl": "{time} sa začnú {desc}",
    "starting_sure_becoming": "{time} sa začne {desc} a {peak_time} prejde {peak_art}",
    "starting_sure_becoming_pl": "{time} sa začnú {desc} a {peak_time} prejdú {peak_art}",
    "starting_sure_heavier": "{time} sa začne {desc} a {peak_time} zosilnie",
    "starting_sure_heavier_pl": "{time} sa začnú {desc} a {peak_time} zosilnejú",
    "continuing_night": "{desc} potrvá celú noc",
    "continuing_night_pl": "{desc} potrvajú celú noc",
    "continuing_night_becoming": "{desc} {peak_time} prejde {peak_art} a zrážky potrvajú celú noc",
    "continuing_night_becoming_pl": "{desc} {peak_time} prejdú {peak_art} a zrážky potrvajú celú noc",
    "ending_heavier": "{desc} {peak_time} zosilnie a ustane {time}",
    "ending_heavier_pl": "{desc} {peak_time} zosilnejú a ustanú {time}",
    "continuing_heavier": "{desc} {peak_time} zosilnie a potrvá celý deň",
    "continuing_heavier_pl": "{desc} {peak_time} zosilnejú a potrvajú celý deň",
    "continuing_night_heavier": "{desc} {peak_time} zosilnie a potrvá celú noc",
    "continuing_night_heavier_pl": "{desc} {peak_time} zosilnejú a potrvajú celú noc",
    "starting_heavier": "{time} sa pravdepodobne začne {desc} a {peak_time} zosilnie",
    "starting_heavier_pl": "{time} sa pravdepodobne začnú {desc} a {peak_time} zosilnejú",
    "more_later": "{time} opäť {desc}",
    # Over a span of hours nothing "začne"; and the end is of the
    # precipitation, as in "ending_becoming": the sentence may have
    # turned from one noun to another by then
    "starting_sure_span": "{time} {desc}",
    "starting_ending": "{sentence}, zrážky ustanú {time}",
    "snow_about": "asi {amt}",
    "snow_about_inch": "asi palec",
    "snow_under_inch": "menej ako palec",
    "snow_by": "{time} napadne {amount} snehu",
    "snow_first": "najprv napadne {amount} snehu",
    "snow_more_ending": "{sentence}, napadne ešte {amount}",
    "snow_more_by": "{sentence}, {time} napadne ešte {amount}",
    "snow_in_all": "{sentence}, spolu {amount}",
    # Fog "sa rozpustí", as a Slovak forecast has it lifting
    "fog_ending": "Hmla sa rozpustí {time}",
    "fog_continuing": "Hmla sa udrží celý deň",
    "fog_continuing_night": "Hmla sa udrží celú noc",
    "fog_starting": "{time} hmla",
    "fog_starting_ending": "{time} hmla, {end} sa rozpustí",
    # "O hodinu" is Slovak's "in an hour"; "za hodinu" would be "within".
    "shortly": "čoskoro",
    "in_about_an_hour": "asi o hodinu",
    "in_a_couple_hours": "o pár hodín",
    "around": "okolo {time}",
    "around_noon": "okolo poludnia",
    # "Okolo", "od" and "do" all take the genitive, so one form of noon
    # and midnight serves every slot: "od poludnia do 14:00"
    "around_tomorrow": "zajtra okolo {time}",
    "span_hours": "od {start} do {end}",
    "span_hours_tomorrow": "zajtra od {start} do {end}",
    "noon": "poludnia",
    "midnight": "polnoci",
    "same_time": "vtedy",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "dovtedy",
    "same_part_later": "neskôr",
    "overnight": "v noci",
    # The small hours to eight are "ráno"; eight to noon "dopoludnia"
    "early_tomorrow_morning": "zajtra ráno",
    "tomorrow_morning": "zajtra dopoludnia",
    "tomorrow_afternoon": "zajtra popoludní",
    "tomorrow_evening": "zajtra večer",
    # Beyond tomorrow the prose names the day in full, in the accusative
    # after "v", "vo štvrtok"; see ON_DAY.
    "on_day": "v {day}",
    "then_early_morning": "ráno",
    "then_morning": "dopoludnia",
    "then_later_morning": "neskôr dopoludnia",
    "then_afternoon": "popoludní",
    "then_later_afternoon": "neskôr popoludní",
    "then_evening": "večer",
    "then_later_evening": "neskôr večer",
    "this_morning": "dnes dopoludnia",
    "this_afternoon": "dnes popoludní",
    "this_evening": "dnes večer",
    "tonight": "dnes v noci",
    # "By" a part of the day: the snow that is down by then
    "this_morning_by": "do poludnia",
    "this_afternoon_by": "do večera",
    "this_evening_by": "počas večera",
    "tonight_by": "do polnoci",
    "tomorrow_morning_by": "do zajtrajšieho rána",
    "tomorrow_afternoon_by": "do zajtrajšieho večera",
    "tomorrow_evening_by": "zajtra do polnoci",
    "sky_clearing": "{time} sa vyjasní",
    "sky_clouding": "{time} sa zamračí",
    "on_full_day": "v {day}",
    # The week, in SHMÚ's nouns without a verb: "V piatok pravdepodobne
    # dážď"
    "rain_next_chance": "{time} možno {desc}",
    "rain_next_likely": "{time} pravdepodobne {desc}",
    "rain_next": "{time} {desc}",
    "on_two_days": "{first} a {second}",
    "from_day_to_day": "od {first} do {last}",
    "tomorrow_and_day": "zajtra a {second}",
    "from_tomorrow_to_day": "od zajtra do {last}",
    "on_tomorrow": "zajtra",
    # "Najviac zrážok", the most precipitation, rather than an adjective
    # that would have to agree with the first noun of a run whose
    # heaviest day may be of the second: "V piatok dážď, potom v sobotu
    # a v nedeľu sneženie, najviac zrážok v sobotu".
    "rain_run_heaviest": "{sentence}, najviac zrážok {day}",
    "rain_run_with": "{sentence}, {day} aj {with}",
    "rain_run_then": "{sentence}, potom {day} {with}",
    "rain_run_heaviest_with": "{sentence}, najviac zrážok {day}, vtedy aj {with}",
    "gusts_to": "{time} nárazy vetra do {speed}",
    "with_gusts": "{sentence}, s nárazmi vetra do {speed}",
    # "Na" takes the accusative: na −1 stupeň, na −3 stupne, na −5 stupňov
    "freeze_tonight": "{time} teplota klesne pod bod mrazu, až na {temp}",
    "freeze_light": "{time} teplota klesne pod bod mrazu",
    "feels_ahead_hot": "{time} pocitová teplota vystúpi až na {temp}",
    "feels_ahead_hot_humid": "{time} vysoká vlhkosť zvýši pocitovú teplotu až na {temp}",
    "feels_ahead_hot_sun": "{time} slnko zvýši pocitovú teplotu až na {temp}",
    "feels_ahead_cold": "{time} pocitová teplota klesne až na {temp}",
    "feels_ahead_cold_wind": "{time} vietor zníži pocitovú teplotu až na {temp}",
    "past_precip": "Za posledných 24\u00a0hodín spadlo {amt} {ptype}",
    "snow": "snehu",
    "rain": "dažďa",
    "mixed_precip": "zmiešaných zrážok",
    "Snow": "Sneh",
    "Rain": "Dážď",
    "Mix": "Zmiešané",
    "alert_unnamed": "Bez názvu",
    "q_to_close": "q zavrie",
    "o_to_open": "o otvorí v prehliadači",
    "scroll": "posun",
    "space_to_now": "medzerník: späť na súčasnosť",
    "hist_near_avg": "okolo priemeru",
    "hist_above_avg": "o {diff} nad priemerom",
    "hist_below_avg": "o {diff} pod priemerom",
    "avg": "priemer",
    "of_water": "{amt} vody",
}


# SHMÚ's terms: jasno, takmer jasno, polojasno, oblačno, zamračené
CONDITIONS = {
    0: "Jasno", 1: "Takmer jasno", 2: "Polojasno", 3: "Zamračené",
    45: "Hmla", 48: "Mrznúca hmla",
    51: "Slabé mrholenie", 53: "Mrholenie", 55: "Silné mrholenie",
    56: "Mrznúce mrholenie", 57: "Mrznúce mrholenie",
    61: "Slabý dážď", 63: "Dážď", 65: "Silný dážď",
    66: "Mrznúci dážď", 67: "Mrznúci dážď",
    71: "Slabé sneženie", 73: "Sneženie", 75: "Silné sneženie", 77: "Snehové zrná",
    80: "Slabé prehánky", 81: "Prehánky", 82: "Silné prehánky",
    85: "Snehové prehánky", 86: "Silné snehové prehánky",
    95: "Búrka", 96: "Búrka", 99: "Búrka",
    "mostly_cloudy": "Oblačno",
}


# Storms are plural in the prose, as SHMÚ has them ("ojedinele
# búrky"); the header names the one overhead.
PRECIP = {
    51: "slabé mrholenie", 53: "mrholenie", 55: "silné mrholenie",
    56: "mrznúce mrholenie", 57: "mrznúce mrholenie",
    61: "slabý dážď", 63: "dážď", 65: "silný dážď",
    66: "mrznúci dážď", 67: "mrznúci dážď",
    71: "slabé sneženie", 73: "sneženie", 75: "silné sneženie", 77: "snehové zrná",
    80: "slabé prehánky", 81: "prehánky", 82: "silné prehánky",
    85: "snehové prehánky", 86: "silné snehové prehánky",
    95: "búrky", 96: "búrky", 99: "búrky",
}


PRECIP_CLASSES = {"_pl": {77, 80, 81, 82, 85, 86, 95, 96, 99}}


# What the rain turns to, after "prejde do", in the genitive.  A turn
# is to one storm: "prejde do búrky".
PRECIP_PARTITIVES = {
    51: "do slabého mrholenia", 53: "do mrholenia", 55: "do silného mrholenia",
    56: "do mrznúceho mrholenia", 57: "do mrznúceho mrholenia",
    61: "do slabého dažďa", 63: "do dažďa", 65: "do silného dažďa",
    66: "do mrznúceho dažďa", 67: "do mrznúceho dažďa",
    71: "do slabého sneženia", 73: "do sneženia", 75: "do silného sneženia",
    77: "do snehových zŕn",
    80: "do slabých prehánok", 81: "do prehánok", 82: "do silných prehánok",
    85: "do snehových prehánok", 86: "do silných snehových prehánok",
    95: "do búrky", 96: "do búrky", 99: "do búrky",
}


# A day beyond tomorrow is named in full in a sentence, "v stredu", "vo
# štvrtok", not by its two-letter abbreviation.
ON_DAY = {0: "v pondelok", 1: "v utorok", 2: "v stredu", 3: "vo štvrtok",
          4: "v piatok", 5: "v sobotu", 6: "v nedeľu"}


ON_FULL_DAY = {0: "v pondelok", 1: "v utorok", 2: "v stredu", 3: "vo štvrtok",
               4: "v piatok", 5: "v sobotu", 6: "v nedeľu"}


# "V stredu a vo štvrtok", "od soboty do pondelka"
DAY_SPANS = {
    "and_first": {0: "v pondelok", 1: "v utorok", 2: "v stredu", 3: "vo štvrtok", 4: "v piatok", 5: "v sobotu", 6: "v nedeľu"},
    "and_second": {0: "v pondelok", 1: "v utorok", 2: "v stredu", 3: "vo štvrtok", 4: "v piatok", 5: "v sobotu", 6: "v nedeľu"},
    "from": {0: "pondelka", 1: "utorka", 2: "stredy", 3: "štvrtka", 4: "piatka", 5: "soboty", 6: "nedele"},
    "to": {0: "pondelka", 1: "utorka", 2: "stredy", 3: "štvrtka", 4: "piatka", 5: "soboty", 6: "nedele"},
}


# A place's name would decline after "pre" or as an object; it comes
# first, or is the subject.
LOCATIONS = {
    "locations": "Miesta",
    "add": "Pridať miesto",
    "clear": "Vymazať nedávne miesta",
    "loading": "Načítava sa {name}…",
    "failed": "{name}: počasie sa nepodarilo načítať. Skúste to znova.",
    "save": "Nastaviť ako predvolené: {name}",
    "saved": "{name} je teraz predvolené miesto pre všetky zobrazenia.",
    "save_failed": "Predvolené miesto sa nepodarilo uložiť. Skúste to znova.",
    "place_failed": "Nepodarilo sa načítať: {name}. Skúste to znova.",
}


RADAR = {
    "loading": "načítava sa…",
    "hint": "medzerník prehrať/pauza · koliesko/←→ krok · +/- zoom · ťahanie / wasd · 1 teplota · 2 vietor · c motív · v družica · q koniec",
    "theme": "motív",
    "now": "teraz",
    # "12 km SV od Bratislavy" would put the genitive on the place name;
    # the place comes first, and the distance after a comma.
    "near": "{name}, {dist} {unit} {dir}",
    "compass": "S SV V JV J JZ Z SZ",
    "forecast": "predpoveď",
    "echo_pct": "{pct}\u00a0% odraz",
    "cloud_pct": "{pct}\u00a0% oblačnosť",
    "water": "voda",
    "radar_unavailable": "radar nie je k dispozícii ({err})",
    "credit_model": "Model zrážok: {source} (tu nie je radar)",
    "no_frames": "žiadne snímky radaru",
}


MAPS = {
    "hint": "wasd · v zobrazenie · / hľadať · ? pomocník",
    "hint_route": "r trasa · n zmazať",
    "credit_terrain": "Terén: {source}",
    "credit_lights": "Svetlá: {source}",
    "credit_clouds": "Oblačnosť: {source}",
    "credit_lake_depths": "Hĺbky jazier: {source}",
    "credit_directions": "Trasy {source}",
    "unavailable": "terén nie je k dispozícii ({err})",
    "streets_unavailable": "mapové dlaždice nie sú k dispozícii ({err})",
    "offline": "žiadne dlaždice",
    "mode_terrain": "terén",
    "mode_street": "ulice",
    # "slnko nad Bratislavou" would decline the place name; the sun is
    # at the zenith there, and the place follows a colon.
    "sun_over": "slnko v zenite: {place}",
    "search_prompt": "hľadať miesto",
    "search_dest_prompt": "hľadať cieľ",
    "search_origin_prompt": "hľadať východiskový bod",
    "search_hint": "↑↓ výber · enter prejsť · esc zavrieť",
    "search_none": "nič sa nenašlo",
    "search_error": "vyhľadávanie nie je k dispozícii",
    "dir_wait": "plánovanie trasy…",
    "dir_none": "žiadna trasa",
    "dir_unavailable": "plánovanie trasy nie je k dispozícii",
    "profile_car": "autom",
    "profile_bike": "na bicykli",
    "profile_foot": "pešo",
    "dir_from": "odkiaľ",
    "dir_to": "kam",
    "dir_mode": "spôsob",
    "steps_hint": "↑↓ krok · esc zavrieť",
    "help_zoom_pointer": "priblížiť na mieste kurzora",
    "help_reset": "späť na začiatok",
    "help_view": "ulice · terén",
    "help_labels": "popisy a čiary",
    "help_sky": "denné svetlo · oblačnosť",
    "sky_daylight": "denné svetlo",
    "sky_clouds": "oblačnosť",
    "help_spin": "otáčať glóbus",
    "help_directions": "trasa",
    "help_origin": "nastaviť východiskový bod",
    "help_profile": "spôsob dopravy",
    "poi_airport": "letisko",
    "poi_peak": "vrchol",
    "poi_station": "stanica",
    "poi_hospital": "nemocnica",
    "poi_civic": "úrad · škola",
    "poi_lodging": "ubytovanie",
    "poi_notable": "múzeum · pamätihodnosť",
    "poi_worship": "kostol · chrám",
    "poi_ferry": "kompa · prístav",
    "poi_other": "miesto",
    "poi_capital": "hlavné mesto",
    # The road classes as Slovakia numbers them, as OpenStreetMap's
    # Slovak tagging maps them: primary is a first-class road
    "hov_motorway": "diaľnica",
    "hov_ramp": "privádzač",
    "hov_trunk": "rýchlostná cesta",
    "hov_primary": "cesta I. triedy",
    "hov_secondary": "cesta II. triedy",
    "hov_minor": "ulica",
    "hov_service": "obslužná komunikácia",
    "hov_path": "chodník",
    "hov_rail": "železnica",
    "hov_transit": "linka MHD",
    "hov_ferry": "kompa",
    "hov_river": "rieka",
    "hov_stream": "potok",
    "hov_runway": "vzletová a pristávacia dráha",
    "hov_taxiway": "rolovacia dráha",
    "hov_border": "hranica",
    "hov_coast": "pobrežie",
    "hov_water": "voda",
    "hov_park": "park",
    "hov_building": "budova",
    "hov_urban": "zástavba",
}


TIDES = {
    "space_to_now": "medzerník: späť na súčasnosť",
    "waves": "Vlny",
    "swell": "Mŕtve vlnenie",
    "water": "Voda",
    "tide_model": "Slapový model Open-Meteo",
    "model_point": "Slapový model",
    "station_id": "Stanica {id}",
    "loading": "Načítava sa",
    "no_tides": "{name}: predpoveď prílivu a odlivu nie je k dispozícii.",
    "load_failed": "{name}: príliv a odliv sa nepodarilo načítať. Skúste to znova.",
    "high": "Príliv",
    "low": "Odliv",
    "no_data": "Žiadne údaje o prílive a odlive",
    "flood_stage": "hranica záplav",
    "highest_on": "maximum {h} {date}",
    "predicted": "predpoveď",
    "measured": "meranie",
    "modeled": "model",
    "makeup_headline": "Čo tu hýbe prílivom a odlivom",
    "makeup_twice": "Dvakrát denne",
    "makeup_once": "Raz denne",
    "makeup_moon": "Mesiac",
    "makeup_sun": "Slnko",
    "makeup_distance": "Vzdialenosť Mesiaca",
    # "Sklon Mesiaca" would read as a tilted axis; this says off the equator
    "makeup_moon_tilt": "Mesiac mimo rovníka",
    "makeup_sun_tilt": "Slnko mimo rovníka",
    "makeup_key_size": "Každá výška je pol rozdielu, aký tá príčina vyvolá medzi odlivom a prílivom.",
    "makeup_key_gain": "× ju porovnáva s tým, čo by tá istá príčina vyvolala v ideálnom oceáne.",
    "makeup_key_sea": "Tvar a hĺbka mora menia, aká veľká tá výška tu vyjde.",
    "makeup_key_phases": "nov, spln",
    "makeup_mark_near": "p",
    "makeup_key_near": "Mesiac najbližšie",
    "makeup_key_far": "najsevernejšie, najjužnejšie",
    "makeup_key_equator": "nad rovníkom",
}


SUNSHINE = {
    "today": "dnes",
    # "O" takes the accusative, "dni" to four and "dní" beyond; "pred"
    # the instrumental, whose plural is "dňami" for every count above one.
    "in_day": "o {n} deň",
    "in_days_few": "o {n} dni",
    "in_days": "o {n} dní",
    "day_ago": "pred {n} dňom",
    "days_ago_few": "pred {n} dňami",
    "days_ago": "pred {n} dňami",
    "sky_night": "noc",
    "sky_astronomical": "astronomický súmrak",
    "sky_nautical": "nautický súmrak",
    "sky_civil": "občiansky súmrak",
    "sky_astronomical_dawn": "astronomické svitanie",
    "sky_nautical_dawn": "nautické svitanie",
    "sky_civil_dawn": "občianske svitanie",
    "sky_day": "deň",
    "midnight_sun": "polnočné slnko",
    "polar_night": "polárna noc",
    "solar_noon": "pravé poludnie",
    "sunrise": "východ slnka",
    "sunset": "západ slnka",
}


HOURS = {"night": "noc", "in_time": "o {dur}", "koku": "1 koku", "fast": "pôst",
         "midnight": "polnoc", "iftar": "iftár",
         "candles": "sviečky", "candle_lighting": "zapálenie sviečok"}


# The time of day, then the strokes of the bell; the animals as in ZODIAC,
# in the genitive.  昼八つ, around two in the afternoon, is "popoludnie":
# "deň osem" would read as the eighth day.
EDO_HOURS = {
    "ake_mutsu": "úsvit šesť",
    "ake_mutsu_full": "úsvit šesť, hodina Zajaca",
    "asa_itsutsu": "ráno päť",
    "asa_itsutsu_full": "ráno päť, hodina Draka",
    "asa_yotsu": "ráno štyri",
    "asa_yotsu_full": "ráno štyri, hodina Hada",
    "hiru_kokonotsu": "poludnie deväť",
    "hiru_kokonotsu_full": "poludnie deväť, hodina Koňa",
    "hiru_yatsu": "popoludnie osem",
    "hiru_yatsu_full": "popoludnie osem, hodina Kozy",
    "yuu_nanatsu": "večer sedem",
    "yuu_nanatsu_full": "večer sedem, hodina Opice",
    "kure_mutsu": "súmrak šesť",
    "kure_mutsu_full": "súmrak šesť, hodina Kohúta",
    "yoru_itsutsu": "noc päť",
    "yoru_itsutsu_full": "noc päť, hodina Psa",
    "yoru_yotsu": "noc štyri",
    "yoru_yotsu_full": "noc štyri, hodina Prasaťa",
    "yoru_kokonotsu": "polnoc deväť",
    "yoru_kokonotsu_full": "polnoc deväť, hodina Potkana",
    "yoru_yatsu": "noc osem",
    "yoru_yatsu_full": "noc osem, hodina Byvola",
    "akatsuki_nanatsu": "svitanie sedem",
    "akatsuki_nanatsu_full": "svitanie sedem, hodina Tigra",
}


MOON = {
    "illuminated": "osvetlenie {pct}\u00a0%",
    "age": "deň {age} z {total}",
    "lunar_age": "vek Mesiaca {age} d",
    "up_now": "Nad obzorom",
    "above_horizon": "{alt}° nad obzorom",
    "below_horizon": "Pod obzorom",
    "moonrise": "Východ Mesiaca",
    "moonset": "Západ Mesiaca",
    "in_days": "o {days} d",
    # "Začínať sa", reflexive where nothing is begun by anyone
    "begins_at_sunset": "začína sa západom slnka",
    "in_time": "o {dur}",
    "year_day": "Deň {n} z {total}",
    "week_of_summer": "{n}. týždeň leta",
    "week_of_winter": "{n}. týždeň zimy",
    "light_of_moon": "Mesiac dorastá",
    "dark_of_moon": "Mesiac ubúda",
    "good_for": "Vhodné: {things}",
    "hold_off": "Nevhodné: {things}",
    "light_good": "sejba nadzemných plodín, štepenie, presádzanie",
    "light_hold": "koreňová zelenina",
    "dark_good": "koreňová zelenina, rez, pletie",
    "dark_hold": "sejba nadzemných plodín",
    # Neuter, for an implied "obdobie"
    "solunar_major": "Solunárne hlavné",
    "solunar_minor": "vedľajšie",
    "spring_equinox": "Jarná rovnodennosť",
    "summer_solstice": "Letný slnovrat",
    "autumn_equinox": "Jesenná rovnodennosť",
    "winter_solstice": "Zimný slnovrat",
    "lunar_date": "{day}. deň {month}. mesiaca",
    "lunar_date_leap": "{day}. deň prestupného {month}. mesiaca",
    "lunar_month_start": "m{month}",
    "thai_month": "mesiac {month}",
    "thai_waxing": "{month} · {day}. deň dorastania",
    "thai_waning": "{month} · {day}. deň ubúdania",
    # ZODIAC holds the animals in the genitive: "Rok Koňa"
    "animal_year": "Rok {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra dnes",
    # A foreign month's name stays in the nominative after the day, as
    # Slovak Wikipedia writes "1. muharram roku 1"
    "hijri_date": "{day}. {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nourúz {year}",
    "hebrew_date": "{day}. {month} {year}",
    "rosh_chodesh": "Roš chodeš {month}",
}


MOON_CALENDARS = {
    "chinese": "čínsky",
    "japanese": "japonský",
    "korean": "kórejský",
    "vietnamese": "vietnamský",
    "thai": "thajský",
    "hawaiian": "havajský",
    "samoan": "samojský",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "islamský",
    "hebrew": "hebrejský",
    "icelandic": "islandský",
    "almanac": "Old Farmer's Almanac",
    "none": "žiadny",
}


# No Slovak source names the terms: sk.wikipedia has no list and CRI
# has no Slovak service.  These are linecast's own glosses of the
# Chinese, with no published Slovak source; many are the same as the
# Czech set's, and nalievanie zrna and klasenie (小满, 芒种) are the
# agronomists' words.  The equinoxes and solstices as MOON names them.
SOLAR_TERMS = {
    "spring_equinox": "Jarná rovnodennosť",
    "clear_and_bright": "Čistý jas",
    "grain_rain": "Obilný dážď",
    "start_of_summer": "Začiatok leta",
    "grain_buds": "Nalievanie zrna",
    "grain_in_ear": "Klasenie",
    "summer_solstice": "Letný slnovrat",
    "minor_heat": "Malá horúčava",
    "major_heat": "Veľká horúčava",
    "start_of_autumn": "Začiatok jesene",
    "end_of_heat": "Koniec horúčav",
    "white_dew": "Biela rosa",
    "autumn_equinox": "Jesenná rovnodennosť",
    "cold_dew": "Studená rosa",
    "frosts_descent": "Príchod inovate",
    "start_of_winter": "Začiatok zimy",
    "minor_snow": "Malý sneh",
    "major_snow": "Veľký sneh",
    "winter_solstice": "Zimný slnovrat",
    "minor_cold": "Malý chlad",
    "major_cold": "Veľký chlad",
    "start_of_spring": "Začiatok jari",
    "rain_water": "Dažďová voda",
    "awakening_of_insects": "Prebúdzanie hmyzu",
}


# Slovak Wikipedia's titles where it has the festival (Čínsky nový rok,
# Festival dračích lodí, Sollal, Tano, Čchusok, Vietnamský nový rok), its
# Sviatok lampiónov, and otherwise the Slovak transcription of the
# Chinese and Japanese name (Čchi-si, Čchung-jang, Cukimi, Džúsan'ja),
# the Korean romanization, or the Vietnamese name as Vietnamese writes
# it.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Čínsky nový rok",
    "lantern_festival": "Sviatok lampiónov",
    "dragon_boat": "Festival dračích lodí",
    "qixi": "Čchi-si",
    "mid_autumn": "Sviatok stredu jesene",
    "double_ninth": "Čchung-jang",
    "tsukimi": "Cukimi",
    "jusanya": "Džúsan'ja",
    "seollal": "Sollal",
    "daeboreum": "Daeboreum",
    "dano": "Tano",
    "chuseok": "Čchusok",
    "tet": "Vietnamský nový rok",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Giỗ Tổ Hùng Vương",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Sviatok stredu jesene",
    "kitchen_gods": "Ông Táo về trời",
}


# The Thai names, which Slovak writes as they are romanized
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
    "source": "Zdroj: {site}",
}


# In the genitive, for MOON's "Rok {animal}" and the Edo hours; the
# animals as Slovak Wikipedia's signs name them (Potkan, Kôň, Koza, Kohút)
ZODIAC = {
    "rat": "Potkana",
    "ox": "Byvola",
    "tiger": "Tigra",
    "rabbit": "Zajaca",
    "dragon": "Draka",
    "snake": "Hada",
    "horse": "Koňa",
    "goat": "Kozy",
    "monkey": "Opice",
    "rooster": "Kohúta",
    "dog": "Psa",
    "pig": "Prasaťa",
}


# As Slovak Wikipedia's "Islamský kalendár" lists them, with an
# apostrophe for its ´
HIJRI_MONTHS = {
    "muharram": "muharram",
    "safar": "safar",
    "rabi_al_awwal": "rabí' al-avval",
    "rabi_al_thani": "rabí' ath-thání",
    "jumada_al_ula": "džumádá l-úlá",
    "jumada_al_thani": "džumádá l-áchira",
    "rajab": "radžab",
    "shaban": "ša'bán",
    "ramadan": "ramadán",
    "shawwal": "šauvál",
    "dhu_al_qadah": "dhú l-ka'da",
    "dhu_al_hijjah": "dhú l-hidždža",
    # Inside a date the one-word names take the genitive, as in "počas
    # ramadánu" (27. ramadánu); the compound names stay as they are
    "muharram_in_date": "muharramu",
    "safar_in_date": "safaru",
    "rajab_in_date": "radžabu",
    "shaban_in_date": "ša'bánu",
    "ramadan_in_date": "ramadánu",
    "shawwal_in_date": "šauválu",
}


# Slovak Wikipedia's Sviatok prerušenia pôstu and Sviatok obetovania; the
# rest in the same transcription, and Arafát as its "Hadždž" spells the
# valley, in the genitive
HIJRI_OBSERVANCES = {
    "new_year": "Islamský nový rok",
    "ashura": "Ášúrá",
    "mawlid": "Maulid",
    "ramadan": "Začiatok ramadánu",
    "qadr": "Lajlat al-kadr",
    "eid_fitr": "Sviatok prerušenia pôstu",
    "arafah": "Deň Arafátu",
    "eid_adha": "Sviatok obetovania",
}


# Nourúz, Mehregán and Noc Jaldá as Slovak Wikipedia writes them; the
# rest in the same transcription
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nourúz",
    "sizdah_bedar": "Sizdah bedar",
    "tirgan": "Tírgán",
    "mehregan": "Mehregán",
    "yalda": "Noc Jaldá",
    "sadeh": "Sade",
    "chaharshanbe_suri": "Čaháršanbe súrí",
}


SKY = {
    "sun": "Slnko", "moon": "Mesiac",
    "mercury": "Merkúr", "venus": "Venuša", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturn", "uranus": "Urán",
    "neptune": "Neptún",
    "facing": "pohľad na {dir}",
    "field_of_view": "zorné pole {deg}°",
    "overhead": "v zenite",
    "planets_none": "žiadna planéta nad obzorom",
    "star": "hviezda",
    # Slovak star charts give brightness as "4,3 mag"
    "magnitude": "{mag} mag",
    "search_prompt": "názov alebo katalógové číslo",
    "search_none": "nič s takým názvom",
    "rises_at": "{name} vychádza o {time} na {dir}",
    "never_rises": "{name} odtiaľto nikdy nevychádza",
    "search_jump": "znova enter: prejsť na tento okamih",
    "tradition": "tradícia",
}


# The titles agree with "tradícia", feminine: "čínska"
SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "bieloruská",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "čínska",
    "chinese-modern": "čínska súčasná",
    "hawaiian": "havajská",
    "indian": "védska (India)",
    "japanese": "japonské lunárne domy",
    "mandar": "Mandar",
    "maori": "maorská",
    "mongolian": "mongolská",
    "norse": "severská",
    "romanian": "rumunská",
    "ruelle": "Ruelle",
    "sami": "saamská",
    "siberian": "sibírska",
    "tongan": "tongská",
    "tukano": "Tukano",
    "snt": "západná (Sky & Telescope)",
    "rey": "západná (H.A.Rey)",
}


# As Slovak Wikipedia's "Mesiace hebrejského kalendára" names them,
# lower-cased; the Roman numeral of an ordinal takes its full stop
HEBREW_MONTHS = {
    "nisan": "nisan",
    "iyar": "ijar",
    "sivan": "sivan",
    "tammuz": "tamuz",
    "av": "av",
    "elul": "elul",
    "tishrei": "tišri",
    "cheshvan": "chešvan",
    "kislev": "kislev",
    "tevet": "tevet",
    "shevat": "švat",
    "adar": "adar",
    "adar_2": "adar II.",
    "adar_1": "adar I.",
    # Inside a date the month is in the genitive (15. nisanu); tišri does
    # not decline
    "nisan_in_date": "nisanu",
    "iyar_in_date": "ijaru",
    "sivan_in_date": "sivanu",
    "tammuz_in_date": "tamuzu",
    "av_in_date": "avu",
    "elul_in_date": "elulu",
    "cheshvan_in_date": "chešvanu",
    "kislev_in_date": "kislevu",
    "tevet_in_date": "tevetu",
    "shevat_in_date": "švatu",
    "adar_in_date": "adaru",
    "adar_2_in_date": "adaru II.",
    "adar_1_in_date": "adaru I.",
}


# Slovak Wikipedia's titles, as its "Židovské sviatky" lists them
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roš ha-šana",
    "yom_kippur": "Jom kipur",
    "sukkot": "Sukot",
    "shemini_atzeret": "Šmini aceret",
    "simchat_torah": "Simchat Tóra",
    "shemini_atzeret_simchat_torah": "Šmini aceret / Simchat Tóra",
    "hanukkah": "Chanuka",
    "tu_bishvat": "Tu bi-švat",
    "purim": "Purim",
    "pesach": "Pesach",
    "shavuot": "Šavuot",
    "tisha_bav": "Tiša be-av",
}


# Help lines are lower-case phrases where English's are, and a flag's
# action is in the third person, as Slovak command-line tools write it
# ("zobrazí túto pomoc a skončí").  A typed query or name stands in
# Slovak quotation marks; a command to type keeps its straight quotes.
CLI = {
    # Slovak puts no comma before "alebo" in a list
    "or_two": "{first} alebo {last}",
    "or_more": "{rest} alebo {last}",

    "usage_description": ("linecast {version} — počasie, slnko, Mesiac, obloha, príliv a odliv, "
                          "radar a mapy v termináli"),
    "section_commands": "príkazy",
    "section_settings": "nastavenia (samotný príkaz ich zobrazí, s hodnotou ich nastaví)",
    "section_housekeeping": "údržba",
    "usage_epilog": ("Na jedno spustenie môže nastavenie nahradiť prepínač: --location \"Žilina\" "
                     "alebo 41.88,-87.63, --lang fr, --imperial, --24h. Voľby každého príkazu "
                     "vypíše jeho --help."),
    "moon_tonight": "{icon} {name}, osvetlenie {percent}",
    "blurb_weather": "Aktuálne počasie, denný priebeh teploty, predpoveď a výstrahy",
    "blurb_sunshine": "Dráha slnka po oblohe od svitania do súmraku alebo celý rok",
    "blurb_moon": "Mesiac, ako dnes vyzerá, jeho východ, západ a kalendár fáz",
    "blurb_sky": "Hviezdy, planéty a Mliečna cesta nad vami, ako ich uvidíte",
    "blurb_tides": "Príliv a odliv z najbližšej stanice, inde z globálneho modelu",
    "blurb_radar": "Meteorologický radar nad mapou, minulá hodina a ďalšia",
    "blurb_maps": "Mapy ulíc, tieňovaný reliéf a trasy",
    "blurb_link": "Vytvorí krátke príkazy weather, moon, … vedľa linecast",
    "blurb_doctor": "Súbory, schopnosti terminálu a dostupnosť poskytovateľov",
    "blurb_completion": "Skript dopĺňania pre bash, zsh, fish alebo nushell",
    "blurb_location": "Pevné miesto namiesto toho, ktoré naznačuje vaša IP adresa",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: jednotka rýchlosti vetra bez ohľadu na ostatné jednotky",
    "blurb_clock": "12-hodinový alebo 24-hodinový",
    "blurb_week": "{choices}: ktorým dňom sa začína týždeň v kalendári Mesiaca",
    "blurb_dewpoint": "{choices}: rosný bod ako tlmená čiara za hodinovou krivkou teploty",
    "blurb_dates": ("{choices}: kalendár, v ktorom sa píšu dátumy (v perzštine je predvolený "
                    "solar-hijri)"),
    "blurb_digits": ("latin (0-9) alebo native: číslice, ktorými sa píšu čísla (v perzštine je "
                     "predvolené native, ۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: tradičný kalendár zobrazený pri Mesiaci",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong a sedemnásť ďalších, alebo none: "
                      "čie súhvezdia sa na oblohe kreslia"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili alebo none: hodiny, "
                    "podľa ktorých sunshine počíta deň"),

    "argparse_usage": "použitie: ",
    "argparse_options": "voľby",
    "argparse_positionals": "pozičné argumenty",
    "argparse_error": "{prog}: chyba: {message}",

    "help_flag": "zobrazí túto pomoc a skončí",
    "version_flag": "zobrazí verziu programu a skončí",
    "debug_flag": "vypisuje diagnostické údaje na stderr",

    "view_epilog": "V interaktívnom zobrazení zobrazíte ovládanie klávesom ?; Esc zavrie pomocníka.",
    "group_units_clock_language": "jednotky, čas a jazyk",
    "group_units_language": "jednotky a jazyk",
    "group_clock_language": "čas a jazyk",
    "group_language": "jazyk",
    "group_icons_colors": "ikony a farby",
    "group_output": "výstup",
    "group_other": "ostatné",

    "location_help": "miesto ako 'lat,lng' alebo názov",
    "celsius_help": "teploty v stupňoch Celzia bez ohľadu na ostatné jednotky",
    "fahrenheit_help": "teploty v stupňoch Fahrenheita bez ohľadu na ostatné jednotky",
    "kn_knots": "kn (uzly)",
    "wind_units_help": ("{choices}\nRýchlosť vetra v tejto jednotke bez ohľadu na ostatné "
                        "jednotky. Predvolené: mph s imperiálnymi jednotkami; s metrickými m/s v "
                        "jazykoch, ktorých predpovede ich používajú, inak km/h; uloží ju "
                        "'linecast wind'"),
    "clock_24_help": "24-hodinový formát času",
    "clock_12_help": "12-hodinový formát času",
    "lang_help": ("{codes}; alebo regionálny variant: {variants}\nJazyk, ktorým linecast hovorí. "
                  "Predvolený: jazyk terminálu; uloží ho 'linecast language'"),
    "icons_help": ("Glyfy Nerd Font, štandardné emoji alebo obyčajný Unicode. Predvolené: čo "
                   "terminál dokáže zobraziť; uloží ich 'linecast icons'"),
    "classic_colors_help": "pevná paleta namiesto palety prispôsobenej farbám terminálu",
    "print_help": "jednorazový výpis namiesto interaktívneho zobrazenia",
    "width_help": ("šírka výstupu v bunkách alebo percentách terminálu, napr. 80 alebo 50% "
                   "(zapne aj --print)"),
    "height_help": ("výška výstupu v bunkách alebo percentách terminálu, napr. 24 alebo 50% "
                    "(zapne aj --print)"),
    "oneline_help": "jeden riadok pre stavový panel alebo výzvu shellu",
    "prose_help": "vypíše predpoveď slovami; s --oneline nasleduje za týmto riadkom",
    "json_help": "strojovo čitateľný výstup JSON (zapne aj --print)",
    "search_help": "vyhľadá miesto a skončí",

    "zoom_invalid": "očakávajú sa stupne väčšie ako 0, zadané {value}",
    "dimension_invalid": "očakáva sa kladný počet buniek alebo percento (0 < % <= 100)",
    "wind_units_invalid": "očakáva sa {choices}, zadané {value}",
    "flags_together": "{first} nemožno kombinovať s {second}",
    "size_flags_together": ("--width a --height určujú veľkosť zobrazenia; nemožno ich použiť s "
                            "{flags}"),
    "view_flag_refused_today": ("{flag} nemá výstup {mode} ({flag} je zobrazenie; {mode} opisuje "
                                "dnešok)"),
    "view_flag_refused_now": ("{flag} nemá výstup {mode} ({flag} je zobrazenie; {mode} opisuje "
                              "prítomný okamih)"),

    "weather_metric_help": ("metrické jednotky: stupne Celzia, km/h (m/s v jazykoch, ktoré ich "
                            "používajú), mm"),
    "weather_imperial_help": "imperiálne jednotky: stupne Fahrenheita, mph, palce",
    "weather_temp_range_help": ("mierka grafu teploty: typický rok na tomto mieste (climate), len "
                                "táto predpoveď (forecast), alebo -40 až 50 °C (world). "
                                "Predvolené: auto, teda climate, ak je okno dosť vysoké"),
    "weather_no_shading_help": "bez tieňovania dňa a noci za hodinovým grafom",
    "weather_dewpoint_help": "rosný bod ako tlmená čiara za hodinovou krivkou teploty",
    "weather_year_help": ("otvorí ročné zobrazenie: maximá, minimá a zrážky v porovnaní s "
                          "posledným desaťročím (v prepína predpoveď / mesiac / rok)"),
    "weather_month_help": ("otvorí hodinové teploty tohto mesiaca (šípky listujú mesiacmi; m "
                           "prepína teplotu / odchýlku)"),
    "weather_month_departure_help": ("otvorí odchýlky tohto mesiaca od desaťročného hodinového "
                                     "priemeru"),

    "tides_metric_help": "výšky v metroch",
    "tides_imperial_help": "výšky v stopách",
    "tides_location_help": ("najbližšia stanica k 'lat,lng' alebo k názvu miesta namiesto vašej "
                            "polohy"),
    "tides_station_help": "ID alebo názov stanice (ľubovoľný poskytovateľ)",
    "tides_search_help": "vyhľadá stanicu a skončí; bez dopytu to isté ako --nearby",
    "tides_nearby_help": "vypíše najbližšie slapové stanice a skončí",
    "tides_month_help": ("otvorí mesačné zobrazenie: riadok s prílivmi a odlivmi každého dňa (v "
                         "prepína zobrazenia)"),
    "tides_year_help": ("otvorí ročné zobrazenie: predpovedané denné rozpätia a namerané extrémy, "
                        "kde sú k dispozícii; vyžaduje zdroj s celoročnými predpoveďami"),
    "tides_makeup_help": ("otvorí, čo hýbe prílivom a odlivom: ich príčiny v priebehu mesiaca, "
                          "roka a dlhého cyklu Mesiaca; vyžaduje zdroj s celoročnými "
                          "predpoveďami"),

    "sunshine_no_text_help": "skryje sprievodný text, ponechá miesto a hodiny (prepína t)",
    "sunshine_year_help": ("otvorí ročné zobrazenie: každý deň roka ako stĺpec dennej a nočnej "
                           "oblohy (v prepína zobrazenia)"),
    "sunshine_dst_help": ("v ročnom zobrazení ukáže zmeny času ako schody, každý deň vo vlastnom "
                          "posune od UTC (predvolené: celý rok dnešný posun)"),
    "sunshine_hours_help": ("{choices}\nPočíta deň podľa hodín niektorej tradície. Časy modlitieb "
                            "podľa pomenovanej konvencie alebo školy, napríklad islamic-mwl, "
                            "vypíše 'linecast hours --help'. Predvolené: vlastný systém vášho "
                            "jazyka, ak nejaký má; uloží ho 'linecast hours'"),

    "moon_no_text_help": "skryje text v zobrazení kotúča (prepína t; kalendár bez zmeny)",
    "moon_month_help": ("otvorí mesačné zobrazenie: kalendár fáz Mesiaca na celý mesiac (v "
                        "prepína zobrazenia)"),
    "moon_calendar_help": ("{choices}\nPridá tradičný kalendár a jeho sviatky, alebo Old Farmer's "
                           "Almanac. Predvolený: vlastný kalendár vášho jazyka, ak nejaký má; "
                           "uloží ho 'linecast calendar'"),
    "moon_week_start_help": ("deň, ktorým sa začína týždeň v mesačnom zobrazení. Predvolený: ten, "
                             "ktorý používajú kalendáre vašej krajiny; uloží ho 'linecast week'"),

    "sky_facing_help": ("kam sa pozerať: svetová strana (N, NE, E, …) alebo azimut v stupňoch "
                        "(predvolené: na Mesiac, ak je nad obzorom, inak na jasnú planétu, inak "
                        "na juh)"),
    "sky_at_help": ("otvorí objekt na oblohe podľa názvu alebo katalógového čísla (Vega, Jupiter, "
                    "Orión, M31), priblížený tak, aby sa zmestil"),
    "sky_fov_help": ("koľko stupňov oblohy zaberá šírka obrazovky, 6 až 236 (predvolené 110; za "
                     "behu približujú + a -)"),
    "sky_culture_help": ("{choices}\nKreslí súhvezdia a mená hviezd inej tradície namiesto IAU; c "
                         "medzi nimi prepína za behu. Predvolené: vlastná obloha vášho jazyka, ak "
                         "nejakú má; uloží ju 'linecast culture'"),

    "radar_metric_help": ("metrické jednotky: stupne Celzia, km/h (m/s v jazykoch, ktoré ich "
                          "používajú), kilometre"),
    "radar_imperial_help": "imperiálne jednotky: stupne Fahrenheita, mph, míle",
    "radar_zoom_help": "koľko stupňov zemepisnej šírky vidno zhora nadol (predvolené 6)",
    "radar_theme_help": ("{choices}\nFarebná škála, ktorou sa kreslí dážď a sneh; t ju vyberá za "
                         "behu. Predvolená: terminal, škála z vlastnej palety vášho terminálu"),
    "radar_layer_help": ("{choices}\nČo mapa ukazuje: dážď a sneh z radaru, alebo hodinovú "
                         "družicovú mozaiku oblačnosti; S medzi nimi prepína za behu. "
                         "Predvolené: radar"),
    "radar_layers_help": ("{choices}\nNavyše: teplota ako farebný nádych a vietor ako šípky; 1 a "
                          "2 ich prepínajú za behu. Predvolené: žiadna"),
    "radar_source_help": ("librewxr, rainviewer alebo iem (NEXRAD, len USA): jediný zdroj snímok "
                          "namiesto zdroja vybraného pre dané miesto, na porovnanie, čo ktorý "
                          "ukazuje"),

    "maps_metric_help": "metrické jednotky: kilometre a metre",
    "maps_imperial_help": "imperiálne jednotky: míle a stopy",
    "maps_no_text_help": "skryje hlavičku a pätu (prepína t; popisy ovláda f)",
    # The default is the value as typed, with its point
    "maps_zoom_help": ("koľko stupňov zemepisnej šírky vidno zhora nadol (predvolené 0.05 v mape "
                       "ulíc, 4 v teréne)"),
    # The choices' names in brackets, where the English names them in its
    # own words
    "maps_view_help": ("mapa ulíc (street), terénny reliéf (terrain), alebo now: terénny glóbus s "
                       "denným svetlom a oblačnosťou, pomaly sa otáčajúci, so skrytým textom a "
                       "popismi (prepínajú t, f, medzerník). Predvolené: street"),
    "maps_to_help": "trasa na miesto alebo 'lat,lng' z východiskového bodu",
    "maps_from_help": "trasa z miesta alebo 'lat,lng' (predvolené: vaša poloha)",
    "maps_profile_help": "{choices}: spôsob dopravy na trase (predvolené car)",

    "completion_description": ("Vypíše skript dopĺňania pre shell, ktorý pokrýva všetky príkazy, "
                               "prepínače a krátke názvy"),
    "completion_epilog": ("Bash a zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: uložte skript do "
                          "~/.config/nushell/completions a načítajte ho príkazom `use` z "
                          "config.nu; pokrýva krátke názvy, ktoré dovtedy vytvoril `linecast "
                          "link`."),
    "completion_shell_help": "bash, zsh, fish alebo nu (nushell)",
    "completion_unknown_shell": "linecast completion: neznámy shell '{shell}'",
    "completion_shells": "Očakáva sa jeden z: {shells}",

    "link_description": "Vytvorí (alebo odstráni) krátke príkazy ako odkazy na linecast",
    "link_dir_help": "kam umiestniť odkazy (predvolené: vedľa linecast)",
    "link_remove_help": "odstráni odkazy, ktoré vytvoril tento príkaz",
    "link_in": "v adresári {directory}:",
    "link_linked": "{name}: odkaz na linecast",
    "link_copied": "{name}: kópia linecast",
    "link_kept": "už prepojené: {names}",
    "link_refused": ("{name}: je tu nainštalované niečo iné, ponechané bez zmeny (namiesto toho "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "Adresár {directory} nie je v PATH.",
    "link_removed": "odstránené: {names}",
    "link_none_removed": "nie je čo odstrániť",
    "link_not_ours": "{name}: nie je odkaz na linecast, ponechané bez zmeny",
    "link_no_binary": ("linecast link potrebuje nainštalovaný program linecast; spustite ho ako "
                       "`linecast link`, nie cez python -m."),
    "link_not_a_directory": "{directory} nie je adresár.",
    "link_cannot_write": ("Do adresára {directory} nemožno zapisovať: {reason}. --dir umiestni "
                          "odkazy do vlastného adresára vo vašej PATH, napríklad ~/.local/bin."),

    "unknown_command": "linecast: neznámy príkaz '{command}'",
    "did_you_mean": "Mysleli ste '{command}'?",
    "run_help": "Pomocníka vypíše 'linecast --help'.",
    "place_not_found": "Nenašli sa žiadne miesta zodpovedajúce „{query}“.",
    "place_off_planet": ("„{query}“ neleží na Zemi: zemepisná šírka je od -90 do 90 a dĺžka od "
                         "-180 do 180."),
    "search_failed": "Vyhľadávanie zlyhalo: {error}",
    "location_unknown": "Polohu sa nepodarilo zistiť.",
    "weather_unavailable": "Údaje o počasí sa nepodarilo získať.",
    "search_usage_flag": "Použitie: {prog} --location LAT,LNG",
    "search_usage_or": "   alebo: linecast location set LAT,LNG",
    "search_usage": "Použitie: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: neplatný profil '{profile}' — vyberte {choices}",
    "maps_geocoder_unreachable": "maps: pre {flag} sa nepodarilo spojiť s geokodérom",
    "radar_unknown_theme": "Neznámy motív radaru „{theme}“. Motívy: {themes}.",
    "radar_unknown_layers": "Neznáma vrstva radaru v „{layers}“. Vrstvy: temp, wind.",
    "radar_unknown_layer": "Neznáma vrstva radaru. Vrstvy: radar, satellite.",
    "radar_unknown_source": "Neznámy zdroj radaru. Zdroje: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "nie je to smer: {text}",
    "sky_not_found": "na oblohe nie je nič s názvom {name}",
    # {near} quoted, as did_you_mean has it, so it need not take the
    # accusative
    "sky_not_found_near": "na oblohe nie je nič s názvom {name}; nemysleli ste '{near}'?",
    "tides_no_station_matching": ("Žiadne stanice nezodpovedajú „{query}“. Najbližšie stanice "
                                  "vypíše `linecast tides --nearby`."),
    "tides_location_unknown": "Polohu na vyhľadanie slapovej stanice sa nepodarilo zistiť.",
    "tides_no_station": ("Do 100 námorných míľ nie je žiadna slapová stanica a globálny slapový "
                         "model tu nemá pokrytie (vnútrozemie?)."),
    "tides_no_station_try": ("Skúste `linecast tides --nearby` na výpis najbližších staníc, alebo "
                             "`linecast tides --station <ID alebo názov>`."),
    "tides_tidecheck_hint": ("Pre viac staníc nastavte LINECAST_TIDECHECK_KEY (zadarmo na "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} nie je pre stanicu {station} k dispozícii: tento zdroj "
                               "nemá celoročné predpovede; skúste --month"),
    "tides_nearest": "Najbližšie slapové stanice:",
    "tides_more_stations": "... a {n} ďalších",
    "tides_more_stations_one": "... a {n} ďalšia",
    "tides_more_stations_few": "... a {n} ďalšie",
    "tides_station_hint": ("Jednu z nich zobrazíte príkazom `linecast tides --station <ID alebo "
                           "názov>`."),
    # The counts after a colon, so nothing need agree with them
    "tidecheck_used": "TideCheck: využité bezplatné požiadavky dnes (UTC): {used} z {limit}",
    "tidecheck_spent": ("TideCheck: dnešný (UTC) limit {limit} bezplatných požiadaviek je "
                        "vyčerpaný; do obnovenia len výsledky z vyrovnávacej pamäte"),
    "tidecheck_sent": "TideCheck: odoslané požiadavky dnes (UTC): {used}",

    "doctor_description": ("Ukáže, kde linecast uchováva súbory, čo vidí z terminálu a ktorí "
                           "poskytovatelia odpovedajú"),
    "doctor_offline_help": "vynechá overenie poskytovateľov",
    "doctor_json_help": "tá istá správa ako jeden objekt JSON, pre hlásenia chýb",

    "setting_fixed": "uložené",
    "setting_overridden": "{source} prepisuje uložené nastavenie ({saved}).",
    "setting_run_to_fix": "Na pevné nastavenie spustite {commands}.",
    "setting_run_to_fix_one": "Na pevné nastavenie jednej z možností spustite {commands}.",
    "setting_run_auto_default": "Na návrat k predvolenému nastaveniu spustite '{command}'.",
    "setting_run_auto_again": "Spustite '{command}', aby sa nastavenie znova riadilo jazykom.",
    "setting_run_auto_instead": ("Spustite '{command}', aby sa nastavenie namiesto toho riadilo "
                                 "jazykom."),
    "setting_help_show": "zobrazí aktuálne nastavenie {name} (predvolené)",
    "setting_help_auto_language": "vymaže uložené nastavenie a riadi sa jazykom",
    "config_unsaved": "Nastavenia sa nepodarilo uložiť do {path}: {reason}",
    "config_unreadable": "nedá sa prečítať ({error}); opravte ho alebo odstráňte a skúste to znova",
    "config_not_object": "neobsahuje objekt JSON; opravte ho alebo odstráňte a skúste to znova",

    "location_description": ("Zobrazí alebo nastaví pevné miesto, ktoré má prednosť pred "
                             "geolokáciou podľa IP"),
    "location_help_set": "uloží pevné miesto",
    "location_help_place": "názov miesta alebo 'lat,lng'",
    "location_help_auto": "vymaže pevné miesto a použije geolokáciu podľa IP",
    "location_help_search": "vypíše miesta zodpovedajúce dopytu",
    "location_help_query": "časť názvu miesta",
    "location_auto_tag": "auto (geolokácia podľa IP)",
    "location_run_auto": "Na návrat ku geolokácii podľa IP spustite 'linecast location auto'.",
    "location_set": "Miesto nastavené: {label} ({latlng})",
    "location_auto": "Miesto nastavené na auto (geolokácia podľa IP)",

    "language_description": "Zobrazí alebo nastaví jazyk, ktorým linecast hovorí",
    "language_help_action": ("zobrazí aktuálny jazyk (predvolené), uloží kód jazyka, alebo auto, "
                             "aby sa jazyk riadil terminálom"),
    "language_epilog": ("Jazyky: {codes}; regionálne varianty {variants}. Funguje aj názov locale "
                        "(zh-TW je zh-Hant, pt_BR je pt) a iný dvojpísmenový kód sa zachová pre "
                        "poskytovateľov, ktorí v ňom publikujú (napríklad indické výstrahy), kým "
                        "zvyšok zostane v angličtine."),
    "language_invalid": "'{value}' nie je kód jazyka; vyberte z {codes}",
    "language_unspoken": ("linecast týmto jazykom nehovorí, takže po anglicky, okrem toho, čo v "
                          "ňom má poskytovateľ"),
    "language_default": "predvolené",
    "language_pick": "Spustite 'linecast language <code>' a vyberte jeden z jazykov:",
    "language_variants": "alebo regionálny variant:",
    "language_run_auto": "Spustite 'linecast language auto', aby sa jazyk riadil terminálom.",
    "language_set": "Jazyk nastavený: {code} ({name})",
    "language_auto_locale": "Jazyk nastavený na auto ({code} {name}, z {source})",
    "language_auto_english": "Jazyk nastavený na auto (angličtina)",

    "units_description": "Zobrazí alebo nastaví uprednostňované jednotky merania",
    "units_help_metric": "stupne Celzia, km/h (v niektorých jazykoch m/s), mm a metre všade",
    "units_help_imperial": "stupne Fahrenheita, mph, palce a stopy všade",
    "units_help_auto": "vymaže uložené jednotky a použije jednotky vašej krajiny",
    "units_auto_unknown": "auto: krajina neznáma, preto metrické",
    "units_set_metric": "Jednotky nastavené na metrické (stupne Celzia, km/h alebo m/s, mm, metre)",
    "units_set_imperial": ("Jednotky nastavené na imperiálne (stupne Fahrenheita, mph, palce, "
                           "stopy)"),
    "units_auto": "Jednotky nastavené na auto (metrické; v USA imperiálne)",

    "wind_description": "Zobrazí alebo nastaví jednotku rýchlosti vetra v počasí a na radare",
    "wind_help_kmh": "kilometre za hodinu bez ohľadu na ostatné jednotky",
    "wind_help_ms": "metre za sekundu bez ohľadu na ostatné jednotky",
    "wind_help_mph": "míle za hodinu bez ohľadu na ostatné jednotky",
    "wind_help_kn": "uzly bez ohľadu na ostatné jednotky",
    "wind_help_auto": "vymaže uloženú jednotku vetra a riadi sa jednotkami a jazykom",
    # {units} is the choice as typed, metric or imperial
    "wind_auto_tag": "auto: jednotky {units}, {code}",
    "wind_set": "Rýchlosť vetra nastavená na {unit}",
    "wind_auto": "Rýchlosť vetra nastavená na auto (riadi sa jednotkami a jazykom)",

    "clock_description": ("Zobrazí alebo nastaví uprednostňovaný formát času (12-hodinový alebo "
                          "24-hodinový)"),
    "clock_help_12": "12-hodinový formát všade",
    "clock_help_24": "24-hodinový formát všade",
    "clock_help_auto": "vymaže uložený formát a použije formát vašej krajiny",
    "clock_value": "{n}-hodinový",
    "clock_auto_unknown": "auto: krajina neznáma, preto 24-hodinový",
    "clock_set": "Formát času nastavený na {n}-hodinový",
    "clock_auto": "Formát času nastavený na auto (riadi sa krajinou)",

    "week_description": "Zobrazí alebo nastaví deň, ktorým sa začína týždeň v kalendári Mesiaca",
    "week_help_monday": "týždeň sa všade začína pondelkom",
    "week_help_sunday": "týždeň sa všade začína nedeľou",
    "week_help_saturday": "týždeň sa všade začína sobotou",
    "week_help_auto": "vymaže uložený začiatok týždňa a použije zvyklosť vašej krajiny",
    "week_auto_unknown": "auto: krajina neznáma, preto monday",
    "week_set": "Začiatok týždňa nastavený na {week}",
    "week_auto": "Začiatok týždňa nastavený na auto (riadi sa krajinou)",

    "dewpoint_description": "Zobrazí alebo nastaví čiaru rosného bodu v hodinovom grafe",
    "dewpoint_help_off": "bez čiary rosného bodu v hodinovom grafe",
    "dewpoint_help_on": "rosný bod ako tlmená čiara za hodinovou krivkou teploty",
    "dewpoint_help_auto": "vymaže uložené nastavenie (predvolené je off)",
    "dewpoint_set": "Čiara rosného bodu nastavená na {value}",
    "dewpoint_auto": "Čiara rosného bodu nastavená na auto (predvolené je off)",

    "dates_description": "Zobrazí alebo nastaví kalendár, v ktorom sa píšu dátumy",
    "dates_help_gregorian": "gregoriánske dátumy vo všetkých jazykoch",
    "dates_help_solar_hijri": ("dátumy slnečného kalendára hidžry, občianskeho kalendára Iránu, "
                               "vo všetkých jazykoch"),
    "dates_auto_tag": "auto: solar-hijri s --lang fa, inak gregorian",
    "dates_set": "Dátumy nastavené na kalendár {choice} vo všetkých jazykoch",
    "dates_auto": "Dátumy nastavené na auto (solar-hijri s --lang fa, inak gregorian)",

    "digits_description": "Zobrazí alebo nastaví číslice, ktorými sa píšu čísla",
    "digits_help_latin": "0-9 vo všetkých jazykoch",
    "digits_help_native": ("vlastné číslice jazyka (v perzštine ۰-۹); jazykov bez vlastných "
                           "číslic sa netýka"),
    "digits_auto_tag": "auto: vlastné číslice jazyka, ak ich má, inak 0-9",
    "digits_set_latin": "Číslice nastavené na 0-9 vo všetkých jazykoch",
    "digits_set_native": "Číslice nastavené na vlastné číslice každého jazyka, ak ich má",
    "digits_auto": "Číslice nastavené na auto (vlastné číslice jazyka, ak ich má, inak 0-9)",

    "icons_description": "Zobrazí alebo nastaví uprednostňovanú sadu ikon",
    "icons_help_nerd": "glyfy Nerd Font všade (písmo musí byť Nerd Font)",
    "icons_help_emoji": "štandardné emoji všade",
    "icons_help_plain": "obyčajný Unicode všade",
    "icons_help_auto": "vymaže uložené ikony a zistí ich podľa terminálu",
    "icons_detected": "Zistené podľa terminálu; presmerovaný výstup je vždy plain.",
    "icons_set_nerd": "Ikony nastavené na nerd (glyfy Nerd Font)",
    "icons_set_emoji": "Ikony nastavené na emoji (štandardné emoji)",
    "icons_set_plain": "Ikony nastavené na plain (obyčajný Unicode)",
    "icons_auto": "Ikony nastavené na auto (zistené podľa terminálu)",

    "calendar_description": "Zobrazí alebo nastaví tradičný kalendár zobrazený pri Mesiaci",
    "calendar_help_chinese": "农历 — mesiace od novov v UTC+8",
    "calendar_help_japanese": "旧暦 — rovnaké pravidlá v UTC+9",
    "calendar_help_korean": "음력 — rovnaké pravidlá v UTC+9",
    "calendar_help_vietnamese": "âm lịch — rovnaké pravidlá v UTC+7",
    "calendar_help_thai": "จันทรคติไทย — výpočet Suriyayart, s วันพระ a sviatkami",
    "calendar_help_hawaiian": ("Kaulana Mahina — noci počítané od prvého viditeľného kosáka nad "
                               "Hawaiʻi"),
    "calendar_help_samoan": ("American Samoa — noci počítané od prvého viditeľného kosáka nad "
                             "Pago Pago"),
    "calendar_help_chamorro": "Guam — noci počítané od prvého viditeľného kosáka nad Hagåtña",
    "calendar_help_refaluwasch": "CNMI — tie isté noci, mená v CHamoru a Refaluwasch spolu",
    "calendar_help_islamic": ("Umm al-Qura — dátum hidžry podľa občianskeho pravidla Saudskej "
                              "Arábie, s ramadánom, sviatkami íd a ďalšími sviatkami"),
    # Its own name, as the other calendars' lines open with theirs
    "calendar_help_hebrew": ("Hebrejský kalendár — dátum podľa pevne stanoveného kalendára, s Roš "
                             "ha-šana, Pesachom a ďalšími sviatkami"),
    "calendar_help_icelandic": ("Misseristal — týždne leta a zimy starého islandského kalendára, "
                                "jeho mesiace od Harpa po Einmánuður a jeho pomenované dni a luny"),
    "calendar_help_almanac": ("Old Farmer's Almanac — záhradkárčenie podľa Mesiaca a solunárne "
                              "obdobia"),
    "calendar_help_none": "žiadne riadky kalendára, bez ohľadu na jazyk",
    "calendar_help_auto": "vymaže uložený kalendár a riadi sa jazykom",
    "calendar_natural": ("chinese s --lang zh, japanese s ja, korean s ko, vietnamese s vi, thai s "
                         "th, islamic s fa, ar alebo ur, hebrew s he, icelandic s is; inak none"),
    "calendar_set_none": "Kalendár vypnutý; panel Mesiaca ponechá len riadky fázy",
    "calendar_set_lunisolar": ("Kalendár nastavený na {choice}: panel Mesiaca ukazuje lunárny "
                               "dátum, slnečné obdobie a najbližší sviatok vo všetkých jazykoch"),
    "calendar_set_hawaiian": ("Kalendár nastavený na {choice}: panel Mesiaca pomenuje každú noc — "
                              "pō mahina, jej anahulu a jej radu — vo všetkých jazykoch"),
    "calendar_set_samoan": ("Kalendár nastavený na {choice}: panel Mesiaca pomenuje každú noc "
                            "podľa lunárneho kalendára Americkej Samoy — od Masina Fou po Masina "
                            "Maunā — vo všetkých jazykoch"),
    "calendar_set_chamorro": ("Kalendár nastavený na {choice}: panel Mesiaca pomenuje každú noc "
                              "podľa lunárneho kalendára Guamu — od Sinahen Håcha po Sinahi — vo "
                              "všetkých jazykoch"),
    "calendar_set_refaluwasch": ("Kalendár nastavený na {choice}: panel Mesiaca pomenuje každú noc "
                                 "podľa lunárneho kalendára CNMI, menom v CHamoru s menom v "
                                 "Refaluwasch vedľa neho, vo všetkých jazykoch"),
    "calendar_set_islamic": ("Kalendár nastavený na {choice}: panel Mesiaca ukazuje dátum hidžry "
                             "podľa kalendára Umm al-Qura, nadchádzajúci mesiac a najbližší "
                             "sviatok vo všetkých jazykoch"),
    "calendar_set_hebrew": ("Kalendár nastavený na {choice}: panel Mesiaca ukazuje hebrejský "
                            "dátum, nadchádzajúci mesiac a najbližší sviatok vo všetkých jazykoch"),
    "calendar_set_icelandic": ("Kalendár nastavený na {choice}: panel Mesiaca ukazuje týždeň leta "
                               "alebo zimy, mesiac a pomenované dni a luny starého islandského "
                               "kalendára vo všetkých jazykoch"),
    "calendar_set_thai": ("Kalendár nastavený na {choice}: panel Mesiaca ukazuje lunárny dátum, "
                          "nadchádzajúci วันพระ a najbližší sviatok vo všetkých jazykoch"),
    "calendar_set_almanac": ("Kalendár nastavený na {choice}: panel Mesiaca ukazuje záhradkárske "
                             "pravidlo Old Farmer's Almanac a solunárne obdobia dňa vo všetkých "
                             "jazykoch"),
    "calendar_auto": ("Kalendár nastavený na auto (chinese s --lang zh, japanese s ja, korean s "
                      "ko, vietnamese s vi, thai s th, islamic s fa, ar alebo ur, hebrew s he, "
                      "icelandic s is; inak none)"),

    # The prayers keep the names the sunshine view shows (Fajr, Asr,
    # Isha), and the schools theirs (Hanafi, Shafi'i)
    "hours_description": "Zobrazí alebo nastaví systém hodín, podľa ktorého sunshine počíta deň",
    "hours_help_halachic": ("zmanim podľa Gr\"a: od východu po západ slnka dvanásť hodín, so "
                            "značkami dňa"),
    "hours_help_halachic_mga": ("zmanim podľa Magen Avraham: od alot po tzeit, sedemdesiatdva "
                                "minút na každej strane"),
    "hours_help_roman": "dvanásť horae cez deň, štyri vigiliae v noci",
    "hours_help_japanese": "不定時法 — šesť koku dňa a šesť noci, podľa zvonov obdobia Edo",
    "hours_help_islamic": ("časy modlitieb, od Fajr po Isha, podľa konvencie krajiny, a pôst v "
                           "ramadáne"),
    "hours_help_islamic_hanafi": "to isté s Asr podľa školy Hanafi",
    "hours_help_islamic_shafii": "to isté s Asr podľa školy Shafi'i",
    "hours_help_method": "konvencia {name}",
    "hours_help_swahili": ("svahilský čas: saa 1 asubuhi o siedmej ráno, saa 1 usiku o siedmej "
                           "večer"),
    "hours_help_none": "žiadne hodiny, bez ohľadu na jazyk",
    "hours_help_auto": "vymaže uložené hodiny a riadi sa jazykom",
    "hours_natural": "swahili s --lang sw, inak none",
    "hours_run_to_choose": "Na počítanie dňa v jednom z nich spustite {commands}.",
    "hours_run_auto": "Na vymazanie nastavenia spustite '{command}'.",
    "hours_set_none": "Hodiny vypnuté; sunshine ponechá občiansky čas",
    "hours_set_halachic": ("Hodiny nastavené na {choice}: sunshine počíta deň podľa zmanim Gr\"a: "
                           "dvanásť hodín od východu po západ slnka a značky dňa od alot po "
                           "tzeit"),
    "hours_set_halachic_mga": ("Hodiny nastavené na {choice}: sunshine počíta deň podľa zmanim "
                               "Magen Avraham: dvanásť hodín od alot po tzeit, sedemdesiatdva "
                               "minút pred východom a po západe slnka"),
    "hours_set_roman": ("Hodiny nastavené na {choice}: sunshine počíta deň podľa dvanástich horae "
                        "dňa a štyroch vigiliae noci"),
    "hours_set_japanese": ("Hodiny nastavené na {choice}: sunshine počíta deň podľa šiestich koku "
                           "dňa a noci, od 明六つ po 暮六つ, ako ich odbíjali zvony obdobia Edo"),
    "hours_set_islamic": ("Hodiny nastavené na {choice}: sunshine delí deň časmi modlitieb, od "
                          "Fajr po Isha, podľa konvencie krajiny, a ukazuje pôst v ramadáne"),
    "hours_set_swahili": ("Hodiny nastavené na {choice}: sunshine počíta deň podľa svahilského "
                          "času: dvanásť hodín od šiestej ráno a dvanásť od šiestej večer, saa 1 "
                          "asubuhi o siedmej"),
    "hours_set_islamic_hanafi": ("Hodiny nastavené na {choice}: sunshine delí deň časmi modlitieb "
                                 "s neskorším Asr školy Hanafi"),
    "hours_set_islamic_shafii": ("Hodiny nastavené na {choice}: sunshine delí deň časmi modlitieb "
                                 "s Asr školy Shafi'i, bez ohľadu na krajinu"),
    "hours_set_method": ("Hodiny nastavené na {choice}: sunshine delí deň časmi modlitieb podľa "
                         "konvencie {name}, bez ohľadu na krajinu"),
    "hours_auto": "Hodiny nastavené na auto (swahili s --lang sw, inak none)",

    "culture_description": ("Zobrazí alebo nastaví tradíciu oblohy, ktorú kreslí príkaz sky: čie "
                            "súhvezdia a mená hviezd používa"),
    "culture_help_none": "obloha IAU bez ohľadu na jazyk",
    "culture_help_auto": "vymaže uloženú tradíciu a riadi sa jazykom",
    "culture_natural": "chinese s --lang zh; inak obloha IAU",
    "culture_run_to_fix": ("Na pevné nastavenie jednej z nich spustite 'linecast culture NAME'; "
                           "zoznam vypíše 'linecast culture --help'."),
    "culture_set_none": "Tradícia vypnutá; obloha ponechá súhvezdia a mená IAU",
    # {title} is SKY_CULTURES's adjective, which agrees with "tradícia";
    # it stands in brackets so nothing else need agree with it
    "culture_set": ("Tradícia nastavená na {choice} ({title}): obloha kreslí jej súhvezdia a mená "
                    "hviezd vo všetkých jazykoch"),
    "culture_auto": "Tradícia nastavená na auto (chinese s --lang zh; inak obloha IAU)",
}


DOCTOR = {
    "paths": "cesty",
    "terminal": "terminál",
    "preferences": "predvoľby",
    "environment": "prostredie",
    "providers": "poskytovatelia",
    "version": "verzia",
    "platform": "platforma",
    "install": "inštalácia",
    "settings": "nastavenia",
    "cache": "vyrovnávacia pamäť",
    "map_tiles": "mapové dlaždice",
    "color": "farby",
    "size": "veľkosť",
    "icons": "ikony",
    "glyph_check": "test glyfov",
    "glyph_width": "šírka glyfov",
    "theme": "motív",
    "right_to_left": "sprava doľava",
    "script_check": "test písma",
    "units": "jednotky",
    "wind": "vietor",
    "clock": "čas",
    "dewpoint": "rosný bod",
    "week": "týždeň",
    "dates": "dátumy",
    "digits": "číslice",
    "location": "miesto",
    "language": "jazyk",
    "calendar": "kalendár",
    "culture": "tradícia",
    "hours": "hodiny",
    "install_temporary": "dočasná (get.sh); `pip install linecast` ju zachová",
    "settings_exists": "existuje; {keys}",
    "settings_ignored": "{name} (ignorované)",
    "settings_no_keys": "žiadne kľúče",
    "not_created": "zatiaľ nevytvorené",
    "cache_exists": "existuje; {count} súborov, {size}",
    "cache_exists_one": "existuje; {count} súbor, {size}",
    "cache_exists_few": "existuje; {count} súbory, {size}",
    "more_than": "viac ako {count}",
    "cache_writable": "zapisovateľná",
    "cache_not_writable": "NEZAPISOVATEĽNÁ ({reason})",
    "map_tiles_size": "z toho {size} (limit {cap}, čistí sa pri spustení maps)",
    "cache_legacy": ("staršie umiestnenie; po jeho odstránení prevezme úlohu "
                     "~/Library/Caches/linecast"),
    "size_unknown": "neznáma (nie je terminál)",
    "unset": "nenastavené",
    "set": "nastavené",
    "not_tty": "stdout nie je tty",
    "theme_classic": "pevná paleta (--classic-colors)",
    "theme_probed": "paleta terminálu (zistená dopytom)",
    "theme_not_tty": "pevná paleta (bez dopytu: stdout nie je tty)",
    "theme_no_answer": "pevná paleta (terminál na dopyt neodpovedal)",
    "theme_tmux": "vnútri {name}; odovzdávanie palety terminálu vyžaduje tmux 3.6 alebo novší",
    "icons_nerd": "nerd font (tento terminál obsahuje glyfy)",
    "icons_emoji": ("emoji (interaktívny terminál; ak je vaše písmo Nerd Font, spustite 'linecast "
                    "icons nerd')"),
    "icons_plain_not_tty": "plain (stdout nie je tty)",
    "icons_plain_console": ("plain (o tejto konzole nie je známe, že kreslí emoji; sadu vyberie "
                            "'linecast icons')"),
    "glyphs_measured": "vlastné odpovede tohto terminálu",
    "glyphs_assumed": "predpoklad; terminál na dopyt neodpovedal",
    "bidi_off": "bez usporiadania (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminál (LINECAST_BIDI=terminal) usporiada každý úsek a spojí písmená "
                          "tam, kam ich linecast rozmiestni"),
    "bidi_terminal_known": ("{terminal} usporiada každý úsek a spojí písmená tam, kam ich linecast "
                            "rozmiestni"),
    "bidi_misplaces": ("{terminal} kreslí to, čo nasleduje za textom sprava doľava, príliš vpravo, "
                       "a to linecast nedokáže opraviť: na perzštinu, arabčinu alebo hebrejčinu "
                       "použite iný terminál"),
    "bidi_reads_backwards": ("ak sa perzština, arabčina alebo hebrejčina číta odzadu, terminál má "
                             "vlastné obojsmerné vykresľovanie vypnuté: nastavte "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast usporiada a spojí písmená a požiada terminál, aby ich nakreslil "
                      "tak, ako sú odoslané"),
    "bidi_tmux": ("vnútri tmux sa požiadavka dostane k vonkajšiemu terminálu len so 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "príliv a odliv {units} ({source})",
    "location_auto": "auto (geolokácia podľa IP)",
    "nothing_set": "nič nenastavené",
    "providers_skipped": "vynechané (--offline)",
}
