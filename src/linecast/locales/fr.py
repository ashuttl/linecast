"""French.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Français"


SETTINGS = {
    "decimal": ",",
    # French sets the percent sign off with a space: "40 %".
    "percent": "{n}\u00a0%",
}


DAY_NAMES = ["lun", "mar", "mer", "jeu", "ven", "sam", "dim"]


FULL_DAY_NAMES = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]


MONTHS = ["janv", "févr", "mars", "avr", "mai", "juin",
          "juill", "août", "sept", "oct", "nov", "déc"]
FULL_MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin",
               "juillet", "août", "septembre", "octobre", "novembre", "décembre"]


# As the French Wikipedia's "Calendrier persan" writes them in its prose
SOLAR_HIJRI_MONTHS = {
    "farvardin": "Farvardin",
    "ordibehesht": "Ordibehesht",
    "khordad": "Khordâd",
    "tir": "Tir",
    "mordad": "Mordâd",
    "shahrivar": "Shahrivar",
    "mehr": "Mehr",
    "aban": "Âbân",
    "azar": "Âzar",
    "dey": "Dey",
    "bahman": "Bahman",
    "esfand": "Esfand",
}


MOON_PHASES = ["Nouvelle lune", "Premier croissant", "Premier quartier", "Gibbeuse croissante",
               "Pleine lune", "Gibbeuse décroissante", "Dernier quartier", "Dernier croissant"]


HELP = {
    "settings": "réglages",
    "save_settings": "Enregistrer les modifications",
    "unsaved": "non enregistré",
    "saved": "enregistré",
    "settings_saved": "Enregistré par défaut.",
    "hint_colors": "couleurs",
    "hint_mode": "mode",
    "hint_view": "changer de vue",
    "weather_views": "vue prévisions / mois / année",
    "month_colors": "température / écart à la moyenne",
    "history_refresh": "actualiser l’historique horaire",
    "hint_help": "aide",
    "key_wheel": "molette",
    "key_space": "espace",
    "key_hover": "survol",
    "key_click": "clic",
    "key_drag": "glisser",
    "key_enter": "entrée",
    "forecast": "parcourir les prévisions",
    "now": "revenir à maintenant",
    "alert": "lire une alerte",
    "radar_hover": "lire les alertes, la température et le vent",
    "browser": "ouvrir l’alerte dans le navigateur",
    "refresh": "actualiser les prévisions",
    "time30": "avancer de 30 minutes",
    "time15": "avancer de 15 minutes",
    "year": "vue jour / année",
    "bar_colors": "couleurs des barres",
    "sun_times": "heures de lever et coucher du soleil",
    "turn_moon": "tourner la Lune",
    "hide_text": "masquer / afficher le texte",
    "calendar": "vue disque / calendrier",
    "months": "changer de mois",
    "years": "changer d’année",
    "days": "changer de jour",
    "ends": "début / fin",
    "tide_views": "vue jour / mois / année / composition",
    "tide_views_no_year": "vue jour / mois",
    "tide_times": "la hauteur d’eau à cette heure",
    "moon_times": "phase et heures de lever / coucher",
    "day": "ouvrir le disque à cette date",
    "look": "regarder autour",
    "target": "aller à l’objet ; puis à son lever",
    "figures": "figures / noms des constellations",
    "cultures": "traditions du ciel",
    "calendars": "calendriers traditionnels",
    "play_time": "temps : heure / jour / semaine par seconde",
    "compass": "viser N, NE, E, SE, S, SO, O, NO",
    "zenith": "regarder au zénith",
    "moon": "viser la Lune si elle est levée",
    "frames": "avancer les images et mettre en pause",
    "play": "lecture / pause (retour au présent)",
    "temperature": "couche de température",
    "wind": "couche de vent",
    "alerts": "couche des alertes",
    "theme": "choisir le thème",
    "satellite": "radar / satellite",
    "help_title": "touches",
    "help_close": "échap fermer",
    "help_pan": "déplacer",
    "help_hover": "identifier",
    "help_zoom": "zoom",
    "help_search": "rechercher",
    "help_keys": "cette liste",
    "help_quit": "quitter",
}


WEATHER = {
    "month_temperature": "Température horaire",
    "month_departure": "Écart à la moyenne horaire de {span}",
    "month_from_average": "{value} d'écart",
    "month_at_average": "moyenne",
    "month_estimate": "Estimation récente du modèle",
    "month_repeat": "Heure répétée : moyenne des deux relevés",
    "month_small": "Cette vue nécessite au moins {cols} colonnes et {rows} lignes.",
    "month_loading": "Chargement de l’historique horaire…",
    "month_unavailable": "Historique horaire indisponible.",
    "month_partial": "Une partie de l’historique horaire est indisponible.",
    "month_average": "Moyenne : même heure, dates à sept jours près, sur dix ans.",
    "month_rows": "Deux jours par ligne dans les petits terminaux ; survolez pour lire les deux.",
    "month_missing": "Les heures manquantes restent vides ; les heures répétées sont moyennées.",
    "month_extremes": "Colonne de droite : relevés horaires minimum et maximum de chaque ligne.",
    "today": "aujourd'hui",
    "today_short": "auj",
    "forecast_stale": "Cette prévision date de {day} ; impossible d'en obtenir une plus récente.",
    "forecast_stale_at": "Cette prévision date de {day} ; impossible d'en obtenir une plus récente à {time}.",
    "forecast_fetching": "Récupération d'une prévision plus récente…",
    "loading": "Chargement",
    "alerts_unavailable": "Impossible de vérifier les alertes.",
    "alerts_stale": "Dernière mise à jour des alertes : {when} ; impossible de vérifier s'il y en a de nouvelles.",
    "retry_run": "Relancez pour réessayer.",
    "retry_key": "Appuyez sur r pour réessayer.",
    "credit_forecast": "Données météo par {source}",
    "credit_alerts": "Alertes par {source}",
    "credit_current": "Conditions actuelles par {source}",
    "credit_observed": "Observé à {time} à {place}, à {distance}",
    "metric_unit_sep": "\u00a0",
    # The knot is the nœud, "nd" in French
    "unit_kn": "nd",
    "precip_inch": "″",
    "feels": "ressenti",
    "humidex": "humidex",
    "wind_chill": "refroidissement éolien",
    "wind": "Vent",
    "gusts": "rafales",
    "humidity": "Humidité",
    "chance": "{p} de chances",
    "chance_of": "{p} de chances de {what}",
    "cloud": "Nuages {p}",
    "heaviest_around": "au plus fort vers {time}",
    "amount_between": "{amount} entre {a} et {b}",
    "amount_all_day": "{amount} toute la journée",
    "dew_pt": "Pt rosée",
    "uv": "UV",
    "aqi": "IQA",
    "aqhi": "CAS",
    "until": "jusqu'à {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "L'humidité fait monter le ressenti",
    "feels_sun": "Le soleil fait monter le ressenti",
    "feels_wind": "Le vent fait baisser le ressenti",
    "feels_dry": "L'air sec fait baisser le ressenti",
    # Comparative line
    "same_temp": "proche de celle d'{ref_day}",
    "bit_warmer": "en légère hausse par rapport à {ref_day}",
    "bit_cooler": "en légère baisse par rapport à {ref_day}",
    "warmer": "en hausse par rapport à {ref_day}",
    "cooler": "en baisse par rapport à {ref_day}",
    "much_warmer": "en nette hausse par rapport à {ref_day}",
    "much_cooler": "en nette baisse par rapport à {ref_day}",
    "today_subj": "La maximale d'aujourd'hui",
    "tomorrow_subj": "La maximale de demain",
    "yesterday": "hier",
    "today_ref": "aujourd'hui",
    "will_be": "{subject} sera {comparison}",
    # Precipitation line
    "ending": "{desc_def} cessera {time}",
    "continuing": "{desc} toute la journée",
    "ending_becoming": "{desc}, puis {peak_art} {peak_time}, avant de cesser {time}",
    "continuing_becoming": "{desc}, puis {peak_art} {peak_time} pour le reste de la journée",
    "starting": "{desc} probable {time}",
    "starting_becoming": "{desc} probable {time}, puis {peak_art} {peak_time}",
    "shortly": "très bientôt",
    "in_about_an_hour": "dans environ une heure",
    "in_a_couple_hours": "dans quelques heures",
    "around": "vers {time}",
    "around_noon": "vers midi",
    # Tomorrow's hours, and a span of hours in one day: "demain vers
    # 7 h", "de 15 h à 18 h", "demain de midi à 14 h"
    "around_tomorrow": "demain vers {time}",
    "span_hours": "de {start} à {end}",
    "span_hours_tomorrow": "demain de {start} à {end}",
    "noon": "midi",
    "midnight": "minuit",
    "same_time": "également",
    # After "d'ici", a deadline the sentence before has named
    "same_time_by": "là",
    "overnight": "dans la nuit",
    "early_tomorrow_morning": "tôt demain matin",
    "tomorrow_morning": "demain matin",
    "tomorrow_afternoon": "demain après-midi",
    "tomorrow_evening": "demain soir",
    "on_day": "{day}",
    # Past precip
    "past_precip": "{amt} de {ptype} au cours des dernières 24\u00a0h",
    "snow": "neige",
    "rain": "pluie",
    "mixed_precip": "précipitations mixtes",
    # Daily precip types
    "Snow": "Neige",
    "Rain": "Pluie",
    "Mix": "Mixte",
    "alert_unnamed": "Inconnue",
    # Alert modal hints
    "q_to_close": "q pour fermer",
    "o_to_open": "o pour ouvrir dans le navigateur",
    "scroll": "défiler",
    "space_to_now": "espace pour revenir",
    # Historical comparison
    "hist_near_avg": "proche de la moyenne",
    "hist_above_avg": "{diff} au-dessus de la moyenne",
    "hist_below_avg": "{diff} sous la moyenne",
    "avg": "moyenne",
    "of_water": "{amt} d'eau",
    "degrees": "{n}°",
    "warmer_by": "en hausse de {diff} par rapport à {ref_day}",
    "cooler_by": "en baisse de {diff} par rapport à {ref_day}",
    "starting_chance": "risque de {desc} {time}",
    "starting_chance_becoming": "risque de {desc} {time}, puis {peak_art} {peak_time}",
    "starting_sure": "{desc} {time}",
    "starting_sure_becoming": "{desc} {time}, puis {peak_art} {peak_time}",
    # Over a span of hours, in words of its own so that Canada's
    # "débutant" stays out of it: "Pluie de 15 h à 18 h".  And the end
    # of a run still to come, after its start: the infinitive agrees
    # with nothing, whatever the rain has turned into by then
    "starting_sure_span": "{desc} {time}",
    "starting_ending": "{sentence}, avant de cesser {time}",
    "continuing_night": "{desc} toute la nuit",
    "continuing_night_becoming": "{desc}, puis {peak_art} {peak_time} pour le reste de la nuit",
    "more_later": "{desc_def} reviendra {time}",
    # The snowfall as a sentence gives it, {amount} below; under an
    # inch with the mark the other inches take
    "snow_about": "environ {amt}",
    "snow_about_inch": "environ 1″",
    "snow_under_inch": "moins de 1″",
    "snow_by": "{amount} de neige d'ici {time}",
    "snow_first": "{amount} de neige d'abord",
    "snow_more_ending": "{sentence} après {amount} de plus",
    "snow_more_by": "{sentence}, {amount} de plus d'ici {time}",
    "snow_in_all": "{sentence}, {amount} au total",
    "fog_ending": "le brouillard se dissipera {time}",
    "fog_continuing": "brouillard persistant toute la journée",
    "fog_continuing_night": "brouillard persistant toute la nuit",
    "fog_starting": "brouillard {time}",
    "fog_starting_ending": "brouillard {time}, qui se dissipera {end}",
    "then_early_morning": "tôt le matin",
    "then_morning": "dans la matinée",
    "then_later_morning": "plus tard dans la matinée",
    "then_afternoon": "dans l'après-midi",
    "then_later_afternoon": "plus tard dans l'après-midi",
    "then_evening": "dans la soirée",
    "then_later_evening": "plus tard dans la soirée",
    "this_morning": "ce matin",
    "this_afternoon": "cet après-midi",
    "this_evening": "ce soir",
    "tonight": "cette nuit",
    "sky_clearing": "le ciel se dégagera {time}",
    "sky_clouding": "le ciel se couvrira {time}",
    "on_full_day": "{day}",
    "rain_next_chance": "risque de {desc} {time}",
    "rain_next_likely": "{desc} probable {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "{first} et {second}",
    "from_day_to_day": "de {first} à {last}",
    "rain_run_heaviest": "{sentence}, surtout {day}",
    "tomorrow_and_day": "demain et {second}",
    "from_tomorrow_to_day": "de demain à {last}",
    "on_tomorrow": "demain",
    "rain_run_with": "{sentence}, avec {with_art} {day}",
    "rain_run_then": "{sentence}, puis {with_art} {day}",
    "rain_run_heaviest_with": "{sentence}, surtout {day}, avec {with_art}",
    "gusts_to": "rafales jusqu'à {speed} {time}",
    "with_gusts": "{sentence}, avec des rafales jusqu'à {speed}",
    "freeze_tonight": "gelées {time}, jusqu'à {temp}",
    "freeze_light": "faibles gelées {time}",
    "feels_ahead_hot": "le ressenti montera jusqu'à {temp} {time}",
    "feels_ahead_hot_humid": "l'humidité fera monter le ressenti jusqu'à {temp} {time}",
    "feels_ahead_hot_sun": "le soleil fera monter le ressenti jusqu'à {temp} {time}",
    "feels_ahead_cold": "le ressenti descendra jusqu'à {temp} {time}",
    "feels_ahead_cold_wind": "le vent fera baisser le ressenti jusqu'à {temp} {time}",
    "humidex_ahead": "humidex {value} {time}",
    "wind_chill_ahead": "refroidissement éolien {value} {time}",
    "starting_pl": "{desc} probables {time}",
    "starting_becoming_pl": "{desc} probables {time}, puis {peak_art} {peak_time}",
    "rain_next_likely_pl": "{desc} probables {time}",
    "will_be_then": "La maximale sera {comparison}",
    "high_up_to": "la température montera jusqu'à {temp} {time}",
    "high_only_up_to": "la température ne dépassera pas {temp} {time}",
    "highs_warmer": "températures en hausse {day}",
    "highs_cooler": "températures en baisse {day}",
    "highs_much_warmer": "températures en nette hausse {day}",
    "highs_much_cooler": "températures en nette baisse {day}",
    "highs_then_cooler": "{change}, puis de nouveau en baisse {then}",
    "highs_then_warmer": "{change}, puis de nouveau en hausse {then}",
    "ending_pl": "{desc_def} cesseront {time}",
    "more_later_pl": "{desc_def} reviendront {time}",
}


CONDITIONS = {
    0: "Dégagé", 1: "Peu nuageux", 2: "Partiellement nuageux", 3: "Couvert",
    45: "Brouillard", 48: "Brouillard givrant",
    51: "Bruine légère", 53: "Bruine", 55: "Forte bruine",
    56: "Bruine verglaçante", 57: "Bruine verglaçante",
    61: "Pluie légère", 63: "Pluie", 65: "Forte pluie",
    66: "Pluie verglaçante", 67: "Pluie verglaçante",
    71: "Neige légère", 73: "Neige", 75: "Forte neige", 77: "Neige en grains",
    80: "Averses légères", 81: "Averses", 82: "Fortes averses",
    85: "Averses de neige", 86: "Fortes averses de neige",
    95: "Orage", 96: "Orage", 99: "Orage",
    "mostly_cloudy": "Très nuageux",
}


PRECIP = {
    51: "bruine légère", 53: "bruine", 55: "forte bruine",
    56: "bruine verglaçante", 57: "bruine verglaçante",
    61: "pluie légère", 63: "pluie", 65: "fortes pluies",
    66: "pluie verglaçante", 67: "pluie verglaçante",
    71: "neige légère", 73: "neige", 75: "fortes chutes de neige", 77: "neige en grains",
    80: "averses légères", 81: "averses", 82: "fortes averses",
    85: "averses de neige", 86: "fortes averses de neige",
    95: "orages", 96: "orages", 99: "orages",
}


PRECIP_CLASSES = {"_pl": {65, 75, 80, 81, 82, 85, 86, 95, 96, 99}}


PRECIP_PARTITIVES = {
    51: "de la bruine légère", 53: "de la bruine", 55: "une forte bruine",
    56: "de la bruine verglaçante", 57: "de la bruine verglaçante",
    61: "de faibles pluies", 63: "de la pluie", 65: "de fortes pluies",
    66: "de la pluie verglaçante", 67: "de la pluie verglaçante",
    71: "de faibles chutes de neige", 73: "de la neige",
    75: "de fortes chutes de neige", 77: "de la neige en grains",
    80: "de faibles averses", 81: "des averses", 82: "de fortes averses",
    85: "des averses de neige", 86: "de fortes averses de neige",
    95: "des orages", 96: "des orages", 99: "des orages",
}


PRECIP_DEFINITES = {
    51: "la bruine légère", 53: "la bruine", 55: "la forte bruine",
    56: "la bruine verglaçante", 57: "la bruine verglaçante",
    61: "la pluie légère", 63: "la pluie", 65: "les fortes pluies",
    66: "la pluie verglaçante", 67: "la pluie verglaçante",
    71: "la neige légère", 73: "la neige", 75: "les fortes chutes de neige",
    77: "la neige en grains",
    80: "les averses légères", 81: "les averses", 82: "les fortes averses",
    85: "les averses de neige", 86: "les fortes averses de neige",
    95: "les orages", 96: "les orages", 99: "les orages",
}


LOCATIONS = {
    "locations": "Lieux",
    "add": "Ajouter un lieu",
    "clear": "Effacer les lieux récents",
    "loading": "Chargement de {name}…",
    "failed": "Impossible de charger la météo pour {name}. Réessayez.",
    "save": "Définir {name} par défaut",
    "saved": "{name} est le lieu par défaut de toutes les vues.",
    "save_failed": "Impossible d'enregistrer le lieu par défaut. Réessayez.",
    "place_failed": "Impossible de charger {name}. Réessayez.",
}


RADAR = {
    "loading": "chargement…",
    "hint": "espace lecture/pause · défiler/←→ pas à pas · +/- zoom · glisser pour déplacer / wasd · 1 temp · 2 vent · c thème · v satellite · q quitter",
    "theme": "thème",
    "now": "maintenant",
    "near": "à {dist} {unit} au {dir} de {name}",
    "compass": "N NE E SE S SO O NO",
    "forecast": "prévision",
    "echo_pct": "{pct} % écho",
    "cloud_pct": "{pct} % nuages",
    "water": "eau",
    "radar_unavailable": "radar indisponible ({err})",
    "credit_model": "Précipitations modélisées par {source} (pas de radar ici)",
    "no_frames": "aucune image radar disponible",
}


MAPS = {
    "hint": "wasd · v vue · / recherche · ? aide",
    "hint_route": "r itinéraire · n effacer",
    "credit_terrain": "Relief\u00a0: {source}",
    "credit_lights": "Lumières\u00a0: {source}",
    "credit_clouds": "Nuages\u00a0: {source}",
    "credit_lake_depths": "Bathymétrie\u00a0: {source}",
    "credit_directions": "Itinéraires\u00a0: {source}",
    "unavailable": "relief indisponible ({err})",
    "streets_unavailable": "tuiles indisponibles ({err})",
    "offline": "aucune tuile",
    "mode_terrain": "relief",
    "mode_street": "plan",
    # The name stands free after the colon: "au-dessus de océan Pacifique"
    # would want an article the slot cannot take
    "sun_over": "soleil au zénith\u00a0: {place}",
    "search_prompt": "rechercher un lieu",
    "search_dest_prompt": "rechercher une destination",
    "search_origin_prompt": "rechercher un départ",
    "search_hint": "↑↓ choisir · entrée aller · échap fermer",
    "search_none": "aucun résultat",
    "search_error": "recherche indisponible",
    "dir_wait": "calcul…",
    "dir_none": "aucun itinéraire",
    "dir_unavailable": "itinéraire indisponible",
    "profile_car": "en voiture",
    "profile_bike": "à vélo",
    "profile_foot": "à pied",
    "dir_from": "de",
    "dir_to": "vers",
    "dir_mode": "mode",
    "steps_hint": "↑↓ étape · échap fermer",
    "help_zoom_pointer": "zoom sur le pointeur",
    "help_reset": "retour au départ",
    "help_view": "plan · relief",
    "help_labels": "étiquettes & lignes",
    "help_sky": "jour · nuages",
    "sky_daylight": "jour",
    "sky_clouds": "nuages",
    "help_spin": "rotation du globe",
    "help_directions": "itinéraire",
    "help_origin": "choisir le départ",
    "help_profile": "mode de déplacement",
    "poi_airport": "aéroport",
    "poi_peak": "sommet",
    "poi_station": "gare",
    "poi_hospital": "hôpital",
    "poi_civic": "public · école",
    "poi_lodging": "hébergement",
    "poi_notable": "musée · site",
    "poi_worship": "lieu de culte",
    "poi_ferry": "ferry · port",
    "poi_other": "lieu",
    "poi_capital": "capitale",
    "hov_motorway": "autoroute",
    "hov_ramp": "bretelle",
    "hov_trunk": "voie rapide",
    "hov_primary": "route principale",
    "hov_secondary": "route secondaire",
    "hov_minor": "rue",
    "hov_service": "voie de service",
    "hov_path": "sentier",
    "hov_rail": "voie ferrée",
    "hov_transit": "ligne de transport",
    "hov_ferry": "ferry",
    "hov_river": "rivière",
    "hov_stream": "ruisseau",
    "hov_runway": "piste",
    "hov_taxiway": "voie de circulation",
    "hov_border": "frontière",
    "hov_coast": "littoral",
    "hov_water": "eau",
    "hov_park": "parc",
    "hov_building": "bâtiment",
    "hov_urban": "zone urbaine",
}


TIDES = {
    "space_to_now": "espace pour revenir",
    "waves": "Vagues",
    "swell": "Houle",
    "water": "Eau",
    "tide_model": "Modèle de marée Open-Meteo",
    "model_point": "Modèle de marée",
    "station_id": "Station {id}",
    "loading": "Chargement",
    "no_tides": "Aucune prévision de marée pour {name}.",
    "load_failed": "Impossible de charger les marées pour {name}. Réessayez.",
    "high": "Pleine mer",
    "low": "Basse mer",
    "no_data": "Aucune donnée de marée",
    "flood_stage": "seuil d'inondation",
    "highest_on": "au plus haut {h} le {date}",
    "predicted": "prédiction",
    "measured": "mesure",
    "modeled": "modèle",
    "makeup_headline": "Ce qui fait la marée ici",
    "makeup_twice": "Deux fois par jour",
    "makeup_once": "Une fois par jour",
    "makeup_moon": "La Lune",
    "makeup_sun": "Le Soleil",
    "makeup_distance": "La distance de la Lune",
    "makeup_moon_tilt": "La déclinaison lunaire",
    "makeup_sun_tilt": "La déclinaison solaire",
    "makeup_key_size": "Chaque hauteur est la moitié du marnage dû à cette cause.",
    "makeup_key_gain": "× la compare à celle de la même cause dans un océan idéalisé.",
    "makeup_key_sea": "La forme et la profondeur de la mer changent la hauteur atteinte ici.",
    "makeup_key_phases": "nouvelle, pleine lune",
    "makeup_mark_near": "p",
    "makeup_key_near": "Lune au plus près",
    "makeup_key_far": "le plus au nord, au sud",
    "makeup_key_equator": "au-dessus de l'équateur",
}


SUNSHINE = {
    "today": "aujourd'hui",
    "in_day": "dans {n} jour",
    "in_days": "dans {n} jours",
    "day_ago": "il y a {n} jour",
    "days_ago": "il y a {n} jours",
    "sky_night": "nuit",
    "sky_astronomical": "crépuscule astronomique",
    "sky_nautical": "crépuscule nautique",
    "sky_civil": "crépuscule civil",
    "sky_astronomical_dawn": "aube astronomique",
    "sky_nautical_dawn": "aube nautique",
    "sky_civil_dawn": "aube civile",
    "sky_day": "jour",
    "midnight_sun": "soleil de minuit",
    "polar_night": "nuit polaire",
    "solar_noon": "midi solaire",
    "sunrise": "lever du soleil",
    "sunset": "coucher du soleil",
}


CHART_MONTHS = ["jan", "fév", "mar", "avr", "mai", "jun",
                "jul", "aoû", "sep", "oct", "nov", "déc"]


HOURS = {"night": "nuit", "in_time": "dans {dur}", "koku": "1 koku", "fast": "jeûne",
         "midnight": "minuit", "iftar": "iftar",
         "candles": "bougies", "candle_lighting": "allumage des bougies",
         "koku_half": "{name} ½"}


# The bells' strokes are named, "coups": "cinq du matin" alone would read
# as five o'clock.  The animals are the Japanese zodiac's, so 亥 is the
# boar, as Japan has it.
EDO_HOURS = {
    "ake_mutsu": "six coups de l’aube",
    "ake_mutsu_full": "six coups de l’aube, heure du Lapin",
    "asa_itsutsu": "cinq coups du matin",
    "asa_itsutsu_full": "cinq coups du matin, heure du Dragon",
    "asa_yotsu": "quatre coups du matin",
    "asa_yotsu_full": "quatre coups du matin, heure du Serpent",
    "hiru_kokonotsu": "neuf coups de midi",
    "hiru_kokonotsu_full": "neuf coups de midi, heure du Cheval",
    "hiru_yatsu": "huit coups du jour",
    "hiru_yatsu_full": "huit coups du jour, heure de la Chèvre",
    "yuu_nanatsu": "sept coups du soir",
    "yuu_nanatsu_full": "sept coups du soir, heure du Singe",
    "kure_mutsu": "six coups du crépuscule",
    "kure_mutsu_full": "six coups du crépuscule, heure du Coq",
    "yoru_itsutsu": "cinq coups de la nuit",
    "yoru_itsutsu_full": "cinq coups de la nuit, heure du Chien",
    "yoru_yotsu": "quatre coups de la nuit",
    "yoru_yotsu_full": "quatre coups de la nuit, heure du Sanglier",
    "yoru_kokonotsu": "neuf coups de minuit",
    "yoru_kokonotsu_full": "neuf coups de minuit, heure du Rat",
    "yoru_yatsu": "huit coups de la nuit",
    "yoru_yatsu_full": "huit coups de la nuit, heure du Bœuf",
    "akatsuki_nanatsu": "sept coups du point du jour",
    "akatsuki_nanatsu_full": "sept coups du point du jour, heure du Tigre",
}


MOON = {
    "illuminated": "{pct} % éclairée",
    "age": "jour {age} sur {total}",
    "lunar_age": "âge lunaire {age} j",
    "up_now": "Levée",
    "above_horizon": "{alt}° au-dessus de l'horizon",
    "below_horizon": "Sous l'horizon",
    "moonrise": "Lever de lune",
    "moonset": "Coucher de lune",
    "in_days": "dans {days} j",
    "begins_at_sunset": "commence au coucher du soleil",
    "in_time": "dans {dur}",
    "year_day": "Jour {n} sur {total}",
    "week_of_summer": "semaine {n} de l'été",
    "week_of_winter": "semaine {n} de l'hiver",
    "light_of_moon": "lune croissante",
    "dark_of_moon": "lune décroissante",
    "good_for": "Bon pour {things}",
    "hold_off": "À éviter : {things}",
    "light_good": "semer les cultures aériennes, greffer, repiquer",
    "light_hold": "les légumes-racines",
    "dark_good": "les légumes-racines, tailler, désherber",
    "dark_hold": "semer les cultures aériennes",
    "solunar_major": "Solunaire majeure",
    "solunar_minor": "mineure",
    "spring_equinox": "Équinoxe de printemps",
    "summer_solstice": "Solstice d'été",
    "autumn_equinox": "Équinoxe d'automne",
    "winter_solstice": "Solstice d'hiver",
    "lunar_date": "mois {month}, jour {day}",
    "lunar_date_leap": "mois intercalaire {month}, jour {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "mois {month}",
    "thai_waxing": "{month} · lune croissante, jour {day}",
    "thai_waning": "{month} · lune décroissante, jour {day}",
    # ZODIAC carries its "du" or "de la": "Année du Cheval"
    "animal_year": "Année {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra aujourd’hui",
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Norouz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Roch Hodech {month}",
}


MOON_CALENDARS = {
    "chinese": "chinois",
    "japanese": "japonais",
    "korean": "coréen",
    "vietnamese": "vietnamien",
    "thai": "thaï",
    "hawaiian": "hawaïen",
    "samoan": "samoan",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "islamique",
    "hebrew": "hébraïque",
    "icelandic": "islandais",
    "almanac": "Old Farmer's Almanac",
    "none": "aucun",
}


# The names of the Paris Observatory's annual Chinese calendar (IMCCE,
# P. Rocher), which the other French sources mostly share, in the
# singular of its list where its table has plurals; Pure clarté for 清明
# from Martzloff's article in the Grand Ricci.  Éveil des insectes is
# China Daily's (2017) and People's Daily's; IMCCE has Réveil.
SOLAR_TERMS = {
    "spring_equinox": "Équinoxe de printemps",
    "clear_and_bright": "Pure clarté",
    "grain_rain": "Pluie des grains",
    "start_of_summer": "Début de l’été",
    "grain_buds": "Petite abondance",
    "grain_in_ear": "Grains en épis",
    "summer_solstice": "Solstice d’été",
    "minor_heat": "Petite chaleur",
    "major_heat": "Grande chaleur",
    "start_of_autumn": "Début de l’automne",
    "end_of_heat": "Fin des chaleurs",
    "white_dew": "Rosée blanche",
    "autumn_equinox": "Équinoxe d’automne",
    "cold_dew": "Rosée froide",
    "frosts_descent": "Arrivée du givre",
    "start_of_winter": "Début de l’hiver",
    "minor_snow": "Petite neige",
    "major_snow": "Grande neige",
    "winter_solstice": "Solstice d’hiver",
    "minor_cold": "Petit froid",
    "major_cold": "Grand froid",
    "start_of_spring": "Début du printemps",
    "rain_water": "Eau de pluie",
    "awakening_of_insects": "Éveil des insectes",
}


# The French Wikipedia's names where it has them (Nouvel An chinois,
# Fête des lanternes, des bateaux-dragons, de la mi-automne, du double
# neuf; Têt); the Japanese, Korean and Vietnamese festivals French has
# no name for keep their own.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Nouvel An chinois",
    "lantern_festival": "Fête des lanternes",
    "dragon_boat": "Fête des bateaux-dragons",
    "qixi": "Qixi",
    "mid_autumn": "Fête de la mi-automne",
    "double_ninth": "Fête du double neuf",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Têt",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Fête des rois Hùng",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Fête de la mi-automne",
    "kitchen_gods": "Jour des génies du foyer",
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
    "source": "Source\u00a0: {site}",
}


# Each with the "du" or "de la" animal_year needs; the French
# Wikipedia's names (Astrologie chinoise)
ZODIAC = {
    "rat": "du Rat",
    "ox": "du Bœuf",
    "tiger": "du Tigre",
    "rabbit": "du Lapin",
    "dragon": "du Dragon",
    "snake": "du Serpent",
    "horse": "du Cheval",
    "goat": "de la Chèvre",
    "monkey": "du Singe",
    "rooster": "du Coq",
    "dog": "du Chien",
    "pig": "du Cochon",
}


# As the French Wikipedia's articles on the months write them
HIJRI_MONTHS = {
    "muharram": "Mouharram",
    "safar": "Safar",
    "rabi_al_awwal": "Rabiʿ al-awwal",
    "rabi_al_thani": "Rabiʿ ath-thani",
    "jumada_al_ula": "Joumada al-oula",
    "jumada_al_thani": "Joumada ath-thania",
    "rajab": "Rajab",
    "shaban": "Chaabane",
    "ramadan": "Ramadan",
    "shawwal": "Chawwal",
    "dhu_al_qadah": "Dhou al-qiʿda",
    "dhu_al_hijjah": "Dhou al-hijja",
}


# The French Wikipedia's article titles (Aïd el-Fitr, Aïd al-Adha)
HIJRI_OBSERVANCES = {
    "new_year": "Nouvel An islamique",
    "ashura": "Achoura",
    "mawlid": "Mawlid",
    "ramadan": "Début du ramadan",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Aïd el-Fitr",
    "arafah": "Jour d’Arafat",
    "eid_adha": "Aïd al-Adha",
}


# As the French Wikipedia's "Calendrier persan" names them
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Norouz",
    "sizdah_bedar": "Sizdah bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Nuit de Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Tchaharchanbé-Souri",
}


SKY = {
    "sun": "Soleil", "moon": "Lune",
    "mercury": "Mercure", "venus": "Vénus", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturne", "uranus": "Uranus",
    "neptune": "Neptune",
    "facing": "vers {dir}",
    "field_of_view": "{deg}° de champ",
    "overhead": "au zénith",
    "planets_none": "aucune planète visible",
    "star": "étoile",
    "magnitude": "mag. {mag}",
    "search_prompt": "nom ou identifiant de catalogue",
    "search_none": "rien de ce nom",
    "rises_at": "{name} se lève à {time} au {dir}",
    "never_rises": "{name} ne se lève jamais ici",
    "search_jump": "entrée encore pour aller à ce moment",
    "tradition": "tradition",
}


SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "biélorusse",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "chinois",
    "chinese-modern": "chinois contemporain",
    "hawaiian": "hawaïen",
    "indian": "védique",
    "japanese": "loges lunaires japonaises",
    "mandar": "Mandar",
    "maori": "maori",
    "mongolian": "mongol",
    "norse": "nordique",
    "romanian": "roumain",
    "ruelle": "Ruelle",
    "sami": "sami",
    "siberian": "sibérien",
    "tongan": "tongien",
    "tukano": "Tucano",
    "snt": "occidental (Sky & Telescope)",
    "rey": "occidental (H.A.Rey)",
}


# As the French Wikipedia's "Calendrier hébraïque" writes them
HEBREW_MONTHS = {
    "nisan": "Nissan",
    "iyar": "Iyar",
    "sivan": "Sivan",
    "tammuz": "Tammouz",
    "av": "Av",
    "elul": "Eloul",
    "tishrei": "Tishri",
    "cheshvan": "Heshvan",
    "kislev": "Kislev",
    "tevet": "Tevet",
    "shevat": "Shevat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# As the French Wikipedia's "Fêtes juives" and "Calendrier hébraïque"
# name them
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roch Hachana",
    "yom_kippur": "Yom Kippour",
    "sukkot": "Souccot",
    "shemini_atzeret": "Chemini Atseret",
    "simchat_torah": "Sim'hat Torah",
    "shemini_atzeret_simchat_torah": "Chemini Atseret / Sim'hat Torah",
    "hanukkah": "Hanoucca",
    "tu_bishvat": "Tou Bichvat",
    "purim": "Pourim",
    "pesach": "Pessa'h",
    "shavuot": "Chavouot",
    "tisha_bav": "Tisha Beav",
}


# The command line.  Code stays code: commands, flags, choices and the
# placeholders in capitals, and a command to type keeps its straight
# quotes ('linecast wind'); what the reader typed is echoed in « ».
CLI = {
    "or_two": "{first} ou {last}",
    "or_more": "{rest} ou {last}",

    "usage_description": ("linecast {version} — météo, soleil, Lune, ciel, marées, radar et "
                          "cartes pour le terminal"),
    "section_commands": "commandes",
    "section_settings": "réglages (sans valeur pour afficher, avec une valeur pour enregistrer)",
    "section_housekeeping": "entretien",
    "usage_epilog": ("Pour une seule exécution, une option remplace un réglage\u00a0: --location "
                     "\"Québec\" ou 41.88,-87.63, --lang fr, --imperial, --24h. Ajoutez --help à "
                     "n’importe quelle commande pour voir ses options."),
    "moon_tonight": "{icon} {name}, {percent} éclairée",
    "blurb_weather": "Temps actuel, courbe du jour, prévisions et alertes",
    "blurb_sunshine": "La course du soleil, de l’aube à la nuit, ou sur un an",
    "blurb_moon": "La Lune ce soir, lever, coucher et calendrier du mois",
    "blurb_sky": "Étoiles, planètes et Voie lactée comme vous les verriez",
    "blurb_tides": "Marées de la station voisine, ou d’un modèle global",
    "blurb_radar": "Radar météo sur une carte, l’heure passée et à venir",
    "blurb_maps": "Plans de ville, relief ombré et itinéraires",
    "blurb_link": "Créer weather, moon, … en raccourcis à côté de linecast",
    "blurb_doctor": "Fichiers, capacités du terminal, services qui répondent",
    "blurb_completion": "Script de complétion pour bash, zsh, fish ou nushell",
    "blurb_location": "Un lieu fixe, plutôt que celui que suggère votre IP",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}\u00a0: l’unité du vent, quelles que soient les autres",
    "blurb_clock": "12 heures ou 24 heures",
    "blurb_week": "{choices}\u00a0: premier jour de la semaine dans le mois de la Lune",
    "blurb_dewpoint": ("{choices}\u00a0: le point de rosée en ligne discrète derrière la courbe "
                       "horaire des températures"),
    "blurb_dates": "{choices}, pour écrire les dates (solar-hijri par défaut en persan)",
    "blurb_digits": ("latin (0-9) ou native, pour écrire les nombres (native, ۰-۹, par défaut "
                     "en persan)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}\u00a0: le calendrier traditionnel que suit la Lune",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong et dix-sept autres, ou none\u00a0: "
                      "la tradition dont le ciel dessine les constellations"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili ou none\u00a0: les "
                    "heures selon lesquelles sunshine découpe la journée"),

    "argparse_usage": "utilisation\u00a0: ",
    "argparse_options": "options",
    "argparse_positionals": "arguments positionnels",
    "argparse_heading": "{heading}\u00a0:",
    "argparse_error": "{prog}\u00a0: erreur\u00a0: {message}",

    "help_flag": "afficher ce message d’aide et quitter",
    "version_flag": "afficher le numéro de version et quitter",
    "debug_flag": "afficher les informations de diagnostic sur stderr",

    "view_epilog": "Dans une vue interactive, ? affiche les commandes et Échap ferme l’aide.",
    "group_units_clock_language": "unités, horloge et langue",
    "group_units_language": "unités et langue",
    "group_clock_language": "horloge et langue",
    "group_language": "langue",
    "group_icons_colors": "icônes et couleurs",
    "group_output": "sortie",
    "group_other": "autres",

    "location_help": "lieu, en 'lat,lng' ou par son nom",
    "celsius_help": "températures en Celsius, quelles que soient les autres unités",
    "fahrenheit_help": "températures en Fahrenheit, quelles que soient les autres unités",
    "kn_knots": "kn (nœuds)",
    "wind_units_help": ("{choices}\nVitesses du vent dans cette unité, quelles que soient les "
                        "autres unités. Par défaut\u00a0: mph en unités impériales et, en "
                        "métrique, m/s dans les langues dont les prévisions l’emploient, km/h "
                        "ailleurs ('linecast wind' en enregistre une)"),
    "clock_24_help": "format 24 heures",
    "clock_12_help": "format 12 heures",
    "lang_help": ("{codes}, ou une variante régionale\u00a0: {variants}\nLa langue de linecast. "
                  "Par défaut\u00a0: celle du terminal ('linecast language' en enregistre une)"),
    "icons_help": ("glyphes Nerd Font, émojis standard ou Unicode simple. Par défaut\u00a0: ce "
                   "que le terminal sait afficher ('linecast icons' en enregistre un jeu)"),
    "classic_colors_help": "une palette fixe, au lieu d’une palette assortie aux couleurs du terminal",
    "print_help": "afficher une seule fois, au lieu de la vue interactive",
    "width_help": ("largeur du rendu en cellules ou en pourcentage du terminal, p. ex. 80 ou "
                   "50% (implique --print)"),
    "height_help": ("hauteur du rendu en cellules ou en pourcentage du terminal, p. ex. 24 ou "
                    "50% (implique --print)"),
    "oneline_help": "une seule ligne, pour une barre d’état ou une invite",
    "prose_help": "afficher les prévisions rédigées (après --oneline si les deux sont combinées)",
    "json_help": "sortie JSON lisible par une machine (implique --print)",
    "search_help": "chercher un lieu et quitter",

    "zoom_invalid": "attendu\u00a0: un nombre de degrés supérieur à 0, reçu\u00a0: {value}",
    "dimension_invalid": ("attendu\u00a0: un nombre de cellules positif ou un pourcentage "
                          "(0 < % <= 100)"),
    "wind_units_invalid": "attendu\u00a0: {choices}, reçu\u00a0: {value}",
    "flags_together": "impossible de combiner {first} et {second}",
    "size_flags_together": ("--width et --height règlent la taille d’une vue et ne s’utilisent "
                            "pas avec {flags}"),
    "view_flag_refused_today": ("{flag} n’a pas de sortie {mode} ({flag} ouvre une vue, {mode} "
                                "décrit la journée en cours)"),
    "view_flag_refused_now": ("{flag} n’a pas de sortie {mode} ({flag} ouvre une vue, {mode} "
                              "décrit l’instant présent)"),

    "weather_metric_help": ("unités métriques\u00a0: Celsius, km/h (m/s dans les langues qui "
                            "l’emploient), mm"),
    "weather_imperial_help": "unités impériales\u00a0: Fahrenheit, mph, pouces",
    "weather_temp_range_help": ("l’échelle du graphique des températures\u00a0: une année "
                                "typique ici (climate), ces prévisions seules (forecast) ou de "
                                "-40 à 50\u00a0°C (world). Par défaut\u00a0: auto, soit climate "
                                "quand la fenêtre est assez haute"),
    "weather_no_shading_help": "pas d’ombrage jour/nuit derrière le graphique horaire",
    "weather_dewpoint_help": ("le point de rosée en ligne discrète derrière la courbe horaire des "
                              "températures"),
    "weather_year_help": ("ouvrir la vue année\u00a0: maximales, minimales et précipitations "
                          "comparées aux dix dernières années (v alterne prévisions / mois / "
                          "année)"),
    "weather_month_help": ("ouvrir les températures horaires de ce mois (flèches pour changer "
                           "de mois, m pour alterner température / écart)"),
    "weather_month_departure_help": ("ouvrir les écarts de ce mois à la moyenne horaire sur "
                                     "dix ans"),

    "tides_metric_help": "hauteurs en mètres",
    "tides_imperial_help": "hauteurs en pieds",
    "tides_location_help": ("trouver la station la plus proche de 'lat,lng' ou d’un nom de lieu, "
                            "au lieu de votre position"),
    "tides_station_help": "identifiant ou nom de la station (tout fournisseur)",
    "tides_search_help": "chercher une station et quitter (sans requête, comme --nearby)",
    "tides_nearby_help": "lister les stations de marée les plus proches et quitter",
    "tides_month_help": ("ouvrir la vue mois\u00a0: une ligne par jour de marées (v fait défiler "
                         "les vues)"),
    "tides_year_help": ("ouvrir la vue année\u00a0: marnages journaliers prédits et extrêmes "
                        "mesurés, s’il y en a. Nécessite une source qui prédit toute l’année"),
    "tides_makeup_help": ("ouvrir sur ce qui fait la marée\u00a0: ses causes au fil du mois, de "
                          "l’année et du long cycle de la Lune. Nécessite une source qui prédit "
                          "toute l’année"),

    "sunshine_no_text_help": ("masquer le texte d’accompagnement, en gardant le lieu et l’heure "
                              "(t bascule)"),
    "sunshine_year_help": ("ouvrir la vue année\u00a0: chaque jour de l’année en colonne de ciel "
                           "de jour et de nuit (v alterne les vues)"),
    "sunshine_dst_help": ("dans la vue année, montrer les changements d’heure en marches, "
                          "chaque jour à son propre décalage UTC (par défaut\u00a0: le décalage "
                          "d’aujourd’hui toute l’année)"),
    "sunshine_hours_help": ("{choices}\nDécouper la journée selon les heures d’une tradition. "
                            "Les heures de prière selon une convention ou une école nommée, "
                            "comme islamic-mwl, sont listées dans 'linecast hours --help'. Par "
                            "défaut\u00a0: celles de votre langue, s’il y en a ('linecast hours' "
                            "en enregistre un système)"),

    "moon_no_text_help": "masquer le texte de la vue disque (t bascule, le calendrier reste)",
    "moon_month_help": ("ouvrir la vue mois\u00a0: un calendrier des phases du mois (v alterne "
                        "les vues)"),
    "moon_calendar_help": ("{choices}\nAjouter un calendrier traditionnel et ses fêtes, ou l’"
                           "Old Farmer's Almanac. Par défaut\u00a0: le calendrier de votre "
                           "langue, s’il y en a un ('linecast calendar' en enregistre un)"),
    "moon_week_start_help": ("le jour qui ouvre la semaine dans la vue mois. Par défaut\u00a0: "
                             "celui des calendriers de votre pays ('linecast week' en "
                             "enregistre un)"),

    "sky_facing_help": ("direction du regard\u00a0: un point cardinal (N, NE, E, …) ou un azimut "
                        "en degrés (par défaut\u00a0: la Lune si elle est levée, sinon une "
                        "planète brillante, sinon le sud)"),
    "sky_at_help": ("ouvrir sur un objet du ciel, par son nom ou son identifiant de catalogue "
                    "(Véga, Jupiter, Orion, M31), cadré à sa taille"),
    "sky_fov_help": ("nombre de degrés de ciel sur la largeur de l’écran, de 6 à 236 (110 par "
                     "défaut, zoom en direct avec + et -)"),
    "sky_culture_help": ("{choices}\nDessiner les constellations et les noms d’étoiles d’une "
                         "autre tradition à la place de ceux de l’UAI. La touche c les fait "
                         "défiler en direct. Par défaut\u00a0: le ciel de votre langue, s’il y "
                         "en a un ('linecast culture' en enregistre un)"),

    "radar_metric_help": ("unités métriques\u00a0: Celsius, km/h (m/s dans les langues qui "
                          "l’emploient), kilomètres"),
    "radar_imperial_help": "unités impériales\u00a0: Fahrenheit, mph, miles",
    "radar_zoom_help": "degrés de latitude affichés de haut en bas (6 par défaut)",
    "radar_theme_help": ("{choices}\nL’échelle de couleurs de la pluie et de la neige (t en "
                         "change en direct). Par défaut\u00a0: terminal, une échelle tirée de la "
                         "palette de votre terminal"),
    "radar_layer_help": ("{choices}\nCe que montre la carte\u00a0: la pluie et la neige du radar, "
                         "ou la mosaïque satellite horaire des nuages (S bascule en direct). Par "
                         "défaut\u00a0: radar"),
    "radar_layers_help": ("{choices}\nEn surimpression\u00a0: la température en teinte et le "
                          "vent en flèches (1 et 2 les activent en direct). Par défaut\u00a0: "
                          "aucun"),
    "radar_source_help": ("librewxr, rainviewer ou iem (NEXRAD, États-Unis uniquement)\u00a0: une "
                          "seule source pour les images, au lieu de celle choisie pour le lieu, "
                          "pour comparer ce que chacune montre"),

    "maps_metric_help": "unités métriques\u00a0: kilomètres et mètres",
    "maps_imperial_help": "unités impériales\u00a0: miles et pieds",
    "maps_no_text_help": "masquer l’en-tête et le pied de page (t bascule, f gère les étiquettes)",
    "maps_zoom_help": ("degrés de latitude affichés de haut en bas (par défaut 0.05 en vue plan, "
                       "4 en relief)"),
    # The choices' names added, since the French words are not them
    "maps_view_help": ("street (plan des rues), terrain (relief) ou now\u00a0: le globe en relief "
                       "avec le jour et les nuages, en lente rotation, texte et étiquettes "
                       "masqués (t, f, espace basculent). Par défaut\u00a0: street"),
    "maps_to_help": "itinéraire vers un lieu ou 'lat,lng' depuis le départ",
    "maps_from_help": "itinéraire depuis un lieu ou 'lat,lng' (par défaut\u00a0: votre position)",
    "maps_profile_help": "{choices}\u00a0: mode de déplacement (car par défaut)",

    "completion_description": ("Afficher un script de complétion pour le shell, couvrant chaque "
                               "commande, chaque option et les noms courts"),
    "completion_epilog": ("Bash et zsh\u00a0: source <(linecast completion bash). Fish\u00a0: "
                          "linecast completion fish | source. Nushell\u00a0: enregistrez le "
                          "script dans ~/.config/nushell/completions et chargez-le avec `use` "
                          "depuis config.nu. Il couvre les noms courts que `linecast link` a "
                          "créés jusque-là."),
    "completion_shell_help": "bash, zsh, fish ou nu (nushell)",
    "completion_unknown_shell": "linecast completion\u00a0: shell inconnu «\u00a0{shell}\u00a0»",
    "completion_shells": "Valeurs possibles\u00a0: {shells}",

    "link_description": "Créer (ou supprimer) les commandes courtes, en liens vers linecast",
    "link_dir_help": "où placer les liens (par défaut\u00a0: à côté de linecast)",
    "link_remove_help": "supprimer les liens créés par cette commande",
    "link_in": "dans {directory}\u00a0:",
    "link_linked": "{name}\u00a0: lien vers linecast créé",
    "link_copied": "{name}\u00a0: copie de linecast créée",
    "link_kept": "déjà liés\u00a0: {names}",
    "link_refused": ("{name}\u00a0: autre chose est installé ici, laissé tel quel (utilisez "
                     "plutôt alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} n’est pas dans votre PATH.",
    "link_removed": "supprimés\u00a0: {names}",
    "link_none_removed": "rien à supprimer",
    "link_not_ours": "{name}\u00a0: pas un lien vers linecast, laissé tel quel",
    "link_no_binary": ("linecast link a besoin du programme linecast installé. Lancez-le avec "
                       "`linecast link`, pas via python -m."),
    "link_not_a_directory": "{directory} n’est pas un répertoire.",
    "link_cannot_write": ("Impossible d’écrire dans {directory}\u00a0: {reason}. --dir place les "
                          "liens dans un répertoire à vous, présent dans votre PATH, comme "
                          "~/.local/bin."),

    "unknown_command": "linecast\u00a0: commande inconnue «\u00a0{command}\u00a0»",
    "did_you_mean": "Vouliez-vous dire '{command}'\u00a0?",
    "run_help": "Lancez 'linecast --help' pour l’aide.",
    "place_not_found": "Aucun lieu ne correspond à «\u00a0{query}\u00a0».",
    "place_off_planet": ("«\u00a0{query}\u00a0» n’est pas sur la planète\u00a0: la latitude va de "
                         "-90 à 90, et la longitude de -180 à 180."),
    "search_failed": "Échec de la recherche\u00a0: {error}",
    "location_unknown": "Impossible de déterminer le lieu.",
    "weather_unavailable": "Impossible de récupérer les données météo.",
    "search_usage_flag": "Utilisation\u00a0: {prog} --location LAT,LNG",
    "search_usage_or": "         ou\u00a0: linecast location set LAT,LNG",
    "search_usage": "Utilisation\u00a0: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps\u00a0: profil «\u00a0{profile}\u00a0» invalide — choisissez {choices}",
    "maps_geocoder_unreachable": "maps\u00a0: impossible de joindre un géocodeur pour {flag}",
    "radar_unknown_theme": "Thème radar inconnu\u00a0: «\u00a0{theme}\u00a0». Thèmes\u00a0: {themes}.",
    "radar_unknown_layers": ("Couche radar inconnue dans «\u00a0{layers}\u00a0». Couches\u00a0: "
                             "temp, wind."),
    "radar_unknown_layer": "Couche radar inconnue. Couches\u00a0: radar, satellite.",
    "radar_unknown_source": "Source radar inconnue. Sources\u00a0: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "ce n’est pas une direction\u00a0: {text}",
    "sky_not_found": "rien dans le ciel ne s’appelle {name}",
    "sky_not_found_near": "rien dans le ciel ne s’appelle {name}. Vouliez-vous dire {near}\u00a0?",
    "tides_no_station_matching": ("Aucune station ne correspond à «\u00a0{query}\u00a0». Essayez "
                                  "`linecast tides --nearby` pour lister les stations les plus "
                                  "proches."),
    "tides_location_unknown": ("Impossible de déterminer le lieu pour chercher une station de "
                               "marée."),
    "tides_no_station": ("Aucune station de marée à moins de 100\u00a0milles marins, et le modèle "
                         "de marée global ne couvre pas ce lieu (peut-être à l’intérieur des "
                         "terres)."),
    "tides_no_station_try": ("Essayez `linecast tides --nearby` pour lister les stations les "
                             "plus proches, ou `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Pour couvrir plus de stations, définissez LINECAST_TIDECHECK_KEY "
                             "(gratuit sur tidecheck.com)."),
    "tides_view_unavailable": ("{flag} n’est pas disponible pour {station}\u00a0: cette source ne "
                               "prédit pas toute l’année. Essayez --month"),
    "tides_nearest": "Stations de marée les plus proches\u00a0:",
    "tides_more_stations": "... et {n} autres",
    "tides_more_stations_one": "... et {n} autre",
    "tides_station_hint": "Utilisez `linecast tides --station <id or name>` pour en afficher une.",
    "unit_km": "km",
    "unit_mi": "mi",
    "tidecheck_used": ("TideCheck\u00a0: {used} sur {limit} requêtes gratuites utilisées "
                       "aujourd’hui (UTC)"),
    "tidecheck_spent": ("TideCheck\u00a0: les {limit} requêtes gratuites du jour sont épuisées "
                        "(UTC), seuls les résultats en cache servent jusqu’à la remise à zéro"),
    "tidecheck_sent": "TideCheck\u00a0: {used} requêtes envoyées aujourd’hui (UTC)",
    "tidecheck_sent_one": "TideCheck\u00a0: {used} requête envoyée aujourd’hui (UTC)",

    "doctor_description": ("Montrer où linecast garde ses fichiers, ce qu’il voit du terminal et "
                           "quels fournisseurs répondent"),
    "doctor_offline_help": "ne pas interroger les fournisseurs",
    "doctor_json_help": "le même rapport en un seul objet JSON, pour les rapports de bogue",

    "setting_fixed": "fixé",
    "setting_overridden": "Le réglage enregistré ({saved}) est remplacé par {source}.",
    "setting_run_to_fix": "Lancez {commands} pour le fixer.",
    "setting_run_to_fix_one": "Lancez {commands} pour en fixer un.",
    "setting_run_auto_default": "Lancez '{command}' pour revenir à la valeur par défaut.",
    "setting_run_auto_again": "Lancez '{command}' pour suivre à nouveau la langue.",
    "setting_run_auto_instead": "Lancez '{command}' pour suivre plutôt la langue.",
    "setting_help_show": "afficher le réglage {name} actuel (par défaut)",
    "setting_help_auto_language": "effacer le réglage enregistré et suivre la langue",
    "config_unsaved": "Impossible d’enregistrer les réglages dans {path}\u00a0: {reason}",
    "config_unreadable": ("le fichier est illisible ({error}). Corrigez-le ou supprimez-le, puis "
                          "réessayez"),
    "config_not_object": ("le fichier ne contient pas d’objet JSON. Corrigez-le ou supprimez-le, "
                          "puis réessayez"),

    "location_description": "Afficher ou définir un lieu fixe qui remplace la géolocalisation par IP",
    "location_help_set": "enregistrer un lieu fixe",
    "location_help_place": "nom de lieu ou 'lat,lng'",
    "location_help_auto": "effacer le lieu fixe et utiliser la géolocalisation par IP",
    "location_help_search": "lister les lieux correspondant à une requête",
    "location_help_query": "une partie d’un nom de lieu",
    "location_auto_tag": "auto (géolocalisation par IP)",
    "location_run_auto": "Lancez 'linecast location auto' pour revenir à la géolocalisation par IP.",
    "location_set": "Lieu fixé\u00a0: {label} ({latlng})",
    "location_auto": "Lieu réglé sur auto (géolocalisation par IP)",

    "language_description": "Afficher ou définir la langue de linecast",
    "language_help_action": ("afficher la langue actuelle (par défaut), enregistrer un code de "
                             "langue, ou auto pour suivre la langue du terminal"),
    "language_epilog": ("Langues\u00a0: {codes}. Variantes régionales\u00a0: {variants}. Un nom "
                        "de locale fonctionne aussi (zh-TW donne zh-Hant, pt_BR donne pt), et un "
                        "autre code de deux lettres est gardé pour les fournisseurs qui publient "
                        "dans cette langue (les alertes de l’Inde, par exemple), le reste "
                        "demeurant en anglais."),
    "language_invalid": ("«\u00a0{value}\u00a0» n’est pas un code de langue (choix "
                         "possibles\u00a0: {codes})"),
    "language_unspoken": ("pas une langue de linecast, donc l’anglais, sauf chez un fournisseur "
                          "qui la publie"),
    "language_default": "par défaut",
    "language_pick": "Lancez 'linecast language <code>' pour en choisir une parmi\u00a0:",
    "language_variants": "ou une variante régionale\u00a0:",
    "language_run_auto": "Lancez 'linecast language auto' pour suivre la langue du terminal.",
    "language_set": "Langue réglée sur {code} ({name})",
    "language_auto_locale": "Langue réglée sur auto ({code} {name}, d’après {source})",
    "language_auto_english": "Langue réglée sur auto (anglais)",

    "units_description": "Afficher ou définir les unités de mesure préférées",
    "units_help_metric": "Celsius, km/h (m/s dans certaines langues), mm et mètres partout",
    "units_help_imperial": "Fahrenheit, mph, pouces et pieds partout",
    "units_help_auto": "effacer les unités enregistrées et utiliser celles de votre pays",
    "units_auto_unknown": "auto\u00a0: pays inconnu, donc metric",
    "units_set_metric": "Unités réglées sur metric (Celsius, km/h ou m/s, mm, mètres)",
    "units_set_imperial": "Unités réglées sur imperial (Fahrenheit, mph, pouces, pieds)",
    "units_auto": "Unités réglées sur auto (metric, ou imperial aux États-Unis)",

    "wind_description": "Afficher ou définir l’unité des vitesses du vent dans weather et radar",
    "wind_help_kmh": "kilomètres par heure, quelles que soient les autres unités",
    "wind_help_ms": "mètres par seconde, quelles que soient les autres unités",
    "wind_help_mph": "miles par heure, quelles que soient les autres unités",
    "wind_help_kn": "nœuds, quelles que soient les autres unités",
    "wind_help_auto": "effacer l’unité de vent enregistrée et suivre les unités et la langue",
    "wind_auto_tag": "auto\u00a0: unités {units}, {code}",
    "wind_set": "Vitesses du vent réglées sur {unit}",
    "wind_auto": "Vitesses du vent réglées sur auto (selon les unités et la langue)",

    "clock_description": "Afficher ou définir le format horaire préféré (12 heures ou 24 heures)",
    "clock_help_12": "format 12 heures partout",
    "clock_help_24": "format 24 heures partout",
    "clock_help_auto": "effacer le format enregistré et utiliser celui de votre pays",
    "clock_value": "{n} heures",
    "clock_auto_unknown": "auto\u00a0: pays inconnu, donc 24 heures",
    "clock_set": "Format horaire réglé sur {n} heures",
    "clock_auto": "Format horaire réglé sur auto (selon le pays)",

    "week_description": ("Afficher ou définir le jour qui ouvre la semaine dans la vue mois de la "
                         "Lune"),
    "week_help_monday": "commencer la semaine le lundi partout",
    "week_help_sunday": "commencer la semaine le dimanche partout",
    "week_help_saturday": "commencer la semaine le samedi partout",
    "week_help_auto": "effacer le réglage enregistré et utiliser celui de votre pays",
    "week_auto_unknown": "auto\u00a0: pays inconnu, donc monday",
    "week_set": "Début de semaine réglé sur {week}",
    "week_auto": "Début de semaine réglé sur auto (selon le pays)",

    "dewpoint_description": "Afficher ou définir si le graphique horaire montre le point de rosée",
    "dewpoint_help_off": "pas de ligne du point de rosée sur le graphique horaire",
    "dewpoint_help_on": ("le point de rosée en ligne discrète derrière la courbe horaire des "
                         "températures"),
    "dewpoint_help_auto": "effacer le réglage enregistré (off par défaut)",
    "dewpoint_set": "Ligne du point de rosée réglée sur {value}",
    "dewpoint_auto": "Ligne du point de rosée réglée sur auto (off par défaut)",

    "dates_description": "Afficher ou définir le calendrier dans lequel les dates sont écrites",
    "dates_help_gregorian": "dates grégoriennes dans toutes les langues",
    "dates_help_solar_hijri": ("dates du calendrier hégirien solaire, le calendrier civil de "
                               "l’Iran, dans toutes les langues"),
    "dates_auto_tag": "auto\u00a0: solar-hijri avec --lang fa, gregorian sinon",
    "dates_set": "Dates réglées sur le calendrier {choice} dans toutes les langues",
    "dates_auto": "Dates réglées sur auto (solar-hijri avec --lang fa, gregorian sinon)",

    "digits_description": "Afficher ou définir les chiffres dans lesquels les nombres sont écrits",
    "digits_help_latin": "0-9 dans toutes les langues",
    "digits_help_native": ("les chiffres propres à la langue (۰-۹ en persan), sans effet sur les "
                           "langues qui n’en ont pas"),
    "digits_auto_tag": "auto\u00a0: les chiffres propres à la langue s’il y en a, 0-9 sinon",
    "digits_set_latin": "Chiffres réglés sur 0-9 dans toutes les langues",
    "digits_set_native": "Chiffres réglés sur ceux de chaque langue, quand elle en a",
    "digits_auto": ("Chiffres réglés sur auto (les chiffres propres à la langue s’il y en a, 0-9 "
                    "sinon)"),

    "icons_description": "Afficher ou définir le jeu d’icônes préféré",
    "icons_help_nerd": "glyphes Nerd Font partout (votre police doit être une Nerd Font)",
    "icons_help_emoji": "émojis standard partout",
    "icons_help_plain": "Unicode simple partout",
    "icons_help_auto": "effacer le jeu enregistré et le détecter d’après le terminal",
    "icons_detected": "Détecté d’après le terminal. Une sortie redirigée est toujours en plain.",
    "icons_set_nerd": "Icônes réglées sur nerd (glyphes Nerd Font)",
    "icons_set_emoji": "Icônes réglées sur emoji (émojis standard)",
    "icons_set_plain": "Icônes réglées sur plain (Unicode simple)",
    "icons_auto": "Icônes réglées sur auto (détectées d’après le terminal)",

    "calendar_description": "Afficher ou définir le calendrier traditionnel que suit la Lune",
    "calendar_help_chinese": "农历 — mois comptés depuis les nouvelles lunes à UTC+8",
    "calendar_help_japanese": "旧暦 — les mêmes règles à UTC+9",
    "calendar_help_korean": "음력 — les mêmes règles à UTC+9",
    "calendar_help_vietnamese": "âm lịch — les mêmes règles à UTC+7",
    "calendar_help_thai": "จันทรคติไทย — l’arithmétique Suriyayart, avec les วันพระ et les fêtes",
    "calendar_help_hawaiian": ("Kaulana Mahina — nuits comptées depuis le premier croissant "
                               "visible au-dessus d’Hawaï"),
    "calendar_help_samoan": ("Samoa américaines — nuits comptées depuis le premier croissant "
                             "visible au-dessus de Pago Pago"),
    "calendar_help_chamorro": ("Guam — nuits comptées depuis le premier croissant visible "
                               "au-dessus de Hagåtña"),
    "calendar_help_refaluwasch": ("Îles Mariannes du Nord — les mêmes nuits, avec les noms "
                                  "CHamoru et Refaluwasch"),
    "calendar_help_islamic": ("Umm al-Qura — la date hégirienne selon la règle civile de "
                              "l’Arabie saoudite, avec le ramadan, les deux Aïds et les autres "
                              "fêtes"),
    "calendar_help_hebrew": ("Hébraïque — la date selon le calendrier fixe, avec Roch Hachana, "
                             "Pessa'h et les autres fêtes"),
    "calendar_help_icelandic": ("Misseristal — les semaines d’été et d’hiver de l’ancien "
                                "calendrier islandais, ses mois de Harpa à Einmánuður, ses jours "
                                "et ses lunes nommés"),
    "calendar_help_almanac": "Old Farmer's Almanac — jardinage selon la Lune et périodes solunaires",
    "calendar_help_none": "aucune ligne de calendrier, quelle que soit la langue",
    "calendar_help_auto": "effacer le calendrier enregistré et suivre la langue",
    "calendar_natural": ("chinese avec --lang zh, japanese avec ja, korean avec ko, vietnamese "
                         "avec vi, thai avec th, islamic avec fa, ar ou ur, hebrew avec he, "
                         "icelandic avec is, none sinon"),
    "calendar_set_none": ("Calendrier désactivé\u00a0: le panneau de la Lune ne garde que les "
                          "lignes de phase"),
    "calendar_set_lunisolar": ("Calendrier réglé sur {choice}\u00a0: la Lune affiche sa date "
                               "lunaire, le terme solaire et la prochaine fête, dans toutes les "
                               "langues"),
    "calendar_set_hawaiian": ("Calendrier réglé sur {choice}\u00a0: la Lune nomme chaque nuit — "
                              "les pō mahina, leur anahulu et leur conseil — dans toutes les "
                              "langues"),
    "calendar_set_samoan": ("Calendrier réglé sur {choice}\u00a0: la Lune nomme chaque nuit selon "
                            "le calendrier lunaire des Samoa américaines — de Masina Fou à "
                            "Masina Maunā — dans toutes les langues"),
    "calendar_set_chamorro": ("Calendrier réglé sur {choice}\u00a0: la Lune nomme chaque nuit "
                              "selon le calendrier lunaire de Guam — de Sinahen Håcha à Sinahi — "
                              "dans toutes les langues"),
    "calendar_set_refaluwasch": ("Calendrier réglé sur {choice}\u00a0: la Lune nomme chaque nuit "
                                 "selon le calendrier lunaire des îles Mariannes du Nord, le nom "
                                 "CHamoru suivi du nom Refaluwasch, dans toutes les langues"),
    "calendar_set_islamic": ("Calendrier réglé sur {choice}\u00a0: la Lune affiche la date "
                             "hégirienne du calendrier Umm al-Qura, le mois à venir et la "
                             "prochaine fête, dans toutes les langues"),
    "calendar_set_hebrew": ("Calendrier réglé sur {choice}\u00a0: la Lune affiche la date "
                            "hébraïque, le mois à venir et la prochaine fête, dans toutes les "
                            "langues"),
    "calendar_set_icelandic": ("Calendrier réglé sur {choice}\u00a0: la Lune affiche la semaine "
                               "d’été ou d’hiver, le mois, et les jours et lunes nommés de "
                               "l’ancien calendrier islandais, dans toutes les langues"),
    "calendar_set_thai": ("Calendrier réglé sur {choice}\u00a0: la Lune affiche sa date lunaire, "
                          "le prochain วันพระ et la prochaine fête, dans toutes les langues"),
    "calendar_set_almanac": ("Calendrier réglé sur {choice}\u00a0: la Lune affiche la règle de "
                             "jardinage de l’Old Farmer's Almanac et les périodes solunaires du "
                             "jour, dans toutes les langues"),
    "calendar_auto": ("Calendrier réglé sur auto (chinese avec --lang zh, japanese avec ja, "
                      "korean avec ko, vietnamese avec vi, thai avec th, islamic avec fa, ar ou ur, "
                      "hebrew avec he, icelandic avec is, none sinon)"),

    "hours_description": ("Afficher ou définir le système d’heures selon lequel sunshine découpe "
                          "la journée"),
    "hours_help_halachic": ("les zmanim selon le Gr\"a\u00a0: douze heures du lever au coucher du "
                            "soleil, avec les repères du jour"),
    "hours_help_halachic_mga": ("les zmanim selon le Magen Avraham\u00a0: d’alot à tzeit, "
                                "soixante-douze minutes de part et d’autre"),
    "hours_help_roman": "douze horae le jour, quatre vigiliae la nuit",
    "hours_help_japanese": "不定時法 — six koku de jour et six de nuit, selon les cloches d’Edo",
    "hours_help_islamic": ("les heures de prière, de Fajr à Isha, selon la convention du pays, et "
                           "le jeûne du ramadan"),
    "hours_help_islamic_hanafi": "de même, avec l’Asr hanafite",
    "hours_help_islamic_shafii": "de même, avec l’Asr chaféite",
    "hours_help_method": "la convention {name}",
    "hours_help_swahili": ("heure swahilie\u00a0: saa 1 asubuhi à sept heures du matin, saa 1 "
                           "usiku à sept heures du soir"),
    "hours_help_none": "aucune heure, quelle que soit la langue",
    "hours_help_auto": "effacer le système enregistré et suivre la langue",
    "hours_natural": "swahili avec --lang sw, sinon none",
    "hours_run_to_choose": "Lancez {commands} pour découper la journée selon l’un d’eux.",
    "hours_run_auto": "Lancez '{command}' pour effacer le réglage.",
    "hours_set_none": "Heures désactivées\u00a0: sunshine garde l’heure civile",
    "hours_set_halachic": ("Heures réglées sur {choice}\u00a0: sunshine découpe la journée selon "
                           "les zmanim du Gr\"a, douze heures du lever au coucher du soleil, et "
                           "les repères du jour d’alot à tzeit"),
    "hours_set_halachic_mga": ("Heures réglées sur {choice}\u00a0: sunshine découpe la journée "
                               "selon les zmanim du Magen Avraham, douze heures d’alot à tzeit, "
                               "soixante-douze minutes avant le lever et après le coucher du "
                               "soleil"),
    "hours_set_roman": ("Heures réglées sur {choice}\u00a0: sunshine découpe la journée en douze "
                        "horae de jour et quatre vigiliae de nuit"),
    "hours_set_japanese": ("Heures réglées sur {choice}\u00a0: sunshine découpe la journée en six "
                           "koku de jour et six de nuit, de 明六つ à 暮六つ, comme les sonnaient "
                           "les cloches d’Edo"),
    "hours_set_islamic": ("Heures réglées sur {choice}\u00a0: sunshine découpe la journée par les "
                          "heures de prière, de Fajr à Isha, selon la convention du pays, et le "
                          "jeûne du ramadan"),
    "hours_set_swahili": ("Heures réglées sur {choice}\u00a0: sunshine lit la journée à l’heure "
                          "swahilie, douze heures à partir de six heures du matin et douze à "
                          "partir de six heures du soir, saa 1 asubuhi à sept heures"),
    "hours_set_islamic_hanafi": ("Heures réglées sur {choice}\u00a0: sunshine découpe la journée "
                                 "par les heures de prière, avec l’Asr plus tardif de l’école "
                                 "hanafite"),
    "hours_set_islamic_shafii": ("Heures réglées sur {choice}\u00a0: sunshine découpe la journée "
                                 "par les heures de prière, avec l’Asr de l’école chaféite, quel "
                                 "que soit le pays"),
    "hours_set_method": ("Heures réglées sur {choice}\u00a0: sunshine découpe la journée par les "
                         "heures de prière de la convention {name}, quel que soit le pays"),
    "hours_auto": "Heures réglées sur auto (swahili avec --lang sw, sinon none)",

    "culture_description": ("Afficher ou définir la tradition du ciel que dessine la commande "
                            "sky\u00a0: les constellations et les noms d’étoiles qu’elle utilise"),
    "culture_help_none": "le ciel de l’UAI, quelle que soit la langue",
    "culture_help_auto": "effacer la tradition enregistrée et suivre la langue",
    "culture_natural": "chinese avec --lang zh, sinon le ciel de l’UAI",
    "culture_run_to_fix": ("Lancez 'linecast culture NAME' pour en fixer une ('linecast culture "
                           "--help' les liste)."),
    "culture_set_none": ("Tradition désactivée\u00a0: le ciel garde les constellations et les noms "
                         "de l’UAI"),
    # The title in brackets, where it reads as it stands
    "culture_set": ("Tradition réglée sur {choice} ({title})\u00a0: le ciel dessine ses "
                    "constellations et ses noms d’étoiles dans toutes les langues"),
    "culture_auto": "Tradition réglée sur auto (chinese avec --lang zh, sinon le ciel de l’UAI)",
}


DOCTOR = {
    "paths": "chemins",
    "terminal": "terminal",
    "preferences": "préférences",
    "environment": "environnement",
    "providers": "fournisseurs",
    "version": "version",
    "platform": "plateforme",
    "install": "installation",
    "settings": "réglages",
    "cache": "cache",
    "map_tiles": "tuiles de carte",
    "color": "couleurs",
    "size": "taille",
    "icons": "icônes",
    "glyph_check": "test des glyphes",
    "glyph_width": "largeur glyphes",
    "theme": "thème",
    "right_to_left": "droite à gauche",
    "script_check": "test d’écritures",
    "units": "unités",
    "wind": "vent",
    "clock": "horloge",
    "dewpoint": "point de rosée",
    "week": "semaine",
    "dates": "dates",
    "digits": "chiffres",
    "location": "lieu",
    "language": "langue",
    "calendar": "calendrier",
    "culture": "tradition",
    "hours": "heures",
    "install_temporary": "temporaire (get.sh) — `pip install linecast` pour la garder",
    "settings_exists": "existe\u00a0: {keys}",
    "settings_ignored": "{name} (ignoré)",
    "settings_no_keys": "aucune clé",
    "not_created": "pas encore créé",
    "cache_exists": "existe\u00a0: {count} fichiers, {size}",
    "cache_exists_one": "existe\u00a0: {count} fichier, {size}",
    "more_than": "plus de {count}",
    "unit_b": "o",
    "unit_kb": "ko",
    "unit_mb": "Mo",
    "unit_gb": "Go",
    "cache_writable": "accessible en écriture",
    "cache_not_writable": "NON accessible en écriture ({reason})",
    "map_tiles_size": "{size} de ce total (plafond {cap}, nettoyé au lancement de maps)",
    "cache_legacy": ("l’ancien emplacement — ~/Library/Caches/linecast prend le relais une fois "
                     "celui-ci supprimé"),
    "size_unknown": "inconnue (pas un terminal)",
    "unset": "non défini",
    # Agrees with the row's "lieu"
    "set": "défini",
    "not_tty": "stdout n’est pas un tty",
    "theme_classic": "palette fixe (--classic-colors)",
    "theme_probed": "palette du terminal (sondée)",
    "theme_not_tty": "palette fixe (pas de sondage\u00a0: stdout n’est pas un tty)",
    "theme_no_answer": "palette fixe (le terminal n’a pas répondu à la sonde)",
    "theme_tmux": ("dans {name} — la transmission de la palette du terminal nécessite tmux 3.6 ou "
                   "plus récent"),
    "icons_nerd": "nerd font (ce terminal fournit les glyphes)",
    "icons_emoji": ("emoji (terminal interactif — lancez 'linecast icons nerd' si votre police "
                    "est une Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout n’est pas un tty)",
    "icons_plain_console": ("plain (cette console n’est pas réputée afficher les émojis — "
                            "'linecast icons' choisit un jeu)"),
    "glyphs_measured": "réponses de ce terminal",
    "glyphs_assumed": "supposées, le terminal n’ayant pas répondu à la sonde",
    "bidi_off": "pas de mise en ordre (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("le terminal (LINECAST_BIDI=terminal) ordonne chaque segment et lie les "
                          "lettres, linecast se chargeant de la mise en page"),
    "bidi_terminal_known": ("{terminal} ordonne chaque segment et lie les lettres, linecast se "
                            "chargeant de la mise en page"),
    "bidi_misplaces": ("{terminal} affiche trop à droite ce qui suit un texte de droite à gauche, "
                       "ce que linecast ne peut pas corriger\u00a0: pour le persan, l’arabe ou "
                       "l’hébreu, utilisez un autre terminal"),
    "bidi_reads_backwards": ("si le persan, l’arabe ou l’hébreu s’affiche à l’envers, le rendu "
                             "bidi du terminal est désactivé\u00a0: réglez LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast ordonne et lie les lettres, et demande au terminal de les "
                      "afficher telles quelles"),
    "bidi_tmux": ("dans tmux, la demande n’atteint le terminal extérieur qu’avec 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "marées {units} ({source})",
    # The semicolon takes the no-break space this file sets before the
    # other high marks (\u00a0: and \u00a0?)
    "joiner": "\u00a0; ",
    "location_auto": "auto (géolocalisation par IP)",
    "nothing_set": "rien de défini",
    "providers_skipped": "ignorés (--offline)",
}
