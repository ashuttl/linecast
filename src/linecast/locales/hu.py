"""Hungarian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

Hungarian puts its case endings on the word, and an ending's vowel
follows the word's (-ban/-ben, -tól/-től).  A slot is never given an
ending here unless every value it can take ends in the same word: a
temperature always ends in "fok" ("−2 fokig"), a clock hour in "óra"
("16 óra körül"), and -kor and -ig do not change ("20:00-ig").  A place
name takes no ending at all: it stands before a colon or a comma, or as
the owner in a possessive ("Budapest időjárása").  The weather prose
follows HungaroMet's forecasts: "derült", "erősen felhős", "zápor,
zivatar", "a köd feloszlik", "50-60 km/h-s széllökések".
"""


LANGUAGE_NAME = "Magyar"


SETTINGS = {
    "decimal": ",",
}


DAY_NAMES = ["H", "K", "Sze", "Cs", "P", "Szo", "V"]


FULL_DAY_NAMES = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap"]


# The Academy's abbreviations, with their full stops
MONTHS = ["jan.", "febr.", "márc.", "ápr.", "máj.", "jún.",
          "júl.", "aug.", "szept.", "okt.", "nov.", "dec."]
FULL_MONTHS = ["január", "február", "március", "április", "május", "június",
               "július", "augusztus", "szeptember", "október", "november", "december"]


# The chart's axis takes three letters, without the stops
CHART_MONTHS = ["jan", "feb", "már", "ápr", "máj", "jún",
                "júl", "aug", "szep", "okt", "nov", "dec"]


# The Iranian months as hu.wikipedia's Iráni naptár lists them, lower
# case as Hungarian writes every month
SOLAR_HIJRI_MONTHS = {
    "farvardin": "farvardin",
    "ordibehesht": "ordibehest",
    "khordad": "hordád",
    "tir": "tir",
    "mordad": "mordád",
    "shahrivar": "sahrivar",
    "mehr": "mehr",
    "aban": "ábán",
    "azar": "ázar",
    "dey": "dej",
    "bahman": "bahman",
    "esfand": "eszfand",
}


# "szept. 27.": the day takes its ordinal stop
MONTH_DAY = "{month} {day}."


MOON_PHASES = ["Újhold", "Növő sarló", "Első negyed", "Növő hold",
               "Telihold", "Fogyó hold", "Utolsó negyed", "Fogyó sarló"]


# The keys and what they do, as noun phrases, the way Hungarian
# software labels its commands
HELP = {
    "settings": "beállítások",
    "save_settings": "Változtatások mentése",
    "unsaved": "nincs mentve",
    "saved": "mentve",
    "settings_saved": "Mentve alapértelmezettként.",
    "hint_colors": "színek",
    "hint_mode": "mód",
    "hint_view": "nézetváltás",
    "weather_views": "előrejelzés / hónap / év",
    "month_colors": "hőmérséklet / eltérés az átlagtól",
    "history_refresh": "óránkénti előzmények frissítése",
    "hint_help": "súgó",
    "key_wheel": "görgő",
    "key_space": "szóköz",
    "key_hover": "rámutatás",
    "key_click": "kattintás",
    "key_drag": "húzás",
    "key_enter": "enter",
    "forecast": "az előrejelzés böngészése",
    "now": "vissza a jelenhez",
    "alert": "figyelmeztetés olvasása",
    "radar_hover": "figyelmeztetések, hőmérséklet és szél olvasása",
    "browser": "figyelmeztetés megnyitása böngészőben",
    "refresh": "az előrejelzés frissítése",
    "time30": "idő léptetése 30 perccel",
    "time15": "idő léptetése 15 perccel",
    "year": "nap / év nézet",
    "bar_colors": "oszlopok színezése",
    "sun_times": "napkelte és napnyugta ideje",
    "turn_moon": "a Hold forgatása",
    "hide_text": "szöveg elrejtése / megjelenítése",
    "calendar": "korong / naptár nézet",
    "months": "léptetés hónaponként",
    "years": "léptetés évenként",
    "days": "léptetés naponként",
    "ends": "eleje / vége",
    "tide_views": "nap / hónap / év / összetétel nézet",
    "tide_views_no_year": "nap / hónap nézet",
    "tide_times": "vízállás abban az órában",
    "moon_times": "holdfázis, kelte és nyugta",
    "day": "nap megnyitása korong nézetben",
    "look": "körülnézés",
    "target": "ugrás a célra; újra: a kelés idejére",
    "figures": "csillagképek alakjai / nevei",
    "cultures": "égbolt-hagyományok",
    "calendars": "hagyományos naptárak",
    "play_time": "idő lejátszása: óra / nap / hét másodpercenként",
    "compass": "É, ÉK, K, DK, D, DNy, Ny, ÉNy felé nézés",
    "zenith": "nézés egyenesen felfelé",
    "moon": "a Hold felé nézés, ha fent van",
    "frames": "képkockák léptetése és szünet",
    "play": "lejátszás / szünet (a szünet visszavisz a jelenhez)",
    "temperature": "hőmérséklet-réteg",
    "wind": "szélréteg",
    "alerts": "figyelmeztetési réteg",
    "theme": "téma választása",
    "satellite": "radar / műhold",
    "help_title": "billentyűk",
    "help_close": "esc bezárás",
    "help_pan": "mozgatás",
    "help_hover": "azonosítás",
    "help_zoom": "nagyítás",
    "help_search": "keresés",
    "help_keys": "ez a lista",
    "help_quit": "kilépés",
}


