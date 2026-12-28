"""Polish.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Polski"


SETTINGS = {
    "decimal": ",",
    "plural": "polish",
}


DAY_NAMES = ["pon.", "wt.", "śr.", "czw.", "pt.", "sob.", "niedz."]


FULL_DAY_NAMES = ["poniedziałek", "wtorek", "środa", "czwartek", "piątek", "sobota", "niedziela"]


MONTHS = ["sty", "lut", "mar", "kwi", "maj", "cze",
          "lip", "sie", "wrz", "paź", "lis", "gru"]
FULL_MONTHS = ["styczeń", "luty", "marzec", "kwiecień", "maj", "czerwiec",
               "lipiec", "sierpień", "wrzesień", "październik", "listopad", "grudzień"]


# As Polish Wikipedia's "Kalendarz irański" writes them, in its Polish
# transcription (Farwardin, Ordibeheszt, Szahriwar), with its scholarly
# Chordād, Mordād and Ābān, its Āsar and its Déi brought to the same
# spelling; lower-cased, as Polish writes every month's name
SOLAR_HIJRI_MONTHS = {
    "farvardin": "farwardin",
    "ordibehesht": "ordibeheszt",
    "khordad": "chordad",
    "tir": "tir",
    "mordad": "mordad",
    "shahrivar": "szahriwar",
    "mehr": "mehr",
    "aban": "aban",
    "azar": "azar",
    "dey": "dej",
    "bahman": "bahman",
    "esfand": "esfand",
}


MOON_PHASES = ["Nów", "Sierp rosnący", "Pierwsza kwadra", "Garb rosnący",
               "Pełnia", "Garb malejący", "Ostatnia kwadra", "Sierp malejący"]


HELP = {
    "settings": "ustawienia",
    "save_settings": "Zapisz zmiany",
    "unsaved": "niezapisane",
    "saved": "zapisane",
    "settings_saved": "Zapisano jako domyślne.",
    "hint_colors": "kolory",
    "hint_mode": "tryb",
    "hint_view": "zmień widok",
    "weather_views": "prognoza / miesiąc / rok",
    "month_colors": "temperatura / odchylenie od średniej",
    "history_refresh": "odśwież historię godzinową",
    "hint_help": "pomoc",
    "key_wheel": "kółko",
    "key_space": "spacja",
    "key_hover": "wskaż",
    "key_click": "klik",
    "key_drag": "przeciągnij",
    "key_enter": "enter",
    "forecast": "przeglądaj prognozę",
    "now": "wróć do teraz",
    "alert": "czytaj ostrzeżenie",
    "radar_hover": "czytaj ostrzeżenia, temperaturę i wiatr",
    "browser": "otwórz ostrzeżenie w przeglądarce",
    "refresh": "odśwież prognozę",
    "time30": "przesuń czas o 30 minut",
    "time15": "przesuń czas o 15 minut",
    "year": "widok dnia / roku",
    "bar_colors": "kolory słupków",
    "sun_times": "wschód i zachód słońca",
    "turn_moon": "obróć Księżyc",
    "hide_text": "ukryj / pokaż tekst",
    "calendar": "tarcza / kalendarz",
    "months": "zmień miesiąc",
    "years": "zmień rok",
    "days": "zmień dzień",
    "ends": "początek / koniec",
    "tide_views": "widok dnia / miesiąca / roku / składowych",
    "tide_views_no_year": "widok dnia / miesiąca",
    "tide_times": "woda o tej godzinie",
    "moon_times": "faza oraz wschód / zachód",
    "day": "otwórz tarczę w tym dniu",
    "look": "rozejrzyj się",
    "target": "do obiektu; ponownie do wschodu",
    "figures": "figury / nazwy gwiazdozbiorów",
    "cultures": "tradycje nieba",
    "calendars": "tradycyjne kalendarze",
    "play_time": "czas: godzina / dzień / tydzień na sekundę",
    "compass": "kierunek N, NE, E, SE, S, SW, W, NW",
    "zenith": "spójrz w zenit",
    "moon": "spójrz na Księżyc, gdy jest nad horyzontem",
    "frames": "przewijaj klatki i wstrzymaj",
    "play": "odtwarzaj / pauza (powrót do teraz)",
    "temperature": "warstwa temperatury",
    "wind": "warstwa wiatru",
    "alerts": "warstwa ostrzeżeń",
    "theme": "wybierz motyw",
    "satellite": "radar / satelita",
    "help_title": "klawisze",
    "help_close": "esc zamknij",
    "help_pan": "przesuń",
    "help_hover": "zidentyfikuj",
    "help_zoom": "powiększenie",
    "help_search": "szukaj",
    "help_keys": "ta lista",
    "help_quit": "wyjście",
}


WEATHER = {
    "month_temperature": "Temperatura godzinowa",
    "month_departure": "Odchylenie od średniej godzinowej z lat {span}",
    "month_from_average": "{value} od średniej",
    "month_at_average": "średnia",
    "month_estimate": "Najnowsze oszacowanie modelu",
    "month_repeat": "Powtórzona godzina: średnia obu odczytów",
    "month_small": "Ten widok wymaga co najmniej {cols} kolumn i {rows} wierszy.",
    "month_loading": "Wczytywanie historii godzinowej…",
    "month_unavailable": "Historia godzinowa jest niedostępna.",
    "month_partial": "Część historii godzinowej jest niedostępna.",
    "month_average": "Średnia: ta sama godzina, daty w obrębie siedmiu dni, dziesięć lat.",
    "month_rows": "Dwa dni na wiersz w niskich terminalach; najedź, aby odczytać oba.",
    "month_missing": "Brakujące godziny pozostają puste; powtórzone są uśredniane.",
    "month_extremes": "Prawa kolumna: najniższy i najwyższy odczyt godzinowy w każdym wierszu.",
    "today": "dziś",
    "today_short": "dziś",
    "forecast_stale": "Ta prognoza jest nieaktualna ({day}); nie udało się pobrać nowszej.",
    "forecast_stale_at": "Ta prognoza jest nieaktualna ({day}); nie udało się pobrać nowszej o {time}.",
    "forecast_fetching": "Pobieranie nowszej prognozy…",
    "loading": "Wczytywanie",
    "alerts_unavailable": "Nie udało się sprawdzić ostrzeżeń.",
    "alerts_stale": "Ostatnia aktualizacja ostrzeżeń: {when}; nie udało się pobrać nowszych.",
    "retry_run": "Uruchom ponownie, aby spróbować jeszcze raz.",
    "retry_key": "Naciśnij r, aby spróbować ponownie.",
    "credit_forecast": "Dane pogodowe: {source}",
    "credit_alerts": "Ostrzeżenia: {source}",
    "credit_current": "Aktualna pogoda: {source}",
    "credit_observed": "Obserwacja o {time}: {place}, {distance} stąd",
    "precip_inch": "″",
    "metric_unit_sep": "\u00a0",
    "feels": "odcz.",
    "wind": "Wiatr",
    "gusts": "porywy",
    "humidity": "Wilgotność",
    "chance": "{p} szans",
    "chance_of": "{p} prawdopodobieństwo {what}",
    "cloud": "Chmury {p}",
    "heaviest_around": "najsilniej około {time}",
    "amount_between": "{amount} między {a} a {b}",
    "amount_all_day": "{amount} przez cały dzień",
    "dew_pt": "Pkt rosy",
    "uv": "UV",
    "aqi": "AQI",
    "until": "do {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "Wysoka wilgotność podnosi temperaturę odczuwalną",
    "feels_sun": "Słońce podnosi temperaturę odczuwalną",
    "feels_wind": "Wiatr obniża temperaturę odczuwalną",
    "feels_dry": "Suche powietrze obniża temperaturę odczuwalną",
    # Comparative line
    "same_temp": "mniej więcej taka sama jak {ref_day}",
    "bit_warmer": "trochę wyższa niż {ref_day}",
    "bit_cooler": "trochę niższa niż {ref_day}",
    "warmer": "wyższa niż {ref_day}",
    "cooler": "niższa niż {ref_day}",
    "much_warmer": "znacznie wyższa niż {ref_day}",
    "much_cooler": "znacznie niższa niż {ref_day}",
    "today_subj": "Dzisiejsza temperatura maksymalna",
    "tomorrow_subj": "Jutrzejsza temperatura maksymalna",
    "yesterday": "wczorajsza",
    "today_ref": "dzisiejsza",
    "will_be": "{subject} będzie {comparison}",
    # Precipitation line
    "ending": "{desc} ustanie {time}",
    "continuing": "{desc} potrwa przez cały dzień",
    "ending_becoming": "{desc} {peak_time} przejdzie w {peak_art}, a {time} przestanie padać",
    "continuing_becoming": "{desc} {peak_time} przejdzie w {peak_art}, opady potrwają przez cały dzień",
    "starting": "{time} prawdopodobnie pojawi się {desc}",
    "starting_becoming": "{time} prawdopodobnie pojawi się {desc}, a {peak_time} {peak}",
    # Over a span of hours, or in a part of the day, the noun alone:
    # rain that "pojawi się od 17:00 do 20:00" would only begin then
    "starting_span": "{time} prawdopodobnie {desc}",
    "starting_span_becoming": "{time} prawdopodobnie {desc}, a {peak_time} {peak}",
    "starting_span_heavier": "{time} prawdopodobnie {desc}, a {peak_time} się nasili",
    "starting_span_heavier_pl": "{time} prawdopodobnie {desc}, a {peak_time} się nasilą",
    "shortly": "w ciągu godziny",
    "in_about_an_hour": "za około godzinę",
    "in_a_couple_hours": "za kilka godzin",
    "around": "około {time}",
    "around_noon": "około południa",
    # "Około", "od" and "do" all take the genitive, so one form of noon
    # and midnight serves every slot: "od południa do 14:00"
    "around_tomorrow": "jutro około {time}",
    "span_hours": "od {start} do {end}",
    "span_hours_tomorrow": "jutro od {start} do {end}",
    "noon": "południa",
    "midnight": "północy",
    "same_time": "wtedy też",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "do tego czasu",
    "overnight": "w nocy",
    "early_tomorrow_morning": "jutro wcześnie rano",
    "tomorrow_morning": "jutro rano",
    "tomorrow_afternoon": "jutro po południu",
    "tomorrow_evening": "jutro wieczorem",
    "on_day": "w {day}",
    # Past precip
    "past_precip": "W ciągu ostatnich 24\u00a0godzin spadło {amt} {ptype}",
    "snow": "śniegu",
    "rain": "deszczu",
    "mixed_precip": "opadów mieszanych",
    # Daily precip types
    "Snow": "Śnieg",
    "Rain": "Deszcz",
    "Mix": "Miesz.",
    "alert_unnamed": "Bez nazwy",
    # Alert modal hints
    "q_to_close": "q aby zamknąć",
    "o_to_open": "o aby otworzyć w przeglądarce",
    "scroll": "przewiń",
    "space_to_now": "spacja, aby wrócić",
    # Historical comparison
    "hist_near_avg": "blisko średniej",
    "hist_above_avg": "{diff} powyżej średniej",
    "hist_below_avg": "{diff} poniżej średniej",
    "avg": "średnia",
    "of_water": "{amt} wody",
    "degrees": "{n}\u00a0stopni",
    "warmer_by": "o {diff} wyższa niż {ref_day}",
    "cooler_by": "o {diff} niższa niż {ref_day}",
    "starting_chance": "{time} może pojawić się {desc}",
    "starting_chance_becoming": "{time} może pojawić się {desc}, a {peak_time} {peak}",
    "starting_sure": "{time} pojawi się {desc}",
    "starting_sure_becoming": "{time} pojawi się {desc}, a {peak_time} {peak}",
    "continuing_night": "{desc} potrwa przez całą noc",
    "continuing_night_becoming": "{desc} {peak_time} przejdzie w {peak_art}, opady potrwają przez całą noc",
    "more_later": "{time} znów {desc}",
    # The end without a subject, as in "ending_becoming": the sentence
    # may have turned from one noun to another by then
    "starting_sure_span": "{time} {desc}",
    "starting_ending": "{sentence}, przestanie padać {time}",
    "snow_about": "około {amt}",
    "snow_about_inch": "około cala",
    "snow_under_inch": "mniej niż cal",
    "snow_by": "{time} spadnie {amount} śniegu",
    "snow_first": "najpierw spadnie {amount} śniegu",
    "snow_more_ending": "{sentence}, spadnie jeszcze {amount}",
    "snow_more_by": "{sentence}, {time} spadnie jeszcze {amount}",
    "snow_in_all": "{sentence}, łącznie {amount}",
    "fog_ending": "Mgła ustąpi {time}",
    "fog_continuing": "Mgła utrzyma się przez cały dzień",
    "fog_continuing_night": "Mgła utrzyma się przez całą noc",
    "fog_starting": "{time} mgła",
    "fog_starting_ending": "{time} mgła, która ustąpi {end}",
    "then_early_morning": "wcześnie rano",
    "then_morning": "rano",
    "then_later_morning": "przed południem",
    "then_afternoon": "po południu",
    "then_later_afternoon": "późnym popołudniem",
    "then_evening": "wieczorem",
    "then_later_evening": "późnym wieczorem",
    "this_morning": "dziś rano",
    "this_afternoon": "dziś po południu",
    "this_evening": "dziś wieczorem",
    "tonight": "dziś w nocy",
    "sky_clearing": "{time} się rozpogodzi",
    "sky_clouding": "{time} wzrośnie zachmurzenie",
    "on_full_day": "w {day}",
    "rain_next_chance": "{time} może pojawić się {desc}",
    "rain_next_likely": "{time} prawdopodobnie {desc}",
    "rain_next": "{time} {desc}",
    "on_two_days": "{first} i {second}",
    "from_day_to_day": "od {first} do {last}",
    "rain_run_heaviest": "{sentence}, najsilniej {day}",
    "tomorrow_and_day": "jutro i {second}",
    "from_tomorrow_to_day": "od jutra do {last}",
    "on_tomorrow": "jutro",
    "rain_run_with": "{sentence}, {day} także {with}",
    "rain_run_then": "{sentence}, a {day} {with}",
    "rain_run_heaviest_with": "{sentence}, najsilniej {day}, wtedy także {with}",
    "gusts_to": "{time} porywy wiatru do {speed}",
    "with_gusts": "{sentence}, porywy wiatru do {speed}",
    "freeze_tonight": "{time} temperatura spadnie poniżej zera, do {temp}",
    "freeze_light": "{time} temperatura spadnie poniżej zera",
    "feels_ahead_hot": "{time} temperatura odczuwalna sięgnie {temp}",
    "feels_ahead_hot_humid": "{time} wysoka wilgotność podniesie temperaturę odczuwalną do {temp}",
    "feels_ahead_hot_sun": "{time} słońce podniesie temperaturę odczuwalną do {temp}",
    "feels_ahead_cold": "{time} temperatura odczuwalna spadnie do {temp}",
    "feels_ahead_cold_wind": "{time} wiatr obniży temperaturę odczuwalną do {temp}",
    "degrees_one": "{n}\u00a0stopnia",
    "degrees_diff": "{n}\u00a0stopni",
    "degrees_diff_one": "{n}\u00a0stopień",
    "degrees_diff_few": "{n}\u00a0stopnie",
    "will_be_then": "Temperatura maksymalna będzie {comparison}",
    "high_up_to": "{time} temperatura wzrośnie do {temp}",
    "high_only_up_to": "{time} temperatura wzrośnie tylko do {temp}",
    "highs_warmer": "{day} się ociepli",
    "highs_cooler": "{day} się ochłodzi",
    "highs_much_warmer": "{day} znacznie się ociepli",
    "highs_much_cooler": "{day} znacznie się ochłodzi",
    "highs_then_cooler": "{change}, a {then} znów się ochłodzi",
    "highs_then_warmer": "{change}, a {then} znów się ociepli",
    "ending_pl": "{desc} ustaną {time}",
    "ending_becoming_pl": "{desc} {peak_time} przejdą w {peak_art}, a {time} przestanie padać",
    "ending_heavier": "{desc} {peak_time} się nasili, a {time} przestanie padać",
    "ending_heavier_pl": "{desc} {peak_time} się nasilą, a {time} przestanie padać",
    "continuing_pl": "{desc} potrwają przez cały dzień",
    "continuing_becoming_pl": "{desc} {peak_time} przejdą w {peak_art}, opady potrwają przez cały dzień",
    "continuing_heavier": "{desc} potrwa przez cały dzień, a {peak_time} się nasili",
    "continuing_heavier_pl": "{desc} potrwają przez cały dzień, a {peak_time} się nasilą",
    "continuing_night_pl": "{desc} potrwają przez całą noc",
    "continuing_night_becoming_pl": "{desc} {peak_time} przejdą w {peak_art}, opady potrwają przez całą noc",
    "continuing_night_heavier": "{desc} potrwa przez całą noc, a {peak_time} się nasili",
    "continuing_night_heavier_pl": "{desc} potrwają przez całą noc, a {peak_time} się nasilą",
    "starting_pl": "{time} prawdopodobnie pojawią się {desc}",
    "starting_becoming_pl": "{time} prawdopodobnie pojawią się {desc}, a {peak_time} {peak}",
    "starting_heavier": "{time} prawdopodobnie pojawi się {desc}, a {peak_time} się nasili",
    "starting_heavier_pl": "{time} prawdopodobnie pojawią się {desc}, a {peak_time} się nasilą",
    "starting_sure_pl": "{time} pojawią się {desc}",
    "starting_sure_becoming_pl": "{time} pojawią się {desc}, a {peak_time} {peak}",
    "starting_sure_heavier": "{time} pojawi się {desc}, a {peak_time} się nasili",
    "starting_sure_heavier_pl": "{time} pojawią się {desc}, a {peak_time} się nasilą",
    "starting_chance_pl": "{time} mogą pojawić się {desc}",
    "starting_chance_becoming_pl": "{time} mogą pojawić się {desc}, a {peak_time} {peak}",
    "rain_next_chance_pl": "{time} mogą pojawić się {desc}",
    "this_morning_by": "do południa",
    "this_afternoon_by": "do wieczora",
    "this_evening_by": "w ciągu wieczoru",
    "tonight_by": "do północy",
    "tomorrow_morning_by": "do jutrzejszego ranka",
    "tomorrow_afternoon_by": "do jutrzejszego popołudnia",
    "tomorrow_evening_by": "do jutrzejszego wieczoru",
}


CONDITIONS = {
    0: "Bezchmurnie", 1: "Małe zachmurzenie", 2: "Umiarkowane zachmurzenie", 3: "Całkowite zachmurzenie",
    45: "Mgła", 48: "Szadź",
    51: "Lekka mżawka", 53: "Mżawka", 55: "Silna mżawka",
    56: "Marznąca mżawka", 57: "Marznąca mżawka",
    61: "Lekki deszcz", 63: "Deszcz", 65: "Silny deszcz",
    66: "Marznący deszcz", 67: "Marznący deszcz",
    71: "Lekki śnieg", 73: "Śnieg", 75: "Silny śnieg", 77: "Ziarna śniegu",
    80: "Lekkie przelotne opady", 81: "Przelotne opady", 82: "Silne przelotne opady",
    85: "Przelotne opady śniegu", 86: "Silne przelotne opady śniegu",
    95: "Burza", 96: "Burza", 99: "Burza",
    "mostly_cloudy": "Duże zachmurzenie",
}


# S\u0142aby, not lekki, for light, as IMGW writes it; snow grains are
# \u015bnieg ziarnisty
PRECIP = {
    51: "słaba mżawka", 53: "mżawka", 55: "silna mżawka",
    56: "marznąca mżawka", 57: "marznąca mżawka",
    61: "słaby deszcz", 63: "deszcz", 65: "silny deszcz",
    66: "marznący deszcz", 67: "marznący deszcz",
    71: "słaby śnieg", 73: "śnieg", 75: "silny śnieg", 77: "śnieg ziarnisty",
    80: "słabe przelotne opady", 81: "przelotne opady", 82: "silne przelotne opady",
    85: "przelotne opady śniegu", 86: "silne przelotne opady śniegu",
    95: "burze", 96: "burze", 99: "burze",
}


PRECIP_CLASSES = {"_pl": {80, 81, 82, 85, 86, 95, 96, 99}}


# Only drizzle changes in the accusative
PRECIP_PARTITIVES = {
    51: "słabą mżawkę", 53: "mżawkę", 55: "silną mżawkę",
    56: "marznącą mżawkę", 57: "marznącą mżawkę",
}


ON_FULL_DAY = {1: "we wtorek", 2: "w środę", 5: "w sobotę", 6: "w niedzielę"}


DAY_SPANS = {
    "and_first": {0: "w poniedziałek", 1: "we wtorek", 2: "w środę", 3: "w czwartek", 4: "w piątek", 5: "w sobotę", 6: "w niedzielę"},
    "and_second": {0: "poniedziałek", 1: "wtorek", 2: "środę", 3: "czwartek", 4: "piątek", 5: "sobotę", 6: "niedzielę"},
    "from": {0: "poniedziałku", 1: "wtorku", 2: "środy", 3: "czwartku", 4: "piątku", 5: "soboty", 6: "niedzieli"},
    "to": {0: "poniedziałku", 1: "wtorku", 2: "środy", 3: "czwartku", 4: "piątku", 5: "soboty", 6: "niedzieli"},
}


LOCATIONS = {
    "locations": "Lokalizacje",
    "add": "Dodaj lokalizację",
    "clear": "Wyczyść ostatnie lokalizacje",
    "loading": "Wczytywanie {name}…",
    "failed": "Nie udało się wczytać pogody dla {name}. Spróbuj ponownie.",
    "save": "Ustaw {name} jako domyślną",
    "saved": "{name} to domyślna lokalizacja dla wszystkich widoków.",
    "save_failed": "Nie udało się zapisać domyślnej lokalizacji. Spróbuj ponownie.",
    "place_failed": "Nie udało się wczytać: {name}. Spróbuj ponownie.",
}


RADAR = {
    "loading": "ładowanie…",
    "hint": "spacja odtwarzaj/pauza · przewiń/←→ krok · +/- zoom · przeciągnij aby przesunąć / wasd · 1 temp · 2 wiatr · c motyw · v satelita · q wyjście",
    "theme": "motyw",
    "now": "teraz",
    "near": "{dist} {unit} na {dir} od {name}",
    "compass": "N NE E SE S SW W NW",
    "forecast": "prognoza",
    "echo_pct": "{pct}% echo",
    "cloud_pct": "{pct}% chmur",
    "water": "woda",
    "radar_unavailable": "radar niedostępny ({err})",
    "credit_model": "Model opadów: {source} (tu bez radaru)",
    "no_frames": "brak obrazów radaru",
}


MAPS = {
    "hint": "wasd · v widok · / szukaj · ? pomoc",
    "hint_route": "r trasa · n wyczyść",
    # "Głębokość jezior:" is too wide for the footer; batymetria is the
    # word for the measured depths of water
    "credit_terrain": "Teren: {source}",
    "credit_lights": "Światła: {source}",
    "credit_clouds": "Chmury: {source}",
    "credit_lake_depths": "Batymetria: {source}",
    "credit_directions": "Trasy {source}",
    "unavailable": "teren niedostępny ({err})",
    "streets_unavailable": "kafelki niedostępne ({err})",
    "offline": "brak kafelków",
    "mode_terrain": "teren",
    "mode_street": "ulice",
    # "słońce nad {place}" would want the place in the instrumental (nad
    # Pacyfikiem); the sun is at the zenith there, and the place follows
    # a colon.
    "sun_over": "słońce w zenicie: {place}",
    "search_prompt": "szukaj miejsc",
    "search_dest_prompt": "szukaj celu",
    "search_origin_prompt": "szukaj startu",
    "search_hint": "↑↓ wybierz · enter jedź · esc zamknij",
    "search_none": "brak wyników",
    "search_error": "wyszukiwanie niedostępne",
    "dir_wait": "liczę…",
    "dir_none": "brak trasy",
    "dir_unavailable": "trasy niedostępne",
    "profile_car": "samochodem",
    "profile_bike": "rowerem",
    "profile_foot": "pieszo",
    "dir_from": "z",
    "dir_to": "do",
    "dir_mode": "tryb",
    "steps_hint": "↑↓ krok · esc zamknij",
    "help_zoom_pointer": "powiększ przy kursorze",
    "help_reset": "powrót na start",
    "help_view": "ulice · teren",
    "help_labels": "etykiety & linie",
    "help_sky": "dzień · chmury",
    "sky_daylight": "dzień",
    "sky_clouds": "chmury",
    "help_spin": "obracaj globusem",
    "help_directions": "trasa",
    "help_origin": "ustaw start",
    "help_profile": "tryb podróży",
    "poi_airport": "lotnisko",
    "poi_peak": "szczyt",
    "poi_station": "stacja",
    "poi_hospital": "szpital",
    "poi_civic": "urząd · szkoła",
    "poi_lodging": "nocleg",
    "poi_notable": "muzeum · zabytek",
    "poi_worship": "świątynia",
    "poi_ferry": "prom · przystań",
    "poi_other": "miejsce",
    "poi_capital": "stolica",
    "hov_motorway": "autostrada",
    "hov_ramp": "łącznica",
    "hov_trunk": "droga ekspresowa",
    "hov_primary": "droga główna",
    "hov_secondary": "droga drugorzędna",
    "hov_minor": "ulica",
    "hov_service": "droga serwisowa",
    "hov_path": "ścieżka",
    "hov_rail": "linia kolejowa",
    "hov_transit": "linia transportowa",
    "hov_ferry": "prom",
    "hov_river": "rzeka",
    "hov_stream": "strumień",
    "hov_runway": "pas startowy",
    "hov_taxiway": "droga kołowania",
    "hov_border": "granica",
    "hov_coast": "linia brzegowa",
    "hov_water": "woda",
    "hov_park": "park",
    "hov_building": "budynek",
    "hov_urban": "zabudowa",
}


TIDES = {
    "space_to_now": "spacja, aby wrócić",
    "waves": "Fale",
    "swell": "Falowanie",
    "water": "Woda",
    "tide_model": "Model pływów Open-Meteo",
    "model_point": "Model pływów",
    "station_id": "Stacja {id}",
    "loading": "Wczytywanie",
    "no_tides": "Brak prognozy pływów dla {name}.",
    "load_failed": "Nie udało się wczytać pływów dla {name}. Spróbuj ponownie.",
    "high": "Przypływ",
    "low": "Odpływ",
    "no_data": "Brak danych o pływach",
    # IMGW's alarm level, which it also sets for the coast's gauges
    "flood_stage": "stan alarmowy",
    "highest_on": "maksimum {h} {date}",
    "predicted": "prognoza",
    "measured": "pomiar",
    "modeled": "model",
    "makeup_headline": "Co tutaj napędza przypływy i odpływy",
    "makeup_twice": "Dwa razy na dobę",
    "makeup_once": "Raz na dobę",
    "makeup_moon": "Księżyc",
    "makeup_sun": "Słońce",
    "makeup_distance": "Odległość Księżyca",
    # "Nachylenie Księżyca" would read as a tilted axis; this says off the equator
    "makeup_moon_tilt": "Księżyc poza równikiem",
    "makeup_sun_tilt": "Słońce poza równikiem",
    "makeup_key_size": "Każda wysokość to połowa wahania od odpływu do przypływu z danej przyczyny.",
    "makeup_key_gain": "× porównuje ją z tym, co ta sama przyczyna dałaby w idealnym oceanie.",
    "makeup_key_sea": "Kształt i głębokość morza zmieniają to, jak duża jest tutaj ta wysokość.",
    "makeup_key_phases": "nów, pełnia",
    "makeup_mark_near": "p",
    "makeup_key_near": "Księżyc najbliżej",
    "makeup_key_far": "najdalej na północ, południe",
    "makeup_key_equator": "nad równikiem",
}


SUNSHINE = {
    "today": "dziś",
    "in_day": "za {n} dzień",
    "in_days": "za {n} dni",
    "day_ago": "{n} dzień temu",
    "days_ago": "{n} dni temu",
    "sky_night": "noc",
    "sky_astronomical": "zmierzch astronomiczny",
    "sky_nautical": "zmierzch żeglarski",
    "sky_civil": "zmierzch cywilny",
    "sky_astronomical_dawn": "świt astronomiczny",
    "sky_nautical_dawn": "świt żeglarski",
    "sky_civil_dawn": "świt cywilny",
    "sky_day": "dzień",
    "midnight_sun": "słońce o północy",
    "polar_night": "noc polarna",
    "solar_noon": "południe słoneczne",
    "sunrise": "wschód słońca",
    "sunset": "zachód słońca",
}


HOURS = {"night": "noc", "in_time": "za {dur}", "koku": "1 koku", "fast": "post",
         "midnight": "północ", "iftar": "iftar",
         "candles": "świece", "candle_lighting": "zapalenie świec"}


# The time of day, then the strokes of the bell; the animals as in ZODIAC,
# in the genitive.  昼八つ, around two in the afternoon, is "popołudnie":
# "dzień osiem" would read as the eighth day.
EDO_HOURS = {
    "ake_mutsu": "świt sześć",
    "ake_mutsu_full": "świt sześć, godzina Królika",
    "asa_itsutsu": "ranek pięć",
    "asa_itsutsu_full": "ranek pięć, godzina Smoka",
    "asa_yotsu": "ranek cztery",
    "asa_yotsu_full": "ranek cztery, godzina Węża",
    "hiru_kokonotsu": "południe dziewięć",
    "hiru_kokonotsu_full": "południe dziewięć, godzina Konia",
    "hiru_yatsu": "popołudnie osiem",
    "hiru_yatsu_full": "popołudnie osiem, godzina Kozy",
    "yuu_nanatsu": "wieczór siedem",
    "yuu_nanatsu_full": "wieczór siedem, godzina Małpy",
    "kure_mutsu": "zmierzch sześć",
    "kure_mutsu_full": "zmierzch sześć, godzina Koguta",
    "yoru_itsutsu": "noc pięć",
    "yoru_itsutsu_full": "noc pięć, godzina Psa",
    "yoru_yotsu": "noc cztery",
    "yoru_yotsu_full": "noc cztery, godzina Świni",
    "yoru_kokonotsu": "północ dziewięć",
    "yoru_kokonotsu_full": "północ dziewięć, godzina Szczura",
    "yoru_yatsu": "noc osiem",
    "yoru_yatsu_full": "noc osiem, godzina Bawołu",
    "akatsuki_nanatsu": "brzask siedem",
    "akatsuki_nanatsu_full": "brzask siedem, godzina Tygrysa",
}


MOON = {
    "illuminated": "{pct}% oświetlenia",
    "age": "dzień {age} z {total}",
    "lunar_age": "wiek księżyca {age} d",
    "up_now": "Nad horyzontem",
    "above_horizon": "{alt}° nad horyzontem",
    "below_horizon": "Pod horyzontem",
    "moonrise": "Wschód księżyca",
    "moonset": "Zachód księżyca",
    "in_days": "za {days} d",
    "begins_at_sunset": "zaczyna się o zachodzie słońca",
    "in_time": "za {dur}",
    "year_day": "Dzień {n} z {total}",
    "week_of_summer": "{n}. tydzień lata",
    "week_of_winter": "{n}. tydzień zimy",
    "light_of_moon": "Księżyc przybywający",
    "dark_of_moon": "Księżyc ubywający",
    "good_for": "Dobry czas na {things}",
    "hold_off": "Lepiej odłożyć: {things}",
    "light_good": "siew roślin nadziemnych, szczepienie, przesadzanie",
    "light_hold": "rośliny korzeniowe",
    "dark_good": "rośliny korzeniowe, przycinanie, pielenie",
    "dark_hold": "siew roślin nadziemnych",
    "solunar_major": "Solunar główny",
    "solunar_minor": "poboczny",
    "spring_equinox": "Równonoc wiosenna",
    "summer_solstice": "Przesilenie letnie",
    "autumn_equinox": "Równonoc jesienna",
    "winter_solstice": "Przesilenie zimowe",
    "lunar_date": "dzień {day} miesiąca {month}",
    "lunar_date_leap": "dzień {day} przestępnego miesiąca {month}",
    "lunar_month_start": "m{month}",
    "thai_month": "miesiąc {month}",
    "thai_waxing": "{month} · {day}. dzień przybywania",
    "thai_waning": "{month} · {day}. dzień ubywania",
    # ZODIAC holds the animals in the genitive: "Rok Konia"
    "animal_year": "Rok {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra dziś",
    # The month's name in the nominative after the day, as Polish
    # Wikipedia's tables write "25 kislew"; the era as it writes it
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "A.H.",
    "year_turn": "Nouruz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Rosz chodesz {month}",
}


MOON_CALENDARS = {
    "chinese": "chiński",
    "japanese": "japoński",
    "korean": "koreański",
    "vietnamese": "wietnamski",
    "thai": "tajski",
    "hawaiian": "hawajski",
    "samoan": "samoański",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "muzułmański",
    "hebrew": "żydowski",
    "icelandic": "islandzki",
    "almanac": "Old Farmer's Almanac",
    "none": "brak",
}


# There is no Polish reference list.  These are the names of the four
# popular ones, China Radio International's Polish service, chiny.pl,
# TCMblog.pl and a salon24.pl blog: the one most of them share, or one
# of theirs where they differ.  Nalewanie ziarna for 小满 is the
# agronomists' word for grain filling, which none of them uses.
SOLAR_TERMS = {
    "spring_equinox": "Równonoc wiosenna",
    "clear_and_bright": "Czysta jasność",
    "grain_rain": "Deszcz zbożowy",
    "start_of_summer": "Początek lata",
    "grain_buds": "Nalewanie ziarna",
    "grain_in_ear": "Kłoszenie zbóż",
    "summer_solstice": "Przesilenie letnie",
    "minor_heat": "Mały upał",
    "major_heat": "Wielki upał",
    "start_of_autumn": "Początek jesieni",
    "end_of_heat": "Koniec upałów",
    "white_dew": "Biała rosa",
    "autumn_equinox": "Równonoc jesienna",
    "cold_dew": "Zimna rosa",
    "frosts_descent": "Opadanie szronu",
    "start_of_winter": "Początek zimy",
    "minor_snow": "Mały śnieg",
    "major_snow": "Wielki śnieg",
    "winter_solstice": "Przesilenie zimowe",
    "minor_cold": "Małe zimno",
    "major_cold": "Wielkie zimno",
    "start_of_spring": "Początek wiosny",
    "rain_water": "Deszczowa woda",
    "awakening_of_insects": "Przebudzenie owadów",
}


# Polish Wikipedia's titles where it has the festival (Chiński Nowy Rok,
# Święto Latarni, Święto Smoczych Łodzi, Święto Środka Jesieni, Seollal,
# Chuseok, Tết), and otherwise the pinyin, Hepburn or Korean
# romanization Polish uses, or the Vietnamese name as Vietnamese writes
# it.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Chiński Nowy Rok",
    "lantern_festival": "Święto Latarni",
    "dragon_boat": "Święto Smoczych Łodzi",
    "qixi": "Qixi",
    "mid_autumn": "Święto Środka Jesieni",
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
    "tet_trung_thu": "Święto Środka Jesieni",
    "kitchen_gods": "Ông Táo về trời",
}


# Polish Wikipedia names Vesak and Loy Krathong; the rest keep the Thai
# romanization.
THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Vesak",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loy Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Źródło: {site}",
}


# In the genitive, for MOON's "Rok {animal}" and the Edo hours; the
# animals as Polish Wikipedia's "Zodiak chiński" lists them
ZODIAC = {
    "rat": "Szczura",
    "ox": "Bawołu",
    "tiger": "Tygrysa",
    "rabbit": "Królika",
    "dragon": "Smoka",
    "snake": "Węża",
    "horse": "Konia",
    "goat": "Kozy",
    "monkey": "Małpy",
    "rooster": "Koguta",
    "dog": "Psa",
    "pig": "Świni",
}


# As Polish Wikipedia's "Kalendarz muzułmański" lists them
HIJRI_MONTHS = {
    "muharram": "muharram",
    "safar": "safar",
    "rabi_al_awwal": "rabi al-awwal",
    "rabi_al_thani": "rabi al-achar",
    "jumada_al_ula": "dżumada al-ula",
    "jumada_al_thani": "dżumada al-achira",
    "rajab": "radżab",
    "shaban": "szaban",
    "ramadan": "ramadan",
    "shawwal": "szawwal",
    "dhu_al_qadah": "zu al-kada",
    "dhu_al_hijjah": "zu al-hidżdża",
}


# Polish Wikipedia's titles: Aszura, Maulid an-Nabi, Lajlat al-Kadr, Id
# al-Fitr, Dzień Arafat, Id al-Adha
HIJRI_OBSERVANCES = {
    "new_year": "Muzułmański Nowy Rok",
    "ashura": "Aszura",
    "mawlid": "Maulid an-Nabi",
    "ramadan": "Początek ramadanu",
    "qadr": "Lajlat al-Kadr",
    "eid_fitr": "Id al-Fitr",
    "arafah": "Dzień Arafat",
    "eid_adha": "Id al-Adha",
}


# Polish Wikipedia's Nouruz and Noc Jalda; the rest in Polish
# transcription
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nouruz",
    "sizdah_bedar": "Sizdah bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Noc Jalda",
    "sadeh": "Sade",
    "chaharshanbe_suri": "Czaharszanbe Suri",
}


SKY = {
    "sun": "Słońce", "moon": "Księżyc",
    "mercury": "Merkury", "venus": "Wenus", "mars": "Mars",
    "jupiter": "Jowisz", "saturn": "Saturn", "uranus": "Uran",
    "neptune": "Neptun",
    "facing": "kierunek {dir}",
    "field_of_view": "{deg}° pola",
    "overhead": "w zenicie",
    "planets_none": "brak planet nad horyzontem",
    "star": "gwiazda",
    # Polish star charts give brightness as "4,3 mag"
    "magnitude": "{mag} mag",
    "search_prompt": "nazwa lub numer katalogowy",
    "search_none": "nic o tej nazwie",
    "rises_at": "{name} wschodzi o {time} na {dir}",
    "never_rises": "{name} nigdy tu nie wschodzi",
    "search_jump": "enter jeszcze raz, by przejść do tej chwili",
    "tradition": "tradycja",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "białoruska",
    "blackfoot": "Czarne Stopy",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "chińska",
    "chinese-modern": "chińska współczesna",
    "hawaiian": "hawajska",
    "indian": "wedyjska (Indie)",
    "japanese": "japońskie stacje księżycowe",
    "mandar": "Mandar",
    "maori": "maoryska",
    "mongolian": "mongolska",
    "norse": "nordycka",
    "romanian": "rumuńska",
    "ruelle": "Ruelle",
    "sami": "saamska",
    "siberian": "syberyjska",
    "tongan": "tongijska",
    "tukano": "Tukano",
    "snt": "zachodnia (Sky & Telescope)",
    "rey": "zachodnia (H.A.Rey)",
}


# As Polish Wikipedia's "Kalendarz żydowski" writes them, lower-cased
HEBREW_MONTHS = {
    "nisan": "nisan",
    "iyar": "ijar",
    "sivan": "siwan",
    "tammuz": "tamuz",
    "av": "aw",
    "elul": "elul",
    "tishrei": "tiszri",
    "cheshvan": "cheszwan",
    "kislev": "kislew",
    "tevet": "tewet",
    "shevat": "szwat",
    "adar": "adar",
    "adar_2": "adar II",
    "adar_1": "adar I",
}


# Polish Wikipedia's titles
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosz ha-Szana",
    "yom_kippur": "Jom Kipur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Szmini Aceret",
    "simchat_torah": "Simchat Tora",
    "shemini_atzeret_simchat_torah": "Szmini Aceret / Simchat Tora",
    "hanukkah": "Chanuka",
    "tu_bishvat": "Tu bi-szwat",
    "purim": "Purim",
    "pesach": "Pesach",
    "shavuot": "Szawuot",
    "tisha_bav": "Tisza be-Aw",
}


# Help lines are lower-case phrases where English's are, and a flag's
# action is in the third person ("wyświetla tę pomoc i kończy
# działanie").  A typed query or name stands in Polish quotation marks;
# a command to type keeps its straight quotes.
CLI = {
    # Polish puts no comma before "lub" in a list
    "or_two": "{first} lub {last}",
    "or_more": "{rest} lub {last}",

    "usage_description": ("linecast {version} — pogoda, słońce, Księżyc, niebo, pływy, radar i "
                          "mapy w terminalu"),
    "section_commands": "polecenia",
    "section_settings": "ustawienia (bez wartości pokazują, z wartością ustawiają)",
    "section_housekeeping": "narzędzia",
    "usage_epilog": ("Na jedno uruchomienie ustawienie można zastąpić opcją: --location \"Łódź\" "
                     "lub 41.88,-87.63, --lang fr, --imperial, --24h. Każde polecenie z --help "
                     "pokazuje swoje opcje."),
    "moon_tonight": "{icon} {name}, {percent} oświetlenia",
    "blurb_weather": "Pogoda teraz, przebieg temperatury w ciągu dnia, prognoza i ostrzeżenia",
    "blurb_sunshine": "Łuk słońca na niebie od świtu do zmierzchu albo przez cały rok",
    "blurb_moon": "Księżyc, jak wygląda dziś w nocy, jego wschód i zachód oraz kalendarz faz",
    "blurb_sky": "Gwiazdy, planety i Droga Mleczna nad tobą, tak jak je widać",
    "blurb_tides": ("Wykres pływów z najbliższej stacji, a gdzie jej brak, z modelu "
                    "globalnego"),
    "blurb_radar": "Radar pogodowy na mapie: ostatnia godzina i następna",
    "blurb_maps": "Mapy ulic, cieniowana rzeźba terenu i trasy",
    "blurb_link": "Tworzy krótkie polecenia weather, moon, … obok linecast",
    "blurb_doctor": "Pliki, możliwości terminala i dostępność dostawców",
    "blurb_completion": "Skrypt uzupełniania dla bash, zsh, fish lub nushell",
    "blurb_location": "Stałe miejsce zamiast tego, które podpowiada adres IP",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: jednostka prędkości wiatru, niezależnie od innych jednostek",
    "blurb_clock": "12-godzinny lub 24-godzinny",
    "blurb_week": "{choices}: od którego dnia zaczyna się tydzień w kalendarzu Księżyca",
    "blurb_dewpoint": "{choices}: punkt rosy jako blada linia za godzinową krzywą temperatury",
    "blurb_dates": ("{choices}: kalendarz, w którym zapisywane są daty (w perskim domyślnie "
                    "solar-hijri)"),
    "blurb_digits": ("latin (0-9) lub native: cyfry, którymi zapisywane są liczby (w perskim "
                     "domyślnie native, ۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: tradycyjny kalendarz pokazywany przy Księżycu",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong i siedemnaście innych lub none: "
                      "czyje gwiazdozbiory rysuje niebo"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili lub none: system "
                    "godzin, którym sunshine odmierza dzień"),

    "argparse_usage": "użycie: ",
    "argparse_options": "opcje",
    "argparse_positionals": "argumenty pozycyjne",
    "argparse_error": "{prog}: błąd: {message}",

    "help_flag": "wyświetla tę pomoc i kończy działanie",
    "version_flag": "wyświetla wersję programu i kończy działanie",
    "debug_flag": "wypisuje informacje diagnostyczne na stderr",

    "view_epilog": "W widoku interaktywnym ? pokazuje sterowanie; Esc zamyka pomoc.",
    "group_units_clock_language": "jednostki, zegar i język",
    "group_units_language": "jednostki i język",
    "group_clock_language": "zegar i język",
    "group_language": "język",
    "group_icons_colors": "ikony i kolory",
    "group_output": "wyjście",
    "group_other": "inne",

    "location_help": "lokalizacja jako 'lat,lng' lub nazwa miejsca",
    "celsius_help": "temperatury w stopniach Celsjusza, niezależnie od innych jednostek",
    "fahrenheit_help": "temperatury w stopniach Fahrenheita, niezależnie od innych jednostek",
    "kn_knots": "kn (węzły)",
    "wind_units_help": ("{choices}\nPrędkość wiatru w tej jednostce, niezależnie od innych "
                        "jednostek. Domyślnie: mph z jednostkami imperialnymi; z metrycznymi m/s "
                        "w językach, których prognozy jej używają, w pozostałych km/h; "
                        "'linecast wind' zapisuje wybór"),
    "clock_24_help": "zegar 24-godzinny",
    "clock_12_help": "zegar 12-godzinny",
    "lang_help": ("{codes}; lub wariant regionalny: {variants}\nJęzyk, w którym mówi linecast. "
                  "Domyślnie: język terminala; 'linecast language' zapisuje wybór"),
    "icons_help": ("Glify Nerd Font, standardowe emoji lub zwykły Unicode. Domyślnie: to, co "
                   "terminal potrafi wyświetlić; 'linecast icons' zapisuje wybór"),
    "classic_colors_help": "stała paleta zamiast dopasowanej do kolorów terminala",
    "print_help": "jednorazowy wydruk zamiast widoku interaktywnego",
    "width_help": ("szerokość w komórkach lub procentach terminala, np. 80 lub 50% (włącza też "
                   "--print)"),
    "height_help": ("wysokość w komórkach lub procentach terminala, np. 24 lub 50% (włącza też "
                    "--print)"),
    "oneline_help": "jedna linia, do paska stanu lub znaku zachęty",
    "prose_help": "wypisuje prognozę słowami; razem z --oneline pojawia się po tej linii",
    "json_help": "wyjście JSON do odczytu maszynowego (włącza też --print)",
    "search_help": "wyszukuje lokalizację i kończy działanie",

    "zoom_invalid": "oczekiwano stopni większych od 0, podano {value}",
    "dimension_invalid": "oczekiwano dodatniej liczby komórek lub procentu (0 < % <= 100)",
    "wind_units_invalid": "oczekiwano {choices}, podano {value}",
    "flags_together": "{first} nie można łączyć z {second}",
    "size_flags_together": ("--width i --height ustalają rozmiar widoku; nie można ich użyć z "
                            "{flags}"),
    "view_flag_refused_today": ("{flag} nie ma wyjścia {mode} ({flag} to widok; {mode} opisuje "
                                "dzisiejszy dzień)"),
    "view_flag_refused_now": ("{flag} nie ma wyjścia {mode} ({flag} to widok; {mode} opisuje "
                              "bieżącą chwilę)"),

    "weather_metric_help": ("jednostki metryczne: stopnie Celsjusza, km/h (m/s w językach, które "
                            "ich używają), mm"),
    "weather_imperial_help": "jednostki imperialne: stopnie Fahrenheita, mph, cale",
    "weather_temp_range_help": ("skala wykresu temperatury: typowy rok w tym miejscu (climate), "
                                "tylko ta prognoza (forecast) lub od -40 do 50°C (world). "
                                "Domyślnie: auto, czyli climate, gdy okno jest wystarczająco "
                                "wysokie"),
    "weather_no_shading_help": "bez cieniowania dnia i nocy za wykresem godzinowym",
    "weather_dewpoint_help": "punkt rosy jako blada linia za godzinową krzywą temperatury",
    "weather_year_help": ("otwiera widok roku: maksima, minima i opady na tle ostatnich dziesięciu "
                          "lat (v przełącza prognozę / miesiąc / rok)"),
    "weather_month_help": ("otwiera godzinowe temperatury tego miesiąca (strzałki zmieniają "
                           "miesiąc; m przełącza temperaturę / odchylenie)"),
    "weather_month_departure_help": ("otwiera odchylenia tego miesiąca od dziesięcioletniej "
                                     "średniej godzinowej"),

    "tides_metric_help": "wysokości w metrach",
    "tides_imperial_help": "wysokości w stopach",
    "tides_location_help": ("najbliższa stacja dla 'lat,lng' lub nazwy miejsca zamiast twojej "
                            "lokalizacji"),
    "tides_station_help": "ID lub nazwa stacji (dowolny dostawca)",
    "tides_search_help": "wyszukuje stację i kończy działanie; bez zapytania działa jak --nearby",
    "tides_nearby_help": "wypisuje najbliższe stacje pływowe i kończy działanie",
    "tides_month_help": ("otwiera widok miesiąca: wiersz z pływami każdego dnia (v przełącza "
                         "widoki)"),
    "tides_year_help": ("otwiera widok roku: prognozowane dobowe zakresy i zmierzone ekstrema, "
                        "gdzie są dostępne; wymaga źródła z prognozami na cały rok"),
    "tides_makeup_help": ("otwiera widok tego, co napędza pływy: ich przyczyny w ciągu miesiąca, "
                          "roku i długiego cyklu Księżyca; wymaga źródła z prognozami na cały "
                          "rok"),

    "sunshine_no_text_help": ("ukrywa tekst pomocniczy, zostawiając lokalizację i zegar "
                              "(przełącza t)"),
    "sunshine_year_help": ("otwiera widok roku: każdy dzień roku jako kolumna dziennego i nocnego "
                           "nieba (v przełącza widoki)"),
    "sunshine_dst_help": ("w widoku roku pokazuje zmiany czasu jako schodki, każdy dzień we "
                          "własnym przesunięciu względem UTC (domyślnie: dzisiejsze przesunięcie "
                          "przez cały rok)"),
    "sunshine_hours_help": ("{choices}\nOdmierza dzień godzinami danej tradycji. Godziny modlitw "
                            "według nazwanej konwencji lub szkoły, np. islamic-mwl, wymienia "
                            "'linecast hours --help'. Domyślnie: system twojego języka, jeśli ma "
                            "własny; 'linecast hours' zapisuje wybór"),

    "moon_no_text_help": "ukrywa tekst widoku tarczy (przełącza t; kalendarz bez zmian)",
    "moon_month_help": ("otwiera widok miesiąca: kalendarz faz Księżyca w całym miesiącu (v "
                        "przełącza widoki)"),
    "moon_calendar_help": ("{choices}\nDodaje tradycyjny kalendarz i jego święta albo Old "
                           "Farmer's Almanac. Domyślnie: kalendarz twojego języka, jeśli ma "
                           "własny; 'linecast calendar' zapisuje wybór"),
    "moon_week_start_help": ("dzień, od którego zaczyna się tydzień w widoku miesiąca. "
                             "Domyślnie: ten, którego używają kalendarze w twoim kraju; "
                             "'linecast week' zapisuje wybór"),

    "sky_facing_help": ("w którą stronę patrzeć: kierunek świata (N, NE, E, …) lub azymut w "
                        "stopniach (domyślnie: na Księżyc, jeśli jest nad horyzontem, inaczej na "
                        "jasną planetę, inaczej na południe)"),
    "sky_at_help": ("otwiera obiekt na niebie według nazwy lub numeru katalogowego (Wega, Jowisz, "
                    "Orion, M31), przybliżony tak, by go objąć"),
    "sky_fov_help": ("ile stopni nieba mieści się na szerokości ekranu, od 6 do 236 (domyślnie "
                     "110; na żywo zmieniają je + i -)"),
    "sky_culture_help": ("{choices}\nRysuje gwiazdozbiory i nazwy gwiazd innej tradycji zamiast "
                         "IAU; c przełącza je na żywo. Domyślnie: niebo twojego języka, jeśli ma "
                         "własne; 'linecast culture' zapisuje wybór"),

    "radar_metric_help": ("jednostki metryczne: stopnie Celsjusza, km/h (m/s w językach, które "
                          "ich używają), kilometry"),
    "radar_imperial_help": "jednostki imperialne: stopnie Fahrenheita, mph, mile",
    "radar_zoom_help": "ile stopni szerokości geograficznej widać od góry do dołu (domyślnie 6)",
    "radar_theme_help": ("{choices}\nSkala kolorów, którymi rysowany jest deszcz i śnieg; t "
                         "wybiera ją na żywo. Domyślnie: terminal, skala z palety twojego "
                         "terminala"),
    "radar_layer_help": ("{choices}\nCo pokazuje mapa: deszcz i śnieg z radaru albo godzinową "
                         "mozaikę satelitarną chmur; S przełącza je na żywo. Domyślnie: radar"),
    "radar_layers_help": ("{choices}\nDodatkowo: temperatura jako zabarwienie i wiatr jako "
                          "strzałki; 1 i 2 przełączają je na żywo. Domyślnie: żadna"),
    "radar_source_help": ("librewxr, rainviewer lub iem (NEXRAD, tylko USA): jedno źródło klatek "
                          "zamiast wybranego dla miejsca, by porównać, co pokazuje każde"),

    "maps_metric_help": "jednostki metryczne: kilometry i metry",
    "maps_imperial_help": "jednostki imperialne: mile i stopy",
    "maps_no_text_help": "ukrywa nagłówek i stopkę (przełącza t; etykietami steruje f)",
    # The default is the value as typed, with its point
    "maps_zoom_help": ("ile stopni szerokości geograficznej widać od góry do dołu (domyślnie 0.05 "
                       "w widoku ulic, 4 w terenie)"),
    # The choices' names in brackets, where the English names them in its
    # own words
    "maps_view_help": ("mapa ulic (street), rzeźba terenu (terrain) lub now: globus z terenem, "
                       "światłem dnia i chmurami, powoli obracający się, z ukrytym tekstem i "
                       "etykietami (przełączają t, f, spacja). Domyślnie: street"),
    "maps_to_help": "trasa do miejsca lub 'lat,lng' z punktu startowego",
    "maps_from_help": "trasa z miejsca lub 'lat,lng' (domyślnie: twoja lokalizacja)",
    "maps_profile_help": "{choices}: sposób podróży (domyślnie car)",

    "completion_description": ("Wypisuje skrypt uzupełniania dla powłoki, obejmujący wszystkie "
                               "polecenia, opcje i krótkie nazwy"),
    "completion_epilog": ("Bash i zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: zapisz skrypt w "
                          "~/.config/nushell/completions i załaduj go poleceniem `use` w "
                          "config.nu; obejmuje krótkie nazwy, które do tego czasu utworzył "
                          "`linecast link`."),
    "completion_shell_help": "bash, zsh, fish lub nu (nushell)",
    "completion_unknown_shell": "linecast completion: nieznana powłoka '{shell}'",
    "completion_shells": "Oczekiwano jednej z: {shells}",

    "link_description": "Tworzy (lub usuwa) krótkie polecenia jako dowiązania do linecast",
    "link_dir_help": "gdzie umieścić dowiązania (domyślnie: obok linecast)",
    "link_remove_help": "usuwa dowiązania utworzone przez to polecenie",
    "link_in": "w katalogu {directory}:",
    "link_linked": "{name}: dowiązano do linecast",
    "link_copied": "{name}: kopia linecast",
    "link_kept": "już dowiązane: {names}",
    "link_refused": ("{name}: jest tu zainstalowane coś innego, pozostawiono bez zmian (zamiast "
                     "tego alias {name}='linecast {name}')"),
    "link_not_on_path": "Katalogu {directory} nie ma w PATH.",
    "link_removed": "usunięto: {names}",
    "link_none_removed": "nie ma czego usuwać",
    "link_not_ours": "{name}: to nie dowiązanie do linecast, pozostawiono bez zmian",
    "link_no_binary": ("linecast link wymaga zainstalowanego programu linecast; uruchom go jako "
                       "`linecast link`, a nie przez python -m."),
    "link_not_a_directory": "{directory} nie jest katalogiem.",
    "link_cannot_write": ("Nie można zapisywać w katalogu {directory}: {reason}. --dir umieszcza "
                          "dowiązania we własnym katalogu w PATH, np. ~/.local/bin."),

    "unknown_command": "linecast: nieznane polecenie '{command}'",
    "did_you_mean": "Czy chodziło o '{command}'?",
    "run_help": "Uruchom 'linecast --help', aby zobaczyć sposób użycia.",
    "place_not_found": "Brak lokalizacji pasujących do „{query}”.",
    "place_off_planet": ("„{query}” nie leży na Ziemi: szerokość geograficzna wynosi od -90 do 90, "
                         "a długość od -180 do 180."),
    "search_failed": "Wyszukiwanie nie powiodło się: {error}",
    "location_unknown": "Nie udało się ustalić lokalizacji.",
    "weather_unavailable": "Nie udało się pobrać danych pogodowych.",
    "search_usage_flag": "Użycie: {prog} --location LAT,LNG",
    "search_usage_or": "   lub: linecast location set LAT,LNG",
    "search_usage": "Użycie: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: nieprawidłowy profil '{profile}' — wybierz {choices}",
    "maps_geocoder_unreachable": "maps: nie udało się połączyć z geokoderem dla {flag}",
    "radar_unknown_theme": "Nieznany motyw radaru „{theme}”. Motywy: {themes}.",
    "radar_unknown_layers": "Nieznana warstwa radaru w „{layers}”. Warstwy: temp, wind.",
    "radar_unknown_layer": "Nieznana warstwa radaru. Warstwy: radar, satellite.",
    "radar_unknown_source": "Nieznane źródło radaru. Źródła: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "to nie jest kierunek: {text}",
    "sky_not_found": "na niebie nie ma niczego o nazwie {name}",
    # {near} quoted, as did_you_mean has it, so it need not take the
    # accusative after "o"
    "sky_not_found_near": "na niebie nie ma niczego o nazwie {name}; czy chodziło o '{near}'?",
    "tides_no_station_matching": ("Brak stacji pasujących do „{query}”. `linecast tides --nearby` "
                                  "wypisze najbliższe stacje."),
    "tides_location_unknown": "Nie udało się ustalić lokalizacji do wyszukania stacji pływowej.",
    "tides_no_station": ("W promieniu 100 mil morskich nie ma stacji pływowej, a globalny model "
                         "pływów nie obejmuje tego miejsca (w głębi lądu?)."),
    "tides_no_station_try": ("Spróbuj `linecast tides --nearby`, aby wypisać najbliższe stacje, "
                             "lub `linecast tides --station <ID lub nazwa>`."),
    "tides_tidecheck_hint": ("Aby objąć więcej stacji, ustaw LINECAST_TIDECHECK_KEY (za darmo na "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} jest niedostępne dla stacji {station}: to źródło nie ma "
                               "prognoz na cały rok; spróbuj --month"),
    "tides_nearest": "Najbliższe stacje pływowe:",
    "tides_more_stations": "... i {n} innych",
    "tides_more_stations_one": "... i {n} inna",
    "tides_more_stations_few": "... i {n} inne",
    "tides_station_hint": "Użyj `linecast tides --station <ID lub nazwa>`, aby wyświetlić jedną z nich.",
    "tidecheck_used": "TideCheck: dziś (UTC) wykorzystano {used} z {limit} darmowych zapytań",
    # "limit" holds the count in the genitive, whatever the number
    "tidecheck_spent": ("TideCheck: dziś (UTC) wykorzystano cały limit {limit} darmowych zapytań; "
                        "do jego odnowienia tylko wyniki z pamięci podręcznej"),
    "tidecheck_sent": "TideCheck: dziś (UTC) wysłano {used} zapytań",
    "tidecheck_sent_one": "TideCheck: dziś (UTC) wysłano {used} zapytanie",
    "tidecheck_sent_few": "TideCheck: dziś (UTC) wysłano {used} zapytania",

    "doctor_description": ("Pokazuje, gdzie linecast trzyma pliki, co widzi w terminalu i którzy "
                           "dostawcy odpowiadają"),
    "doctor_offline_help": "pomija sprawdzanie dostawców",
    "doctor_json_help": "ten sam raport jako jeden obiekt JSON, do zgłoszeń błędów",

    "setting_fixed": "zapisane",
    "setting_overridden": "{source} zastępuje zapisane ustawienie ({saved}).",
    "setting_run_to_fix": "Uruchom {commands}, aby ustawić je na stałe.",
    "setting_run_to_fix_one": "Uruchom {commands}, aby ustawić na stałe jedną z opcji.",
    "setting_run_auto_default": "Uruchom '{command}', aby wrócić do ustawienia domyślnego.",
    "setting_run_auto_again": "Uruchom '{command}', aby ustawienie znów wynikało z języka.",
    "setting_run_auto_instead": "Uruchom '{command}', aby zamiast tego ustawienie wynikało z języka.",
    "setting_help_show": "pokazuje bieżące ustawienie {name} (domyślnie)",
    "setting_help_auto_language": "usuwa zapisane ustawienie i kieruje się językiem",
    "config_unsaved": "Nie udało się zapisać ustawień w {path}: {reason}",
    "config_unreadable": "nie można go odczytać ({error}); popraw go lub usuń i spróbuj ponownie",
    "config_not_object": "nie zawiera obiektu JSON; popraw go lub usuń i spróbuj ponownie",

    "location_description": ("Pokazuje lub ustawia stałą lokalizację, która zastępuje "
                             "geolokalizację IP"),
    "location_help_set": "zapisuje stałą lokalizację",
    "location_help_place": "nazwa miejsca lub 'lat,lng'",
    "location_help_auto": "usuwa stałą lokalizację i używa geolokalizacji IP",
    "location_help_search": "wypisuje miejsca pasujące do zapytania",
    "location_help_query": "część nazwy miejsca",
    "location_auto_tag": "auto (geolokalizacja IP)",
    "location_run_auto": "Uruchom 'linecast location auto', aby wrócić do geolokalizacji IP.",
    "location_set": "Ustawiono lokalizację: {label} ({latlng})",
    "location_auto": "Ustawiono lokalizację na auto (geolokalizacja IP)",

    "language_description": "Pokazuje lub ustawia język, w którym mówi linecast",
    "language_help_action": ("pokazuje bieżący język (domyślnie), zapisuje kod języka lub auto, "
                             "by używać języka terminala"),
    "language_epilog": ("Języki: {codes}; warianty regionalne: {variants}. Działa też nazwa locale "
                        "(zh-TW to zh-Hant, pt_BR to pt), a inny dwuliterowy kod zostaje "
                        "zachowany dla dostawców, którzy w nim publikują (np. indyjskie "
                        "ostrzeżenia), podczas gdy reszta pozostaje po angielsku."),
    "language_invalid": "'{value}' nie jest kodem języka; wybierz z {codes}",
    "language_unspoken": ("linecast nie mówi w tym języku, więc po angielsku, poza tym, co "
                          "dostawca ma w tym języku"),
    "language_default": "domyślny",
    "language_pick": "Uruchom 'linecast language <code>', aby wybrać jeden z:",
    "language_variants": "lub wariant regionalny:",
    "language_run_auto": "Uruchom 'linecast language auto', aby używać języka terminala.",
    "language_set": "Ustawiono język: {code} ({name})",
    "language_auto_locale": "Ustawiono język na auto ({code} {name}, z {source})",
    "language_auto_english": "Ustawiono język na auto (angielski)",

    "units_description": "Pokazuje lub ustawia preferowane jednostki miary",
    "units_help_metric": "stopnie Celsjusza, km/h (w niektórych językach m/s), mm i metry wszędzie",
    "units_help_imperial": "stopnie Fahrenheita, mph, cale i stopy wszędzie",
    "units_help_auto": "usuwa zapisane jednostki i używa jednostek twojego kraju",
    "units_auto_unknown": "auto: kraj nieznany, więc metryczne",
    "units_set_metric": "Ustawiono jednostki metryczne (stopnie Celsjusza, km/h lub m/s, mm, metry)",
    "units_set_imperial": "Ustawiono jednostki imperialne (stopnie Fahrenheita, mph, cale, stopy)",
    "units_auto": "Ustawiono jednostki na auto (metryczne; imperialne w USA)",

    "wind_description": "Pokazuje lub ustawia jednostkę prędkości wiatru w pogodzie i na radarze",
    "wind_help_kmh": "kilometry na godzinę, niezależnie od innych jednostek",
    "wind_help_ms": "metry na sekundę, niezależnie od innych jednostek",
    "wind_help_mph": "mile na godzinę, niezależnie od innych jednostek",
    "wind_help_kn": "węzły, niezależnie od innych jednostek",
    "wind_help_auto": "usuwa zapisaną jednostkę wiatru i kieruje się jednostkami i językiem",
    # {units} is the choice as typed, metric or imperial
    "wind_auto_tag": "auto: jednostki {units}, {code}",
    "wind_set": "Ustawiono jednostkę prędkości wiatru: {unit}",
    "wind_auto": "Ustawiono jednostkę prędkości wiatru na auto (wynika z jednostek i języka)",

    "clock_description": "Pokazuje lub ustawia preferowany format zegara (12- lub 24-godzinny)",
    "clock_help_12": "zegar 12-godzinny wszędzie",
    "clock_help_24": "zegar 24-godzinny wszędzie",
    "clock_help_auto": "usuwa zapisany zegar i używa formatu twojego kraju",
    "clock_value": "{n}-godzinny",
    "clock_auto_unknown": "auto: kraj nieznany, więc 24-godzinny",
    "clock_set": "Ustawiono zegar {n}-godzinny",
    "clock_auto": "Ustawiono zegar na auto (wynika z kraju)",

    "week_description": ("Pokazuje lub ustawia dzień, od którego zaczyna się tydzień w kalendarzu "
                         "Księżyca"),
    "week_help_monday": "tydzień wszędzie od poniedziałku",
    "week_help_sunday": "tydzień wszędzie od niedzieli",
    "week_help_saturday": "tydzień wszędzie od soboty",
    "week_help_auto": "usuwa zapisany początek tygodnia i używa zwyczaju twojego kraju",
    "week_auto_unknown": "auto: kraj nieznany, więc monday",
    "week_set": "Ustawiono początek tygodnia: {week}",
    "week_auto": "Ustawiono początek tygodnia na auto (wynika z kraju)",

    "dewpoint_description": "Pokazuje lub ustawia linię punktu rosy na wykresie godzinowym",
    "dewpoint_help_off": "bez linii punktu rosy na wykresie godzinowym",
    "dewpoint_help_on": "punkt rosy jako blada linia za godzinową krzywą temperatury",
    "dewpoint_help_auto": "usuwa zapisane ustawienie (domyślnie off)",
    "dewpoint_set": "Ustawiono linię punktu rosy na {value}",
    "dewpoint_auto": "Ustawiono linię punktu rosy na auto (domyślnie off)",

    "dates_description": "Pokazuje lub ustawia kalendarz, w którym zapisywane są daty",
    "dates_help_gregorian": "daty gregoriańskie we wszystkich językach",
    "dates_help_solar_hijri": ("daty kalendarza irańskiego, urzędowego kalendarza Iranu, we "
                               "wszystkich językach"),
    "dates_auto_tag": "auto: solar-hijri z --lang fa, w pozostałych gregorian",
    "dates_set": "Ustawiono kalendarz dat {choice} we wszystkich językach",
    "dates_auto": "Ustawiono daty na auto (solar-hijri z --lang fa, w pozostałych gregorian)",

    "digits_description": "Pokazuje lub ustawia cyfry, którymi zapisywane są liczby",
    "digits_help_latin": "0-9 we wszystkich językach",
    "digits_help_native": ("własne cyfry języka (w perskim ۰-۹); nie dotyczy języków bez własnych "
                           "cyfr"),
    "digits_auto_tag": "auto: własne cyfry języka, jeśli je ma, w pozostałych 0-9",
    "digits_set_latin": "Ustawiono cyfry 0-9 we wszystkich językach",
    "digits_set_native": "Ustawiono własne cyfry każdego języka, jeśli je ma",
    "digits_auto": ("Ustawiono cyfry na auto (własne cyfry języka, jeśli je ma, w pozostałych "
                    "0-9)"),

    "icons_description": "Pokazuje lub ustawia preferowany zestaw ikon",
    "icons_help_nerd": "glify Nerd Font wszędzie (czcionka musi być Nerd Font)",
    "icons_help_emoji": "standardowe emoji wszędzie",
    "icons_help_plain": "zwykły Unicode wszędzie",
    "icons_help_auto": "usuwa zapisane ikony i wykrywa je na podstawie terminala",
    "icons_detected": ("Wykryto na podstawie terminala; wyjście przekierowane do potoku jest "
                       "zawsze plain."),
    "icons_set_nerd": "Ustawiono ikony nerd (glify Nerd Font)",
    "icons_set_emoji": "Ustawiono ikony emoji (standardowe emoji)",
    "icons_set_plain": "Ustawiono ikony plain (zwykły Unicode)",
    "icons_auto": "Ustawiono ikony na auto (wykryte na podstawie terminala)",

    "calendar_description": "Pokazuje lub ustawia tradycyjny kalendarz pokazywany przy Księżycu",
    "calendar_help_chinese": "农历 — miesiące od nowiów w UTC+8",
    "calendar_help_japanese": "旧暦 — te same zasady w UTC+9",
    "calendar_help_korean": "음력 — te same zasady w UTC+9",
    "calendar_help_vietnamese": "âm lịch — te same zasady w UTC+7",
    "calendar_help_thai": "จันทรคติไทย — arytmetyka Suriyayart, z วันพระ i świętami",
    "calendar_help_hawaiian": ("Kaulana Mahina — noce liczone od pierwszego widocznego sierpa nad "
                               "Hawaiʻi"),
    "calendar_help_samoan": ("American Samoa — noce liczone od pierwszego widocznego sierpa nad "
                             "Pago Pago"),
    "calendar_help_chamorro": "Guam — noce liczone od pierwszego widocznego sierpa nad Hagåtña",
    "calendar_help_refaluwasch": "CNMI — te same noce, nazwy w CHamoru i Refaluwasch razem",
    "calendar_help_islamic": ("Umm al-Qura — data hidżry według urzędowej reguły Arabii "
                              "Saudyjskiej, z ramadanem, świętami Id i innymi świętami"),
    # Its own name, as the other calendars' lines open with theirs
    "calendar_help_hebrew": ("Kalendarz żydowski — data według stałego kalendarza, z Rosz "
                             "ha-Szana, Pesach i innymi świętami"),
    "calendar_help_icelandic": ("Misseristal — tygodnie lata i zimy dawnego kalendarza "
                                "islandzkiego, jego miesiące od Harpa do Einmánuður oraz nazwane "
                                "dni i księżyce"),
    "calendar_help_almanac": "Old Farmer's Almanac — ogrodnictwo według Księżyca i okresy solunarne",
    "calendar_help_none": "bez wierszy kalendarza, niezależnie od języka",
    "calendar_help_auto": "usuwa zapisany kalendarz i kieruje się językiem",
    "calendar_natural": ("chinese z --lang zh, japanese z ja, korean z ko, vietnamese z vi, thai z "
                         "th, islamic z fa, ar lub ur, hebrew z he, icelandic z is; w pozostałych "
                         "none"),
    "calendar_set_none": "Kalendarz wyłączony; panel Księżyca zachowuje tylko wiersze fazy",
    "calendar_set_lunisolar": ("Ustawiono kalendarz {choice}: panel Księżyca pokazuje datę "
                               "księżycową, okres słoneczny i najbliższe święto we wszystkich "
                               "językach"),
    "calendar_set_hawaiian": ("Ustawiono kalendarz {choice}: panel Księżyca nazywa każdą noc — pō "
                              "mahina, jej anahulu i jej radę — we wszystkich językach"),
    "calendar_set_samoan": ("Ustawiono kalendarz {choice}: panel Księżyca nazywa każdą noc według "
                            "kalendarza księżycowego Samoa Amerykańskiego — od Masina Fou do "
                            "Masina Maunā — we wszystkich językach"),
    "calendar_set_chamorro": ("Ustawiono kalendarz {choice}: panel Księżyca nazywa każdą noc "
                              "według kalendarza księżycowego Guamu — od Sinahen Håcha do Sinahi "
                              "— we wszystkich językach"),
    "calendar_set_refaluwasch": ("Ustawiono kalendarz {choice}: panel Księżyca nazywa każdą noc "
                                 "według kalendarza księżycowego CNMI, nazwą w CHamoru z nazwą w "
                                 "Refaluwasch obok, we wszystkich językach"),
    "calendar_set_islamic": ("Ustawiono kalendarz {choice}: panel Księżyca pokazuje datę hidżry "
                             "według kalendarza Umm al-Qura, nadchodzący miesiąc i najbliższe "
                             "święto we wszystkich językach"),
    "calendar_set_hebrew": ("Ustawiono kalendarz {choice}: panel Księżyca pokazuje datę żydowską, "
                            "nadchodzący miesiąc i najbliższe święto we wszystkich językach"),
    "calendar_set_icelandic": ("Ustawiono kalendarz {choice}: panel Księżyca pokazuje tydzień lata "
                               "lub zimy, miesiąc oraz nazwane dni i księżyce dawnego kalendarza "
                               "islandzkiego we wszystkich językach"),
    "calendar_set_thai": ("Ustawiono kalendarz {choice}: panel Księżyca pokazuje datę księżycową, "
                          "nadchodzący วันพระ i najbliższe święto we wszystkich językach"),
    "calendar_set_almanac": ("Ustawiono kalendarz {choice}: panel Księżyca pokazuje ogrodniczą "
                             "regułę Old Farmer's Almanac i okresy solunarne dnia we wszystkich "
                             "językach"),
    "calendar_auto": ("Ustawiono kalendarz na auto (chinese z --lang zh, japanese z ja, korean z "
                      "ko, vietnamese z vi, thai z th, islamic z fa, ar lub ur, hebrew z he, "
                      "icelandic z is; w pozostałych none)"),

    # The prayers keep the names the sunshine view shows (Fajr, Asr,
    # Isha), and the schools theirs (Hanafi, Shafi'i); Magen Avraham is
    # Polish's Magen Awraham
    "hours_description": "Pokazuje lub ustawia system godzin, którym sunshine odmierza dzień",
    "hours_help_halachic": ("zmanim według Gr\"a: od wschodu do zachodu słońca dwanaście godzin, "
                            "ze znacznikami dnia"),
    "hours_help_halachic_mga": ("zmanim według Magen Awraham: od alot do tzeit, siedemdziesiąt "
                                "dwie minuty z każdej strony"),
    "hours_help_roman": "dwanaście horae w dzień, cztery vigiliae w nocy",
    "hours_help_japanese": "不定時法 — sześć koku dnia i sześć nocy, według dzwonów epoki Edo",
    "hours_help_islamic": ("godziny modlitw, od Fajr do Isha, według konwencji kraju, oraz post w "
                           "ramadanie"),
    "hours_help_islamic_hanafi": "to samo, z Asr według szkoły Hanafi",
    "hours_help_islamic_shafii": "to samo, z Asr według szkoły Shafi'i",
    "hours_help_method": "konwencja {name}",
    "hours_help_swahili": ("czas suahili: saa 1 asubuhi o siódmej rano, saa 1 usiku o siódmej "
                           "wieczorem"),
    "hours_help_none": "bez godzin, niezależnie od języka",
    "hours_help_auto": "usuwa zapisane godziny i kieruje się językiem",
    "hours_natural": "swahili z --lang sw, w pozostałych none",
    "hours_run_to_choose": "Uruchom {commands}, aby odmierzać dzień jednym z nich.",
    "hours_run_auto": "Uruchom '{command}', aby usunąć ustawienie.",
    "hours_set_none": "Godziny wyłączone; sunshine zachowuje czas urzędowy",
    "hours_set_halachic": ("Ustawiono godziny {choice}: sunshine odmierza dzień według zmanim "
                           "Gr\"a: dwanaście godzin od wschodu do zachodu słońca i znaczniki dnia "
                           "od alot do tzeit"),
    "hours_set_halachic_mga": ("Ustawiono godziny {choice}: sunshine odmierza dzień według zmanim "
                               "Magen Awraham: dwanaście godzin od alot do tzeit, siedemdziesiąt "
                               "dwie minuty przed wschodem i po zachodzie słońca"),
    "hours_set_roman": ("Ustawiono godziny {choice}: sunshine odmierza dzień dwunastoma horae dnia "
                        "i czterema vigiliae nocy"),
    "hours_set_japanese": ("Ustawiono godziny {choice}: sunshine odmierza dzień sześcioma koku "
                           "dnia i nocy, od 明六つ do 暮六つ, tak jak wybijały je dzwony epoki Edo"),
    "hours_set_islamic": ("Ustawiono godziny {choice}: sunshine odmierza dzień godzinami modlitw, "
                          "od Fajr do Isha, według konwencji kraju, i pokazuje post w ramadanie"),
    "hours_set_swahili": ("Ustawiono godziny {choice}: sunshine odmierza dzień czasem suahili: "
                          "dwanaście godzin od szóstej rano i dwanaście od szóstej wieczorem, saa "
                          "1 asubuhi o siódmej"),
    "hours_set_islamic_hanafi": ("Ustawiono godziny {choice}: sunshine odmierza dzień godzinami "
                                 "modlitw z późniejszym Asr szkoły Hanafi"),
    "hours_set_islamic_shafii": ("Ustawiono godziny {choice}: sunshine odmierza dzień godzinami "
                                 "modlitw z Asr szkoły Shafi'i, niezależnie od kraju"),
    "hours_set_method": ("Ustawiono godziny {choice}: sunshine odmierza dzień godzinami modlitw "
                         "według konwencji {name}, niezależnie od kraju"),
    "hours_auto": "Ustawiono godziny na auto (swahili z --lang sw, w pozostałych none)",

    "culture_description": ("Pokazuje lub ustawia tradycję nieba rysowaną przez polecenie sky: "
                            "czyich gwiazdozbiorów i nazw gwiazd używa"),
    "culture_help_none": "niebo IAU, niezależnie od języka",
    "culture_help_auto": "usuwa zapisaną tradycję i kieruje się językiem",
    "culture_natural": "chinese z --lang zh; w pozostałych niebo IAU",
    "culture_run_to_fix": ("Uruchom 'linecast culture NAME', aby ustawić jedną na stałe; listę "
                           "pokazuje 'linecast culture --help'."),
    "culture_set_none": "Tradycja wyłączona; niebo zachowuje gwiazdozbiory i nazwy IAU",
    # {title} is SKY_CULTURES's adjective, which agrees with "tradycja";
    # it stands in brackets so nothing else need agree with it
    "culture_set": ("Ustawiono tradycję {choice} ({title}): niebo rysuje jej gwiazdozbiory i "
                    "nazwy gwiazd we wszystkich językach"),
    "culture_auto": "Ustawiono tradycję na auto (chinese z --lang zh; w pozostałych niebo IAU)",
}


DOCTOR = {
    "paths": "ścieżki",
    "terminal": "terminal",
    "preferences": "preferencje",
    "environment": "środowisko",
    "providers": "dostawcy",
    "version": "wersja",
    "platform": "platforma",
    "install": "instalacja",
    "settings": "ustawienia",
    "cache": "pamięć podręczna",
    "map_tiles": "kafelki map",
    "color": "kolory",
    "size": "rozmiar",
    "icons": "ikony",
    "glyph_check": "test glifów",
    "glyph_width": "szerokość glifów",
    "theme": "motyw",
    # "od prawej do lewej" would widen the column; the row says who orders
    # right-to-left writing
    "right_to_left": "kierunek pisma",
    "script_check": "test pisma",
    "units": "jednostki",
    "wind": "wiatr",
    "clock": "zegar",
    "dewpoint": "punkt rosy",
    "week": "tydzień",
    "dates": "daty",
    "digits": "cyfry",
    "location": "lokalizacja",
    "language": "język",
    "calendar": "kalendarz",
    "culture": "tradycja",
    "hours": "godziny",
    "install_temporary": "tymczasowa (get.sh); `pip install linecast`, aby ją zachować",
    "settings_exists": "istnieje; {keys}",
    "settings_ignored": "{name} (pominięte)",
    "settings_no_keys": "brak kluczy",
    "not_created": "jeszcze nie utworzono",
    "cache_exists": "istnieje; {count} plików, {size}",
    "cache_exists_one": "istnieje; {count} plik, {size}",
    "cache_exists_few": "istnieje; {count} pliki, {size}",
    "more_than": "ponad {count}",
    "cache_writable": "zapisywalna",
    "cache_not_writable": "NIEZAPISYWALNA ({reason})",
    "map_tiles_size": "z tego {size} (limit {cap}, czyszczone przy starcie maps)",
    "cache_legacy": ("starsza lokalizacja; ~/Library/Caches/linecast przejmie jej rolę, gdy ta "
                     "zostanie usunięta"),
    "size_unknown": "nieznany (to nie terminal)",
    "unset": "nieustawiona",
    # Agrees with the row's "lokalizacja"
    "set": "ustawiona",
    "not_tty": "stdout nie jest tty",
    "theme_classic": "stała paleta (--classic-colors)",
    "theme_probed": "paleta terminala (odczytana)",
    "theme_not_tty": "stała paleta (bez odczytu: stdout nie jest tty)",
    "theme_no_answer": "stała paleta (terminal nie odpowiedział na zapytanie)",
    "theme_tmux": "wewnątrz {name}; przekazywanie palety terminala wymaga tmux 3.6 lub nowszego",
    "icons_nerd": "nerd font (ten terminal ma wbudowane glify)",
    "icons_emoji": ("emoji (terminal interaktywny; uruchom 'linecast icons nerd', jeśli twoja "
                    "czcionka to Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout nie jest tty)",
    "icons_plain_console": ("plain (nie wiadomo, czy ta konsola rysuje emoji; 'linecast icons' "
                            "wybiera zestaw)"),
    "glyphs_measured": "odpowiedzi samego terminala",
    "glyphs_assumed": "założone; terminal nie odpowiedział na zapytanie",
    "bidi_off": "bez porządkowania (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminal (LINECAST_BIDI=terminal) porządkuje każdy fragment i łączy "
                          "litery tam, gdzie rozmieści je linecast"),
    "bidi_terminal_known": ("{terminal} porządkuje każdy fragment i łączy litery tam, gdzie "
                            "rozmieści je linecast"),
    "bidi_misplaces": ("{terminal} rysuje to, co następuje po tekście od prawej do lewej, zbyt "
                       "daleko w prawo, czego linecast nie może poprawić: do perskiego, arabskiego "
                       "lub hebrajskiego użyj innego terminala"),
    "bidi_reads_backwards": ("jeśli perski, arabski lub hebrajski czyta się wspak, "
                             "dwukierunkowe renderowanie terminala jest wyłączone: ustaw "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast porządkuje i łączy litery oraz prosi terminal, by rysował je tak, "
                      "jak zostały wysłane"),
    "bidi_tmux": ("wewnątrz tmux prośba dociera do zewnętrznego terminala tylko z 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "pływy {units} ({source})",
    "location_auto": "auto (geolokalizacja IP)",
    "nothing_set": "nic nie ustawiono",
    "providers_skipped": "pominięto (--offline)",
}
