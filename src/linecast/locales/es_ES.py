"""European Spanish: only the words that differ from es.py.

A key left out here reads as in Spanish, then English.
"""


LANGUAGE_NAME = "Español de España"


SETTINGS = {
    # Latin American Spanish keeps the point, as Mexico and most of the
    # region do; Spain takes the comma.
    "decimal": ",",
}


HELP = {
            "key_enter": "intro",
            "forecast": "recorrer la previsión",
            "refresh": "actualizar la previsión",
}


WEATHER = {
               "forecast_stale": "Esta previsión es del {day}; no se pudo obtener una más reciente.",
               "forecast_stale_at": "Esta previsión es del {day}; no se pudo obtener una más reciente a las {time}.",
               "forecast_stale_at_one": "Esta previsión es del {day}; no se pudo obtener una más reciente a la {time}.",
               "forecast_fetching": "Obteniendo una previsión más reciente…",
               "retry_key": "Pulse r para reintentar.",
               "hist_near_avg": "cerca de la media",
               "hist_above_avg": "{diff} por encima de la media",
               "hist_below_avg": "{diff} por debajo de la media",
               "avg": "media",
}


CONDITIONS = {
                  2: "Intervalos nubosos",
                  1: "Poco nuboso",
                  3: "Cubierto",
                  "mostly_cloudy": "Nuboso",
}


PRECIP = {  # European Spanish: AEMET's "débil" where Latin America says "ligera"
              51: "llovizna débil", 61: "lluvia débil", 71: "nieve débil",
              80: "chubascos débiles",
}


LOCATIONS = {
    "add": "Añadir ubicación",
}


RADAR = {
             "forecast": "previsión",
}


MAPS = {
            "search_hint": "↑↓ elegir · intro ir · esc cerrar",
            "mode_street": "callejero",
            "help_view": "callejero · relieve",
            "profile_car": "en coche",
            "hov_trunk": "autovía",
}


SKY = {
           "search_jump": "intro de nuevo para ir a ese momento",
}


CLI = {
    "blurb_weather": "Condiciones actuales, curva de temperatura del día, previsión y alertas",
    "view_epilog": "En una vista interactiva, pulse ? para ver los controles; Esc cierra la ayuda.",
    "wind_units_help": ("{choices}\nVelocidad del viento en esta unidad, sean cuales sean las "
                        "demás unidades. Por defecto: mph con unidades imperiales; con las "
                        "métricas, m/s en los idiomas cuyas previsiones la usan, y si no km/h; "
                        "'linecast wind' guarda una"),
    "prose_help": "imprime la previsión en prosa; con --oneline, va después de esa línea",
    "weather_temp_range_help": ("la escala del gráfico de temperatura: un año típico aquí "
                                "(climate), solo esta previsión (forecast) o de -40 a 50 °C "
                                "(world). Por defecto: auto, que es climate cuando la ventana es "
                                "lo bastante alta"),
    "weather_year_help": ("abre en la vista anual: máximas, mínimas y precipitación frente a los "
                          "últimos diez años (v alterna previsión / mes / año)"),
    "calendar_help_islamic": ("Umm al-Qura — la fecha islámica según la regla civil de Arabia "
                              "Saudí, con el Ramadán, las dos fiestas del Aíd y las demás "
                              "celebraciones"),
}