WEATHER = {
    "month_temperature": "Óránkénti hőmérséklet",
    "month_departure": "Eltérés a(z) {span} óránkénti átlagától",
    "month_from_average": "{value} az átlagtól",
    "month_at_average": "átlag",
    "month_estimate": "Friss modellbecslés",
    "month_repeat": "Ismétlődő óra: a két érték átlaga",
    "month_small": "Ehhez a nézethez legalább {cols} oszlop és {rows} sor szükséges.",
    "month_loading": "Óránkénti előzmények betöltése…",
    "month_unavailable": "Az óránkénti előzmények nem érhetők el.",
    "month_partial": "Az óránkénti előzmények egy része nem érhető el.",
    "month_average": "Átlag: azonos óra, hét napon belüli dátumok, tíz év.",
    "month_rows": "Alacsony terminálon soronként két nap; mutasson rá mindkettő leolvasásához.",
    "month_missing": "A hiányzó órák üresek; az ismétlődő órák átlaga jelenik meg.",
    "month_extremes": "Jobb oszlop: az egyes sorok legkisebb és legnagyobb óránkénti értéke.",
    # "V 27.": the day of the month takes its ordinal stop
    "day_of_month": "{d}.",
    "today": "Ma",
    "today_short": "ma",
    # "{day}-i" would put an ending on a day name or a date; "not
    # today's" says it, with the day beside it
    "forecast_stale": "Ez az előrejelzés nem mai ({day}); újabbat nem sikerült letölteni.",
    "forecast_stale_at": ("Ez az előrejelzés nem mai ({day}); {time}-kor sem sikerült "
                          "újabbat letölteni."),
    "forecast_fetching": "Újabb előrejelzés letöltése…",
    "loading": "Betöltés",
    "alerts_unavailable": "A figyelmeztetéseket nem sikerült ellenőrizni.",
    "alerts_stale": "Figyelmeztetések állapota: {when}; újabbakat nem sikerült lekérni.",
    "retry_run": "Próbálja újra a parancs ismételt futtatásával.",
    "retry_key": "Az újrapróbálkozáshoz nyomja meg az r billentyűt.",
    "credit_forecast": "Időjárási adatok: {source}",
    "credit_alerts": "Figyelmeztetések: {source}",
    "credit_current": "Aktuális időjárás: {source}",
    # The station's name takes no ending: "Megfigyelés: Budapest-Lőrinc,
    # 14:00, 12 km-re"
    "credit_observed": "Megfigyelés: {place}, {time}, {distance} távolságra",
    "metric_unit_sep": "\u00a0",
    "unit_kmh": "km/h",
    "unit_ms": "m/s",
    "unit_mph": "mph",
    "unit_kn": "csomó",
    "unit_mm": "mm",
    "unit_km": "km",
    "unit_mi": "mérföld",
    "unit_cm": "cm",
    "feels": "hőérzet",
    "wind": "Szél",
    "gusts": "széllökés",
    "humidity": "Páratartalom",
    "chance": "{p} esély",
    "chance_of": "{p} eséllyel {what}",
    "amount_between": "{amount} {a} és {b} között",
    "amount_all_day": "{amount} egész nap",
    "cloud": "Felhőzet {p}",
    "heaviest_around": "legerősebb {time} körül",
    "dew_pt": "Harmatpont",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    "metric_unit_sep_prose": "\u00a0",
    "precip_inch_prose": "{n}\u00a0hüvelyk",
    # The wind in a sentence is an adjective of the gusts, as HungaroMet
    # writes it: "60 km/h-s széllökések".  The ending follows the unit
    # as it is read: kilométer per órás, méter per szekundumos.
    "unit_kmh_prose": "km/h-s",
    "unit_ms_prose": "m/s-os",
    "unit_mph_prose": "mph-s",
    "unit_kn_prose": "csomós",
    # -ig keeps its shape after any time: "V 20:00-ig"
    "until": "{time}-ig",
    "sentence_end": ".",
    "sentence_join": ". ",
    # The felt temperature is the hőérzet; it is higher or lower
    "feels_humid": "A magas páratartalom miatt a hőérzet magasabb",
    "feels_sun": "A napsütés miatt a hőérzet magasabb",
    "feels_wind": "A szél miatt a hőérzet alacsonyabb",
    "feels_dry": "A száraz levegő miatt a hőérzet alacsonyabb",
    # "A mai legmagasabb hőmérséklet 5 fokkal alacsonyabb lesz, mint a
    # tegnapi": the high is higher or lower, as HungaroMet has it, and
    # the difference takes -kal, which "fok" fixes as -kal.
    "degrees": "{n}\u00a0fok",
    "degrees_diff": "{n}\u00a0fokkal",
    "same_temp": "nagyjából ugyanannyi lesz, mint {ref_day}",
    "bit_warmer": "valamivel magasabb lesz, mint {ref_day}",
    "bit_cooler": "valamivel alacsonyabb lesz, mint {ref_day}",
    "warmer": "magasabb lesz, mint {ref_day}",
    "cooler": "alacsonyabb lesz, mint {ref_day}",
    "much_warmer": "jóval magasabb lesz, mint {ref_day}",
    "much_cooler": "jóval alacsonyabb lesz, mint {ref_day}",
    "warmer_by": "{diff} magasabb lesz, mint {ref_day}",
    "cooler_by": "{diff} alacsonyabb lesz, mint {ref_day}",
    "today_subj": "A mai legmagasabb hőmérséklet",
    "tomorrow_subj": "A holnapi legmagasabb hőmérséklet",
    "yesterday": "a tegnapi",
    "today_ref": "a mai",
    "will_be": "{subject} {comparison}",
    "will_be_then": "A legmagasabb hőmérséklet {comparison}",
    "high_up_to": "{time} {temp}ig emelkedik a hőmérséklet",
    "high_only_up_to": "{time} csak {temp}ig emelkedik a hőmérséklet",
    "highs_warmer": "{day} melegebb lesz",
    "highs_cooler": "{day} hűvösebb lesz",
    "highs_much_warmer": "{day} jóval melegebb lesz",
    "highs_much_cooler": "{day} jóval hűvösebb lesz",
    "highs_then_cooler": "{change}, majd {then} ismét hűvösebb",
    "highs_then_warmer": "{change}, majd {then} ismét melegebb",
    # The precipitation.  What is falling now is known, so it takes the
    # article ({desc_def}: "az eső", "a havazás"); what is to come is new,
    # and goes bare before its verb ("16 óra körül eső kezdődik").  A
    # turn is a verb phrase of its own, by what it turns to
    # ({peak_art}: "havazásba megy át", "zivatarrá erősödik").  Rain,
    # drizzle and snow begin ("kezdődik"); showers and storms form
    # ("alakul ki"), which the "_zt" forms say, and last the day as
    # "egész nap zápor várható", not as the one shower holding on.
    "ending": "{desc_def} {time} megszűnik",
    "continuing": "{desc_def} egész nap kitart",
    "continuing_zt": "Egész nap {desc} várható",
    "ending_becoming": "{desc_def} {peak_time} {peak_art}, majd {time} megszűnik",
    "continuing_becoming": "{desc_def} {peak_time} {peak_art}, és egész nap kitart",
    "continuing_becoming_zt": "Egész nap {desc} várható, amely {peak_time} {peak_art}",
    "starting": "{time} valószínűleg {desc} kezdődik",
    "starting_zt": "{time} valószínűleg {desc} alakul ki",
    "starting_becoming": "{time} valószínűleg {desc} kezdődik, majd {peak_time} {peak_art}",
    "starting_becoming_zt": "{time} valószínűleg {desc} alakul ki, majd {peak_time} {peak_art}",
    "starting_span": "{time} {desc} valószínű",
    "starting_span_becoming": "{time} {desc} valószínű, majd {peak_time} {peak_art}",
    "starting_span_heavier": "{time} {desc} valószínű, majd {peak_time} felerősödik",
    "starting_chance": "{time} {desc} előfordulhat",
    "starting_chance_becoming": "{time} {desc} előfordulhat, majd {peak_time} {peak_art}",
    "starting_sure": "{time} {desc} kezdődik",
    "starting_sure_zt": "{time} {desc} alakul ki",
    "starting_sure_becoming": "{time} {desc} kezdődik, majd {peak_time} {peak_art}",
    "starting_sure_becoming_zt": "{time} {desc} alakul ki, majd {peak_time} {peak_art}",
    "continuing_night": "{desc_def} egész éjjel kitart",
    "continuing_night_zt": "Egész éjjel {desc} várható",
    "continuing_night_becoming": "{desc_def} {peak_time} {peak_art}, és egész éjjel kitart",
    "continuing_night_becoming_zt": "Egész éjjel {desc} várható, amely {peak_time} {peak_art}",
    "ending_heavier": "{desc_def} {peak_time} felerősödik, majd {time} megszűnik",
    "continuing_heavier": "{desc_def} {peak_time} felerősödik, és egész nap kitart",
    "continuing_heavier_zt": "Egész nap {desc} várható, amely {peak_time} felerősödik",
    "continuing_night_heavier": "{desc_def} {peak_time} felerősödik, és egész éjjel kitart",
    "continuing_night_heavier_zt": "Egész éjjel {desc} várható, amely {peak_time} felerősödik",
    "starting_heavier": "{time} valószínűleg {desc} kezdődik, majd {peak_time} felerősödik",
    "starting_heavier_zt": "{time} valószínűleg {desc} alakul ki, majd {peak_time} felerősödik",
    "starting_chance_heavier": "{time} {desc} előfordulhat, majd {peak_time} felerősödik",
    "starting_sure_heavier": "{time} {desc} kezdődik, majd {peak_time} felerősödik",
    "starting_sure_heavier_zt": "{time} {desc} alakul ki, majd {peak_time} felerősödik",
    # Over a span of hours nothing begins or forms: it is expected,
    # "17 óra és 20 óra között eső várható".  The end after a start said
    # apart follows "és", as a turn before it has taken "majd"
    "starting_sure_span": "{time} {desc} várható",
    "starting_ending": "{sentence}, és {time} megszűnik",
    "more_later": "{time} újabb {desc} várható",
    # The amount a sentence gives, {amount} below.  "Mintegy", as the
    # hour beside it has taken "körül"
    "snow_about": "mintegy {amt}",
    "snow_about_inch": "mintegy egy hüvelyk",
    "snow_under_inch": "kevesebb mint egy hüvelyk",
    # "Estére mintegy 5 cm hó hullhat": by a time is its -ra/-re form,
    # the "_by" parts of the day below
    "snow_by": "{time} {amount} hó hullhat",
    "snow_first": "kezdetben {amount} hó hullhat",
    "snow_more_ending": "{sentence}, addig még {amount} hó hullhat",
    "snow_more_by": "{sentence}, {time} még {amount} hó hullhat",
    "snow_in_all": "{sentence}, összesen {amount}",
    "fog_ending": "A köd {time} feloszlik",
    "fog_continuing": "A köd egész nap megmarad",
    "fog_continuing_night": "A köd egész éjjel megmarad",
    "fog_starting": "{time} köd képződik",
    "fog_starting_ending": "{time} köd képződik, amely {end} feloszlik",
    "shortly": "hamarosan",
    "in_about_an_hour": "körülbelül egy óra múlva",
    "in_a_couple_hours": "néhány óra múlva",
    "around": "{time} körül",
    "around_noon": "dél körül",
    # Tomorrow's hours and a span of them, "óra" said once: "17 és 20
    # óra között".  "Körül" and "között" stand after the bare word, so
    # noon and midnight go by their names: "dél körül", "21 óra és
    # éjfél között"
    "around_tomorrow": "holnap {time} körül",
    "span_hours": "{from} és {end} között",
    "span_hours_tomorrow": "holnap {from} és {end} között",
    "noon": "dél",
    "midnight": "éjfél",
    "same_time": "ekkor",
    "same_time_by": "addigra",
    "same_part_later": "később",
    "overnight": "éjjel",
    "early_tomorrow_morning": "holnap kora reggel",
    "tomorrow_morning": "holnap délelőtt",
    "tomorrow_afternoon": "holnap délután",
    "tomorrow_evening": "holnap este",
    "on_day": "{day}",
    "then_early_morning": "kora reggel",
    "then_morning": "délelőtt",
    "then_later_morning": "késő délelőtt",
    "then_afternoon": "délután",
    "then_later_afternoon": "késő délután",
    "then_evening": "este",
    "then_later_evening": "késő este",
    "this_morning": "ma délelőtt",
    "this_afternoon": "ma délután",
    "this_evening": "ma este",
    "tonight": "ma éjjel",
    "this_morning_by": "délelőttre",
    "this_afternoon_by": "délutánra",
    "this_evening_by": "estére",
    "tonight_by": "késő estére",
    "tomorrow_morning_by": "holnap reggelre",
    "tomorrow_afternoon_by": "holnap délutánra",
    "tomorrow_evening_by": "holnap estére",
    "sky_clearing": "{time} kitisztul az ég",
    "sky_clouding": "{time} beborul az ég",
    "on_full_day": "{day}",
    # The hedges as HungaroMet writes them: "zápor előfordulhat", "eső
    # valószínű", "eső várható"
    "rain_next_chance": "{time} {desc} előfordulhat",
    "rain_next_likely": "{time} {desc} valószínű",
    "rain_next": "{time} {desc} várható",
    # "csütörtökön és pénteken", "szombattól hétfőig": the days' forms
    # are in DAY_SPANS
    "on_two_days": "{first} és {second}",
    "from_day_to_day": "{first} {last}",
    "rain_run_heaviest": "{sentence}, legerősebben {day}",
    "tomorrow_and_day": "holnap és {second}",
    "from_tomorrow_to_day": "holnaptól {last}",
    "on_tomorrow": "holnap",
    "rain_run_with": "{sentence}, {day} {with} is",
    "rain_run_then": "{sentence}, majd {day} {with}",
    "rain_run_heaviest_with": "{sentence}, legerősebben {day}, amikor {with} is lehet",
    "gusts_to": "{time} {speed} széllökések várhatók",
    "with_gusts": "{sentence}, {speed} széllökésekkel",
    "freeze_tonight": "{time} fagypont alá, {temp}ig süllyed a hőmérséklet",
    "freeze_light": "{time} fagypont alá süllyed a hőmérséklet",
    "feels_ahead_hot": "A hőérzet {time} akár {temp} is lehet",
    "feels_ahead_hot_humid": "A magas páratartalom miatt a hőérzet {time} akár {temp} is lehet",
    "feels_ahead_hot_sun": "A napsütés miatt a hőérzet {time} akár {temp} is lehet",
    "feels_ahead_cold": "A hőérzet {time} akár {temp} is lehet",
    "feels_ahead_cold_wind": "A szél miatt a hőérzet {time} akár {temp} is lehet",
    "past_precip": "Az elmúlt 24\u00a0órában {amt} {ptype} hullott",
    "snow": "hó",
    "rain": "eső",
    # Freezing rain and drizzle, which the "Mix" days hold
    "mixed_precip": "ónos csapadék",
    "Snow": "Hó",
    "Rain": "Eső",
    "Mix": "Ónos eső",
    "alert_unnamed": "Ismeretlen",
    "q_to_close": "q: bezárás",
    "o_to_open": "o: megnyitás böngészőben",
    "scroll": "görgetés",
    "space_to_now": "szóköz: vissza a jelenhez",
    "hist_near_avg": "átlagos",
    # "3°-kal": the degree sign is read "fok"
    "hist_above_avg": "{diff}-kal az átlag felett",
    "hist_below_avg": "{diff}-kal az átlag alatt",
    "avg": "átlag",
    "of_water": "{amt} víz",
}


# HungaroMet's categories of cloud: derült, gyengén, közepesen, erősen
# felhős, borult
CONDITIONS = {
    0: "Derült", 1: "Gyengén felhős", 2: "Közepesen felhős", 3: "Borult",
    45: "Köd", 48: "Zúzmarás köd",
    51: "Gyenge szitálás", 53: "Szitálás", 55: "Erős szitálás",
    56: "Ónos szitálás", 57: "Ónos szitálás",
    61: "Gyenge eső", 63: "Eső", 65: "Erős eső",
    66: "Ónos eső", 67: "Ónos eső",
    71: "Gyenge havazás", 73: "Havazás", 75: "Erős havazás", 77: "Hószemcse",
    80: "Gyenge zápor", 81: "Zápor", 82: "Erős zápor",
    85: "Hózápor", 86: "Erős hózápor",
    95: "Zivatar", 96: "Zivatar", 99: "Zivatar",
    "mostly_cloudy": "Erősen felhős",
}


# Singular, as HungaroMet has them: "délután zápor valószínű"
PRECIP = {
    51: "gyenge szitálás", 53: "szitálás", 55: "erős szitálás",
    56: "ónos szitálás", 57: "ónos szitálás",
    61: "gyenge eső", 63: "eső", 65: "erős eső",
    66: "ónos eső", 67: "ónos eső",
    71: "gyenge havazás", 73: "havazás", 75: "erős havazás", 77: "hószemcse",
    80: "gyenge zápor", 81: "zápor", 82: "erős zápor",
    85: "hózápor", 86: "erős hózápor",
    95: "zivatar", 96: "zivatar", 99: "zivatar",
}


