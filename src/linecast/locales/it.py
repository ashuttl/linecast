"""Italian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Italiano"


SETTINGS = {
    "decimal": ",",
}


DAY_NAMES = ["lun", "mar", "mer", "gio", "ven", "sab", "dom"]


FULL_DAY_NAMES = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]


MONTHS = ["gen", "feb", "mar", "apr", "mag", "giu",
          "lug", "ago", "set", "ott", "nov", "dic"]
FULL_MONTHS = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno",
               "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]


# Italian has no popular forms of its own; the Italian Wikipedia's
# "Calendario persiano" gives a scholarly transliteration (Xordād,
# Šahrivar), so these keep the usual one, which Italian shares with
# English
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


MOON_PHASES = ["Luna nuova", "Falce crescente", "Primo quarto", "Gibbosa crescente",
               "Luna piena", "Gibbosa calante", "Ultimo quarto", "Falce calante"]


HELP = {
    "settings": "impostazioni",
    "save_settings": "Salva modifiche",
    "unsaved": "non salvato",
    "saved": "salvato",
    "settings_saved": "Salvato come predefinito.",
    "hint_colors": "colori",
    "hint_mode": "modalità",
    "hint_view": "cambia vista",
    "weather_views": "vista previsioni / mese / anno",
    "month_colors": "temperatura / scarto dalla media",
    "history_refresh": "aggiorna lo storico orario",
    "hint_help": "aiuto",
    "key_wheel": "rotella",
    "key_space": "spazio",
    "key_hover": "puntatore",
    "key_click": "clic",
    "key_drag": "trascina",
    "key_enter": "invio",
    "forecast": "sfoglia le previsioni",
    "now": "torna al presente",
    "alert": "leggi un avviso",
    "radar_hover": "leggi avvisi, temperatura e vento",
    "browser": "apri avviso nel browser",
    "refresh": "aggiorna previsioni",
    "time30": "sposta il tempo di 30 minuti",
    "time15": "sposta il tempo di 15 minuti",
    "year": "vista giorno / anno",
    "bar_colors": "colori delle barre",
    "sun_times": "orari di alba e tramonto",
    "turn_moon": "ruota la Luna",
    "hide_text": "nascondi / mostra il testo",
    "calendar": "vista disco / calendario",
    "months": "cambia mese",
    "years": "cambia anno",
    "days": "cambia giorno",
    "ends": "inizio / fine",
    "tide_views": "vista giorno / mese / anno / composizione",
    "tide_views_no_year": "vista giorno / mese",
    "tide_times": "il livello dell’acqua a quell’ora",
    "moon_times": "fase e orari di levata / tramonto",
    "day": "apri il disco in quel giorno",
    "look": "guarda intorno",
    "target": "vai all’oggetto; ancora alla levata",
    "figures": "figure / nomi delle costellazioni",
    "cultures": "tradizioni del cielo",
    "calendars": "calendari tradizionali",
    "play_time": "tempo: ora / giorno / settimana al secondo",
    "compass": "guarda N, NE, E, SE, S, SO, O, NO",
    "zenith": "guarda allo zenit",
    "moon": "guarda la Luna se è sorta",
    "frames": "avanza fotogrammi e pausa",
    "play": "riproduci / pausa (torna al presente)",
    "temperature": "livello temperatura",
    "wind": "livello vento",
    "alerts": "livello avvisi",
    "theme": "scegli tema",
    "satellite": "radar / satellite",
    "help_title": "tasti",
    "help_close": "esc chiudi",
    "help_pan": "sposta",
    "help_hover": "identifica",
    "help_zoom": "zoom",
    "help_search": "cerca",
    "help_keys": "questo elenco",
    "help_quit": "esci",
}


WEATHER = {
    "month_temperature": "Temperatura oraria",
    "month_departure": "Scarto dalla media oraria del {span}",
    "month_from_average": "{value} dalla media",
    "month_at_average": "media",
    "month_estimate": "Stima recente del modello",
    "month_repeat": "Ora ripetuta: media delle due letture",
    "month_small": "Questa vista richiede almeno {cols} colonne e {rows} righe.",
    "month_loading": "Caricamento dello storico orario…",
    "month_unavailable": "Storico orario non disponibile.",
    "month_partial": "Parte dello storico orario non è disponibile.",
    "month_average": "Media: stessa ora, date entro sette giorni, dieci anni.",
    "month_rows": "Due giorni per riga nei terminali bassi; passa il cursore per leggerli entrambi.",
    "month_missing": "Le ore mancanti restano vuote; quelle ripetute vengono mediate.",
    "month_extremes": "Colonna destra: letture orarie minima e massima di ogni riga.",
    "today": "oggi",
    "today_short": "ogg",
    "forecast_stale": "Questa previsione è di {day}; non è stato possibile ottenerne una più recente.",
    "forecast_stale_at": "Questa previsione è di {day}; non è stato possibile ottenerne una più recente alle {time}.",
    "forecast_fetching": "Recupero di una previsione più recente…",
    "loading": "Caricamento",
    "alerts_unavailable": "Impossibile verificare le allerte.",
    "alerts_stale": "Ultimo aggiornamento delle allerte: {when}; impossibile verificarne di più recenti.",
    "retry_run": "Esegui di nuovo per riprovare.",
    "retry_key": "Premi r per riprovare.",
    "credit_forecast": "Dati meteo di {source}",
    "credit_alerts": "Allerte di {source}",
    "credit_current": "Condizioni attuali di {source}",
    "credit_observed": "Osservato alle {time} a {place}, a {distance}",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "feels": "perc.",
    "wind": "Vento",
    "gusts": "raffiche",
    "humidity": "Umidità",
    "chance": "{p} di probabilità",
    "chance_of": "{p} di probabilità di {what}",
    "cloud": "Nuvole {p}",
    "heaviest_around": "più intensa verso le {time}",
    "amount_between": "{amount} tra le {a} e le {b}",
    "amount_all_day": "{amount} nell'arco della giornata",
    "dew_pt": "Pt rug.",
    "uv": "UV",
    "aqi": "IQA",
    "until": "fino a {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "L’umidità elevata fa salire la temperatura percepita",
    "feels_sun": "Il sole fa salire la temperatura percepita",
    "feels_wind": "Il vento fa scendere la temperatura percepita",
    "feels_dry": "L’aria secca fa scendere la temperatura percepita",
    # Comparative line
    "same_temp": "simile a quella di {ref_day}",
    "bit_warmer": "in lieve aumento rispetto a {ref_day}",
    "bit_cooler": "in lieve calo rispetto a {ref_day}",
    "warmer": "in aumento rispetto a {ref_day}",
    "cooler": "in calo rispetto a {ref_day}",
    "much_warmer": "in netto aumento rispetto a {ref_day}",
    "much_cooler": "in netto calo rispetto a {ref_day}",
    "today_subj": "La massima di oggi",
    "tomorrow_subj": "La massima di domani",
    "yesterday": "ieri",
    "today_ref": "oggi",
    "will_be": "{subject} sarà {comparison}",
    # Precipitation line
    "ending": "{desc} in esaurimento {time}",
    "continuing": "{desc} per tutta la giornata",
    "ending_becoming": "{desc}, poi {peak} {peak_time}, in esaurimento {time}",
    "continuing_becoming": "{desc}, poi {peak} {peak_time} per il resto della giornata",
    "starting": "probabile {desc} {time}",
    "starting_becoming": "probabile {desc} {time}, poi {peak} {peak_time}",
    "shortly": "a breve",
    "in_about_an_hour": "tra circa un’ora",
    "in_a_couple_hours": "tra un paio d’ore",
    "around": "verso le {time}",
    "around_noon": "verso mezzogiorno",
    # One o'clock elides the article: "verso l’1"
    "around_one": "verso l’{time}",
    # Tomorrow's hours, and noon and midnight by name
    "around_tomorrow": "domani verso le {time}",
    "around_tomorrow_one": "domani verso l’{time}",
    "around_midnight": "verso mezzanotte",
    "around_noon_tomorrow": "domani verso mezzogiorno",
    # A span of hours in one day.  Each hour carries its own
    # preposition, which takes the article before a figure and not
    # before a name: "dalle 7 alle 10", "dall’1 alle 3", "dalle 21 a
    # mezzanotte", "da mezzogiorno alle 14"
    "span_hours": "{start} {end}",
    "span_hours_tomorrow": "domani {start} {end}",
    "hour_from": "dalle {time}",
    "hour_from_one": "dall’{time}",
    "hour_to": "alle {time}",
    "hour_to_one": "all’{time}",
    "noon_from": "da mezzogiorno",
    "noon_to": "a mezzogiorno",
    "midnight_from": "da mezzanotte",
    "midnight_to": "a mezzanotte",
    "same_time": "nelle stesse ore",
    # After "entro", a deadline the sentence before has named
    "same_time_by": "allora",
    "overnight": "durante la notte",
    "early_tomorrow_morning": "domani mattina presto",
    "tomorrow_morning": "domani mattina",
    "tomorrow_afternoon": "domani pomeriggio",
    "tomorrow_evening": "domani sera",
    "on_day": "{day}",
    # Past precip
    "past_precip": "{amt} di {ptype} nelle ultime 24\u00a0h",
    "snow": "neve",
    "rain": "pioggia",
    "mixed_precip": "precipitazioni miste",
    # Daily precip types
    "Snow": "Neve",
    "Rain": "Pioggia",
    "Mix": "Misto",
    "alert_unnamed": "Sconosciuta",
    # Alert modal hints
    "q_to_close": "q per chiudere",
    "o_to_open": "o per aprire nel browser",
    "scroll": "scorrere",
    "space_to_now": "spazio per tornare a ora",
    # Historical comparison
    "hist_near_avg": "vicino alla media",
    "hist_above_avg": "{diff} sopra la media",
    "hist_below_avg": "{diff} sotto la media",
    "avg": "media",
    "of_water": "{amt} d'acqua",
    "degrees": "{n}°",
    "warmer_by": "in aumento di {diff} rispetto a {ref_day}",
    "cooler_by": "in calo di {diff} rispetto a {ref_day}",
    "starting_chance": "possibile {desc} {time}",
    "starting_chance_becoming": "possibile {desc} {time}, poi {peak} {peak_time}",
    "starting_sure": "{desc} in arrivo {time}",
    "starting_sure_becoming": "{desc} in arrivo {time}, poi {peak} {peak_time}",
    # Over a span of hours nothing is "in arrivo": "pioggia dalle 15
    # alle 18".  And the end of a run still to come, after its start
    "starting_sure_span": "{desc} {time}",
    "starting_ending": "{sentence}, in esaurimento {time}",
    "continuing_night": "{desc} per tutta la notte",
    "continuing_night_becoming": "{desc}, poi {peak} {peak_time} per il resto della notte",
    "more_later": "ancora {desc} {time}",
    # The snowfall as a sentence gives it, {amount} below; under an
    # inch with the mark the other inches take
    "snow_about": "circa {amt}",
    "snow_about_inch": "circa 1″",
    "snow_under_inch": "meno di 1″",
    "snow_by": "{amount} di neve entro {time}",
    "snow_first": "prima, {amount} di neve",
    "snow_more_ending": "{sentence}, ancora {amount}",
    "snow_more_by": "{sentence}, ancora {amount} entro {time}",
    "snow_in_all": "{sentence}, {amount} in totale",
    "fog_ending": "nebbia in dissolvimento {time}",
    "fog_continuing": "nebbia per tutta la giornata",
    "fog_continuing_night": "nebbia per tutta la notte",
    "fog_starting": "nebbia {time}",
    "fog_starting_ending": "nebbia {time}, in dissolvimento {end}",
    "then_early_morning": "di prima mattina",
    "then_morning": "in mattinata",
    "then_later_morning": "in tarda mattinata",
    "then_afternoon": "nel pomeriggio",
    "then_later_afternoon": "nel tardo pomeriggio",
    "then_evening": "in serata",
    "then_later_evening": "in tarda serata",
    "this_morning": "stamattina",
    "this_afternoon": "oggi pomeriggio",
    "this_evening": "stasera",
    "tonight": "stanotte",
    "sky_clearing": "schiarite {time}",
    "sky_clouding": "nuvolosità in aumento {time}",
    "on_full_day": "{day}",
    "rain_next_chance": "possibile {desc} {time}",
    "rain_next_likely": "probabile {desc} {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "{first} e {second}",
    "from_day_to_day": "da {first} a {last}",
    "rain_run_heaviest": "{sentence}, più intensa {day}",
    "rain_run_heaviest_pl": "{sentence}, più intensi {day}",
    "tomorrow_and_day": "domani e {second}",
    "from_tomorrow_to_day": "da domani a {last}",
    "on_tomorrow": "domani",
    "rain_run_with": "{sentence}, con {with} {day}",
    "rain_run_then": "{sentence}, poi {with} {day}",
    "rain_run_heaviest_with": "{sentence}, più intensa {day}, con {with}",
    "rain_run_heaviest_with_pl": "{sentence}, più intensi {day}, con {with}",
    "gusts_to": "raffiche fino a {speed} {time}",
    "with_gusts": "{sentence}, con raffiche fino a {speed}",
    "freeze_tonight": "gelate {time}, fino a {temp}",
    "freeze_light": "gelate {time}",
    "feels_ahead_hot": "la temperatura percepita salirà fino a {temp} {time}",
    "feels_ahead_hot_humid": "l’umidità elevata farà salire la temperatura percepita fino a {temp} {time}",
    "feels_ahead_hot_sun": "il sole farà salire la temperatura percepita fino a {temp} {time}",
    "feels_ahead_cold": "la temperatura percepita scenderà fino a {temp} {time}",
    "feels_ahead_cold_wind": "il vento farà scendere la temperatura percepita fino a {temp} {time}",
    "starting_pl": "probabili {desc} {time}",
    "starting_becoming_pl": "probabili {desc} {time}, poi {peak} {peak_time}",
    "rain_next_likely_pl": "probabili {desc} {time}",
    "will_be_then": "La massima sarà {comparison}",
    "high_up_to": "la temperatura salirà fino a {temp} {time}",
    "high_only_up_to": "la temperatura si fermerà a {temp} {time}",
    "highs_warmer": "temperature in aumento {day}",
    "highs_cooler": "temperature in calo {day}",
    "highs_much_warmer": "temperature in netto aumento {day}",
    "highs_much_cooler": "temperature in netto calo {day}",
    "highs_then_cooler": "{change}, poi di nuovo in calo {then}",
    "highs_then_warmer": "{change}, poi di nuovo in aumento {then}",
    "starting_chance_pl": "possibili {desc} {time}",
    "starting_chance_becoming_pl": "possibili {desc} {time}, poi {peak} {peak_time}",
    "rain_next_chance_pl": "possibili {desc} {time}",
}


CONDITIONS = {
    0: "Sereno", 1: "Poco nuvoloso", 2: "Parzialmente nuvoloso", 3: "Coperto",
    45: "Nebbia", 48: "Nebbia con brina",
    51: "Pioviggine leggera", 53: "Pioviggine", 55: "Pioviggine intensa",
    56: "Pioviggine gelata", 57: "Pioviggine gelata",
    61: "Pioggia leggera", 63: "Pioggia", 65: "Pioggia intensa",
    66: "Pioggia gelata", 67: "Pioggia gelata",
    71: "Neve leggera", 73: "Neve", 75: "Neve intensa", 77: "Granuli di neve",
    80: "Rovesci leggeri", 81: "Rovesci", 82: "Rovesci intensi",
    85: "Rovesci di neve", 86: "Rovesci di neve intensi",
    95: "Temporale", 96: "Temporale", 99: "Temporale",
    "mostly_cloudy": "Molto nuvoloso",
}


PRECIP = {
    51: "pioviggine leggera", 53: "pioviggine", 55: "pioviggine intensa",
    56: "pioviggine gelata", 57: "pioviggine gelata",
    61: "pioggia leggera", 63: "pioggia", 65: "pioggia intensa",
    66: "pioggia gelata", 67: "pioggia gelata",
    71: "neve leggera", 73: "neve", 75: "neve intensa", 77: "granuli di neve",
    80: "rovesci leggeri", 81: "rovesci", 82: "rovesci intensi",
    85: "rovesci di neve", 86: "rovesci di neve intensi",
    95: "temporali", 96: "temporali", 99: "temporali",
}


PRECIP_CLASSES = {"_pl": {77, 80, 81, 82, 85, 86, 95, 96, 99}}


LOCATIONS = {
    "locations": "Località",
    "add": "Aggiungi località",
    "clear": "Cancella località recenti",
    "loading": "Caricamento di {name}…",
    "failed": "Impossibile caricare il meteo per {name}. Riprova.",
    "save": "Usa {name} come predefinita",
    "saved": "{name} è la località predefinita per tutte le viste.",
    "save_failed": "Impossibile salvare la località predefinita. Riprova.",
    "place_failed": "Impossibile caricare {name}. Riprova.",
}


RADAR = {
    "loading": "caricamento…",
    "hint": "spazio riproduci/pausa · scorrere/←→ passo · +/- zoom · trascina per spostare / wasd · 1 temp · 2 vento · c tema · v satellite · q esci",
    "theme": "tema",
    "now": "ora",
    "near": "{dist} {unit} a {dir} di {name}",
    "compass": "N NE E SE S SO O NO",
    "forecast": "previsione",
    "echo_pct": "{pct}% eco",
    "cloud_pct": "{pct}% nuvole",
    "water": "acqua",
    "radar_unavailable": "radar non disponibile ({err})",
    "credit_model": "Precipitazioni modellate da {source} (nessun radar qui)",
    "no_frames": "nessuna immagine radar disponibile",
}


MAPS = {
    "hint": "wasd · v vista · / cerca · ? aiuto",
    "hint_route": "r percorso · n cancella",
    "credit_terrain": "Rilievo: {source}",
    "credit_lights": "Luci: {source}",
    "credit_clouds": "Nuvole: {source}",
    "credit_lake_depths": "Batimetria: {source}",
    "credit_directions": "Percorsi: {source}",
    "unavailable": "terreno non disponibile ({err})",
    "streets_unavailable": "tessere non disponibili ({err})",
    "offline": "nessuna tessera",
    "mode_terrain": "rilievo",
    "mode_street": "stradale",
    # The name stands free after the colon: "sopra Oceano Pacifico" would
    # want an article the slot cannot take
    "sun_over": "sole allo zenit: {place}",
    "search_prompt": "cerca luoghi",
    "search_dest_prompt": "cerca destinazione",
    "search_origin_prompt": "cerca partenza",
    "search_hint": "↑↓ scegli · invio vai · esc chiudi",
    "search_none": "nessun risultato",
    "search_error": "ricerca non disponibile",
    "dir_wait": "calcolo…",
    "dir_none": "nessun percorso",
    "dir_unavailable": "percorsi non disponibili",
    "profile_car": "in auto",
    "profile_bike": "in bici",
    "profile_foot": "a piedi",
    "dir_from": "da",
    "dir_to": "a",
    "dir_mode": "modo",
    "steps_hint": "↑↓ svolta · esc chiudi",
    "help_zoom_pointer": "zoom sul puntatore",
    "help_reset": "torna all'inizio",
    "help_view": "stradale · rilievo",
    "help_labels": "etichette & linee",
    "help_sky": "giorno · nuvole",
    "sky_daylight": "giorno",
    "sky_clouds": "nuvole",
    "help_spin": "ruota il globo",
    "help_directions": "percorso",
    "help_origin": "scegli la partenza",
    "help_profile": "modalità di viaggio",
    "poi_airport": "aeroporto",
    "poi_peak": "cima",
    "poi_station": "stazione",
    "poi_hospital": "ospedale",
    "poi_civic": "pubblico · scuola",
    "poi_lodging": "alloggio",
    "poi_notable": "museo · sito",
    "poi_worship": "luogo di culto",
    "poi_ferry": "traghetto · porto",
    "poi_other": "luogo",
    "poi_capital": "capitale",
    "hov_motorway": "autostrada",
    "hov_ramp": "rampa",
    "hov_trunk": "superstrada",
    "hov_primary": "strada principale",
    "hov_secondary": "strada secondaria",
    "hov_minor": "strada",
    "hov_service": "strada di servizio",
    "hov_path": "sentiero",
    "hov_rail": "ferrovia",
    "hov_transit": "linea di trasporto",
    "hov_ferry": "traghetto",
    "hov_river": "fiume",
    "hov_stream": "torrente",
    "hov_runway": "pista",
    "hov_taxiway": "via di rullaggio",
    "hov_border": "confine",
    "hov_coast": "costa",
    "hov_water": "acqua",
    "hov_park": "parco",
    "hov_building": "edificio",
    "hov_urban": "area urbana",
}


TIDES = {
    "space_to_now": "spazio per tornare a ora",
    "waves": "Onde",
    "swell": "Moto ondoso",
    "water": "Acqua",
    "tide_model": "Modello di marea Open-Meteo",
    "model_point": "Modello di marea",
    "station_id": "Stazione {id}",
    "loading": "Caricamento",
    "no_tides": "Nessuna previsione di marea per {name}.",
    "load_failed": "Impossibile caricare le maree per {name}. Riprova.",
    "high": "Alta marea",
    "low": "Bassa marea",
    "no_data": "Nessun dato di marea",
    "flood_stage": "soglia di allagamento",
    "highest_on": "massima {h} il {date}",
    "predicted": "previsione",
    "measured": "misura",
    "modeled": "modello",
    "makeup_headline": "Cosa muove la marea qui",
    "makeup_twice": "Due volte al giorno",
    "makeup_once": "Una volta al giorno",
    "makeup_moon": "Luna",
    "makeup_sun": "Sole",
    "makeup_distance": "Distanza della Luna",
    "makeup_moon_tilt": "Declinazione della Luna",
    "makeup_sun_tilt": "Declinazione del Sole",
    "makeup_key_size": "Ogni altezza è metà dell'escursione di marea dovuta a quella causa.",
    "makeup_key_gain": "× la confronta con quella della stessa causa in un oceano idealizzato.",
    "makeup_key_sea": "La forma e la profondità del mare cambiano l'altezza raggiunta qui.",
    "makeup_key_phases": "luna nuova, piena",
    "makeup_mark_near": "p",
    "makeup_key_near": "Luna più vicina",
    "makeup_key_far": "nel punto più a nord, a sud",
    "makeup_key_equator": "sopra l'equatore",
}


SUNSHINE = {
    "today": "oggi",
    "in_day": "tra {n} giorno",
    "in_days": "tra {n} giorni",
    "day_ago": "{n} giorno fa",
    "days_ago": "{n} giorni fa",
    "sky_night": "notte",
    "sky_astronomical": "crepuscolo astronomico",
    "sky_nautical": "crepuscolo nautico",
    "sky_civil": "crepuscolo civile",
    "sky_astronomical_dawn": "alba astronomica",
    "sky_nautical_dawn": "alba nautica",
    "sky_civil_dawn": "alba civile",
    "sky_day": "giorno",
    "midnight_sun": "sole di mezzanotte",
    "polar_night": "notte polare",
    "solar_noon": "mezzogiorno solare",
    "sunrise": "alba",
    "sunset": "tramonto",
}


HOURS = {"night": "notte", "in_time": "tra {dur}", "koku": "1 koku", "fast": "digiuno",
         "midnight": "mezzanotte", "iftar": "iftar",
         "candles": "candele", "candle_lighting": "accensione delle candele",
         "koku_half": "{name} ½"}


# The bell's strokes are named, "rintocchi": "cinque del mattino" alone
# would read as five o'clock.  The animals are the Japanese zodiac's, so
# 亥 is the boar, as Japan has it.
EDO_HOURS = {
    "ake_mutsu": "sei rintocchi dell’alba",
    "ake_mutsu_full": "sei rintocchi dell’alba, ora del Coniglio",
    "asa_itsutsu": "cinque rintocchi del mattino",
    "asa_itsutsu_full": "cinque rintocchi del mattino, ora del Drago",
    "asa_yotsu": "quattro rintocchi del mattino",
    "asa_yotsu_full": "quattro rintocchi del mattino, ora del Serpente",
    "hiru_kokonotsu": "nove rintocchi di mezzogiorno",
    "hiru_kokonotsu_full": "nove rintocchi di mezzogiorno, ora del Cavallo",
    "hiru_yatsu": "otto rintocchi del giorno",
    "hiru_yatsu_full": "otto rintocchi del giorno, ora della Capra",
    "yuu_nanatsu": "sette rintocchi della sera",
    "yuu_nanatsu_full": "sette rintocchi della sera, ora della Scimmia",
    "kure_mutsu": "sei rintocchi del crepuscolo",
    "kure_mutsu_full": "sei rintocchi del crepuscolo, ora del Gallo",
    "yoru_itsutsu": "cinque rintocchi della notte",
    "yoru_itsutsu_full": "cinque rintocchi della notte, ora del Cane",
    "yoru_yotsu": "quattro rintocchi della notte",
    "yoru_yotsu_full": "quattro rintocchi della notte, ora del Cinghiale",
    "yoru_kokonotsu": "nove rintocchi di mezzanotte",
    "yoru_kokonotsu_full": "nove rintocchi di mezzanotte, ora del Topo",
    "yoru_yatsu": "otto rintocchi della notte",
    "yoru_yatsu_full": "otto rintocchi della notte, ora del Bue",
    "akatsuki_nanatsu": "sette rintocchi dell’aurora",
    "akatsuki_nanatsu_full": "sette rintocchi dell’aurora, ora della Tigre",
}


MOON = {
    "illuminated": "{pct}% illuminata",
    "age": "giorno {age} di {total}",
    "lunar_age": "età lunare {age} g",
    "up_now": "Visibile ora",
    "above_horizon": "{alt}° sopra l'orizzonte",
    "below_horizon": "Sotto l'orizzonte",
    "moonrise": "Sorgere della luna",
    "moonset": "Tramonto della luna",
    "in_days": "tra {days} g",
    "begins_at_sunset": "inizia al tramonto",
    "in_time": "tra {dur}",
    "year_day": "Giorno {n} di {total}",
    "week_of_summer": "settimana {n} dell'estate",
    "week_of_winter": "settimana {n} dell'inverno",
    "light_of_moon": "luna crescente",
    "dark_of_moon": "luna calante",
    "good_for": "Adatto per {things}",
    "hold_off": "Rimandare {things}",
    "light_good": "seminare colture aeree, innestare, trapiantare",
    "light_hold": "ortaggi da radice",
    "dark_good": "ortaggi da radice, potare, diserbare",
    "dark_hold": "seminare colture aeree",
    "solunar_major": "Solunare maggiore",
    "solunar_minor": "minore",
    "spring_equinox": "Equinozio di primavera",
    "summer_solstice": "Solstizio d'estate",
    "autumn_equinox": "Equinozio d'autunno",
    "winter_solstice": "Solstizio d'inverno",
    "lunar_date": "mese {month}, giorno {day}",
    "lunar_date_leap": "mese intercalare {month}, giorno {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "mese {month}",
    "thai_waxing": "{month} · luna crescente, giorno {day}",
    "thai_waning": "{month} · luna calante, giorno {day}",
    # ZODIAC carries its "del" or "della": "Anno del Cavallo"
    "animal_year": "Anno {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra oggi",
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Rosh Chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "cinese",
    "japanese": "giapponese",
    "korean": "coreano",
    "vietnamese": "vietnamita",
    "thai": "thailandese",
    "hawaiian": "hawaiano",
    "samoan": "samoano",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "islamico",
    "hebrew": "ebraico",
    "icelandic": "islandese",
    "almanac": "Old Farmer's Almanac",
    "none": "nessuno",
}


# Italian has no settled set.  These follow CRI's Italian service and
# viaggioincina.net's "I 24 termini solari" where either has a name;
# Italian scholarship (Treccani) gives the pinyin with a gloss instead.
SOLAR_TERMS = {
    "spring_equinox": "Equinozio di primavera",
    "clear_and_bright": "Chiaro e luminoso",
    "grain_rain": "Pioggia per il grano",
    "start_of_summer": "Inizio dell’estate",
    "grain_buds": "Germogli di grano",
    "grain_in_ear": "Grano in spiga",
    "summer_solstice": "Solstizio d’estate",
    "minor_heat": "Piccolo calore",
    "major_heat": "Grande calore",
    "start_of_autumn": "Inizio dell’autunno",
    "end_of_heat": "Fine del caldo",
    "white_dew": "Rugiada bianca",
    "autumn_equinox": "Equinozio d’autunno",
    "cold_dew": "Rugiada fredda",
    "frosts_descent": "Discesa del gelo",
    "start_of_winter": "Inizio dell’inverno",
    "minor_snow": "Piccola neve",
    "major_snow": "Grande neve",
    "winter_solstice": "Solstizio d’inverno",
    "minor_cold": "Piccolo freddo",
    "major_cold": "Grande freddo",
    "start_of_spring": "Inizio della primavera",
    "rain_water": "Acqua piovana",
    "awakening_of_insects": "Risveglio degli insetti",
}


# The Italian Wikipedia's names where it has them (Capodanno cinese and
# coreano, Festa delle lanterne, delle barche drago, di Qixi, di metà
# autunno, del doppio nove); the Japanese, Korean and Vietnamese
# festivals Italian has no name for keep their own.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Capodanno cinese",
    "lantern_festival": "Festa delle lanterne",
    "dragon_boat": "Festa delle barche drago",
    "qixi": "Festa di Qixi",
    "mid_autumn": "Festa di metà autunno",
    "double_ninth": "Festa del doppio nove",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Capodanno coreano",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Festa dei re Hùng",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Festa di metà autunno",
    "kitchen_gods": "Giorno degli dei del focolare",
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


PACIFIC_COUNSEL = {
    "source": "Fonte: {site}",
}


# Each with the "del" or "della" animal_year needs; the Italian
# Wikipedia's names (Astrologia cinese)
ZODIAC = {
    "rat": "del Topo",
    "ox": "del Bue",
    "tiger": "della Tigre",
    "rabbit": "del Coniglio",
    "dragon": "del Drago",
    "snake": "del Serpente",
    "horse": "del Cavallo",
    "goat": "della Capra",
    "monkey": "della Scimmia",
    "rooster": "del Gallo",
    "dog": "del Cane",
    "pig": "del Maiale",
}


# As the Italian Wikipedia's "Calendario islamico" writes them, without
# its stress accents and long marks
HIJRI_MONTHS = {
    "muharram": "Muharram",
    "safar": "Safar",
    "rabi_al_awwal": "Rabiʿ al-awwal",
    "rabi_al_thani": "Rabiʿ al-thani",
    "jumada_al_ula": "Jumada al-ula",
    "jumada_al_thani": "Jumada al-thaniyya",
    "rajab": "Rajab",
    "shaban": "Shaʿban",
    "ramadan": "Ramadan",
    "shawwal": "Shawwal",
    "dhu_al_qadah": "Dhu l-qaʿda",
    "dhu_al_hijjah": "Dhu l-hijja",
}


# The Italian Wikipedia's names (Capodanno islamico, Id al-fitr)
HIJRI_OBSERVANCES = {
    "new_year": "Capodanno islamico",
    "ashura": "Ashura",
    "mawlid": "Mawlid",
    "ramadan": "Inizio del Ramadan",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Id al-fitr",
    "arafah": "Giorno di Arafa",
    "eid_adha": "Id al-adha",
}


SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Notte di Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Sole", "moon": "Luna",
    "mercury": "Mercurio", "venus": "Venere", "mars": "Marte",
    "jupiter": "Giove", "saturn": "Saturno", "uranus": "Urano",
    "neptune": "Nettuno",
    "facing": "verso {dir}",
    "field_of_view": "{deg}° di campo",
    "overhead": "allo zenit",
    "planets_none": "nessun pianeta visibile",
    "star": "stella",
    "magnitude": "mag. {mag}",
    "search_prompt": "nome o identificativo di catalogo",
    "search_none": "niente con quel nome",
    "rises_at": "{name} sorge alle {time} a {dir}",
    "never_rises": "{name} non sorge mai da qui",
    "search_jump": "invio di nuovo per andare a quel momento",
    "tradition": "tradizione",
}


SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "bielorusso",
    "blackfoot": "Piedi Neri",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "cinese",
    "chinese-modern": "cinese contemporaneo",
    "hawaiian": "hawaiano",
    "indian": "vedico",
    "japanese": "case lunari giapponesi",
    "mandar": "Mandar",
    "maori": "maori",
    "mongolian": "mongolo",
    "norse": "norreno",
    "romanian": "rumeno",
    "ruelle": "Ruelle",
    "sami": "sami",
    "siberian": "siberiano",
    "tongan": "tongano",
    "tukano": "Tucano",
    "snt": "occidentale (Sky & Telescope)",
    "rey": "occidentale (H.A.Rey)",
}


# As the Italian Wikipedia's "Calendario ebraico" writes them
HEBREW_MONTHS = {
    "nisan": "Nisan",
    "iyar": "Iyyar",
    "sivan": "Sivan",
    "tammuz": "Tammuz",
    "av": "Av",
    "elul": "Elul",
    "tishrei": "Tishri",
    "cheshvan": "Cheshvan",
    "kislev": "Kislev",
    "tevet": "Tevet",
    "shevat": "Shevat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# As the Italian Wikipedia's "Festività ebraiche" names them
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh haShana",
    "yom_kippur": "Yom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simhat Torah",
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simhat Torah",
    "hanukkah": "Hanukkah",
    "tu_bishvat": "Tu BiShvat",
    "purim": "Purim",
    "pesach": "Pesach",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha BeAv",
}


# The command line.  Code stays code: commands, flags, choices and the
# placeholders in capitals, and what is typed keeps its quotes.
CLI = {
    "or_two": "{first} o {last}",
    "or_more": "{rest} o {last}",

    "usage_description": ("linecast {version} — meteo, sole, Luna, cielo, maree, radar e mappe "
                          "per il terminale"),
    "section_commands": "comandi",
    "section_settings": "impostazioni (senza valore per mostrarle, con un valore per salvarle)",
    "section_housekeeping": "manutenzione",
    "usage_epilog": ("Per una sola esecuzione, un’opzione sostituisce un’impostazione: --location "
                     "\"Napoli\" o 41.88,-87.63, --lang fr, --imperial, --24h. Aggiungi --help a "
                     "qualsiasi comando per vederne le opzioni."),
    "moon_tonight": "{icon} {name}, {percent} illuminata",
    "blurb_weather": "Tempo attuale, curva del giorno, previsioni e allerte",
    "blurb_sunshine": "L’arco del sole, dall’alba al tramonto, o l’anno intero",
    "blurb_moon": "La Luna stanotte, sorgere, tramonto, calendario mensile",
    "blurb_sky": "Stelle, pianeti e Via Lattea sopra di te, come appaiono",
    "blurb_tides": "Maree dalla stazione più vicina o da un modello globale",
    "blurb_radar": "Radar meteo su una mappa, l’ultima ora e la prossima",
    "blurb_maps": "Mappe stradali, rilievo ombreggiato e percorsi",
    "blurb_link": "Crea le scorciatoie weather, moon, … accanto a linecast",
    "blurb_doctor": "File, capacità del terminale, fornitori che rispondono",
    "blurb_completion": "Script di completamento per bash, zsh, fish o nushell",
    "blurb_location": "Una località fissa, invece di quella del tuo IP",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: l’unità del vento, a prescindere dalle altre",
    "blurb_clock": "12 ore o 24 ore",
    "blurb_week": "{choices}: il giorno d’inizio della settimana nel mese della Luna",
    "blurb_dewpoint": ("{choices}: il punto di rugiada in una linea tenue dietro la curva oraria "
                       "della temperatura"),
    "blurb_dates": "{choices}, per scrivere le date (solar-hijri è il predefinito in persiano)",
    "blurb_digits": ("latin (0-9) o native, per scrivere i numeri (native, ۰-۹, è il predefinito "
                     "in persiano)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: il calendario tradizionale che segue la Luna",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong e altre diciassette, o none: di "
                      "quale tradizione il cielo disegna le costellazioni"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili o none: le ore con "
                    "cui sunshine scandisce il giorno"),

    "argparse_usage": "utilizzo: ",
    "argparse_options": "opzioni",
    "argparse_positionals": "argomenti posizionali",
    "argparse_error": "{prog}: errore: {message}",

    "help_flag": "mostra questo messaggio di aiuto ed esci",
    "version_flag": "mostra il numero di versione ed esci",
    "debug_flag": "mostra informazioni diagnostiche su stderr",

    "view_epilog": "In una vista interattiva, premi ? per i comandi; Esc chiude l’aiuto.",
    "group_units_clock_language": "unità, orologio e lingua",
    "group_units_language": "unità e lingua",
    "group_clock_language": "orologio e lingua",
    "group_language": "lingua",
    "group_icons_colors": "icone e colori",
    "group_output": "output",
    "group_other": "altro",

    "location_help": "località come 'lat,lng' o nome del luogo",
    "celsius_help": "temperature in gradi Celsius, a prescindere dalle altre unità",
    "fahrenheit_help": "temperature in gradi Fahrenheit, a prescindere dalle altre unità",
    "kn_knots": "kn (nodi)",
    "wind_units_help": ("{choices}\nVelocità del vento in questa unità, a prescindere dalle "
                        "altre unità. Predefinito: mph con le unità imperiali; con quelle "
                        "metriche, m/s nelle lingue le cui previsioni lo usano, altrimenti km/h; "
                        "'linecast wind' ne salva una"),
    "clock_24_help": "orologio a 24 ore",
    "clock_12_help": "orologio a 12 ore",
    "lang_help": ("{codes}; o una variante regionale: {variants}\nLa lingua di linecast. "
                  "Predefinita: quella del terminale; 'linecast language' ne salva una"),
    "icons_help": ("glifi Nerd Font, emoji standard o Unicode semplice. Predefinito: ciò che il "
                   "terminale sa mostrare; 'linecast icons' ne salva uno"),
    "classic_colors_help": "una tavolozza fissa, invece di una intonata ai colori del terminale",
    "print_help": "stampa una volta sola, invece della vista interattiva",
    "width_help": ("larghezza in celle o in percentuale del terminale, per es. 80 o 50% "
                   "(implica --print)"),
    "height_help": ("altezza in celle o in percentuale del terminale, per es. 24 o 50% "
                    "(implica --print)"),
    "oneline_help": "una sola riga, per una barra di stato o un prompt",
    "prose_help": "stampa le previsioni in forma di testo; segue --oneline se combinati",
    "json_help": "output JSON leggibile da una macchina (implica --print)",
    "search_help": "cerca una località ed esci",

    "zoom_invalid": "atteso: un numero di gradi maggiore di 0, ricevuto: {value}",
    "dimension_invalid": ("atteso: un numero positivo di celle o una percentuale "
                          "(0 < % <= 100)"),
    "wind_units_invalid": "atteso: {choices}, ricevuto: {value}",
    "flags_together": "impossibile combinare {first} con {second}",
    "size_flags_together": ("--width e --height danno le dimensioni di una vista; non si possono "
                            "usare con {flags}"),
    "view_flag_refused_today": ("{flag} non ha output {mode} ({flag} apre una vista; {mode} "
                                "descrive la giornata di oggi)"),
    "view_flag_refused_now": ("{flag} non ha output {mode} ({flag} apre una vista; {mode} "
                              "descrive il momento attuale)"),

    "weather_metric_help": ("unità metriche: Celsius, km/h (m/s nelle lingue che lo usano), mm"),
    "weather_imperial_help": "unità imperiali: Fahrenheit, mph, pollici",
    "weather_temp_range_help": ("la scala del grafico delle temperature: un anno tipico qui "
                                "(climate), solo queste previsioni (forecast) o da -40 a 50 °C "
                                "(world). Predefinito: auto, cioè climate quando la finestra è "
                                "abbastanza alta"),
    "weather_no_shading_help": "nessuna ombreggiatura giorno/notte dietro il grafico orario",
    "weather_dewpoint_help": ("il punto di rugiada in una linea tenue dietro la curva oraria "
                              "della temperatura"),
    "weather_year_help": ("apri la vista annuale: massime, minime e precipitazioni a confronto "
                          "con gli ultimi dieci anni (v alterna previsioni / mese / anno)"),
    "weather_month_help": ("apri le temperature orarie di questo mese (le frecce cambiano mese; "
                           "m alterna temperatura / scarto)"),
    "weather_month_departure_help": ("apri gli scarti di questo mese dalla media oraria degli "
                                     "ultimi dieci anni"),

    "tides_metric_help": "altezze in metri",
    "tides_imperial_help": "altezze in piedi",
    "tides_location_help": ("trova la stazione più vicina a 'lat,lng' o a un luogo invece che "
                            "alla tua posizione"),
    "tides_station_help": "ID o nome della stazione (qualsiasi fornitore)",
    "tides_search_help": "cerca una stazione ed esci; senza testo da cercare, come --nearby",
    "tides_nearby_help": "elenca le stazioni di marea più vicine ed esci",
    "tides_month_help": ("apri la vista mensile: una riga per le maree di ogni giorno (v passa "
                         "da una vista all’altra)"),
    "tides_year_help": ("apri la vista annuale: escursioni giornaliere previste ed estremi "
                        "misurati, dove disponibili; richiede una fonte con previsioni per tutto "
                        "l’anno"),
    "tides_makeup_help": ("apri su cosa muove la marea: le sue cause nel corso del mese, "
                          "dell’anno e del lungo ciclo della Luna; richiede una fonte con "
                          "previsioni per tutto l’anno"),

    "sunshine_no_text_help": ("nascondi il testo di contorno, mantenendo località e orologio "
                              "(t alterna)"),
    "sunshine_year_help": ("apri la vista annuale: ogni giorno dell’anno come una colonna di "
                           "cielo diurno e notturno (v alterna le viste)"),
    "sunshine_dst_help": ("nella vista annuale, mostra i cambi d’ora come gradini, ogni giorno "
                          "con il proprio scarto da UTC (predefinito: lo scarto di oggi per "
                          "tutto l’anno)"),
    "sunshine_hours_help": ("{choices}\nScandisci il giorno secondo le ore di una tradizione. "
                            "Gli orari di preghiera secondo una convenzione o una scuola, come "
                            "islamic-mwl, sono elencati in 'linecast hours --help'. Predefinito: "
                            "quelle della tua lingua, se ce ne sono; 'linecast hours' ne salva "
                            "uno"),

    "moon_no_text_help": "nascondi il testo della vista disco (t alterna; calendario invariato)",
    "moon_month_help": ("apri la vista mensile: un calendario delle fasi del mese (v alterna le "
                        "viste)"),
    "moon_calendar_help": ("{choices}\nAggiungi un calendario tradizionale e le sue feste, o "
                           "l’Old Farmer's Almanac. Predefinito: il calendario della tua lingua, "
                           "se esiste; 'linecast calendar' ne salva uno"),
    "moon_week_start_help": ("il giorno con cui si apre la settimana nella vista mensile. "
                             "Predefinito: quello dei calendari del tuo paese; 'linecast week' "
                             "ne salva uno"),

    "sky_facing_help": ("dove guardare: un punto cardinale (N, NE, E, …) o una direzione in "
                        "gradi (predefinito: la Luna se è sorta, altrimenti un pianeta luminoso, "
                        "altrimenti sud)"),
    "sky_at_help": ("apri su un oggetto del cielo per nome o identificativo di catalogo (Vega, "
                    "Giove, Orione, M31), inquadrato per intero"),
    "sky_fov_help": ("quanti gradi di cielo da un lato all’altro dello schermo, da 6 a 236 "
                     "(predefinito 110; zoom dal vivo con + e -)"),
    "sky_culture_help": ("{choices}\nDisegna le costellazioni e i nomi delle stelle di un’altra "
                         "tradizione al posto di quelli dell’UAI; c le scorre dal vivo. "
                         "Predefinito: il cielo della tua lingua, se esiste; 'linecast culture' "
                         "ne salva uno"),

    "radar_metric_help": ("unità metriche: Celsius, km/h (m/s nelle lingue che lo usano), "
                          "chilometri"),
    "radar_imperial_help": "unità imperiali: Fahrenheit, mph, miglia",
    "radar_zoom_help": "gradi di latitudine mostrati dall’alto in basso (predefinito 6)",
    "radar_theme_help": ("{choices}\nLa scala di colori di pioggia e neve; t ne sceglie una dal "
                         "vivo. Predefinito: terminal, una scala ricavata dalla tavolozza del "
                         "tuo terminale"),
    "radar_layer_help": ("{choices}\nCosa mostra la mappa: pioggia e neve dal radar, o il "
                         "mosaico satellitare orario delle nuvole; S passa dall’uno all’altro "
                         "dal vivo. Predefinito: radar"),
    "radar_layers_help": ("{choices}\nIn aggiunta: la temperatura come tinta e il vento come "
                          "frecce; 1 e 2 li attivano dal vivo. Predefinito: nessuno"),
    "radar_source_help": ("librewxr, rainviewer o iem (NEXRAD, solo USA): una sola fonte per i "
                          "fotogrammi, invece di quella scelta per il luogo, per confrontare ciò "
                          "che mostra ciascuna"),

    "maps_metric_help": "unità metriche: chilometri e metri",
    "maps_imperial_help": "unità imperiali: miglia e piedi",
    "maps_no_text_help": "nascondi intestazione e piè di pagina (t alterna; f gestisce le etichette)",
    "maps_zoom_help": ("gradi di latitudine mostrati dall’alto in basso (predefinito 0.05 nella "
                       "vista stradale, 4 nel rilievo)"),
    # The choices' names added, since the Italian words are not them
    "maps_view_help": ("street (mappa stradale), terrain (rilievo) o now: il globo in rilievo "
                       "con luce del giorno e nuvole, in lenta rotazione, con testo ed etichette "
                       "nascosti (t, f, spazio li alternano). Predefinito: street"),
    "maps_to_help": "percorso verso un luogo o 'lat,lng' dalla partenza",
    "maps_from_help": "percorso da un luogo o 'lat,lng' (predefinito: la tua posizione)",
    "maps_profile_help": "{choices}: come percorrere l’itinerario (predefinito car)",

    "completion_description": ("Stampa uno script di completamento per la shell, che copre ogni "
                               "comando, ogni opzione e i nomi brevi"),
    "completion_epilog": ("Bash e zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: salva lo script in "
                          "~/.config/nushell/completions e caricalo con `use` da config.nu; "
                          "copre i nomi brevi creati fino a quel momento da `linecast link`."),
    "completion_shell_help": "bash, zsh, fish o nu (nushell)",
    "completion_unknown_shell": "linecast completion: shell sconosciuta '{shell}'",
    "completion_shells": "Valori possibili: {shells}",

    "link_description": "Crea (o rimuovi) i comandi brevi come collegamenti a linecast",
    "link_dir_help": "dove mettere i collegamenti (predefinito: accanto a linecast)",
    "link_remove_help": "rimuovi i collegamenti creati da questo comando",
    "link_in": "in {directory}:",
    "link_linked": "{name}: collegato a linecast",
    "link_copied": "{name}: copia di linecast creata",
    "link_kept": "già collegati: {names}",
    "link_refused": ("{name}: qui c’è già installato qualcos’altro, lasciato com’è (usa invece "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} non è nel tuo PATH.",
    "link_removed": "rimossi: {names}",
    "link_none_removed": "niente da rimuovere",
    "link_not_ours": "{name}: non è un collegamento a linecast, lasciato com’è",
    "link_no_binary": ("linecast link richiede l’eseguibile linecast installato; eseguilo come "
                       "`linecast link`, non tramite python -m."),
    "link_not_a_directory": "{directory} non è una directory.",
    "link_cannot_write": ("Impossibile scrivere in {directory}: {reason}. --dir mette i "
                          "collegamenti in una tua directory presente nel PATH, come "
                          "~/.local/bin."),

    "unknown_command": "linecast: comando sconosciuto '{command}'",
    "did_you_mean": "Forse intendevi '{command}'?",
    "run_help": "Esegui 'linecast --help' per l’uso.",
    "place_not_found": "Nessuna località corrisponde a \"{query}\".",
    "place_off_planet": ("\"{query}\" non è sul pianeta: la latitudine va da -90 a 90, e la "
                         "longitudine da -180 a 180."),
    "search_failed": "Ricerca non riuscita: {error}",
    "location_unknown": "Impossibile determinare la località.",
    "weather_unavailable": "Impossibile recuperare i dati meteo.",
    "search_usage_flag": "Utilizzo: {prog} --location LAT,LNG",
    "search_usage_or": "  oppure: linecast location set LAT,LNG",
    "search_usage": "Utilizzo: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: profilo '{profile}' non valido — scegli {choices}",
    "maps_geocoder_unreachable": "maps: impossibile raggiungere un servizio di geocodifica per {flag}",
    "radar_unknown_theme": "Tema radar sconosciuto \"{theme}\". Temi: {themes}.",
    "radar_unknown_layers": "Livello radar sconosciuto in \"{layers}\". Livelli: temp, wind.",
    "radar_unknown_layer": "Livello radar sconosciuto. Livelli: radar, satellite.",
    "radar_unknown_source": "Fonte radar sconosciuta. Fonti: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "non è una direzione: {text}",
    "sky_not_found": "nel cielo non c’è niente che si chiami {name}",
    "sky_not_found_near": "nel cielo non c’è niente che si chiami {name}; forse intendevi {near}?",
    "tides_no_station_matching": ("Nessuna stazione corrisponde a \"{query}\". Prova `linecast "
                                  "tides --nearby` per elencare le stazioni più vicine."),
    "tides_location_unknown": ("Impossibile determinare la località per cercare una stazione di "
                               "marea."),
    "tides_no_station": ("Nessuna stazione di marea entro 100 miglia nautiche, e il modello "
                         "globale delle maree non copre questa zona (entroterra?)."),
    "tides_no_station_try": ("Prova `linecast tides --nearby` per elencare le stazioni più "
                             "vicine, o `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Per coprire più stazioni, imposta LINECAST_TIDECHECK_KEY (gratis su "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} non è disponibile per {station}: questa fonte non ha "
                               "previsioni per tutto l’anno; prova --month"),
    "tides_nearest": "Stazioni di marea più vicine:",
    "tides_more_stations": "... e altre {n}",
    "tides_more_stations_one": "... e {n} altra",
    "tides_station_hint": "Usa `linecast tides --station <id or name>` per vederne una.",
    "unit_km": "km",
    "unit_mi": "mi",
    "tidecheck_used": "TideCheck: {used} su {limit} richieste gratuite usate oggi (UTC)",
    "tidecheck_spent": ("TideCheck: usate tutte le {limit} richieste gratuite di oggi (UTC); "
                        "solo risultati in cache fino all’azzeramento"),
    "tidecheck_sent": "TideCheck: {used} richieste inviate oggi (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} richiesta inviata oggi (UTC)",

    "doctor_description": ("Mostra dove linecast tiene i suoi file, cosa vede del terminale e "
                           "quali fornitori rispondono"),
    "doctor_offline_help": "salta le verifiche dei fornitori",
    "doctor_json_help": "lo stesso rapporto come un unico oggetto JSON, per le segnalazioni di bug",

    "setting_fixed": "fissato",
    "setting_overridden": "L’impostazione salvata ({saved}) è sostituita da {source}.",
    "setting_run_to_fix": "Esegui {commands} per fissarla.",
    "setting_run_to_fix_one": "Esegui {commands} per fissarne uno.",
    "setting_run_auto_default": "Esegui '{command}' per tornare all’impostazione predefinita.",
    "setting_run_auto_again": "Esegui '{command}' per seguire di nuovo la lingua.",
    "setting_run_auto_instead": "Esegui '{command}' per seguire invece la lingua.",
    "setting_help_show": "mostra l’impostazione {name} attuale (predefinito)",
    "setting_help_auto_language": "cancella l’impostazione salvata e segui la lingua",
    "config_unsaved": "Impossibile salvare le impostazioni in {path}: {reason}",
    "config_unreadable": ("il file non è leggibile ({error}); correggilo o rimuovilo, poi "
                          "riprova"),
    "config_not_object": ("il file non contiene un oggetto JSON; correggilo o rimuovilo, poi "
                          "riprova"),

    "location_description": ("Mostra o imposta una località fissa al posto della "
                             "geolocalizzazione IP"),
    "location_help_set": "salva una località fissa",
    "location_help_place": "nome del luogo o 'lat,lng'",
    "location_help_auto": "cancella la località fissa e usa la geolocalizzazione IP",
    "location_help_search": "elenca i luoghi che corrispondono a una ricerca",
    "location_help_query": "parte del nome di un luogo",
    "location_auto_tag": "auto (geolocalizzazione IP)",
    "location_run_auto": "Esegui 'linecast location auto' per tornare alla geolocalizzazione IP.",
    "location_set": "Località impostata: {label} ({latlng})",
    "location_auto": "Località impostata su auto (geolocalizzazione IP)",

    "language_description": "Mostra o imposta la lingua di linecast",
    "language_help_action": ("mostra la lingua attuale (predefinito), salva un codice di lingua, "
                             "o auto per seguire la lingua del terminale"),
    "language_epilog": ("Lingue: {codes}; varianti regionali: {variants}. Funziona anche il nome "
                        "di una locale (zh-TW è zh-Hant, pt_BR è pt), e un altro codice di due "
                        "lettere viene tenuto per i fornitori che pubblicano in quella lingua "
                        "(le allerte dell’India, per esempio), mentre il resto rimane in "
                        "inglese."),
    "language_invalid": "'{value}' non è un codice di lingua; scegli tra {codes}",
    "language_unspoken": ("non è una lingua di linecast, quindi inglese tranne dove un fornitore "
                          "la offre"),
    "language_default": "predefinita",
    "language_pick": "Esegui 'linecast language <code>' per sceglierne una tra:",
    "language_variants": "o una variante regionale:",
    "language_run_auto": "Esegui 'linecast language auto' per seguire la lingua del terminale.",
    "language_set": "Lingua impostata su {code} ({name})",
    "language_auto_locale": "Lingua impostata su auto ({code} {name}, da {source})",
    "language_auto_english": "Lingua impostata su auto (inglese)",

    "units_description": "Mostra o imposta le unità di misura preferite",
    "units_help_metric": "Celsius, km/h (m/s in alcune lingue), mm e metri ovunque",
    "units_help_imperial": "Fahrenheit, mph, pollici e piedi ovunque",
    "units_help_auto": "cancella le unità salvate e usa quelle del tuo paese",
    "units_auto_unknown": "auto: paese sconosciuto, quindi metric",
    "units_set_metric": "Unità impostate su metric (Celsius, km/h o m/s, mm, metri)",
    "units_set_imperial": "Unità impostate su imperial (Fahrenheit, mph, pollici, piedi)",
    "units_auto": "Unità impostate su auto (metric; imperial negli Stati Uniti)",

    "wind_description": "Mostra o imposta l’unità della velocità del vento in weather e radar",
    "wind_help_kmh": "chilometri orari, a prescindere dalle altre unità",
    "wind_help_ms": "metri al secondo, a prescindere dalle altre unità",
    "wind_help_mph": "miglia orarie, a prescindere dalle altre unità",
    "wind_help_kn": "nodi, a prescindere dalle altre unità",
    "wind_help_auto": "cancella l’unità del vento salvata e segui le unità e la lingua",
    "wind_auto_tag": "auto: unità {units}, {code}",
    "wind_set": "Velocità del vento impostata su {unit}",
    "wind_auto": "Velocità del vento impostata su auto (segue le unità e la lingua)",

    "clock_description": "Mostra o imposta il formato dell’orologio preferito (12 o 24 ore)",
    "clock_help_12": "orologio a 12 ore ovunque",
    "clock_help_24": "orologio a 24 ore ovunque",
    "clock_help_auto": "cancella l’orologio salvato e usa quello del tuo paese",
    "clock_value": "{n} ore",
    "clock_auto_unknown": "auto: paese sconosciuto, quindi 24 ore",
    "clock_set": "Orologio impostato su {n} ore",
    "clock_auto": "Orologio impostato su auto (segue il paese)",

    "week_description": ("Mostra o imposta il giorno d’inizio della settimana nella vista "
                         "mensile della Luna"),
    "week_help_monday": "inizia la settimana di lunedì ovunque",
    "week_help_sunday": "inizia la settimana di domenica ovunque",
    "week_help_saturday": "inizia la settimana di sabato ovunque",
    "week_help_auto": "cancella l’impostazione salvata e usa quella del tuo paese",
    "week_auto_unknown": "auto: paese sconosciuto, quindi monday",
    "week_set": "Inizio della settimana impostato su {week}",
    "week_auto": "Inizio della settimana impostato su auto (segue il paese)",

    "dewpoint_description": "Mostra o imposta la linea del punto di rugiada sul grafico orario",
    "dewpoint_help_off": "nessuna linea del punto di rugiada sul grafico orario",
    "dewpoint_help_on": ("il punto di rugiada in una linea tenue dietro la curva oraria della "
                         "temperatura"),
    "dewpoint_help_auto": "cancella il valore salvato (off per impostazione predefinita)",
    "dewpoint_set": "Linea del punto di rugiada impostata su {value}",
    "dewpoint_auto": ("Linea del punto di rugiada impostata su auto (off per impostazione "
                      "predefinita)"),

    "dates_description": "Mostra o imposta il calendario in cui sono scritte le date",
    "dates_help_gregorian": "date gregoriane in tutte le lingue",
    "dates_help_solar_hijri": ("date del calendario persiano (Egira solare), il calendario "
                               "civile dell’Iran, in tutte le lingue"),
    "dates_auto_tag": "auto: solar-hijri con --lang fa, altrimenti gregorian",
    "dates_set": "Date impostate sul calendario {choice} in tutte le lingue",
    "dates_auto": "Date impostate su auto (solar-hijri con --lang fa, altrimenti gregorian)",

    "digits_description": "Mostra o imposta le cifre in cui sono scritti i numeri",
    "digits_help_latin": "0-9 in tutte le lingue",
    "digits_help_native": ("le cifre proprie della lingua (۰-۹ in persiano); nessun effetto "
                           "sulle lingue che non ne hanno"),
    "digits_auto_tag": "auto: le cifre proprie della lingua dove esistono, altrimenti 0-9",
    "digits_set_latin": "Cifre impostate su 0-9 in tutte le lingue",
    "digits_set_native": "Cifre impostate su quelle di ogni lingua, dove esistono",
    "digits_auto": ("Cifre impostate su auto (le cifre proprie della lingua dove esistono, "
                    "altrimenti 0-9)"),

    "icons_description": "Mostra o imposta il set di icone preferito",
    "icons_help_nerd": "glifi Nerd Font ovunque (il tuo font deve essere un Nerd Font)",
    "icons_help_emoji": "emoji standard ovunque",
    "icons_help_plain": "Unicode semplice ovunque",
    "icons_help_auto": "cancella le icone salvate e rilevale dal terminale",
    "icons_detected": "Rilevate dal terminale; l’output inviato in una pipe è sempre plain.",
    "icons_set_nerd": "Icone impostate su nerd (glifi Nerd Font)",
    "icons_set_emoji": "Icone impostate su emoji (emoji standard)",
    "icons_set_plain": "Icone impostate su plain (Unicode semplice)",
    "icons_auto": "Icone impostate su auto (rilevate dal terminale)",

    "calendar_description": "Mostra o imposta il calendario tradizionale che segue la Luna",
    "calendar_help_chinese": "农历 — mesi a partire dai noviluni a UTC+8",
    "calendar_help_japanese": "旧暦 — le stesse regole a UTC+9",
    "calendar_help_korean": "음력 — le stesse regole a UTC+9",
    "calendar_help_vietnamese": "âm lịch — le stesse regole a UTC+7",
    "calendar_help_thai": "จันทรคติไทย — l’aritmetica Suriyayart, con i วันพระ e le feste",
    "calendar_help_hawaiian": ("Kaulana Mahina — notti contate dalla prima falce di luna visibile "
                               "sulle Hawaii"),
    "calendar_help_samoan": ("Samoa Americane — notti contate dalla prima falce di luna visibile "
                             "su Pago Pago"),
    "calendar_help_chamorro": ("Guam — notti contate dalla prima falce di luna visibile su "
                               "Hagåtña"),
    "calendar_help_refaluwasch": ("Isole Marianne Settentrionali — le stesse notti, con i nomi "
                                  "CHamoru e Refaluwasch insieme"),
    "calendar_help_islamic": ("Umm al-Qura — la data dell’Egira secondo la regola civile "
                              "dell’Arabia Saudita, con il Ramadan, le due feste dell’Id e le "
                              "altre ricorrenze"),
    "calendar_help_hebrew": ("Ebraico — la data secondo il calendario fisso, con Rosh haShana, "
                             "Pesach e le altre feste"),
    "calendar_help_icelandic": ("Misseristal — le settimane d’estate e d’inverno dell’antico "
                                "calendario islandese, i suoi mesi da Harpa a Einmánuður, e i "
                                "suoi giorni e lune con un nome"),
    "calendar_help_almanac": ("Old Farmer's Almanac — giardinaggio secondo la Luna e periodi "
                              "solunari"),
    "calendar_help_none": "nessuna riga di calendario, qualunque sia la lingua",
    "calendar_help_auto": "cancella il calendario salvato e segui la lingua",
    "calendar_natural": ("chinese con --lang zh, japanese con ja, korean con ko, vietnamese con "
                         "vi, thai con th, islamic con fa, ar o ur, hebrew con he, icelandic con is; "
                         "altrimenti none"),
    "calendar_set_none": ("Calendario disattivato; il pannello della Luna mantiene solo le righe "
                          "della fase"),
    "calendar_set_lunisolar": ("Calendario impostato su {choice}: la Luna mostra la data lunare, "
                               "il termine solare e la prossima festa in tutte le lingue"),
    "calendar_set_hawaiian": ("Calendario impostato su {choice}: la Luna dà un nome a ogni notte "
                              "— i pō mahina, il loro anahulu e il loro consiglio — in tutte le "
                              "lingue"),
    "calendar_set_samoan": ("Calendario impostato su {choice}: la Luna dà un nome a ogni notte "
                            "secondo il calendario lunare delle Samoa Americane — da Masina Fou "
                            "a Masina Maunā — in tutte le lingue"),
    "calendar_set_chamorro": ("Calendario impostato su {choice}: la Luna dà un nome a ogni notte "
                              "secondo il calendario lunare di Guam — da Sinahen Håcha a Sinahi — "
                              "in tutte le lingue"),
    "calendar_set_refaluwasch": ("Calendario impostato su {choice}: la Luna dà un nome a ogni "
                                 "notte secondo il calendario lunare delle Isole Marianne "
                                 "Settentrionali, il nome CHamoru con accanto quello "
                                 "Refaluwasch, in tutte le lingue"),
    "calendar_set_islamic": ("Calendario impostato su {choice}: la Luna mostra la data dell’Egira "
                             "secondo il calendario Umm al-Qura, il mese successivo e la "
                             "prossima ricorrenza in tutte le lingue"),
    "calendar_set_hebrew": ("Calendario impostato su {choice}: la Luna mostra la data ebraica, il "
                            "mese successivo e la prossima festa in tutte le lingue"),
    "calendar_set_icelandic": ("Calendario impostato su {choice}: la Luna mostra la settimana "
                               "d’estate o d’inverno, il mese, e i giorni e le lune con un nome "
                               "dell’antico calendario islandese in tutte le lingue"),
    "calendar_set_thai": ("Calendario impostato su {choice}: la Luna mostra la data lunare, il "
                          "prossimo วันพระ e la prossima festa in tutte le lingue"),
    "calendar_set_almanac": ("Calendario impostato su {choice}: la Luna mostra la regola di "
                             "giardinaggio dell’Old Farmer's Almanac e i periodi solunari del "
                             "giorno in tutte le lingue"),
    "calendar_auto": ("Calendario impostato su auto (chinese con --lang zh, japanese con ja, "
                      "korean con ko, vietnamese con vi, thai con th, islamic con fa, ar o ur, "
                      "hebrew con he, icelandic con is; altrimenti none)"),

    "hours_description": "Mostra o imposta il sistema di ore con cui sunshine scandisce il giorno",
    "hours_help_halachic": ("gli zmanim secondo il Gr\"a: dodici ore dall’alba al tramonto, con i "
                            "momenti del giorno"),
    "hours_help_halachic_mga": ("gli zmanim secondo il Magen Avraham: da alot a tzeit, "
                                "settantadue minuti prima e dopo"),
    "hours_help_roman": "dodici horae di giorno, quattro vigiliae di notte",
    "hours_help_japanese": "不定時法 — sei koku di giorno e sei di notte, secondo le campane di Edo",
    "hours_help_islamic": ("gli orari di preghiera, da Fajr a Isha, secondo la convenzione del "
                           "paese, e il digiuno nel Ramadan"),
    "hours_help_islamic_hanafi": "lo stesso, con l’Asr hanafita",
    "hours_help_islamic_shafii": "lo stesso, con l’Asr sciafeita",
    "hours_help_method": "la convenzione {name}",
    "hours_help_swahili": ("ora swahili: saa 1 asubuhi alle sette del mattino, saa 1 usiku alle "
                           "sette di sera"),
    "hours_help_none": "nessuna ora, qualunque sia la lingua",
    "hours_help_auto": "cancella le ore salvate e segui la lingua",
    "hours_natural": "swahili con --lang sw, altrimenti none",
    "hours_run_to_choose": "Esegui {commands} per scandire il giorno secondo uno di essi.",
    "hours_run_auto": "Esegui '{command}' per cancellare l’impostazione.",
    "hours_set_none": "Ore disattivate; sunshine mantiene l’ora civile",
    "hours_set_halachic": ("Ore impostate su {choice}: sunshine scandisce il giorno secondo gli "
                           "zmanim del Gr\"a: dodici ore dall’alba al tramonto, e i momenti del "
                           "giorno da alot a tzeit"),
    "hours_set_halachic_mga": ("Ore impostate su {choice}: sunshine scandisce il giorno secondo "
                               "gli zmanim del Magen Avraham: dodici ore da alot a tzeit, "
                               "settantadue minuti prima dell’alba e dopo il tramonto"),
    "hours_set_roman": ("Ore impostate su {choice}: sunshine scandisce il giorno nelle dodici "
                        "horae del giorno e nelle quattro vigiliae della notte"),
    "hours_set_japanese": ("Ore impostate su {choice}: sunshine scandisce il giorno nei sei koku "
                           "del giorno e della notte, da 明六つ a 暮六つ, come li battevano le "
                           "campane di Edo"),
    "hours_set_islamic": ("Ore impostate su {choice}: sunshine scandisce il giorno secondo gli "
                          "orari di preghiera, da Fajr a Isha, con la convenzione del paese, e "
                          "il digiuno nel Ramadan"),
    "hours_set_swahili": ("Ore impostate su {choice}: sunshine scandisce il giorno nell’ora "
                          "swahili: dodici ore dalle sei del mattino e dodici dalle sei di sera, "
                          "saa 1 asubuhi alle sette"),
    "hours_set_islamic_hanafi": ("Ore impostate su {choice}: sunshine scandisce il giorno secondo "
                                 "gli orari di preghiera, con l’Asr più tardo della scuola "
                                 "hanafita"),
    "hours_set_islamic_shafii": ("Ore impostate su {choice}: sunshine scandisce il giorno secondo "
                                 "gli orari di preghiera, con l’Asr della scuola sciafeita, "
                                 "qualunque sia il paese"),
    "hours_set_method": ("Ore impostate su {choice}: sunshine scandisce il giorno secondo gli "
                         "orari di preghiera della convenzione {name}, qualunque sia il paese"),
    "hours_auto": "Ore impostate su auto (swahili con --lang sw, altrimenti none)",

    "culture_description": ("Mostra o imposta la tradizione del cielo che disegna il comando "
                            "sky: di chi sono le costellazioni e i nomi delle stelle che usa"),
    "culture_help_none": "il cielo dell’UAI, qualunque sia la lingua",
    "culture_help_auto": "cancella la tradizione salvata e segui la lingua",
    "culture_natural": "chinese con --lang zh; altrimenti il cielo dell’UAI",
    "culture_run_to_fix": ("Esegui 'linecast culture NAME' per fissarne una; 'linecast culture "
                           "--help' le elenca."),
    "culture_set_none": ("Tradizione disattivata; il cielo mantiene le costellazioni e i nomi "
                         "dell’UAI"),
    # The title in brackets, where it reads as it stands
    "culture_set": ("Tradizione impostata su {choice} ({title}): il cielo disegna le sue "
                    "costellazioni e i nomi delle sue stelle in tutte le lingue"),
    "culture_auto": "Tradizione impostata su auto (chinese con --lang zh; altrimenti il cielo dell’UAI)",
}


DOCTOR = {
    "paths": "percorsi",
    "terminal": "terminale",
    "preferences": "preferenze",
    "environment": "ambiente",
    "providers": "fornitori",
    "version": "versione",
    "platform": "piattaforma",
    "install": "installazione",
    "settings": "impostazioni",
    "cache": "cache",
    "map_tiles": "tessere mappa",
    "color": "colori",
    "size": "dimensioni",
    "icons": "icone",
    "glyph_check": "prova glifi",
    "glyph_width": "larghezza glifi",
    "theme": "tema",
    "right_to_left": "da destra a sinistra",
    "script_check": "prova scritture",
    "units": "unità",
    "wind": "vento",
    "clock": "orologio",
    "dewpoint": "punto di rugiada",
    "week": "settimana",
    "dates": "date",
    "digits": "cifre",
    "location": "località",
    "language": "lingua",
    "calendar": "calendario",
    "culture": "tradizione",
    "hours": "ore",
    "install_temporary": "temporanea (get.sh); `pip install linecast` per tenerla",
    "settings_exists": "esiste; {keys}",
    "settings_ignored": "{name} (ignorata)",
    "settings_no_keys": "nessuna chiave",
    "not_created": "non ancora creato",
    "cache_exists": "esiste; {count} file, {size}",
    "more_than": "più di {count}",
    "cache_writable": "scrivibile",
    "cache_not_writable": "NON scrivibile ({reason})",
    "map_tiles_size": "{size} di questi (limite {cap}, ripulita all’avvio di maps)",
    "cache_legacy": ("la posizione precedente; ~/Library/Caches/linecast subentra quando questa "
                     "viene rimossa"),
    "size_unknown": "sconosciute (non è un terminale)",
    "unset": "non impostata",
    # Agrees with the row's "località"
    "set": "impostata",
    "not_tty": "stdout non è un tty",
    "theme_classic": "tavolozza fissa (--classic-colors)",
    "theme_probed": "tavolozza del terminale (rilevata)",
    "theme_not_tty": "tavolozza fissa (non rilevata: stdout non è un tty)",
    "theme_no_answer": "tavolozza fissa (il terminale non ha risposto alla richiesta)",
    "theme_tmux": ("dentro {name}; l’inoltro della tavolozza del terminale richiede tmux 3.6 o "
                   "successivo"),
    "icons_nerd": "nerd font (questo terminale include i glifi)",
    "icons_emoji": ("emoji (terminale interattivo; esegui 'linecast icons nerd' se il tuo font è "
                    "un Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout non è un tty)",
    "icons_plain_console": ("plain (non risulta che questa console mostri le emoji; 'linecast "
                            "icons' sceglie un set)"),
    "glyphs_measured": "risposte di questo terminale",
    "glyphs_assumed": "presunte; il terminale non ha risposto alla richiesta",
    "bidi_off": "non ordinato (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("il terminale (LINECAST_BIDI=terminal) ordina ogni segmento e unisce le "
                          "lettere, mentre linecast impagina"),
    "bidi_terminal_known": ("{terminal} ordina ogni segmento e unisce le lettere, mentre linecast "
                            "impagina"),
    "bidi_misplaces": ("{terminal} disegna troppo a destra ciò che segue un testo da destra a "
                       "sinistra, e linecast non può correggerlo: per persiano, arabo o ebraico, "
                       "usa un altro terminale"),
    "bidi_reads_backwards": ("se persiano, arabo o ebraico si leggono al contrario, il rendering "
                             "bidi del terminale è disattivato: imposta LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast ordina e unisce le lettere, e chiede al terminale di disegnarle "
                      "così come le invia"),
    "bidi_tmux": ("dentro tmux la richiesta raggiunge il terminale esterno solo con 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "maree {units} ({source})",
    "location_auto": "auto (geolocalizzazione IP)",
    "nothing_set": "niente impostato",
    "providers_skipped": "saltati (--offline)",
}
