"""Spanish.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Español"


DAY_NAMES = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]


FULL_DAY_NAMES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


MONTHS = ["ene", "feb", "mar", "abr", "may", "jun",
          "jul", "ago", "sep", "oct", "nov", "dic"]
FULL_MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio",
               "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


# As es.wikipedia's "Calendario persa" spells them
SOLAR_HIJRI_MONTHS = {
    "farvardin": "Farvardín",
    "ordibehesht": "Ordibehesht",
    "khordad": "Jordad",
    "tir": "Tir",
    "mordad": "Mordad",
    "shahrivar": "Shahrivar",
    "mehr": "Mehr",
    "aban": "Abán",
    "azar": "Azar",
    "dey": "Dey",
    "bahman": "Bahmán",
    "esfand": "Esfand",
}


MOON_PHASES = ["Luna nueva", "Creciente", "Cuarto creciente", "Gibosa creciente",
               "Luna llena", "Gibosa menguante", "Cuarto menguante", "Menguante"]


HELP = {
    "settings": "ajustes",
    "save_settings": "Guardar cambios",
    "unsaved": "sin guardar",
    "saved": "guardado",
    "settings_saved": "Guardado como predeterminado.",
    "hint_colors": "colores",
    "hint_mode": "modo",
    "hint_view": "cambiar vista",
    "weather_views": "vista previsión / mes / año",
    "month_colors": "temperatura / desviación de la media",
    "history_refresh": "actualizar historial horario",
    "hint_help": "ayuda",
    "key_wheel": "rueda",
    "key_space": "espacio",
    "key_hover": "puntero",
    "key_click": "clic",
    "key_drag": "arrastrar",
    "key_enter": "enter",
    "forecast": "recorrer el pronóstico",
    "now": "volver al presente",
    "alert": "leer una alerta",
    "radar_hover": "leer alertas, temperatura y viento",
    "browser": "abrir alerta en el navegador",
    "refresh": "actualizar pronóstico",
    "time30": "mover el tiempo 30 minutos",
    "time15": "mover el tiempo 15 minutos",
    "year": "vista día / año",
    "bar_colors": "colores de las barras",
    "sun_times": "horas de salida y puesta del sol",
    "turn_moon": "girar la Luna",
    "hide_text": "ocultar / mostrar el texto",
    "calendar": "vista disco / calendario",
    "months": "cambiar de mes",
    "years": "cambiar de año",
    "days": "cambiar de día",
    "ends": "inicio / fin",
    "tide_views": "vista día / mes / año / composición",
    "tide_views_no_year": "vista día / mes",
    "tide_times": "el nivel del agua a esa hora",
    "moon_times": "fase y horas de salida / puesta",
    "day": "abrir el disco en ese día",
    "look": "mirar alrededor",
    "target": "ir al objeto; otra vez a su salida",
    "figures": "figuras / nombres de constelaciones",
    "cultures": "tradiciones del cielo",
    "calendars": "calendarios tradicionales",
    "play_time": "tiempo: hora / día / semana por segundo",
    "compass": "mirar N, NE, E, SE, S, SO, O, NO",
    "zenith": "mirar al cenit",
    "moon": "mirar la Luna si está sobre el horizonte",
    "frames": "avanzar fotogramas y pausar",
    "play": "reproducir / pausar (vuelve al presente)",
    "temperature": "capa de temperatura",
    "wind": "capa de viento",
    "alerts": "capa de alertas",
    "theme": "elegir tema",
    "satellite": "radar / satélite",
    "help_title": "teclas",
    "help_close": "esc cerrar",
    "help_pan": "mover",
    "help_hover": "identificar",
    "help_zoom": "zoom",
    "help_search": "buscar",
    "help_keys": "esta lista",
    "help_quit": "salir",
}


WEATHER = {
    "month_temperature": "Temperatura horaria",
    "month_departure": "Desviación de la media horaria de {span}",
    "month_from_average": "{value} respecto a la media",
    "month_at_average": "media",
    "month_estimate": "Estimación reciente del modelo",
    "month_repeat": "Hora repetida: media de ambas lecturas",
    "month_small": "Esta vista necesita al menos {cols} columnas y {rows} filas.",
    "month_loading": "Cargando historial horario…",
    "month_unavailable": "Historial horario no disponible.",
    "month_partial": "Parte del historial horario no está disponible.",
    "month_average": "Media: misma hora, fechas a siete días de distancia, diez años.",
    "month_rows": "Dos días por fila en terminales bajos; pasa el cursor para leer ambos.",
    "month_missing": "Las horas ausentes quedan en blanco; las repetidas se promedian.",
    "month_extremes": "Columna derecha: lecturas horarias mínima y máxima de cada fila.",
    "today": "hoy",
    "today_short": "hoy",
    "forecast_stale": "Este pronóstico es del {day}; no se pudo obtener uno más reciente.",
    "forecast_stale_at": "Este pronóstico es del {day}; no se pudo obtener uno más reciente a las {time}.",
    "forecast_fetching": "Obteniendo un pronóstico más reciente…",
    "loading": "Cargando",
    "alerts_unavailable": "No se pudieron consultar las alertas.",
    "alerts_stale": "Alertas actualizadas por última vez: {when}; no se pudo comprobar si hay nuevas.",
    "retry_run": "Vuelva a ejecutar para reintentar.",
    "retry_key": "Presione r para reintentar.",
    "credit_forecast": "Datos meteorológicos de {source}",
    "credit_alerts": "Alertas de {source}",
    "credit_current": "Condiciones actuales de {source}",
    "credit_observed": "Observado a las {time} en {place}, a {distance}",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "feels": "sens.",
    "wind": "Viento",
    "gusts": "ráfagas",
    "humidity": "Humedad",
    "chance": "{p} de probabilidad",
    "chance_of": "{p} de probabilidad de {what}",
    "cloud": "Nubes {p}",
    "heaviest_around": "máximo hacia las {time}",
    "amount_between": "{amount} de {a} a {b}",
    "amount_all_day": "{amount} durante todo el día",
    "dew_pt": "Pto rocío",
    "uv": "UV",
    "aqi": "ICA",
    "until": "hasta {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "La humedad aumenta la sensación de calor",
    "feels_sun": "El sol aumenta la sensación de calor",
    "feels_wind": "El viento aumenta la sensación de frío",
    "feels_dry": "El aire seco aumenta la sensación de frío",
    # Comparative line
    "same_temp": "parecida a la de {ref_day}",
    "bit_warmer": "algo más alta que la de {ref_day}",
    "bit_cooler": "algo más baja que la de {ref_day}",
    "warmer": "más alta que la de {ref_day}",
    "cooler": "más baja que la de {ref_day}",
    "much_warmer": "mucho más alta que la de {ref_day}",
    "much_cooler": "mucho más baja que la de {ref_day}",
    "today_subj": "La máxima de hoy",
    "tomorrow_subj": "La máxima de mañana",
    "yesterday": "ayer",
    "today_ref": "hoy",
    "will_be": "{subject} será {comparison}",
    # Precipitation line
    "ending": "{desc} que cesará {time}",
    "continuing": "{desc} durante todo el día",
    "ending_becoming": "{desc} que dará paso a {peak} {peak_time} y cesará {time}",
    "continuing_becoming": "{desc} y, {peak_time}, {peak} durante el resto del día",
    "starting": "probable {desc} {time}",
    "starting_becoming": "probable {desc} {time} y {peak} {peak_time}",
    "shortly": "en breve",
    "in_about_an_hour": "dentro de una hora aproximadamente",
    "in_a_couple_hours": "en un par de horas",
    "around": "hacia las {time}",
    "around_noon": "hacia el mediodía",
    # Tomorrow's hours, and a span of hours in one day.  Each end of
    # the span carries its own article: "de las 7:00 a las 10:00", "de
    # la 1:00 a las 3:00", "del mediodía a las 14:00"
    "around_tomorrow": "mañana hacia las {time}",
    "span_hours": "{start} {end}",
    "span_hours_tomorrow": "mañana {start} {end}",
    "hour_from": "de las {time}",
    "hour_to": "a las {time}",
    "around_midnight": "hacia la medianoche",
    "around_noon_tomorrow": "mañana hacia el mediodía",
    "noon_from": "del mediodía",
    "noon_to": "al mediodía",
    "midnight_from": "de la medianoche",
    "midnight_to": "a la medianoche",
    "same_time": "también",
    # After "hasta", for a deadline the sentence before has named
    "same_time_by": "entonces",
    "overnight": "de madrugada",
    "early_tomorrow_morning": "mañana temprano",
    "tomorrow_morning": "mañana por la mañana",
    "tomorrow_afternoon": "mañana por la tarde",
    "tomorrow_evening": "mañana por la noche",
    "on_day": "el {day}",
    # Past precip
    "past_precip": "{amt} de {ptype} en las últimas 24\u00a0h",
    "snow": "nieve",
    "rain": "lluvia",
    "mixed_precip": "precipitación mixta",
    # Daily precip types
    "Snow": "Nieve",
    "Rain": "Lluvia",
    "Mix": "Mixta",
    # An alert with no name of its own (una alerta)
    "alert_unnamed": "Desconocida",
    # Alert modal hints
    "q_to_close": "q para cerrar",
    "o_to_open": "o para abrir en el navegador",
    "scroll": "desplazar",
    "space_to_now": "espacio para volver al presente",
    # Historical comparison
    "hist_near_avg": "cerca del promedio",
    "hist_above_avg": "{diff} por encima del promedio",
    "hist_below_avg": "{diff} por debajo del promedio",
    "avg": "promedio",
    "of_water": "{amt} de agua",
    "degrees": "{n}°",
    "warmer_by": "{diff} más alta que la de {ref_day}",
    "cooler_by": "{diff} más baja que la de {ref_day}",
    "starting_chance": "posibilidad de {desc} {time}",
    "starting_chance_becoming": "posibilidad de {desc} {time} y de {peak} {peak_time}",
    "starting_sure": "{desc} {time}",
    "starting_sure_becoming": "{desc} {time} y {peak} {peak_time}",
    "continuing_night": "{desc} durante toda la noche",
    "continuing_night_becoming": "{desc} y, {peak_time}, {peak} durante el resto de la noche",
    "more_later": "{desc} de nuevo {time}",
    # A snowfall as a sentence gives it, {amount} below
    "snow_about": "unos {amt}",
    "snow_about_inch": "alrededor de una pulgada",
    "snow_under_inch": "menos de una pulgada",
    "snow_by": "{amount} de nieve acumulada hasta {time}",
    # Before the snow turns to rain, after the sentence that says when
    "snow_first": "primero, {amount} de nieve",
    # The total on the sentence about the snow itself
    "snow_more_ending": "{sentence}, tras {amount} más",
    "snow_more_by": "{sentence}, {amount} más hasta {time}",
    "snow_in_all": "{sentence}, {amount} en total",
    # The end after a start a span could not hold.  The gerund agrees
    # with nothing, whatever the rain has turned into by then
    "starting_ending": "{sentence}, cesando {time}",
    "fog_ending": "la niebla se disipará {time}",
    "fog_continuing": "niebla persistente durante todo el día",
    "fog_continuing_night": "niebla persistente durante toda la noche",
    "fog_starting": "niebla {time}",
    "fog_starting_ending": "niebla {time}, que se disipará {end}",
    "then_early_morning": "a primera hora de la mañana",
    "then_morning": "por la mañana",
    "then_later_morning": "a media mañana",
    "then_afternoon": "por la tarde",
    "then_later_afternoon": "a media tarde",
    "then_evening": "por la noche",
    "then_later_evening": "ya entrada la noche",
    "this_morning": "esta mañana",
    "this_afternoon": "esta tarde",
    "this_evening": "al final de la tarde",
    "tonight": "esta noche",
    "sky_clearing": "despejará {time}",
    "sky_clouding": "se nublará {time}",
    "on_full_day": "el {day}",
    "rain_next_chance": "posibilidad de {desc} {time}",
    "rain_next_likely": "probable {desc} {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "el {first} y el {second}",
    "from_day_to_day": "del {first} al {last}",
    "rain_run_heaviest": "{sentence}, sobre todo {day}",
    "tomorrow_and_day": "mañana y el {second}",
    "from_tomorrow_to_day": "desde mañana hasta el {last}",
    "on_tomorrow": "mañana",
    "rain_run_with": "{sentence}, con {with} {day}",
    "rain_run_then": "{sentence}, y después {with} {day}",
    "rain_run_heaviest_with": "{sentence}, sobre todo {day}, con {with}",
    "gusts_to": "ráfagas de hasta {speed} {time}",
    "with_gusts": "{sentence}, con ráfagas de hasta {speed}",
    # After a freeze, whose sentence may have said 'with' already
    "with_gusts_freeze": "{sentence} y ráfagas de hasta {speed}",
    "freeze_tonight": "heladas {time}, con una mínima de {temp}",
    "freeze_light": "heladas débiles {time}",
    "feels_ahead_hot": "la sensación térmica subirá hasta {temp} {time}",
    "feels_ahead_hot_humid": "la humedad hará subir la sensación térmica hasta {temp} {time}",
    "feels_ahead_hot_sun": "el sol hará subir la sensación térmica hasta {temp} {time}",
    "feels_ahead_cold": "la sensación térmica bajará hasta {temp} {time}",
    "feels_ahead_cold_wind": "el viento hará bajar la sensación térmica hasta {temp} {time}",
    "starting_pl": "probables {desc} {time}",
    "starting_becoming_pl": "probables {desc} {time} y {peak} {peak_time}",
    "rain_next_likely_pl": "probables {desc} {time}",
    "will_be_then": "La máxima será {comparison}",
    "high_up_to": "la temperatura subirá hasta {temp} {time}",
    "high_only_up_to": "la temperatura no pasará de {temp} {time}",
    "highs_warmer": "subirán las temperaturas {day}",
    "highs_cooler": "bajarán las temperaturas {day}",
    "highs_much_warmer": "subirán mucho las temperaturas {day}",
    "highs_much_cooler": "bajarán mucho las temperaturas {day}",
    "highs_then_cooler": "{change}, y después volverán a bajar {then}",
    "highs_then_warmer": "{change}, y después volverán a subir {then}",
    "heaviest_around_one": "máximo hacia la {time}",
    "forecast_stale_at_one": "Este pronóstico es del {day}; no se pudo obtener uno más reciente a la {time}.",
    "ending_pl": "{desc} que cesarán {time}",
    "ending_becoming_pl": "{desc} que darán paso a {peak} {peak_time} y cesarán {time}",
    "ending_heavier": "{desc} que se intensificará {peak_time} y cesará {time}",
    "ending_heavier_pl": "{desc} que se intensificarán {peak_time} y cesarán {time}",
    "starting_heavier": "probable {desc} {time}, que se intensificará {peak_time}",
    "starting_heavier_pl": "probables {desc} {time}, que se intensificarán {peak_time}",
    "starting_chance_heavier": "posibilidad de {desc} {time}, que podría intensificarse {peak_time}",
    "starting_chance_heavier_pl": "posibilidad de {desc} {time}, que podrían intensificarse {peak_time}",
    "starting_sure_heavier": "{desc} {time}, que se intensificará {peak_time}",
    "starting_sure_heavier_pl": "{desc} {time}, que se intensificarán {peak_time}",
    "this_evening_by": "el final de la tarde",
    "around_one": "hacia la {time}",
    "around_tomorrow_one": "mañana hacia la {time}",
    "hour_from_one": "de la {time}",
    "hour_to_one": "a la {time}",
}


CONDITIONS = {
    0: "Despejado", 1: "Mayormente despejado", 2: "Parcialmente nublado", 3: "Nublado",
    45: "Niebla", 48: "Niebla helada",
    51: "Llovizna ligera", 53: "Llovizna", 55: "Llovizna intensa",
    56: "Llovizna helada", 57: "Llovizna helada",
    61: "Lluvia ligera", 63: "Lluvia", 65: "Lluvia intensa",
    66: "Lluvia helada", 67: "Lluvia helada",
    71: "Nieve ligera", 73: "Nieve", 75: "Nieve intensa", 77: "Granos de nieve",
    80: "Chubascos ligeros", 81: "Chubascos", 82: "Chubascos intensos",
    85: "Chubascos de nieve", 86: "Chubascos de nieve intensos",
    95: "Tormenta", 96: "Tormenta", 99: "Tormenta",
    "mostly_cloudy": "Mayormente nublado",
}


PRECIP = {
    51: "llovizna ligera", 53: "llovizna", 55: "llovizna intensa",
    56: "llovizna helada", 57: "llovizna helada",
    61: "lluvia ligera", 63: "lluvia", 65: "lluvia intensa",
    66: "lluvia helada", 67: "lluvia helada",
    71: "nieve ligera", 73: "nieve", 75: "nieve intensa", 77: "granos de nieve",
    80: "chubascos ligeros", 81: "chubascos", 82: "chubascos intensos",
    85: "chubascos de nieve", 86: "chubascos de nieve intensos",
    95: "tormentas", 96: "tormentas", 99: "tormentas",
}


PRECIP_CLASSES = {"_pl": {77, 80, 81, 82, 85, 86, 95, 96, 99}}


LOCATIONS = {
    "locations": "Ubicaciones",
    "add": "Agregar ubicación",
    "clear": "Borrar ubicaciones recientes",
    "loading": "Cargando {name}…",
    "failed": "No se pudo cargar el tiempo de {name}. Inténtalo de nuevo.",
    "save": "Usar {name} por defecto",
    "saved": "{name} es la ubicación predeterminada de todas las vistas.",
    "save_failed": "No se pudo guardar la ubicación predeterminada. Inténtalo de nuevo.",
    "place_failed": "No se pudo cargar {name}. Inténtalo de nuevo.",
}


RADAR = {
    "loading": "cargando…",
    "hint": "espacio reproducir/pausar · desplazar/←→ paso · +/- zoom · arrastrar para mover / wasd · 1 temp · 2 viento · c tema · v satélite · q salir",
    "theme": "tema",
    "now": "ahora",
    "near": "a {dist} {unit} al {dir} de {name}",
    "compass": "N NE E SE S SO O NO",
    "forecast": "pronóstico",
    "echo_pct": "{pct}% eco",
    "cloud_pct": "{pct}% nubes",
    "water": "agua",
    "radar_unavailable": "radar no disponible ({err})",
    "credit_model": "Modelo de precipitación de {source} (sin radar aquí)",
    "no_frames": "no hay imágenes de radar",
}


MAPS = {
    "hint": "wasd · v vista · / buscar · ? ayuda",
    "hint_route": "r ruta · n borrar",
    "credit_terrain": "Relieve: {source}",
    "credit_lights": "Luces: {source}",
    "credit_clouds": "Nubes: {source}",
    "credit_lake_depths": "Batimetría: {source}",
    "credit_directions": "Rutas {source}",
    "unavailable": "terreno no disponible ({err})",
    "streets_unavailable": "mosaicos no disponibles ({err})",
    "offline": "sin mosaicos",
    "mode_terrain": "relieve",
    "mode_street": "calles",
    # The colon lets a bare sea or place name stand without an article
    "sun_over": "sol en el cenit: {place}",
    "search_prompt": "buscar lugares",
    "search_dest_prompt": "buscar destino",
    "search_origin_prompt": "buscar origen",
    "search_hint": "↑↓ elegir · enter ir · esc cerrar",
    "search_none": "sin resultados",
    "search_error": "búsqueda no disponible",
    "dir_wait": "calculando…",
    "dir_none": "sin ruta",
    "dir_unavailable": "rutas no disponibles",
    "profile_car": "en carro",
    "profile_bike": "en bici",
    "profile_foot": "a pie",
    "dir_from": "desde",
    "dir_to": "hasta",
    "dir_mode": "modo",
    "steps_hint": "↑↓ paso · esc cerrar",
    "help_zoom_pointer": "zoom en el puntero",
    "help_reset": "volver al inicio",
    "help_view": "calles · relieve",
    "help_labels": "etiquetas & líneas",
    "help_sky": "día · nubes",
    "sky_daylight": "día",
    "sky_clouds": "nubes",
    "help_spin": "girar el globo",
    "help_directions": "ruta",
    "help_origin": "elegir origen",
    "help_profile": "modo de viaje",
    "poi_airport": "aeropuerto",
    "poi_peak": "cumbre",
    "poi_station": "estación",
    "poi_hospital": "hospital",
    "poi_civic": "público · escuela",
    "poi_lodging": "alojamiento",
    "poi_notable": "museo · sitio",
    "poi_worship": "lugar de culto",
    "poi_ferry": "ferry · puerto",
    "poi_other": "lugar",
    "poi_capital": "capital",
    "hov_motorway": "autopista",
    "hov_ramp": "enlace",
    "hov_trunk": "vía rápida",
    "hov_primary": "carretera principal",
    "hov_secondary": "carretera secundaria",
    "hov_minor": "calle",
    "hov_service": "vía de servicio",
    "hov_path": "sendero",
    "hov_rail": "ferrocarril",
    "hov_transit": "línea de transporte",
    "hov_ferry": "ferry",
    "hov_river": "río",
    "hov_stream": "arroyo",
    "hov_runway": "pista",
    "hov_taxiway": "calle de rodaje",
    "hov_border": "frontera",
    "hov_coast": "costa",
    "hov_water": "agua",
    "hov_park": "parque",
    "hov_building": "edificio",
    "hov_urban": "zona urbana",
}


TIDES = {
    "space_to_now": "espacio para volver al presente",
    "waves": "Olas",
    "swell": "Oleaje",
    "water": "Agua",
    "tide_model": "Modelo de mareas de Open-Meteo",
    "model_point": "Modelo de mareas",
    "station_id": "Estación {id}",
    "loading": "Cargando",
    "no_tides": "No hay predicciones de marea para {name}.",
    "load_failed": "No se pudieron cargar las mareas de {name}. Inténtalo de nuevo.",
    "high": "Pleamar",
    "low": "Bajamar",
    "no_data": "Sin datos de marea",
    "flood_stage": "nivel de inundación",
    "highest_on": "máxima {h} el {date}",
    "predicted": "predicción",
    "measured": "medición",
    "modeled": "modelo",
    "makeup_headline": "Lo que mueve la marea aquí",
    "makeup_twice": "Dos veces al día",
    "makeup_once": "Una vez al día",
    "makeup_moon": "Luna",
    "makeup_sun": "Sol",
    "makeup_distance": "Distancia de la Luna",
    "makeup_moon_tilt": "Declinación de la Luna",
    "makeup_sun_tilt": "Declinación del Sol",
    "makeup_key_size": "Cada altura es la mitad del desnivel de bajamar a pleamar debido a esa causa.",
    "makeup_key_gain": "× la compara con la de la misma causa en un océano idealizado.",
    "makeup_key_sea": "La forma y la profundidad del mar cambian la altura alcanzada aquí.",
    "makeup_key_phases": "luna nueva, llena",
    "makeup_mark_near": "p",
    "makeup_key_near": "Luna más próxima",
    "makeup_key_far": "lo más al norte, al sur",
    "makeup_key_equator": "sobre el ecuador",
}


SUNSHINE = {
    "today": "hoy",
    "in_day": "en {n} día",
    "in_days": "en {n} días",
    "day_ago": "hace {n} día",
    "days_ago": "hace {n} días",
    "sky_night": "noche",
    "sky_astronomical": "crepúsculo astronómico",
    "sky_nautical": "crepúsculo náutico",
    "sky_civil": "crepúsculo civil",
    "sky_astronomical_dawn": "crepúsculo astronómico matutino",
    "sky_nautical_dawn": "crepúsculo náutico matutino",
    "sky_civil_dawn": "crepúsculo civil matutino",
    "sky_day": "día",
    "midnight_sun": "sol de medianoche",
    "polar_night": "noche polar",
    "solar_noon": "mediodía solar",
    "sunrise": "amanecer",
    "sunset": "atardecer",
}


HOURS = {"night": "noche", "in_time": "en {dur}", "koku": "1 koku", "fast": "ayuno",
         "midnight": "medianoche", "iftar": "iftar",
         "candles": "velas", "candle_lighting": "encendido de velas"}


# The time of day before the count, as in the Japanese, so that "mañana
# cinco" is not read as the clock's "cinco de la mañana"
EDO_HOURS = {
    "ake_mutsu": "alba seis",
    "ake_mutsu_full": "alba seis, la hora del conejo",
    "asa_itsutsu": "mañana cinco",
    "asa_itsutsu_full": "mañana cinco, la hora del dragón",
    "asa_yotsu": "mañana cuatro",
    "asa_yotsu_full": "mañana cuatro, la hora de la serpiente",
    "hiru_kokonotsu": "mediodía nueve",
    "hiru_kokonotsu_full": "mediodía nueve, la hora del caballo",
    "hiru_yatsu": "día ocho",
    "hiru_yatsu_full": "día ocho, la hora de la cabra",
    "yuu_nanatsu": "tarde siete",
    "yuu_nanatsu_full": "tarde siete, la hora del mono",
    "kure_mutsu": "anochecer seis",
    "kure_mutsu_full": "anochecer seis, la hora del gallo",
    "yoru_itsutsu": "noche cinco",
    "yoru_itsutsu_full": "noche cinco, la hora del perro",
    "yoru_yotsu": "noche cuatro",
    "yoru_yotsu_full": "noche cuatro, la hora del cerdo",
    "yoru_kokonotsu": "medianoche nueve",
    "yoru_kokonotsu_full": "medianoche nueve, la hora de la rata",
    "yoru_yatsu": "noche ocho",
    "yoru_yatsu_full": "noche ocho, la hora del buey",
    "akatsuki_nanatsu": "madrugada siete",
    "akatsuki_nanatsu_full": "madrugada siete, la hora del tigre",
}


MOON = {
    "illuminated": "{pct} % iluminada",
    "age": "día {age} de {total}",
    "lunar_age": "edad lunar {age} d",
    "up_now": "Visible ahora",
    "above_horizon": "{alt}° sobre el horizonte",
    "below_horizon": "Bajo el horizonte",
    "moonrise": "Salida de la luna",
    "moonset": "Puesta de la luna",
    "in_days": "en {days} d",
    "begins_at_sunset": "comienza al atardecer",
    "in_time": "en {dur}",
    "year_day": "Día {n} de {total}",
    "week_of_summer": "semana {n} del verano",
    "week_of_winter": "semana {n} del invierno",
    "light_of_moon": "luna creciente",
    "dark_of_moon": "luna menguante",
    "good_for": "Bueno para {things}",
    "hold_off": "Evitar {things}",
    "light_good": "sembrar cultivos aéreos, injertar, trasplantar",
    "light_hold": "cultivos de raíz",
    "dark_good": "cultivos de raíz, podar, desherbar",
    "dark_hold": "sembrar cultivos aéreos",
    "solunar_major": "Solunar mayor",
    "solunar_minor": "menor",
    "spring_equinox": "Equinoccio de primavera",
    "summer_solstice": "Solsticio de verano",
    "autumn_equinox": "Equinoccio de otoño",
    "winter_solstice": "Solsticio de invierno",
    "lunar_date": "mes {month}, día {day}",
    "lunar_date_leap": "mes {month} intercalar, día {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "mes {month}",
    "thai_waxing": "{month} · día {day} creciente",
    "thai_waning": "{month} · día {day} menguante",
    # ZODIAC carries the "de la" / "del": "Año del caballo"
    "animal_year": "Año {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra hoy",
    "hijri_date": "{day} de {month} de {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nouruz {year}",
    "hebrew_date": "{day} de {month} de {year}",
    "rosh_chodesh": "Rosh Jodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "chino",
    "japanese": "japonés",
    "korean": "coreano",
    "vietnamese": "vietnamita",
    "thai": "tailandés",
    "hawaiian": "hawaiano",
    "samoan": "samoano",
    "chamorro": "chamorro",
    "refaluwasch": "refaluwasch",
    "islamic": "islámico",
    "hebrew": "hebreo",
    "icelandic": "islandés",
    "almanac": "Old Farmer's Almanac",
    "none": "ninguno",
}


# es.wikipedia's "Términos solares", in sentence case
SOLAR_TERMS = {
    "spring_equinox": "Equinoccio de primavera",
    "clear_and_bright": "Claridad pura",
    "grain_rain": "Lluvia de grano",
    "start_of_summer": "Inicio del verano",
    "grain_buds": "Pequeña maduración",
    "grain_in_ear": "Granos en espigas",
    "summer_solstice": "Solsticio de verano",
    "minor_heat": "Calor ligero",
    "major_heat": "Gran calor",
    "start_of_autumn": "Inicio del otoño",
    "end_of_heat": "Límite del calor",
    "white_dew": "Rocío blanco",
    "autumn_equinox": "Equinoccio de otoño",
    "cold_dew": "Rocío frío",
    "frosts_descent": "Caída de la escarcha",
    "start_of_winter": "Inicio del invierno",
    "minor_snow": "Nevada ligera",
    "major_snow": "Gran nevada",
    "winter_solstice": "Solsticio de invierno",
    "minor_cold": "Frío ligero",
    "major_cold": "Gran frío",
    "start_of_spring": "Inicio de la primavera",
    "rain_water": "Agua de lluvia",
    "awakening_of_insects": "Despertar de los insectos",
}


# es.wikipedia's titles where it has them; the Japanese, Korean and
# Vietnamese festivals keep their own names, as in English, and the
# Kitchen Gods' day, which has no Spanish name, its Vietnamese one
LUNAR_FESTIVALS = {
    "chinese_new_year": "Año Nuevo chino",
    "lantern_festival": "Fiesta de los Faroles",
    "dragon_boat": "Fiesta del Barco del Dragón",
    "qixi": "Qixi",
    "mid_autumn": "Fiesta del Medio Otoño",
    "double_ninth": "Festival del Doble Nueve",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Festival de reyes Hùng",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Fiesta del Medio Otoño",
    "kitchen_gods": "Ông Táo",
}


# The Thai names, as in English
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
    "source": "Fuente: {site}",
}


# In the form animal_year's slot takes: "Año de la rata"
ZODIAC = {
    "rat": "de la rata",
    "ox": "del buey",
    "tiger": "del tigre",
    "rabbit": "del conejo",
    "dragon": "del dragón",
    "snake": "de la serpiente",
    "horse": "del caballo",
    "goat": "de la cabra",
    "monkey": "del mono",
    "rooster": "del gallo",
    "dog": "del perro",
    "pig": "del cerdo",
}


# As es.wikipedia's "Calendario musulmán" lists them
HIJRI_MONTHS = {
    "muharram": "Muharram",
    "safar": "Safar",
    "rabi_al_awwal": "Rabiʻ al-Awwal",
    "rabi_al_thani": "Rabiʻ al-Thani",
    "jumada_al_ula": "Yumada al-Awwal",
    "jumada_al_thani": "Yumada al-Thani",
    "rajab": "Rayab",
    "shaban": "Shaʻban",
    "ramadan": "Ramadán",
    "shawwal": "Shawwal",
    "dhu_al_qadah": "Dhu ul-Qádah",
    "dhu_al_hijjah": "Dhu ul-Híyyah",
}


# es.wikipedia's titles; "Día de Arafat" as the Spanish press writes it
HIJRI_OBSERVANCES = {
    "new_year": "Año Nuevo musulmán",
    "ashura": "Ashura",
    "mawlid": "Mawlid",
    "ramadan": "Inicio del Ramadán",
    "qadr": "Noche del Destino",
    "eid_fitr": "Aíd al-Fitr",
    "arafah": "Día de Arafat",
    "eid_adha": "Aíd al-Adha",
}


SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nouruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Noche de Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Surí",
}


SKY = {
    "sun": "Sol", "moon": "Luna",
    "mercury": "Mercurio", "venus": "Venus", "mars": "Marte",
    "jupiter": "Júpiter", "saturn": "Saturno", "uranus": "Urano",
    "neptune": "Neptuno",
    "facing": "hacia el {dir}",
    "field_of_view": "{deg}° de campo",
    "overhead": "en el cenit",
    "planets_none": "ningún planeta visible",
    "star": "estrella",
    "magnitude": "mag {mag}",
    "search_prompt": "nombre o identificador de catálogo",
    "search_none": "nada con ese nombre",
    "rises_at": "{name} sale a las {time} por el {dir}",
    "never_rises": "{name} nunca sale desde aquí",
    "search_jump": "enter de nuevo para ir a ese momento",
    "tradition": "tradición",
}


SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "bielorruso",
    "blackfoot": "pies negros",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "chino",
    "chinese-modern": "chino contemporáneo",
    "hawaiian": "hawaiano",
    "indian": "védico",
    "japanese": "mansiones lunares japonesas",
    "mandar": "Mandar",
    "maori": "maorí",
    "mongolian": "mongol",
    "norse": "nórdico",
    "romanian": "rumano",
    "ruelle": "Ruelle",
    "sami": "sami",
    "siberian": "siberiano",
    "tongan": "tongano",
    "tukano": "Tucano",
    "snt": "occidental (Sky & Telescope)",
    "rey": "occidental (H.A.Rey)",
}


# As es.wikipedia's "Calendario hebreo" spells them
HEBREW_MONTHS = {
    "nisan": "Nisán",
    "iyar": "Iyar",
    "sivan": "Siván",
    "tammuz": "Tamuz",
    "av": "Av",
    "elul": "Elul",
    "tishrei": "Tishréi",
    "cheshvan": "Jeshván",
    "kislev": "Kislev",
    "tevet": "Tevet",
    "shevat": "Shevat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# es.wikipedia's titles
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh Hashaná",
    "yom_kippur": "Yom Kipur",
    "sukkot": "Sucot",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simjat Torá",
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simjat Torá",
    "hanukkah": "Janucá",
    "tu_bishvat": "Tu Bishvat",
    "purim": "Purim",
    "pesach": "Pésaj",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha b'Av",
}


CLI = {
    "or_two": "{first} o {last}",
    "or_more": "{rest} o {last}",

    # The usage screen
    "usage_description": ("linecast {version} — el tiempo, la luz del sol, la Luna, el cielo, "
                          "las mareas, el radar y los mapas en el terminal"),
    "section_commands": "comandos",
    "section_settings": "configuración (sin valor, muestra la actual; con un valor, la guarda)",
    "section_housekeeping": "mantenimiento",
    "usage_epilog": ("Para una sola ejecución, una opción sustituye a la configuración: "
                     "--location \"Ciudad de México\" o 41.88,-87.63, --lang fr, --imperial, "
                     "--24h. Ejecute cualquier comando con --help para ver sus opciones."),
    "moon_tonight": "{icon} {name}, {percent} iluminada",
    "blurb_weather": "Condiciones actuales, curva de temperatura del día, pronóstico y alertas",
    "blurb_sunshine": "El arco del sol en el cielo, del alba al anochecer, o el año entero",
    "blurb_moon": "La Luna como se ve esta noche, su salida y puesta, y un calendario del mes",
    "blurb_sky": "Las estrellas, los planetas y la Vía Láctea sobre usted, tal como los vería",
    "blurb_tides": "Mareas de la estación más cercana, o de un modelo global donde no la hay",
    "blurb_radar": "Radar sobre un mapa, la última hora y la próxima",
    "blurb_maps": "Mapas de calles, relieve sombreado y rutas",
    "blurb_link": "Crea comandos cortos weather, moon, … junto a linecast",
    "blurb_doctor": "Dónde están los archivos, qué admite el terminal, qué proveedores responden",
    "blurb_completion": "Script de autocompletado para bash, zsh, fish o nushell",
    "blurb_location": "Un lugar fijo, en vez del que sugiere su dirección IP",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: la unidad de velocidad del viento, sean cuales sean las demás unidades",
    "blurb_clock": "12 horas o 24 horas",
    "blurb_week": "{choices}: el día en que empieza la semana en la vista mensual de la Luna",
    "blurb_dewpoint": ("{choices}: el punto de rocío en una línea tenue detrás de la curva "
                       "horaria de temperatura"),
    "blurb_dates": "{choices}, para escribir las fechas (solar-hijri es el predeterminado en persa)",
    "blurb_digits": ("latin (0-9) o native, para escribir los números (native, ۰-۹, es el "
                     "predeterminado en persa)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: el calendario tradicional que sigue la Luna",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong y diecisiete más, o none: la "
                      "tradición cuyas constelaciones dibuja el cielo"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili o none: las "
                    "horas con que sunshine cuenta el día"),

    # argparse's own words
    "argparse_usage": "uso: ",
    "argparse_options": "opciones",
    "argparse_positionals": "argumentos posicionales",
    "argparse_error": "{prog}: error: {message}",

    "help_flag": "muestra este mensaje de ayuda y sale",
    "version_flag": "muestra el número de versión del programa y sale",
    "debug_flag": "muestra información de diagnóstico en stderr",

    "view_epilog": "En una vista interactiva, presione ? para ver los controles; Esc cierra la ayuda.",
    "group_units_clock_language": "unidades, reloj e idioma",
    "group_units_language": "unidades e idioma",
    "group_clock_language": "reloj e idioma",
    "group_language": "idioma",
    "group_icons_colors": "iconos y colores",
    "group_output": "salida",
    "group_other": "otras",

    # The flags most views share
    "location_help": "ubicación como 'lat,lng' o nombre de lugar",
    "celsius_help": "temperaturas en grados Celsius, sean cuales sean las demás unidades",
    "fahrenheit_help": "temperaturas en grados Fahrenheit, sean cuales sean las demás unidades",
    "kn_knots": "kn (nudos)",
    "wind_units_help": ("{choices}\nVelocidad del viento en esta unidad, sean cuales sean las "
                        "demás unidades. Por defecto: mph con unidades imperiales; con las "
                        "métricas, m/s en los idiomas cuyos pronósticos la usan, y si no km/h; "
                        "'linecast wind' guarda una"),
    "clock_24_help": "reloj de 24 horas",
    "clock_12_help": "reloj de 12 horas",
    "lang_help": ("{codes}; o una variante regional: {variants}\nEl idioma en que habla "
                  "linecast. Por defecto: el del terminal; 'linecast language' guarda uno"),
    "icons_help": ("glifos Nerd Font, emoji estándar o Unicode simple. Por defecto: lo que pueda "
                   "mostrar el terminal; 'linecast icons' guarda uno"),
    "classic_colors_help": "una paleta fija, en lugar de una adaptada a los colores del terminal",
    "print_help": "imprime una vez, en lugar de abrir la vista interactiva",
    "width_help": ("ancho de la salida en celdas o en porcentaje del terminal, p. ej. 80 o 50% "
                   "(implica --print)"),
    "height_help": ("alto de la salida en celdas o en porcentaje del terminal, p. ej. 24 o 50% "
                    "(implica --print)"),
    "oneline_help": "una sola línea, para una barra de estado o el prompt",
    "prose_help": "imprime el pronóstico en prosa; con --oneline, va después de esa línea",
    "json_help": "salida JSON legible por máquina (implica --print)",
    "search_help": "busca una ubicación y sale",

    # Errors in the flags
    "zoom_invalid": "se esperaban grados mayores que 0; se recibió {value}",
    "dimension_invalid": "se esperaba un número positivo de celdas o un porcentaje (0 < % <= 100)",
    "wind_units_invalid": "se esperaba {choices}; se recibió {value}",
    "flags_together": "{first} no se puede combinar con {second}",
    "size_flags_together": "--width y --height dan tamaño a una vista; no se pueden usar con {flags}",
    "view_flag_refused_today": ("{flag} no tiene salida {mode} ({flag} es una vista; {mode} "
                                "describe el día de hoy)"),
    "view_flag_refused_now": ("{flag} no tiene salida {mode} ({flag} es una vista; {mode} "
                              "describe el momento actual)"),

    # weather --help
    "weather_metric_help": "unidades métricas: grados Celsius, km/h (m/s en los idiomas que lo usan), mm",
    "weather_imperial_help": "unidades imperiales: grados Fahrenheit, mph, pulgadas",
    "weather_temp_range_help": ("la escala del gráfico de temperatura: un año típico aquí "
                                "(climate), solo este pronóstico (forecast) o de -40 a 50 °C "
                                "(world). Por defecto: auto, que es climate cuando la ventana es "
                                "lo bastante alta"),
    "weather_no_shading_help": "sin el sombreado de día y noche detrás del gráfico horario",
    "weather_dewpoint_help": ("el punto de rocío en una línea tenue detrás de la curva horaria de "
                              "temperatura"),
    "weather_year_help": ("abre en la vista anual: máximas, mínimas y precipitación frente a los "
                          "últimos diez años (v alterna pronóstico / mes / año)"),
    "weather_month_help": ("abre en las temperaturas horarias de este mes (las flechas cambian de "
                           "mes; m alterna temperatura / desviación)"),
    "weather_month_departure_help": ("abre en las desviaciones de este mes respecto a la media "
                                     "horaria de diez años"),

    # tides --help
    "tides_metric_help": "alturas en metros",
    "tides_imperial_help": "alturas en pies",
    "tides_location_help": ("busca la estación más cercana a 'lat,lng' o a un lugar, en vez de a "
                            "su ubicación"),
    "tides_station_help": "identificador o nombre de la estación (cualquier proveedor)",
    "tides_search_help": "busca una estación y sale; sin texto que buscar, equivale a --nearby",
    "tides_nearby_help": "lista las estaciones de mareas más cercanas y sale",
    "tides_month_help": ("abre en la vista mensual: una fila con las mareas de cada día (v recorre "
                         "las vistas)"),
    "tides_year_help": ("abre en la vista anual: rangos diarios previstos y extremos medidos, donde "
                        "los haya; requiere una fuente con predicciones para todo el año"),
    "tides_makeup_help": ("abre en lo que mueve la marea: sus causas a lo largo del mes, del año y "
                          "del largo ciclo de la Luna; requiere una fuente con predicciones para "
                          "todo el año"),

    # sunshine --help
    "sunshine_no_text_help": ("oculta el texto de apoyo y conserva la ubicación y el reloj (t lo "
                              "alterna)"),
    "sunshine_year_help": ("abre en la vista anual: cada día del año como una columna de cielo "
                           "diurno y nocturno (v alterna entre las vistas)"),
    "sunshine_dst_help": ("en la vista anual, muestra los cambios de hora como escalones, cada día "
                          "con su propia diferencia con UTC (por defecto: la de hoy todo el año)"),
    "sunshine_hours_help": ("{choices}\nDivide el día según las horas de una tradición. Los "
                            "horarios de oración según una convención o escuela concreta, como "
                            "islamic-mwl, se listan en 'linecast hours --help'. Por defecto: las "
                            "propias de su idioma, si las hay; 'linecast hours' guarda una"),

    # moon --help
    "moon_no_text_help": "oculta el texto de la vista del disco (t lo alterna; el calendario no cambia)",
    "moon_month_help": ("abre en la vista mensual: un calendario de las fases del mes (v alterna "
                        "entre las vistas)"),
    "moon_calendar_help": ("{choices}\nIncluye un calendario tradicional y sus fiestas, o el Old "
                           "Farmer's Almanac. Por defecto: el calendario propio de su idioma, si "
                           "lo tiene; 'linecast calendar' guarda uno"),
    "moon_week_start_help": ("el día en que empieza la semana en la vista mensual. Por defecto: "
                             "el que usan los calendarios de su país; 'linecast week' guarda uno"),

    # sky --help
    "sky_facing_help": ("hacia dónde mirar: un punto cardinal (N, NE, E, …) o un rumbo en grados "
                        "(por defecto: la Luna si está sobre el horizonte; si no, un planeta "
                        "brillante; si no, el sur)"),
    "sky_at_help": ("abre en un objeto del cielo por su nombre o identificador de catálogo (Vega, "
                    "Júpiter, Orión, M31), con el zoom ajustado para encuadrarlo"),
    "sky_fov_help": ("cuántos grados de cielo abarca la pantalla, de 6 a 236 (por defecto 110; + "
                     "y - cambian el zoom en la vista)"),
    "sky_culture_help": ("{choices}\nDibuja las constelaciones y los nombres de estrellas de otra "
                         "tradición en lugar de los de la UAI; c las recorre en la vista. Por "
                         "defecto: el cielo propio de su idioma, si lo tiene; 'linecast culture' "
                         "guarda una"),

    # radar --help
    "radar_metric_help": ("unidades métricas: grados Celsius, km/h (m/s en los idiomas que lo "
                          "usan), kilómetros"),
    "radar_imperial_help": "unidades imperiales: grados Fahrenheit, mph, millas",
    "radar_zoom_help": "grados de latitud que se muestran de arriba abajo (por defecto 6)",
    "radar_theme_help": ("{choices}\nLa escala de colores con que se dibujan la lluvia y la nieve; "
                         "t elige una en la vista. Por defecto: terminal, una escala hecha con la "
                         "paleta de su terminal"),
    "radar_layer_help": ("{choices}\nLo que muestra el mapa: la lluvia y la nieve del radar, o el "
                         "mosaico horario de nubes por satélite; S alterna entre ellos en la "
                         "vista. Por defecto: radar"),
    "radar_layers_help": ("{choices}\nCapas superpuestas: la temperatura como un tinte y el viento "
                          "como flechas; 1 y 2 las alternan en la vista. Por defecto: ninguna"),
    "radar_source_help": ("librewxr, rainviewer o iem (NEXRAD, solo EE. UU.): una sola fuente para "
                          "las imágenes, en lugar de la elegida para el lugar, para comparar lo "
                          "que muestra cada una"),

    # maps --help
    "maps_metric_help": "unidades métricas: kilómetros y metros",
    "maps_imperial_help": "unidades imperiales: millas y pies",
    "maps_no_text_help": "oculta el encabezado y el pie (t lo alterna; f controla las etiquetas)",
    "maps_zoom_help": ("grados de latitud que se muestran de arriba abajo (por defecto 0.05 en la "
                       "vista de calles, 4 en la de relieve)"),
    "maps_view_help": ("street (un mapa de calles), terrain (el relieve del terreno) o now: el "
                       "globo en relieve con la luz del día y las nubes, girando despacio y sin "
                       "texto ni etiquetas (t, f, espacio los alternan). Por defecto: street"),
    "maps_to_help": "ruta hasta un lugar o 'lat,lng' desde el origen",
    "maps_from_help": "ruta desde un lugar o 'lat,lng' (por defecto: su ubicación)",
    "maps_profile_help": "{choices}: cómo recorrer la ruta (por defecto car)",

    # linecast completion --help
    "completion_description": ("Imprime un script de autocompletado para el shell, que cubre cada "
                               "comando, cada opción y los nombres cortos"),
    "completion_epilog": ("Bash y zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: guarde el script en "
                          "~/.config/nushell/completions y cárguelo con `use` desde config.nu; "
                          "cubre los nombres cortos que `linecast link` haya creado hasta "
                          "entonces."),
    "completion_shell_help": "bash, zsh, fish o nu (nushell)",
    "completion_unknown_shell": "linecast completion: shell desconocido '{shell}'",
    "completion_shells": "Se esperaba uno de: {shells}",

    # linecast link
    "link_description": "Crea (o elimina) los comandos cortos como enlaces a linecast",
    "link_dir_help": "dónde poner los enlaces (por defecto: junto a linecast)",
    "link_remove_help": "elimina los enlaces que creó este comando",
    "link_in": "en {directory}:",
    "link_linked": "{name}: enlazado a linecast",
    "link_copied": "{name}: copia de linecast",
    "link_kept": "ya enlazados: {names}",
    "link_refused": ("{name}: hay otra cosa instalada aquí; no se toca (use alias "
                     "{name}='linecast {name}' en su lugar)"),
    "link_not_on_path": "{directory} no está en su PATH.",
    "link_removed": "eliminados: {names}",
    "link_none_removed": "no hay nada que eliminar",
    "link_not_ours": "{name}: no es un enlace a linecast; no se toca",
    "link_no_binary": ("linecast link necesita el ejecutable linecast instalado; ejecútelo como "
                       "`linecast link`, no mediante python -m."),
    "link_not_a_directory": "{directory} no es un directorio.",
    "link_cannot_write": ("No se puede escribir en {directory}: {reason}. --dir pone los enlaces "
                          "en un directorio propio que esté en su PATH, como ~/.local/bin."),

    # Errors a command ends with
    "unknown_command": "linecast: comando desconocido '{command}'",
    "did_you_mean": "¿Quiso decir '{command}'?",
    "run_help": "Ejecute 'linecast --help' para ver el uso.",
    "place_not_found": "No hay ubicaciones que coincidan con \"{query}\".",
    "place_off_planet": ("\"{query}\" no está en el planeta: la latitud va de -90 a 90, y la "
                         "longitud de -180 a 180."),
    "search_failed": "La búsqueda falló: {error}",
    "location_unknown": "No se pudo determinar la ubicación.",
    "weather_unavailable": "No se pudieron obtener los datos meteorológicos.",
    "search_usage_flag": "Uso: {prog} --location LAT,LNG",
    "search_usage_or": "  o: linecast location set LAT,LNG",
    "search_usage": "Uso: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: perfil no válido '{profile}' — elija {choices}",
    "maps_geocoder_unreachable": "maps: no se pudo contactar con un geocodificador para {flag}",
    "radar_unknown_theme": "Tema de radar desconocido \"{theme}\". Temas: {themes}.",
    "radar_unknown_layers": "Capa de radar desconocida en \"{layers}\". Capas: temp, wind.",
    "radar_unknown_layer": "Capa de radar desconocida. Capas: radar, satellite.",
    "radar_unknown_source": "Fuente de radar desconocida. Fuentes: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "no es una dirección: {text}",
    "sky_not_found": "no hay nada en el cielo llamado {name}",
    "sky_not_found_near": "no hay nada en el cielo llamado {name}; ¿quiso decir {near}?",
    "tides_no_station_matching": ("No hay estaciones que coincidan con \"{query}\". Pruebe "
                                  "`linecast tides --nearby` para ver las estaciones más "
                                  "cercanas."),
    "tides_location_unknown": ("No se pudo determinar la ubicación para buscar una estación de "
                               "mareas."),
    "tides_no_station": ("No hay ninguna estación de mareas a menos de 100 millas náuticas, y el "
                         "modelo global de mareas no cubre esta zona (¿tierra adentro?)."),
    "tides_no_station_try": ("Pruebe `linecast tides --nearby` para ver las estaciones más "
                             "cercanas, o `linecast tides --station <id o nombre>`."),
    "tides_tidecheck_hint": ("Para cubrir más estaciones, defina LINECAST_TIDECHECK_KEY (gratis en "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} no está disponible para {station}: esta fuente no tiene "
                               "predicciones para todo el año; pruebe --month"),
    "tides_nearest": "Estaciones de mareas más cercanas:",
    "tides_more_stations": "... y {n} más",
    "tides_station_hint": "Use `linecast tides --station <id o nombre>` para ver una.",
    "tidecheck_used": "TideCheck: {used} de {limit} solicitudes del plan gratuito usadas hoy (UTC)",
    "tidecheck_spent": ("TideCheck: usadas hoy las {limit} solicitudes del plan gratuito (UTC); "
                        "solo resultados en caché hasta que se reinicie"),
    "tidecheck_sent": "TideCheck: {used} solicitudes enviadas hoy (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} solicitud enviada hoy (UTC)",

    # doctor --help
    "doctor_description": ("Muestra dónde guarda linecast sus archivos, qué ve del terminal y qué "
                           "proveedores responden"),
    "doctor_offline_help": "omite las consultas a los proveedores",
    "doctor_json_help": "el mismo informe como un objeto JSON, para informes de errores",

    # The settings commands
    "setting_fixed": "fijo",
    "setting_overridden": "La configuración guardada ({saved}) queda anulada por {source}.",
    "setting_run_to_fix": "Ejecute {commands} para fijarla.",
    "setting_run_to_fix_one": "Ejecute {commands} para fijar una opción.",
    "setting_run_auto_default": "Ejecute '{command}' para volver al valor predeterminado.",
    "setting_run_auto_again": "Ejecute '{command}' para que vuelva a decidirlo el idioma.",
    "setting_run_auto_instead": "Ejecute '{command}' para que lo decida el idioma.",
    "setting_help_show": "muestra la configuración actual de {name} (predeterminado)",
    "setting_help_auto_language": "borra la configuración guardada y sigue el idioma",
    "config_unsaved": "No se pudo guardar la configuración en {path}: {reason}",
    "config_unreadable": "no se pudo leer ({error}); corríjalo o elimínelo e inténtelo de nuevo",
    "config_not_object": "no contiene un objeto JSON; corríjalo o elimínelo e inténtelo de nuevo",

    # linecast location
    "location_description": "Muestra o define una ubicación fija que sustituye a la geolocalización por IP",
    "location_help_set": "guarda una ubicación fija",
    "location_help_place": "nombre de lugar o 'lat,lng'",
    "location_help_auto": "borra la ubicación fija y usa la geolocalización por IP",
    "location_help_search": "lista los lugares que coinciden con una búsqueda",
    "location_help_query": "parte del nombre de un lugar",
    "location_auto_tag": "auto (geolocalización por IP)",
    "location_run_auto": "Ejecute 'linecast location auto' para volver a la geolocalización por IP.",
    "location_set": "Ubicación establecida en {label} ({latlng})",
    "location_auto": "Ubicación establecida en auto (geolocalización por IP)",

    # linecast language
    "language_description": "Muestra o establece el idioma en que habla linecast",
    "language_help_action": ("muestra el idioma actual (predeterminado), guarda un código de "
                             "idioma, o auto para seguir el idioma del terminal"),
    "language_epilog": ("Idiomas: {codes}; las variantes regionales: {variants}. También vale el "
                        "nombre de una configuración regional (zh-TW es zh-Hant, pt_BR es pt), y "
                        "cualquier otro código de dos letras se guarda para los proveedores que "
                        "publican en ese idioma (las alertas de la India, por ejemplo), mientras "
                        "el resto sigue en inglés."),
    "language_invalid": "'{value}' no es un código de idioma; elija entre {codes}",
    "language_unspoken": "no es un idioma de linecast: inglés, salvo donde un proveedor lo ofrezca",
    "language_default": "predeterminado",
    "language_pick": "Ejecute 'linecast language <code>' para elegir uno de estos:",
    "language_variants": "o una variante regional:",
    "language_run_auto": "Ejecute 'linecast language auto' para seguir el idioma del terminal.",
    "language_set": "Idioma establecido en {code} ({name})",
    "language_auto_locale": "Idioma establecido en auto ({code} {name}, según {source})",
    "language_auto_english": "Idioma establecido en auto (inglés)",

    # linecast units
    "units_description": "Muestra o establece las unidades de medida preferidas",
    "units_help_metric": "grados Celsius, km/h (m/s en algunos idiomas), mm y metros en todas partes",
    "units_help_imperial": "grados Fahrenheit, mph, pulgadas y pies en todas partes",
    "units_help_auto": "borra las unidades guardadas y usa las de su país",
    "units_auto_unknown": "auto: país desconocido, así que metric",
    "units_set_metric": "Unidades establecidas en metric (grados Celsius, km/h o m/s, mm, metros)",
    "units_set_imperial": "Unidades establecidas en imperial (grados Fahrenheit, mph, pulgadas, pies)",
    "units_auto": "Unidades establecidas en auto (métricas; imperiales en EE. UU.)",

    # linecast wind
    "wind_description": "Muestra o establece la unidad de velocidad del viento en weather y radar",
    "wind_help_kmh": "kilómetros por hora, sean cuales sean las demás unidades",
    "wind_help_ms": "metros por segundo, sean cuales sean las demás unidades",
    "wind_help_mph": "millas por hora, sean cuales sean las demás unidades",
    "wind_help_kn": "nudos, sean cuales sean las demás unidades",
    "wind_help_auto": "borra la unidad de viento guardada y sigue las unidades y el idioma",
    "wind_auto_tag": "auto: unidades {units}, {code}",
    "wind_set": "Velocidad del viento establecida en {unit}",
    "wind_auto": "Velocidad del viento establecida en auto (sigue las unidades y el idioma)",

    # linecast clock
    "clock_description": "Muestra o establece el formato de hora preferido (12 o 24 horas)",
    "clock_help_12": "reloj de 12 horas en todas partes",
    "clock_help_24": "reloj de 24 horas en todas partes",
    "clock_help_auto": "borra el reloj guardado y usa el de su país",
    "clock_value": "{n} horas",
    "clock_auto_unknown": "auto: país desconocido, así que 24 horas",
    "clock_set": "Reloj establecido en {n} horas",
    "clock_auto": "Reloj establecido en auto (sigue el país)",

    # linecast week
    "week_description": ("Muestra o establece el día en que empieza la semana en la vista mensual "
                         "de la Luna"),
    "week_help_monday": "la semana empieza el lunes en todas partes",
    "week_help_sunday": "la semana empieza el domingo en todas partes",
    "week_help_saturday": "la semana empieza el sábado en todas partes",
    "week_help_auto": "borra la semana guardada y usa la de su país",
    "week_auto_unknown": "auto: país desconocido, así que monday",
    "week_set": "Inicio de semana establecido en {week}",
    "week_auto": "Inicio de semana establecido en auto (sigue el país)",

    "dewpoint_description": ("Muestra o establece si el gráfico horario lleva la línea del punto "
                             "de rocío"),
    "dewpoint_help_off": "sin la línea del punto de rocío en el gráfico horario",
    "dewpoint_help_on": ("el punto de rocío en una línea tenue detrás de la curva horaria de "
                         "temperatura"),
    "dewpoint_help_auto": "borra el valor guardado (off de forma predeterminada)",
    "dewpoint_set": "Línea del punto de rocío establecida en {value}",
    "dewpoint_auto": "Línea del punto de rocío establecida en auto (off de forma predeterminada)",

    # linecast dates
    "dates_description": "Muestra o establece el calendario en que se escriben las fechas",
    "dates_help_gregorian": "fechas gregorianas en todos los idiomas",
    "dates_help_solar_hijri": "fechas del calendario persa, el civil de Irán, en todos los idiomas",
    "dates_auto_tag": "auto: solar-hijri con --lang fa, gregorian en los demás casos",
    "dates_set": "Fechas establecidas en el calendario {choice} en todos los idiomas",
    "dates_auto": "Fechas establecidas en auto (solar-hijri con --lang fa, gregorian en los demás casos)",

    # linecast digits
    "digits_description": "Muestra o establece los dígitos con que se escriben los números",
    "digits_help_latin": "0-9 en todos los idiomas",
    "digits_help_native": ("los dígitos propios del idioma (۰-۹ en persa); los idiomas sin "
                           "dígitos propios no cambian"),
    "digits_auto_tag": "auto: los dígitos propios del idioma donde los tiene; si no, 0-9",
    "digits_set_latin": "Dígitos establecidos en 0-9 en todos los idiomas",
    "digits_set_native": "Dígitos establecidos en los propios de cada idioma, donde los tiene",
    "digits_auto": "Dígitos establecidos en auto (los propios del idioma donde los tiene; si no, 0-9)",

    # linecast icons
    "icons_description": "Muestra o establece el juego de iconos preferido",
    "icons_help_nerd": "glifos Nerd Font en todas partes (su fuente debe ser una Nerd Font)",
    "icons_help_emoji": "emoji estándar en todas partes",
    "icons_help_plain": "Unicode simple en todas partes",
    "icons_help_auto": "borra los iconos guardados y los detecta según el terminal",
    "icons_detected": "Detectado según el terminal; la salida redirigida siempre usa plain.",
    "icons_set_nerd": "Iconos establecidos en nerd (glifos Nerd Font)",
    "icons_set_emoji": "Iconos establecidos en emoji (emoji estándar)",
    "icons_set_plain": "Iconos establecidos en plain (Unicode simple)",
    "icons_auto": "Iconos establecidos en auto (según el terminal)",

    # linecast calendar
    "calendar_description": "Muestra o establece el calendario tradicional que sigue la Luna",
    "calendar_help_chinese": "农历 — meses que empiezan con la luna nueva en UTC+8",
    "calendar_help_japanese": "旧暦 — las mismas reglas en UTC+9",
    "calendar_help_korean": "음력 — las mismas reglas en UTC+9",
    "calendar_help_vietnamese": "âm lịch — las mismas reglas en UTC+7",
    "calendar_help_thai": "จันทรคติไทย — la aritmética Suriyayart, con los วันพระ y las festividades",
    "calendar_help_hawaiian": ("Kaulana Mahina — noches contadas desde la primera luna creciente "
                               "visible sobre Hawaiʻi"),
    "calendar_help_samoan": ("Samoa Americana — noches contadas desde la primera luna creciente "
                             "visible sobre Pago Pago"),
    "calendar_help_chamorro": ("Guam — noches contadas desde la primera luna creciente visible sobre "
                               "Hagåtña"),
    "calendar_help_refaluwasch": ("CNMI — las mismas noches, con los nombres en chamorro y en "
                                  "refaluwasch juntos"),
    "calendar_help_islamic": ("Umm al-Qura — la fecha islámica según la regla civil de Arabia "
                              "Saudita, con el Ramadán, las dos fiestas del Aíd y las demás "
                              "celebraciones"),
    "calendar_help_hebrew": ("Hebreo — la fecha según el calendario fijo, con Rosh Hashaná, Pésaj "
                             "y las demás festividades"),
    "calendar_help_icelandic": ("Misseristal — las semanas de verano e invierno del antiguo "
                                "calendario islandés, sus meses de Harpa a Einmánuður, y sus días "
                                "y lunas con nombre"),
    "calendar_help_almanac": ("Old Farmer's Almanac — la jardinería según la Luna y los períodos "
                              "solunares"),
    "calendar_help_none": "sin líneas de calendario, sea cual sea el idioma",
    "calendar_help_auto": "borra el calendario guardado y sigue el idioma",
    "calendar_natural": ("chinese con --lang zh, japanese con ja, korean con ko, vietnamese con vi, "
                         "thai con th, islamic con fa, ar o ur, hebrew con he, icelandic con is; none "
                         "en los demás casos"),
    "calendar_set_none": "Calendario desactivado; el panel de la Luna muestra solo las líneas de la fase",
    "calendar_set_lunisolar": ("Calendario establecido en {choice}: la Luna muestra su fecha lunar, "
                               "el término solar y la próxima festividad en todos los idiomas"),
    "calendar_set_hawaiian": ("Calendario establecido en {choice}: la Luna nombra cada noche (el pō "
                              "mahina, su anahulu y su consejo) en todos los idiomas"),
    "calendar_set_samoan": ("Calendario establecido en {choice}: la Luna nombra cada noche según el "
                            "calendario lunar de Samoa Americana (de Masina Fou a Masina Maunā) en "
                            "todos los idiomas"),
    "calendar_set_chamorro": ("Calendario establecido en {choice}: la Luna nombra cada noche según "
                              "el calendario lunar de Guam (de Sinahen Håcha a Sinahi) en todos "
                              "los idiomas"),
    "calendar_set_refaluwasch": ("Calendario establecido en {choice}: la Luna nombra cada noche "
                                 "según el calendario lunar de las CNMI, con el nombre en chamorro "
                                 "y el nombre en refaluwasch al lado, en todos los idiomas"),
    "calendar_set_islamic": ("Calendario establecido en {choice}: la Luna muestra la fecha "
                             "islámica según el calendario Umm al-Qura, el mes siguiente y la "
                             "próxima celebración en todos los idiomas"),
    "calendar_set_hebrew": ("Calendario establecido en {choice}: la Luna muestra la fecha hebrea, "
                            "el mes siguiente y la próxima festividad en todos los idiomas"),
    "calendar_set_icelandic": ("Calendario establecido en {choice}: la Luna muestra la semana de "
                               "verano o de invierno, el mes, y los días y lunas con nombre del "
                               "antiguo calendario islandés en todos los idiomas"),
    "calendar_set_thai": ("Calendario establecido en {choice}: la Luna muestra su fecha lunar, el "
                          "próximo วันพระ y la próxima festividad en todos los idiomas"),
    "calendar_set_almanac": ("Calendario establecido en {choice}: la Luna muestra la regla de "
                             "jardinería del Old Farmer's Almanac y los períodos solunares del día "
                             "en todos los idiomas"),
    "calendar_auto": ("Calendario establecido en auto (chinese con --lang zh, japanese con ja, "
                      "korean con ko, vietnamese con vi, thai con th, islamic con fa, ar o ur, hebrew "
                      "con he, icelandic con is; none en los demás casos)"),

    # linecast hours
    "hours_description": "Muestra o establece el sistema de horas con que sunshine cuenta el día",
    "hours_help_halachic": ("los zmanim según el Gr\"a: de la salida a la puesta del sol en doce "
                            "partes, con las marcas del día"),
    "hours_help_halachic_mga": ("los zmanim según el Magen Avraham: de alot a tzeit, setenta y dos "
                                "minutos a cada lado"),
    "hours_help_roman": "doce horae de día, cuatro vigiliae de noche",
    "hours_help_japanese": "不定時法 — seis koku de día y seis de noche, por las campanas de Edo",
    "hours_help_islamic": ("los horarios de oración, de Fajr a Isha, según la convención del país, "
                           "y el ayuno en Ramadán"),
    "hours_help_islamic_hanafi": "lo mismo, con el Asr de la escuela Hanafi",
    "hours_help_islamic_shafii": "lo mismo, con el Asr de la escuela Shafi'i",
    "hours_help_method": "la convención de {name}",
    "hours_help_swahili": ("la hora suajili: saa 1 asubuhi a las siete, saa 1 usiku a las siete de "
                           "la tarde"),
    "hours_help_none": "sin horas, sea cual sea el idioma",
    "hours_help_auto": "borra las horas guardadas y sigue el idioma",
    "hours_natural": "swahili con --lang sw; si no, none",
    "hours_run_to_choose": "Ejecute {commands} para contar el día en uno de ellos.",
    "hours_run_auto": "Ejecute '{command}' para borrar la configuración.",
    "hours_set_none": "Horas desactivadas; sunshine mantiene el reloj civil",
    "hours_set_halachic": ("Horas establecidas en {choice}: sunshine cuenta el día en los zmanim "
                           "según el Gr\"a: doce horas de la salida a la puesta del sol, y las "
                           "marcas del día de alot a tzeit"),
    "hours_set_halachic_mga": ("Horas establecidas en {choice}: sunshine cuenta el día en los "
                               "zmanim según el Magen Avraham: doce horas de alot a tzeit, setenta "
                               "y dos minutos a cada lado del sol"),
    "hours_set_roman": ("Horas establecidas en {choice}: sunshine cuenta el día en las doce horae "
                        "del día y las cuatro vigiliae de la noche"),
    "hours_set_japanese": ("Horas establecidas en {choice}: sunshine cuenta el día en los seis koku "
                           "del día y de la noche, de 明六つ a 暮六つ, como los tocaban las "
                           "campanas de Edo"),
    "hours_set_islamic": ("Horas establecidas en {choice}: sunshine cuenta el día en los horarios "
                          "de oración, de Fajr a Isha, según la convención del país, y el ayuno en "
                          "Ramadán"),
    "hours_set_swahili": ("Horas establecidas en {choice}: sunshine cuenta el día en la hora "
                          "suajili: doce horas desde las seis de la mañana y doce desde las seis "
                          "de la tarde, saa 1 asubuhi a las siete"),
    "hours_set_islamic_hanafi": ("Horas establecidas en {choice}: sunshine cuenta el día en los "
                                 "horarios de oración con el Asr más tardío de la escuela Hanafi"),
    "hours_set_islamic_shafii": ("Horas establecidas en {choice}: sunshine cuenta el día en los "
                                 "horarios de oración con el Asr de la escuela Shafi'i, sea cual "
                                 "sea el país"),
    "hours_set_method": ("Horas establecidas en {choice}: sunshine cuenta el día en los horarios de "
                         "oración según la convención de {name}, sea cual sea el país"),
    "hours_auto": "Horas establecidas en auto (swahili con --lang sw; si no, none)",

    # linecast culture
    "culture_description": ("Muestra o establece la tradición del cielo que dibuja el comando sky: "
                            "las constelaciones y los nombres de estrellas que usa"),
    "culture_help_none": "el cielo de la UAI, sea cual sea el idioma",
    "culture_help_auto": "borra la tradición guardada y sigue el idioma",
    "culture_natural": "chinese con --lang zh; si no, el cielo de la UAI",
    "culture_run_to_fix": ("Ejecute 'linecast culture NAME' para fijar una; 'linecast culture "
                           "--help' las lista."),
    "culture_set_none": "Tradición desactivada; el cielo mantiene las constelaciones y los nombres de la UAI",
    "culture_set": ("Tradición establecida en {choice}: el cielo dibuja en todos los idiomas las "
                    "constelaciones y los nombres de estrellas de esta tradición: {title}"),
    "culture_auto": "Tradición establecida en auto (chinese con --lang zh; si no, el cielo de la UAI)",
}


DOCTOR = {
    "paths": "rutas",
    "terminal": "terminal",
    "preferences": "preferencias",
    "environment": "entorno",
    "providers": "proveedores",
    "version": "versión",
    "platform": "plataforma",
    "install": "instalación",
    "settings": "configuración",
    "cache": "caché",
    "map_tiles": "mosaicos de mapa",
    "color": "color",
    "size": "tamaño",
    "icons": "iconos",
    "glyph_check": "prueba de glifos",
    "glyph_width": "ancho de glifos",
    "theme": "tema",
    "right_to_left": "derecha a izquierda",
    "script_check": "prueba de escritura",
    "units": "unidades",
    "wind": "viento",
    "clock": "reloj",
    "dewpoint": "punto de rocío",
    "week": "semana",
    "dates": "fechas",
    "digits": "dígitos",
    "location": "ubicación",
    "language": "idioma",
    "calendar": "calendario",
    "culture": "tradición",
    "hours": "horas",
    "install_temporary": "temporal (get.sh); `pip install linecast` para conservarlo",
    "settings_exists": "existe; {keys}",
    "settings_ignored": "{name} (ignorado)",
    "settings_no_keys": "sin claves",
    "not_created": "aún no creado",
    "cache_exists": "existe; {count} archivos, {size}",
    "cache_exists_one": "existe; {count} archivo, {size}",
    "more_than": "más de {count}",
    "cache_writable": "con permiso de escritura",
    "cache_not_writable": "SIN permiso de escritura ({reason})",
    "map_tiles_size": "{size} de ello (límite {cap}, se limpia al iniciar maps)",
    "cache_legacy": ("la ubicación anterior; ~/Library/Caches/linecast toma el relevo cuando se "
                     "elimine esta"),
    "size_unknown": "desconocido (no es un terminal)",
    "unset": "sin definir",
    # Agrees with the row's "ubicación"
    "set": "definida",
    "not_tty": "stdout no es un tty",
    "theme_classic": "paleta fija (--classic-colors)",
    "theme_probed": "paleta del terminal (consultada)",
    "theme_not_tty": "paleta fija (sin consultar: stdout no es un tty)",
    "theme_no_answer": "paleta fija (el terminal no respondió a la consulta)",
    "theme_tmux": "dentro de {name}; reenviar la paleta del terminal requiere tmux 3.6 o posterior",
    "icons_nerd": "nerd font (este terminal incluye los glifos)",
    "icons_emoji": ("emoji (terminal interactivo; ejecute 'linecast icons nerd' si su fuente es una "
                    "Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout no es un tty)",
    "icons_plain_console": ("plain (no se sabe si esta consola muestra emoji; 'linecast icons' "
                            "elige un juego)"),
    "glyphs_measured": "respuestas de este terminal",
    "glyphs_assumed": "supuesto; el terminal no respondió a la consulta",
    "bidi_off": "sin ordenar (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("el terminal (LINECAST_BIDI=terminal) ordena cada fragmento y une las "
                          "letras, donde linecast lo coloca"),
    "bidi_terminal_known": ("{terminal} ordena cada fragmento y une las letras, donde linecast lo "
                            "coloca"),
    "bidi_misplaces": ("{terminal} dibuja demasiado a la derecha lo que sigue al texto de derecha a "
                       "izquierda, y linecast no puede corregirlo: para persa, árabe o hebreo, use "
                       "otro terminal"),
    "bidi_reads_backwards": ("si el persa, el árabe o el hebreo se leen al revés, el renderizado "
                             "bidi propio del terminal está desactivado: defina "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast ordena y une las letras, y pide al terminal que las dibuje tal como "
                      "las envía"),
    "bidi_tmux": ("dentro de tmux, la petición solo llega al terminal exterior con 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "mareas {units} ({source})",
    "location_auto": "auto (geolocalización por IP)",
    "nothing_set": "nada definido",
    "providers_skipped": "omitido (--offline)",
}
