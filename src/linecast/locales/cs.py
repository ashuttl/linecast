"""Czech.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Čeština"


SETTINGS = {
    "decimal": ",",
    # In Czech "40%" reads as the adjective, forty-percent.
    "percent": "{n} %",
    "plural": "czech",
    "metric_wind": "m/s",
}


DAY_NAMES = ["po", "út", "st", "čt", "pá", "so", "ne"]


FULL_DAY_NAMES = ["pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota", "neděle"]


MONTHS = ["led", "úno", "bře", "dub", "kvě", "čvn",
          "čvc", "srp", "zář", "říj", "lis", "pro"]
FULL_MONTHS = ["leden", "únor", "březen", "duben", "květen", "červen",
               "červenec", "srpen", "září", "říjen", "listopad", "prosinec"]


# As Czech Wikipedia's "Solární kalendář Hidžry" spells them, lower-cased
# as Czech writes every month's name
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
    # Inside a date the month is in the genitive, as Czech writes a
    # foreign month there (15. nisanu); dej is left as it is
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


MOON_PHASES = ["Nov", "Dorůstající srpek", "První čtvrť", "Dorůstající Měsíc",
               "Úplněk", "Couvající Měsíc", "Poslední čtvrť", "Couvající srpek"]


HELP = {
    "settings": "nastavení",
    "save_settings": "Uložit změny",
    "unsaved": "neuloženo",
    "saved": "uloženo",
    "settings_saved": "Uloženo jako výchozí.",
    "hint_colors": "barvy",
    "hint_mode": "režim",
    "hint_view": "přepnout pohled",
    "weather_views": "předpověď / měsíc / rok",
    "month_colors": "teplota / odchylka od průměru",
    "history_refresh": "obnovit hodinovou historii",
    "hint_help": "nápověda",
    "key_wheel": "kolečko",
    "key_space": "mezerník",
    "key_hover": "najetí",
    "key_click": "kliknutí",
    "key_drag": "tažení",
    "key_enter": "enter",
    "forecast": "procházet předpověď",
    "now": "zpět na současnost",
    "alert": "přečíst výstrahu",
    "radar_hover": "přečíst výstrahy, teplotu a vítr",
    "browser": "otevřít výstrahu v prohlížeči",
    "refresh": "obnovit předpověď",
    "time30": "posunout čas o 30 minut",
    "time15": "posunout čas o 15 minut",
    "year": "zobrazení dne / roku",
    "bar_colors": "barvy sloupců",
    "sun_times": "časy východu a západu slunce",
    "turn_moon": "otočit Měsíc",
    "hide_text": "skrýt / zobrazit text",
    "calendar": "kotouč / kalendář",
    "months": "o měsíc vpřed nebo zpět",
    "years": "o rok vpřed nebo zpět",
    "days": "o den vpřed nebo zpět",
    "ends": "začátek / konec",
    "tide_views": "zobrazení dne / měsíce / roku / složení",
    "tide_views_no_year": "zobrazení dne / měsíce",
    "tide_times": "hladina v tu hodinu",
    "moon_times": "fáze a časy východu / západu",
    "day": "otevřít den v zobrazení kotouče",
    "look": "rozhlédnout se",
    "target": "k cíli; podruhé k času východu",
    "figures": "obrazce / názvy souhvězdí",
    "cultures": "nebeské tradice",
    "calendars": "tradiční kalendáře",
    "play_time": "běh času: hodina / den / týden za sekundu",
    "compass": "pohled na S, SV, V, JV, J, JZ, Z, SZ",
    "zenith": "pohled přímo vzhůru",
    "moon": "pohled na Měsíc, když je nad obzorem",
    "frames": "krokovat snímky a pozastavit",
    "play": "přehrát / pozastavit (pauza vrátí na současnost)",
    "temperature": "vrstva teploty",
    "wind": "vrstva větru",
    "alerts": "vrstva výstrah",
    "theme": "zvolit motiv",
    "satellite": "radar / družice",
    "help_title": "klávesy",
    "help_close": "esc zavřít",
    "help_pan": "posunout",
    "help_hover": "rozpoznat",
    "help_zoom": "přiblížit",
    "help_search": "hledat",
    "help_keys": "tento seznam",
    "help_quit": "ukončit",
}


WEATHER = {
    "month_temperature": "Hodinová teplota",
    "month_departure": "Odchylka od hodinového průměru {span}",
    "month_from_average": "{value} od průměru",
    "month_at_average": "průměr",
    "month_estimate": "Nedávný modelový odhad",
    "month_repeat": "Opakovaná hodina: průměr obou hodnot",
    "month_small": "Tento pohled vyžaduje alespoň {cols} sloupců a {rows} řádků.",
    "month_loading": "Načítání hodinové historie…",
    "month_unavailable": "Hodinová historie není dostupná.",
    "month_partial": "Část hodinové historie není dostupná.",
    "month_average": "Průměr: stejná hodina, data do sedmi dnů, deset let.",
    "month_rows": "Dva dny na řádek v nízkých terminálech; najetím zobrazíte oba.",
    "month_missing": "Chybějící hodiny zůstávají prázdné; opakované se průměrují.",
    "month_extremes": "Pravý sloupec: nejnižší a nejvyšší hodinová hodnota každého řádku.",
    "today": "Dnes",
    "today_short": "dnes",
    # "z {day}" would decline the weekday (ze středy); the day sits
    # in brackets instead.
    "forecast_stale": "Tato předpověď je zastaralá ({day}); novější se nepodařilo získat.",
    "forecast_stale_at": "Tato předpověď je zastaralá ({day}); novější se v {time} nepodařilo získat.",
    "forecast_fetching": "Získávání novější předpovědi…",
    "loading": "Načítání",
    "alerts_unavailable": "Výstrahy se nepodařilo ověřit.",
    "alerts_stale": "Stav výstrah: {when}; novější se nepodařilo získat.",
    "retry_run": "Spusťte znovu pro nový pokus.",
    "retry_key": "Stiskněte r pro nový pokus.",
    "credit_forecast": "Data o počasí: {source}",
    "credit_alerts": "Výstrahy: {source}",
    "credit_current": "Aktuální počasí: {source}",
    "credit_observed": "Pozorováno v {time} na {place}, {distance} odsud",
    "precip_inch": "″",
    "metric_unit_sep": "\u00a0",
    "feels": "pocitově",
    "wind": "Vítr",
    "gusts": "nárazy",
    "humidity": "Vlhkost",
    "chance": "pravděpodobnost {p}",
    # The kind of precipitation takes the genitive after
    # "pravděpodobnost" and after an amount alike: deště, sněhu.
    "chance_of": "pravděpodobnost {what} {p}",
    "amount_between": "{amount} mezi {a} a {b}",
    "amount_all_day": "{amount} během dne",
    "cloud": "Oblačnost {p}",
    "heaviest_around": "nejsilnější kolem {time}",
    "dew_pt": "Rosný bod",
    "uv": "UV",
    "aqi": "AQI",
    "until": "do {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Kvůli vysoké vlhkosti je pocitově tepleji",
    "feels_sun": "Kvůli slunci je pocitově tepleji",
    "feels_wind": "Kvůli větru je pocitově chladněji",
    "feels_dry": "Kvůli suchému vzduchu je pocitově chladněji",
    "same_temp": "přibližně stejná jako {ref_day}",
    "bit_warmer": "o něco vyšší než {ref_day}",
    "bit_cooler": "o něco nižší než {ref_day}",
    "warmer": "vyšší než {ref_day}",
    "cooler": "nižší než {ref_day}",
    "much_warmer": "mnohem vyšší než {ref_day}",
    "much_cooler": "mnohem nižší než {ref_day}",
    "today_subj": "Dnešní nejvyšší teplota",
    "tomorrow_subj": "Zítřejší nejvyšší teplota",
    "yesterday": "včerejší",
    "today_ref": "dnešní",
    "will_be": "{subject} bude {comparison}",
    "ending": "{desc} skončí {time}",
    "continuing": "{desc} potrvá celý den",
    "ending_becoming": "{desc} {peak_time} přejde {peak_art} a srážky ustanou {time}",
    "continuing_becoming": "{desc} {peak_time} přejde {peak_art} a srážky potrvají celý den",
    "starting": "{desc} pravděpodobně začne {time}",
    "starting_becoming": "{desc} pravděpodobně začne {time} a {peak_time} přejde {peak_art}",
    # Over a span of hours, or in a part of the day, the noun alone, as
    # "starting_chance" and "starting_sure" have it: "Od 17:00 do 20:00
    # pravděpodobně déšť".  "Zesílí" is singular and plural alike
    "starting_span": "{time} pravděpodobně {desc}",
    "starting_span_becoming": "{time} pravděpodobně {desc}, {peak_time} pak {peak}",
    "starting_span_heavier": "{time} pravděpodobně {desc}, {peak_time} zesílí",
    "shortly": "do hodiny",
    "in_about_an_hour": "asi za hodinu",
    "in_a_couple_hours": "za pár hodin",
    "around": "kolem {time}",
    "around_noon": "kolem poledne",
    # "Kolem", "od" and "do" all take the genitive, so one form of noon
    # and midnight serves every slot: "od poledne do 14:00"
    "around_tomorrow": "zítra kolem {time}",
    "span_hours": "od {start} do {end}",
    "span_hours_tomorrow": "zítra od {start} do {end}",
    "noon": "poledne",
    "midnight": "půlnoci",
    "same_time": "zároveň",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "do té doby",
    "overnight": "v noci",
    "early_tomorrow_morning": "zítra brzy ráno",
    "tomorrow_morning": "zítra ráno",
    "tomorrow_afternoon": "zítra odpoledne",
    "tomorrow_evening": "zítra večer",
    "on_day": "v {day}",
    "past_precip": "Za posledních 24\u00a0hodin spadlo {amt} {ptype}",
    "snow": "sněhu",
    "rain": "deště",
    "mixed_precip": "smíšených srážek",
    "Snow": "Sníh",
    "Rain": "Déšť",
    "Mix": "Smíšené",
    "alert_unnamed": "Bez názvu",
    "q_to_close": "q zavře",
    "o_to_open": "o otevře v prohlížeči",
    "scroll": "posun",
    "space_to_now": "mezerník pro návrat na současnost",
    "hist_near_avg": "kolem průměru",
    "hist_above_avg": "o {diff} nad průměrem",
    "hist_below_avg": "o {diff} pod průměrem",
    "avg": "průměr",
    "of_water": "{amt} vody",
    "degrees": "{n}\u00a0stupňů",
    "warmer_by": "o {diff} vyšší než {ref_day}",
    "cooler_by": "o {diff} nižší než {ref_day}",
    "starting_chance": "{time} možná {desc}",
    "starting_chance_becoming": "{time} možná {desc}, {peak_time} pak {peak}",
    "starting_sure": "{time} {desc}",
    "starting_sure_becoming": "{time} {desc}, {peak_time} pak {peak}",
    "continuing_night": "{desc} potrvá celou noc",
    "continuing_night_becoming": "{desc} {peak_time} přejde {peak_art} a srážky potrvají celou noc",
    "more_later": "{time} znovu {desc}",
    # The end is of the precipitation, as in "ending_becoming": the
    # sentence may have turned from one noun to another by then
    "starting_ending": "{sentence}, srážky ustanou {time}",
    "snow_about": "asi {amt}",
    "snow_about_inch": "asi palec",
    "snow_under_inch": "méně než palec",
    "snow_by": "{time} napadne {amount} sněhu",
    "snow_first": "nejprve napadne {amount} sněhu",
    "snow_more_ending": "{sentence}, napadne ještě {amount}",
    "snow_more_by": "{sentence}, {time} napadne ještě {amount}",
    "snow_in_all": "{sentence}, celkem {amount}",
    "fog_ending": "Mlha se rozplyne {time}",
    "fog_continuing": "Mlha potrvá celý den",
    "fog_continuing_night": "Mlha potrvá celou noc",
    "fog_starting": "{time} mlha",
    "fog_starting_ending": "{time} mlha, {end} se rozplyne",
    "then_early_morning": "brzy ráno",
    "then_morning": "ráno",
    "then_later_morning": "dopoledne",
    "then_afternoon": "odpoledne",
    "then_later_afternoon": "později odpoledne",
    "then_evening": "večer",
    "then_later_evening": "později večer",
    "this_morning": "dnes ráno",
    "this_afternoon": "dnes odpoledne",
    "this_evening": "dnes večer",
    "tonight": "dnes v noci",
    "sky_clearing": "{time} se vyjasní",
    "sky_clouding": "{time} se zatáhne",
    "on_full_day": "v {day}",
    "rain_next_chance": "{time} možná {desc}",
    "rain_next_likely": "{time} pravděpodobně {desc}",
    "rain_next": "{time} {desc}",
    "on_two_days": "{first} a {second}",
    "from_day_to_day": "od {first} do {last}",
    "rain_run_heaviest": "{sentence}, nejsilnější {day}",
    "tomorrow_and_day": "zítra a {second}",
    "from_tomorrow_to_day": "od zítřka do {last}",
    "on_tomorrow": "zítra",
    "rain_run_with": "{sentence}, {day} i {with}",
    "rain_run_then": "{sentence}, {day} pak {with}",
    "rain_run_heaviest_with": "{sentence}, nejsilnější {day}, tehdy i {with}",
    "gusts_to": "{time} nárazy větru až {speed}",
    "with_gusts": "{sentence}, nárazy větru až {speed}",
    "freeze_tonight": "{time} klesne teplota pod bod mrazu, až na {temp}",
    "freeze_light": "{time} klesne teplota pod bod mrazu",
    "feels_ahead_hot": "{time} bude pocitově až {temp}",
    "feels_ahead_hot_humid": "Kvůli vysoké vlhkosti bude {time} pocitově až {temp}",
    "feels_ahead_hot_sun": "Kvůli slunci bude {time} pocitově až {temp}",
    "feels_ahead_cold": "{time} bude pocitově až {temp}",
    "feels_ahead_cold_wind": "Kvůli větru bude {time} pocitově až {temp}",
    "starting_pl": "{desc} pravděpodobně začnou {time}",
    "starting_becoming_pl": "{desc} pravděpodobně začnou {time} a {peak_time} přejdou {peak_art}",
    "continuing_pl": "{desc} potrvají celý den",
    "continuing_becoming_pl": "{desc} {peak_time} přejdou {peak_art} a srážky potrvají celý den",
    "degrees_one": "{n}\u00a0stupeň",
    "degrees_few": "{n}\u00a0stupně",
    "will_be_then": "Nejvyšší teplota bude {comparison}",
    "high_up_to": "{time} vystoupí teplota až na {temp}",
    "high_only_up_to": "{time} vystoupí teplota jen na {temp}",
    "highs_warmer": "{day} se oteplí",
    "highs_cooler": "{day} se ochladí",
    "highs_much_warmer": "{day} se výrazně oteplí",
    "highs_much_cooler": "{day} se výrazně ochladí",
    "highs_then_cooler": "{change}, {then} se pak znovu ochladí",
    "highs_then_warmer": "{change}, {then} se pak znovu oteplí",
    "ending_becoming_pl": "{desc} {peak_time} přejdou {peak_art} a srážky ustanou {time}",
    "ending_heavier": "{desc} {peak_time} zesílí a skončí {time}",
    "continuing_heavier": "{desc} {peak_time} zesílí a potrvá celý den",
    "continuing_heavier_pl": "{desc} {peak_time} zesílí a potrvají celý den",
    "continuing_night_pl": "{desc} potrvají celou noc",
    "continuing_night_becoming_pl": "{desc} {peak_time} přejdou {peak_art} a srážky potrvají celou noc",
    "continuing_night_heavier": "{desc} {peak_time} zesílí a potrvá celou noc",
    "continuing_night_heavier_pl": "{desc} {peak_time} zesílí a potrvají celou noc",
    "starting_heavier": "{desc} pravděpodobně začne {time} a {peak_time} zesílí",
    "starting_heavier_pl": "{desc} pravděpodobně začnou {time} a {peak_time} zesílí",
    "this_morning_by": "do poledne",
    "this_afternoon_by": "do večera",
    "this_evening_by": "během večera",
    "tonight_by": "do půlnoci",
    "tomorrow_morning_by": "do zítřejšího rána",
    "tomorrow_afternoon_by": "do zítřejšího odpoledne",
    "tomorrow_evening_by": "do zítřejšího večera",
}


CONDITIONS = {
    0: "Jasno", 1: "Skoro jasno", 2: "Polojasno", 3: "Zataženo",
    45: "Mlha", 48: "Námrazová mlha",
    51: "Slabé mrholení", 53: "Mrholení", 55: "Silné mrholení",
    56: "Mrznoucí mrholení", 57: "Mrznoucí mrholení",
    61: "Slabý déšť", 63: "Déšť", 65: "Silný déšť",
    66: "Mrznoucí déšť", 67: "Mrznoucí déšť",
    71: "Slabé sněžení", 73: "Sněžení", 75: "Silné sněžení", 77: "Sněhové krupky",
    80: "Slabé přeháňky", 81: "Přeháňky", 82: "Silné přeháňky",
    85: "Sněhové přeháňky", 86: "Silné sněhové přeháňky",
    95: "Bouřka", 96: "Bouřka", 99: "Bouřka",
    "mostly_cloudy": "Oblačno",
}


PRECIP = {
    51: "slabé mrholení", 53: "mrholení", 55: "silné mrholení",
    56: "mrznoucí mrholení", 57: "mrznoucí mrholení",
    61: "slabý déšť", 63: "déšť", 65: "silný déšť",
    66: "mrznoucí déšť", 67: "mrznoucí déšť",
    71: "slabé sněžení", 73: "sněžení", 75: "silné sněžení", 77: "sněhové krupky",
    80: "slabé přeháňky", 81: "přeháňky", 82: "silné přeháňky",
    85: "sněhové přeháňky", 86: "silné sněhové přeháňky",
    95: "bouřka", 96: "bouřka", 99: "bouřka",
}


PRECIP_CLASSES = {"_pl": {77, 80, 81, 82, 85, 86}}


PRECIP_PARTITIVES = {
    51: "ve slabé mrholení", 53: "v mrholení", 55: "v silné mrholení",
    56: "v mrznoucí mrholení", 57: "v mrznoucí mrholení",
    61: "ve slabý déšť", 63: "v déšť", 65: "v silný déšť",
    66: "v mrznoucí déšť", 67: "v mrznoucí déšť",
    71: "ve slabé sněžení", 73: "ve sněžení", 75: "v silné sněžení",
    77: "ve sněhové krupky",
    80: "ve slabé přeháňky", 81: "v přeháňky", 82: "v silné přeháňky",
    85: "ve sněhové přeháňky", 86: "v silné sněhové přeháňky",
    95: "v bouřku", 96: "v bouřku", 99: "v bouřku",
}


PRECIP_RUNS = {95: "bouřky", 96: "bouřky", 99: "bouřky"}


ON_DAY = {2: "ve {day}", 3: "ve {day}"}


ON_FULL_DAY = {2: "ve středu", 3: "ve čtvrtek", 5: "v sobotu", 6: "v neděli"}


DAY_SPANS = {
    "and_first": {0: "v pondělí", 1: "v úterý", 2: "ve středu", 3: "ve čtvrtek", 4: "v pátek", 5: "v sobotu", 6: "v neděli"},
    "and_second": {0: "v pondělí", 1: "v úterý", 2: "ve středu", 3: "ve čtvrtek", 4: "v pátek", 5: "v sobotu", 6: "v neděli"},
    "from": {0: "pondělí", 1: "úterý", 2: "středy", 3: "čtvrtka", 4: "pátku", 5: "soboty", 6: "neděle"},
    "to": {0: "pondělí", 1: "úterý", 2: "středy", 3: "čtvrtka", 4: "pátku", 5: "soboty", 6: "neděle"},
}


LOCATIONS = {
    "locations": "Místa",
    "add": "Přidat místo",
    "clear": "Vymazat nedávná místa",
    "loading": "Načítání {name}…",
    "failed": "Nepodařilo se načíst počasí pro {name}. Zkuste to znovu.",
    "save": "Uložit {name} jako výchozí",
    "saved": "{name} je výchozí místo pro všechna zobrazení.",
    "save_failed": "Nepodařilo se uložit výchozí místo. Zkuste to znovu.",
    "place_failed": "Nepodařilo se načíst: {name}. Zkuste to znovu.",
}


RADAR = {
    "loading": "načítání…",
    "hint": "mezerník přehrát/pauza · kolečko/←→ krok · +/- zoom · tažení / wasd · 1 teplota · 2 vítr · c motiv · v družice · q konec",
    "theme": "motiv",
    "now": "nyní",
    # "12 km SV od Prahy" would put the genitive on the place name;
    # the place comes first, and the distance after a comma.
    "near": "{name}, {dist} {unit} {dir}",
    "compass": "S SV V JV J JZ Z SZ",
    "forecast": "předpověď",
    # Czech sets the percent sign off with a space: 40 %.
    "echo_pct": "{pct} % odraz",
    "cloud_pct": "{pct} % oblačnost",
    "water": "voda",
    "radar_unavailable": "radar není k dispozici ({err})",
    "credit_model": "Model srážek: {source} (zde není radar)",
    "no_frames": "žádné snímky radaru",
}


MAPS = {
    "hint": "wasd · v zobrazení · / hledat · ? nápověda",
    "hint_route": "r trasa · n smazat",
    # "Hloubky jezer:" is a cell too wide for the footer; batymetrie is
    # the word for the measured depths of water
    "credit_terrain": "Terén: {source}",
    "credit_lights": "Světla: {source}",
    "credit_clouds": "Oblačnost: {source}",
    "credit_lake_depths": "Batymetrie: {source}",
    "credit_directions": "Trasy {source}",
    "unavailable": "terén není k dispozici ({err})",
    "streets_unavailable": "dlaždice ulic nejsou k dispozici ({err})",
    "offline": "žádné dlaždice",
    "mode_terrain": "terén",
    "mode_street": "ulice",
    # "slunce nad Prahou" would decline the place name; the sun is
    # at the zenith there, and the place follows a colon.
    "sun_over": "slunce v zenitu: {place}",
    "search_prompt": "hledat místo",
    "search_dest_prompt": "hledat cíl",
    "search_origin_prompt": "hledat výchozí bod",
    "search_hint": "↑↓ výběr · enter přejít · esc zavřít",
    "search_none": "nic nenalezeno",
    "search_error": "hledání není k dispozici",
    "dir_wait": "plánování trasy…",
    "dir_none": "žádná trasa",
    "dir_unavailable": "trasy nejsou k dispozici",
    "profile_car": "autem",
    "profile_bike": "na kole",
    "profile_foot": "pěšky",
    "dir_from": "odkud",
    "dir_to": "kam",
    "dir_mode": "způsob",
    "steps_hint": "↑↓ krok · esc zavřít",
    "help_zoom_pointer": "přiblížit u ukazatele",
    "help_reset": "na začátek",
    "help_view": "ulice · terén",
    "help_labels": "popisky a čáry",
    "help_sky": "denní světlo · oblačnost",
    "sky_daylight": "denní světlo",
    "sky_clouds": "oblačnost",
    "help_spin": "otáčet glóbem",
    "help_directions": "trasa",
    "help_origin": "nastavit výchozí bod",
    "help_profile": "způsob dopravy",
    "poi_airport": "letiště",
    "poi_peak": "vrchol",
    "poi_station": "nádraží",
    "poi_hospital": "nemocnice",
    "poi_civic": "úřad · škola",
    "poi_lodging": "ubytování",
    "poi_notable": "muzeum · pamětihodnost",
    "poi_worship": "kostel · chrám",
    "poi_ferry": "přívoz · přístav",
    "poi_other": "místo",
    "poi_capital": "hlavní město",
    "hov_motorway": "dálnice",
    "hov_ramp": "nájezd",
    "hov_trunk": "rychlostní silnice",
    "hov_primary": "hlavní silnice",
    "hov_secondary": "vedlejší silnice",
    "hov_minor": "ulice",
    "hov_service": "obslužná komunikace",
    "hov_path": "stezka",
    "hov_rail": "železnice",
    "hov_transit": "linka MHD",
    "hov_ferry": "přívoz",
    "hov_river": "řeka",
    "hov_stream": "potok",
    "hov_runway": "ranvej",
    "hov_taxiway": "pojezdová dráha",
    "hov_border": "hranice",
    "hov_coast": "pobřeží",
    "hov_water": "voda",
    "hov_park": "park",
    "hov_building": "budova",
    "hov_urban": "zástavba",
}


TIDES = {
    "space_to_now": "mezerník pro návrat na současnost",
    "waves": "Vlny",
    "swell": "Mrtvé vlnění",
    "water": "Voda",
    "tide_model": "Slapový model Open-Meteo",
    "model_point": "Slapový model",
    "station_id": "Stanice {id}",
    "loading": "Načítání",
    "no_tides": "Pro {name} není předpověď přílivu a odlivu.",
    "load_failed": "Nepodařilo se načíst příliv a odliv pro {name}. Zkuste to znovu.",
    "high": "Příliv",
    "low": "Odliv",
    "no_data": "Žádné údaje o přílivu a odlivu",
    "flood_stage": "hranice záplav",
    "highest_on": "maximum {h} {date}",
    "predicted": "předpověď",
    "measured": "měření",
    "modeled": "model",
    "makeup_headline": "Co tady hýbe přílivem a odlivem",
    "makeup_twice": "Dvakrát denně",
    "makeup_once": "Jednou denně",
    "makeup_moon": "Měsíc",
    "makeup_sun": "Slunce",
    "makeup_distance": "Vzdálenost Měsíce",
    # "Sklon Měsíce" would read as a tilted axis; this says off the equator
    "makeup_moon_tilt": "Měsíc mimo rovník",
    "makeup_sun_tilt": "Slunce mimo rovník",
    "makeup_key_size": "Každá výška je půl rozdílu, jaký ta příčina vyvolá mezi odlivem a přílivem.",
    "makeup_key_gain": "× ji srovnává s tím, co by táž příčina vyvolala v ideálním oceánu.",
    "makeup_key_sea": "Tvar a hloubka moře mění, jak velká ta výška tady vyjde.",
    "makeup_key_phases": "nov, úplněk",
    "makeup_mark_near": "p",
    "makeup_key_near": "Měsíc nejblíž",
    "makeup_key_far": "nejseverněji, nejjižněji",
    "makeup_key_equator": "nad rovníkem",
}


SUNSHINE = {
    "today": "dnes",
    # "před" takes the instrumental, whose plural is "dny" for every
    # count above one; "za" takes the accusative, "dny" to four
    # and "dní" beyond.
    "in_day": "za {n} den",
    "in_days_few": "za {n} dny",
    "in_days": "za {n} dní",
    "day_ago": "před {n} dnem",
    "days_ago_few": "před {n} dny",
    "days_ago": "před {n} dny",
    "sky_night": "noc",
    "sky_astronomical": "astronomický soumrak",
    "sky_nautical": "nautický soumrak",
    "sky_civil": "občanský soumrak",
    "sky_astronomical_dawn": "astronomické svítání",
    "sky_nautical_dawn": "nautické svítání",
    "sky_civil_dawn": "občanské svítání",
    "sky_day": "den",
    "midnight_sun": "půlnoční slunce",
    "polar_night": "polární noc",
    "solar_noon": "sluneční poledne",
    "sunrise": "východ slunce",
    "sunset": "západ slunce",
}


HOURS = {"night": "noc", "in_time": "za {dur}", "koku": "1 koku", "fast": "půst",
         "midnight": "půlnoc", "iftar": "iftár",
         "candles": "svíčky", "candle_lighting": "zapálení svíček"}


# The time of day, then the strokes of the bell; the animals as in ZODIAC,
# in the genitive. 昼八つ, around two in the afternoon, is "odpoledne":
# "den osm" would read as the eighth day.
EDO_HOURS = {
    "ake_mutsu": "úsvit šest",
    "ake_mutsu_full": "úsvit šest, hodina Zajíce",
    "asa_itsutsu": "ráno pět",
    "asa_itsutsu_full": "ráno pět, hodina Draka",
    "asa_yotsu": "ráno čtyři",
    "asa_yotsu_full": "ráno čtyři, hodina Hada",
    "hiru_kokonotsu": "poledne devět",
    "hiru_kokonotsu_full": "poledne devět, hodina Koně",
    "hiru_yatsu": "odpoledne osm",
    "hiru_yatsu_full": "odpoledne osm, hodina Kozy",
    "yuu_nanatsu": "večer sedm",
    "yuu_nanatsu_full": "večer sedm, hodina Opice",
    "kure_mutsu": "soumrak šest",
    "kure_mutsu_full": "soumrak šest, hodina Kohouta",
    "yoru_itsutsu": "noc pět",
    "yoru_itsutsu_full": "noc pět, hodina Psa",
    "yoru_yotsu": "noc čtyři",
    "yoru_yotsu_full": "noc čtyři, hodina Prasete",
    "yoru_kokonotsu": "půlnoc devět",
    "yoru_kokonotsu_full": "půlnoc devět, hodina Krysy",
    "yoru_yatsu": "noc osm",
    "yoru_yatsu_full": "noc osm, hodina Buvola",
    "akatsuki_nanatsu": "rozbřesk sedm",
    "akatsuki_nanatsu_full": "rozbřesk sedm, hodina Tygra",
}


MOON = {
    "illuminated": "osvětleno {pct} %",
    "age": "den {age} z {total}",
    "lunar_age": "stáří Měsíce {age} d",
    "up_now": "Nad obzorem",
    "above_horizon": "{alt}° nad obzorem",
    "below_horizon": "Pod obzorem",
    "moonrise": "Východ Měsíce",
    "moonset": "Západ Měsíce",
    "in_days": "za {days} d",
    "begins_at_sunset": "začíná západem slunce",
    "in_time": "za {dur}",
    "year_day": "Den {n} z {total}",
    "week_of_summer": "{n}. týden léta",
    "week_of_winter": "{n}. týden zimy",
    "light_of_moon": "Měsíc dorůstá",
    "dark_of_moon": "Měsíc couvá",
    "good_for": "Vhodné: {things}",
    "hold_off": "Počkejte: {things}",
    "light_good": "setí nadzemních plodin, roubování, přesazování",
    "light_hold": "kořenová zelenina",
    "dark_good": "kořenová zelenina, řez, pletí",
    "dark_hold": "setí nadzemních plodin",
    "solunar_major": "Solunární hlavní",
    "solunar_minor": "vedlejší",
    "spring_equinox": "Jarní rovnodennost",
    "summer_solstice": "Letní slunovrat",
    "autumn_equinox": "Podzimní rovnodennost",
    "winter_solstice": "Zimní slunovrat",
    "lunar_date": "{day}. den {month}. měsíce",
    "lunar_date_leap": "{day}. den přestupného {month}. měsíce",
    "lunar_month_start": "m{month}",
    "thai_month": "měsíc {month}",
    "thai_waxing": "{month} · {day}. den dorůstání",
    "thai_waning": "{month} · {day}. den couvání",
    # ZODIAC holds the animals in the genitive: "Rok Koně"
    "animal_year": "Rok {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra dnes",
    # A foreign month's name stays in the nominative after the day, as
    # Czech Wikipedia writes "1. muharram roku 1"
    "hijri_date": "{day}. {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nourúz {year}",
    "hebrew_date": "{day}. {month} {year}",
    "rosh_chodesh": "Roš chodeš {month}",
}


MOON_CALENDARS = {
    "chinese": "čínský",
    "japanese": "japonský",
    "korean": "korejský",
    "vietnamese": "vietnamský",
    "thai": "thajský",
    "hawaiian": "havajský",
    "samoan": "samojský",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "islámský",
    "hebrew": "židovský",
    "icelandic": "islandský",
    "almanac": "Old Farmer's Almanac",
    "none": "žádný",
}


# Czech Wikipedia's "24 ťie-čchi"
SOLAR_TERMS = {
    "spring_equinox": "Jarní rovnodennost",
    "clear_and_bright": "Jasno a světlo",
    "grain_rain": "Obilný déšť",
    "start_of_summer": "Začátek léta",
    "grain_buds": "Růst obilí",
    "grain_in_ear": "Zrání obilí",
    "summer_solstice": "Letní slunovrat",
    "minor_heat": "Mírné horko",
    "major_heat": "Velké horko",
    "start_of_autumn": "Začátek podzimu",
    "end_of_heat": "Konec horka",
    "white_dew": "Bílá rosa",
    "autumn_equinox": "Podzimní rovnodennost",
    "cold_dew": "Chladná rosa",
    "frosts_descent": "Jinovatka",
    "start_of_winter": "Začátek zimy",
    "minor_snow": "Malý sníh",
    "major_snow": "Velký sníh",
    "winter_solstice": "Zimní slunovrat",
    "minor_cold": "Malá zima",
    "major_cold": "Velká zima",
    "start_of_spring": "Začátek jara",
    "rain_water": "Dešťová voda",
    "awakening_of_insects": "Probouzení hmyzu",
}


# Czech Wikipedia's titles where it has the festival (Čínský Nový rok,
# Svátek lampiónů, Festival dračích lodí, Svátek středu podzimu, Cukimi,
# Sollal, Svátek Tano, Čchusok, Vietnamský Nový rok), and otherwise the
# Czech transcription of the Chinese and Japanese name (Čchi-si,
# Čchung-jang, Džúsan'ja), the Korean romanization, or the Vietnamese
# name as Vietnamese writes it.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Čínský Nový rok",
    "lantern_festival": "Svátek lampiónů",
    "dragon_boat": "Festival dračích lodí",
    "qixi": "Čchi-si",
    "mid_autumn": "Svátek středu podzimu",
    "double_ninth": "Čchung-jang",
    "tsukimi": "Cukimi",
    "jusanya": "Džúsan'ja",
    "seollal": "Sollal",
    "daeboreum": "Daeboreum",
    "dano": "Svátek Tano",
    "chuseok": "Čchusok",
    "tet": "Vietnamský Nový rok",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Giỗ Tổ Hùng Vương",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Svátek středu podzimu",
    "kitchen_gods": "Ông Táo về trời",
}


# Czech Wikipedia names Makha Bucha, Vesak, Loi Krathong and Songkran;
# the rest keep the Thai romanization.
THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Vesak",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loi Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Zdroj: {site}",
}


# In the genitive, for MOON's "Rok {animal}" and the Edo hours; the
# animals as Czech Wikipedia's "Čínský zvěrokruh" lists them
ZODIAC = {
    "rat": "Krysy",
    "ox": "Buvola",
    "tiger": "Tygra",
    "rabbit": "Zajíce",
    "dragon": "Draka",
    "snake": "Hada",
    "horse": "Koně",
    "goat": "Kozy",
    "monkey": "Opice",
    "rooster": "Kohouta",
    "dog": "Psa",
    "pig": "Prasete",
}


# As Czech Wikipedia's "Islámský kalendář" lists them
HIJRI_MONTHS = {
    "muharram": "muharram",
    "safar": "safar",
    "rabi_al_awwal": "ar-rabí al-awwal",
    "rabi_al_thani": "ar-rabí as-sání",
    "jumada_al_ula": "džumádá al-úlá",
    "jumada_al_thani": "džumádá al-áchira",
    "rajab": "radžab",
    "shaban": "ša'bán",
    "ramadan": "ramadán",
    "shawwal": "šawwál",
    "dhu_al_qadah": "dhú'l-ka'da",
    "dhu_al_hijjah": "dhú'l-hidždža",
    # Inside a date the one-word names take the genitive (27. ramadánu),
    # as Czech Wikipedia's prose writes a foreign month after the day;
    # the compound names stay as they are
    "muharram_in_date": "muharramu",
    "safar_in_date": "safaru",
    "rajab_in_date": "radžabu",
    "shaban_in_date": "ša'bánu",
    "ramadan_in_date": "ramadánu",
    "shawwal_in_date": "šawwálu",
}


# Czech Wikipedia's titles: Muslimský Nový rok, Ašúra, Mawlid, Laylat
# al-Qadr, Svátek přerušení půstu, Svátek oběti; Arafát as its article
# spells the hill, in the genitive
HIJRI_OBSERVANCES = {
    "new_year": "Muslimský Nový rok",
    "ashura": "Ašúra",
    "mawlid": "Mawlid",
    "ramadan": "Začátek ramadánu",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Svátek přerušení půstu",
    "arafah": "Den Arafátu",
    "eid_adha": "Svátek oběti",
}


# Czech Wikipedia's titles (Nourúz, Mehragán, Jaldá, Sada,
# Čaháršanba-súrí); Sizdah bedar and Tírgán in the same transcription
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nourúz",
    "sizdah_bedar": "Sizdah bedar",
    "tirgan": "Tírgán",
    "mehregan": "Mehragán",
    "yalda": "Jaldá",
    "sadeh": "Sada",
    "chaharshanbe_suri": "Čaháršanba-súrí",
}


SKY = {
    "sun": "Slunce", "moon": "Měsíc",
    "mercury": "Merkur", "venus": "Venuše", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturn", "uranus": "Uran",
    "neptune": "Neptun",
    "facing": "pohled na {dir}",
    "field_of_view": "zorné pole {deg}°",
    "overhead": "v zenitu",
    "planets_none": "žádná planeta nad obzorem",
    "star": "hvězda",
    # Czech star charts give brightness as "4,3 mag"
    "magnitude": "{mag} mag",
    "search_prompt": "název nebo katalogové číslo",
    "search_none": "nic takového jména",
    "rises_at": "{name} vychází v {time} na {dir}",
    "never_rises": "{name} odsud nikdy nevychází",
    "search_jump": "enter znovu pro přechod na tento okamžik",
    "tradition": "tradice",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "běloruská",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "čínská",
    "chinese-modern": "čínská současná",
    "hawaiian": "havajská",
    "indian": "védská (Indie)",
    "japanese": "japonské lunární domy",
    "mandar": "Mandar",
    "maori": "maorská",
    "mongolian": "mongolská",
    "norse": "severská",
    "romanian": "rumunská",
    "ruelle": "Ruelle",
    "sami": "sámská",
    "siberian": "sibiřská",
    "tongan": "tonžská",
    "tukano": "Tukano",
    "snt": "západní (Sky & Telescope)",
    "rey": "západní (H.A.Rey)",
}


# As Czech Wikipedia's "Židovský kalendář" writes them, lower-cased; the
# Roman numeral of an ordinal takes its full stop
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
    "shevat": "ševat",
    "adar": "adar",
    "adar_2": "adar II.",
    "adar_1": "adar I.",
    # Inside a date the month is in the genitive, as Czech Wikipedia's
    # prose writes it (15. nisanu, 9. avu, 17. tamuzu); tišri does not
    # decline
    "nisan_in_date": "nisanu",
    "iyar_in_date": "ijaru",
    "sivan_in_date": "sivanu",
    "tammuz_in_date": "tamuzu",
    "av_in_date": "avu",
    "elul_in_date": "elulu",
    "cheshvan_in_date": "chešvanu",
    "kislev_in_date": "kislevu",
    "tevet_in_date": "tevetu",
    "shevat_in_date": "ševatu",
    "adar_in_date": "adaru",
    "adar_2_in_date": "adaru II.",
    "adar_1_in_date": "adaru I.",
}


# Czech Wikipedia's titles, as its "Židovské svátky" lists them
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
    "shavuot": "Šavu'ot",
    "tisha_bav": "Tiš'a be-av",
}


# Help lines are lower-case phrases where English's are, and a flag's
# action is in the third person, as Czech command-line tools write it
# ("zobrazí tuto nápovědu a skončí").  A typed query or name stands in
# Czech quotation marks; a command to type keeps its straight quotes.
CLI = {
    # Czech puts no comma before "nebo" in a list
    "or_two": "{first} nebo {last}",
    "or_more": "{rest} nebo {last}",

    "usage_description": ("linecast {version} — počasí, slunce, Měsíc, obloha, příliv a odliv, "
                          "radar a mapy v terminálu"),
    "section_commands": "příkazy",
    "section_settings": "nastavení (samotný příkaz je zobrazí, s hodnotou je nastaví)",
    "section_housekeeping": "údržba",
    "usage_epilog": ("Pro jedno spuštění lze nastavení nahradit přepínačem: --location \"Plzeň\" "
                     "nebo 41.88,-87.63, --lang fr, --imperial, --24h. Volby každého příkazu "
                     "vypíše jeho --help."),
    "moon_tonight": "{icon} {name}, osvětleno {percent}",
    "blurb_weather": "Aktuální počasí, průběh teploty během dne, předpověď a výstrahy",
    "blurb_sunshine": "Dráha slunce po obloze od úsvitu do soumraku nebo celý rok",
    "blurb_moon": "Měsíc, jak dnes vypadá, jeho východ, západ a kalendář fází",
    "blurb_sky": "Hvězdy, planety a Mléčná dráha nad vámi, jak je uvidíte",
    "blurb_tides": "Graf slapů z nejbližší stanice, jinde z globálního modelu",
    "blurb_radar": "Meteorologický radar nad mapou, minulá hodina a příští",
    "blurb_maps": "Mapy ulic, stínovaný reliéf a trasy",
    "blurb_link": "Vytvoří krátké příkazy weather, moon, … vedle linecast",
    "blurb_doctor": "Soubory, schopnosti terminálu a dostupnost poskytovatelů",
    "blurb_completion": "Skript doplňování pro bash, zsh, fish nebo nushell",
    "blurb_location": "Pevné místo namísto toho, které napovídá vaše IP adresa",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: jednotka rychlosti větru bez ohledu na ostatní jednotky",
    "blurb_clock": "12hodinový nebo 24hodinový",
    "blurb_week": "{choices}: kterým dnem začíná týden v kalendáři Měsíce",
    "blurb_dewpoint": "{choices}: rosný bod jako tlumená čára za hodinovou křivkou teploty",
    "blurb_dates": "{choices}: kalendář, ve kterém se píší data (v perštině je výchozí solar-hijri)",
    "blurb_digits": ("latin (0-9) nebo native: číslice, kterými se píší čísla (v perštině je "
                     "výchozí native, ۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: tradiční kalendář zobrazený u Měsíce",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong a sedmnáct dalších, nebo none: "
                      "čí souhvězdí se na obloze kreslí"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili nebo none: hodiny, "
                    "podle kterých sunshine počítá den"),

    "argparse_usage": "použití: ",
    "argparse_options": "volby",
    "argparse_positionals": "poziční argumenty",
    "argparse_error": "{prog}: chyba: {message}",

    "help_flag": "zobrazí tuto nápovědu a skončí",
    "version_flag": "zobrazí verzi programu a skončí",
    "debug_flag": "vypisuje diagnostické údaje na stderr",

    "view_epilog": "V živém zobrazení vypíše ovládání klávesa ?; Esc nápovědu zavře.",
    "group_units_clock_language": "jednotky, čas a jazyk",
    "group_units_language": "jednotky a jazyk",
    "group_clock_language": "čas a jazyk",
    "group_language": "jazyk",
    "group_icons_colors": "ikony a barvy",
    "group_output": "výstup",
    "group_other": "ostatní",

    "location_help": "místo jako 'lat,lng' nebo název",
    "celsius_help": "teploty ve stupních Celsia bez ohledu na ostatní jednotky",
    "fahrenheit_help": "teploty ve stupních Fahrenheita bez ohledu na ostatní jednotky",
    "kn_knots": "kn (uzly)",
    "wind_units_help": ("{choices}\nRychlost větru v této jednotce bez ohledu na ostatní jednotky. "
                        "Výchozí: mph s imperiálními jednotkami; s metrickými m/s v jazycích, "
                        "jejichž předpovědi ji používají, jinak km/h; uloží ji 'linecast wind'"),
    "clock_24_help": "24hodinový formát času",
    "clock_12_help": "12hodinový formát času",
    "lang_help": ("{codes}; nebo regionální varianta: {variants}\nJazyk, kterým linecast mluví. "
                  "Výchozí: jazyk terminálu; uloží ho 'linecast language'"),
    "icons_help": ("Glyfy Nerd Font, standardní emoji nebo prostý Unicode. Výchozí: co terminál "
                   "umí zobrazit; uloží je 'linecast icons'"),
    "classic_colors_help": "pevná paleta místo palety přizpůsobené barvám terminálu",
    "print_help": "jednorázový výpis místo živého zobrazení",
    "width_help": ("šířka výstupu v buňkách nebo procentech terminálu, např. 80 nebo 50% "
                   "(zapne i --print)"),
    "height_help": ("výška výstupu v buňkách nebo procentech terminálu, např. 24 nebo 50% "
                    "(zapne i --print)"),
    "oneline_help": "jediný řádek pro stavový panel nebo výzvu shellu",
    "prose_help": "vypíše předpověď slovy; s --oneline následuje za tímto řádkem",
    "json_help": "strojově čitelný výstup JSON (zapne i --print)",
    "search_help": "vyhledá místo a skončí",

    "zoom_invalid": "očekávány stupně větší než 0, zadáno {value}",
    "dimension_invalid": "očekáván kladný počet buněk nebo procento (0 < % <= 100)",
    "wind_units_invalid": "očekáváno {choices}, zadáno {value}",
    "flags_together": "{first} nelze kombinovat s {second}",
    "size_flags_together": "--width a --height určují velikost zobrazení; s {flags} je nelze použít",
    "view_flag_refused_today": ("{flag} nemá výstup {mode} ({flag} je zobrazení; {mode} popisuje "
                                "dnešek)"),
    "view_flag_refused_now": ("{flag} nemá výstup {mode} ({flag} je zobrazení; {mode} popisuje "
                              "přítomný okamžik)"),

    "weather_metric_help": ("metrické jednotky: stupně Celsia, km/h (m/s v jazycích, které je "
                            "používají), mm"),
    "weather_imperial_help": "imperiální jednotky: stupně Fahrenheita, mph, palce",
    "weather_temp_range_help": ("měřítko grafu teploty: typický rok na tomto místě (climate), jen "
                                "tato předpověď (forecast), nebo -40 až 50 °C (world). Výchozí: "
                                "auto, tedy climate, je-li okno dost vysoké"),
    "weather_no_shading_help": "bez stínování dne a noci za hodinovým grafem",
    "weather_dewpoint_help": "rosný bod jako tlumená čára za hodinovou křivkou teploty",
    "weather_year_help": ("otevře roční zobrazení: maxima, minima a srážky ve srovnání s "
                          "posledními deseti lety (v přepíná předpověď / měsíc / rok)"),
    "weather_month_help": ("otevře hodinové teploty tohoto měsíce (šipky listují měsíci; m "
                           "přepíná teplotu / odchylku)"),
    "weather_month_departure_help": ("otevře odchylky tohoto měsíce od desetiletého hodinového "
                                     "průměru"),

    "tides_metric_help": "výšky v metrech",
    "tides_imperial_help": "výšky ve stopách",
    "tides_location_help": ("nejbližší stanice k 'lat,lng' nebo k názvu místa namísto vaší "
                            "polohy"),
    "tides_station_help": "ID nebo název stanice (libovolný poskytovatel)",
    "tides_search_help": "vyhledá stanici a skončí; bez dotazu totéž co --nearby",
    "tides_nearby_help": "vypíše nejbližší slapové stanice a skončí",
    "tides_month_help": ("otevře měsíční zobrazení: řádek s přílivy a odlivy každého dne (v "
                         "přepíná zobrazení)"),
    "tides_year_help": ("otevře roční zobrazení: předpovězená denní rozpětí a naměřené extrémy, "
                        "kde jsou k dispozici; vyžaduje zdroj s celoroční předpovědí"),
    "tides_makeup_help": ("otevře, co hýbe přílivem a odlivem: jejich příčiny v průběhu měsíce, "
                          "roku a dlouhého cyklu Měsíce; vyžaduje zdroj s celoroční předpovědí"),

    "sunshine_no_text_help": "skryje doprovodný text, ponechá místo a hodiny (přepíná t)",
    "sunshine_year_help": ("otevře roční zobrazení: každý den roku jako sloupec denní a noční "
                           "oblohy (v přepíná zobrazení)"),
    "sunshine_dst_help": ("v ročním zobrazení ukáže změny času jako schody, každý den ve vlastním "
                          "posunu od UTC (výchozí: celý rok dnešní posun)"),
    "sunshine_hours_help": ("{choices}\nPočítá den podle hodin některé tradice. Modlitební časy "
                            "podle pojmenované konvence nebo školy, například islamic-mwl, "
                            "vypíše 'linecast hours --help'. Výchozí: vlastní systém vašeho "
                            "jazyka, pokud nějaký má; uloží ho 'linecast hours'"),

    "moon_no_text_help": "skryje text v zobrazení kotouče (přepíná t; kalendář beze změny)",
    "moon_month_help": ("otevře měsíční zobrazení: kalendář fází Měsíce na celý měsíc (v přepíná "
                        "zobrazení)"),
    "moon_calendar_help": ("{choices}\nPřidá tradiční kalendář a jeho svátky, nebo Old Farmer's "
                           "Almanac. Výchozí: vlastní kalendář vašeho jazyka, pokud nějaký má; "
                           "uloží ho 'linecast calendar'"),
    "moon_week_start_help": ("den, kterým začíná týden v měsíčním zobrazení. Výchozí: ten, který "
                             "používají kalendáře vaší země; uloží ho 'linecast week'"),

    "sky_facing_help": ("kam se dívat: světová strana (N, NE, E, …) nebo azimut ve stupních "
                        "(výchozí: na Měsíc, je-li nad obzorem, jinak na jasnou planetu, jinak "
                        "na jih)"),
    "sky_at_help": ("otevře objekt na obloze podle názvu nebo katalogového čísla (Vega, Jupiter, "
                    "Orion, M31), přiblížený tak, aby se vešel"),
    "sky_fov_help": ("kolik stupňů oblohy zabírá šířka obrazovky, 6 až 236 (výchozí 110; za "
                     "běhu přibližují + a -)"),
    "sky_culture_help": ("{choices}\nKreslí souhvězdí a jména hvězd jiné tradice namísto IAU; c "
                         "mezi nimi přepíná za běhu. Výchozí: vlastní obloha vašeho jazyka, "
                         "pokud nějakou má; uloží ji 'linecast culture'"),

    "radar_metric_help": ("metrické jednotky: stupně Celsia, km/h (m/s v jazycích, které je "
                          "používají), kilometry"),
    "radar_imperial_help": "imperiální jednotky: stupně Fahrenheita, mph, míle",
    "radar_zoom_help": "kolik stupňů zeměpisné šířky je vidět shora dolů (výchozí 6)",
    "radar_theme_help": ("{choices}\nBarevná škála, kterou se kreslí déšť a sníh; t ji vybírá za "
                         "běhu. Výchozí: terminal, škála z vlastní palety vašeho terminálu"),
    "radar_layer_help": ("{choices}\nCo mapa ukazuje: déšť a sníh z radaru, nebo hodinovou "
                         "družicovou mozaiku oblačnosti; S mezi nimi přepíná za běhu. Výchozí: "
                         "radar"),
    "radar_layers_help": ("{choices}\nNavíc: teplota jako barevný nádech a vítr jako šipky; 1 a 2 "
                          "je přepínají za běhu. Výchozí: žádná"),
    "radar_source_help": ("librewxr, rainviewer nebo iem (NEXRAD, jen USA): jediný zdroj snímků "
                          "místo zdroje vybraného pro dané místo, pro srovnání, co který ukazuje"),

    "maps_metric_help": "metrické jednotky: kilometry a metry",
    "maps_imperial_help": "imperiální jednotky: míle a stopy",
    "maps_no_text_help": "skryje záhlaví a zápatí (přepíná t; popisky ovládá f)",
    # The default is the value as typed, with its point
    "maps_zoom_help": ("kolik stupňů zeměpisné šířky je vidět shora dolů (výchozí 0.05 v mapě "
                       "ulic, 4 v terénu)"),
    # The choices' names in brackets, where the English names them in its
    # own words
    "maps_view_help": ("mapa ulic (street), terénní reliéf (terrain), nebo now: terénní glóbus s "
                       "denním světlem a oblačností, pomalu se otáčející, se skrytým textem a "
                       "popisky (přepínají t, f, mezerník). Výchozí: street"),
    "maps_to_help": "trasa do místa nebo 'lat,lng' z výchozího bodu",
    "maps_from_help": "trasa z místa nebo 'lat,lng' (výchozí: vaše poloha)",
    "maps_profile_help": "{choices}: způsob dopravy na trase (výchozí car)",

    "completion_description": ("Vypíše skript doplňování pro shell, který pokrývá všechny "
                               "příkazy, přepínače a krátké názvy"),
    "completion_epilog": ("Bash a zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: uložte skript do "
                          "~/.config/nushell/completions a načtěte ho příkazem `use` z config.nu; "
                          "pokrývá krátké názvy, které do té doby vytvořil `linecast link`."),
    "completion_shell_help": "bash, zsh, fish nebo nu (nushell)",
    "completion_unknown_shell": "linecast completion: neznámý shell '{shell}'",
    "completion_shells": "Očekáván jeden z: {shells}",

    "link_description": "Vytvoří (nebo odstraní) krátké příkazy jako odkazy na linecast",
    "link_dir_help": "kam odkazy umístit (výchozí: vedle linecast)",
    "link_remove_help": "odstraní odkazy, které tento příkaz vytvořil",
    "link_in": "v adresáři {directory}:",
    "link_linked": "{name}: odkaz na linecast",
    "link_copied": "{name}: kopie linecast",
    "link_kept": "už propojeno: {names}",
    "link_refused": ("{name}: zde je nainstalováno něco jiného, ponecháno beze změny (místo toho "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "Adresář {directory} není v PATH.",
    "link_removed": "odstraněno: {names}",
    "link_none_removed": "není co odstranit",
    "link_not_ours": "{name}: není odkaz na linecast, ponecháno beze změny",
    "link_no_binary": ("linecast link potřebuje nainstalovaný program linecast; spusťte ho jako "
                       "`linecast link`, ne přes python -m."),
    "link_not_a_directory": "{directory} není adresář.",
    "link_cannot_write": ("Do adresáře {directory} nelze zapisovat: {reason}. --dir umístí odkazy "
                          "do vlastního adresáře ve vaší PATH, například ~/.local/bin."),

    "unknown_command": "linecast: neznámý příkaz '{command}'",
    "did_you_mean": "Mysleli jste '{command}'?",
    "run_help": "Nápovědu vypíše 'linecast --help'.",
    "place_not_found": "Nenalezena žádná místa odpovídající „{query}“.",
    "place_off_planet": ("„{query}“ neleží na Zemi: zeměpisná šířka je od -90 do 90 a délka od "
                         "-180 do 180."),
    "search_failed": "Hledání selhalo: {error}",
    "location_unknown": "Polohu se nepodařilo zjistit.",
    "weather_unavailable": "Data o počasí se nepodařilo získat.",
    "search_usage_flag": "Použití: {prog} --location LAT,LNG",
    "search_usage_or": "   nebo: linecast location set LAT,LNG",
    "search_usage": "Použití: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: neplatný profil '{profile}' — zvolte {choices}",
    "maps_geocoder_unreachable": "maps: pro {flag} se nepodařilo spojit s geokodérem",
    "radar_unknown_theme": "Neznámý motiv radaru „{theme}“. Motivy: {themes}.",
    "radar_unknown_layers": "Neznámá vrstva radaru v „{layers}“. Vrstvy: temp, wind.",
    "radar_unknown_layer": "Neznámá vrstva radaru. Vrstvy: radar, satellite.",
    "radar_unknown_source": "Neznámý zdroj radaru. Zdroje: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "není to směr: {text}",
    "sky_not_found": "na obloze není nic jménem {name}",
    # {near} quoted, as did_you_mean has it, so it need not take the
    # accusative
    "sky_not_found_near": "na obloze není nic jménem {name}; nemysleli jste '{near}'?",
    "tides_no_station_matching": ("Žádné stanice neodpovídají „{query}“. Nejbližší stanice vypíše "
                                  "`linecast tides --nearby`."),
    "tides_location_unknown": "Polohu pro hledání slapové stanice se nepodařilo zjistit.",
    "tides_no_station": ("Do 100 námořních mil není žádná slapová stanice a globální slapový "
                         "model tu nemá pokrytí (vnitrozemí?)."),
    "tides_no_station_try": ("Zkuste `linecast tides --nearby` pro výpis nejbližších stanic, nebo "
                             "`linecast tides --station <ID nebo název>`."),
    "tides_tidecheck_hint": ("Pro více stanic nastavte LINECAST_TIDECHECK_KEY (zdarma na "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} není pro stanici {station} k dispozici: tento zdroj nemá "
                               "celoroční předpovědi; zkuste --month"),
    "tides_nearest": "Nejbližší slapové stanice:",
    "tides_more_stations": "... a {n} dalších",
    "tides_more_stations_one": "... a {n} další",
    "tides_more_stations_few": "... a {n} další",
    "tides_station_hint": "Jednu z nich zobrazí `linecast tides --station <ID nebo název>`.",
    "tidecheck_used": "TideCheck: dnes (UTC) využito {used} z {limit} bezplatných požadavků",
    "tidecheck_spent": ("TideCheck: dnes (UTC) využito všech {limit} bezplatných požadavků; do "
                        "obnovení jen výsledky z mezipaměti"),
    # The count after a colon, so the participle need not agree with it
    "tidecheck_sent": "TideCheck: požadavky odeslané dnes (UTC): {used}",

    "doctor_description": ("Ukáže, kde linecast uchovává soubory, co vidí z terminálu a kteří "
                           "poskytovatelé odpovídají"),
    "doctor_offline_help": "vynechá dotazy na poskytovatele",
    "doctor_json_help": "stejná zpráva jako jeden objekt JSON, pro hlášení chyb",

    "setting_fixed": "uloženo",
    "setting_overridden": "{source} přepisuje uložené nastavení ({saved}).",
    "setting_run_to_fix": "Pro pevné nastavení spusťte {commands}.",
    "setting_run_to_fix_one": "Pro pevné nastavení jedné z možností spusťte {commands}.",
    "setting_run_auto_default": "Spusťte '{command}' pro návrat k výchozímu nastavení.",
    "setting_run_auto_again": "Spusťte '{command}', aby se nastavení znovu řídilo jazykem.",
    "setting_run_auto_instead": "Spusťte '{command}', aby se nastavení místo toho řídilo jazykem.",
    "setting_help_show": "zobrazí aktuální nastavení {name} (výchozí)",
    "setting_help_auto_language": "smaže uložené nastavení a řídí se jazykem",
    "config_unsaved": "Nastavení se nepodařilo uložit do {path}: {reason}",
    "config_unreadable": "nelze ho přečíst ({error}); opravte ho nebo odstraňte a zkuste to znovu",
    "config_not_object": "neobsahuje objekt JSON; opravte ho nebo odstraňte a zkuste to znovu",

    "location_description": "Zobrazí nebo nastaví pevné místo, které má přednost před geolokací podle IP",
    "location_help_set": "uloží pevné místo",
    "location_help_place": "název místa nebo 'lat,lng'",
    "location_help_auto": "smaže pevné místo a použije geolokaci podle IP",
    "location_help_search": "vypíše místa odpovídající dotazu",
    "location_help_query": "část názvu místa",
    "location_auto_tag": "auto (geolokace podle IP)",
    "location_run_auto": "Spusťte 'linecast location auto' pro návrat ke geolokaci podle IP.",
    "location_set": "Místo nastaveno: {label} ({latlng})",
    "location_auto": "Místo nastaveno na auto (geolokace podle IP)",

    "language_description": "Zobrazí nebo nastaví jazyk, kterým linecast mluví",
    "language_help_action": ("zobrazí aktuální jazyk (výchozí), uloží kód jazyka, nebo auto, aby "
                             "se jazyk řídil terminálem"),
    "language_epilog": ("Jazyky: {codes}; regionální varianty {variants}. Funguje i název locale "
                        "(zh-TW je zh-Hant, pt_BR je pt) a jiný dvoupísmenný kód se zachová pro "
                        "poskytovatele, kteří v něm publikují (například indické výstrahy), "
                        "zatímco zbytek zůstane anglicky."),
    "language_invalid": "'{value}' není kód jazyka; vyberte z {codes}",
    "language_unspoken": ("linecast tímto jazykem nemluví, takže anglicky, kromě toho, co v něm "
                          "má poskytovatel"),
    "language_default": "výchozí",
    "language_pick": "Spusťte 'linecast language <code>' a vyberte jeden z jazyků:",
    "language_variants": "nebo regionální varianta:",
    "language_run_auto": "Spusťte 'linecast language auto', aby se jazyk řídil terminálem.",
    "language_set": "Jazyk nastaven: {code} ({name})",
    "language_auto_locale": "Jazyk nastaven na auto ({code} {name}, z {source})",
    "language_auto_english": "Jazyk nastaven na auto (angličtina)",

    "units_description": "Zobrazí nebo nastaví upřednostňované jednotky",
    "units_help_metric": "stupně Celsia, km/h (v některých jazycích m/s), mm a metry všude",
    "units_help_imperial": "stupně Fahrenheita, mph, palce a stopy všude",
    "units_help_auto": "smaže uložené jednotky a použije jednotky vaší země",
    "units_auto_unknown": "auto: země neznámá, proto metrické",
    "units_set_metric": "Jednotky nastaveny na metrické (stupně Celsia, km/h nebo m/s, mm, metry)",
    "units_set_imperial": "Jednotky nastaveny na imperiální (stupně Fahrenheita, mph, palce, stopy)",
    "units_auto": "Jednotky nastaveny na auto (metrické; v USA imperiální)",

    "wind_description": "Zobrazí nebo nastaví jednotku rychlosti větru v počasí a na radaru",
    "wind_help_kmh": "kilometry za hodinu bez ohledu na ostatní jednotky",
    "wind_help_ms": "metry za sekundu bez ohledu na ostatní jednotky",
    "wind_help_mph": "míle za hodinu bez ohledu na ostatní jednotky",
    "wind_help_kn": "uzly bez ohledu na ostatní jednotky",
    "wind_help_auto": "smaže uloženou jednotku větru a řídí se jednotkami a jazykem",
    # {units} is the choice as typed, metric or imperial
    "wind_auto_tag": "auto: jednotky {units}, {code}",
    "wind_set": "Rychlost větru nastavena na {unit}",
    "wind_auto": "Rychlost větru nastavena na auto (řídí se jednotkami a jazykem)",

    "clock_description": "Zobrazí nebo nastaví upřednostňovaný formát času (12hodinový nebo 24hodinový)",
    "clock_help_12": "12hodinový formát všude",
    "clock_help_24": "24hodinový formát všude",
    "clock_help_auto": "smaže uložený formát a použije formát vaší země",
    "clock_value": "{n}hodinový",
    "clock_auto_unknown": "auto: země neznámá, proto 24hodinový",
    "clock_set": "Formát času nastaven na {n}hodinový",
    "clock_auto": "Formát času nastaven na auto (řídí se zemí)",

    "week_description": "Zobrazí nebo nastaví den, kterým začíná týden v kalendáři Měsíce",
    "week_help_monday": "týden všude začíná pondělím",
    "week_help_sunday": "týden všude začíná nedělí",
    "week_help_saturday": "týden všude začíná sobotou",
    "week_help_auto": "smaže uložený začátek týdne a použije zvyk vaší země",
    "week_auto_unknown": "auto: země neznámá, proto monday",
    "week_set": "Začátek týdne nastaven na {week}",
    "week_auto": "Začátek týdne nastaven na auto (řídí se zemí)",

    "dewpoint_description": "Zobrazí nebo nastaví čáru rosného bodu v hodinovém grafu",
    "dewpoint_help_off": "bez čáry rosného bodu v hodinovém grafu",
    "dewpoint_help_on": "rosný bod jako tlumená čára za hodinovou křivkou teploty",
    "dewpoint_help_auto": "smaže uložené nastavení (výchozí je off)",
    "dewpoint_set": "Čára rosného bodu nastavena na {value}",
    "dewpoint_auto": "Čára rosného bodu nastavena na auto (výchozí je off)",

    "dates_description": "Zobrazí nebo nastaví kalendář, ve kterém se píší data",
    "dates_help_gregorian": "gregoriánská data ve všech jazycích",
    "dates_help_solar_hijri": ("data solárního kalendáře hidžry, občanského kalendáře Íránu, ve "
                               "všech jazycích"),
    "dates_auto_tag": "auto: solar-hijri s --lang fa, jinak gregorian",
    "dates_set": "Data nastavena na kalendář {choice} ve všech jazycích",
    "dates_auto": "Data nastavena na auto (solar-hijri s --lang fa, jinak gregorian)",

    "digits_description": "Zobrazí nebo nastaví číslice, kterými se píší čísla",
    "digits_help_latin": "0-9 ve všech jazycích",
    "digits_help_native": ("vlastní číslice jazyka (v perštině ۰-۹); jazyků bez vlastních číslic "
                           "se netýká"),
    "digits_auto_tag": "auto: vlastní číslice jazyka, pokud je má, jinak 0-9",
    "digits_set_latin": "Číslice nastaveny na 0-9 ve všech jazycích",
    "digits_set_native": "Číslice nastaveny na vlastní číslice každého jazyka, pokud je má",
    "digits_auto": "Číslice nastaveny na auto (vlastní číslice jazyka, pokud je má, jinak 0-9)",

    "icons_description": "Zobrazí nebo nastaví upřednostňovanou sadu ikon",
    "icons_help_nerd": "glyfy Nerd Font všude (písmo musí být Nerd Font)",
    "icons_help_emoji": "standardní emoji všude",
    "icons_help_plain": "prostý Unicode všude",
    "icons_help_auto": "smaže uložené ikony a zjistí je podle terminálu",
    "icons_detected": "Zjištěno podle terminálu; přesměrovaný výstup je vždy plain.",
    "icons_set_nerd": "Ikony nastaveny na nerd (glyfy Nerd Font)",
    "icons_set_emoji": "Ikony nastaveny na emoji (standardní emoji)",
    "icons_set_plain": "Ikony nastaveny na plain (prostý Unicode)",
    "icons_auto": "Ikony nastaveny na auto (zjištěno podle terminálu)",

    "calendar_description": "Zobrazí nebo nastaví tradiční kalendář zobrazený u Měsíce",
    "calendar_help_chinese": "农历 — měsíce od novů v UTC+8",
    "calendar_help_japanese": "旧暦 — stejná pravidla v UTC+9",
    "calendar_help_korean": "음력 — stejná pravidla v UTC+9",
    "calendar_help_vietnamese": "âm lịch — stejná pravidla v UTC+7",
    "calendar_help_thai": "จันทรคติไทย — výpočet Suriyayart, s วันพระ a svátky",
    "calendar_help_hawaiian": ("Kaulana Mahina — noci počítané od prvního viditelného srpku nad "
                               "Hawaiʻi"),
    "calendar_help_samoan": ("American Samoa — noci počítané od prvního viditelného srpku nad "
                             "Pago Pago"),
    "calendar_help_chamorro": "Guam — noci počítané od prvního viditelného srpku nad Hagåtña",
    "calendar_help_refaluwasch": "CNMI — tytéž noci, jména v CHamoru a Refaluwasch spolu",
    "calendar_help_islamic": ("Umm al-Qura — datum hidžry podle občanského pravidla Saúdské "
                              "Arábie, s ramadánem, oběma svátky íd a dalšími svátky"),
    # Its own name, as the other calendars' lines open with theirs
    "calendar_help_hebrew": ("Židovský kalendář — datum podle pevně stanoveného kalendáře, s Roš "
                             "ha-šana, Pesachem a dalšími svátky"),
    "calendar_help_icelandic": ("Misseristal — týdny léta a zimy starého islandského kalendáře, "
                                "jeho měsíce od Harpa po Einmánuður a jeho pojmenované dny a luny"),
    "calendar_help_almanac": "Old Farmer's Almanac — zahradničení podle Měsíce a solunární období",
    "calendar_help_none": "žádné řádky kalendáře, bez ohledu na jazyk",
    "calendar_help_auto": "smaže uložený kalendář a řídí se jazykem",
    "calendar_natural": ("chinese s --lang zh, japanese s ja, korean s ko, vietnamese s vi, thai s "
                         "th, islamic s fa, ar nebo ur, hebrew s he, icelandic s is; jinak none"),
    "calendar_set_none": "Kalendář vypnut; panel Měsíce ponechá jen řádky fáze",
    "calendar_set_lunisolar": ("Kalendář nastaven na {choice}: panel Měsíce ukazuje lunární datum, "
                               "solární období a nejbližší svátek ve všech jazycích"),
    "calendar_set_hawaiian": ("Kalendář nastaven na {choice}: panel Měsíce pojmenuje každou noc — "
                              "pō mahina, její anahulu a její radu — ve všech jazycích"),
    "calendar_set_samoan": ("Kalendář nastaven na {choice}: panel Měsíce pojmenuje každou noc "
                            "podle lunárního kalendáře Americké Samoy — od Masina Fou po Masina "
                            "Maunā — ve všech jazycích"),
    "calendar_set_chamorro": ("Kalendář nastaven na {choice}: panel Měsíce pojmenuje každou noc "
                              "podle lunárního kalendáře Guamu — od Sinahen Håcha po Sinahi — ve "
                              "všech jazycích"),
    "calendar_set_refaluwasch": ("Kalendář nastaven na {choice}: panel Měsíce pojmenuje každou noc "
                                 "podle lunárního kalendáře CNMI, jménem v CHamoru se jménem v "
                                 "Refaluwasch vedle, ve všech jazycích"),
    "calendar_set_islamic": ("Kalendář nastaven na {choice}: panel Měsíce ukazuje datum hidžry "
                             "podle kalendáře Umm al-Qura, nadcházející měsíc a nejbližší svátek "
                             "ve všech jazycích"),
    "calendar_set_hebrew": ("Kalendář nastaven na {choice}: panel Měsíce ukazuje židovské datum, "
                            "nadcházející měsíc a nejbližší svátek ve všech jazycích"),
    "calendar_set_icelandic": ("Kalendář nastaven na {choice}: panel Měsíce ukazuje týden léta "
                               "nebo zimy, měsíc a pojmenované dny a luny starého islandského "
                               "kalendáře ve všech jazycích"),
    "calendar_set_thai": ("Kalendář nastaven na {choice}: panel Měsíce ukazuje lunární datum, "
                          "nadcházející วันพระ a nejbližší svátek ve všech jazycích"),
    "calendar_set_almanac": ("Kalendář nastaven na {choice}: panel Měsíce ukazuje zahradnické "
                             "pravidlo Old Farmer's Almanac a solunární období dne ve všech "
                             "jazycích"),
    "calendar_auto": ("Kalendář nastaven na auto (chinese s --lang zh, japanese s ja, korean s ko, "
                      "vietnamese s vi, thai s th, islamic s fa, ar nebo ur, hebrew s he, icelandic "
                      "s is; jinak none)"),

    # The prayers keep the names the sunshine view shows (Fajr, Asr,
    # Isha), and the schools theirs (Hanafi, Shafi'i)
    "hours_description": "Zobrazí nebo nastaví systém hodin, podle kterého sunshine počítá den",
    "hours_help_halachic": ("zmanim podle Gr\"a: od východu do západu slunce dvanáct hodin, se "
                            "značkami dne"),
    "hours_help_halachic_mga": ("zmanim podle Magen Avraham: od alot do tzeit, sedmdesát dva "
                                "minut na každé straně"),
    "hours_help_roman": "dvanáct horae ve dne, čtyři vigiliae v noci",
    "hours_help_japanese": "不定時法 — šest koku dne a šest noci, podle zvonů období Edo",
    "hours_help_islamic": ("modlitební časy, od Fajr po Isha, podle konvence země, a půst v "
                           "ramadánu"),
    "hours_help_islamic_hanafi": "totéž s Asr podle školy Hanafi",
    "hours_help_islamic_shafii": "totéž s Asr podle školy Shafi'i",
    "hours_help_method": "konvence {name}",
    "hours_help_swahili": ("svahilský čas: saa 1 asubuhi v sedm ráno, saa 1 usiku v sedm "
                           "večer"),
    "hours_help_none": "žádné hodiny, bez ohledu na jazyk",
    "hours_help_auto": "smaže uložené hodiny a řídí se jazykem",
    "hours_natural": "swahili s --lang sw, jinak none",
    "hours_run_to_choose": "Pro počítání dne v jednom z nich spusťte {commands}.",
    "hours_run_auto": "Spusťte '{command}' pro smazání nastavení.",
    "hours_set_none": "Hodiny vypnuty; sunshine ponechá občanský čas",
    "hours_set_halachic": ("Hodiny nastaveny na {choice}: sunshine počítá den podle zmanim Gr\"a: "
                           "dvanáct hodin od východu do západu slunce a značky dne od alot po "
                           "tzeit"),
    "hours_set_halachic_mga": ("Hodiny nastaveny na {choice}: sunshine počítá den podle zmanim "
                               "Magen Avraham: dvanáct hodin od alot po tzeit, dvaasedmdesát minut "
                               "před východem a po západu slunce"),
    "hours_set_roman": ("Hodiny nastaveny na {choice}: sunshine počítá den podle dvanácti horae "
                        "dne a čtyř vigiliae noci"),
    "hours_set_japanese": ("Hodiny nastaveny na {choice}: sunshine počítá den podle šesti koku dne "
                           "a noci, od 明六つ po 暮六つ, jak je odbíjely zvony období Edo"),
    "hours_set_islamic": ("Hodiny nastaveny na {choice}: sunshine dělí den modlitebními časy, od "
                          "Fajr po Isha, podle konvence země, a ukazuje půst v ramadánu"),
    "hours_set_swahili": ("Hodiny nastaveny na {choice}: sunshine počítá den podle svahilského "
                          "času: dvanáct hodin od šesti ráno a dvanáct od šesti večer, saa 1 "
                          "asubuhi v sedm"),
    "hours_set_islamic_hanafi": ("Hodiny nastaveny na {choice}: sunshine dělí den modlitebními "
                                 "časy s pozdějším Asr školy Hanafi"),
    "hours_set_islamic_shafii": ("Hodiny nastaveny na {choice}: sunshine dělí den modlitebními "
                                 "časy s Asr školy Shafi'i, bez ohledu na zemi"),
    "hours_set_method": ("Hodiny nastaveny na {choice}: sunshine dělí den modlitebními časy podle "
                         "konvence {name}, bez ohledu na zemi"),
    "hours_auto": "Hodiny nastaveny na auto (swahili s --lang sw, jinak none)",

    "culture_description": ("Zobrazí nebo nastaví nebeskou tradici, kterou kreslí příkaz sky: čí "
                            "souhvězdí a jména hvězd používá"),
    "culture_help_none": "obloha IAU bez ohledu na jazyk",
    "culture_help_auto": "smaže uloženou tradici a řídí se jazykem",
    "culture_natural": "chinese s --lang zh; jinak obloha IAU",
    "culture_run_to_fix": ("Pro pevné nastavení jedné z nich spusťte 'linecast culture NAME'; "
                           "seznam vypíše 'linecast culture --help'."),
    "culture_set_none": "Tradice vypnuta; obloha ponechá souhvězdí a jména IAU",
    # {title} is SKY_CULTURES's adjective, which agrees with "tradice";
    # it stands in brackets so nothing else need agree with it
    "culture_set": ("Tradice nastavena na {choice} ({title}): obloha kreslí její souhvězdí a jména "
                    "hvězd ve všech jazycích"),
    "culture_auto": "Tradice nastavena na auto (chinese s --lang zh; jinak obloha IAU)",
}


DOCTOR = {
    "paths": "cesty",
    "terminal": "terminál",
    "preferences": "předvolby",
    "environment": "prostředí",
    "providers": "poskytovatelé",
    "version": "verze",
    "platform": "platforma",
    "install": "instalace",
    "settings": "nastavení",
    "cache": "mezipaměť",
    "map_tiles": "dlaždice map",
    "color": "barvy",
    "size": "velikost",
    "icons": "ikony",
    "glyph_check": "test glyfů",
    "glyph_width": "šířka glyfů",
    "theme": "motiv",
    "right_to_left": "zprava doleva",
    "script_check": "test písma",
    "units": "jednotky",
    "wind": "vítr",
    "clock": "čas",
    "dewpoint": "rosný bod",
    "week": "týden",
    "dates": "data",
    "digits": "číslice",
    "location": "místo",
    "language": "jazyk",
    "calendar": "kalendář",
    "culture": "tradice",
    "hours": "hodiny",
    "install_temporary": "dočasná (get.sh); `pip install linecast` ji zachová",
    "settings_exists": "existuje; {keys}",
    "settings_ignored": "{name} (ignorováno)",
    "settings_no_keys": "žádné klíče",
    "not_created": "zatím nevytvořeno",
    "cache_exists": "existuje; {count} souborů, {size}",
    "cache_exists_one": "existuje; {count} soubor, {size}",
    "cache_exists_few": "existuje; {count} soubory, {size}",
    "more_than": "více než {count}",
    "cache_writable": "zapisovatelná",
    "cache_not_writable": "NEZAPISOVATELNÁ ({reason})",
    "map_tiles_size": "z toho {size} (limit {cap}, čistí se při spuštění maps)",
    "cache_legacy": "starší umístění; po jeho odstranění převezme roli ~/Library/Caches/linecast",
    "size_unknown": "neznámá (není terminál)",
    "unset": "nenastaveno",
    "set": "nastaveno",
    "not_tty": "stdout není tty",
    "theme_classic": "pevná paleta (--classic-colors)",
    "theme_probed": "paleta terminálu (zjištěna dotazem)",
    "theme_not_tty": "pevná paleta (bez dotazu: stdout není tty)",
    "theme_no_answer": "pevná paleta (terminál na dotaz neodpověděl)",
    "theme_tmux": "uvnitř {name}; předávání palety terminálu vyžaduje tmux 3.6 nebo novější",
    "icons_nerd": "nerd font (tento terminál glyfy obsahuje)",
    "icons_emoji": ("emoji (interaktivní terminál; je-li vaše písmo Nerd Font, spusťte 'linecast "
                    "icons nerd')"),
    "icons_plain_not_tty": "plain (stdout není tty)",
    "icons_plain_console": ("plain (o této konzoli není známo, že kreslí emoji; sadu vybere "
                            "'linecast icons')"),
    "glyphs_measured": "vlastní odpovědi tohoto terminálu",
    "glyphs_assumed": "odhad; terminál na dotaz neodpověděl",
    "bidi_off": "neřazeno (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminál (LINECAST_BIDI=terminal) řadí každý úsek a spojuje písmena tam, "
                          "kam je linecast rozmístí"),
    "bidi_terminal_known": ("{terminal} řadí každý úsek a spojuje písmena tam, kam je linecast "
                            "rozmístí"),
    "bidi_misplaces": ("{terminal} kreslí to, co následuje za textem zprava doleva, příliš vpravo, "
                       "a to linecast nedokáže opravit: pro perštinu, arabštinu nebo hebrejštinu "
                       "použijte jiný terminál"),
    "bidi_reads_backwards": ("čte-li se perština, arabština nebo hebrejština pozpátku, má terminál "
                             "vlastní obousměrné vykreslování vypnuté: nastavte "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast řadí a spojuje písmena a žádá terminál, aby je nakreslil tak, jak "
                      "jsou odeslána"),
    "bidi_tmux": ("uvnitř tmux se žádost dostane k vnějšímu terminálu jen s 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "příliv a odliv {units} ({source})",
    "location_auto": "auto (geolokace podle IP)",
    "nothing_set": "nic nenastaveno",
    "providers_skipped": "vynecháno (--offline)",
}