# Showers and storms form rather than begin, and last the day as "egész
# nap zápor várható"
PRECIP_CLASSES = {"_zt": {80, 81, 82, 85, 86, 95, 96, 99}}


# What is falling now, with the article: "az eső", "a havazás"
PRECIP_DEFINITES = {
    51: "a gyenge szitálás", 53: "a szitálás", 55: "az erős szitálás",
    56: "az ónos szitálás", 57: "az ónos szitálás",
    61: "a gyenge eső", 63: "az eső", 65: "az erős eső",
    66: "az ónos eső", 67: "az ónos eső",
    71: "a gyenge havazás", 73: "a havazás", 75: "az erős havazás", 77: "a hószemcse",
    80: "a gyenge zápor", 81: "a zápor", 82: "az erős zápor",
    85: "a hózápor", 86: "az erős hózápor",
    95: "a zivatar", 96: "a zivatar", 99: "a zivatar",
}


# A turn to each, as the verb phrase the turn takes: rain goes over
# into snow ("havazásba megy át"), as the forecasts say; showers
# strengthen into storms ("zivatarrá erősödik").  The week sentence's
# {with_art} is not used, so these are the turn's alone.
PRECIP_PARTITIVES = {
    51: "gyenge szitálásba megy át", 53: "szitálásba megy át",
    55: "erős szitálásba megy át",
    56: "ónos szitálásba megy át", 57: "ónos szitálásba megy át",
    61: "gyenge esőbe megy át", 63: "esőbe megy át", 65: "erős esőbe megy át",
    66: "ónos esőbe megy át", 67: "ónos esőbe megy át",
    71: "gyenge havazásba megy át", 73: "havazásba megy át",
    75: "erős havazásba megy át", 77: "hószemcsébe megy át",
    80: "gyenge záporba megy át", 81: "záporba megy át", 82: "erős záporba megy át",
    85: "hózáporba megy át", 86: "erős hózáporba megy át",
    95: "zivatarrá erősödik", 96: "zivatarrá erősödik", 99: "zivatarrá erősödik",
}


# "On" a day is its superessive: hétfőn, szerdán, pénteken; Sunday
# stays as it is.  The abbreviations take no ending, so the full forms
# stand in.
ON_DAY = {0: "hétfőn", 1: "kedden", 2: "szerdán", 3: "csütörtökön", 4: "pénteken",
          5: "szombaton", 6: "vasárnap"}


ON_FULL_DAY = {0: "hétfőn", 1: "kedden", 2: "szerdán", 3: "csütörtökön", 4: "pénteken",
               5: "szombaton", 6: "vasárnap"}


# "csütörtökön és pénteken", "szombattól hétfőig"
DAY_SPANS = {
    "and_first": {0: "hétfőn", 1: "kedden", 2: "szerdán", 3: "csütörtökön", 4: "pénteken",
                  5: "szombaton", 6: "vasárnap"},
    "and_second": {0: "hétfőn", 1: "kedden", 2: "szerdán", 3: "csütörtökön", 4: "pénteken",
                   5: "szombaton", 6: "vasárnap"},
    "from": {0: "hétfőtől", 1: "keddtől", 2: "szerdától", 3: "csütörtöktől", 4: "péntektől",
             5: "szombattól", 6: "vasárnaptól"},
    "to": {0: "hétfőig", 1: "keddig", 2: "szerdáig", 3: "csütörtökig", 4: "péntekig",
           5: "szombatig", 6: "vasárnapig"},
}


# A place name takes no ending: it is the owner ("Budapest
# időjárása") or stands alone after a colon
LOCATIONS = {
    "locations": "Helyek",
    "add": "Hely hozzáadása",
    "clear": "Legutóbbi helyek törlése",
    "loading": "{name} betöltése…",
    "failed": "Nem sikerült betölteni {name} időjárását. Próbálja újra.",
    "save": "{name} mentése alapértelmezettként",
    "saved": "{name} lett az alapértelmezett hely minden nézetben.",
    "save_failed": "Nem sikerült menteni az alapértelmezett helyet. Próbálja újra.",
    "place_failed": "Nem sikerült betölteni: {name}. Próbálja újra.",
}


RADAR = {
    "loading": "betöltés…",
    "hint": "szóköz lejátszás/szünet · görgetés/←→ léptetés · +/- nagyítás · húzás / wasd mozgatás · 1 hőmérséklet · 2 szél · c téma · v műhold · q kilépés",
    "theme": "téma",
    "now": "most",
    # "Budapesttől 12 km-re északkeletre" would put -tól on the place;
    # the place comes first, and the distance after a comma
    "near": "{name}, {dist} {unit} {dir}",
    # É, K, D, Ny, and between them ÉK, DK, DNy, ÉNy; the sixteen points
    # join them as Hungarian does, ÉÉK, KDK, NyDNy
    "compass": "É ÉK K DK D DNy Ny ÉNy",
    "forecast": "előrejelzés",
    "echo_pct": "{pct}% visszaverődés",
    "cloud_pct": "{pct}% felhőzet",
    "water": "víz",
    "radar_unavailable": "a radar nem érhető el ({err})",
    "credit_model": "Csapadékmodell: {source} (itt nincs radar)",
    "no_frames": "nincsenek radarképek",
}


MAPS = {
    "unit_m": "m",
    "unit_km": "km",
    "unit_ft": "láb",
    "unit_mi": "mérföld",
    "hint": "wasd · v nézet · / keresés · ? súgó",
    "hint_route": "r útvonal · n törlés",
    "credit_terrain": "Domborzat: {source}",
    "credit_lights": "Fények: {source}",
    "credit_clouds": "Felhők: {source}",
    "credit_lake_depths": "Tómélység: {source}",
    "credit_directions": "Útvonal: {source}",
    "unavailable": "a domborzat nem érhető el ({err})",
    "streets_unavailable": "az utcatérkép csempéi nem érhetők el ({err})",
    "offline": "nincsenek csempék",
    "mode_terrain": "domborzat",
    "mode_street": "utca",
    # "a Nap Budapest fölött" would need the place in its own form; the
    # Sun is at the zenith, and the place follows a colon
    "sun_over": "a Nap a zenitben: {place}",
    "search_prompt": "helyek keresése",
    "search_dest_prompt": "úti cél keresése",
    "search_origin_prompt": "kiindulási pont keresése",
    "search_hint": "↑↓ kiválasztás · enter ugrás · esc bezárás",
    "search_none": "nincs találat",
    "search_error": "a keresés nem érhető el",
    "dir_wait": "útvonaltervezés…",
    "dir_none": "nincs útvonal",
    "dir_unavailable": "az útvonaltervezés nem érhető el",
    "profile_car": "autóval",
    "profile_bike": "kerékpárral",
    "profile_foot": "gyalog",
    "dir_from": "honnan",
    "dir_to": "hová",
    "dir_mode": "mód",
    "steps_hint": "↑↓ lépés · esc bezárás",
    "help_zoom_pointer": "nagyítás a mutatónál",
    "help_reset": "vissza a kezdőnézethez",
    "help_view": "utca · domborzat",
    "help_labels": "feliratok és vonalak",
    "help_sky": "napfény · felhők",
    "sky_daylight": "napfény",
    "sky_clouds": "felhők",
    "help_spin": "a földgömb forgatása",
    "help_directions": "útvonal",
    "help_origin": "kiindulási pont megadása",
    "help_profile": "közlekedési mód",
    "poi_airport": "repülőtér",
    "poi_peak": "csúcs",
    "poi_station": "állomás",
    "poi_hospital": "kórház",
    "poi_civic": "hivatal · iskola",
    "poi_lodging": "szállás",
    "poi_notable": "múzeum · látnivaló",
    "poi_worship": "templom · imahely",
    "poi_ferry": "komp · kikötő",
    "poi_other": "hely",
    "poi_capital": "főváros",
    "hov_motorway": "autópálya",
    "hov_ramp": "felhajtó",
    "hov_trunk": "gyorsforgalmi út",
    "hov_primary": "főút",
    "hov_secondary": "mellékút",
    "hov_minor": "utca",
    "hov_service": "szervizút",
    "hov_path": "ösvény",
    "hov_rail": "vasútvonal",
    "hov_transit": "tömegközlekedési vonal",
    "hov_ferry": "kompjárat",
    "hov_river": "folyó",
    "hov_stream": "patak",
    "hov_runway": "futópálya",
    "hov_taxiway": "gurulóút",
    "hov_border": "határ",
    "hov_coast": "partvonal",
    "hov_water": "víz",
    "hov_park": "park",
    "hov_building": "épület",
    "hov_urban": "beépített terület",
}


TIDES = {
    "space_to_now": "szóköz: vissza a jelenhez",
    "waves": "Hullámok",
    "swell": "Hullámzás",
    "water": "Víz",
    "tide_model": "Open-Meteo árapálymodell",
    "model_point": "Árapálymodell",
    "station_id": "Állomás {id}",
    "loading": "Betöltés",
    "period": " @ {s}\u00a0mp",
    "no_tides": "Ehhez a helyhez nincs árapály-előrejelzés: {name}.",
    "load_failed": "Nem sikerült betölteni az árapály-adatokat: {name}. Próbálja újra.",
    "high": "Dagály",
    "low": "Apály",
    "no_data": "Nincs árapály-adat",
    "flood_stage": "árvízi szint",
    "highest_on": "legmagasabb {h} {date}",
    "predicted": "előrejelzés",
    "measured": "mérés",
    "modeled": "modell",
    "makeup_headline": "Ami itt az árapályt mozgatja",
    "makeup_twice": "Naponta kétszer",
    "makeup_once": "Naponta egyszer",
    "makeup_moon": "A Hold",
    "makeup_sun": "A Nap",
    "makeup_distance": "A Hold távolsága",
    # "A Hold dőlése" would read as the Moon itself leaning over; the
    # tilt is given to its path, and to the Sun's
    "makeup_moon_tilt": "A holdpálya dőlése",
    "makeup_sun_tilt": "A nappálya dőlése",
    "makeup_key_size": "Minden magasság az adott okból eredő apály–dagály különbség fele.",
    "makeup_key_gain": "A × ezt azzal veti össze, amit ugyanez az ok egy ideális óceánban keltene.",
    "makeup_key_sea": "A tenger alakja és mélysége változtat azon, hogy ez itt mekkora lesz.",
    "makeup_key_phases": "újhold, telihold",
    # f for földközel, the Hungarian for perigee
    "makeup_mark_near": "f",
    "makeup_key_near": "a Hold földközelben",
    "makeup_key_far": "legészakabbra, legdélebbre",
    "makeup_key_equator": "az Egyenlítő felett",
}


# Hungarian counts in the singular after a number: "3 nap múlva"
SUNSHINE = {
    "today": "ma",
    "in_day": "{n} nap múlva",
    "in_days": "{n} nap múlva",
    "day_ago": "{n} napja",
    "days_ago": "{n} napja",
    "sky_night": "éjszaka",
    "sky_astronomical": "csillagászati szürkület",
    "sky_nautical": "navigációs szürkület",
    "sky_civil": "polgári szürkület",
    "sky_day": "nappal",
    "midnight_sun": "éjféli nap",
    "polar_night": "sarki éjszaka",
    "solar_noon": "delelés",
    "sunrise": "napkelte",
    "sunset": "napnyugta",
}


