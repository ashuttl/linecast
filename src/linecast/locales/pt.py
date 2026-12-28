"""Portuguese.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Português"


SETTINGS = {
    "decimal": ",",
}


DAY_NAMES = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]


FULL_DAY_NAMES = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]


MONTHS = ["jan", "fev", "mar", "abr", "mai", "jun",
          "jul", "ago", "set", "out", "nov", "dez"]
FULL_MONTHS = ["janeiro", "fevereiro", "março", "abril", "maio", "junho",
               "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]


# The customary transliterations, which pt.wikipedia's "Calendário persa"
# uses too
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


MOON_PHASES = ["Lua nova", "Crescente côncava", "Quarto crescente", "Crescente convexa",
               "Lua cheia", "Minguante convexa", "Quarto minguante", "Minguante côncava"]


HELP = {
    "settings": "configurações",
    "save_settings": "Salvar alterações",
    "unsaved": "não salvo",
    "saved": "salvo",
    "settings_saved": "Salvo como padrão.",
    "hint_colors": "cores",
    "hint_mode": "modo",
    "hint_view": "mudar visualização",
    "weather_views": "visualização previsão / mês / ano",
    "month_colors": "temperatura / desvio da média",
    "history_refresh": "atualizar histórico horário",
    "hint_help": "ajuda",
    "key_wheel": "roda",
    "key_space": "espaço",
    "key_hover": "ponteiro",
    "key_click": "clique",
    "key_drag": "arrastar",
    "key_enter": "enter",
    "forecast": "percorrer previsão",
    "now": "voltar ao presente",
    "alert": "ler um alerta",
    "radar_hover": "ler alertas, temperatura e vento",
    "browser": "abrir alerta no navegador",
    "refresh": "atualizar previsão",
    "time30": "mover tempo em 30 minutos",
    "time15": "mover tempo em 15 minutos",
    "year": "vista dia / ano",
    "bar_colors": "cores das barras",
    "sun_times": "horas do nascer e pôr do sol",
    "turn_moon": "girar a Lua",
    "hide_text": "ocultar / mostrar o texto",
    "calendar": "vista disco / calendário",
    "months": "mudar de mês",
    "years": "mudar de ano",
    "days": "mudar de dia",
    "ends": "início / fim",
    "tide_views": "vista dia / mês / ano / composição",
    "tide_views_no_year": "vista dia / mês",
    "tide_times": "o nível da água nessa hora",
    "moon_times": "fase e horas de nascer / pôr",
    "day": "abrir disco nesse dia",
    "look": "olhar ao redor",
    "target": "ir ao objeto; de novo ao nascer",
    "figures": "figuras / nomes das constelações",
    "cultures": "tradições do céu",
    "calendars": "calendários tradicionais",
    "play_time": "tempo: hora / dia / semana por segundo",
    "compass": "olhar N, NE, E, SE, S, SO, O, NO",
    "zenith": "olhar para o zênite",
    "moon": "olhar a Lua se estiver acima do horizonte",
    "frames": "avançar quadros e pausar",
    "play": "reproduzir / pausar (volta ao presente)",
    "temperature": "camada de temperatura",
    "wind": "camada de vento",
    "alerts": "camada de alertas",
    "theme": "escolher tema",
    "satellite": "radar / satélite",
    "help_title": "teclas",
    "help_close": "esc fechar",
    "help_pan": "mover",
    "help_hover": "identificar",
    "help_zoom": "zoom",
    "help_search": "buscar",
    "help_keys": "esta lista",
    "help_quit": "sair",
}


WEATHER = {
    "month_temperature": "Temperatura horária",
    "month_departure": "Desvio da média horária de {span}",
    "month_from_average": "{value} em relação à média",
    "month_at_average": "média",
    "month_estimate": "Estimativa recente do modelo",
    "month_repeat": "Hora repetida: média das duas leituras",
    "month_small": "Esta visualização precisa de pelo menos {cols} colunas e {rows} linhas.",
    "month_loading": "Carregando histórico horário…",
    "month_unavailable": "Histórico horário indisponível.",
    "month_partial": "Parte do histórico horário está indisponível.",
    "month_average": "Média: mesma hora, datas em até sete dias, dez anos.",
    "month_rows": "Dois dias por linha em terminais baixos; passe o cursor para ver ambos.",
    "month_missing": "Horas ausentes ficam em branco; horas repetidas são calculadas pela média.",
    "month_extremes": "Coluna direita: leituras horárias mínima e máxima de cada linha.",
    "today": "hoje",
    "today_short": "hoj",
    "forecast_stale": "Esta previsão é de {day}; não foi possível obter uma mais recente.",
    "forecast_stale_at": "Esta previsão é de {day}; não foi possível obter uma mais recente às {time}.",
    "forecast_fetching": "Obtendo uma previsão mais recente…",
    "loading": "Carregando",
    "alerts_unavailable": "Não foi possível verificar os alertas.",
    "alerts_stale": "Alertas atualizados pela última vez: {when}; não foi possível verificar se há novos.",
    "retry_run": "Execute novamente para tentar de novo.",
    "retry_key": "Pressione r para tentar de novo.",
    "credit_forecast": "Dados meteorológicos de {source}",
    "credit_alerts": "Alertas de {source}",
    "credit_current": "Condições atuais de {source}",
    "credit_observed": "Observado às {time} em {place}, a {distance}",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "feels": "sens.",
    "wind": "Vento",
    "gusts": "rajadas",
    "humidity": "Umidade",
    "chance": "{p} de probabilidade",
    "chance_of": "{p} de probabilidade de {what}",
    "cloud": "Nuvens {p}",
    "heaviest_around": "mais forte por volta das {time}",
    "amount_between": "{amount} entre {a} e {b}",
    "amount_all_day": "{amount} ao longo do dia",
    "dew_pt": "Pto orv.",
    "uv": "UV",
    "aqi": "IQA",
    "until": "até {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "A umidade alta aumenta a sensação de calor",
    "feels_sun": "O sol aumenta a sensação de calor",
    "feels_wind": "O vento aumenta a sensação de frio",
    "feels_dry": "O ar seco aumenta a sensação de frio",
    # Comparative line
    "same_temp": "parecida com a de {ref_day}",
    "bit_warmer": "um pouco mais alta que a de {ref_day}",
    "bit_cooler": "um pouco mais baixa que a de {ref_day}",
    "warmer": "mais alta que a de {ref_day}",
    "cooler": "mais baixa que a de {ref_day}",
    "much_warmer": "bem mais alta que a de {ref_day}",
    "much_cooler": "bem mais baixa que a de {ref_day}",
    "today_subj": "A máxima de hoje",
    "tomorrow_subj": "A máxima de amanhã",
    "yesterday": "ontem",
    "today_ref": "hoje",
    "will_be": "{subject} será {comparison}",
    # Precipitation line
    "ending": "{desc} que terminará {time}",
    "continuing": "{desc} durante todo o dia",
    "ending_becoming": "{desc} que dará lugar a {peak} {peak_time} e terminará {time}",
    "continuing_becoming": "{desc} e, {peak_time}, {peak} durante o resto do dia",
    "starting": "deve haver {desc} {time}",
    "starting_becoming": "deve haver {desc} {time} e {peak} {peak_time}",
    "shortly": "em breve",
    "in_about_an_hour": "daqui a cerca de uma hora",
    "in_a_couple_hours": "daqui a duas ou três horas",
    "around": "por volta das {time}",
    "around_noon": "por volta do meio-dia",
    # Tomorrow's hours, and a span of hours in one day.  Each end of
    # the span carries its own article: "das 7h às 10h", "da 1h às 3h",
    # "do meio-dia às 14h"
    "around_tomorrow": "amanhã por volta das {time}",
    "span_hours": "{start} {end}",
    "span_hours_tomorrow": "amanhã {start} {end}",
    "hour_from": "das {time}",
    "hour_to": "às {time}",
    "around_midnight": "por volta da meia-noite",
    "around_noon_tomorrow": "amanhã por volta do meio-dia",
    "noon_from": "do meio-dia",
    "noon_to": "ao meio-dia",
    "midnight_from": "da meia-noite",
    "midnight_to": "à meia-noite",
    "same_time": "também",
    # After "até", for a deadline the sentence before has named
    "same_time_by": "lá",
    "overnight": "de madrugada",
    "early_tomorrow_morning": "amanhã cedo",
    "tomorrow_morning": "amanhã de manhã",
    "tomorrow_afternoon": "amanhã à tarde",
    "tomorrow_evening": "amanhã à noite",
    "on_day": "{day}",
    # Past precip
    "past_precip": "{amt} de {ptype} nas últimas 24\u00a0h",
    "snow": "neve",
    "rain": "chuva",
    "mixed_precip": "precipitação mista",
    # Daily precip types
    "Snow": "Neve",
    "Rain": "Chuva",
    "Mix": "Misto",
    # An alert with no name of its own (um alerta)
    "alert_unnamed": "Desconhecido",
    # Alert modal hints
    "q_to_close": "q para fechar",
    "o_to_open": "o para abrir no navegador",
    "scroll": "rolar",
    "space_to_now": "espaço para voltar ao presente",
    # Historical comparison
    "hist_near_avg": "perto da média",
    "hist_above_avg": "{diff} acima da média",
    "hist_below_avg": "{diff} abaixo da média",
    "avg": "média",
    "of_water": "{amt} de água",
    "degrees": "{n}°",
    "warmer_by": "{diff} mais alta que a de {ref_day}",
    "cooler_by": "{diff} mais baixa que a de {ref_day}",
    "starting_chance": "possibilidade de {desc} {time}",
    "starting_chance_becoming": "possibilidade de {desc} {time} e de {peak} {peak_time}",
    "starting_sure": "{desc} {time}",
    "starting_sure_becoming": "{desc} {time} e {peak} {peak_time}",
    "continuing_night": "{desc} durante toda a noite",
    "continuing_night_becoming": "{desc} e, {peak_time}, {peak} durante o resto da noite",
    "more_later": "{desc} novamente {time}",
    # A snowfall as a sentence gives it, {amount} below
    "snow_about": "cerca de {amt}",
    "snow_about_inch": "cerca de uma polegada",
    "snow_under_inch": "menos de uma polegada",
    "snow_by": "{amount} de neve acumulada até {time}",
    # Before the snow turns to rain, after the sentence that says when
    "snow_first": "primeiro, {amount} de neve",
    # The total on the sentence about the snow itself
    "snow_more_ending": "{sentence}, após {amount} a mais",
    "snow_more_by": "{sentence}, {amount} a mais até {time}",
    "snow_in_all": "{sentence}, {amount} no total",
    # The end after a start a span could not hold.  The gerund agrees
    # with nothing, whatever the rain has turned into by then
    "starting_ending": "{sentence}, terminando {time}",
    "fog_ending": "o nevoeiro se dissipará {time}",
    "fog_continuing": "nevoeiro durante todo o dia",
    "fog_continuing_night": "nevoeiro durante toda a noite",
    "fog_starting": "nevoeiro {time}",
    "fog_starting_ending": "nevoeiro {time}, que se dissipará {end}",
    "then_early_morning": "de manhã cedo",
    "then_morning": "de manhã",
    "then_later_morning": "no meio da manhã",
    "then_afternoon": "à tarde",
    "then_later_afternoon": "no meio da tarde",
    "then_evening": "à noite",
    "then_later_evening": "mais tarde à noite",
    "this_morning": "esta manhã",
    "this_afternoon": "esta tarde",
    "this_evening": "no fim da tarde",
    "tonight": "esta noite",
    "sky_clearing": "o céu abrirá {time}",
    "sky_clouding": "o céu ficará nublado {time}",
    "on_full_day": "na {day}",
    "rain_next_chance": "possibilidade de {desc} {time}",
    "rain_next_likely": "deve haver {desc} {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "{first} e {second}",
    "from_day_to_day": "de {first} a {last}",
    "rain_run_heaviest": "{sentence}, principalmente {day}",
    "tomorrow_and_day": "amanhã e {second}",
    "from_tomorrow_to_day": "de amanhã até {last}",
    "on_tomorrow": "amanhã",
    "rain_run_with": "{sentence}, com {with} {day}",
    "rain_run_then": "{sentence}, e depois {with} {day}",
    "rain_run_heaviest_with": "{sentence}, principalmente {day}, com {with}",
    "gusts_to": "rajadas de até {speed} {time}",
    "with_gusts": "{sentence}, com rajadas de até {speed}",
    # After a freeze, whose sentence may have said 'with' already
    "with_gusts_freeze": "{sentence} e rajadas de até {speed}",
    "freeze_tonight": "geada {time}, com mínima de {temp}",
    "freeze_light": "geada {time}",
    "feels_ahead_hot": "a sensação térmica chegará a {temp} {time}",
    "feels_ahead_hot_humid": "com a umidade alta, a sensação térmica chegará a {temp} {time}",
    "feels_ahead_hot_sun": "com o sol, a sensação térmica chegará a {temp} {time}",
    "feels_ahead_cold": "a sensação térmica cairá para {temp} {time}",
    "feels_ahead_cold_wind": "com o vento, a sensação térmica cairá para {temp} {time}",
    "will_be_then": "A máxima será {comparison}",
    "high_up_to": "a temperatura chegará a {temp} {time}",
    "high_only_up_to": "a temperatura não passará de {temp} {time}",
    "highs_warmer": "a temperatura subirá {day}",
    "highs_cooler": "a temperatura cairá {day}",
    "highs_much_warmer": "a temperatura subirá bastante {day}",
    "highs_much_cooler": "a temperatura cairá bastante {day}",
    "highs_then_cooler": "{change}, e depois voltará a cair {then}",
    "highs_then_warmer": "{change}, e depois voltará a subir {then}",
    "heaviest_around_one": "mais forte por volta da {time}",
    "forecast_stale_at_one": "Esta previsão é de {day}; não foi possível obter uma mais recente à {time}.",
    "ending_pl": "{desc} que terminarão {time}",
    "ending_becoming_pl": "{desc} que darão lugar a {peak} {peak_time} e terminarão {time}",
    "ending_heavier": "{desc} que se intensificará {peak_time} e terminará {time}",
    "ending_heavier_pl": "{desc} que se intensificarão {peak_time} e terminarão {time}",
    "starting_heavier": "deve haver {desc} {time}, que se intensificará {peak_time}",
    "starting_heavier_pl": "deve haver {desc} {time}, que se intensificarão {peak_time}",
    "starting_chance_heavier": "possibilidade de {desc} {time}, que pode ficar mais forte {peak_time}",
    "starting_chance_heavier_pl": "possibilidade de {desc} {time}, que podem ficar mais fortes {peak_time}",
    "starting_sure_heavier": "{desc} {time}, que se intensificará {peak_time}",
    "starting_sure_heavier_pl": "{desc} {time}, que se intensificarão {peak_time}",
    "this_evening_by": "o fim da tarde",
    "around_one": "por volta da {time}",
    "around_tomorrow_one": "amanhã por volta da {time}",
    "hour_from_one": "da {time}",
    "hour_to_one": "à {time}",
}


CONDITIONS = {
    0: "Céu limpo", 1: "Poucas nuvens", 2: "Parcialmente nublado", 3: "Encoberto",
    45: "Nevoeiro", 48: "Nevoeiro gelado",
    51: "Chuvisco fraco", 53: "Chuvisco", 55: "Chuvisco forte",
    56: "Chuvisco gelado", 57: "Chuvisco gelado",
    61: "Chuva fraca", 63: "Chuva", 65: "Chuva forte",
    66: "Chuva gelada", 67: "Chuva gelada",
    71: "Neve fraca", 73: "Neve", 75: "Neve forte", 77: "Grãos de neve",
    80: "Pancadas de chuva fracas", 81: "Pancadas de chuva", 82: "Pancadas de chuva fortes",
    85: "Pancadas de neve", 86: "Pancadas de neve fortes",
    95: "Trovoada", 96: "Trovoada", 99: "Trovoada",
    "mostly_cloudy": "Nublado",
}


PRECIP = {
    51: "chuvisco fraco", 53: "chuvisco", 55: "chuvisco forte",
    56: "chuvisco gelado", 57: "chuvisco gelado",
    61: "chuva fraca", 63: "chuva", 65: "chuva forte",
    66: "chuva gelada", 67: "chuva gelada",
    71: "neve fraca", 73: "neve", 75: "neve forte", 77: "grãos de neve",
    80: "pancadas de chuva fracas", 81: "pancadas de chuva", 82: "pancadas de chuva fortes",
    85: "pancadas de neve", 86: "pancadas de neve fortes",
    95: "trovoadas", 96: "trovoadas", 99: "trovoadas",
}


PRECIP_CLASSES = {"_pl": {77, 80, 81, 82, 85, 86, 95, 96, 99}}


ON_FULL_DAY = {5: "no {day}", 6: "no {day}"}


DAY_SPANS = {
    "and_first": {0: "na segunda-feira", 1: "na terça-feira", 2: "na quarta-feira", 3: "na quinta-feira", 4: "na sexta-feira", 5: "no sábado", 6: "no domingo"},
    "and_second": {0: "na segunda-feira", 1: "na terça-feira", 2: "na quarta-feira", 3: "na quinta-feira", 4: "na sexta-feira", 5: "no sábado", 6: "no domingo"},
}


LOCATIONS = {
    "locations": "Locais",
    "add": "Adicionar local",
    "clear": "Limpar locais recentes",
    "loading": "Carregando {name}…",
    "failed": "Não foi possível carregar o tempo para {name}. Tente novamente.",
    "save": "Usar {name} como padrão",
    "saved": "{name} é o local padrão para todas as visualizações.",
    "save_failed": "Não foi possível salvar o local padrão. Tente novamente.",
    "place_failed": "Não foi possível carregar {name}. Tente novamente.",
}


RADAR = {
    "loading": "carregando…",
    "hint": "espaço reproduzir/pausar · rolar/←→ passo · +/- zoom · arrastar para mover / wasd · 1 temp · 2 vento · c tema · v satélite · q sair",
    "theme": "tema",
    "now": "agora",
    "near": "{dist} {unit} a {dir} de {name}",
    "compass": "N NE E SE S SO O NO",
    "forecast": "previsão",
    "echo_pct": "{pct}% eco",
    "cloud_pct": "{pct}% nuvens",
    "water": "água",
    "radar_unavailable": "radar indisponível ({err})",
    "credit_model": "Modelo de precipitação de {source} (sem radar aqui)",
    "no_frames": "sem imagens de radar",
}


MAPS = {
    "hint": "wasd · v vista · / buscar · ? ajuda",
    "hint_route": "r rota · n limpar",
    "credit_terrain": "Relevo: {source}",
    "credit_lights": "Luzes: {source}",
    "credit_clouds": "Nuvens: {source}",
    "credit_lake_depths": "Batimetria: {source}",
    "credit_directions": "Rotas {source}",
    "unavailable": "terreno indisponível ({err})",
    "streets_unavailable": "blocos indisponíveis ({err})",
    "offline": "sem blocos",
    "mode_terrain": "relevo",
    "mode_street": "ruas",
    # The colon lets a bare sea or place name stand without an article
    "sun_over": "sol no zênite: {place}",
    "search_prompt": "buscar lugares",
    "search_dest_prompt": "buscar destino",
    "search_origin_prompt": "buscar origem",
    "search_hint": "↑↓ escolher · enter ir · esc fechar",
    "search_none": "sem resultados",
    "search_error": "busca indisponível",
    "dir_wait": "calculando…",
    "dir_none": "sem rota",
    "dir_unavailable": "rotas indisponíveis",
    "profile_car": "de carro",
    "profile_bike": "de bicicleta",
    "profile_foot": "a pé",
    "dir_from": "de",
    "dir_to": "para",
    "dir_mode": "modo",
    "steps_hint": "↑↓ passo · esc fechar",
    "help_zoom_pointer": "zoom no ponteiro",
    "help_reset": "voltar ao início",
    "help_view": "ruas · relevo",
    "help_labels": "rótulos & linhas",
    "help_sky": "dia · nuvens",
    "sky_daylight": "dia",
    "sky_clouds": "nuvens",
    "help_spin": "girar o globo",
    "help_directions": "rota",
    "help_origin": "definir origem",
    "help_profile": "modo de viagem",
    "poi_airport": "aeroporto",
    "poi_peak": "pico",
    "poi_station": "estação",
    "poi_hospital": "hospital",
    "poi_civic": "público · escola",
    "poi_lodging": "hospedagem",
    "poi_notable": "museu · ponto",
    "poi_worship": "local de culto",
    "poi_ferry": "balsa · marina",
    "poi_other": "lugar",
    "poi_capital": "capital",
    "hov_motorway": "autoestrada",
    "hov_ramp": "ramal",
    "hov_trunk": "via rápida",
    "hov_primary": "estrada principal",
    "hov_secondary": "estrada secundária",
    "hov_minor": "rua",
    "hov_service": "via de serviço",
    "hov_path": "trilha",
    "hov_rail": "ferrovia",
    "hov_transit": "linha de transporte",
    "hov_ferry": "ferry",
    "hov_river": "rio",
    "hov_stream": "ribeiro",
    "hov_runway": "pista",
    "hov_taxiway": "via de taxiamento",
    "hov_border": "fronteira",
    "hov_coast": "litoral",
    "hov_water": "água",
    "hov_park": "parque",
    "hov_building": "edifício",
    "hov_urban": "área urbana",
}


TIDES = {
    "space_to_now": "espaço para voltar ao presente",
    "waves": "Ondas",
    "swell": "Ondulação",
    "water": "Água",
    "tide_model": "Modelo de marés Open-Meteo",
    "model_point": "Modelo de marés",
    "station_id": "Estação {id}",
    "loading": "Carregando",
    "no_tides": "Não há previsões de maré para {name}.",
    "load_failed": "Não foi possível carregar as marés para {name}. Tente novamente.",
    "high": "Preamar",
    "low": "Baixa-mar",
    "no_data": "Sem dados de maré",
    "flood_stage": "cota de inundação",
    "highest_on": "máxima {h} em {date}",
    "predicted": "previsão",
    "measured": "medição",
    "modeled": "modelo",
    "makeup_headline": "O que move a maré aqui",
    "makeup_twice": "Duas vezes por dia",
    "makeup_once": "Uma vez por dia",
    "makeup_moon": "A Lua",
    "makeup_sun": "O Sol",
    "makeup_distance": "A distância da Lua",
    "makeup_moon_tilt": "A declinação da Lua",
    "makeup_sun_tilt": "A declinação do Sol",
    "makeup_key_size": "Cada altura é metade do desnível de baixa-mar a preamar devido a essa causa.",
    "makeup_key_gain": "× compara cada altura com a da mesma causa num oceano idealizado.",
    "makeup_key_sea": "A forma e a profundidade do mar mudam a altura atingida aqui.",
    "makeup_key_phases": "lua nova, cheia",
    "makeup_mark_near": "p",
    "makeup_key_near": "Lua mais perto",
    "makeup_key_far": "o mais ao norte, ao sul",
    "makeup_key_equator": "sobre o equador",
}


SUNSHINE = {
    "today": "hoje",
    "in_day": "em {n} dia",
    "in_days": "em {n} dias",
    "day_ago": "há {n} dia",
    "days_ago": "há {n} dias",
    "sky_night": "noite",
    "sky_astronomical": "crepúsculo astronômico",
    "sky_nautical": "crepúsculo náutico",
    "sky_civil": "crepúsculo civil",
    "sky_astronomical_dawn": "crepúsculo astronômico matutino",
    "sky_nautical_dawn": "crepúsculo náutico matutino",
    "sky_civil_dawn": "crepúsculo civil matutino",
    "sky_day": "dia",
    "midnight_sun": "sol da meia-noite",
    "polar_night": "noite polar",
    "solar_noon": "meio-dia solar",
    "sunrise": "nascer do sol",
    "sunset": "pôr do sol",
}


HOURS = {"night": "noite", "in_time": "em {dur}", "koku": "1 koku", "fast": "jejum",
         "midnight": "meia-noite", "iftar": "iftar",
         "candles": "velas", "candle_lighting": "acendimento das velas"}


# The time of day before the count, as in the Japanese, so that "manhã
# cinco" is not read as the clock's "cinco da manhã"
EDO_HOURS = {
    "ake_mutsu": "aurora seis",
    "ake_mutsu_full": "aurora seis, a hora do coelho",
    "asa_itsutsu": "manhã cinco",
    "asa_itsutsu_full": "manhã cinco, a hora do dragão",
    "asa_yotsu": "manhã quatro",
    "asa_yotsu_full": "manhã quatro, a hora da serpente",
    "hiru_kokonotsu": "meio-dia nove",
    "hiru_kokonotsu_full": "meio-dia nove, a hora do cavalo",
    "hiru_yatsu": "dia oito",
    "hiru_yatsu_full": "dia oito, a hora da cabra",
    "yuu_nanatsu": "tarde sete",
    "yuu_nanatsu_full": "tarde sete, a hora do macaco",
    "kure_mutsu": "anoitecer seis",
    "kure_mutsu_full": "anoitecer seis, a hora do galo",
    "yoru_itsutsu": "noite cinco",
    "yoru_itsutsu_full": "noite cinco, a hora do cão",
    "yoru_yotsu": "noite quatro",
    "yoru_yotsu_full": "noite quatro, a hora do porco",
    "yoru_kokonotsu": "meia-noite nove",
    "yoru_kokonotsu_full": "meia-noite nove, a hora do rato",
    "yoru_yatsu": "noite oito",
    "yoru_yatsu_full": "noite oito, a hora do boi",
    "akatsuki_nanatsu": "madrugada sete",
    "akatsuki_nanatsu_full": "madrugada sete, a hora do tigre",
}


MOON = {
    "illuminated": "{pct}% iluminada",
    "age": "dia {age} de {total}",
    "lunar_age": "idade lunar {age} d",
    "up_now": "Visível agora",
    "above_horizon": "{alt}° acima do horizonte",
    "below_horizon": "Abaixo do horizonte",
    "moonrise": "Nascer da lua",
    "moonset": "Pôr da lua",
    "in_days": "em {days} d",
    "begins_at_sunset": "começa ao pôr do sol",
    "in_time": "em {dur}",
    "year_day": "Dia {n} de {total}",
    "week_of_summer": "semana {n} do verão",
    "week_of_winter": "semana {n} do inverno",
    "light_of_moon": "lua crescente",
    "dark_of_moon": "lua minguante",
    "good_for": "Bom para {things}",
    "hold_off": "Adiar {things}",
    "light_good": "semear culturas aéreas, enxertar, transplantar",
    "light_hold": "culturas de raiz",
    "dark_good": "culturas de raiz, podar, capinar",
    "dark_hold": "semear culturas aéreas",
    "solunar_major": "Solunar maior",
    "solunar_minor": "menor",
    "spring_equinox": "Equinócio de primavera",
    "summer_solstice": "Solstício de verão",
    "autumn_equinox": "Equinócio de outono",
    "winter_solstice": "Solstício de inverno",
    "lunar_date": "mês {month}, dia {day}",
    "lunar_date_leap": "mês {month} intercalar, dia {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "mês {month}",
    "thai_waxing": "{month} · dia {day} crescente",
    "thai_waning": "{month} · dia {day} minguante",
    # ZODIAC carries the "do" / "da": "Ano do cavalo"
    "animal_year": "Ano {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra hoje",
    "hijri_date": "{day} de {month} de {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Noruz {year}",
    "hebrew_date": "{day} de {month} de {year}",
    "rosh_chodesh": "Rosh Chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "chinês",
    "japanese": "japonês",
    "korean": "coreano",
    "vietnamese": "vietnamita",
    "thai": "tailandês",
    "hawaiian": "havaiano",
    "samoan": "samoano",
    "chamorro": "chamorro",
    "refaluwasch": "refaluwasch",
    "islamic": "islâmico",
    "hebrew": "hebraico",
    "icelandic": "islandês",
    "almanac": "Old Farmer's Almanac",
    "none": "nenhum",
}


# No Portuguese reference work names the terms.  These are the names
# Xinhua's and People's Daily's Portuguese services use, and Ibrachina's
# list (São Paulo) where they have none; those outlets often give the
# pinyin instead.  Pequeno calor, Pequena neve and Pequena maturação are
# glosses with no Portuguese source.
SOLAR_TERMS = {
    "spring_equinox": "Equinócio de primavera",
    "clear_and_bright": "Claridade pura",
    "grain_rain": "Chuva de grãos",
    "start_of_summer": "Início do verão",
    "grain_buds": "Pequena maturação",
    "grain_in_ear": "Grão na espiga",
    "summer_solstice": "Solstício de verão",
    "minor_heat": "Pequeno calor",
    "major_heat": "Grande calor",
    "start_of_autumn": "Início do outono",
    "end_of_heat": "Fim do calor",
    "white_dew": "Orvalho branco",
    "autumn_equinox": "Equinócio de outono",
    "cold_dew": "Orvalho frio",
    "frosts_descent": "Queda da geada",
    "start_of_winter": "Início do inverno",
    "minor_snow": "Pequena neve",
    "major_snow": "Grande neve",
    "winter_solstice": "Solstício de inverno",
    "minor_cold": "Pequeno frio",
    "major_cold": "Grande frio",
    "start_of_spring": "Início da primavera",
    "rain_water": "Água da chuva",
    "awakening_of_insects": "Despertar dos insetos",
}


# pt.wikipedia's titles where it has them and the Brazilian press's
# otherwise; the Japanese, Korean and Vietnamese festivals keep their own
# names, as in English, and so do the Hùng Kings' and Kitchen Gods' days,
# which have no Portuguese names
LUNAR_FESTIVALS = {
    "chinese_new_year": "Ano-Novo chinês",
    "lantern_festival": "Festival das Lanternas",
    "dragon_boat": "Festival do Barco-Dragão",
    "qixi": "Qixi",
    "mid_autumn": "Festival da Lua",
    "double_ninth": "Festival Chongyang",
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
    "tet_trung_thu": "Festival da Lua",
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
    "source": "Fonte: {site}",
}


# In the form animal_year's slot takes: "Ano do rato"; pt.wikipedia's
# "Zodíaco chinês" names the animals
ZODIAC = {
    "rat": "do rato",
    "ox": "do boi",
    "tiger": "do tigre",
    "rabbit": "do coelho",
    "dragon": "do dragão",
    "snake": "da serpente",
    "horse": "do cavalo",
    "goat": "da cabra",
    "monkey": "do macaco",
    "rooster": "do galo",
    "dog": "do cão",
    "pig": "do porco",
}


# The transliterations Brazil's Muslim communities and press use, with
# the Portuguese Ramadã (pt.wikipedia's own forms, Moarrão to Dulrija,
# are rarely seen outside it)
HIJRI_MONTHS = {
    "muharram": "Muharram",
    "safar": "Safar",
    "rabi_al_awwal": "Rabiʻ al-Awwal",
    "rabi_al_thani": "Rabiʻ al-Thani",
    "jumada_al_ula": "Jumada al-Ula",
    "jumada_al_thani": "Jumada al-Thani",
    "rajab": "Rajab",
    "shaban": "Shaʻban",
    "ramadan": "Ramadã",
    "shawwal": "Shawwal",
    "dhu_al_qadah": "Dhu al-Qaʻdah",
    "dhu_al_hijjah": "Dhu al-Hijjah",
}


HIJRI_OBSERVANCES = {
    "new_year": "Ano-Novo islâmico",
    "ashura": "Ashura",
    "mawlid": "Mawlid",
    "ramadan": "Início do Ramadã",
    "qadr": "Noite do Destino",
    "eid_fitr": "Eid al-Fitr",
    "arafah": "Dia de Arafat",
    "eid_adha": "Festa do Sacrifício",
}


SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Noruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Noite de Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Sol", "moon": "Lua",
    "mercury": "Mercúrio", "venus": "Vênus", "mars": "Marte",
    "jupiter": "Júpiter", "saturn": "Saturno", "uranus": "Urano",
    "neptune": "Netuno",
    "facing": "virado a {dir}",
    "field_of_view": "{deg}° de campo",
    "overhead": "no zênite",
    "planets_none": "nenhum planeta visível",
    "star": "estrela",
    "magnitude": "mag {mag}",
    "search_prompt": "nome ou identificador de catálogo",
    "search_none": "nada com esse nome",
    "rises_at": "{name} nasce às {time} a {dir}",
    "never_rises": "{name} nunca nasce daqui",
    "search_jump": "enter de novo para ir a esse momento",
    "tradition": "tradição",
}


SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "bielorrusso",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "chinês",
    "chinese-modern": "chinês contemporâneo",
    "hawaiian": "havaiano",
    "indian": "védico",
    "japanese": "mansões lunares japonesas",
    "mandar": "Mandar",
    "maori": "maori",
    "mongolian": "mongol",
    "norse": "nórdico",
    "romanian": "romeno",
    "ruelle": "Ruelle",
    "sami": "sami",
    "siberian": "siberiano",
    "tongan": "tonganês",
    "tukano": "Tucano",
    "snt": "ocidental (Sky & Telescope)",
    "rey": "ocidental (H.A.Rey)",
}


# As pt.wikipedia's "Calendário judaico" spells them
HEBREW_MONTHS = {
    "nisan": "Nissan",
    "iyar": "Iyar",
    "sivan": "Sivan",
    "tammuz": "Tamuz",
    "av": "Av",
    "elul": "Elul",
    "tishrei": "Tishrei",
    "cheshvan": "Cheshvan",
    "kislev": "Kislev",
    "tevet": "Tevet",
    "shevat": "Shevat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# pt.wikipedia's titles
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh Hashaná",
    "yom_kippur": "Yom Kipur",
    "sukkot": "Sucot",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simchat Torá",
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simchat Torá",
    "hanukkah": "Chanucá",
    "tu_bishvat": "Tu Bishvat",
    "purim": "Purim",
    "pesach": "Pessach",
    "shavuot": "Shavuot",
    "tisha_bav": "Tishá BeAv",
}


CLI = {
    "or_two": "{first} ou {last}",
    "or_more": "{rest} ou {last}",

    # The usage screen
    "usage_description": ("linecast {version} — o tempo, a luz do sol, a Lua, o céu, as marés, "
                          "o radar e os mapas no terminal"),
    "section_commands": "comandos",
    "section_settings": "configurações (sem valor, mostra o valor atual; com um valor, salva-o)",
    "section_housekeeping": "manutenção",
    "usage_epilog": ("Para uma única execução, uma opção substitui a configuração: --location "
                     "\"São Paulo\" ou 41.88,-87.63, --lang fr, --imperial, --24h. Execute "
                     "qualquer comando com --help para ver as opções."),
    "moon_tonight": "{icon} {name}, {percent} iluminada",
    "blurb_weather": "Condições atuais, curva de temperatura do dia, previsão e alertas",
    "blurb_sunshine": "O arco do sol no céu, do amanhecer ao anoitecer, ou o ano inteiro",
    "blurb_moon": "A Lua como se vê hoje à noite, o nascer e o pôr, e um calendário do mês",
    "blurb_sky": "As estrelas, os planetas e a Via Láctea sobre a sua cabeça, como os veria",
    "blurb_tides": "Marés da estação mais próxima, ou de um modelo global onde não houver",
    "blurb_radar": "Radar meteorológico num mapa, a última hora e a próxima",
    "blurb_maps": "Mapas de ruas, relevo sombreado e rotas",
    "blurb_link": "Cria comandos curtos weather, moon, … junto ao linecast",
    "blurb_doctor": "Onde ficam os arquivos, o que o terminal suporta, quais provedores respondem",
    "blurb_completion": "Script de autocompletar para bash, zsh, fish ou nushell",
    "blurb_location": "Um lugar fixo, em vez daquele que o seu endereço IP sugere",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: a unidade da velocidade do vento, sejam quais forem as outras unidades",
    "blurb_clock": "12 horas ou 24 horas",
    "blurb_week": "{choices}: o dia em que a semana começa na visualização mensal da Lua",
    "blurb_dewpoint": ("{choices}: o ponto de orvalho em uma linha discreta atrás da curva "
                       "horária de temperatura"),
    "blurb_dates": "{choices}, para escrever as datas (solar-hijri é o padrão em persa)",
    "blurb_digits": ("latin (0-9) ou native, para escrever os números (native, ۰-۹, é o padrão "
                     "em persa)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: o calendário tradicional que a Lua segue",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong e mais dezessete, ou none: a "
                      "tradição cujas constelações o céu desenha"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili ou none: as horas "
                    "com que o sunshine conta o dia"),

    # argparse's own words
    "argparse_usage": "uso: ",
    "argparse_options": "opções",
    "argparse_positionals": "argumentos posicionais",
    "argparse_error": "{prog}: erro: {message}",

    "help_flag": "mostra esta mensagem de ajuda e sai",
    "version_flag": "mostra o número de versão do programa e sai",
    "debug_flag": "mostra informações de diagnóstico no stderr",

    "view_epilog": ("Em uma visualização interativa, pressione ? para ver os controles; Esc fecha "
                    "a ajuda."),
    "group_units_clock_language": "unidades, relógio e idioma",
    "group_units_language": "unidades e idioma",
    "group_clock_language": "relógio e idioma",
    "group_language": "idioma",
    "group_icons_colors": "ícones e cores",
    "group_output": "saída",
    "group_other": "outras",

    # The flags most views share
    "location_help": "local como 'lat,lng' ou nome de lugar",
    "celsius_help": "temperaturas em graus Celsius, sejam quais forem as outras unidades",
    "fahrenheit_help": "temperaturas em graus Fahrenheit, sejam quais forem as outras unidades",
    "kn_knots": "kn (nós)",
    "wind_units_help": ("{choices}\nVelocidade do vento nesta unidade, sejam quais forem as outras "
                        "unidades. Padrão: mph com unidades imperiais; com as métricas, m/s nos "
                        "idiomas cujas previsões a usam, senão km/h; 'linecast wind' salva uma"),
    "clock_24_help": "relógio de 24 horas",
    "clock_12_help": "relógio de 12 horas",
    "lang_help": ("{codes}; ou uma variante regional: {variants}\nO idioma em que o linecast "
                  "fala. Padrão: o do terminal; 'linecast language' salva um"),
    "icons_help": ("glifos Nerd Font, emoji padrão ou Unicode simples. Padrão: o que o terminal "
                   "puder mostrar; 'linecast icons' salva um"),
    "classic_colors_help": "uma paleta fixa, em vez de uma adaptada às cores do terminal",
    "print_help": "imprime uma vez, em vez de abrir a visualização interativa",
    "width_help": ("largura da saída em células ou em porcentagem do terminal, p. ex. 80 ou 50% "
                   "(implica --print)"),
    "height_help": ("altura da saída em células ou em porcentagem do terminal, p. ex. 24 ou 50% "
                    "(implica --print)"),
    "oneline_help": "uma única linha, para uma barra de status ou o prompt",
    "prose_help": "imprime a previsão em texto corrido; com --oneline, vem depois dessa linha",
    "json_help": "saída JSON legível por máquina (implica --print)",
    "search_help": "busca um local e sai",

    # Errors in the flags
    "zoom_invalid": "esperava-se um valor em graus acima de 0; recebido {value}",
    "dimension_invalid": ("esperava-se um número positivo de células ou uma porcentagem "
                          "(0 < % <= 100)"),
    "wind_units_invalid": "esperava-se {choices}; recebido {value}",
    "flags_together": "{first} não pode ser combinado com {second}",
    "size_flags_together": ("--width e --height dão o tamanho de uma visualização; não podem ser "
                            "usados com {flags}"),
    "view_flag_refused_today": ("{flag} não tem saída {mode} ({flag} é uma visualização; {mode} "
                                "descreve o dia de hoje)"),
    "view_flag_refused_now": ("{flag} não tem saída {mode} ({flag} é uma visualização; {mode} "
                              "descreve o momento atual)"),

    # weather --help
    "weather_metric_help": "unidades métricas: graus Celsius, km/h (m/s nos idiomas que o usam), mm",
    "weather_imperial_help": "unidades imperiais: graus Fahrenheit, mph, polegadas",
    "weather_temp_range_help": ("a escala do gráfico de temperatura: um ano típico aqui "
                                "(climate), só esta previsão (forecast) ou de -40 a 50 °C "
                                "(world). Padrão: auto, que é climate quando a janela é alta o "
                                "bastante"),
    "weather_no_shading_help": "sem o sombreado de dia e noite atrás do gráfico horário",
    "weather_dewpoint_help": ("o ponto de orvalho em uma linha discreta atrás da curva horária de "
                              "temperatura"),
    "weather_year_help": ("abre na visualização anual: máximas, mínimas e precipitação comparadas "
                          "com os últimos dez anos (v alterna previsão / mês / ano)"),
    "weather_month_help": ("abre nas temperaturas horárias deste mês (as setas mudam de mês; m "
                           "alterna temperatura / desvio)"),
    "weather_month_departure_help": ("abre nos desvios deste mês em relação à média horária de dez "
                                     "anos"),

    # tides --help
    "tides_metric_help": "alturas em metros",
    "tides_imperial_help": "alturas em pés",
    "tides_location_help": ("procura a estação mais próxima de 'lat,lng' ou de um lugar, em vez da "
                            "sua localização"),
    "tides_station_help": "ID ou nome da estação (qualquer provedor)",
    "tides_search_help": "busca uma estação e sai; sem termo de busca, equivale a --nearby",
    "tides_nearby_help": "lista as estações de marés mais próximas e sai",
    "tides_month_help": ("abre na visualização mensal: uma linha com as marés de cada dia (v "
                         "percorre as visualizações)"),
    "tides_year_help": ("abre na visualização anual: amplitudes diárias previstas e extremos "
                        "medidos, onde houver; requer uma fonte com previsões para o ano todo"),
    "tides_makeup_help": ("abre no que move a maré: as suas causas ao longo do mês, do ano e do "
                          "longo ciclo da Lua; requer uma fonte com previsões para o ano todo"),

    # sunshine --help
    "sunshine_no_text_help": "oculta o texto de apoio e mantém o local e o relógio (t alterna)",
    "sunshine_year_help": ("abre na visualização anual: cada dia do ano como uma coluna de céu "
                           "diurno e noturno (v alterna entre as visualizações)"),
    "sunshine_dst_help": ("na visualização anual, mostra as mudanças de horário como degraus, cada "
                          "dia com a sua própria diferença em relação ao UTC (padrão: a de hoje o "
                          "ano todo)"),
    "sunshine_hours_help": ("{choices}\nConta o dia nas horas de uma tradição. Os horários de "
                            "oração por uma convenção ou escola específica, como islamic-mwl, "
                            "estão listados em 'linecast hours --help'. Padrão: as do seu idioma, "
                            "se houver; 'linecast hours' salva uma"),

    # moon --help
    "moon_no_text_help": ("oculta o texto da visualização do disco (t alterna; o calendário não "
                          "muda)"),
    "moon_month_help": ("abre na visualização mensal: um calendário das fases do mês (v alterna "
                        "entre as visualizações)"),
    "moon_calendar_help": ("{choices}\nAcrescenta um calendário tradicional e as suas festas, ou "
                           "o Old Farmer's Almanac. Padrão: o calendário do seu idioma, se houver; "
                           "'linecast calendar' salva um"),
    "moon_week_start_help": ("o dia em que a semana começa na visualização mensal. Padrão: o que "
                             "os calendários do seu país usam; 'linecast week' salva um"),

    # sky --help
    "sky_facing_help": ("para onde olhar: um ponto cardeal (N, NE, E, …) ou um rumo em graus "
                        "(padrão: a Lua se estiver acima do horizonte, senão um planeta "
                        "brilhante, senão o sul)"),
    "sky_at_help": ("abre num objeto do céu pelo nome ou identificador de catálogo (Vega, Júpiter, "
                    "Órion, M31), com zoom para enquadrá-lo"),
    "sky_fov_help": ("quantos graus de céu cabem na largura da tela, de 6 a 236 (padrão 110; + e - "
                     "mudam o zoom na visualização)"),
    "sky_culture_help": ("{choices}\nDesenha as constelações e os nomes de estrelas de outra "
                         "tradição no lugar dos da UAI; c alterna entre elas na visualização. "
                         "Padrão: o céu do seu idioma, se houver; 'linecast culture' salva uma"),

    # radar --help
    "radar_metric_help": ("unidades métricas: graus Celsius, km/h (m/s nos idiomas que o usam), "
                          "quilômetros"),
    "radar_imperial_help": "unidades imperiais: graus Fahrenheit, mph, milhas",
    "radar_zoom_help": "graus de latitude mostrados de cima a baixo (padrão 6)",
    "radar_theme_help": ("{choices}\nA escala de cores em que a chuva e a neve são desenhadas; t "
                         "escolhe uma na visualização. Padrão: terminal, uma escala feita com a "
                         "paleta do seu terminal"),
    "radar_layer_help": ("{choices}\nO que o mapa mostra: a chuva e a neve do radar, ou o mosaico "
                         "horário de nuvens por satélite; S alterna entre eles na visualização. "
                         "Padrão: radar"),
    "radar_layers_help": ("{choices}\nCamadas sobrepostas: a temperatura como uma tonalidade e o "
                          "vento como setas; 1 e 2 ligam e desligam cada uma na visualização. "
                          "Padrão: nenhuma"),
    "radar_source_help": ("librewxr, rainviewer ou iem (NEXRAD, só EUA): uma única fonte para as "
                          "imagens, em vez da escolhida para o local, para comparar o que cada uma "
                          "mostra"),

    # maps --help
    "maps_metric_help": "unidades métricas: quilômetros e metros",
    "maps_imperial_help": "unidades imperiais: milhas e pés",
    "maps_no_text_help": "oculta o cabeçalho e o rodapé (t alterna; f controla os rótulos)",
    "maps_zoom_help": ("graus de latitude mostrados de cima a baixo (padrão 0.05 na visualização "
                       "de ruas, 4 na de relevo)"),
    "maps_view_help": ("street (um mapa de ruas), terrain (o relevo do terreno) ou now: o globo em "
                       "relevo com a luz do dia e as nuvens, girando devagar, sem texto nem "
                       "rótulos (t, f, espaço alternam). Padrão: street"),
    "maps_to_help": "rota até um lugar ou 'lat,lng' a partir da origem",
    "maps_from_help": "rota a partir de um lugar ou 'lat,lng' (padrão: a sua localização)",
    "maps_profile_help": "{choices}: como percorrer a rota (padrão car)",

    # linecast completion --help
    "completion_description": ("Imprime um script de preenchimento automático para o shell, que "
                               "cobre todos os comandos, todas as opções e os nomes curtos"),
    "completion_epilog": ("Bash e zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: salve o script em "
                          "~/.config/nushell/completions e carregue-o com `use` a partir do "
                          "config.nu; ele cobre os nomes curtos que `linecast link` tiver criado "
                          "até então."),
    "completion_shell_help": "bash, zsh, fish ou nu (nushell)",
    "completion_unknown_shell": "linecast completion: shell desconhecido '{shell}'",
    "completion_shells": "Esperava-se um destes: {shells}",

    # linecast link
    "link_description": "Cria (ou remove) os comandos curtos como links para o linecast",
    "link_dir_help": "onde colocar os links (padrão: ao lado do linecast)",
    "link_remove_help": "remove os links que este comando criou",
    "link_in": "em {directory}:",
    "link_linked": "{name}: link para o linecast criado",
    "link_copied": "{name}: cópia do linecast",
    "link_kept": "links já existentes: {names}",
    "link_refused": ("{name}: há outra coisa instalada aqui, deixada intacta (use alias "
                     "{name}='linecast {name}' em vez disso)"),
    "link_not_on_path": "{directory} não está no seu PATH.",
    "link_removed": "removidos: {names}",
    "link_none_removed": "nada para remover",
    "link_not_ours": "{name}: não é um link para o linecast, deixado intacto",
    "link_no_binary": ("linecast link precisa do executável linecast instalado; execute-o como "
                       "`linecast link`, não via python -m."),
    "link_not_a_directory": "{directory} não é um diretório.",
    "link_cannot_write": ("Não é possível escrever em {directory}: {reason}. --dir coloca os links "
                          "num diretório seu que esteja no PATH, como ~/.local/bin."),

    # Errors a command ends with
    "unknown_command": "linecast: comando desconhecido '{command}'",
    "did_you_mean": "Você quis dizer '{command}'?",
    "run_help": "Execute 'linecast --help' para ver o uso.",
    "place_not_found": "Nenhum local corresponde a \"{query}\".",
    "place_off_planet": ("\"{query}\" não está no planeta: a latitude vai de -90 a 90, e a "
                         "longitude de -180 a 180."),
    "search_failed": "A busca falhou: {error}",
    "location_unknown": "Não foi possível determinar o local.",
    "weather_unavailable": "Não foi possível obter os dados meteorológicos.",
    "search_usage_flag": "Uso: {prog} --location LAT,LNG",
    "search_usage_or": " ou: linecast location set LAT,LNG",
    "search_usage": "Uso: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: perfil inválido '{profile}' — escolha {choices}",
    "maps_geocoder_unreachable": "maps: não foi possível contatar um geocodificador para {flag}",
    "radar_unknown_theme": "Tema de radar desconhecido \"{theme}\". Temas: {themes}.",
    "radar_unknown_layers": "Camada de radar desconhecida em \"{layers}\". Camadas: temp, wind.",
    "radar_unknown_layer": "Camada de radar desconhecida. Camadas: radar, satellite.",
    "radar_unknown_source": "Fonte de radar desconhecida. Fontes: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "não é uma direção: {text}",
    "sky_not_found": "nada no céu se chama {name}",
    "sky_not_found_near": "nada no céu se chama {name}; você quis dizer {near}?",
    "tides_no_station_matching": ("Nenhuma estação corresponde a \"{query}\". Experimente "
                                  "`linecast tides --nearby` para listar as estações mais "
                                  "próximas."),
    "tides_location_unknown": "Não foi possível determinar o local para procurar uma estação de marés.",
    "tides_no_station": ("Nenhuma estação de marés a menos de 100 milhas náuticas, e o modelo "
                         "global de marés não cobre esta área (longe da costa?)."),
    "tides_no_station_try": ("Experimente `linecast tides --nearby` para listar as estações mais "
                             "próximas, ou `linecast tides --station <id ou nome>`."),
    "tides_tidecheck_hint": ("Para cobrir mais estações, defina LINECAST_TIDECHECK_KEY (gratuito "
                             "em tidecheck.com)."),
    "tides_view_unavailable": ("{flag} não está disponível para {station}: esta fonte não tem "
                               "previsões para o ano todo; experimente --month"),
    "tides_nearest": "Estações de marés mais próximas:",
    "tides_more_stations": "... e mais {n}",
    "tides_station_hint": "Use `linecast tides --station <id ou nome>` para ver uma.",
    "tidecheck_used": "TideCheck: {used} de {limit} solicitações gratuitas usadas hoje (UTC)",
    "tidecheck_spent": ("TideCheck: as {limit} solicitações gratuitas de hoje já foram usadas "
                        "(UTC); só resultados em cache até a renovação"),
    "tidecheck_sent": "TideCheck: {used} solicitações enviadas hoje (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} solicitação enviada hoje (UTC)",

    # doctor --help
    "doctor_description": ("Mostra onde o linecast guarda os seus arquivos, o que ele vê do "
                           "terminal e quais provedores respondem"),
    "doctor_offline_help": "pula as consultas aos provedores",
    "doctor_json_help": "o mesmo relatório como um objeto JSON, para relatórios de erros",

    # The settings commands
    "setting_fixed": "fixo",
    "setting_overridden": "A configuração salva ({saved}) é substituída por {source}.",
    "setting_run_to_fix": "Execute {commands} para fixá-la.",
    "setting_run_to_fix_one": "Execute {commands} para fixar uma opção.",
    "setting_run_auto_default": "Execute '{command}' para voltar ao padrão.",
    "setting_run_auto_again": "Execute '{command}' para voltar a seguir o idioma.",
    "setting_run_auto_instead": "Execute '{command}' para seguir o idioma em vez disso.",
    "setting_help_show": "mostra a configuração atual de {name} (padrão)",
    "setting_help_auto_language": "apaga a configuração salva e segue o idioma",
    "config_unsaved": "Não foi possível salvar as configurações em {path}: {reason}",
    "config_unreadable": ("não foi possível lê-lo ({error}); corrija-o ou remova-o e tente "
                          "novamente"),
    "config_not_object": "não contém um objeto JSON; corrija-o ou remova-o e tente novamente",

    # linecast location
    "location_description": "Mostra ou define um local fixo que substitui a geolocalização por IP",
    "location_help_set": "salva um local fixo",
    "location_help_place": "nome de lugar ou 'lat,lng'",
    "location_help_auto": "apaga o local fixo e usa a geolocalização por IP",
    "location_help_search": "lista os lugares que correspondem a uma busca",
    "location_help_query": "parte do nome de um lugar",
    "location_auto_tag": "auto (geolocalização por IP)",
    "location_run_auto": "Execute 'linecast location auto' para voltar à geolocalização por IP.",
    "location_set": "Local definido como {label} ({latlng})",
    "location_auto": "Local definido como auto (geolocalização por IP)",

    # linecast language
    "language_description": "Mostra ou define o idioma em que o linecast fala",
    "language_help_action": ("mostra o idioma atual (padrão), salva um código de idioma, ou auto "
                             "para seguir o idioma do terminal"),
    "language_epilog": ("Idiomas: {codes}; as variantes regionais: {variants}. O nome de um locale "
                        "também funciona (zh-TW é zh-Hant, pt_BR é pt), e outro código de duas "
                        "letras é mantido para os provedores que publicam nesse idioma (os alertas "
                        "da Índia, por exemplo), enquanto o resto fica em inglês."),
    "language_invalid": "'{value}' não é um código de idioma; escolha entre {codes}",
    "language_unspoken": ("não é um idioma do linecast, então inglês, exceto onde um provedor o "
                          "oferecer"),
    "language_default": "padrão",
    "language_pick": "Execute 'linecast language <code>' para escolher um destes:",
    "language_variants": "ou uma variante regional:",
    "language_run_auto": "Execute 'linecast language auto' para seguir o idioma do terminal.",
    "language_set": "Idioma definido como {code} ({name})",
    "language_auto_locale": "Idioma definido como auto ({code} {name}, a partir de {source})",
    "language_auto_english": "Idioma definido como auto (inglês)",

    # linecast units
    "units_description": "Mostra ou define as unidades de medida preferidas",
    "units_help_metric": "graus Celsius, km/h (m/s em alguns idiomas), mm e metros em toda parte",
    "units_help_imperial": "graus Fahrenheit, mph, polegadas e pés em toda parte",
    "units_help_auto": "apaga as unidades salvas e usa as do seu país",
    "units_auto_unknown": "auto: país desconhecido, portanto metric",
    "units_set_metric": "Unidades definidas como metric (graus Celsius, km/h ou m/s, mm, metros)",
    "units_set_imperial": "Unidades definidas como imperial (graus Fahrenheit, mph, polegadas, pés)",
    "units_auto": "Unidades definidas como auto (métricas; imperiais nos EUA)",

    # linecast wind
    "wind_description": "Mostra ou define a unidade da velocidade do vento em weather e radar",
    "wind_help_kmh": "quilômetros por hora, sejam quais forem as outras unidades",
    "wind_help_ms": "metros por segundo, sejam quais forem as outras unidades",
    "wind_help_mph": "milhas por hora, sejam quais forem as outras unidades",
    "wind_help_kn": "nós, sejam quais forem as outras unidades",
    "wind_help_auto": "apaga a unidade de vento salva e segue as unidades e o idioma",
    "wind_auto_tag": "auto: unidades {units}, {code}",
    "wind_set": "Velocidade do vento definida como {unit}",
    "wind_auto": "Velocidade do vento definida como auto (segue as unidades e o idioma)",

    # linecast clock
    "clock_description": "Mostra ou define o formato de hora preferido (12 ou 24 horas)",
    "clock_help_12": "relógio de 12 horas em toda parte",
    "clock_help_24": "relógio de 24 horas em toda parte",
    "clock_help_auto": "apaga o relógio salvo e usa o do seu país",
    "clock_value": "{n} horas",
    "clock_auto_unknown": "auto: país desconhecido, portanto 24 horas",
    "clock_set": "Relógio definido como {n} horas",
    "clock_auto": "Relógio definido como auto (segue o país)",

    # linecast week
    "week_description": ("Mostra ou define o dia em que a semana começa na visualização mensal da "
                         "Lua"),
    "week_help_monday": "a semana começa na segunda-feira em toda parte",
    "week_help_sunday": "a semana começa no domingo em toda parte",
    "week_help_saturday": "a semana começa no sábado em toda parte",
    "week_help_auto": "apaga a semana salva e usa a do seu país",
    "week_auto_unknown": "auto: país desconhecido, portanto monday",
    "week_set": "Início da semana definido como {week}",
    "week_auto": "Início da semana definido como auto (segue o país)",

    "dewpoint_description": ("Mostra ou define se o gráfico horário traz a linha do ponto de "
                             "orvalho"),
    "dewpoint_help_off": "sem a linha do ponto de orvalho no gráfico horário",
    "dewpoint_help_on": ("o ponto de orvalho em uma linha discreta atrás da curva horária de "
                         "temperatura"),
    "dewpoint_help_auto": "apaga o valor salvo (off por padrão)",
    "dewpoint_set": "Linha do ponto de orvalho definida como {value}",
    "dewpoint_auto": "Linha do ponto de orvalho definida como auto (off por padrão)",

    # linecast dates
    "dates_description": "Mostra ou define o calendário em que as datas são escritas",
    "dates_help_gregorian": "datas gregorianas em todos os idiomas",
    "dates_help_solar_hijri": "datas do calendário persa, o civil do Irã, em todos os idiomas",
    "dates_auto_tag": "auto: solar-hijri com --lang fa, gregorian nos demais casos",
    "dates_set": "Datas definidas no calendário {choice} em todos os idiomas",
    "dates_auto": "Datas definidas como auto (solar-hijri com --lang fa, gregorian nos demais casos)",

    # linecast digits
    "digits_description": "Mostra ou define os algarismos em que os números são escritos",
    "digits_help_latin": "0-9 em todos os idiomas",
    "digits_help_native": ("os algarismos próprios do idioma (۰-۹ em persa); os idiomas sem "
                           "algarismos próprios não mudam"),
    "digits_auto_tag": "auto: os algarismos próprios do idioma onde existirem, senão 0-9",
    "digits_set_latin": "Algarismos definidos como 0-9 em todos os idiomas",
    "digits_set_native": "Algarismos definidos como os de cada idioma, onde existirem",
    "digits_auto": ("Algarismos definidos como auto (os próprios do idioma onde existirem, senão "
                    "0-9)"),

    # linecast icons
    "icons_description": "Mostra ou define o conjunto de ícones preferido",
    "icons_help_nerd": "glifos Nerd Font em toda parte (a sua fonte precisa ser uma Nerd Font)",
    "icons_help_emoji": "emoji padrão em toda parte",
    "icons_help_plain": "Unicode simples em toda parte",
    "icons_help_auto": "apaga os ícones salvos e os detecta pelo terminal",
    "icons_detected": "Detectado pelo terminal; a saída redirecionada é sempre plain.",
    "icons_set_nerd": "Ícones definidos como nerd (glifos Nerd Font)",
    "icons_set_emoji": "Ícones definidos como emoji (emoji padrão)",
    "icons_set_plain": "Ícones definidos como plain (Unicode simples)",
    "icons_auto": "Ícones definidos como auto (detectados pelo terminal)",

    # linecast calendar
    "calendar_description": "Mostra ou define o calendário tradicional que a Lua segue",
    "calendar_help_chinese": "农历 — meses que começam na lua nova em UTC+8",
    "calendar_help_japanese": "旧暦 — as mesmas regras em UTC+9",
    "calendar_help_korean": "음력 — as mesmas regras em UTC+9",
    "calendar_help_vietnamese": "âm lịch — as mesmas regras em UTC+7",
    "calendar_help_thai": "จันทรคติไทย — a aritmética Suriyayart, com os วันพระ e as festas",
    "calendar_help_hawaiian": ("Kaulana Mahina — noites contadas a partir da primeira lua "
                               "crescente visível sobre Hawaiʻi"),
    "calendar_help_samoan": ("Samoa Americana — noites contadas a partir da primeira lua "
                             "crescente visível sobre Pago Pago"),
    "calendar_help_chamorro": ("Guam — noites contadas a partir da primeira lua crescente visível "
                               "sobre Hagåtña"),
    "calendar_help_refaluwasch": ("CNMI — as mesmas noites, com os nomes em chamorro e em "
                                  "refaluwasch juntos"),
    "calendar_help_islamic": ("Umm al-Qura — a data islâmica pela regra civil da Arábia Saudita, "
                              "com o Ramadã, o Eid al-Fitr, a Festa do Sacrifício e as demais "
                              "celebrações"),
    "calendar_help_hebrew": ("Hebraico — a data pelo calendário fixo, com Rosh Hashaná, Pessach e "
                             "as demais festas"),
    "calendar_help_icelandic": ("Misseristal — as semanas de verão e de inverno do antigo "
                                "calendário islandês, os seus meses de Harpa a Einmánuður, e os "
                                "seus dias e luas com nome"),
    "calendar_help_almanac": ("Old Farmer's Almanac — jardinagem segundo a Lua e os períodos "
                              "solunares"),
    "calendar_help_none": "sem linhas de calendário, seja qual for o idioma",
    "calendar_help_auto": "apaga o calendário salvo e segue o idioma",
    "calendar_natural": ("chinese com --lang zh, japanese com ja, korean com ko, vietnamese com vi, "
                         "thai com th, islamic com fa, ar ou ur, hebrew com he, icelandic com is; none "
                         "nos demais casos"),
    "calendar_set_none": "Calendário desativado; o painel da Lua mostra só as linhas da fase",
    "calendar_set_lunisolar": ("Calendário definido como {choice}: a Lua mostra a data lunar, o "
                               "termo solar e a próxima festa em todos os idiomas"),
    "calendar_set_hawaiian": ("Calendário definido como {choice}: a Lua dá nome a cada noite (o pō "
                              "mahina, o seu anahulu e o seu conselho) em todos os idiomas"),
    "calendar_set_samoan": ("Calendário definido como {choice}: a Lua dá nome a cada noite pelo "
                            "calendário lunar da Samoa Americana (de Masina Fou a Masina Maunā) em "
                            "todos os idiomas"),
    "calendar_set_chamorro": ("Calendário definido como {choice}: a Lua dá nome a cada noite pelo "
                              "calendário lunar de Guam (de Sinahen Håcha a Sinahi) em todos os "
                              "idiomas"),
    "calendar_set_refaluwasch": ("Calendário definido como {choice}: a Lua dá nome a cada noite "
                                 "pelo calendário lunar das CNMI, com o nome em chamorro e o nome "
                                 "em refaluwasch ao lado, em todos os idiomas"),
    "calendar_set_islamic": ("Calendário definido como {choice}: a Lua mostra a data islâmica pelo "
                             "calendário Umm al-Qura, o mês seguinte e a próxima celebração em "
                             "todos os idiomas"),
    "calendar_set_hebrew": ("Calendário definido como {choice}: a Lua mostra a data hebraica, o mês "
                            "seguinte e a próxima festa em todos os idiomas"),
    "calendar_set_icelandic": ("Calendário definido como {choice}: a Lua mostra a semana de verão "
                               "ou de inverno, o mês, e os dias e luas com nome do antigo "
                               "calendário islandês em todos os idiomas"),
    "calendar_set_thai": ("Calendário definido como {choice}: a Lua mostra a data lunar, o próximo "
                          "วันพระ e a próxima festa em todos os idiomas"),
    "calendar_set_almanac": ("Calendário definido como {choice}: a Lua mostra a regra de jardinagem "
                             "do Old Farmer's Almanac e os períodos solunares do dia em todos os "
                             "idiomas"),
    "calendar_auto": ("Calendário definido como auto (chinese com --lang zh, japanese com ja, "
                      "korean com ko, vietnamese com vi, thai com th, islamic com fa, ar ou ur, hebrew "
                      "com he, icelandic com is; none nos demais casos)"),

    # linecast hours
    "hours_description": "Mostra ou define o sistema de horas com que o sunshine conta o dia",
    "hours_help_halachic": ("os zmanim segundo o Gr\"a: do nascer ao pôr do sol em doze partes, "
                            "com as marcas do dia"),
    "hours_help_halachic_mga": ("os zmanim segundo o Magen Avraham: de alot a tzeit, setenta e dois "
                                "minutos de cada lado"),
    "hours_help_roman": "doze horae de dia, quatro vigiliae de noite",
    "hours_help_japanese": "不定時法 — seis koku de dia e seis de noite, pelos sinos de Edo",
    "hours_help_islamic": ("os horários de oração, de Fajr a Isha, pela convenção do país, e o "
                           "jejum no Ramadã"),
    "hours_help_islamic_hanafi": "o mesmo, com o Asr da escola Hanafi",
    "hours_help_islamic_shafii": "o mesmo, com o Asr da escola Shafi'i",
    "hours_help_method": "a convenção de {name}",
    "hours_help_swahili": ("a hora suaíli: saa 1 asubuhi às sete, saa 1 usiku às sete da noite"),
    "hours_help_none": "sem horas, seja qual for o idioma",
    "hours_help_auto": "apaga as horas salvas e segue o idioma",
    "hours_natural": "swahili com --lang sw, senão none",
    "hours_run_to_choose": "Execute {commands} para contar o dia num deles.",
    "hours_run_auto": "Execute '{command}' para apagar a configuração.",
    "hours_set_none": "Horas desativadas; o sunshine mantém o relógio civil",
    "hours_set_halachic": ("Horas definidas como {choice}: o sunshine conta o dia nos zmanim "
                           "segundo o Gr\"a: doze horas do nascer ao pôr do sol, e as marcas do "
                           "dia de alot a tzeit"),
    "hours_set_halachic_mga": ("Horas definidas como {choice}: o sunshine conta o dia nos zmanim "
                               "segundo o Magen Avraham: doze horas de alot a tzeit, setenta e "
                               "dois minutos de cada lado do sol"),
    "hours_set_roman": ("Horas definidas como {choice}: o sunshine conta o dia nas doze horae do "
                        "dia e nas quatro vigiliae da noite"),
    "hours_set_japanese": ("Horas definidas como {choice}: o sunshine conta o dia nos seis koku do "
                           "dia e da noite, de 明六つ a 暮六つ, como os sinos de Edo os "
                           "tocavam"),
    "hours_set_islamic": ("Horas definidas como {choice}: o sunshine conta o dia nos horários de "
                          "oração, de Fajr a Isha, pela convenção do país, e o jejum no Ramadã"),
    "hours_set_swahili": ("Horas definidas como {choice}: o sunshine conta o dia na hora suaíli: "
                          "doze horas a partir das seis da manhã e doze a partir das seis da "
                          "tarde, saa 1 asubuhi às sete"),
    "hours_set_islamic_hanafi": ("Horas definidas como {choice}: o sunshine conta o dia nos "
                                 "horários de oração com o Asr mais tardio da escola Hanafi"),
    "hours_set_islamic_shafii": ("Horas definidas como {choice}: o sunshine conta o dia nos "
                                 "horários de oração com o Asr da escola Shafi'i, seja qual for o "
                                 "país"),
    "hours_set_method": ("Horas definidas como {choice}: o sunshine conta o dia nos horários de "
                         "oração pela convenção de {name}, seja qual for o país"),
    "hours_auto": "Horas definidas como auto (swahili com --lang sw, senão none)",

    # linecast culture
    "culture_description": ("Mostra ou define a tradição do céu que o comando sky desenha: as "
                            "constelações e os nomes de estrelas que ele usa"),
    "culture_help_none": "o céu da UAI, seja qual for o idioma",
    "culture_help_auto": "apaga a tradição salva e segue o idioma",
    "culture_natural": "chinese com --lang zh; senão, o céu da UAI",
    "culture_run_to_fix": ("Execute 'linecast culture NAME' para fixar uma; 'linecast culture "
                           "--help' lista todas."),
    "culture_set_none": "Tradição desativada; o céu mantém as constelações e os nomes da UAI",
    "culture_set": ("Tradição definida como {choice}: o céu desenha em todos os idiomas as "
                    "constelações e os nomes de estrelas desta tradição: {title}"),
    "culture_auto": "Tradição definida como auto (chinese com --lang zh; senão, o céu da UAI)",
}


DOCTOR = {
    "paths": "caminhos",
    "terminal": "terminal",
    "preferences": "preferências",
    "environment": "ambiente",
    "providers": "provedores",
    "version": "versão",
    "platform": "plataforma",
    "install": "instalação",
    "settings": "configurações",
    "cache": "cache",
    "map_tiles": "blocos do mapa",
    "color": "cor",
    "size": "tamanho",
    "icons": "ícones",
    "glyph_check": "teste de glifos",
    "glyph_width": "largura dos glifos",
    "theme": "tema",
    "right_to_left": "direita para esquerda",
    "script_check": "teste de escrita",
    "units": "unidades",
    "wind": "vento",
    "clock": "relógio",
    "dewpoint": "ponto de orvalho",
    "week": "semana",
    "dates": "datas",
    "digits": "algarismos",
    "location": "local",
    "language": "idioma",
    "calendar": "calendário",
    "culture": "tradição",
    "hours": "horas",
    "install_temporary": "temporária (get.sh); `pip install linecast` para mantê-la",
    "settings_exists": "existe; {keys}",
    "settings_ignored": "{name} (ignorado)",
    "settings_no_keys": "sem chaves",
    "not_created": "ainda não criado",
    "cache_exists": "existe; {count} arquivos, {size}",
    "cache_exists_one": "existe; {count} arquivo, {size}",
    "more_than": "mais de {count}",
    "cache_writable": "com permissão de escrita",
    "cache_not_writable": "SEM permissão de escrita ({reason})",
    "map_tiles_size": "{size} disso (limite {cap}, limpo quando maps inicia)",
    "cache_legacy": ("o local antigo; ~/Library/Caches/linecast assume o lugar dele quando este "
                     "for removido"),
    "size_unknown": "desconhecido (não é um terminal)",
    "unset": "não definida",
    # Agrees with the row's "local"
    "set": "definido",
    "not_tty": "stdout não é um tty",
    "theme_classic": "paleta fixa (--classic-colors)",
    "theme_probed": "paleta do terminal (consultada)",
    "theme_not_tty": "paleta fixa (não consultada: stdout não é um tty)",
    "theme_no_answer": "paleta fixa (o terminal não respondeu à consulta)",
    "theme_tmux": "dentro do {name}; o repasse da paleta do terminal requer tmux 3.6 ou mais recente",
    "icons_nerd": "nerd font (este terminal inclui os glifos)",
    "icons_emoji": ("emoji (terminal interativo; execute 'linecast icons nerd' se a sua fonte for "
                    "uma Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout não é um tty)",
    "icons_plain_console": ("plain (não se sabe se este console mostra emoji; 'linecast icons' "
                            "escolhe um conjunto)"),
    "glyphs_measured": "respostas deste terminal",
    "glyphs_assumed": "presumido; o terminal não respondeu à consulta",
    "bidi_off": "sem ordenação (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("o terminal (LINECAST_BIDI=terminal) ordena cada parte e junta as "
                          "letras, onde o linecast a posiciona"),
    "bidi_terminal_known": ("{terminal} ordena cada parte e junta as letras, onde o linecast a "
                            "posiciona"),
    "bidi_misplaces": ("{terminal} desenha muito à direita o que vem depois de texto da direita "
                       "para a esquerda, e o linecast não consegue corrigir isso: para persa, "
                       "árabe ou hebraico, use outro terminal"),
    "bidi_reads_backwards": ("se o persa, o árabe ou o hebraico aparecerem de trás para frente, a "
                             "renderização bidi do próprio terminal está desligada: defina "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("o linecast ordena e junta as letras, e pede ao terminal que as desenhe tal "
                      "como são enviadas"),
    "bidi_tmux": ("dentro do tmux, o pedido só chega ao terminal externo com 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "marés {units} ({source})",
    "location_auto": "auto (geolocalização por IP)",
    "nothing_set": "nada definido",
    "providers_skipped": "ignorado (--offline)",
}
