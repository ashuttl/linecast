"""German.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Deutsch"


SETTINGS = {
    "decimal": ",",
}


DAY_NAMES = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


FULL_DAY_NAMES = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]


MONTHS = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun",
          "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]
FULL_MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni",
               "Juli", "August", "September", "Oktober", "November", "Dezember"]


# German Wikipedia's spellings (Iranischer Kalender), without its
# macrons and dots
SOLAR_HIJRI_MONTHS = {
    "farvardin": "Farwardin",
    "ordibehesht": "Ordibehescht",
    "khordad": "Chordad",
    "tir": "Tir",
    "mordad": "Mordad",
    "shahrivar": "Schahriwar",
    "mehr": "Mehr",
    "aban": "Aban",
    "azar": "Azar",
    "dey": "Dey",
    "bahman": "Bahman",
    "esfand": "Esfand",
}


MONTH_DAY = "{day}. {month}"


MOON_PHASES = ["Neumond", "Zunehmende Sichel", "Erstes Viertel", "Zunehmender Mond",
               "Vollmond", "Abnehmender Mond", "Letztes Viertel", "Abnehmende Sichel"]


HELP = {
    "settings": "Einstellungen",
    "save_settings": "Änderungen speichern",
    "unsaved": "nicht gespeichert",
    "saved": "gespeichert",
    "settings_saved": "Als Standard gespeichert.",
    "hint_colors": "Farben",
    "hint_mode": "Modus",
    "hint_view": "Ansicht wechseln",
    "weather_views": "Vorhersage / Monat / Jahr",
    "month_colors": "Temperatur / Abweichung vom Mittel",
    "history_refresh": "stündliche Wetterhistorie aktualisieren",
    "hint_help": "Hilfe",
    "key_wheel": "Rad",
    "key_space": "Leertaste",
    "key_hover": "Zeigen",
    "key_click": "Klick",
    "key_drag": "Ziehen",
    "key_enter": "Eingabe",
    "forecast": "Vorhersage durchsehen",
    "now": "zur Gegenwart zurück",
    "alert": "Warnung lesen",
    "radar_hover": "Warnungen, Temperatur und Wind lesen",
    "browser": "Warnung im Browser öffnen",
    "refresh": "Vorhersage aktualisieren",
    "time30": "Zeit um 30 Minuten ändern",
    "time15": "Zeit um 15 Minuten ändern",
    "year": "Tages- / Jahresansicht",
    "bar_colors": "Balkenfarben",
    "sun_times": "Sonnenaufgang und -untergang",
    "turn_moon": "Mond drehen",
    "hide_text": "Text aus- / einblenden",
    "calendar": "Scheibe / Kalender",
    "months": "Monat wechseln",
    "years": "Jahr wechseln",
    "days": "Tag wechseln",
    "ends": "Anfang / Ende",
    "tide_views": "Tages- / Monats- / Jahresansicht / Zusammensetzung",
    "tide_views_no_year": "Tages- / Monatsansicht",
    "tide_times": "Wasserstand zu dieser Stunde",
    "moon_times": "Phase und Auf- / Untergang",
    "day": "Tag in der Mondansicht öffnen",
    "look": "umsehen",
    "target": "zum Objekt; nochmals zum Aufgang",
    "figures": "Sternbildfiguren / Namen",
    "cultures": "Himmelstraditionen",
    "calendars": "traditionelle Kalender",
    "play_time": "Zeit: Stunde / Tag / Woche pro Sekunde",
    "compass": "Blick N, NO, O, SO, S, SW, W, NW",
    "zenith": "zum Zenit schauen",
    "moon": "zum Mond schauen, wenn er aufgegangen ist",
    "frames": "Einzelbilder und Pause",
    "play": "Wiedergabe / Pause (zur Gegenwart)",
    "temperature": "Temperaturschicht",
    "wind": "Windschicht",
    "alerts": "Warnungsschicht",
    "theme": "Thema wählen",
    "satellite": "Radar / Satellit",
    "help_title": "Tasten",
    "help_close": "Esc schließen",
    "help_pan": "verschieben",
    "help_hover": "benennen",
    "help_zoom": "Zoom",
    "help_search": "suchen",
    "help_keys": "diese Liste",
    "help_quit": "beenden",
}


WEATHER = {
    "month_temperature": "Stündliche Temperatur",
    "month_departure": "Abweichung vom Stundenmittel {span}",
    "month_from_average": "{value} vom Mittel",
    "month_at_average": "Mittel",
    "month_estimate": "Aktuelle Modellschätzung",
    "month_repeat": "Doppelte Uhrzeit: Mittelwert beider Messwerte",
    "month_small": "Diese Ansicht benötigt mindestens {cols} Spalten und {rows} Zeilen.",
    "month_loading": "Stündliche Wetterhistorie wird geladen…",
    "month_unavailable": "Stündliche Wetterhistorie nicht verfügbar.",
    "month_partial": "Ein Teil der stündlichen Wetterhistorie ist nicht verfügbar.",
    "month_average": "Mittelwert: gleiche Uhrzeit, Datum innerhalb von sieben Tagen, zehn Jahre.",
    "month_rows": "Zwei Tage pro Zeile bei niedrigen Fenstern; beide per Maus ablesen.",
    "month_missing": "Fehlende Stunden bleiben leer; doppelte Uhrzeiten werden gemittelt.",
    "month_extremes": "Rechte Spalte: niedrigster und höchster Stundenwert jeder Zeile.",
    "today": "Heute",
    "today_short": "Heu",
    "forecast_stale": "Diese Vorhersage stammt von {day}; eine neuere konnte nicht abgerufen werden.",
    "forecast_stale_at": "Diese Vorhersage stammt von {day}; eine neuere konnte um {time} nicht abgerufen werden.",
    "forecast_fetching": "Neuere Vorhersage wird abgerufen…",
    "alerts_unavailable": "Warnungen konnten nicht abgerufen werden.",
    "alerts_stale": "Warnungen, Stand {when}; neuere konnten nicht abgerufen werden.",
    "retry_run": "Zum erneuten Versuch noch einmal ausführen.",
    "retry_key": "r drücken, um es erneut zu versuchen.",
    "credit_forecast": "Wetterdaten von {source}",
    "credit_alerts": "Warnungen: {source}",
    "credit_current": "Aktuelles Wetter: {source}",
    "credit_observed": "Beobachtet um {time} in {place}, {distance} entfernt",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "feels": "gefühlt",
    "wind": "Wind",
    "gusts": "Böen",
    "humidity": "Feuchte",
    "chance": "{p} Wahrscheinlichkeit",
    "chance_of": "{p} Wahrscheinlichkeit für {what}",
    "cloud": "Wolken {p}",
    "heaviest_around": "am stärksten gegen {time}",
    "amount_between": "{amount} zwischen {a} und {b}",
    "amount_all_day": "{amount} über den Tag",
    "dew_pt": "Taupkt",
    "uv": "UV",
    "aqi": "LQI",
    "until": "bis {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "Durch die hohe Luftfeuchtigkeit fühlt es sich wärmer an",
    "feels_sun": "In der Sonne fühlt es sich wärmer an",
    "feels_wind": "Durch den Wind fühlt es sich kühler an",
    "feels_dry": "Durch die trockene Luft fühlt es sich kühler an",
    "feels_wind_cold": "Durch den Wind fühlt es sich kälter an",
    "feels_dry_cold": "Durch die trockene Luft fühlt es sich kälter an",
    # Comparative line
    "same_temp": "etwa so hoch wie {ref_day}",
    "bit_warmer": "etwas höher als {ref_day}",
    "bit_cooler": "etwas niedriger als {ref_day}",
    "warmer": "höher als {ref_day}",
    "cooler": "niedriger als {ref_day}",
    "much_warmer": "deutlich höher als {ref_day}",
    "much_cooler": "deutlich niedriger als {ref_day}",
    "today_subj": "Heute",
    "tomorrow_subj": "Morgen",
    "yesterday": "gestern",
    "today_ref": "heute",
    "will_be": "{subject} liegt die Höchsttemperatur {comparison}",
    # Precipitation line
    "ending": "{desc}, {time} abklingend",
    "continuing": "Den ganzen Tag {desc}",
    "ending_becoming": "{desc}, {peak_time} {peak}, {time} abklingend",
    "continuing_becoming": "Erst {desc}, {peak_time} dann den restlichen Tag über {peak}",
    "starting": "{time} wahrscheinlich {desc}",
    "starting_becoming": "{time} wahrscheinlich {desc}, {peak_time} {peak}",
    "shortly": "in Kürze",
    "in_about_an_hour": "in etwa einer Stunde",
    "in_a_couple_hours": "in ein paar Stunden",
    "around": "gegen {time}",
    "around_noon": "gegen Mittag",
    # Tomorrow's hours by the clock, and a span of hours in one day,
    # its "Uhr" said once: "von 7 bis 10 Uhr"
    "around_tomorrow": "morgen gegen {time}",
    "span_hours": "von {from} bis {end}",
    "span_hours_tomorrow": "morgen von {from} bis {end}",
    "noon": "Mittag",
    # A span starts at the hour: "von 12 bis 14 Uhr", but "bis Mittag"
    "noon_from": "12\u00a0Uhr",
    "midnight": "Mitternacht",
    "same_time": "dabei",
    # After the word for "by": the snow that is down by then
    "same_time_by": "dahin",
    "overnight": "in der Nacht",
    "early_tomorrow_morning": "morgen früh",
    "tomorrow_morning": "morgen Vormittag",
    "tomorrow_afternoon": "morgen Nachmittag",
    "tomorrow_evening": "morgen Abend",
    "on_day": "am {day}",
    # Past precip
    "past_precip": "In den letzten 24\u00a0Stunden fielen {amt} {ptype}",
    "snow": "Schnee",
    "rain": "Regen",
    "mixed_precip": "Mischniederschlag",
    # Daily precip types
    "Snow": "Schnee",
    "Rain": "Regen",
    "Mix": "Mix",
    # Alert modal hints
    "q_to_close": "q zum Schließen",
    "o_to_open": "o zum Öffnen im Browser",
    "scroll": "scrollen",
    "space_to_now": "Leertaste für jetzt",
    # Historical comparison
    "hist_near_avg": "nahe am Durchschnitt",
    "hist_above_avg": "{diff} über dem Durchschnitt",
    "hist_below_avg": "{diff} unter dem Durchschnitt",
    "avg": "Ø",
    "of_water": "{amt} Wasser",
    "degrees": "{n}\u00a0Grad",
    "warmer_by": "{diff} höher als {ref_day}",
    "cooler_by": "{diff} niedriger als {ref_day}",
    "starting_chance": "{time} {desc} möglich",
    "starting_chance_becoming": "{time} {desc} möglich, {peak_time} {peak}",
    "starting_sure": "{time} {desc}",
    "starting_sure_becoming": "{time} {desc}, {peak_time} {peak}",
    "continuing_night": "Die ganze Nacht {desc}",
    "continuing_night_becoming": "Erst {desc}, {peak_time} dann die restliche Nacht über {peak}",
    "more_later": "{time} erneut {desc}",
    # The end of rain still to come, said after its start
    "starting_ending": "{sentence}, {time} abklingend",
    # The snowfall on the sentence about the snow; the inch keeps its mark
    "snow_about": "etwa {amt}",
    "snow_about_inch": "etwa 1″",
    "snow_under_inch": "weniger als 1″",
    "snow_by": "Bis {time} {amount} Neuschnee",
    "snow_first": "Zunächst {amount} Neuschnee",
    "snow_more_ending": "{sentence}, bis dahin noch {amount} Neuschnee",
    "snow_more_by": "{sentence}, bis {time} noch {amount} Neuschnee",
    "snow_in_all": "{sentence}, insgesamt {amount} Neuschnee",
    "fog_ending": "Der Nebel löst sich {time} auf",
    "fog_continuing": "Den ganzen Tag Nebel",
    "fog_continuing_night": "Die ganze Nacht Nebel",
    "fog_starting": "{time} Nebel",
    "fog_starting_ending": "{time} Nebel, der sich {end} auflöst",
    "then_early_morning": "am frühen Morgen",
    "then_morning": "am Vormittag",
    "then_later_morning": "im Laufe des Vormittags",
    "then_afternoon": "am Nachmittag",
    "then_later_afternoon": "im Laufe des Nachmittags",
    "then_evening": "am Abend",
    "then_later_evening": "im Laufe des Abends",
    "this_morning": "heute Vormittag",
    "this_afternoon": "heute Nachmittag",
    "this_evening": "heute Abend",
    "tonight": "heute Nacht",
    "sky_clearing": "Es klart {time} auf",
    "sky_clouding": "Es zieht {time} zu",
    "on_full_day": "am {day}",
    "rain_next_chance": "{time} {desc} möglich",
    "rain_next_likely": "{time} wahrscheinlich {desc}",
    "rain_next": "{time} {desc}",
    "on_two_days": "am {first} und {second}",
    "from_day_to_day": "von {first} bis {last}",
    "rain_run_heaviest": "{sentence}, am stärksten {day}",
    "tomorrow_and_day": "morgen und am {second}",
    "from_tomorrow_to_day": "von morgen bis {last}",
    "on_tomorrow": "morgen",
    "rain_run_with": "{sentence}, {day} auch {with}",
    "rain_run_then": "{sentence}, {day} dann {with}",
    "rain_run_heaviest_with": "{sentence}, am stärksten {day}, dazu {with}",
    "gusts_to": "{time} Böen bis {speed}",
    "with_gusts": "{sentence}, dazu Böen bis {speed}",
    "freeze_tonight": "{time} Frost bis {temp}",
    "freeze_light": "{time} leichter Frost",
    "feels_ahead_hot": "{time} fühlt es sich wie {temp} an",
    "feels_ahead_hot_humid": "{time} fühlt es sich durch die hohe Luftfeuchtigkeit wie {temp} an",
    "feels_ahead_hot_sun": "{time} fühlt es sich in der Sonne wie {temp} an",
    "feels_ahead_cold": "{time} fühlt es sich wie {temp} an",
    "feels_ahead_cold_wind": "{time} fühlt es sich durch den Wind wie {temp} an",
    "will_be_then": "Die Höchsttemperatur liegt dann {comparison}",
    "high_up_to": "{time} steigt die Temperatur auf {temp}",
    "high_only_up_to": "{time} steigt die Temperatur nur auf {temp}",
    "highs_warmer": "{day} wärmer",
    "highs_cooler": "{day} kühler",
    "highs_much_warmer": "{day} deutlich wärmer",
    "highs_much_cooler": "{day} deutlich kühler",
    "highs_then_cooler": "{change}, {then} wieder kühler",
    "highs_then_warmer": "{change}, {then} wieder wärmer",
    "ending_heavier": "{desc}, {peak_time} stärker, {time} abklingend",
    "continuing_heavier": "Den ganzen Tag {desc}, {peak_time} stärker",
    "continuing_night_heavier": "Die ganze Nacht {desc}, {peak_time} stärker",
    "starting_heavier": "{time} wahrscheinlich {desc}, {peak_time} stärker",
    "starting_chance_heavier": "{time} {desc} möglich, {peak_time} stärker",
    "starting_sure_heavier": "{time} {desc}, {peak_time} stärker",
    "loading": "Wird geladen",
    "alert_unnamed": "Unbekannt",
}


CONDITIONS = {
    0: "Wolkenlos", 1: "Heiter", 2: "Wolkig", 3: "Bedeckt",
    45: "Nebel", 48: "Gefrierender Nebel",
    51: "Leichter Nieselregen", 53: "Nieselregen", 55: "Starker Nieselregen",
    56: "Gefrierender Nieselregen", 57: "Gefrierender Nieselregen",
    61: "Leichter Regen", 63: "Regen", 65: "Starker Regen",
    66: "Gefrierender Regen", 67: "Gefrierender Regen",
    71: "Leichter Schneefall", 73: "Schneefall", 75: "Starker Schneefall", 77: "Schneegriesel",
    80: "Leichte Schauer", 81: "Schauer", 82: "Starke Schauer",
    85: "Schneeschauer", 86: "Starke Schneeschauer",
    95: "Gewitter", 96: "Gewitter", 99: "Gewitter",
    "mostly_cloudy": "Stark bewölkt",
}


PRECIP = {
    51: "leichter Nieselregen", 53: "Nieselregen", 55: "starker Nieselregen",
    56: "gefrierender Nieselregen", 57: "gefrierender Nieselregen",
    61: "leichter Regen", 63: "Regen", 65: "starker Regen",
    66: "gefrierender Regen", 67: "gefrierender Regen",
    71: "leichter Schneefall", 73: "Schneefall", 75: "starker Schneefall", 77: "Schneegriesel",
    80: "leichte Schauer", 81: "Schauer", 82: "starke Schauer",
    85: "Schneeschauer", 86: "starke Schneeschauer",
    95: "Gewitter", 96: "Gewitter", 99: "Gewitter",
}


LOCATIONS = {
    "locations": "Orte",
    "add": "Ort hinzufügen",
    "clear": "Letzte Orte löschen",
    "loading": "{name} wird geladen…",
    "failed": "Wetter für {name} konnte nicht geladen werden. Bitte erneut versuchen.",
    "save": "{name} als Standard speichern",
    "saved": "{name} ist jetzt der Standardort für alle Ansichten.",
    "save_failed": "Der Standardort konnte nicht gespeichert werden. Bitte erneut versuchen.",
    "place_failed": "{name} konnte nicht geladen werden. Bitte erneut versuchen.",
}


RADAR = {
    "loading": "lädt…",
    "hint": "Leertaste Play/Pause · scrollen/←→ Schritt · +/- Zoom · Ziehen verschiebt / wasd · 1 Temp · 2 Wind · c Thema · v Satellit · q beenden",
    "theme": "Thema",
    "now": "jetzt",
    "near": "{dist} {unit} {dir} von {name}",
    "compass": "N NO O SO S SW W NW",
    "forecast": "Prognose",
    "echo_pct": "{pct}% Echo",
    "cloud_pct": "{pct}% Wolken",
    "water": "Wasser",
    "radar_unavailable": "Radar nicht verfügbar ({err})",
    "credit_model": "Niederschlagsmodell von {source} (hier kein Radar)",
    "no_frames": "keine Radarbilder verfügbar",
}


MAPS = {
    "hint": "wasd · v Ansicht · / Suche · ? Hilfe",
    "hint_route": "r Route · n löschen",
    "credit_terrain": "Gelände: {source}",
    "credit_lights": "Lichter: {source}",
    "credit_clouds": "Wolken: {source}",
    "credit_lake_depths": "Seetiefen: {source}",
    "credit_directions": "Routen {source}",
    "unavailable": "Gelände nicht verfügbar ({err})",
    "streets_unavailable": "Kacheln nicht verfügbar ({err})",
    "offline": "keine Kacheln",
    "mode_terrain": "Gelände",
    "mode_street": "Karte",
    # The place stands free, after a colon: "über" would ask for its article
    "sun_over": "Sonne im Zenit: {place}",
    "search_prompt": "Orte suchen",
    "search_dest_prompt": "Ziel suchen",
    "search_origin_prompt": "Start suchen",
    "search_hint": "↑↓ wählen · Enter los · Esc schließen",
    "search_none": "keine Treffer",
    "search_error": "Suche nicht verfügbar",
    "dir_wait": "berechne…",
    "dir_none": "keine Route",
    "dir_unavailable": "Routing nicht verfügbar",
    "profile_car": "mit dem Auto",
    "profile_bike": "mit dem Rad",
    "profile_foot": "zu Fuß",
    "dir_from": "von",
    "dir_to": "nach",
    "dir_mode": "Modus",
    "steps_hint": "↑↓ Schritt · Esc schließen",
    "help_zoom_pointer": "Zoom am Zeiger",
    "help_reset": "zurück zum Start",
    "help_view": "Karte · Gelände",
    "help_labels": "Beschriftungen & Linien",
    "help_sky": "Tageslicht · Wolken",
    "sky_daylight": "Tageslicht",
    "sky_clouds": "Wolken",
    "help_spin": "Globus drehen",
    "help_directions": "Route",
    "help_origin": "Start festlegen",
    "help_profile": "Fortbewegung",
    "poi_airport": "Flughafen",
    "poi_peak": "Gipfel",
    "poi_station": "Bahnhof",
    "poi_hospital": "Krankenhaus",
    "poi_civic": "Amt · Schule",
    "poi_lodging": "Unterkunft",
    "poi_notable": "Museum · Sehenswürdiges",
    "poi_worship": "Gotteshaus",
    "poi_ferry": "Fähre · Hafen",
    "poi_other": "Ort",
    "poi_capital": "Hauptstadt",
    "hov_motorway": "Autobahn",
    "hov_ramp": "Auffahrt",
    "hov_trunk": "Schnellstraße",
    "hov_primary": "Hauptstraße",
    "hov_secondary": "Nebenstraße",
    "hov_minor": "Straße",
    "hov_service": "Wirtschaftsweg",
    "hov_path": "Weg",
    "hov_rail": "Bahnstrecke",
    "hov_transit": "Nahverkehrslinie",
    "hov_ferry": "Fähre",
    "hov_river": "Fluss",
    "hov_stream": "Bach",
    "hov_runway": "Startbahn",
    "hov_taxiway": "Rollbahn",
    "hov_border": "Grenze",
    "hov_coast": "Küste",
    "hov_water": "Wasser",
    "hov_park": "Park",
    "hov_building": "Gebäude",
    "hov_urban": "Siedlung",
}


TIDES = {
    "space_to_now": "Leertaste für jetzt",
    "waves": "Wellen",
    "swell": "Dünung",
    "water": "Wasser",
    "tide_model": "Open-Meteo-Gezeitenmodell",
    "model_point": "Gezeitenmodell",
    "station_id": "Station {id}",
    "loading": "Wird geladen",
    "no_tides": "Keine Gezeitenvorhersage für {name}.",
    "load_failed": "Gezeiten für {name} konnten nicht geladen werden. Bitte erneut versuchen.",
    "high": "Hochwasser",
    "low": "Niedrigwasser",
    "no_data": "Keine Gezeitendaten",
    "flood_stage": "Überflutungsschwelle",
    "highest_on": "Höchststand {h} am {date}",
    "predicted": "Vorhersage",
    "measured": "Messung",
    "modeled": "Modell",
    "makeup_headline": "Was die Gezeiten hier bewegt",
    "makeup_twice": "Zweimal am Tag",
    "makeup_once": "Einmal am Tag",
    "makeup_moon": "Der Mond",
    "makeup_sun": "Die Sonne",
    "makeup_distance": "Abstand des Mondes",
    # The tilt of the path, not of the body, which would read as an axis or a tipped crescent
    "makeup_moon_tilt": "Neigung der Mondbahn",
    "makeup_sun_tilt": "Neigung der Sonnenbahn",
    "makeup_key_size": "Jede Höhe ist der halbe Tidenhub, den diese Ursache allein erzeugt.",
    "makeup_key_gain": "× vergleicht die Höhe mit dem gleichen Beitrag in einem idealisierten Ozean.",
    "makeup_key_sea": "Form und Tiefe des Meeres ändern, wie groß dieser Beitrag hier ausfällt.",
    "makeup_key_phases": "Neumond, Vollmond",
    "makeup_mark_near": "p",
    "makeup_key_near": "Mond in Erdnähe",
    "makeup_key_far": "am weitesten nördlich, südlich",
    "makeup_key_equator": "über dem Äquator",
}


SUNSHINE = {
    "today": "heute",
    "in_day": "in {n} Tag",
    "in_days": "in {n} Tagen",
    "day_ago": "vor {n} Tag",
    "days_ago": "vor {n} Tagen",
    "sky_night": "Nacht",
    "sky_astronomical": "astronomische Dämmerung",
    "sky_nautical": "nautische Dämmerung",
    "sky_civil": "bürgerliche Dämmerung",
    "sky_astronomical_dawn": "astronomische Morgendämmerung",
    "sky_nautical_dawn": "nautische Morgendämmerung",
    "sky_civil_dawn": "bürgerliche Morgendämmerung",
    "sky_astronomical_dusk": "astronomische Abenddämmerung",
    "sky_nautical_dusk": "nautische Abenddämmerung",
    "sky_civil_dusk": "bürgerliche Abenddämmerung",
    "sky_day": "Tag",
    "midnight_sun": "Mitternachtssonne",
    "polar_night": "Polarnacht",
    "solar_noon": "Sonnenhöchststand",
    "sunrise": "Sonnenaufgang",
    "sunset": "Sonnenuntergang",
}


HOURS = {"night": "Nacht", "in_time": "in {dur}", "koku": "1 koku", "fast": "Fasten",
         "midnight": "Mitternacht", "iftar": "Iftar",
         "candles": "Kerzen", "candle_lighting": "Kerzenzünden",
         "koku_half": "{name} ½"}


# The time of day before the bell's count, as in the kanji; the animal
# in the genitive
EDO_HOURS = {
    "ake_mutsu": "Morgengrauen sechs",
    "ake_mutsu_full": "Morgengrauen sechs, Stunde des Hasen",
    "asa_itsutsu": "Morgen fünf",
    "asa_itsutsu_full": "Morgen fünf, Stunde des Drachen",
    "asa_yotsu": "Morgen vier",
    "asa_yotsu_full": "Morgen vier, Stunde der Schlange",
    "hiru_kokonotsu": "Mittag neun",
    "hiru_kokonotsu_full": "Mittag neun, Stunde des Pferdes",
    "hiru_yatsu": "Tag acht",
    "hiru_yatsu_full": "Tag acht, Stunde der Ziege",
    "yuu_nanatsu": "Abend sieben",
    "yuu_nanatsu_full": "Abend sieben, Stunde des Affen",
    "kure_mutsu": "Dämmerung sechs",
    "kure_mutsu_full": "Dämmerung sechs, Stunde des Hahns",
    "yoru_itsutsu": "Nacht fünf",
    "yoru_itsutsu_full": "Nacht fünf, Stunde des Hundes",
    "yoru_yotsu": "Nacht vier",
    "yoru_yotsu_full": "Nacht vier, Stunde des Schweins",
    "yoru_kokonotsu": "Mitternacht neun",
    "yoru_kokonotsu_full": "Mitternacht neun, Stunde der Ratte",
    "yoru_yatsu": "Nacht acht",
    "yoru_yatsu_full": "Nacht acht, Stunde des Ochsen",
    "akatsuki_nanatsu": "Tagesanbruch sieben",
    "akatsuki_nanatsu_full": "Tagesanbruch sieben, Stunde des Tigers",
}


MOON = {
    "illuminated": "{pct} % beleuchtet",
    "age": "Tag {age} von {total}",
    "lunar_age": "Mondalter {age} T",
    "up_now": "Jetzt sichtbar",
    "above_horizon": "{alt}° über dem Horizont",
    "below_horizon": "Unter dem Horizont",
    "moonrise": "Mondaufgang",
    "moonset": "Monduntergang",
    "in_days": "in {days} T",
    "begins_at_sunset": "beginnt bei Sonnenuntergang",
    "in_time": "in {dur}",
    "year_day": "Tag {n} von {total}",
    "week_of_summer": "{n}. Sommerwoche",
    "week_of_winter": "{n}. Winterwoche",
    "light_of_moon": "zunehmender Mond",
    "dark_of_moon": "abnehmender Mond",
    "good_for": "Gut für {things}",
    "hold_off": "Abwarten mit {things}",
    "light_good": "Aussaat oberirdischer Kulturen, Veredeln, Umpflanzen",
    "light_hold": "Wurzelgemüse",
    "dark_good": "Wurzelgemüse, Schneiden, Jäten",
    "dark_hold": "Aussaat oberirdischer Kulturen",
    "solunar_major": "Solunar-Hauptzeit",
    "solunar_minor": "Nebenzeit",
    "spring_equinox": "Frühlingsanfang",
    "summer_solstice": "Sommeranfang",
    "autumn_equinox": "Herbstanfang",
    "winter_solstice": "Winteranfang",
    "lunar_date": "Monat {month}, Tag {day}",
    "lunar_date_leap": "Schaltmonat {month}, Tag {day}",
    "lunar_month_start": "M{month}",
    "thai_month": "Monat {month}",
    "thai_waxing": "{month} · zunehmend {day}",
    "thai_waning": "{month} · abnehmend {day}",
    # ZODIAC holds each animal with its article in the genitive
    "animal_year": "Jahr {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Heute Wan Phra",
    "hijri_date": "{day}. {month} {year} {era}",
    # nach der Hidschra, as German writes the Hijri era
    "hijri_era": "n. H.",
    "year_turn": "Nouruz {year}",
    "hebrew_date": "{day}. {month} {year}",
    "rosh_chodesh": "Rosch Chodesch {month}",
}


MOON_CALENDARS = {
    "chinese": "Chinesisch",
    "japanese": "Japanisch",
    "korean": "Koreanisch",
    "vietnamese": "Vietnamesisch",
    "thai": "Thailändisch",
    "hawaiian": "Hawaiisch",
    "samoan": "Samoanisch",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islamisch",
    "hebrew": "Jüdisch",
    "icelandic": "Isländisch",
    "almanac": "Old Farmer's Almanac",
    "none": "Keiner",
}


# German Wikipedia's names (Jieqi), with two changes.  The four starts
# of the seasons are "-beginn", not its "-anfang", which MOON gives the
# equinoxes and solstices beside them in the same panel; and Regenwasser,
# not its "Regen", which beside a date would read as a forecast.
SOLAR_TERMS = {
    "spring_equinox": "Frühlingstagundnachtgleiche",
    "clear_and_bright": "Klar und hell",
    "grain_rain": "Regen auf die Saat",
    "start_of_summer": "Sommerbeginn",
    "grain_buds": "Kleine Fülle",
    "grain_in_ear": "Ährenzeit",
    "summer_solstice": "Sommersonnenwende",
    "minor_heat": "Mäßige Hitze",
    "major_heat": "Große Hitze",
    "start_of_autumn": "Herbstbeginn",
    "end_of_heat": "Ende der Hitze",
    "white_dew": "Weißer Tau",
    "autumn_equinox": "Herbsttagundnachtgleiche",
    "cold_dew": "Kalter Tau",
    "frosts_descent": "Reif",
    "start_of_winter": "Winterbeginn",
    "minor_snow": "Mäßiger Schnee",
    "major_snow": "Großer Schnee",
    "winter_solstice": "Wintersonnenwende",
    "minor_cold": "Mäßige Kälte",
    "major_cold": "Große Kälte",
    "start_of_spring": "Frühlingsbeginn",
    "rain_water": "Regenwasser",
    "awakening_of_insects": "Erwachen der Insekten",
}


# German Wikipedia's names where it has them (Mondfest, Drachenbootfest,
# Fest der Hùng-Könige); the Korean, Japanese, and Vietnamese names
# stand as they are, as German writes them
LUNAR_FESTIVALS = {
    "chinese_new_year": "Chinesisches Neujahr",
    "lantern_festival": "Laternenfest",
    "dragon_boat": "Drachenbootfest",
    "qixi": "Qixi",
    "mid_autumn": "Mondfest",
    "double_ninth": "Chongyangfest",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Fest der Hùng-Könige",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Mondfest",
    "kitchen_gods": "Tag der Küchengötter",
}


# German Wikipedia's titles, which take the Pali names
THAI_FESTIVALS = {
    "makha": "Magha Puja",
    "visakha": "Vesakh",
    "asalha": "Asalha Puja",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loi Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Quelle: {site}",
}


# In the genitive with the article, for animal_year: "Jahr des Pferdes"
ZODIAC = {
    "rat": "der Ratte",
    "ox": "des Ochsen",
    "tiger": "des Tigers",
    "rabbit": "des Hasen",
    "dragon": "des Drachen",
    "snake": "der Schlange",
    "horse": "des Pferdes",
    "goat": "der Ziege",
    "monkey": "des Affen",
    "rooster": "des Hahns",
    "dog": "des Hundes",
    "pig": "des Schweins",
}


# German Wikipedia's spellings (Islamischer Kalender)
HIJRI_MONTHS = {
    "muharram": "Muharram",
    "safar": "Safar",
    "rabi_al_awwal": "Rabīʿ al-awwal",
    "rabi_al_thani": "Rabīʿ ath-thānī",
    "jumada_al_ula": "Dschumādā l-ūlā",
    "jumada_al_thani": "Dschumādā th-thāniya",
    "rajab": "Radschab",
    "shaban": "Schaʿbān",
    "ramadan": "Ramadan",
    "shawwal": "Schawwāl",
    "dhu_al_qadah": "Dhū l-Qaʿda",
    "dhu_al_hijjah": "Dhū l-Hiddscha",
}


# Zuckerfest, the name most German readers know, rather than Wikipedia's
# Fest des Fastenbrechens, which a day's cell in the month grid cuts to
# "Fest de"
HIJRI_OBSERVANCES = {
    "new_year": "Islamisches Neujahr",
    "ashura": "Aschura",
    "mawlid": "Maulid an-Nabī",
    "ramadan": "Ramadanbeginn",
    "qadr": "Lailat al-Qadr",
    "eid_fitr": "Zuckerfest",
    "arafah": "Tag von Arafat",
    "eid_adha": "Opferfest",
}


# German Wikipedia's titles
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nouruz",
    "sizdah_bedar": "Sizdah bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehrgan",
    "yalda": "Yalda-Nacht",
    "sadeh": "Sadeh-Fest",
    "chaharshanbe_suri": "Tschahar Schanbe Suri",
}


SKY = {
    "sun": "Sonne", "moon": "Mond",
    "mercury": "Merkur", "venus": "Venus", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturn", "uranus": "Uranus",
    "neptune": "Neptun",
    "facing": "Blick nach {dir}",
    "field_of_view": "{deg}° Sichtfeld",
    "overhead": "im Zenit",
    "planets_none": "keine Planeten am Himmel",
    "star": "Stern",
    # The magnitude after the number, as German star charts write it
    "magnitude": "{mag} mag",
    "search_prompt": "Name oder Katalognummer",
    "search_none": "nichts unter diesem Namen",
    "rises_at": "{name} geht um {time} im {dir} auf",
    "never_rises": "{name} geht hier nie auf",
    "search_jump": "noch einmal Eingabe für diesen Moment",
    "tradition": "Tradition",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "Belarussisch",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Chinesisch",
    "chinese-modern": "Chinesisch (modern)",
    "hawaiian": "Hawaiisch",
    "indian": "Vedisch (Indien)",
    "japanese": "Japanische Mondstationen",
    "mandar": "Mandar",
    "maori": "Māori",
    "mongolian": "Mongolisch",
    "norse": "Altnordisch",
    "romanian": "Rumänisch",
    "ruelle": "Ruelle",
    "sami": "Samisch",
    "siberian": "Sibirisch",
    "tongan": "Tongaisch",
    "tukano": "Tukano",
    "snt": "Westlich (Sky & Telescope)",
    "rey": "Westlich (H.A.Rey)",
}


# German Wikipedia's spellings (Jüdischer Kalender)
HEBREW_MONTHS = {
    "nisan": "Nissan",
    "iyar": "Ijjar",
    "sivan": "Siwan",
    "tammuz": "Tammus",
    "av": "Av",
    "elul": "Elul",
    "tishrei": "Tischri",
    "cheshvan": "Cheschwan",
    "kislev": "Kislew",
    "tevet": "Tevet",
    "shevat": "Schevat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosch ha-Schana",
    "yom_kippur": "Jom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Schmini Azeret",
    "simchat_torah": "Simchat Tora",
    "shemini_atzeret_simchat_torah": "Schmini Azeret / Simchat Tora",
    "hanukkah": "Chanukka",
    "tu_bishvat": "Tu biSchevat",
    "purim": "Purim",
    "pesach": "Pessach",
    "shavuot": "Schawuot",
    "tisha_bav": "Tischa beAv",
}


# The command line.  Help in the infinitive, as German command-line
# tools write it ("diese Hilfe anzeigen und beenden"); "Standard" for
# the default, as LOCATIONS has it.
CLI = {
    "or_two": "{first} oder {last}",
    "or_more": "{rest} oder {last}",

    "usage_description": ("linecast {version} — Wetter, Sonnenlicht, Mond, Himmel, Gezeiten, "
                          "Radar und Karten für das Terminal"),
    "section_commands": "Befehle",
    "section_settings": "Einstellungen (ohne Wert anzeigen, mit Wert festlegen)",
    "section_housekeeping": "Verwaltung",
    "usage_epilog": ("Für einen einzelnen Aufruf ersetzt eine Option eine Einstellung: "
                     "--location \"München\" oder 41.88,-87.63, --lang fr, --imperial, --24h. "
                     "Jeder Befehl zeigt mit --help seine Optionen."),
    "moon_tonight": "{icon} {name}, {percent} beleuchtet",
    "blurb_weather": "Wetter jetzt, Temperaturverlauf, Vorhersage und Warnungen",
    "blurb_sunshine": "Der Sonnenbogen, von Dämmerung zu Dämmerung, oder das ganze Jahr",
    "blurb_moon": "Der Mond heute Nacht, Auf- und Untergang und Monatskalender",
    "blurb_sky": "Sterne, Planeten und Milchstraße, wie sie von hier aus zu sehen sind",
    "blurb_tides": "Gezeitenkurve der nächsten Station, sonst eines globalen Modells",
    "blurb_radar": "Wetterradar auf der Karte, letzte und nächste Stunde",
    "blurb_maps": "Straßenkarten, Gelände mit Schummerung und Routen",
    "blurb_link": "weather, moon, … als Kurzbefehle neben linecast anlegen",
    "blurb_doctor": "Wo Dateien liegen, was das Terminal kann, welche Dienste antworten",
    "blurb_completion": "Shell-Vervollständigung: bash, zsh, fish oder nushell",
    "blurb_location": "Ein fester Ort statt des Orts, den die IP-Adresse nahelegt",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: die Einheit für Wind, unabhängig von den übrigen Einheiten",
    "blurb_clock": "12-Stunden- oder 24-Stunden-Format",
    "blurb_week": "{choices}: womit die Woche in der Monatsansicht des Mondes beginnt",
    "blurb_dewpoint": ("{choices}: der Taupunkt als blasse Linie hinter der stündlichen "
                       "Temperaturkurve"),
    "blurb_dates": "{choices}: der Kalender für Datumsangaben (auf Persisch standardmäßig solar-hijri)",
    "blurb_digits": "latin (0-9) oder native: die Ziffern für Zahlen (auf Persisch standardmäßig native, ۰-۹)",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: der traditionelle Kalender, dem der Mond folgt",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong, siebzehn weitere oder none: "
                      "wessen Sternbilder der Himmel zeigt"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili oder none: "
                    "die Stundenzählung, nach der sunshine den Tag einteilt"),

    "argparse_usage": "Aufruf: ",
    "argparse_options": "Optionen",
    "argparse_positionals": "Positionsargumente",
    "argparse_error": "{prog}: Fehler: {message}",

    "help_flag": "diese Hilfe anzeigen und beenden",
    "version_flag": "die Versionsnummer anzeigen und beenden",
    "debug_flag": "Diagnoseinformationen auf stderr ausgeben",

    "view_epilog": "In einer Live-Ansicht zeigt ? die Tasten; Esc schließt die Hilfe.",
    "group_units_clock_language": "Einheiten, Uhrzeit und Sprache",
    "group_units_language": "Einheiten und Sprache",
    "group_clock_language": "Uhrzeit und Sprache",
    "group_language": "Sprache",
    "group_icons_colors": "Symbole und Farben",
    "group_output": "Ausgabe",
    "group_other": "Sonstiges",

    "location_help": "Ort als 'lat,lng' oder Ortsname",
    "celsius_help": "Temperaturen in Celsius, unabhängig von den übrigen Einheiten",
    "fahrenheit_help": "Temperaturen in Fahrenheit, unabhängig von den übrigen Einheiten",
    "kn_knots": "kn (Knoten)",
    "wind_units_help": ("{choices}\nWindgeschwindigkeiten in dieser Einheit, unabhängig von den "
                        "übrigen Einheiten. Standard: mph bei imperialen Einheiten; bei "
                        "metrischen m/s in den Sprachen, deren Vorhersagen sie verwenden, sonst "
                        "km/h; 'linecast wind' speichert eine Wahl"),
    "clock_24_help": "24-Stunden-Uhr",
    "clock_12_help": "12-Stunden-Uhr",
    "lang_help": ("{codes}; oder eine regionale Variante: {variants}\nDie Sprache, die "
                  "linecast spricht. Standard: die des Terminals; 'linecast language' speichert "
                  "eine Wahl"),
    "icons_help": ("Nerd-Font-Glyphen, Standard-Emoji oder einfaches Unicode. Standard: was das "
                   "Terminal darstellen kann; 'linecast icons' speichert eine Wahl"),
    "classic_colors_help": "eine feste Palette statt einer, die zu den Farben des Terminals passt",
    "print_help": "einmal ausgeben statt der Live-Ansicht",
    "width_help": "Breite in Zellen oder Prozent des Terminals, z. B. 80 oder 50% (impliziert --print)",
    "height_help": "Höhe in Zellen oder Prozent des Terminals, z. B. 24 oder 50% (impliziert --print)",
    "oneline_help": "eine einzelne Zeile, für eine Statusleiste oder einen Prompt",
    "prose_help": "die Vorhersage als Text ausgeben; folgt --oneline, wenn beides angegeben ist",
    "json_help": "maschinenlesbare JSON-Ausgabe (impliziert --print)",
    "search_help": "einen Ort suchen und beenden",

    "zoom_invalid": "Grad über 0 erwartet, erhalten: {value}",
    "dimension_invalid": "positive Zellenzahl oder Prozentangabe erwartet (0 < % <= 100)",
    "wind_units_invalid": "{choices} erwartet, erhalten: {value}",
    "flags_together": "{first} kann nicht mit {second} kombiniert werden",
    "size_flags_together": ("--width und --height bestimmen die Größe einer Ansicht; nicht mit "
                            "{flags} verwendbar"),
    "view_flag_refused_today": ("{flag} hat keine Ausgabe als {mode} ({flag} ist eine Ansicht; "
                                "{mode} beschreibt den heutigen Tag)"),
    "view_flag_refused_now": ("{flag} hat keine Ausgabe als {mode} ({flag} ist eine Ansicht; "
                              "{mode} beschreibt den jetzigen Moment)"),

    "weather_metric_help": "metrische Einheiten: Celsius, km/h (in manchen Sprachen m/s), mm",
    "weather_imperial_help": "imperiale Einheiten: Fahrenheit, mph, Zoll",
    "weather_temp_range_help": ("Skala des Temperaturgraphen: ein typisches Jahr hier (climate), "
                                "nur diese Vorhersage (forecast) oder -40 bis 50 °C (world). "
                                "Standard: auto, also climate, wenn das Fenster hoch genug dafür "
                                "ist"),
    "weather_no_shading_help": "keine Tag- und Nachtschattierung hinter dem Stundengraphen",
    "weather_dewpoint_help": "der Taupunkt als blasse Linie hinter der stündlichen Temperaturkurve",
    "weather_year_help": ("mit der Jahresansicht öffnen: Höchst- und Tiefstwerte und Niederschlag "
                          "im Vergleich zu den letzten zehn Jahren (v wechselt Vorhersage / Monat "
                          "/ Jahr)"),
    "weather_month_help": ("mit den stündlichen Temperaturen dieses Monats öffnen (Pfeile blättern "
                           "durch die Monate; m wechselt Temperatur / Abweichung)"),
    "weather_month_departure_help": ("mit den Abweichungen dieses Monats vom zehnjährigen "
                                     "Stundenmittel öffnen"),

    "tides_metric_help": "Höhen in Metern",
    "tides_imperial_help": "Höhen in Fuß",
    "tides_location_help": ("die nächstgelegene Station für 'lat,lng' oder einen Ortsnamen suchen "
                            "statt für den eigenen Standort"),
    "tides_station_help": "Stations-ID oder -name (jeder Anbieter)",
    "tides_search_help": "eine Station suchen und beenden; ohne Suchbegriff wie --nearby",
    "tides_nearby_help": "die nächsten Gezeitenstationen auflisten und beenden",
    "tides_month_help": ("mit der Monatsansicht öffnen: eine Zeile für die Gezeiten jedes Tages "
                         "(v wechselt die Ansichten)"),
    "tides_year_help": ("mit der Jahresansicht öffnen: vorhergesagter Tidenhub je Tag und gemessene "
                        "Extremwerte, wo vorhanden; erfordert eine Quelle mit ganzjährigen "
                        "Vorhersagen"),
    "tides_makeup_help": ("mit der Zusammensetzung öffnen: was die Gezeiten bewegt, über Monat, Jahr "
                          "und den langen Zyklus des Mondes; erfordert eine Quelle mit ganzjährigen "
                          "Vorhersagen"),

    "sunshine_no_text_help": "Begleittext ausblenden, Ort und Uhr bleiben (t schaltet um)",
    "sunshine_year_help": ("mit der Jahresansicht öffnen: jeder Tag des Jahres als Spalte aus Tag- "
                           "und Nachthimmel (v wechselt zwischen den Ansichten)"),
    "sunshine_dst_help": ("in der Jahresansicht Zeitumstellungen als Stufen zeigen, jeden Tag mit "
                          "seinem eigenen UTC-Versatz (Standard: der heutige Versatz das ganze "
                          "Jahr)"),
    "sunshine_hours_help": ("{choices}\nDen Tag in die Stunden einer Tradition einteilen. Die "
                            "Gebetszeiten nach einer bestimmten Konvention oder Rechtsschule, etwa "
                            "islamic-mwl, listet 'linecast hours --help'. Standard: die eigenen "
                            "der Sprache, falls vorhanden; 'linecast hours' speichert eine Wahl"),

    "moon_no_text_help": "den Text der Scheibenansicht ausblenden (t schaltet um; Kalender unverändert)",
    "moon_month_help": ("mit der Monatsansicht öffnen: ein Kalender der Mondphasen des Monats "
                        "(v wechselt zwischen den Ansichten)"),
    "moon_calendar_help": ("{choices}\nEinen traditionellen Kalender mit seinen Festen oder den "
                           "Old Farmer's Almanac hinzufügen. Standard: der eigene Kalender der "
                           "Sprache, falls vorhanden; 'linecast calendar' speichert eine Wahl"),
    "moon_week_start_help": ("der Tag, mit dem die Woche der Monatsansicht beginnt. Standard: wie "
                             "in den Kalendern des eigenen Landes; 'linecast week' speichert eine "
                             "Wahl"),

    "sky_facing_help": ("Blickrichtung: eine Himmelsrichtung (N, NE, E, …) oder ein Azimut in Grad "
                        "(Standard: der Mond, wenn er am Himmel steht, sonst ein heller Planet, "
                        "sonst Süden)"),
    "sky_at_help": ("mit einem Himmelsobjekt nach Name oder Katalognummer öffnen (Wega, Jupiter, "
                    "Orion, M31), passend gezoomt"),
    "sky_fov_help": ("wie viele Grad Himmel die Bildschirmbreite zeigt, 6 bis 236 (Standard 110; "
                     "live zoomen mit + und -)"),
    "sky_culture_help": ("{choices}\nDie Sternbilder und Sternnamen einer anderen Tradition statt "
                         "derer der IAU zeichnen; c blättert live durch sie. Standard: der "
                         "eigene Himmel der Sprache, falls vorhanden; 'linecast culture' "
                         "speichert eine Wahl"),

    "radar_metric_help": "metrische Einheiten: Celsius, km/h (in manchen Sprachen m/s), Kilometer",
    "radar_imperial_help": "imperiale Einheiten: Fahrenheit, mph, Meilen",
    "radar_zoom_help": "Breitengrade von oben nach unten (Standard 6)",
    "radar_theme_help": ("{choices}\nDie Farbskala für Regen und Schnee; t wählt live eine aus. "
                         "Standard: terminal, eine Skala aus der eigenen Palette des Terminals"),
    "radar_layer_help": ("{choices}\nWas die Karte zeigt: Regen und Schnee vom Radar oder das "
                         "stündliche Satellitenmosaik der Wolken; S wechselt live. Standard: radar"),
    "radar_layers_help": ("{choices}\nZusätzlich: die Temperatur als Färbung und der Wind als "
                          "Pfeile; 1 und 2 schalten sie live um. Standard: keine"),
    "radar_source_help": ("librewxr, rainviewer oder iem (NEXRAD, nur USA): eine einzige Quelle "
                          "für die Bilder statt der für den Ort gewählten, um zu vergleichen, was "
                          "jede zeigt"),

    "maps_metric_help": "metrische Einheiten: Kilometer und Meter",
    "maps_imperial_help": "imperiale Einheiten: Meilen und Fuß",
    "maps_no_text_help": "Kopf- und Fußzeile ausblenden (t schaltet um; f steuert die Beschriftungen)",
    "maps_zoom_help": ("Breitengrade von oben nach unten (Standard 0.05 in der Straßenansicht, 4 im "
                       "Gelände)"),
    "maps_view_help": ("eine Straßenkarte, Geländerelief oder now: der Geländeglobus mit Tageslicht "
                       "und Wolken, langsam drehend, Text und Beschriftungen ausgeblendet (t, f, Leertaste "
                       "schalten um). Standard: street"),
    "maps_to_help": "Route zu einem Ort oder 'lat,lng' vom Startpunkt aus",
    "maps_from_help": "Route von einem Ort oder 'lat,lng' aus (Standard: der eigene Standort)",
    "maps_profile_help": "{choices}: wie die Route zurückgelegt wird (Standard car)",

    "completion_description": ("Ein Vervollständigungsskript für die Shell ausgeben, das jeden "
                               "Befehl, jede Option und die Kurznamen abdeckt"),
    "completion_epilog": ("Bash und zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: das Skript unter "
                          "~/.config/nushell/completions speichern und in config.nu mit `use` "
                          "laden; es deckt die Kurznamen ab, die `linecast link` bis dahin "
                          "angelegt hat."),
    "completion_shell_help": "bash, zsh, fish oder nu (nushell)",
    "completion_unknown_shell": "linecast completion: unbekannte Shell '{shell}'",
    "completion_shells": "Erwartet wird eine von: {shells}",

    "link_description": "Die Kurzbefehle als Links auf linecast anlegen (oder entfernen)",
    "link_dir_help": "wohin die Links kommen (Standard: neben linecast)",
    "link_remove_help": "die von diesem Befehl angelegten Links entfernen",
    "link_in": "in {directory}:",
    "link_linked": "{name}: mit linecast verknüpft",
    "link_copied": "{name}: als Kopie von linecast angelegt",
    "link_kept": "bereits verknüpft: {names}",
    "link_refused": ("{name}: hier ist bereits etwas anderes installiert, unverändert gelassen "
                     "(stattdessen alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} ist nicht im PATH.",
    "link_removed": "entfernt: {names}",
    "link_none_removed": "nichts zu entfernen",
    "link_not_ours": "{name}: kein Link auf linecast, unverändert gelassen",
    "link_no_binary": ("linecast link braucht das installierte linecast-Programm; als `linecast "
                       "link` aufrufen, nicht über python -m."),
    "link_not_a_directory": "{directory} ist kein Verzeichnis.",
    "link_cannot_write": ("Schreiben in {directory} nicht möglich: {reason}. --dir legt die Links "
                          "in ein eigenes Verzeichnis im PATH, etwa ~/.local/bin."),

    "unknown_command": "linecast: unbekannter Befehl '{command}'",
    "did_you_mean": "Meinten Sie '{command}'?",
    "run_help": "'linecast --help' zeigt die Verwendung.",
    "place_not_found": "Keine Orte passend zu \"{query}\".",
    "place_off_planet": ("\"{query}\" liegt nicht auf diesem Planeten: die Breite reicht von -90 "
                         "bis 90, die Länge von -180 bis 180."),
    "search_failed": "Suche fehlgeschlagen: {error}",
    "location_unknown": "Der Standort konnte nicht ermittelt werden.",
    "weather_unavailable": "Wetterdaten konnten nicht abgerufen werden.",
    "search_usage_flag": "Aufruf: {prog} --location LAT,LNG",
    "search_usage_or": "  oder: linecast location set LAT,LNG",
    "search_usage": "Aufruf: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: ungültiges Profil '{profile}' — möglich sind {choices}",
    "maps_geocoder_unreachable": "maps: kein Geocoder für {flag} erreichbar",
    "radar_unknown_theme": "Unbekanntes Radarthema \"{theme}\". Themen: {themes}.",
    "radar_unknown_layers": "Unbekannte Radarschicht in \"{layers}\". Schichten: temp, wind.",
    "radar_unknown_layer": "Unbekannte Radarschicht. Schichten: radar, satellite.",
    "radar_unknown_source": "Unbekannte Radarquelle. Quellen: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "keine Richtung: {text}",
    "sky_not_found": "nichts am Himmel namens {name}",
    # After a colon, as a suggestion is set: "meinten Sie Großer Wagen?" would want
    # the accusative
    "sky_not_found_near": "nichts am Himmel namens {name}; meinten Sie: {near}?",
    "tides_no_station_matching": ("Keine Stationen passend zu \"{query}\". `linecast tides "
                                  "--nearby` listet die nächsten Stationen."),
    "tides_location_unknown": "Der Standort für die Suche nach einer Gezeitenstation konnte nicht ermittelt werden.",
    # 100 sm: a hundred nautical miles, Seemeilen
    "tides_no_station": ("Keine Gezeitenstation im Umkreis von 100 sm, und das globale "
                         "Gezeitenmodell deckt diesen Ort nicht ab (im Binnenland?)."),
    "tides_no_station_try": ("`linecast tides --nearby` listet die nächsten Stationen; "
                             "`linecast tides --station <ID oder Name>` öffnet eine bestimmte."),
    "tides_tidecheck_hint": ("Für mehr Stationen LINECAST_TIDECHECK_KEY setzen (kostenlos bei "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} ist für {station} nicht verfügbar: diese Quelle hat keine "
                               "ganzjährigen Vorhersagen; stattdessen --month versuchen"),
    "tides_nearest": "Nächste Gezeitenstationen:",
    "tides_more_stations": "... und {n} weitere",
    "tides_station_hint": "`linecast tides --station <ID oder Name>` zeigt eine davon.",
    "unit_km": "km",
    "unit_mi": "mi",
    "tidecheck_used": "TideCheck: heute {used} von {limit} kostenlosen Anfragen verbraucht (UTC)",
    "tidecheck_spent": ("TideCheck: alle {limit} kostenlosen Anfragen für heute verbraucht (UTC); "
                        "bis zum Zurücksetzen nur zwischengespeicherte Ergebnisse"),
    "tidecheck_sent": "TideCheck: heute {used} Anfragen gesendet (UTC)",
    "tidecheck_sent_one": "TideCheck: heute {used} Anfrage gesendet (UTC)",

    "doctor_description": ("Anzeigen, wo linecast seine Dateien ablegt, was es vom Terminal sieht "
                           "und welche Dienste antworten"),
    "doctor_offline_help": "die Abfrage der Dienste überspringen",
    "doctor_json_help": "derselbe Bericht als ein JSON-Objekt, für Fehlerberichte",

    "setting_fixed": "festgelegt",
    "setting_overridden": "Die gespeicherte Einstellung ({saved}) wird von {source} überschrieben.",
    "setting_run_to_fix": "Festlegen mit {commands}.",
    "setting_run_to_fix_one": "Eine davon festlegen mit {commands}.",
    "setting_run_auto_default": "Mit '{command}' zurück zum Standard.",
    "setting_run_auto_again": "Mit '{command}' wieder der Sprache folgen.",
    "setting_run_auto_instead": "Mit '{command}' stattdessen der Sprache folgen.",
    "setting_help_show": "die aktuelle Einstellung für {name} anzeigen (Standard)",
    "setting_help_auto_language": "die gespeicherte Einstellung löschen und der Sprache folgen",
    "config_unsaved": "Einstellungen konnten nicht in {path} gespeichert werden: {reason}",
    "config_unreadable": ("die Datei konnte nicht gelesen werden ({error}); reparieren oder "
                          "entfernen, dann erneut versuchen"),
    "config_not_object": ("die Datei enthält kein JSON-Objekt; reparieren oder entfernen, dann "
                          "erneut versuchen"),

    "location_description": "Einen festen Ort anzeigen oder festlegen, der die IP-Ortung ersetzt",
    "location_help_set": "einen festen Ort speichern",
    "location_help_place": "Ortsname oder 'lat,lng'",
    "location_help_auto": "den festen Ort löschen und die IP-Ortung verwenden",
    "location_help_search": "Orte auflisten, die zu einem Suchbegriff passen",
    "location_help_query": "Teil eines Ortsnamens",
    "location_auto_tag": "auto (IP-Ortung)",
    "location_run_auto": "Mit 'linecast location auto' zurück zur IP-Ortung.",
    "location_set": "Ort festgelegt: {label} ({latlng})",
    "location_auto": "Ort auf auto gesetzt (IP-Ortung)",

    "language_description": "Die Sprache anzeigen oder festlegen, die linecast spricht",
    "language_help_action": ("die aktuelle Sprache anzeigen (Standard), einen Sprachcode speichern "
                             "oder auto, um der Sprache des Terminals zu folgen"),
    "language_epilog": ("Sprachen: {codes}; die regionalen Varianten {variants}. Auch der Name "
                        "einer Locale funktioniert (zh-TW ist zh-Hant, pt_BR ist pt), und ein "
                        "anderer zweibuchstabiger Code wird für die Anbieter behalten, die in "
                        "dieser Sprache veröffentlichen (etwa Indiens Warnungen), während der "
                        "Rest auf Englisch bleibt."),
    "language_invalid": "'{value}' ist kein Sprachcode; möglich sind {codes}",
    "language_unspoken": "keine Sprache von linecast, also Englisch außer bei Anbietern, die sie haben",
    "language_default": "Standard",
    "language_pick": "Mit 'linecast language <code>' eine davon auswählen:",
    "language_variants": "oder eine regionale Variante:",
    "language_run_auto": "Mit 'linecast language auto' der Sprache des Terminals folgen.",
    "language_set": "Sprache festgelegt: {code} ({name})",
    "language_auto_locale": "Sprache auf auto gesetzt ({code} {name}, aus {source})",
    "language_auto_english": "Sprache auf auto gesetzt (Englisch)",

    "units_description": "Die bevorzugten Maßeinheiten anzeigen oder festlegen",
    "units_help_metric": "Celsius, km/h (m/s in manchen Sprachen), mm und Meter überall",
    "units_help_imperial": "Fahrenheit, mph, Zoll und Fuß überall",
    "units_help_auto": "die gespeicherten Einheiten löschen und die des eigenen Landes verwenden",
    "units_auto_unknown": "auto: Land unbekannt, daher metrisch",
    "units_set_metric": "Einheiten auf metrisch gesetzt (Celsius, km/h oder m/s, mm, Meter)",
    "units_set_imperial": "Einheiten auf imperial gesetzt (Fahrenheit, mph, Zoll, Fuß)",
    "units_auto": "Einheiten auf auto gesetzt (metrisch; imperial in den USA)",

    "wind_description": "Die Einheit für Windgeschwindigkeiten in weather und radar anzeigen oder festlegen",
    "wind_help_kmh": "Kilometer pro Stunde, unabhängig von den übrigen Einheiten",
    "wind_help_ms": "Meter pro Sekunde, unabhängig von den übrigen Einheiten",
    "wind_help_mph": "Meilen pro Stunde, unabhängig von den übrigen Einheiten",
    "wind_help_kn": "Knoten, unabhängig von den übrigen Einheiten",
    "wind_help_auto": "die gespeicherte Windeinheit löschen und den Einheiten und der Sprache folgen",
    "wind_auto_tag": "auto: Einheiten {units}, {code}",
    "wind_set": "Windgeschwindigkeiten auf {unit} gesetzt",
    "wind_auto": "Windgeschwindigkeiten auf auto gesetzt (folgt den Einheiten und der Sprache)",

    "clock_description": "Das bevorzugte Uhrzeitformat anzeigen oder festlegen (12 oder 24 Stunden)",
    "clock_help_12": "12-Stunden-Uhr überall",
    "clock_help_24": "24-Stunden-Uhr überall",
    "clock_help_auto": "das gespeicherte Format löschen und das des eigenen Landes verwenden",
    "clock_value": "{n}-Stunden-Format",
    "clock_auto_unknown": "auto: Land unbekannt, daher 24-Stunden-Format",
    "clock_set": "Uhrzeit auf {n}-Stunden-Format gesetzt",
    "clock_auto": "Uhrzeit auf auto gesetzt (folgt dem Land)",

    "week_description": ("Den Tag anzeigen oder festlegen, mit dem die Woche in der Monatsansicht "
                         "des Mondes beginnt"),
    "week_help_monday": "die Woche überall am Montag beginnen",
    "week_help_sunday": "die Woche überall am Sonntag beginnen",
    "week_help_saturday": "die Woche überall am Samstag beginnen",
    "week_help_auto": "die gespeicherte Woche löschen und die des eigenen Landes verwenden",
    "week_auto_unknown": "auto: Land unbekannt, daher monday",
    "week_set": "Wochenbeginn festgelegt: {week}",
    "week_auto": "Wochenbeginn auf auto gesetzt (folgt dem Land)",

    "dewpoint_description": "Anzeigen oder festlegen, ob der Stundengraph eine Taupunktlinie hat",
    "dewpoint_help_off": "keine Taupunktlinie im Stundengraphen",
    "dewpoint_help_on": "der Taupunkt als blasse Linie hinter der stündlichen Temperaturkurve",
    "dewpoint_help_auto": "die gespeicherte Einstellung löschen (Standard: off)",
    "dewpoint_set": "Taupunktlinie auf {value} gesetzt",
    "dewpoint_auto": "Taupunktlinie auf auto gesetzt (Standard: off)",

    "dates_description": "Den Kalender für Datumsangaben anzeigen oder festlegen",
    "dates_help_gregorian": "gregorianische Daten in jeder Sprache",
    "dates_help_solar_hijri": "Daten im iranischen Sonnenkalender, dem Zivilkalender Irans, in jeder Sprache",
    "dates_auto_tag": "auto: solar-hijri mit --lang fa, sonst gregorian",
    "dates_set": "Kalender für Datumsangaben in jeder Sprache: {choice}",
    "dates_auto": "Datumsangaben auf auto gesetzt (solar-hijri mit --lang fa, sonst gregorian)",

    "digits_description": "Die Ziffern für Zahlen anzeigen oder festlegen",
    "digits_help_latin": "0-9 in jeder Sprache",
    "digits_help_native": ("die eigenen Ziffern der Sprache (auf Persisch ۰-۹); Sprachen ohne "
                           "eigene bleiben unverändert"),
    "digits_auto_tag": "auto: die eigenen Ziffern der Sprache, wo es sie gibt, sonst 0-9",
    "digits_set_latin": "Ziffern auf 0-9 in jeder Sprache gesetzt",
    "digits_set_native": "Ziffern auf die eigenen jeder Sprache gesetzt, wo es sie gibt",
    "digits_auto": "Ziffern auf auto gesetzt (die eigenen Ziffern der Sprache, wo es sie gibt, sonst 0-9)",

    "icons_description": "Den bevorzugten Symbolsatz anzeigen oder festlegen",
    "icons_help_nerd": "Nerd-Font-Glyphen überall (die Schrift muss eine Nerd Font sein)",
    "icons_help_emoji": "Standard-Emoji überall",
    "icons_help_plain": "einfaches Unicode überall",
    "icons_help_auto": "die gespeicherten Symbole löschen und am Terminal erkennen",
    "icons_detected": "Am Terminal erkannt; Ausgabe in eine Pipe ist immer plain.",
    "icons_set_nerd": "Symbole auf nerd gesetzt (Nerd-Font-Glyphen)",
    "icons_set_emoji": "Symbole auf emoji gesetzt (Standard-Emoji)",
    "icons_set_plain": "Symbole auf plain gesetzt (einfaches Unicode)",
    "icons_auto": "Symbole auf auto gesetzt (am Terminal erkannt)",

    "calendar_description": "Den traditionellen Kalender anzeigen oder festlegen, dem der Mond folgt",
    "calendar_help_chinese": "农历 — Monate ab den Neumonden bei UTC+8",
    "calendar_help_japanese": "旧暦 — dieselben Regeln bei UTC+9",
    "calendar_help_korean": "음력 — dieselben Regeln bei UTC+9",
    "calendar_help_vietnamese": "âm lịch — dieselben Regeln bei UTC+7",
    "calendar_help_thai": "จันทรคติไทย — die Suriyayart-Arithmetik, mit วันพระ und Festen",
    "calendar_help_hawaiian": ("Kaulana Mahina — Nächte gezählt ab der ersten sichtbaren Sichel "
                               "über Hawaiʻi"),
    "calendar_help_samoan": ("American Samoa — Nächte gezählt ab der ersten sichtbaren Sichel "
                             "über Pago Pago"),
    "calendar_help_chamorro": "Guam — Nächte gezählt ab der ersten sichtbaren Sichel über Hagåtña",
    "calendar_help_refaluwasch": "CNMI — dieselben Nächte, die Namen auf CHamoru und Refaluwasch nebeneinander",
    "calendar_help_islamic": ("Umm al-Qura — das islamische Datum nach der zivilen Regel "
                              "Saudi-Arabiens, mit Ramadan, Zuckerfest, Opferfest und den "
                              "übrigen Festtagen"),
    "calendar_help_hebrew": ("Jüdischer Kalender — das Datum nach dem festen Kalender, mit Rosch "
                             "ha-Schana, Pessach und den übrigen Feiertagen"),
    "calendar_help_icelandic": ("Misseristal — die Sommer- und Winterwochen des alten isländischen "
                                "Kalenders, seine Monate von Harpa bis Einmánuður und seine "
                                "benannten Tage und Monde"),
    "calendar_help_almanac": "Old Farmer's Almanac — Gärtnern nach dem Mond und Solunar-Zeiten",
    "calendar_help_none": "keine Kalenderzeilen, unabhängig von der Sprache",
    "calendar_help_auto": "den gespeicherten Kalender löschen und der Sprache folgen",
    "calendar_natural": ("chinese mit --lang zh, japanese mit ja, korean mit ko, vietnamese mit "
                         "vi, thai mit th, islamic mit fa, ar oder ur, hebrew mit he, icelandic mit "
                         "is; sonst none"),
    "calendar_set_none": "Kalender ausgeschaltet; die Mondansicht zeigt nur noch die Phasenzeilen",
    "calendar_set_lunisolar": ("Kalender auf {choice} gesetzt: der Mond zeigt in jeder Sprache "
                               "sein Mondkalenderdatum, den Sonnenabschnitt und das nächste Fest"),
    "calendar_set_hawaiian": ("Kalender auf {choice} gesetzt: der Mond benennt in jeder Sprache "
                              "jede Nacht — die pō mahina, ihr anahulu und ihren Rat"),
    "calendar_set_samoan": ("Kalender auf {choice} gesetzt: der Mond benennt in jeder Sprache jede "
                            "Nacht nach dem Mondkalender von Amerikanisch-Samoa — Masina Fou bis "
                            "Masina Maunā"),
    "calendar_set_chamorro": ("Kalender auf {choice} gesetzt: der Mond benennt in jeder Sprache "
                              "jede Nacht nach dem Mondkalender von Guam — Sinahen Håcha bis "
                              "Sinahi"),
    "calendar_set_refaluwasch": ("Kalender auf {choice} gesetzt: der Mond benennt in jeder Sprache "
                                 "jede Nacht nach dem Mondkalender der CNMI, den Namen auf CHamoru "
                                 "mit dem auf Refaluwasch daneben"),
    "calendar_set_islamic": ("Kalender auf {choice} gesetzt: der Mond zeigt in jeder Sprache das "
                             "islamische Datum nach dem Umm-al-Qura-Kalender, den kommenden Monat "
                             "und den nächsten Festtag"),
    "calendar_set_hebrew": ("Kalender auf {choice} gesetzt: der Mond zeigt in jeder Sprache das "
                            "jüdische Datum, den kommenden Monat und den nächsten Feiertag"),
    "calendar_set_icelandic": ("Kalender auf {choice} gesetzt: der Mond zeigt in jeder Sprache die "
                               "Sommer- oder Winterwoche, den Monat und die benannten Tage und "
                               "Monde des alten isländischen Kalenders"),
    "calendar_set_thai": ("Kalender auf {choice} gesetzt: der Mond zeigt in jeder Sprache sein "
                          "Mondkalenderdatum, den kommenden วันพระ und das nächste Fest"),
    "calendar_set_almanac": ("Kalender auf {choice} gesetzt: der Mond zeigt in jeder Sprache die "
                             "Gartenregel des Old Farmer's Almanac und die Solunar-Zeiten des "
                             "Tages"),
    "calendar_auto": ("Kalender auf auto gesetzt (chinese mit --lang zh, japanese mit ja, korean "
                      "mit ko, vietnamese mit vi, thai mit th, islamic mit fa, ar oder ur, hebrew mit "
                      "he, icelandic mit is; sonst none)"),

    # Fadschr, Ischa: the prayers as German writes them; Asr stays
    "hours_description": "Die Stundenzählung anzeigen oder festlegen, nach der sunshine den Tag einteilt",
    "hours_help_halachic": ("die Zmanim nach dem Gr\"a: von Sonnenaufgang bis Sonnenuntergang in "
                            "zwölf Stunden, mit den Zeitpunkten des Tages"),
    "hours_help_halachic_mga": ("die Zmanim nach dem Magen Avraham: von Alot bis Tzeit, je "
                                "zweiundsiebzig Minuten vor Sonnenaufgang und nach Sonnenuntergang"),
    "hours_help_roman": "zwölf horae am Tag, vier vigiliae in der Nacht",
    "hours_help_japanese": "不定時法 — sechs koku am Tag und sechs in der Nacht, nach den Glocken der Edo-Zeit",
    "hours_help_islamic": ("die Gebetszeiten, Fadschr bis Ischa, nach der Konvention des Landes, "
                           "und das Fasten im Ramadan"),
    "hours_help_islamic_hanafi": "dasselbe, mit dem hanafitischen Asr",
    "hours_help_islamic_shafii": "dasselbe, mit dem schafiitischen Asr",
    "hours_help_method": "Konvention: {name}",
    "hours_help_swahili": ("Swahili-Zeit: saa 1 asubuhi ist sieben Uhr morgens, saa 1 usiku "
                           "sieben Uhr abends"),
    "hours_help_none": "keine Stunden, unabhängig von der Sprache",
    "hours_help_auto": "die gespeicherte Stundenzählung löschen und der Sprache folgen",
    "hours_natural": "swahili mit --lang sw, sonst none",
    "hours_run_to_choose": "Den Tag nach einer davon einteilen mit {commands}.",
    "hours_run_auto": "Mit '{command}' die Einstellung löschen.",
    "hours_set_none": "Stunden ausgeschaltet; sunshine bleibt bei der bürgerlichen Uhrzeit",
    "hours_set_halachic": ("Stunden auf {choice} gesetzt: sunshine teilt den Tag in die Zmanim "
                           "nach dem Gr\"a ein: zwölf Stunden von Sonnenaufgang bis Sonnenuntergang "
                           "und die Zeitpunkte des Tages von Alot bis Tzeit"),
    "hours_set_halachic_mga": ("Stunden auf {choice} gesetzt: sunshine teilt den Tag in die Zmanim "
                               "nach dem Magen Avraham ein: zwölf Stunden von Alot bis Tzeit, je "
                               "zweiundsiebzig Minuten vor Sonnenaufgang und nach Sonnenuntergang"),
    "hours_set_roman": ("Stunden auf {choice} gesetzt: sunshine teilt den Tag in die zwölf horae "
                        "des Tages und die vier vigiliae der Nacht ein"),
    "hours_set_japanese": ("Stunden auf {choice} gesetzt: sunshine teilt den Tag in die sechs koku "
                           "des Tages und der Nacht ein, 明六つ bis 暮六つ, wie die Glocken der "
                           "Edo-Zeit sie schlugen"),
    "hours_set_islamic": ("Stunden auf {choice} gesetzt: sunshine teilt den Tag nach den "
                          "Gebetszeiten ein, Fadschr bis Ischa, nach der Konvention des Landes, "
                          "und zeigt das Fasten im Ramadan"),
    "hours_set_swahili": ("Stunden auf {choice} gesetzt: sunshine zählt den Tag in Swahili-Zeit: "
                          "zwölf Stunden ab sechs Uhr morgens und zwölf ab sechs Uhr abends, saa 1 "
                          "asubuhi ist sieben Uhr"),
    "hours_set_islamic_hanafi": ("Stunden auf {choice} gesetzt: sunshine teilt den Tag nach den "
                                 "Gebetszeiten ein, mit dem späteren Asr der hanafitischen "
                                 "Rechtsschule"),
    "hours_set_islamic_shafii": ("Stunden auf {choice} gesetzt: sunshine teilt den Tag nach den "
                                 "Gebetszeiten ein, mit dem Asr der schafiitischen Rechtsschule, "
                                 "unabhängig vom Land"),
    "hours_set_method": ("Stunden auf {choice} gesetzt: sunshine teilt den Tag nach den "
                         "Gebetszeiten einer festen Konvention ein, unabhängig vom Land: {name}"),
    "hours_auto": "Stunden auf auto gesetzt (swahili mit --lang sw, sonst none)",

    "culture_description": ("Die Himmelskultur anzeigen oder festlegen, die der Befehl sky "
                            "zeichnet: wessen Sternbilder und Sternnamen er verwendet"),
    "culture_help_none": "der IAU-Himmel, unabhängig von der Sprache",
    "culture_help_auto": "die gespeicherte Kultur löschen und der Sprache folgen",
    "culture_natural": "chinese mit --lang zh; sonst der IAU-Himmel",
    "culture_run_to_fix": ("'linecast culture NAME' legt eine fest; 'linecast culture --help' "
                           "listet sie auf."),
    "culture_set_none": "Kultur ausgeschaltet; der Himmel zeigt die Sternbilder und Namen der IAU",
    "culture_set": ("Kultur auf {choice} gesetzt: der Himmel zeigt in jeder Sprache die "
                    "Sternbilder und Sternnamen der Tradition „{title}“"),
    "culture_auto": "Kultur auf auto gesetzt (chinese mit --lang zh; sonst der IAU-Himmel)",
}


DOCTOR = {
    "paths": "Pfade",
    "terminal": "Terminal",
    "preferences": "Einstellungen",
    "environment": "Umgebung",
    "providers": "Anbieter",
    "version": "Version",
    "platform": "Plattform",
    "install": "Installation",
    # The settings file's row, beside the preferences section
    "settings": "Konfiguration",
    "cache": "Cache",
    "map_tiles": "Kartenkacheln",
    "color": "Farbe",
    "size": "Größe",
    "icons": "Symbole",
    "glyph_check": "Glyphentest",
    "glyph_width": "Glyphenbreite",
    "theme": "Farbschema",
    "right_to_left": "Rechts nach links",
    "script_check": "Schrifttest",
    "units": "Einheiten",
    "wind": "Wind",
    "clock": "Uhrzeit",
    "dewpoint": "Taupunkt",
    "week": "Woche",
    "dates": "Datum",
    "digits": "Ziffern",
    "location": "Ort",
    "language": "Sprache",
    "calendar": "Kalender",
    "culture": "Kultur",
    "hours": "Stunden",
    "install_temporary": "temporär (get.sh); `pip install linecast`, um es zu behalten",
    "settings_exists": "vorhanden; {keys}",
    "settings_ignored": "{name} (ignoriert)",
    "settings_no_keys": "keine Schlüssel",
    "not_created": "noch nicht angelegt",
    "cache_exists": "vorhanden; {count} Dateien, {size}",
    "cache_exists_one": "vorhanden; {count} Datei, {size}",
    "more_than": "mehr als {count}",
    "cache_writable": "beschreibbar",
    "cache_not_writable": "NICHT beschreibbar ({reason})",
    "map_tiles_size": "{size} davon (Obergrenze {cap}, bereinigt beim Start von maps)",
    "cache_legacy": "der ältere Ort; ~/Library/Caches/linecast übernimmt, sobald dieser entfernt ist",
    "size_unknown": "unbekannt (kein Terminal)",
    "unset": "nicht gesetzt",
    "set": "gesetzt",
    "not_tty": "stdout ist kein TTY",
    "theme_classic": "feste Palette (--classic-colors)",
    "theme_probed": "Terminalpalette (abgefragt)",
    "theme_not_tty": "feste Palette (nicht abgefragt: stdout ist kein TTY)",
    "theme_no_answer": "feste Palette (das Terminal hat auf die Abfrage nicht geantwortet)",
    "theme_tmux": "innerhalb von {name}; die Weitergabe der Terminalpalette erfordert tmux 3.6 oder neuer",
    "icons_nerd": "nerd font (dieses Terminal bringt die Glyphen mit)",
    "icons_emoji": ("emoji (interaktives Terminal; 'linecast icons nerd' ausführen, wenn die "
                    "Schrift eine Nerd Font ist)"),
    "icons_plain_not_tty": "plain (stdout ist kein TTY)",
    "icons_plain_console": ("plain (von dieser Konsole ist nicht bekannt, dass sie Emoji zeichnet; "
                            "'linecast icons' wählt einen Satz)"),
    "glyphs_measured": "die Antworten dieses Terminals",
    "glyphs_assumed": "angenommen; das Terminal hat auf die Abfrage nicht geantwortet",
    "bidi_off": "nicht geordnet (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("das Terminal (LINECAST_BIDI=terminal) ordnet jeden Abschnitt und "
                          "verbindet die Buchstaben, während linecast das Layout übernimmt"),
    "bidi_terminal_known": ("{terminal} ordnet jeden Abschnitt und verbindet die Buchstaben, "
                            "während linecast das Layout übernimmt"),
    "bidi_misplaces": ("{terminal} zeichnet, was auf Text von rechts nach links folgt, zu weit "
                       "rechts, und linecast kann das nicht korrigieren: für Persisch, Arabisch "
                       "oder Hebräisch ein anderes Terminal verwenden"),
    "bidi_reads_backwards": ("wenn Persisch, Arabisch oder Hebräisch rückwärts erscheint, ist die "
                             "eigene Bidi-Darstellung des Terminals aus: LINECAST_BIDI=linecast "
                             "setzen"),
    "bidi_linecast": ("linecast ordnet und verbindet die Buchstaben und bittet das Terminal, sie "
                      "unverändert zu zeichnen"),
    "bidi_tmux": ("innerhalb von tmux erreicht die Anfrage das äußere Terminal nur mit 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "Gezeiten {units} ({source})",
    "location_auto": "auto (IP-Ortung)",
    "nothing_set": "nichts gesetzt",
    "providers_skipped": "übersprungen (--offline)",
}