HOURS = {"night": "éjszaka", "in_time": "{dur} múlva", "koku": "1 koku", "fast": "böjt",
         "midnight": "éjfél", "iftar": "iftár",
         # The Sabbath candles as Hungarian Jewish calendars name the
         # moment: gyertyagyújtás
         "candles": "gyertyák", "candle_lighting": "gyertyagyújtás"}


# The Edo hours: the time of day as an adjective, then the bell's count,
# as the kanji have it; the full name adds the animal's hour
EDO_HOURS = {
    "ake_mutsu": "hajnali hat",
    "ake_mutsu_full": "hajnali hat, a nyúl órája",
    "asa_itsutsu": "reggeli öt",
    "asa_itsutsu_full": "reggeli öt, a sárkány órája",
    "asa_yotsu": "reggeli négy",
    "asa_yotsu_full": "reggeli négy, a kígyó órája",
    "hiru_kokonotsu": "déli kilenc",
    "hiru_kokonotsu_full": "déli kilenc, a ló órája",
    "hiru_yatsu": "nappali nyolc",
    "hiru_yatsu_full": "nappali nyolc, a kecske órája",
    "yuu_nanatsu": "esti hét",
    "yuu_nanatsu_full": "esti hét, a majom órája",
    "kure_mutsu": "alkonyati hat",
    "kure_mutsu_full": "alkonyati hat, a kakas órája",
    "yoru_itsutsu": "éjjeli öt",
    "yoru_itsutsu_full": "éjjeli öt, a kutya órája",
    "yoru_yotsu": "éjjeli négy",
    "yoru_yotsu_full": "éjjeli négy, a disznó órája",
    "yoru_kokonotsu": "éjféli kilenc",
    "yoru_kokonotsu_full": "éjféli kilenc, a patkány órája",
    "yoru_yatsu": "éjjeli nyolc",
    "yoru_yatsu_full": "éjjeli nyolc, a bivaly órája",
    "akatsuki_nanatsu": "virradati hét",
    "akatsuki_nanatsu_full": "virradati hét, a tigris órája",
}


MOON = {
    "illuminated": "megvilágítottság: {pct}%",
    # The age has a decimal, so it takes no ordinal stop: "16,6/29,5 nap"
    "age": "{age}/{total} nap",
    "lunar_age": "holdkor: {age} nap",
    "up_now": "Most a horizont felett",
    # "12°-kal": the degree sign is read "fok"
    "above_horizon": "{alt}°-kal a horizont felett",
    "below_horizon": "A horizont alatt",
    "moonrise": "Holdkelte",
    "moonset": "Holdnyugta",
    "in_days": "{days} nap múlva",
    "begins_at_sunset": "napnyugtakor kezdődik",
    "in_time": "{dur} múlva",
    "year_day": "{n}. nap / {total}",
    "week_of_summer": "a nyár {n}. hete",
    "week_of_winter": "a tél {n}. hete",
    # The almanac's növő hold and fogyó hold
    "light_of_moon": "növő hold",
    "dark_of_moon": "fogyó hold",
    "good_for": "Kedvező: {things}",
    "hold_off": "Kedvezőtlen: {things}",
    "light_good": "föld feletti növények vetése, oltás, átültetés",
    "light_hold": "gyökérzöldségek",
    "dark_good": "gyökérzöldségek, metszés, gyomlálás",
    "dark_hold": "föld feletti növények vetése",
    "solunar_major": "Szolunáris fő",
    "solunar_minor": "mellék",
    "spring_equinox": "Tavaszi napéjegyenlőség",
    "summer_solstice": "Nyári napforduló",
    "autumn_equinox": "Őszi napéjegyenlőség",
    "winter_solstice": "Téli napforduló",
    # "8. hónap 15. nap"; the leap month takes the number of the month
    # before it
    "lunar_date": "{month}. hónap {day}. nap",
    "lunar_date_leap": "szökő {month}. hónap {day}. nap",
    "lunar_month_start": "{month}. h.",
    "thai_month": "{month}. hónap",
    "thai_waxing": "{month} · növő hold, {day}. nap",
    "thai_waning": "{month} · fogyó hold, {day}. nap",
    # ZODIAC carries the article, whose a/az the animal decides: "A ló
    # éve"
    "animal_year": "{animal} éve",
    # The uposatha, as hu.wikipedia names the Buddhist holy day
    "wan_phra": "Upószatha nap",
    "wan_phra_today": "Ma upószatha nap",
    # A Hungarian date runs from the year to the day; hu.wikipedia
    # writes the era after the year, "1419 AH", and the month grid's
    # title runs from the year too: "1447 AH ramadán", "5787. tisrí"
    "hijri_date": "{year} {era} {month} {day}.",
    "hijri_era": "AH",
    "hijri_title": "{year} {era} {month}",
    "hijri_title_span": "{year} {era} {first} – {last}",
    "year_turn": "Noruz {year}",
    "hebrew_date": "{year}. {month} {day}.",
    "hebrew_title": "{year}. {month}",
    "hebrew_title_span": "{year}. {first} – {last}",
    "rosh_chodesh": "Ros hódes {month}",
}


MOON_CALENDARS = {
    "chinese": "kínai",
    "japanese": "japán",
    "korean": "koreai",
    "vietnamese": "vietnámi",
    "thai": "thai",
    "hawaiian": "hawaii",
    "samoan": "szamoai",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "iszlám",
    "hebrew": "zsidó",
    "icelandic": "izlandi",
    "almanac": "Old Farmer's Almanac",
    "none": "nincs",
}


# hu.wikipedia has no list.  Hungarian writers on the terms translate
# them rather than transcribe them, and these are their names: the one
# most of them share, or where they differ one of theirs (Tiszta
# ragyogás, Gabonaérés, Szem a kalászban, Dérhullás).  The sources:
# okori-kinai-versforditasok.hu, Kultúrzuhany, Kína Fókusz, Judy
# Harmony, Flying Bird Teahouse, and CRI Hungarian ("Guyu, a gabonaeső").
SOLAR_TERMS = {
    "spring_equinox": "Tavaszi napéjegyenlőség",
    "clear_and_bright": "Tiszta ragyogás",
    "grain_rain": "Gabonaeső",
    "start_of_summer": "Nyár kezdete",
    "grain_buds": "Gabonaérés",
    "grain_in_ear": "Szem a kalászban",
    "summer_solstice": "Nyári napforduló",
    "minor_heat": "Kis forróság",
    "major_heat": "Nagy forróság",
    "start_of_autumn": "Ősz kezdete",
    "end_of_heat": "Hőség vége",
    "white_dew": "Fehér harmat",
    "autumn_equinox": "Őszi napéjegyenlőség",
    "cold_dew": "Hideg harmat",
    "frosts_descent": "Dérhullás",
    "start_of_winter": "Tél kezdete",
    "minor_snow": "Kis hó",
    "major_snow": "Nagy hó",
    "winter_solstice": "Téli napforduló",
    "minor_cold": "Kis hideg",
    "major_cold": "Nagy hideg",
    "start_of_spring": "Tavasz kezdete",
    "rain_water": "Esővíz",
    "awakening_of_insects": "Rovarok ébredése",
}


# hu.wikipedia's names (Kínai ünnepek, Holdújév, Csihszi-fesztivál), the
# Korean ones in its Hungarian transcription (Szollal, tano, cshuszok),
# the Japanese in the same (cukimi); Vietnam's keep their own, but for
# Ông Công, Ông Táo napja, as a Hungarian paper writes it
LUNAR_FESTIVALS = {
    "chinese_new_year": "Kínai újév",
    "lantern_festival": "Lampionfesztivál",
    "dragon_boat": "Sárkányhajó ünnepe",
    "qixi": "Csihszi-fesztivál",
    "mid_autumn": "Őszközépünnep",
    "double_ninth": "Két kilences ünnep",
    "tsukimi": "Cukimi",
    "jusanya": "Dzsúszanja",
    "seollal": "Szollal",
    "daeboreum": "Teborum",
    "dano": "Tano",
    "chuseok": "Cshuszok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Giỗ Tổ Hùng Vương",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Őszközépünnep",
    "kitchen_gods": "Ông Công, Ông Táo napja",
}


# hu.wikipedia's names; Khao Phansa has none of its own
THAI_FESTIVALS = {
    "makha": "Mágha púdzsá",
    "visakha": "Vészák",
    "asalha": "Aszalha púdzsá",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Pavarana nap",
    "loy_krathong": "Loi Krathong",
    "songkran": "Szongkran",
}


PACIFIC_COUNSEL = {
    "source": "Forrás: {site}",
}


# With the article, for animal_year: "A ló éve".  hu.wikipedia's Kínai
# asztrológia names them.
ZODIAC = {
    "rat": "A patkány",
    "ox": "A bivaly",
    "tiger": "A tigris",
    "rabbit": "A nyúl",
    "dragon": "A sárkány",
    "snake": "A kígyó",
    "horse": "A ló",
    "goat": "A kecske",
    "monkey": "A majom",
    "rooster": "A kakas",
    "dog": "A kutya",
    "pig": "A disznó",
}


# hu.wikipedia's Muszlim naptár, lower case as Wikidata and the
# Magyarországi Muszlimok Egyháza write them
HIJRI_MONTHS = {
    "muharram": "muharram",
    "safar": "szafar",
    "rabi_al_awwal": "rabí al-avval",
    "rabi_al_thani": "rabí al-áhir",
    "jumada_al_ula": "dzsumáda l-úla",
    "jumada_al_thani": "dzsumáda l-áhir",
    "rajab": "radzsab",
    "shaban": "saabán",
    "ramadan": "ramadán",
    "shawwal": "savvál",
    "dhu_al_qadah": "dzú l-kaada",
    "dhu_al_hijjah": "dzú l-hiddzsa",
}


# hu.wikipedia's Az iszlám ünnepei; Arafat napja as the Magyarországi
# Muszlimok Egyháza writes it
HIJRI_OBSERVANCES = {
    "new_year": "Iszlám újév",
    "ashura": "Ásúrá",
    "mawlid": "Maulid",
    "ramadan": "Ramadán kezdete",
    "qadr": "Elrendelés éjszakája",
    "eid_fitr": "Íd al-fitr",
    "arafah": "Arafat napja",
    "eid_adha": "Íd al-adha",
}


# Noruz and Mehragan as hu.wikipedia writes them; the others have no
# Hungarian names and keep the Persian
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Noruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehragan",
    "yalda": "Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Nap", "moon": "Hold",
    "mercury": "Merkúr", "venus": "Vénusz", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Szaturnusz", "uranus": "Uránusz",
    "neptune": "Neptunusz",
    "facing": "{dir} felé",
    "field_of_view": "{deg}° széles",
    "overhead": "fejünk felett",
    "planets_none": "nincs bolygó a horizont felett",
    "star": "csillag",
    # The number leads, with the magnitude's abbreviation in Hungarian
    # star charts: "4,3 mg"
    "magnitude": "{mag} mg",
    "search_prompt": "név vagy katalógusszám",
    "search_none": "nincs ilyen nevű égitest",
    # -kor keeps its shape after any time: "02:14-kor"
    "rises_at": "{name} {time}-kor kel, {dir} irányban",
    "never_rises": "{name} innen sosem kel fel",
    "search_jump": "újabb enter: ugrás erre az időpontra",
    "tradition": "hagyomány",
}


