"""European Portuguese: only the words that differ from pt.py.

A key left out here reads as in Portuguese, then English.
"""


LANGUAGE_NAME = "Português europeu"


HELP = {
            "turn_moon": "rodar a Lua",
            "look": "olhar em redor",
            "zenith": "olhar para o zénite",
            "frames": "avançar fotogramas e pausar",
            "help_search": "pesquisar",
}


WEATHER = {
               "forecast_fetching": "A obter uma previsão mais recente…",
               "retry_run": "Volte a executar para tentar de novo.",
               "retry_key": "Prima r para tentar de novo.",
               "humidity": "Humidade",
               "aqi": "IQAr",
               "feels_humid": "A humidade alta aumenta a sensação de calor",
               "same_temp": "semelhante à de {ref_day}",
               "bit_warmer": "um pouco mais alta do que a de {ref_day}",
               "bit_cooler": "um pouco mais baixa do que a de {ref_day}",
               "warmer": "mais alta do que a de {ref_day}",
               "cooler": "mais baixa do que a de {ref_day}",
               "much_warmer": "muito mais alta do que a de {ref_day}",
               "much_cooler": "muito mais baixa do que a de {ref_day}",
               "scroll": "deslocar",
               "warmer_by": "{diff} mais alta do que a de {ref_day}",
               "cooler_by": "{diff} mais baixa do que a de {ref_day}",
               "fog_ending": "o nevoeiro vai dissipar-se {time}",
               "sky_clearing": "o céu vai limpar {time}",
               "sky_clouding": "o céu vai ficar nublado {time}",
               "feels_ahead_hot_humid": "com a humidade alta, a sensação térmica chegará a {temp} {time}",
               "gusts_to": "rajadas até {speed} {time}",
               "with_gusts": "{sentence}, com rajadas até {speed}",
               "this_evening": "ao fim da tarde",
               "this_evening_by": "ao fim da tarde",
               "then_later_morning": "a meio da manhã",
               "then_later_afternoon": "a meio da tarde",
}


CONDITIONS = {
                  1: "Pouco nublado",
                  80: "Aguaceiros fracos",
                  81: "Aguaceiros",
                  82: "Aguaceiros fortes",
                  85: "Aguaceiros de neve",
                  86: "Aguaceiros de neve fortes",
                  "mostly_cloudy": "Muito nublado",
}


PRECIP = {
              80: "aguaceiros fracos",
              81: "aguaceiros",
              82: "aguaceiros fortes",
              85: "aguaceiros de neve",
              86: "aguaceiros de neve fortes",
}


LOCATIONS = {
    "loading": "A carregar {name}…",
    "save": "Usar {name} como predefinição",
    "saved": "{name} é o local predefinido para todas as vistas.",
    "save_failed": "Não foi possível guardar o local predefinido. Tente novamente.",
}


RADAR = {
             "loading": "a carregar…",
             "hint": "espaço reproduzir/pausar · deslocar/←→ passo · +/- zoom · arrastar para mover / wasd · c temp · W vento · t tema · S satélite · q sair",
}


MAPS = {
            "hint": "wasd · v vista · / pesquisar · ? ajuda",
            "search_prompt": "pesquisar lugares",
            "search_dest_prompt": "pesquisar destino",
            "search_origin_prompt": "pesquisar origem",
            "search_error": "pesquisa indisponível",
            "help_spin": "rodar o globo",
            "poi_lodging": "alojamento",
            "poi_ferry": "ferry · marina",
            "hov_path": "trilho",
}


TIDES = {
             "high": "Preia-mar",
             "highest_on": "máxima {h} a {date}",
             "makeup_key_size": "Cada altura é metade do desnível de baixa-mar a preia-mar devido a essa causa.",
             "makeup_key_far": "o mais a norte, a sul",
}


SUNSHINE = {
                "sky_astronomical": "crepúsculo astronómico",
                "sky_astronomical_dawn": "crepúsculo astronómico matutino",
}


MOON = {
            "dark_good": "culturas de raiz, podar, mondar",
}


SKY = {
           "venus": "Vénus",
           "neptune": "Neptuno",
           "overhead": "no zénite",
}
