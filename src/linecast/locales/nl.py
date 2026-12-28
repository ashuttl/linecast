"""Dutch.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Nederlands"


SETTINGS = {
    "decimal": ",",
}


DAY_NAMES = ["ma", "di", "wo", "do", "vr", "za", "zo"]


FULL_DAY_NAMES = ["maandag", "dinsdag", "woensdag", "donderdag", "vrijdag", "zaterdag", "zondag"]


MONTHS = ["jan", "feb", "mrt", "apr", "mei", "jun",
          "jul", "aug", "sep", "okt", "nov", "dec"]
FULL_MONTHS = ["januari", "februari", "maart", "april", "mei", "juni",
               "juli", "augustus", "september", "oktober", "november", "december"]


# Dutch Wikipedia's transliterations (Iraanse kalender), which are
# English's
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


MOON_PHASES = ["Nieuwe maan", "Wassende sikkel", "Eerste kwartier", "Wassende maan",
               "Volle maan", "Afnemende maan", "Laatste kwartier", "Afnemende sikkel"]


HELP = {
    "settings": "instellingen",
    "save_settings": "Wijzigingen opslaan",
    "unsaved": "niet opgeslagen",
    "saved": "opgeslagen",
    "settings_saved": "Opgeslagen als standaard.",
    "hint_colors": "kleuren",
    "hint_mode": "modus",
    "hint_view": "weergave wisselen",
    "weather_views": "verwachting / maand / jaar",
    "month_colors": "temperatuur / afwijking van gemiddelde",
    "history_refresh": "uurhistorie vernieuwen",
    "hint_help": "help",
    "key_wheel": "wiel",
    "key_space": "spatie",
    "key_hover": "aanwijzen",
    "key_click": "klik",
    "key_drag": "slepen",
    "key_enter": "enter",
    "forecast": "verwachting doorlopen",
    "now": "terug naar nu",
    "alert": "waarschuwing lezen",
    "radar_hover": "waarschuwingen, temperatuur en wind lezen",
    "browser": "waarschuwing in browser openen",
    "refresh": "verwachting vernieuwen",
    "time30": "tijd met 30 minuten verschuiven",
    "time15": "tijd met 15 minuten verschuiven",
    "year": "dag- / jaarweergave",
    "bar_colors": "balkkleuren",
    "sun_times": "zonsopkomst en zonsondergang",
    "turn_moon": "maan draaien",
    "hide_text": "tekst verbergen / tonen",
    "calendar": "schijf / kalender",
    "months": "maand verschuiven",
    "years": "jaar verschuiven",
    "days": "dag verschuiven",
    "ends": "begin / einde",
    "tide_views": "dag- / maand- / jaarweergave / samenstelling",
    "tide_views_no_year": "dag- / maandweergave",
    "tide_times": "waterstand op dat uur",
    "moon_times": "fase en opkomst / ondergang",
    "day": "dag in maanweergave openen",
    "look": "rondkijken",
    "target": "naar object; nogmaals naar opkomst",
    "figures": "sterrenbeeldfiguren / namen",
    "cultures": "hemeltradities",
    "calendars": "traditionele kalenders",
    "play_time": "tijd: uur / dag / week per seconde",
    "compass": "kijk N, NO, O, ZO, Z, ZW, W, NW",
    "zenith": "recht omhoog kijken",
    "moon": "naar de maan kijken als die op is",
    "frames": "beelden stappen en pauzeren",
    "play": "afspelen / pauze (terug naar nu)",
    "temperature": "temperatuurlaag",
    "wind": "windlaag",
    "alerts": "waarschuwingslaag",
    "theme": "thema kiezen",
    "satellite": "radar / satelliet",
    "help_title": "toetsen",
    "help_close": "esc sluiten",
    "help_pan": "verschuiven",
    "help_hover": "benoemen",
    "help_zoom": "zoom",
    "help_search": "zoeken",
    "help_keys": "deze lijst",
    "help_quit": "stoppen",
}


WEATHER = {
    "month_temperature": "Temperatuur per uur",
    "month_departure": "Afwijking van het uurgemiddelde over {span}",
    "month_from_average": "{value} t.o.v. gemiddelde",
    "month_at_average": "gemiddelde",
    "month_estimate": "Recente modelschatting",
    "month_repeat": "Herhaald uur: gemiddelde van beide metingen",
    "month_small": "Deze weergave vereist minstens {cols} kolommen en {rows} rijen.",
    "month_loading": "Uurhistorie laden…",
    "month_unavailable": "Uurhistorie niet beschikbaar.",
    "month_partial": "Een deel van de uurhistorie is niet beschikbaar.",
    "month_average": "Gemiddelde: hetzelfde uur, datums binnen zeven dagen, tien jaar.",
    "month_rows": "Twee dagen per rij in lage terminals; wijs aan om beide te lezen.",
    "month_missing": "Ontbrekende uren blijven leeg; herhaalde uren worden gemiddeld.",
    "month_extremes": "Rechterkolom: laagste en hoogste uurwaarden per rij.",
    "today": "vandaag",
    "today_short": "van",
    "forecast_stale": "Deze verwachting is van {day}; een nieuwere kon niet worden opgehaald.",
    "forecast_stale_at": "Deze verwachting is van {day}; een nieuwere kon om {time} niet worden opgehaald.",
    "forecast_fetching": "Nieuwere verwachting ophalen…",
    "alerts_unavailable": "Waarschuwingen konden niet worden opgehaald.",
    "alerts_stale": "Waarschuwingen van {when}; nieuwere konden niet worden opgehaald.",
    "retry_run": "Voer opnieuw uit om het nog eens te proberen.",
    "retry_key": "Druk op r om het opnieuw te proberen.",
    "credit_forecast": "Weerdata van {source}",
    "credit_alerts": "Waarschuwingen van {source}",
    "credit_current": "Actueel weer van {source}",
    "credit_observed": "Waargenomen om {time} op {place}, {distance} verderop",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "unit_kmh": "km/u",
    "feels": "voelt",
    "wind": "Wind",
    "gusts": "stoten",
    "humidity": "Vochtigheid",
    "chance": "{p} kans",
    "chance_of": "{p} kans op {what}",
    "cloud": "Bewolking {p}",
    "heaviest_around": "zwaarst rond {time}",
    "amount_between": "{amount} tussen {a} en {b}",
    "amount_all_day": "{amount} verspreid over de dag",
    "dew_pt": "Dauwpt",
    "uv": "UV",
    "aqi": "AQI",
    "until": "tot {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "Door de hoge luchtvochtigheid voelt het warmer aan",
    "feels_sun": "In de zon voelt het warmer aan",
    "feels_wind": "Door de wind voelt het kouder aan",
    "feels_dry": "Door de droge lucht voelt het koeler aan",
    "feels_dry_cold": "Door de droge lucht voelt het kouder aan",
    # Comparative line
    "same_temp": "ongeveer even hoog als {ref_day}",
    "bit_warmer": "iets hoger dan {ref_day}",
    "bit_cooler": "iets lager dan {ref_day}",
    "warmer": "hoger dan {ref_day}",
    "cooler": "lager dan {ref_day}",
    "much_warmer": "veel hoger dan {ref_day}",
    "much_cooler": "veel lager dan {ref_day}",
    "today_subj": "Vandaag",
    "tomorrow_subj": "Morgen",
    "yesterday": "gisteren",
    "today_ref": "vandaag",
    "will_be": "{subject} wordt de maximumtemperatuur {comparison}",
    # Precipitation line
    "ending": "Nog {desc}, {time} droog",
    "continuing": "De hele dag {desc}",
    "ending_becoming": "Nog {desc}, {peak_time} {peak}, {time} droog",
    "continuing_becoming": "Eerst {desc}, {peak_time} {peak} voor de rest van de dag",
    "starting": "{time} waarschijnlijk {desc}",
    "starting_becoming": "{time} waarschijnlijk {desc}, {peak_time} {peak}",
    "shortly": "straks",
    "in_about_an_hour": "over ongeveer een uur",
    "in_a_couple_hours": "over een paar uur",
    "around": "rond {time}",
    "around_noon": "rond het middaguur",
    # Tomorrow's hours by the clock, and a span of hours in one day,
    # its "uur" said once: "van 7 tot 10 uur".
    # Noon carries its article, which every slot it fills wants
    "around_tomorrow": "morgen rond {time}",
    "span_hours": "van {from} tot {end}",
    "span_hours_tomorrow": "morgen van {from} tot {end}",
    "noon": "het middaguur",
    "midnight": "middernacht",
    "same_time": "daarbij",
    # After the word for "by": the snow that is down by then
    "same_time_by": "dan",
    "overnight": "vannacht",
    "early_tomorrow_morning": "morgen vroeg",
    "tomorrow_morning": "morgenochtend",
    "tomorrow_afternoon": "morgenmiddag",
    "tomorrow_evening": "morgenavond",
    "on_day": "{day}",
    # Past precip
    "past_precip": "In de afgelopen 24\u00a0uur viel {amt} {ptype}",
    "snow": "sneeuw",
    "rain": "regen",
    "mixed_precip": "gemengde neerslag",
    # Daily precip types
    "Snow": "Sneeuw",
    "Rain": "Regen",
    "Mix": "Gem.",
    # Alert modal hints
    "q_to_close": "q om te sluiten",
    "o_to_open": "o om te openen in browser",
    "scroll": "scrollen",
    "space_to_now": "spatie om terug te keren",
    # Historical comparison
    "hist_near_avg": "dicht bij het gemiddelde",
    "hist_above_avg": "{diff} boven het gemiddelde",
    "hist_below_avg": "{diff} onder het gemiddelde",
    "avg": "gem.",
    "of_water": "{amt} water",
    "degrees": "{n}\u00a0graden",
    "warmer_by": "{diff} hoger dan {ref_day}",
    "cooler_by": "{diff} lager dan {ref_day}",
    "starting_chance": "{time} kans op {desc}",
    "starting_chance_becoming": "{time} kans op {desc}, {peak_time} {peak}",
    "starting_sure": "{time} {desc}",
    "starting_sure_becoming": "{time} {desc}, {peak_time} {peak}",
    "continuing_night": "De hele nacht {desc}",
    "continuing_night_becoming": "Eerst {desc}, {peak_time} {peak} voor de rest van de nacht",
    "more_later": "{time} opnieuw {desc}",
    # The end of rain still to come, said after its start
    "starting_ending": "{sentence}, {time} weer droog",
    # The snowfall on the sentence about the snow; the inch keeps its mark
    "snow_about": "ongeveer {amt}",
    "snow_about_inch": "ongeveer 1″",
    "snow_under_inch": "minder dan 1″",
    "snow_by": "{time} ligt er {amount} sneeuw",
    "snow_first": "Eerst valt er {amount} sneeuw",
    "snow_more_ending": "{sentence}, tot die tijd komt er {amount} bij",
    "snow_more_by": "{sentence}, tot {time} komt er {amount} bij",
    "snow_in_all": "{sentence}, in totaal {amount}",
    "fog_ending": "De mist trekt {time} op",
    "fog_continuing": "De hele dag mist",
    "fog_continuing_night": "De hele nacht mist",
    "fog_starting": "{time} mist",
    "fog_starting_ending": "{time} mist, die {end} optrekt",
    "then_early_morning": "in de vroege ochtend",
    "then_morning": "in de ochtend",
    "then_later_morning": "later in de ochtend",
    "then_afternoon": "in de middag",
    "then_later_afternoon": "later in de middag",
    "then_evening": "in de avond",
    "then_later_evening": "later in de avond",
    "this_morning": "vanochtend",
    "this_afternoon": "vanmiddag",
    "this_evening": "vanavond",
    "tonight": "vannacht",
    "sky_clearing": "Het klaart {time} op",
    "sky_clouding": "Het betrekt {time}",
    "on_full_day": "{day}",
    "rain_next_chance": "{time} kans op {desc}",
    "rain_next_likely": "{time} waarschijnlijk {desc}",
    "rain_next": "{time} {desc}",
    "on_two_days": "{first} en {second}",
    "from_day_to_day": "van {first} tot en met {last}",
    "rain_run_heaviest": "{sentence}, {day} het zwaarst",
    "tomorrow_and_day": "morgen en {second}",
    "from_tomorrow_to_day": "van morgen tot en met {last}",
    "on_tomorrow": "morgen",
    "rain_run_with": "{sentence}, {day} ook {with}",
    "rain_run_then": "{sentence}, {day} dan {with}",
    "rain_run_heaviest_with": "{sentence}, {day} het zwaarst, met {with}",
    "gusts_to": "{time} windstoten tot {speed}",
    "with_gusts": "{sentence}, met windstoten tot {speed}",
    "freeze_tonight": "{time} vorst, tot {temp}",
    "freeze_light": "{time} lichte vorst",
    "feels_ahead_hot": "{time} voelt het aan als {temp}",
    "feels_ahead_hot_humid": "{time} voelt het door de hoge luchtvochtigheid aan als {temp}",
    "feels_ahead_hot_sun": "{time} voelt het in de zon aan als {temp}",
    "feels_ahead_cold": "{time} voelt het aan als {temp}",
    "feels_ahead_cold_wind": "{time} voelt het door de wind aan als {temp}",
    "degrees_one": "{n}\u00a0graad",
    "will_be_then": "De maximumtemperatuur wordt {comparison}",
    "high_up_to": "{time} loopt de temperatuur op tot {temp}",
    "high_only_up_to": "{time} komt de temperatuur niet boven {temp} uit",
    "highs_warmer": "{day} warmer",
    "highs_cooler": "{day} koeler",
    "highs_much_warmer": "{day} veel warmer",
    "highs_much_cooler": "{day} veel koeler",
    "highs_then_cooler": "{change}, {then} weer koeler",
    "highs_then_warmer": "{change}, {then} weer warmer",
    "ending_heavier": "Nog {desc}, {peak_time} heviger, {time} droog",
    "continuing_heavier": "De hele dag {desc}, {peak_time} heviger",
    "continuing_night_heavier": "De hele nacht {desc}, {peak_time} heviger",
    "starting_heavier": "{time} waarschijnlijk {desc}, {peak_time} heviger",
    "starting_chance_heavier": "{time} kans op {desc}, {peak_time} heviger",
    "starting_sure_heavier": "{time} {desc}, {peak_time} heviger",
    "loading": "Laden",
    "alert_unnamed": "Onbekend",
}


CONDITIONS = {
    0: "Helder", 1: "Licht bewolkt", 2: "Half bewolkt", 3: "Geheel bewolkt",
    45: "Mist", 48: "Rijpmist",
    51: "Lichte motregen", 53: "Motregen", 55: "Zware motregen",
    56: "Aanvriezende motregen", 57: "Aanvriezende motregen",
    61: "Lichte regen", 63: "Regen", 65: "Zware regen",
    66: "Aanvriezende regen", 67: "Aanvriezende regen",
    71: "Lichte sneeuw", 73: "Sneeuw", 75: "Zware sneeuw", 77: "Sneeuwkorrels",
    80: "Lichte buien", 81: "Buien", 82: "Zware buien",
    85: "Sneeuwbuien", 86: "Zware sneeuwbuien",
    95: "Onweer", 96: "Onweer", 99: "Onweer",
    "mostly_cloudy": "Zwaar bewolkt",
}


PRECIP = {
    51: "lichte motregen", 53: "motregen", 55: "zware motregen",
    56: "aanvriezende motregen", 57: "aanvriezende motregen",
    61: "lichte regen", 63: "regen", 65: "zware regen",
    66: "aanvriezende regen", 67: "aanvriezende regen",
    71: "lichte sneeuw", 73: "sneeuw", 75: "zware sneeuw", 77: "sneeuwkorrels",
    80: "lichte buien", 81: "buien", 82: "zware buien",
    85: "sneeuwbuien", 86: "zware sneeuwbuien",
    95: "onweer", 96: "onweer", 99: "onweer",
}


LOCATIONS = {
    "locations": "Locaties",
    "add": "Locatie toevoegen",
    "clear": "Recente locaties wissen",
    "loading": "{name} laden…",
    "failed": "Het weer voor {name} kon niet worden geladen. Probeer opnieuw.",
    "save": "{name} als standaard opslaan",
    "saved": "{name} is de standaardlocatie voor alle weergaven.",
    "save_failed": "De standaardlocatie kon niet worden opgeslagen. Probeer opnieuw.",
    "place_failed": "{name} kon niet worden geladen. Probeer opnieuw.",
}


RADAR = {
    "loading": "laden…",
    "hint": "spatie afspelen/pauze · scrollen/←→ stap · +/- zoom · slepen om te verschuiven / wasd · 1 temp · 2 wind · c thema · v satelliet · q stoppen",
    "theme": "thema",
    "now": "nu",
    "near": "{dist} {unit} ten {dir} van {name}",
    "compass": "N NO O ZO Z ZW W NW",
    "forecast": "verwachting",
    "echo_pct": "{pct}% echo",
    "cloud_pct": "{pct}% bewolking",
    "water": "water",
    "radar_unavailable": "radar niet beschikbaar ({err})",
    "credit_model": "Neerslagmodel van {source} (hier geen radar)",
    "no_frames": "geen radarbeelden beschikbaar",
}


MAPS = {
    "hint": "wasd · v weergave · / zoeken · ? help",
    "hint_route": "r route · n wissen",
    "credit_terrain": "Terrein: {source}",
    "credit_lights": "Lichten: {source}",
    "credit_clouds": "Wolken: {source}",
    "credit_lake_depths": "Meerdiepten: {source}",
    "credit_directions": "Routes {source}",
    "unavailable": "terrein niet beschikbaar ({err})",
    "streets_unavailable": "tegels niet beschikbaar ({err})",
    "offline": "geen tegels",
    "mode_terrain": "terrein",
    "mode_street": "stratenplan",
    # The place stands free, after a colon: "boven" would ask for its article
    "sun_over": "zon in het zenit: {place}",
    "search_prompt": "plaatsen zoeken",
    "search_dest_prompt": "bestemming zoeken",
    "search_origin_prompt": "vertrekpunt zoeken",
    "search_hint": "↑↓ kiezen · enter ga · esc sluiten",
    "search_none": "geen resultaten",
    "search_error": "zoeken niet beschikbaar",
    "dir_wait": "berekenen…",
    "dir_none": "geen route",
    "dir_unavailable": "routes niet beschikbaar",
    "profile_car": "met de auto",
    "profile_bike": "met de fiets",
    "profile_foot": "te voet",
    "dir_from": "van",
    "dir_to": "naar",
    "dir_mode": "modus",
    "steps_hint": "↑↓ stap · esc sluiten",
    "help_zoom_pointer": "zoom op de aanwijzer",
    "help_reset": "terug naar start",
    "help_view": "stratenplan · terrein",
    "help_labels": "labels & lijnen",
    "help_sky": "daglicht · wolken",
    "sky_daylight": "daglicht",
    "sky_clouds": "wolken",
    "help_spin": "wereldbol draaien",
    "help_directions": "route",
    "help_origin": "vertrekpunt kiezen",
    "help_profile": "vervoerswijze",
    "poi_airport": "luchthaven",
    "poi_peak": "top",
    "poi_station": "station",
    "poi_hospital": "ziekenhuis",
    "poi_civic": "overheid · school",
    "poi_lodging": "overnachting",
    "poi_notable": "museum · bezienswaardig",
    "poi_worship": "gebedshuis",
    "poi_ferry": "veerboot · haven",
    "poi_other": "plaats",
    "poi_capital": "hoofdstad",
    "hov_motorway": "snelweg",
    "hov_ramp": "oprit",
    "hov_trunk": "autoweg",
    "hov_primary": "hoofdweg",
    "hov_secondary": "secundaire weg",
    "hov_minor": "straat",
    "hov_service": "ventweg",
    "hov_path": "pad",
    "hov_rail": "spoorlijn",
    "hov_transit": "ov-lijn",
    "hov_ferry": "veerpont",
    "hov_river": "rivier",
    "hov_stream": "beek",
    "hov_runway": "startbaan",
    "hov_taxiway": "taxibaan",
    "hov_border": "grens",
    "hov_coast": "kustlijn",
    "hov_water": "water",
    "hov_park": "park",
    "hov_building": "gebouw",
    "hov_urban": "bebouwing",
}


TIDES = {
    "space_to_now": "spatie om terug te keren",
    "waves": "Golven",
    "swell": "Deining",
    "water": "Water",
    "tide_model": "Getijdenmodel van Open-Meteo",
    "model_point": "Getijmodel",
    "station_id": "Station {id}",
    "loading": "Laden",
    "no_tides": "Geen getijvoorspelling voor {name}.",
    "load_failed": "De getijden voor {name} konden niet worden geladen. Probeer opnieuw.",
    "high": "Hoogwater",
    "low": "Laagwater",
    "no_data": "Geen getijgegevens",
    "flood_stage": "overstromingspeil",
    "highest_on": "hoogste stand {h} op {date}",
    "predicted": "voorspeld",
    "measured": "gemeten",
    "modeled": "gemodelleerd",
    "makeup_headline": "Wat het getij hier beweegt",
    "makeup_twice": "Twee keer per dag",
    "makeup_once": "Eén keer per dag",
    "makeup_moon": "De maan",
    "makeup_sun": "De zon",
    "makeup_distance": "Afstand van de maan",
    # The slant of the path, not of the body, which would read as an axis or a tipped crescent
    "makeup_moon_tilt": "Schuine maanbaan",
    "makeup_sun_tilt": "Schuine zonnebaan",
    "makeup_key_size": "Elke hoogte is de helft van het getijverschil door die oorzaak alleen.",
    "makeup_key_gain": "× vergelijkt de hoogte met dezelfde bijdrage in een geïdealiseerde oceaan.",
    "makeup_key_sea": "Vorm en diepte van de zee veranderen hoe groot die bijdrage hier wordt.",
    "makeup_key_phases": "nieuwe, volle maan",
    "makeup_mark_near": "p",
    "makeup_key_near": "maan het dichtstbij",
    "makeup_key_far": "meest noordelijk, zuidelijk",
    "makeup_key_equator": "boven de evenaar",
}


SUNSHINE = {
    "today": "vandaag",
    "in_day": "over {n} dag",
    "in_days": "over {n} dagen",
    "day_ago": "{n} dag geleden",
    "days_ago": "{n} dagen geleden",
    "sky_night": "nacht",
    "sky_astronomical": "astronomische schemering",
    "sky_nautical": "nautische schemering",
    "sky_civil": "burgerlijke schemering",
    "sky_astronomical_dawn": "astronomische ochtendschemering",
    "sky_nautical_dawn": "nautische ochtendschemering",
    "sky_civil_dawn": "burgerlijke ochtendschemering",
    "sky_astronomical_dusk": "astronomische avondschemering",
    "sky_nautical_dusk": "nautische avondschemering",
    "sky_civil_dusk": "burgerlijke avondschemering",
    "sky_day": "dag",
    "midnight_sun": "middernachtzon",
    "polar_night": "poolnacht",
    "solar_noon": "zonnemiddag",
    "sunrise": "zonsopkomst",
    "sunset": "zonsondergang",
}


HOURS = {"night": "nacht", "in_time": "over {dur}", "koku": "1 koku", "fast": "vasten",
         "midnight": "middernacht", "iftar": "iftar",
         "candles": "kaarsen", "candle_lighting": "kaarsen aansteken",
         "koku_half": "{name} ½"}


# The time of day before the bell's count, as in the kanji
EDO_HOURS = {
    "ake_mutsu": "dageraad zes",
    "ake_mutsu_full": "dageraad zes, uur van het Konijn",
    "asa_itsutsu": "ochtend vijf",
    "asa_itsutsu_full": "ochtend vijf, uur van de Draak",
    "asa_yotsu": "ochtend vier",
    "asa_yotsu_full": "ochtend vier, uur van de Slang",
    "hiru_kokonotsu": "middag negen",
    "hiru_kokonotsu_full": "middag negen, uur van het Paard",
    "hiru_yatsu": "dag acht",
    "hiru_yatsu_full": "dag acht, uur van de Geit",
    "yuu_nanatsu": "avond zeven",
    "yuu_nanatsu_full": "avond zeven, uur van de Aap",
    "kure_mutsu": "schemering zes",
    "kure_mutsu_full": "schemering zes, uur van de Haan",
    "yoru_itsutsu": "nacht vijf",
    "yoru_itsutsu_full": "nacht vijf, uur van de Hond",
    "yoru_yotsu": "nacht vier",
    "yoru_yotsu_full": "nacht vier, uur van het Varken",
    "yoru_kokonotsu": "middernacht negen",
    "yoru_kokonotsu_full": "middernacht negen, uur van de Rat",
    "yoru_yatsu": "nacht acht",
    "yoru_yatsu_full": "nacht acht, uur van de Os",
    "akatsuki_nanatsu": "ochtendgloren zeven",
    "akatsuki_nanatsu_full": "ochtendgloren zeven, uur van de Tijger",
}


MOON = {
    "illuminated": "{pct}% verlicht",
    "age": "dag {age} van {total}",
    "lunar_age": "maanleeftijd {age} d",
    "up_now": "Nu zichtbaar",
    "above_horizon": "{alt}° boven de horizon",
    "below_horizon": "Onder de horizon",
    "moonrise": "Maanopkomst",
    "moonset": "Maanondergang",
    "in_days": "over {days} d",
    "begins_at_sunset": "begint bij zonsondergang",
    "in_time": "over {dur}",
    "year_day": "Dag {n} van {total}",
    "week_of_summer": "week {n} van de zomer",
    "week_of_winter": "week {n} van de winter",
    "light_of_moon": "wassende maan",
    "dark_of_moon": "afnemende maan",
    "good_for": "Goed voor {things}",
    "hold_off": "Wacht met {things}",
    "light_good": "bovengrondse gewassen zaaien, enten, verplanten",
    "light_hold": "wortelgewassen",
    "dark_good": "wortelgewassen, snoeien, wieden",
    "dark_hold": "bovengrondse gewassen zaaien",
    "solunar_major": "Solunaire hoofdperiode",
    "solunar_minor": "bijperiode",
    "spring_equinox": "Lente-equinox",
    "summer_solstice": "Zomerzonnewende",
    "autumn_equinox": "Herfstequinox",
    "winter_solstice": "Winterzonnewende",
    "lunar_date": "maand {month} dag {day}",
    "lunar_date_leap": "schrikkelmaand {month} dag {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "maand {month}",
    "thai_waxing": "{month} · wassend {day}",
    "thai_waning": "{month} · afnemend {day}",
    # ZODIAC holds each animal with its article: "het Paard"
    "animal_year": "Jaar van {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Vandaag Wan Phra",
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Noroez {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Rosj chodesj {month}",
}


MOON_CALENDARS = {
    "chinese": "Chinees",
    "japanese": "Japans",
    "korean": "Koreaans",
    "vietnamese": "Vietnamees",
    "thai": "Thais",
    "hawaiian": "Hawaïaans",
    "samoan": "Samoaans",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islamitisch",
    "hebrew": "Joods",
    "icelandic": "IJslands",
    "almanac": "Old Farmer's Almanac",
    "none": "geen",
}


# Dutch has no names of its own for the terms, and writes them in pinyin
# where it mentions them ("dongzhi"); the equinoxes and solstices take
# the names MOON gives them
SOLAR_TERMS = {
    "spring_equinox": "Lente-equinox",
    "clear_and_bright": "Qingming",
    "grain_rain": "Guyu",
    "start_of_summer": "Lixia",
    "grain_buds": "Xiaoman",
    "grain_in_ear": "Mangzhong",
    "summer_solstice": "Zomerzonnewende",
    "minor_heat": "Xiaoshu",
    "major_heat": "Dashu",
    "start_of_autumn": "Liqiu",
    "end_of_heat": "Chushu",
    "white_dew": "Bailu",
    "autumn_equinox": "Herfstequinox",
    "cold_dew": "Hanlu",
    "frosts_descent": "Shuangjiang",
    "start_of_winter": "Lidong",
    "minor_snow": "Xiaoxue",
    "major_snow": "Daxue",
    "winter_solstice": "Winterzonnewende",
    "minor_cold": "Xiaohan",
    "major_cold": "Dahan",
    "start_of_spring": "Lichun",
    "rain_water": "Yushui",
    "awakening_of_insects": "Jingzhe",
}


# Dutch Wikipedia's names where it has them (Lantaarnfeest,
# Drakenbootfeest, Midherfstfestival, Giỗ tổ Hùng Vương); the Korean,
# Japanese, and Vietnamese names stand as they are
LUNAR_FESTIVALS = {
    "chinese_new_year": "Chinees Nieuwjaar",
    "lantern_festival": "Lantaarnfeest",
    "dragon_boat": "Drakenbootfeest",
    "qixi": "Qixifeest",
    "mid_autumn": "Midherfstfestival",
    "double_ninth": "Chongyangfestival",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Giỗ tổ Hùng Vương",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Midherfstfestival",
    "kitchen_gods": "Dag van de Keukengoden",
}


# Dutch Wikipedia's titles, which take the Pali names; the start and end
# of the rains retreat keep their Thai names, as a pair
THAI_FESTIVALS = {
    "makha": "Magha Puja",
    "visakha": "Vesakha Puja",
    "asalha": "Asalha Puja",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loi Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Bron: {site}",
}


# With the article, for animal_year: "Jaar van het Paard"
ZODIAC = {
    "rat": "de Rat",
    "ox": "de Os",
    "tiger": "de Tijger",
    "rabbit": "het Konijn",
    "dragon": "de Draak",
    "snake": "de Slang",
    "horse": "het Paard",
    "goat": "de Geit",
    "monkey": "de Aap",
    "rooster": "de Haan",
    "dog": "de Hond",
    "pig": "het Varken",
}


# Dutch Wikipedia's spellings (Islamitische kalender)
HIJRI_MONTHS = {
    "muharram": "Muharram",
    "safar": "Safar",
    "rabi_al_awwal": "Rabi' al-awwal",
    "rabi_al_thani": "Rabi' al-thani",
    "jumada_al_ula": "Djoemada al-awwal",
    "jumada_al_thani": "Djoemada al-thani",
    "rajab": "Rajab",
    "shaban": "Sha'aban",
    "ramadan": "Ramadan",
    "shawwal": "Shawwal",
    "dhu_al_qadah": "Dhoe al-Qi'dah",
    "dhu_al_hijjah": "Dhoe al-Hidzjah",
}


HIJRI_OBSERVANCES = {
    "new_year": "Islamitisch Nieuwjaar",
    "ashura": "Asjoera",
    "mawlid": "Mawlid an-Nabi",
    "ramadan": "Begin ramadan",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Suikerfeest",
    "arafah": "Dag van Arafat",
    "eid_adha": "Offerfeest",
}


# Dutch Wikipedia's Noroez and Yalda; the rest have no Dutch article and
# keep their transliterations
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Noroez",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Zon", "moon": "Maan",
    "mercury": "Mercurius", "venus": "Venus", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturnus", "uranus": "Uranus",
    "neptune": "Neptunus",
    "facing": "kijkend naar {dir}",
    "field_of_view": "{deg}° breed",
    "overhead": "in het zenit",
    "planets_none": "geen planeten te zien",
    "star": "ster",
    "magnitude": "mag {mag}",
    "search_prompt": "naam of catalogusnummer",
    "search_none": "niets met die naam",
    "rises_at": "{name} komt op om {time} in het {dir}",
    "never_rises": "{name} komt hier nooit op",
    "search_jump": "nogmaals enter om naar dat moment te gaan",
    "tradition": "traditie",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "Belarussisch",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Chinees",
    "chinese-modern": "Chinees (modern)",
    "hawaiian": "Hawaïaans",
    "indian": "Vedisch (India)",
    "japanese": "Japanse maanhuizen",
    "mandar": "Mandar",
    "maori": "Maori",
    "mongolian": "Mongools",
    "norse": "Oudnoords",
    "romanian": "Roemeens",
    "ruelle": "Ruelle",
    "sami": "Samisch",
    "siberian": "Siberisch",
    "tongan": "Tongaans",
    "tukano": "Tukano",
    "snt": "Westers (Sky & Telescope)",
    "rey": "Westers (H.A.Rey)",
}


# Dutch Wikipedia's spellings (Joodse kalender, Joodse feestdagen)
HEBREW_MONTHS = {
    "nisan": "Nisan",
    "iyar": "Iar",
    "sivan": "Sivan",
    "tammuz": "Tammoez",
    "av": "Av",
    "elul": "Eloel",
    "tishrei": "Tisjri",
    "cheshvan": "Chesjvan",
    "kislev": "Kislew",
    "tevet": "Tevet",
    "shevat": "Sjevat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosj Hasjana",
    "yom_kippur": "Jom Kipoer",
    "sukkot": "Soekot",
    "shemini_atzeret": "Sjemini Atseret",
    "simchat_torah": "Simchat Thora",
    "shemini_atzeret_simchat_torah": "Sjemini Atseret / Simchat Thora",
    "hanukkah": "Chanoeka",
    "tu_bishvat": "Toe Biesjwat",
    "purim": "Poerim",
    "pesach": "Pesach",
    "shavuot": "Sjavoeot",
    "tisha_bav": "Tisja Beav",
}


# The command line.  Help in the infinitive at the end, as Dutch
# command-line tools write it ("deze hulptekst tonen en stoppen"); the
# reader is "je", as in Dutch software.  km/u where the units are
# described, as WEATHER shows them; km/h where it is the choice typed.
CLI = {
    "or_two": "{first} of {last}",
    "or_more": "{rest} of {last}",

    "usage_description": ("linecast {version} — weer, zonlicht, de maan, de sterrenhemel, "
                          "getijden, radar en kaarten voor de terminal"),
    "section_commands": "opdrachten",
    "section_settings": "instellingen (zonder waarde tonen, met waarde instellen)",
    "section_housekeeping": "onderhoud",
    "usage_epilog": ("Voor één keer vervangt een optie een instelling: --location \"Utrecht\" of "
                     "41.88,-87.63, --lang fr, --imperial, --24h. Elke opdracht toont met --help "
                     "zijn opties."),
    "moon_tonight": "{icon} {name}, {percent} verlicht",
    "blurb_weather": "Weer nu, temperatuurverloop, verwachting en waarschuwingen",
    "blurb_sunshine": "De zonneboog, van schemering tot schemering, of het hele jaar",
    "blurb_moon": "De maan vannacht, op- en ondergang en een maandkalender",
    "blurb_sky": "Sterren, planeten en de Melkweg boven je, zoals je ze zou zien",
    "blurb_tides": "Getijden van het dichtstbijzijnde station, of anders een wereldwijd model",
    "blurb_radar": "Weerradar op een kaart, het afgelopen en komende uur",
    "blurb_maps": "Stratenkaarten, terrein met reliëfschaduw en routes",
    "blurb_link": "weather, moon, … als korte opdrachten naast linecast",
    "blurb_doctor": "Waar bestanden staan, wat de terminal kan, welke diensten antwoorden",
    "blurb_completion": "Aanvulscript voor bash, zsh, fish of nushell",
    "blurb_location": "Een vaste locatie, in plaats van wat je IP-adres doet vermoeden",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: de eenheid voor windsnelheid, los van de andere eenheden",
    "blurb_clock": "12-uurs of 24-uurs",
    "blurb_week": "{choices}: waarmee de week begint in de maandweergave van de maan",
    "blurb_dewpoint": "{choices}: het dauwpunt als vage lijn achter de temperatuurcurve per uur",
    "blurb_dates": "{choices}: de kalender voor datums (in het Perzisch standaard solar-hijri)",
    "blurb_digits": "latin (0-9) of native: de cijfers voor getallen (in het Perzisch standaard native, ۰-۹)",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: de traditionele kalender die de maan volgt",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong en zeventien andere, of none: "
                      "wiens sterrenbeelden de hemel toont"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili of none: de uren "
                    "waarin sunshine de dag indeelt"),

    "argparse_usage": "gebruik: ",
    "argparse_options": "opties",
    "argparse_positionals": "positionele argumenten",
    "argparse_error": "{prog}: fout: {message}",

    "help_flag": "deze hulptekst tonen en stoppen",
    "version_flag": "het versienummer tonen en stoppen",
    "debug_flag": "diagnostische informatie tonen op stderr",

    "view_epilog": "In een live-weergave toont ? de toetsen; Esc sluit de help.",
    "group_units_clock_language": "eenheden, klok en taal",
    "group_units_language": "eenheden en taal",
    "group_clock_language": "klok en taal",
    "group_language": "taal",
    "group_icons_colors": "pictogrammen en kleuren",
    "group_output": "uitvoer",
    "group_other": "overig",

    "location_help": "locatie als 'lat,lng' of plaatsnaam",
    "celsius_help": "temperaturen in celsius, los van de andere eenheden",
    "fahrenheit_help": "temperaturen in fahrenheit, los van de andere eenheden",
    "kn_knots": "kn (knopen)",
    "wind_units_help": ("{choices}\nWindsnelheden in deze eenheid, los van de andere eenheden. "
                        "Standaard: mph bij imperiale eenheden; bij metrische m/s in de talen "
                        "waarvan de weerberichten die gebruiken, anders km/h; 'linecast wind' "
                        "slaat er een op"),
    "clock_24_help": "24-uursklok",
    "clock_12_help": "12-uursklok",
    "lang_help": ("{codes}; of een regionale variant: {variants}\nDe taal die linecast spreekt. "
                  "Standaard: die van de terminal; 'linecast language' slaat er een op"),
    "icons_help": ("Nerd Font-glyphs, standaard-emoji of gewone Unicode. Standaard: wat de "
                   "terminal kan tonen; 'linecast icons' slaat er een op"),
    "classic_colors_help": "een vast palet, in plaats van een dat bij de kleuren van de terminal past",
    "print_help": "één keer afdrukken, in plaats van de live-weergave",
    "width_help": "breedte in cellen of percentage van de terminal, bijv. 80 of 50% (impliceert --print)",
    "height_help": "hoogte in cellen of percentage van de terminal, bijv. 24 of 50% (impliceert --print)",
    "oneline_help": "één regel, voor een statusbalk of prompt",
    "prose_help": "de verwachting als tekst afdrukken; volgt --oneline als beide zijn opgegeven",
    "json_help": "machineleesbare JSON-uitvoer (impliceert --print)",
    "search_help": "een locatie zoeken en stoppen",

    "zoom_invalid": "graden boven 0 verwacht, kreeg {value}",
    "dimension_invalid": "positief aantal cellen of percentage verwacht (0 < % <= 100)",
    "wind_units_invalid": "{choices} verwacht, kreeg {value}",
    "flags_together": "{first} kan niet worden gecombineerd met {second}",
    "size_flags_together": ("--width en --height bepalen de grootte van een weergave; niet te "
                            "gebruiken met {flags}"),
    "view_flag_refused_today": ("{flag} heeft geen uitvoer als {mode} ({flag} is een weergave; "
                                "{mode} beschrijft vandaag)"),
    "view_flag_refused_now": ("{flag} heeft geen uitvoer als {mode} ({flag} is een weergave; "
                              "{mode} beschrijft het huidige moment)"),

    "weather_metric_help": "metrische eenheden: celsius, km/u (m/s in de talen die dat gebruiken), mm",
    "weather_imperial_help": "imperiale eenheden: fahrenheit, mph, inch",
    "weather_temp_range_help": ("de schaal van de temperatuurgrafiek: een typisch jaar hier "
                                "(climate), alleen deze verwachting (forecast) of -40 tot 50 °C "
                                "(world). Standaard: auto, dat is climate als het venster er hoog "
                                "genoeg voor is"),
    "weather_no_shading_help": "geen dag- en nachtschaduw achter de uurgrafiek",
    "weather_dewpoint_help": "het dauwpunt als vage lijn achter de temperatuurcurve per uur",
    "weather_year_help": ("openen in de jaarweergave: maxima, minima en neerslag vergeleken met de "
                          "afgelopen tien jaar (v wisselt verwachting / maand / jaar)"),
    "weather_month_help": ("openen met de uurtemperaturen van deze maand (pijltjes bladeren door "
                           "de maanden; m wisselt temperatuur / afwijking)"),
    "weather_month_departure_help": ("openen met de afwijkingen van deze maand van het tienjarig "
                                     "uurgemiddelde"),

    "tides_metric_help": "hoogten in meters",
    "tides_imperial_help": "hoogten in voet",
    "tides_location_help": ("het dichtstbijzijnde station bij 'lat,lng' of een plaatsnaam zoeken "
                            "in plaats van bij je locatie"),
    "tides_station_help": "stations-ID of -naam (elke aanbieder)",
    "tides_search_help": "een station zoeken en stoppen; zonder zoekterm hetzelfde als --nearby",
    "tides_nearby_help": "de dichtstbijzijnde getijstations tonen en stoppen",
    "tides_month_help": ("openen in de maandweergave: een rij voor de getijden van elke dag "
                         "(v wisselt tussen de weergaven)"),
    "tides_year_help": ("openen in de jaarweergave: voorspeld getijverschil per dag en gemeten "
                        "uitersten, waar beschikbaar; vereist een bron met voorspellingen voor het "
                        "hele jaar"),
    "tides_makeup_help": ("openen in de samenstelling: wat het getij beweegt, door de maand, het "
                          "jaar en de lange cyclus van de maan; vereist een bron met "
                          "voorspellingen voor het hele jaar"),

    "sunshine_no_text_help": "begeleidende tekst verbergen, locatie en klok blijven (t schakelt)",
    "sunshine_year_help": ("openen in de jaarweergave: elke dag van het jaar als een kolom dag- "
                           "en nachthemel (v wisselt tussen de weergaven)"),
    "sunshine_dst_help": ("in de jaarweergave klokwijzigingen als trappen tonen, elke dag met "
                          "zijn eigen UTC-verschil (standaard: het verschil van vandaag, het hele "
                          "jaar)"),
    "sunshine_hours_help": ("{choices}\nDe dag indelen volgens de uren van een traditie. De "
                            "gebedstijden volgens een bepaalde conventie of school, zoals "
                            "islamic-mwl, staan in 'linecast hours --help'. Standaard: die van je "
                            "taal, als die er een heeft; 'linecast hours' slaat er een op"),

    "moon_no_text_help": "de tekst van de schijfweergave verbergen (t schakelt; kalender ongewijzigd)",
    "moon_month_help": ("openen in de maandweergave: een kalender van de maanfasen van de maand "
                        "(v wisselt tussen de weergaven)"),
    "moon_calendar_help": ("{choices}\nEen traditionele kalender met zijn feesten of de Old "
                           "Farmer's Almanac toevoegen. Standaard: de eigen kalender van je taal, als "
                           "die er een heeft; 'linecast calendar' slaat er een op"),
    "moon_week_start_help": ("de dag waarop de week in de maandweergave begint. Standaard: wat de "
                             "kalenders in je land gebruiken; 'linecast week' slaat er een op"),

    "sky_facing_help": ("kijkrichting: een windrichting (N, NE, E, …) of een richting in graden "
                        "(standaard: de maan als die op is, anders een heldere planeet, anders het "
                        "zuiden)"),
    "sky_at_help": ("openen op een hemelobject, op naam of catalogusnummer (Wega, Jupiter, Orion, "
                    "M31), ingezoomd zodat het in beeld komt"),
    "sky_fov_help": ("hoeveel graden hemel het scherm breed is, 6 tot 236 (standaard 110; live "
                     "zoomen met + en -)"),
    "sky_culture_help": ("{choices}\nDe sterrenbeelden en sterrennamen van een andere traditie "
                         "tekenen in plaats van die van de IAU; c bladert er live door. "
                         "Standaard: de eigen hemel van je taal, als die er een heeft; 'linecast "
                         "culture' slaat er een op"),

    "radar_metric_help": "metrische eenheden: celsius, km/u (m/s in de talen die dat gebruiken), kilometers",
    "radar_imperial_help": "imperiale eenheden: fahrenheit, mph, mijlen",
    "radar_zoom_help": "breedtegraden van boven naar onder (standaard 6)",
    "radar_theme_help": ("{choices}\nDe kleurenschaal voor regen en sneeuw; t kiest er live een. "
                         "Standaard: terminal, een schaal uit het eigen palet van je terminal"),
    "radar_layer_help": ("{choices}\nWat de kaart toont: regen en sneeuw van de radar, of het "
                         "satellietmozaïek van wolken per uur; S wisselt live. Standaard: radar"),
    "radar_layers_help": ("{choices}\nDaarbovenop: de temperatuur als tint en de wind als pijlen; "
                          "1 en 2 schakelen ze live. Standaard: geen van beide"),
    "radar_source_help": ("librewxr, rainviewer of iem (NEXRAD, alleen VS): één bron voor de "
                          "beelden, in plaats van die voor de plaats gekozen is, om te vergelijken "
                          "wat elk toont"),

    "maps_metric_help": "metrische eenheden: kilometers en meters",
    "maps_imperial_help": "imperiale eenheden: mijlen en voet",
    "maps_no_text_help": "kop- en voettekst verbergen (t schakelt; f regelt de labels)",
    "maps_zoom_help": ("breedtegraden van boven naar onder (standaard 0.05 in de straatweergave, 4 "
                       "in terrein)"),
    "maps_view_help": ("een stratenkaart, terreinreliëf, of now: de terreinglobe met daglicht en "
                       "wolken, langzaam draaiend, met tekst en labels verborgen (t, f, spatie "
                       "schakelen). Standaard: street"),
    "maps_to_help": "route naar een plaats of 'lat,lng' vanaf het vertrekpunt",
    "maps_from_help": "route vanaf een plaats of 'lat,lng' (standaard: je locatie)",
    "maps_profile_help": "{choices}: hoe de route wordt afgelegd (standaard car)",

    "completion_description": ("Een aanvulscript voor de shell afdrukken, voor elke opdracht, "
                               "optie en de korte namen"),
    "completion_epilog": ("Bash en zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: sla het script op onder "
                          "~/.config/nushell/completions en laad het met `use` vanuit config.nu; "
                          "het dekt de korte namen die `linecast link` tot dan toe heeft gemaakt."),
    "completion_shell_help": "bash, zsh, fish of nu (nushell)",
    "completion_unknown_shell": "linecast completion: onbekende shell '{shell}'",
    "completion_shells": "Verwacht een van: {shells}",

    "link_description": "De korte opdrachten als links naar linecast aanmaken (of verwijderen)",
    "link_dir_help": "waar de links komen (standaard: naast linecast)",
    "link_remove_help": "de links verwijderen die deze opdracht heeft gemaakt",
    "link_in": "in {directory}:",
    "link_linked": "{name}: gekoppeld aan linecast",
    "link_copied": "{name}: gekopieerd van linecast",
    "link_kept": "al gekoppeld: {names}",
    "link_refused": ("{name}: hier is iets anders geïnstalleerd, ongemoeid gelaten (gebruik in "
                     "plaats daarvan alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} staat niet in je PATH.",
    "link_removed": "verwijderd: {names}",
    "link_none_removed": "niets te verwijderen",
    "link_not_ours": "{name}: geen link naar linecast, ongemoeid gelaten",
    "link_no_binary": ("linecast link heeft het geïnstalleerde linecast-programma nodig; voer het "
                       "uit als `linecast link`, niet via python -m."),
    "link_not_a_directory": "{directory} is geen map.",
    "link_cannot_write": ("Kan niet schrijven in {directory}: {reason}. Met --dir komen de links "
                          "in een eigen map in je PATH, zoals ~/.local/bin."),

    "unknown_command": "linecast: onbekende opdracht '{command}'",
    "did_you_mean": "Bedoelde je '{command}'?",
    "run_help": "Voer 'linecast --help' uit voor het gebruik.",
    "place_not_found": "Geen locaties gevonden voor \"{query}\".",
    "place_off_planet": ("\"{query}\" ligt niet op deze planeet: de breedte loopt van -90 tot 90 en "
                         "de lengte van -180 tot 180."),
    "search_failed": "Zoeken mislukt: {error}",
    "location_unknown": "Kan de locatie niet bepalen.",
    "weather_unavailable": "Kan de weergegevens niet ophalen.",
    "search_usage_flag": "Gebruik: {prog} --location LAT,LNG",
    "search_usage_or": "     of: linecast location set LAT,LNG",
    "search_usage": "Gebruik: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: ongeldig profiel '{profile}' — kies {choices}",
    "maps_geocoder_unreachable": "maps: geen geocoder bereikbaar voor {flag}",
    "radar_unknown_theme": "Onbekend radarthema \"{theme}\". Thema's: {themes}.",
    "radar_unknown_layers": "Onbekende radarlaag in \"{layers}\". Lagen: temp, wind.",
    "radar_unknown_layer": "Onbekende radarlaag. Lagen: radar, satellite.",
    "radar_unknown_source": "Onbekende radarbron. Bronnen: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "geen richting: {text}",
    "sky_not_found": "niets aan de hemel met de naam {name}",
    "sky_not_found_near": "niets aan de hemel met de naam {name}; bedoelde je {near}?",
    "tides_no_station_matching": ("Geen stations gevonden voor \"{query}\". Probeer `linecast "
                                  "tides --nearby` voor de dichtstbijzijnde stations."),
    "tides_location_unknown": "Kan de locatie niet bepalen om een getijstation te zoeken.",
    "tides_no_station": ("Geen getijstation binnen 100 zeemijl, en het wereldwijde getijmodel dekt "
                         "deze plek niet (landinwaarts?)."),
    "tides_no_station_try": ("Probeer `linecast tides --nearby` voor de dichtstbijzijnde stations, "
                             "of `linecast tides --station <id of naam>`."),
    "tides_tidecheck_hint": ("Stel LINECAST_TIDECHECK_KEY in voor meer stations (gratis via "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} is niet beschikbaar voor {station}: deze bron heeft geen "
                               "voorspellingen voor het hele jaar; probeer --month"),
    "tides_nearest": "Dichtstbijzijnde getijstations:",
    "tides_more_stations": "... en nog {n}",
    "tides_station_hint": "Gebruik `linecast tides --station <id of naam>` om er een te bekijken.",
    "unit_km": "km",
    "unit_mi": "mi",
    "tidecheck_used": "TideCheck: vandaag {used} van {limit} gratis verzoeken gebruikt (UTC)",
    "tidecheck_spent": ("TideCheck: alle {limit} gratis verzoeken van vandaag gebruikt (UTC); tot "
                        "de reset alleen resultaten uit de cache"),
    "tidecheck_sent": "TideCheck: vandaag {used} verzoeken verstuurd (UTC)",
    "tidecheck_sent_one": "TideCheck: vandaag {used} verzoek verstuurd (UTC)",

    "doctor_description": ("Tonen waar linecast zijn bestanden bewaart, wat het van de terminal "
                           "ziet en welke diensten antwoorden"),
    "doctor_offline_help": "de controle van de diensten overslaan",
    "doctor_json_help": "hetzelfde rapport als één JSON-object, voor bugmeldingen",

    "setting_fixed": "vast",
    "setting_overridden": "De opgeslagen instelling ({saved}) wordt overschreven door {source}.",
    "setting_run_to_fix": "Zet dit vast met {commands}.",
    "setting_run_to_fix_one": "Zet er een vast met {commands}.",
    "setting_run_auto_default": "Voer '{command}' uit om terug te gaan naar de standaard.",
    "setting_run_auto_again": "Voer '{command}' uit om weer de taal te volgen.",
    "setting_run_auto_instead": "Voer '{command}' uit om in plaats daarvan de taal te volgen.",
    "setting_help_show": "de huidige instelling voor {name} tonen (standaard)",
    "setting_help_auto_language": "de opgeslagen instelling wissen en de taal volgen",
    "config_unsaved": "Kan instellingen niet opslaan in {path}: {reason}",
    "config_unreadable": ("het bestand kan niet worden gelezen ({error}); herstel of verwijder het "
                          "en probeer het opnieuw"),
    "config_not_object": ("het bestand bevat geen JSON-object; herstel of verwijder het en probeer "
                          "het opnieuw"),

    "location_description": "Een vaste locatie tonen of instellen die IP-geolocatie vervangt",
    "location_help_set": "een vaste locatie opslaan",
    "location_help_place": "plaatsnaam of 'lat,lng'",
    "location_help_auto": "de vaste locatie wissen en IP-geolocatie gebruiken",
    "location_help_search": "plaatsen tonen die bij een zoekterm passen",
    "location_help_query": "deel van een plaatsnaam",
    "location_auto_tag": "auto (IP-geolocatie)",
    "location_run_auto": "Voer 'linecast location auto' uit om terug te gaan naar IP-geolocatie.",
    "location_set": "Locatie ingesteld op {label} ({latlng})",
    "location_auto": "Locatie ingesteld op auto (IP-geolocatie)",

    "language_description": "De taal tonen of instellen die linecast spreekt",
    "language_help_action": ("de huidige taal tonen (standaard), een taalcode opslaan, of auto om "
                             "de taal van de terminal te volgen"),
    "language_epilog": ("Talen: {codes}; de regionale varianten {variants}. De naam van een "
                        "locale werkt ook (zh-TW is zh-Hant, pt_BR is pt), en een andere code van "
                        "twee letters wordt bewaard voor de aanbieders die in die taal publiceren "
                        "(zoals de waarschuwingen in India), terwijl de rest Engels blijft."),
    "language_invalid": "'{value}' is geen taalcode; kies uit {codes}",
    "language_unspoken": "geen taal die linecast spreekt, dus Engels, behalve waar een aanbieder die taal heeft",
    "language_default": "standaard",
    "language_pick": "Voer 'linecast language <code>' uit om er een te kiezen:",
    "language_variants": "of een regionale variant:",
    "language_run_auto": "Voer 'linecast language auto' uit om de taal van de terminal te volgen.",
    "language_set": "Taal ingesteld op {code} ({name})",
    "language_auto_locale": "Taal ingesteld op auto ({code} {name}, uit {source})",
    "language_auto_english": "Taal ingesteld op auto (Engels)",

    "units_description": "De voorkeurseenheden tonen of instellen",
    "units_help_metric": "celsius, km/u (m/s in sommige talen), mm en meters, overal",
    "units_help_imperial": "fahrenheit, mph, inch en voet, overal",
    "units_help_auto": "de opgeslagen eenheden wissen en die van je land gebruiken",
    "units_auto_unknown": "auto: land onbekend, dus metrisch",
    "units_set_metric": "Eenheden ingesteld op metrisch (celsius, km/u of m/s, mm, meters)",
    "units_set_imperial": "Eenheden ingesteld op imperiaal (fahrenheit, mph, inch, voet)",
    "units_auto": "Eenheden ingesteld op auto (metrisch; imperiaal in de VS)",

    "wind_description": "De eenheid voor windsnelheden in weather en radar tonen of instellen",
    "wind_help_kmh": "kilometer per uur, los van de andere eenheden",
    "wind_help_ms": "meter per seconde, los van de andere eenheden",
    "wind_help_mph": "mijl per uur, los van de andere eenheden",
    "wind_help_kn": "knopen, los van de andere eenheden",
    "wind_help_auto": "de opgeslagen windeenheid wissen en de eenheden en de taal volgen",
    "wind_auto_tag": "auto: eenheden {units}, {code}",
    "wind_set": "Windsnelheden ingesteld op {unit}",
    "wind_auto": "Windsnelheden ingesteld op auto (volgt de eenheden en de taal)",

    "clock_description": "De voorkeursklok tonen of instellen (12-uurs of 24-uurs)",
    "clock_help_12": "12-uursklok, overal",
    "clock_help_24": "24-uursklok, overal",
    "clock_help_auto": "de opgeslagen klok wissen en die van je land gebruiken",
    "clock_value": "{n}-uurs",
    "clock_auto_unknown": "auto: land onbekend, dus 24-uurs",
    "clock_set": "Klok ingesteld op {n}-uurs",
    "clock_auto": "Klok ingesteld op auto (volgt het land)",

    "week_description": "De dag tonen of instellen waarop de week begint in de maandweergave van de maan",
    "week_help_monday": "de week overal op maandag laten beginnen",
    "week_help_sunday": "de week overal op zondag laten beginnen",
    "week_help_saturday": "de week overal op zaterdag laten beginnen",
    "week_help_auto": "de opgeslagen week wissen en die van je land gebruiken",
    "week_auto_unknown": "auto: land onbekend, dus monday",
    "week_set": "Begin van de week ingesteld op {week}",
    "week_auto": "Begin van de week ingesteld op auto (volgt het land)",

    "dewpoint_description": "Tonen of instellen of de uurgrafiek een dauwpuntlijn heeft",
    "dewpoint_help_off": "geen dauwpuntlijn in de uurgrafiek",
    "dewpoint_help_on": "het dauwpunt als vage lijn achter de temperatuurcurve per uur",
    "dewpoint_help_auto": "de opgeslagen instelling wissen (standaard off)",
    "dewpoint_set": "Dauwpuntlijn ingesteld op {value}",
    "dewpoint_auto": "Dauwpuntlijn ingesteld op auto (standaard off)",

    "dates_description": "De kalender tonen of instellen waarin datums worden geschreven",
    "dates_help_gregorian": "gregoriaanse datums in elke taal",
    "dates_help_solar_hijri": ("datums in de Iraanse zonnekalender, de burgerlijke kalender van "
                               "Iran, in elke taal"),
    "dates_auto_tag": "auto: solar-hijri met --lang fa, anders gregorian",
    "dates_set": "Kalender voor datums in elke taal: {choice}",
    "dates_auto": "Datums ingesteld op auto (solar-hijri met --lang fa, anders gregorian)",

    "digits_description": "De cijfers tonen of instellen waarin getallen worden geschreven",
    "digits_help_latin": "0-9 in elke taal",
    "digits_help_native": ("de eigen cijfers van de taal (in het Perzisch ۰-۹); talen zonder eigen "
                           "cijfers blijven ongewijzigd"),
    "digits_auto_tag": "auto: de eigen cijfers van de taal waar die bestaan, anders 0-9",
    "digits_set_latin": "Cijfers ingesteld op 0-9 in elke taal",
    "digits_set_native": "Cijfers ingesteld op die van elke taal zelf, waar die bestaan",
    "digits_auto": "Cijfers ingesteld op auto (de eigen cijfers van de taal waar die bestaan, anders 0-9)",

    "icons_description": "De voorkeursset pictogrammen tonen of instellen",
    "icons_help_nerd": "Nerd Font-glyphs, overal (je lettertype moet een Nerd Font zijn)",
    "icons_help_emoji": "standaard-emoji, overal",
    "icons_help_plain": "gewone Unicode, overal",
    "icons_help_auto": "de opgeslagen pictogrammen wissen en via de terminal detecteren",
    "icons_detected": "Gedetecteerd via de terminal; doorgesluisde uitvoer is altijd plain.",
    "icons_set_nerd": "Pictogrammen ingesteld op nerd (Nerd Font-glyphs)",
    "icons_set_emoji": "Pictogrammen ingesteld op emoji (standaard-emoji)",
    "icons_set_plain": "Pictogrammen ingesteld op plain (gewone Unicode)",
    "icons_auto": "Pictogrammen ingesteld op auto (gedetecteerd via de terminal)",

    "calendar_description": "De traditionele kalender tonen of instellen die de maan volgt",
    "calendar_help_chinese": "农历 — maanden vanaf de nieuwe maan op UTC+8",
    "calendar_help_japanese": "旧暦 — dezelfde regels op UTC+9",
    "calendar_help_korean": "음력 — dezelfde regels op UTC+9",
    "calendar_help_vietnamese": "âm lịch — dezelfde regels op UTC+7",
    "calendar_help_thai": "จันทรคติไทย — de Suriyayart-rekenwijze, met วันพระ en feesten",
    "calendar_help_hawaiian": ("Kaulana Mahina — nachten geteld vanaf de eerste zichtbare sikkel "
                               "boven Hawaiʻi"),
    "calendar_help_samoan": ("American Samoa — nachten geteld vanaf de eerste zichtbare sikkel "
                             "boven Pago Pago"),
    "calendar_help_chamorro": "Guam — nachten geteld vanaf de eerste zichtbare sikkel boven Hagåtña",
    "calendar_help_refaluwasch": ("CNMI — dezelfde nachten, met de namen in het CHamoru en het "
                                  "Refaluwasch naast elkaar"),
    "calendar_help_islamic": ("Umm al-Qura — de islamitische datum volgens de burgerlijke regel "
                              "van Saoedi-Arabië, met de ramadan, het Suikerfeest, het Offerfeest "
                              "en de andere gedenkdagen"),
    "calendar_help_hebrew": ("Joodse kalender — de datum volgens de vaste kalender, met Rosj "
                             "Hasjana, Pesach en de andere feestdagen"),
    "calendar_help_icelandic": ("Misseristal — de zomer- en winterweken van de oude IJslandse "
                                "kalender, de maanden van Harpa tot Einmánuður en de benoemde "
                                "dagen en manen"),
    "calendar_help_almanac": "Old Farmer's Almanac — tuinieren met de maan en solunaire perioden",
    "calendar_help_none": "geen kalenderregels, ongeacht de taal",
    "calendar_help_auto": "de opgeslagen kalender wissen en de taal volgen",
    "calendar_natural": ("chinese met --lang zh, japanese met ja, korean met ko, vietnamese met "
                         "vi, thai met th, islamic met fa, ar of ur, hebrew met he, icelandic met is; "
                         "anders none"),
    "calendar_set_none": "Kalender uitgeschakeld; het maanpaneel toont alleen nog de faseregels",
    "calendar_set_lunisolar": ("Kalender ingesteld op {choice}: de maan toont in elke taal de "
                               "maankalenderdatum, de zonneterm en het volgende feest"),
    "calendar_set_hawaiian": ("Kalender ingesteld op {choice}: de maan noemt in elke taal elke "
                              "nacht — de pō mahina, zijn anahulu en zijn raad"),
    "calendar_set_samoan": ("Kalender ingesteld op {choice}: de maan noemt in elke taal elke nacht "
                            "naar de maankalender van Amerikaans-Samoa — Masina Fou tot Masina "
                            "Maunā"),
    "calendar_set_chamorro": ("Kalender ingesteld op {choice}: de maan noemt in elke taal elke "
                              "nacht naar de maankalender van Guam — Sinahen Håcha tot Sinahi"),
    "calendar_set_refaluwasch": ("Kalender ingesteld op {choice}: de maan noemt in elke taal elke "
                                 "nacht naar de maankalender van de CNMI, de naam in het CHamoru "
                                 "met die in het Refaluwasch ernaast"),
    "calendar_set_islamic": ("Kalender ingesteld op {choice}: de maan toont in elke taal de "
                             "islamitische datum volgens de Umm al-Qura-kalender, de komende maand "
                             "en de volgende gedenkdag"),
    "calendar_set_hebrew": ("Kalender ingesteld op {choice}: de maan toont in elke taal de Joodse "
                            "datum, de komende maand en de volgende feestdag"),
    "calendar_set_icelandic": ("Kalender ingesteld op {choice}: de maan toont in elke taal de "
                               "zomer- of winterweek, de maand en de benoemde dagen en manen van "
                               "de oude IJslandse kalender"),
    "calendar_set_thai": ("Kalender ingesteld op {choice}: de maan toont in elke taal de "
                          "maankalenderdatum, de komende วันพระ en het volgende feest"),
    "calendar_set_almanac": ("Kalender ingesteld op {choice}: de maan toont in elke taal de "
                             "tuinregel van de Old Farmer's Almanac en de solunaire perioden van "
                             "de dag"),
    "calendar_auto": ("Kalender ingesteld op auto (chinese met --lang zh, japanese met ja, korean "
                      "met ko, vietnamese met vi, thai met th, islamic met fa, ar of ur, hebrew met "
                      "he, icelandic met is; anders none)"),

    # Zmaniem, fadjr, isja: the Dutch spellings
    "hours_description": "Het urenstelsel tonen of instellen waarin sunshine de dag indeelt",
    "hours_help_halachic": ("de zmaniem volgens de Gr\"a: van zonsopkomst tot zonsondergang in "
                            "twaalf uren, met de tijdstippen van de dag"),
    "hours_help_halachic_mga": ("de zmaniem volgens de Magen Avraham: van alot tot tzeit, "
                                "tweeënzeventig minuten voor zonsopkomst en na zonsondergang"),
    "hours_help_roman": "twaalf horae overdag, vier vigiliae 's nachts",
    "hours_help_japanese": "不定時法 — zes koku overdag en zes 's nachts, volgens de klokken van Edo",
    "hours_help_islamic": ("de gebedstijden, fadjr tot isja, volgens de conventie van het land, en "
                           "het vasten tijdens de ramadan"),
    "hours_help_islamic_hanafi": "hetzelfde, met de hanafitische asr",
    "hours_help_islamic_shafii": "hetzelfde, met de sjafiitische asr",
    "hours_help_method": "conventie: {name}",
    "hours_help_swahili": ("Swahili-tijd: saa 1 asubuhi om zeven uur 's ochtends, saa 1 usiku om "
                           "zeven uur 's avonds"),
    "hours_help_none": "geen uren, ongeacht de taal",
    "hours_help_auto": "de opgeslagen uren wissen en de taal volgen",
    "hours_natural": "swahili met --lang sw, anders none",
    "hours_run_to_choose": "Deel de dag in volgens een ervan met {commands}.",
    "hours_run_auto": "Voer '{command}' uit om de instelling te wissen.",
    "hours_set_none": "Uren uitgeschakeld; sunshine houdt de gewone klok aan",
    "hours_set_halachic": ("Uren ingesteld op {choice}: sunshine deelt de dag in volgens de "
                           "zmaniem van de Gr\"a: twaalf uren van zonsopkomst tot zonsondergang, en "
                           "de tijdstippen van de dag van alot tot tzeit"),
    "hours_set_halachic_mga": ("Uren ingesteld op {choice}: sunshine deelt de dag in volgens de "
                               "zmaniem van de Magen Avraham: twaalf uren van alot tot tzeit, "
                               "tweeënzeventig minuten voor zonsopkomst en na zonsondergang"),
    "hours_set_roman": ("Uren ingesteld op {choice}: sunshine deelt de dag in in de twaalf horae "
                        "van de dag en de vier vigiliae van de nacht"),
    "hours_set_japanese": ("Uren ingesteld op {choice}: sunshine deelt de dag in in de zes koku "
                           "van dag en nacht, 明六つ tot 暮六つ, zoals de klokken van Edo ze "
                           "sloegen"),
    "hours_set_islamic": ("Uren ingesteld op {choice}: sunshine deelt de dag in volgens de "
                          "gebedstijden, fadjr tot isja, naar de conventie van het land, met het "
                          "vasten tijdens de ramadan"),
    "hours_set_swahili": ("Uren ingesteld op {choice}: sunshine deelt de dag in volgens de "
                          "Swahili-tijd: twaalf uren vanaf zes uur 's ochtends en twaalf vanaf zes "
                          "uur 's avonds, saa 1 asubuhi om zeven uur"),
    "hours_set_islamic_hanafi": ("Uren ingesteld op {choice}: sunshine deelt de dag in volgens de "
                                 "gebedstijden, met de latere asr van de hanafitische school"),
    "hours_set_islamic_shafii": ("Uren ingesteld op {choice}: sunshine deelt de dag in volgens de "
                                 "gebedstijden, met de asr van de sjafiitische school, ongeacht "
                                 "het land"),
    "hours_set_method": ("Uren ingesteld op {choice}: sunshine deelt de dag in volgens de "
                         "gebedstijden van een vaste conventie, ongeacht het land: {name}"),
    "hours_auto": "Uren ingesteld op auto (swahili met --lang sw, anders none)",

    "culture_description": ("De hemelcultuur tonen of instellen die de opdracht sky tekent: wiens "
                            "sterrenbeelden en sterrennamen die gebruikt"),
    "culture_help_none": "de IAU-hemel, ongeacht de taal",
    "culture_help_auto": "de opgeslagen cultuur wissen en de taal volgen",
    "culture_natural": "chinese met --lang zh; anders de IAU-hemel",
    "culture_run_to_fix": ("Voer 'linecast culture NAME' uit om er een vast te zetten; 'linecast "
                           "culture --help' toont ze allemaal."),
    "culture_set_none": "Cultuur uitgeschakeld; de hemel houdt de sterrenbeelden en namen van de IAU",
    "culture_set": ("Cultuur ingesteld op {choice}: de hemel toont in elke taal de sterrenbeelden "
                    "en sterrennamen van deze traditie: {title}"),
    "culture_auto": "Cultuur ingesteld op auto (chinese met --lang zh; anders de IAU-hemel)",
}


DOCTOR = {
    "paths": "paden",
    "terminal": "terminal",
    "preferences": "voorkeuren",
    "environment": "omgeving",
    "providers": "aanbieders",
    "version": "versie",
    "platform": "platform",
    "install": "installatie",
    "settings": "instellingen",
    "cache": "cache",
    "map_tiles": "kaarttegels",
    "color": "kleur",
    "size": "grootte",
    "icons": "pictogrammen",
    "glyph_check": "glyphtest",
    "glyph_width": "glyphbreedte",
    "theme": "kleurenschema",
    "right_to_left": "rechts naar links",
    "script_check": "schrifttest",
    "units": "eenheden",
    "wind": "wind",
    "clock": "klok",
    "dewpoint": "dauwpunt",
    "week": "week",
    "dates": "datums",
    "digits": "cijfers",
    "location": "locatie",
    "language": "taal",
    "calendar": "kalender",
    "culture": "cultuur",
    "hours": "uren",
    "install_temporary": "tijdelijk (get.sh); `pip install linecast` om het te houden",
    "settings_exists": "bestaat; {keys}",
    "settings_ignored": "{name} (genegeerd)",
    "settings_no_keys": "geen sleutels",
    "not_created": "nog niet aangemaakt",
    "cache_exists": "bestaat; {count} bestanden, {size}",
    "cache_exists_one": "bestaat; {count} bestand, {size}",
    "more_than": "meer dan {count}",
    "cache_writable": "schrijfbaar",
    "cache_not_writable": "NIET schrijfbaar ({reason})",
    "map_tiles_size": "{size} daarvan (maximaal {cap}, opgeruimd bij het starten van maps)",
    "cache_legacy": "de oudere locatie; ~/Library/Caches/linecast neemt het over zodra deze is verwijderd",
    "size_unknown": "onbekend (geen terminal)",
    "unset": "niet ingesteld",
    "set": "ingesteld",
    "not_tty": "stdout is geen tty",
    "theme_classic": "vast palet (--classic-colors)",
    "theme_probed": "terminalpalet (opgevraagd)",
    "theme_not_tty": "vast palet (niet opgevraagd: stdout is geen tty)",
    "theme_no_answer": "vast palet (de terminal reageerde niet op de vraag)",
    "theme_tmux": "binnen {name}; het doorgeven van het terminalpalet vereist tmux 3.6 of nieuwer",
    "icons_nerd": "nerd font (deze terminal levert de glyphs mee)",
    "icons_emoji": ("emoji (interactieve terminal; voer 'linecast icons nerd' uit als je "
                    "lettertype een Nerd Font is)"),
    "icons_plain_not_tty": "plain (stdout is geen tty)",
    "icons_plain_console": ("plain (van deze console is niet bekend dat die emoji tekent; "
                            "'linecast icons' kiest een set)"),
    "glyphs_measured": "de eigen antwoorden van deze terminal",
    "glyphs_assumed": "aangenomen; de terminal reageerde niet op de vraag",
    "bidi_off": "niet geordend (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("de terminal (LINECAST_BIDI=terminal) ordent elk stuk en verbindt de "
                          "letters, terwijl linecast de opmaak doet"),
    "bidi_terminal_known": ("{terminal} ordent elk stuk en verbindt de letters, terwijl linecast "
                            "de opmaak doet"),
    "bidi_misplaces": ("{terminal} tekent wat op tekst van rechts naar links volgt te ver naar "
                       "rechts, en linecast kan dat niet corrigeren: gebruik voor Perzisch, "
                       "Arabisch of Hebreeuws een andere terminal"),
    "bidi_reads_backwards": ("als Perzisch, Arabisch of Hebreeuws achterstevoren staat, is de "
                             "eigen bidi-weergave van de terminal uit: stel LINECAST_BIDI=linecast "
                             "in"),
    "bidi_linecast": ("linecast ordent en verbindt de letters en vraagt de terminal ze ongewijzigd "
                      "te tekenen"),
    "bidi_tmux": ("binnen tmux bereikt de vraag de buitenste terminal alleen met 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "getijden {units} ({source})",
    "location_auto": "auto (IP-geolocatie)",
    "nothing_set": "niets ingesteld",
    "providers_skipped": "overgeslagen (--offline)",
}