# The cultures' titles as adjectives, lower case as Hungarian writes
# them; a people's own name stays as it is
SKY_CULTURES = {
    "anutan": "anutai",
    "belarusian": "fehérorosz",
    "blackfoot": "feketeláb",
    "boorong": "Boorong",
    "bugis": "bugis",
    "chinese": "kínai",
    "chinese-modern": "kínai (mai)",
    "hawaiian": "hawaii",
    "indian": "indiai (védikus)",
    "japanese": "japán holdházak",
    "mandar": "mandar",
    "maori": "maori",
    "mongolian": "mongol",
    "norse": "skandináv",
    "romanian": "román",
    "ruelle": "Ruelle",
    "sami": "számi",
    "siberian": "szibériai",
    "tongan": "tongai",
    "tukano": "tukano",
    "snt": "nyugati (Sky & Telescope)",
    "rey": "nyugati (H.A.Rey)",
}


# hu.wikipedia's Zsidó naptár; the two Adars of a leap year as Mazsihisz
# numbers them, which reads more widely than ádár risón and séni
HEBREW_MONTHS = {
    "nisan": "niszán",
    "iyar": "ijjár",
    "sivan": "sziván",
    "tammuz": "tammuz",
    "av": "áv",
    "elul": "elúl",
    "tishrei": "tisrí",
    "cheshvan": "hesván",
    "kislev": "kiszlév",
    "tevet": "tévét",
    "shevat": "svát",
    "adar": "ádár",
    "adar_2": "ádár II.",
    "adar_1": "ádár I.",
}


# hu.wikipedia's article titles
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rós ha-sána",
    "yom_kippur": "Jom kippur",
    "sukkot": "Szukkót",
    "shemini_atzeret": "Smíni aceret",
    "simchat_torah": "Szimchat Tórá",
    "shemini_atzeret_simchat_torah": "Smíni aceret / szimchat Tórá",
    "hanukkah": "Hanuka",
    "tu_bishvat": "Tu bisvát",
    "purim": "Purim",
    "pesach": "Pészah",
    "shavuot": "Sávuót",
    "tisha_bav": "Tisá beáv",
}


# The command line, in the formal register of the rest of the file
# ("futtassa", "próbálja").  The help lines are noun phrases, as
# Hungarian software labels a command ("ezen súgó megjelenítése és
# kilépés", GNU's words).  A slot takes no ending and no article, whose
# a/az would depend on it: it stands after a colon ("Beállított nyelv:
# {code}"), as the subject at the head of a sentence, or before a
# postposition ("{name} alatt").
CLI = {
    "or_two": "{first} vagy {last}",
    "or_more": "{rest} vagy {last}",

    "usage_description": ("linecast {version} – időjárás, napfény, a Hold, az égbolt, árapály, "
                          "radar és térképek a terminálban"),
    "section_commands": "parancsok",
    "section_settings": "beállítások (érték nélkül megjeleníti, értékkel elmenti)",
    "section_housekeeping": "karbantartás",
    "usage_epilog": ("Egyetlen futtatásra egy kapcsoló helyettesíti a beállítást: --location "
                     "\"Szeged\" vagy 41.88,-87.63, --lang hu, --imperial, --24h. Bármely parancs "
                     "kapcsolóit a --help mutatja meg."),
    "moon_tonight": "{icon} {name}, megvilágítottság: {percent}",
    "blurb_weather": "Az aktuális időjárás, a nap hőmérsékleti görbéje, előrejelzés és figyelmeztetések",
    "blurb_sunshine": "A Nap íve az égen hajnaltól alkonyatig, vagy egy teljes éven át",
    "blurb_moon": "A Hold, ahogy ma éjjel látszik, kelte és nyugta, valamint havi naptár",
    "blurb_sky": "Csillagok, bolygók és a Tejút a fejünk felett, ahogy szabad szemmel látszanak",
    "blurb_tides": ("Árapálygörbe a legközelebbi állomásról, vagy globális modellből, ahol nincs "
                    "állomás"),
    "blurb_radar": "Időjárási radar térképen, az elmúlt és a következő óra",
    "blurb_maps": "Utcatérképek, árnyékolt domborzat és útvonalak",
    "blurb_link": "A weather, moon, … rövid parancsok létrehozása",
    "blurb_doctor": "Hol vannak a fájlok, mit tud a terminál, mely szolgáltatók válaszolnak",
    "blurb_completion": "Parancskiegészítés: bash, zsh, fish vagy nushell",
    "blurb_location": "Rögzített hely az IP-cím alapján becsült helyett",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: a szélsebesség mértékegysége, a többi egységtől függetlenül",
    "blurb_clock": "12 órás vagy 24 órás",
    "blurb_week": "{choices}: a hét első napja a Hold havi nézetében",
    "blurb_dewpoint": ("{choices}: a harmatpont halvány vonala az óránkénti hőmérsékleti görbe "
                       "mögött"),
    "blurb_dates": "{choices}: a dátumok naptára (perzsa nyelven a solar-hijri az alapértelmezett)",
    "blurb_digits": ("latin (0-9) vagy native: a számok számjegyei (perzsa nyelven a native, ۰-۹, "
                     "az alapértelmezett)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: a hagyományos naptár, amelyet a Hold követ",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong és még tizenhét, vagy none: kinek "
                      "a csillagképeit rajzolja az égbolt"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili vagy none: az "
                    "órák, amelyekben a sunshine a napot mutatja"),

    # GNU's Hungarian words for its own help
    "argparse_usage": "használat: ",
    "argparse_options": "kapcsolók",
    "argparse_positionals": "pozicionális argumentumok",
    "argparse_error": "{prog}: hiba: {message}",

    "help_flag": "ezen súgó megjelenítése és kilépés",
    "version_flag": "a program verziószámának megjelenítése és kilépés",
    "debug_flag": "diagnosztikai adatok kiírása a szabványos hibakimenetre",

    "view_epilog": "Interaktív nézetben a ? mutatja a billentyűket, az Esc bezárja a súgót.",
    "group_units_clock_language": "mértékegységek, időformátum és nyelv",
    "group_units_language": "mértékegységek és nyelv",
    "group_clock_language": "időformátum és nyelv",
    "group_language": "nyelv",
    "group_icons_colors": "ikonok és színek",
    "group_output": "kimenet",
    "group_other": "egyéb",

    # Imperial units are the angolszász mértékegységek
    "location_help": "hely 'lat,lng' formában vagy helynévként",
    "celsius_help": "hőmérséklet Celsius-fokban, a többi egységtől függetlenül",
    "fahrenheit_help": "hőmérséklet Fahrenheit-fokban, a többi egységtől függetlenül",
    "kn_knots": "kn (csomó)",
    "wind_units_help": ("{choices}\nSzélsebesség ebben az egységben, a többi egységtől "
                        "függetlenül. Alapértelmezés: angolszász egységekkel mph; metrikus "
                        "egységekkel m/s azokon a nyelveken, amelyek előrejelzései ezt használják, "
                        "egyébként km/h; a 'linecast wind' elmenti a választást"),
    "clock_24_help": "24 órás időformátum",
    "clock_12_help": "12 órás időformátum",
    "lang_help": ("{codes}; vagy regionális változat: {variants}\nA linecast nyelve. "
                  "Alapértelmezés: a terminál nyelve; a 'linecast language' elmenti a választást"),
    "icons_help": ("Nerd Font-ikonok, szabványos emojik vagy egyszerű Unicode. Alapértelmezés: "
                   "amit a terminál meg tud jeleníteni; a 'linecast icons' elmenti a választást"),
    "classic_colors_help": "rögzített paletta a terminál színeihez igazított helyett",
    "print_help": "egyszeri kiírás az interaktív nézet helyett",
    "width_help": ("szélesség cellákban vagy a terminál százalékában, pl. 80 vagy 50% (a --print "
                   "is érvényes vele)"),
    "height_help": ("magasság cellákban vagy a terminál százalékában, pl. 24 vagy 50% (a --print "
                    "is érvényes vele)"),
    "oneline_help": "egyetlen sor állapotsorhoz vagy prompthoz",
    "prose_help": "az előrejelzés kiírása szövegesen; a --oneline kimenete után következik",
    "json_help": "géppel olvasható JSON-kimenet (a --print is érvényes vele)",
    "search_help": "hely keresése és kilépés",

    "zoom_invalid": "0-nál nagyobb fokérték szükséges; a megadott érték: {value}",
    "dimension_invalid": "pozitív cellaszám vagy százalék szükséges (0 < % <= 100)",
    "wind_units_invalid": "várt érték: {choices}; a megadott érték: {value}",
    "flags_together": "{first} és {second} nem használhatók együtt",
    "size_flags_together": ("a --width és a --height a nézet méretét adja meg; nem használhatók "
                            "ezekkel: {flags}"),
    "view_flag_refused_today": ("{flag} nem ad {mode} kimenetet ({flag} nézet; {mode} a mai "
                                "napot írja le)"),
    "view_flag_refused_now": ("{flag} nem ad {mode} kimenetet ({flag} nézet; {mode} a jelen "
                              "pillanatot írja le)"),

    "weather_metric_help": "metrikus egységek: Celsius, km/h (az ezt használó nyelveken m/s), mm",
    "weather_imperial_help": "angolszász egységek: Fahrenheit, mph, hüvelyk",
    "weather_temp_range_help": ("a hőmérsékletgrafikon skálája: egy itteni átlagos év (climate), "
                                "csak ez az előrejelzés (forecast), vagy -40 és 50 °C között "
                                "(world). Alapértelmezés: auto, vagyis climate, ha az ablak elég "
                                "magas hozzá"),
    "weather_no_shading_help": "nappali és éjszakai árnyékolás nélkül az óránkénti grafikon mögött",
    "weather_dewpoint_help": "a harmatpont halvány vonala az óránkénti hőmérsékleti görbe mögött",
    "weather_year_help": ("megnyitás az éves nézetben: maximumok, minimumok és csapadék az elmúlt "
                          "tíz év tükrében (a v léptet: előrejelzés / hónap / év)"),
    "weather_month_help": ("megnyitás e hónap óránkénti hőmérsékleteivel (a nyilak a hónapokat "
                           "lapozzák; az m vált: hőmérséklet / eltérés)"),
    "weather_month_departure_help": "megnyitás e hónap eltéréseivel a tízéves óránkénti átlagtól",

    "tides_metric_help": "magasság méterben",
    "tides_imperial_help": "magasság lábban",
    "tides_location_help": ("a legközelebbi állomás keresése 'lat,lng' vagy helynév alapján a "
                            "saját hely helyett"),
    "tides_station_help": "állomásazonosító vagy -név (bármely szolgáltatótól)",
    "tides_search_help": "állomás keresése és kilépés; keresőszó nélkül ugyanaz, mint a --nearby",
    "tides_nearby_help": "a legközelebbi árapálymérő állomások listázása és kilépés",
    "tides_month_help": ("megnyitás a havi nézetben: soronként egy nap árapálya (a v lépteti a "
                         "nézeteket)"),
    "tides_year_help": ("megnyitás az éves nézetben: előre jelzett napi tartományok és mért "
                        "szélsőértékek, ahol elérhetők; egész éves előrejelzést adó forrás "
                        "szükséges hozzá"),
    "tides_makeup_help": ("megnyitás azon, ami az árapályt mozgatja: okai a hónap, az év és a "
                          "Hold hosszú ciklusa során; egész éves előrejelzést adó forrás "
                          "szükséges hozzá"),

    "sunshine_no_text_help": "a kiegészítő szöveg elrejtése, a hely és az óra marad (a t vált)",
    "sunshine_year_help": ("megnyitás az éves nézetben: az év minden napja egy oszlop nappali és "
                           "éjszakai égbolttal (a v vált a nézetek között)"),
    "sunshine_dst_help": ("az éves nézetben az óraátállítások lépcsőként, minden nap a saját "
                          "UTC-eltolásával (alapértelmezés: a mai eltolás egész évben)"),
    "sunshine_hours_help": ("{choices}\nA nap egy hagyomány óráiban. A megnevezett számítási "
                            "módszer vagy iskola szerinti imaidőket, például islamic-mwl, a "
                            "'linecast hours --help' sorolja fel. Alapértelmezés: a nyelv saját "
                            "rendszere, ha van; a 'linecast hours' elmenti a választást"),

    "moon_no_text_help": "a korongnézet szövegének elrejtése (a t vált; a naptár változatlan)",
    "moon_month_help": ("megnyitás a havi nézetben: a hónap holdfázisainak naptára (a v vált a "
                        "nézetek között)"),
    "moon_calendar_help": ("{choices}\nHagyományos naptár az ünnepeivel, vagy az Old Farmer's "
                           "Almanac. Alapértelmezés: a nyelv saját naptára, ha van; a 'linecast "
                           "calendar' elmenti a választást"),
    "moon_week_start_help": ("a nap, amellyel a havi nézet hete kezdődik. Alapértelmezés: amit az "
                             "ország naptárai használnak; a 'linecast week' elmenti a választást"),

    "sky_facing_help": ("nézési irány: égtáj (N, NE, E, …) vagy irányszög fokban (alapértelmezés: "
                        "a Hold, ha fent van, különben egy fényes bolygó, különben dél)"),
    "sky_at_help": ("megnyitás egy égitesten név vagy katalógusszám alapján (Vega, Jupiter, "
                    "Orion, M31), úgy nagyítva, hogy beférjen"),
    "sky_fov_help": ("hány fok égbolt látszik a képernyőn keresztben, 6 és 236 között "
                     "(alapértelmezés 110; nagyítás menet közben a + és a - billentyűvel)"),
    "sky_culture_help": ("{choices}\nEgy másik hagyomány csillagképei és csillagnevei az IAU-é "
                         "helyett; a c lépteti őket. Alapértelmezés: a nyelv saját égboltja, ha "
                         "van; a 'linecast culture' elmenti a választást"),

    "radar_metric_help": ("metrikus egységek: Celsius, km/h (az ezt használó nyelveken m/s), "
                          "kilométer"),
    "radar_imperial_help": "angolszász egységek: Fahrenheit, mph, mérföld",
    "radar_zoom_help": "fentről lefelé látható szélességi fokok (alapértelmezés 6)",
    "radar_theme_help": ("{choices}\nA színskála, amellyel az eső és a hó megjelenik; a t "
                         "választ közülük. Alapértelmezés: terminal, a terminál saját "
                         "palettájából készült skála"),
    "radar_layer_help": ("{choices}\nMit mutat a térkép: esőt és havat a radarról, vagy a "
                         "felhők óránkénti műholdas mozaikját; az S vált közöttük. "
                         "Alapértelmezés: radar"),
    "radar_layers_help": ("{choices}\nRáadásként: a hőmérséklet színezésként és a szél "
                          "nyilakként; az 1 és a 2 ki- és bekapcsolja őket. Alapértelmezés: egyik "
                          "sem"),
    "radar_source_help": ("librewxr, rainviewer vagy iem (NEXRAD, csak az USA-ban): egyetlen "
                          "forrás a képekhez a helyhez választott helyett, hogy összevethető "
                          "legyen, mit mutatnak"),

    "maps_metric_help": "metrikus egységek: kilométer és méter",
    "maps_imperial_help": "angolszász egységek: mérföld és láb",
    "maps_no_text_help": "a fejléc és a lábléc elrejtése (a t vált; az f a feliratokat kezeli)",
    "maps_zoom_help": ("fentről lefelé látható szélességi fokok (alapértelmezés utcanézetben "
                       "0.05, domborzaton 4)"),
    "maps_view_help": ("utcatérkép, domborzat vagy now: a domborzati földgömb napfénnyel és "
                       "felhőkkel, lassan forogva, rejtett szöveggel és feliratokkal (a t, f, szóköz "
                       "vált). Alapértelmezés: street"),
    "maps_to_help": "útvonal a kiindulási ponttól egy helyig vagy 'lat,lng' pontig",
    "maps_from_help": "útvonal egy helytől vagy 'lat,lng' ponttól (alapértelmezés: a saját hely)",
    "maps_profile_help": "{choices}: a közlekedés módja (alapértelmezés: car)",

    "completion_description": ("Parancskiegészítő szkript kiírása a parancsértelmezőhöz, minden "
                               "parancsra, kapcsolóra és a rövid nevekre"),
    "completion_epilog": ("Bash és zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: mentse a szkriptet a "
                          "~/.config/nushell/completions könyvtárba, és töltse be a config.nu "
                          "fájlból a `use` paranccsal; azokat a rövid neveket ismeri, amelyeket a "
                          "`linecast link` addig létrehozott."),
    "completion_shell_help": "bash, zsh, fish vagy nu (nushell)",
    "completion_unknown_shell": "linecast completion: ismeretlen parancsértelmező: '{shell}'",
    "completion_shells": "Lehetséges értékek: {shells}",

    "link_description": "A rövid parancsok létrehozása (vagy eltávolítása) a linecastra mutató linkként",
    "link_dir_help": "a linkek helye (alapértelmezés: a linecast mellett)",
    "link_remove_help": "az e parancs által létrehozott linkek eltávolítása",
    "link_in": "Könyvtár: {directory}",
    "link_linked": "{name}: link a linecastra",
    "link_copied": "{name}: a linecast másolata",
    "link_kept": "már létező link: {names}",
    "link_refused": ("{name}: itt már más van telepítve, érintetlenül hagyva (helyette: alias "
                     "{name}='linecast {name}')"),
    "link_not_on_path": "Ez a könyvtár nincs a PATH-ban: {directory}",
    "link_removed": "eltávolítva: {names}",
    "link_none_removed": "nincs mit eltávolítani",
    "link_not_ours": "{name}: nem a linecastra mutató link, érintetlenül hagyva",
    "link_no_binary": ("A linecast link a telepített linecast programot igényli; `linecast link` "
                       "formában futtassa, ne a python -m útján."),
    "link_not_a_directory": "Nem könyvtár: {directory}",
    "link_cannot_write": ("Nem írható könyvtár ({directory}): {reason}. A --dir egy saját, a "
                          "PATH-ban szereplő könyvtárba teszi a linkeket, például ~/.local/bin."),

    "unknown_command": "linecast: ismeretlen parancs: '{command}'",
    "did_you_mean": "Erre gondolt: '{command}'?",
    "run_help": "A használat leírása: 'linecast --help'.",
    "place_not_found": "Nincs találat erre: „{query}”.",
    "place_off_planet": ("„{query}” nincs a Földön: a szélesség -90 és 90, a hosszúság -180 és "
                         "180 között van."),
    "search_failed": "A keresés sikertelen: {error}",
    "location_unknown": "A hely nem határozható meg.",
    "weather_unavailable": "Az időjárási adatok nem tölthetők le.",
    "search_usage_flag": "Használat: {prog} --location LAT,LNG",
    "search_usage_or": "     vagy: linecast location set LAT,LNG",
    "search_usage": "Használat: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: érvénytelen közlekedési mód: '{profile}' – választható: {choices}",
    "maps_geocoder_unreachable": "maps: nem érhető el geokódoló ehhez: {flag}",
    "radar_unknown_theme": "Ismeretlen radartéma: „{theme}”. Témák: {themes}.",
    "radar_unknown_layers": "Ismeretlen radarréteg ebben: „{layers}”. Rétegek: temp, wind.",
    "radar_unknown_layer": "Ismeretlen radarréteg. Rétegek: radar, satellite.",
    "radar_unknown_source": "Ismeretlen radarforrás. Források: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "nem irány: {text}",
    "sky_not_found": "nincs ilyen nevű égitest: {name}",
    "sky_not_found_near": "nincs ilyen nevű égitest: {name}; erre gondolt: {near}?",
    "tides_no_station_matching": ("Nincs ilyen állomás: „{query}”. A legközelebbi állomások "
                                  "listája: `linecast tides --nearby`."),
    "tides_location_unknown": "A hely nem határozható meg az árapálymérő állomás kereséséhez.",
    "tides_no_station": ("100 tengeri mérföldön belül nincs árapálymérő állomás, és a globális "
                         "árapálymodell sem fedi le ezt a helyet (szárazföld belseje?)."),
    "tides_no_station_try": ("Próbálja ezt: `linecast tides --nearby` a legközelebbi állomások "
                             "listájához, vagy `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Több állomáshoz állítsa be a LINECAST_TIDECHECK_KEY változót "
                             "(ingyenes: tidecheck.com)."),
    "tides_view_unavailable": ("{flag} nem érhető el ennél az állomásnál: {station}. Ennek a "
                               "forrásnak nincs egész éves előrejelzése; próbálja a --month "
                               "kapcsolót"),
    "tides_nearest": "Legközelebbi árapálymérő állomások:",
    "tides_more_stations": "... és még {n}",
    "tides_station_hint": "Egy állomás megnyitása: `linecast tides --station <id or name>`.",
    # Hungarian counts in the singular after a number: "3 kérés"
    "tidecheck_used": "TideCheck: ma {used}/{limit} ingyenes kérés felhasználva (UTC)",
    "tidecheck_spent": ("TideCheck: ma elfogyott az összes ({limit}) ingyenes kérés (UTC); a "
                        "nullázásig csak gyorsítótárazott eredmények"),
    "tidecheck_sent": "TideCheck: ma {used} kérés elküldve (UTC)",

    "doctor_description": ("Hol tárolja a linecast a fájljait, mit lát a terminálból, és mely "
                           "szolgáltatók válaszolnak"),
    "doctor_offline_help": "a szolgáltatók ellenőrzésének kihagyása",
    "doctor_json_help": "ugyanez a jelentés egyetlen JSON-objektumként, hibajelentésekhez",

    "setting_fixed": "rögzített",
    "setting_overridden": "Az elmentett beállítást ({saved}) felülírja: {source}.",
    "setting_run_to_fix": "Rögzítéshez futtassa: {commands}.",
    "setting_run_to_fix_one": "Egy érték rögzítéséhez futtassa: {commands}.",
    "setting_run_auto_default": "Az alapértelmezéshez való visszatéréshez futtassa: '{command}'.",
    "setting_run_auto_again": "Ha ismét a nyelvet szeretné követni, futtassa: '{command}'.",
    "setting_run_auto_instead": "Ha inkább a nyelvet szeretné követni, futtassa: '{command}'.",
    "setting_help_show": "a jelenlegi beállítás megjelenítése: {name} (alapértelmezett)",
    "setting_help_auto_language": "az elmentett beállítás törlése és a nyelv követése",
    "config_unsaved": "A beállítások mentése sikertelen ({path}): {reason}",
    "config_unreadable": "nem olvasható ({error}); javítsa vagy törölje, majd próbálja újra",
    "config_not_object": "nem JSON-objektumot tartalmaz; javítsa vagy törölje, majd próbálja újra",

    "location_description": ("Az IP-alapú helymeghatározást felülíró rögzített hely megjelenítése "
                             "vagy beállítása"),
    "location_help_set": "rögzített hely mentése",
    "location_help_place": "helynév vagy 'lat,lng'",
    "location_help_auto": "a rögzített hely törlése és IP-alapú helymeghatározás",
    "location_help_search": "a keresésnek megfelelő helyek listázása",
    "location_help_query": "a helynév egy része",
    "location_auto_tag": "auto (IP-alapú helymeghatározás)",
    "location_run_auto": ("Az IP-alapú helymeghatározáshoz való visszatéréshez futtassa: "
                          "'linecast location auto'."),
    "location_set": "Beállított hely: {label} ({latlng})",
    "location_auto": "Beállított hely: auto (IP-alapú helymeghatározás)",

    "language_description": "A linecast nyelvének megjelenítése vagy beállítása",
    "language_help_action": ("a jelenlegi nyelv megjelenítése (alapértelmezett), egy nyelvkód "
                             "mentése, vagy auto a terminál nyelvének követéséhez"),
    "language_epilog": ("Nyelvek: {codes}; regionális változatok: {variants}. Területi beállítás "
                        "(locale) neve is megadható (a zh-TW a zh-Hant, a pt_BR a pt), és más "
                        "kétbetűs kódot is megtart a program azoknak a szolgáltatóknak, amelyek "
                        "azon a nyelven publikálnak (például India figyelmeztetései), miközben "
                        "minden más angolul marad."),
    "language_invalid": "'{value}' nem nyelvkód; választható: {codes}",
    "language_unspoken": ("a linecast nem beszéli ezt a nyelvet, így angol, kivéve, ahol egy "
                          "szolgáltató ezen a nyelven publikál"),
    "language_default": "alapértelmezett",
    "language_pick": "Válasszon a következők közül a 'linecast language <code>' paranccsal:",
    "language_variants": "vagy regionális változat:",
    "language_run_auto": "A terminál nyelvének követéséhez futtassa: 'linecast language auto'.",
    "language_set": "Beállított nyelv: {code} ({name})",
    "language_auto_locale": "Beállított nyelv: auto ({code} {name}, forrás: {source})",
    "language_auto_english": "Beállított nyelv: auto (angol)",

    "units_description": "Az előnyben részesített mértékegységek megjelenítése vagy beállítása",
    "units_help_metric": "Celsius, km/h (egyes nyelveken m/s), mm és méter mindenhol",
    "units_help_imperial": "Fahrenheit, mph, hüvelyk és láb mindenhol",
    "units_help_auto": "az elmentett egységek törlése és az ország egységeinek használata",
    "units_auto_unknown": "auto: az ország ismeretlen, ezért metric",
    "units_set_metric": "Beállított mértékegységek: metric (Celsius, km/h vagy m/s, mm, méter)",
    "units_set_imperial": "Beállított mértékegységek: imperial (Fahrenheit, mph, hüvelyk, láb)",
    "units_auto": "Beállított mértékegységek: auto (metrikus; az USA-ban angolszász)",

    "wind_description": ("A szélsebesség mértékegységének megjelenítése vagy beállítása az "
                         "időjárás- és a radarnézetben"),
    "wind_help_kmh": "kilométer per óra, a többi egységtől függetlenül",
    "wind_help_ms": "méter per másodperc, a többi egységtől függetlenül",
    "wind_help_mph": "mérföld per óra, a többi egységtől függetlenül",
    "wind_help_kn": "csomó, a többi egységtől függetlenül",
    "wind_help_auto": "az elmentett szélegység törlése, a mértékegységek és a nyelv követése",
    "wind_auto_tag": "auto: {units} egységek, {code} nyelv",
    "wind_set": "Beállított szélsebesség-egység: {unit}",
    "wind_auto": "Beállított szélsebesség-egység: auto (a mértékegységeket és a nyelvet követi)",

    "clock_description": "Az előnyben részesített időformátum (12 vagy 24 órás) megjelenítése vagy beállítása",
    "clock_help_12": "12 órás időformátum mindenhol",
    "clock_help_24": "24 órás időformátum mindenhol",
    "clock_help_auto": "az elmentett időformátum törlése és az ország szokásának használata",
    "clock_value": "{n} órás",
    "clock_auto_unknown": "auto: az ország ismeretlen, ezért 24 órás",
    "clock_set": "Beállított időformátum: {n} órás",
    "clock_auto": "Beállított időformátum: auto (az országot követi)",

    "week_description": "A hét első napjának megjelenítése vagy beállítása a Hold havi nézetében",
    "week_help_monday": "a hét mindenhol hétfővel kezdődik",
    "week_help_sunday": "a hét mindenhol vasárnappal kezdődik",
    "week_help_saturday": "a hét mindenhol szombattal kezdődik",
    "week_help_auto": "az elmentett hétkezdés törlése és az ország szokásának használata",
    "week_auto_unknown": "auto: az ország ismeretlen, ezért monday",
    "week_set": "A hét első napja: {week}",
    "week_auto": "A hét első napja: auto (az országot követi)",

    "dewpoint_description": ("Az óránkénti grafikon harmatpontvonalának megjelenítése vagy "
                             "beállítása"),
    "dewpoint_help_off": "harmatpontvonal nélkül az óránkénti grafikonon",
    "dewpoint_help_on": "a harmatpont halvány vonala az óránkénti hőmérsékleti görbe mögött",
    "dewpoint_help_auto": "az elmentett beállítás törlése (alapértelmezés: off)",
    "dewpoint_set": "Harmatpontvonal: {value}",
    "dewpoint_auto": "Harmatpontvonal: auto (alapértelmezés: off)",

    "dates_description": "A dátumok írásához használt naptár megjelenítése vagy beállítása",
    "dates_help_gregorian": "Gergely-naptár szerinti dátumok minden nyelven",
    "dates_help_solar_hijri": "az iráni polgári naptár szerinti dátumok minden nyelven",
    "dates_auto_tag": "auto: --lang fa esetén solar-hijri, egyébként gregorian",
    "dates_set": "A dátumok naptára: {choice}, minden nyelven",
    "dates_auto": "A dátumok naptára: auto (--lang fa esetén solar-hijri, egyébként gregorian)",

    "digits_description": "A számok írásához használt számjegyek megjelenítése vagy beállítása",
    "digits_help_latin": "0-9 minden nyelven",
    "digits_help_native": ("a nyelv saját számjegyei (perzsa nyelven ۰-۹); a saját számjegyek "
                           "nélküli nyelveket nem érinti"),
    "digits_auto_tag": "auto: a nyelv saját számjegyei, ha vannak, egyébként 0-9",
    "digits_set_latin": "Beállított számjegyek: 0-9 minden nyelven",
    "digits_set_native": "Beállított számjegyek: minden nyelv saját számjegyei, ahol vannak",
    "digits_auto": "Beállított számjegyek: auto (a nyelv saját számjegyei, ha vannak, egyébként 0-9)",

    "icons_description": "Az előnyben részesített ikonkészlet megjelenítése vagy beállítása",
    "icons_help_nerd": "Nerd Font-ikonok mindenhol (a betűtípusnak Nerd Fontnak kell lennie)",
    "icons_help_emoji": "szabványos emojik mindenhol",
    "icons_help_plain": "egyszerű Unicode mindenhol",
    "icons_help_auto": "az elmentett ikonok törlése és felismerés a terminál alapján",
    "icons_detected": "A terminál alapján felismerve; csővezetékbe irányított kimenetnél mindig plain.",
    "icons_set_nerd": "Beállított ikonok: nerd (Nerd Font-ikonok)",
    "icons_set_emoji": "Beállított ikonok: emoji (szabványos emojik)",
    "icons_set_plain": "Beállított ikonok: plain (egyszerű Unicode)",
    "icons_auto": "Beállított ikonok: auto (a terminál alapján felismerve)",

    # The calendars' own names open their lines and stay as they are;
    # the American territories go by their Hungarian names, and a place
    # stands before a postposition ("Hawaiʻi felett")
    "calendar_description": "A Hold által követett hagyományos naptár megjelenítése vagy beállítása",
    "calendar_help_chinese": "农历 – újholdakkal kezdődő hónapok UTC+8 szerint",
    "calendar_help_japanese": "旧暦 – ugyanezek a szabályok UTC+9 szerint",
    "calendar_help_korean": "음력 – ugyanezek a szabályok UTC+9 szerint",
    "calendar_help_vietnamese": "âm lịch – ugyanezek a szabályok UTC+7 szerint",
    "calendar_help_thai": "จันทรคติไทย – a Suriyayart-számítás, a วันพระ napokkal és az ünnepekkel",
    "calendar_help_hawaiian": ("Kaulana Mahina – az éjszakák az első látható holdsarlótól számítva "
                               "Hawaiʻi felett"),
    "calendar_help_samoan": ("Amerikai Szamoa – az éjszakák az első látható holdsarlótól számítva "
                             "Pago Pago felett"),
    "calendar_help_chamorro": ("Guam – az éjszakák az első látható holdsarlótól számítva Hagåtña "
                               "felett"),
    "calendar_help_refaluwasch": ("Északi-Mariana-szigetek – ugyanezek az éjszakák, CHamoru és "
                                  "Refaluwasch nevekkel együtt"),
    "calendar_help_islamic": ("Umm al-Qura – a hidzsra szerinti dátum Szaúd-Arábia polgári "
                              "szabálya szerint, a ramadánnal, a két íddel és a többi ünneppel"),
    "calendar_help_hebrew": ("zsidó naptár – a dátum a rögzített naptár szerint, a ros "
                             "ha-sánával, a pészahhal és a többi ünneppel"),
    "calendar_help_icelandic": ("Misseristal – a régi izlandi naptár nyári és téli hetei, hónapjai "
                                "Harpától Einmánuðurig, valamint nevezetes napjai és holdjai"),
    "calendar_help_almanac": "Old Farmer's Almanac – kertészkedés a Hold szerint és szolunáris időszakok",
    "calendar_help_none": "nincsenek naptársorok, a nyelvtől függetlenül",
    "calendar_help_auto": "az elmentett naptár törlése és a nyelv követése",
    "calendar_natural": ("--lang zh: chinese, ja: japanese, ko: korean, vi: vietnamese, th: thai, "
                         "fa, ar vagy ur: islamic, he: hebrew, is: icelandic; egyébként none"),
    "calendar_set_none": "Naptár kikapcsolva; a holdpanel csak a holdfázis sorait mutatja",
    "calendar_set_lunisolar": ("Beállított naptár: {choice}; a Hold minden nyelven mutatja a "
                               "holdnaptári dátumot, a napév szakaszát és a következő ünnepet"),
    "calendar_set_hawaiian": ("Beállított naptár: {choice}; a Hold minden nyelven megnevez minden "
                              "éjszakát (pō mahina, anahulu és tanács)"),
    "calendar_set_samoan": ("Beállított naptár: {choice}; a Hold minden nyelven megnevez minden "
                            "éjszakát az amerikai szamoai holdnaptár szerint (Masina Fou … Masina "
                            "Maunā)"),
    "calendar_set_chamorro": ("Beállított naptár: {choice}; a Hold minden nyelven megnevez minden "
                              "éjszakát a guami holdnaptár szerint (Sinahen Håcha … Sinahi)"),
    "calendar_set_refaluwasch": ("Beállított naptár: {choice}; a Hold minden nyelven megnevez "
                                 "minden éjszakát az Északi-Mariana-szigetek holdnaptára szerint, "
                                 "a CHamoru név mellett a Refaluwasch névvel"),
    "calendar_set_islamic": ("Beállított naptár: {choice}; a Hold minden nyelven mutatja az Umm "
                             "al-Qura naptár szerinti hidzsra dátumot, a következő hónapot és a "
                             "következő ünnepet"),
    "calendar_set_hebrew": ("Beállított naptár: {choice}; a Hold minden nyelven mutatja a zsidó "
                            "naptár szerinti dátumot, a következő hónapot és a következő ünnepet"),
    "calendar_set_icelandic": ("Beállított naptár: {choice}; a Hold minden nyelven mutatja a régi "
                               "izlandi naptár nyári vagy téli hetét, hónapját, valamint nevezetes "
                               "napjait és holdjait"),
    "calendar_set_thai": ("Beállított naptár: {choice}; a Hold minden nyelven mutatja a holdnaptári "
                          "dátumot, a következő วันพระ napot és a következő ünnepet"),
    "calendar_set_almanac": ("Beállított naptár: {choice}; a Hold minden nyelven mutatja az Old "
                             "Farmer's Almanac kertészeti szabályát és a nap szolunáris időszakait"),
    "calendar_auto": ("Beállított naptár: auto (--lang zh: chinese, ja: japanese, ko: korean, vi: "
                      "vietnamese, th: thai, fa, ar vagy ur: islamic, he: hebrew, is: icelandic; "
                      "egyébként none)"),

    # The zmanim's and the prayers' names stay as the English has them,
    # with no ending: a span between two of them is a dash or brackets
    "hours_description": ("Az órarendszer megjelenítése vagy beállítása, amelyben a sunshine a "
                          "napot mutatja"),
    "hours_help_halachic": ("a zmanim a Gr\"a szerint: napkeltétől napnyugtáig tizenkét részre "
                            "osztva, a nap jelölt időpontjaival"),
    "hours_help_halachic_mga": ("a zmanim a Magen Avraham szerint: alot–tzeit, mindkét oldalon "
                                "hetvenkét perccel"),
    "hours_help_roman": "nappal tizenkét óra (horae), éjjel négy őrség (vigiliae)",
    "hours_help_japanese": "不定時法 – nappal hat és éjjel hat koku, az Edo-kori harangok szerint",
    "hours_help_islamic": ("az imaidők (Fajr…Isha) az ország módszere szerint, és a ramadáni "
                           "böjt"),
    "hours_help_islamic_hanafi": "ugyanez, az Asr a hanafita iskola szerint",
    "hours_help_islamic_shafii": "ugyanez, az Asr a sáfiita iskola szerint",
    "hours_help_method": "számítási módszer: {name}",
    "hours_help_swahili": "szuahéli idő: saa 1 asubuhi reggel hétkor, saa 1 usiku este hétkor",
    "hours_help_none": "nincsenek órák, a nyelvtől függetlenül",
    "hours_help_auto": "az elmentett órarendszer törlése és a nyelv követése",
    "hours_natural": "--lang sw: swahili, egyébként none",
    "hours_run_to_choose": "Egy hagyomány óráihoz futtassa: {commands}.",
    "hours_run_auto": "A beállítás törléséhez futtassa: '{command}'.",
    "hours_set_none": "Órák kikapcsolva; a sunshine a polgári időt mutatja",
    "hours_set_halachic": ("Beállított órarendszer: {choice}; a sunshine a napot a zmanim szerint "
                           "mutatja a Gr\"a nyomán: tizenkét óra napkeltétől napnyugtáig, és a nap "
                           "jelölt időpontjai alot–tzeit"),
    "hours_set_halachic_mga": ("Beállított órarendszer: {choice}; a sunshine a napot a zmanim "
                               "szerint mutatja a Magen Avraham nyomán: tizenkét óra alot–tzeit, a "
                               "Nap két oldalán hetvenkét perccel"),
    "hours_set_roman": ("Beállított órarendszer: {choice}; a sunshine a napot római órákban "
                        "mutatja: nappal tizenkét óra (horae), éjjel négy őrség (vigiliae)"),
    "hours_set_japanese": ("Beállított órarendszer: {choice}; a sunshine a napot nappal hat, "
                           "éjjel hat koku szerint mutatja (明六つ–暮六つ), ahogy az Edo-kori "
                           "harangok ütötték"),
    "hours_set_islamic": ("Beállított órarendszer: {choice}; a sunshine az imaidőket mutatja "
                          "(Fajr…Isha) az ország módszerével, és a ramadáni böjtöt"),
    "hours_set_swahili": ("Beállított órarendszer: {choice}; a sunshine a napot szuahéli időben "
                          "mutatja: tizenkét óra reggel hattól és tizenkét óra este hattól, saa 1 "
                          "asubuhi hétkor"),
    "hours_set_islamic_hanafi": ("Beállított órarendszer: {choice}; a sunshine az imaidőket "
                                 "mutatja, az Asr a hanafita iskola szerinti későbbi időpontban"),
    "hours_set_islamic_shafii": ("Beállított órarendszer: {choice}; a sunshine az imaidőket "
                                 "mutatja, az Asr a sáfiita iskola szerint, az országtól "
                                 "függetlenül"),
    "hours_set_method": ("Beállított órarendszer: {choice}; a sunshine az imaidőket mutatja, "
                         "számítási módszer: {name}, az országtól függetlenül"),
    "hours_auto": "Beállított órarendszer: auto (--lang sw: swahili, egyébként none)",

    "culture_description": ("Az égbolt-hagyomány megjelenítése vagy beállítása, amelyet a sky "
                            "parancs rajzol: kinek a csillagképeit és csillagneveit használja"),
    "culture_help_none": "az IAU égboltja, a nyelvtől függetlenül",
    "culture_help_auto": "az elmentett hagyomány törlése és a nyelv követése",
    "culture_natural": "--lang zh: chinese; egyébként az IAU égboltja",
    "culture_run_to_fix": ("Egy hagyomány rögzítéséhez futtassa: 'linecast culture NAME'; a "
                           "'linecast culture --help' felsorolja őket."),
    "culture_set_none": "Hagyomány kikapcsolva; az égbolt az IAU csillagképeit és neveit mutatja",
    # {title} is the culture's adjective ("skandináv"), set apart in
    # brackets
    "culture_set": ("Beállított hagyomány: {choice} ({title}); az égbolt minden nyelven ennek "
                    "csillagképeit és csillagneveit rajzolja"),
    "culture_auto": "Beállított hagyomány: auto (--lang zh: chinese; egyébként az IAU égboltja)",
}


DOCTOR = {
    "paths": "elérési utak",
    "terminal": "terminál",
    "preferences": "beállítások",
    "environment": "környezet",
    "providers": "szolgáltatók",
    "version": "verzió",
    "platform": "platform",
    "install": "telepítés",
    # The file, so it does not read as the beállítások section below
    "settings": "beállításfájl",
    "cache": "gyorsítótár",
    "map_tiles": "térképcsempék",
    "color": "színek",
    "size": "méret",
    "icons": "ikonok",
    "glyph_check": "jelpróba",
    "glyph_width": "jelszélesség",
    "theme": "téma",
    "right_to_left": "jobbról balra",
    "script_check": "íráspróba",
    "units": "egységek",
    "wind": "szél",
    "clock": "időformátum",
    "dewpoint": "harmatpont",
    "week": "hét",
    "dates": "dátumok",
    "digits": "számjegyek",
    "location": "hely",
    "language": "nyelv",
    "calendar": "naptár",
    "culture": "égbolt",
    "hours": "órák",
    "install_temporary": "ideiglenes (get.sh); megtartásához: `pip install linecast`",
    "settings_exists": "létezik; {keys}",
    "settings_ignored": "{name} (figyelmen kívül hagyva)",
    "settings_no_keys": "nincsenek kulcsok",
    "not_created": "még nem jött létre",
    "cache_exists": "létezik; {count} fájl, {size}",
    "more_than": "több mint {count}",
    "cache_writable": "írható",
    "cache_not_writable": "NEM írható ({reason})",
    "map_tiles_size": "ebből {size} (legfeljebb {cap}, a maps indításakor ürítve)",
    "cache_legacy": "a régebbi hely; a ~/Library/Caches/linecast veszi át, amint ezt törlik",
    "size_unknown": "ismeretlen (nem terminál)",
    "unset": "nincs beállítva",
    "set": "beállítva",
    "not_tty": "a stdout nem tty",
    "theme_classic": "rögzített paletta (--classic-colors)",
    "theme_probed": "a terminál palettája (lekérdezve)",
    "theme_not_tty": "rögzített paletta (nincs lekérdezve: a stdout nem tty)",
    "theme_no_answer": "rögzített paletta (a terminál nem válaszolt a lekérdezésre)",
    "theme_tmux": "{name} alatt; a terminál palettájának továbbításához tmux 3.6 vagy újabb szükséges",
    "icons_nerd": "nerd font (ez a terminál tartalmazza a jeleket)",
    "icons_emoji": ("emoji (interaktív terminál; ha a betűtípusa Nerd Font, futtassa: 'linecast "
                    "icons nerd')"),
    "icons_plain_not_tty": "plain (a stdout nem tty)",
    "icons_plain_console": ("plain (erről a konzolról nem ismert, hogy megjeleníti-e az emojikat; "
                            "a 'linecast icons' választ készletet)"),
    "glyphs_measured": "a terminál saját válaszai",
    "glyphs_assumed": "feltételezett; a terminál nem válaszolt a lekérdezésre",
    "bidi_off": "nincs rendezve (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("a terminál (LINECAST_BIDI=terminal) rendezi a részeket és köti össze "
                          "a betűket, a linecast helyezi el őket"),
    "bidi_terminal_known": ("{terminal} rendezi a részeket és köti össze a betűket, a linecast "
                            "helyezi el őket"),
    "bidi_misplaces": ("{terminal} a jobbról balra írt szöveg utáni részt túl jobbra rajzolja, "
                       "amit a linecast nem tud kijavítani: perzsa, arab vagy héber szöveghez "
                       "használjon másik terminált"),
    "bidi_reads_backwards": ("ha a perzsa, arab vagy héber szöveg visszafelé jelenik meg, a "
                             "terminál saját kétirányú megjelenítése ki van kapcsolva: állítsa be "
                             "ezt: LINECAST_BIDI=linecast"),
    "bidi_linecast": ("a linecast rendezi és köti össze a betűket, és azt kéri a termináltól, "
                      "hogy úgy rajzolja ki őket, ahogy megkapta"),
    "bidi_tmux": ("tmux alatt a kérés csak a 'set -g allow-passthrough on' beállítással jut el a "
                  "külső terminálig"),
    "tides_units": "árapály: {units} ({source})",
    "location_auto": "auto (IP-alapú helymeghatározás)",
    "nothing_set": "nincs semmi beállítva",
    "providers_skipped": "kihagyva (--offline)",
}
