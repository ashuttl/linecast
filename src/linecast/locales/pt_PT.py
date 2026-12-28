"""European Portuguese: only the words that differ from pt.py.

A key left out here reads as in Portuguese, then English.
"""


LANGUAGE_NAME = "Português europeu"


HELP = {
    "settings": "definições",
    "save_settings": "Guardar alterações",
    "unsaved": "não guardado",
    "saved": "guardado",
    "settings_saved": "Guardado como predefinição.",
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
               # After a freeze, whose sentence may have said 'with' already
               "with_gusts_freeze": "{sentence} e rajadas até {speed}",
               "this_evening": "ao fim da tarde",
               "this_evening_by": "ao fim da tarde",
               "then_later_morning": "a meio da manhã",
               "then_later_afternoon": "a meio da tarde",
               # Portugal's "a terminar" where Brazil says "terminando"
               "starting_ending": "{sentence}, a terminar {time}",
               "loading": "A carregar",
               "month_loading": "A carregar o histórico horário…",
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
             "hint": "espaço reproduzir/pausar · deslocar/←→ passo · +/- zoom · arrastar para mover / wasd · 1 temp · 2 vento · c tema · v satélite · q sair",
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
            "sun_over": "sol no zénite: {place}",
            "dir_wait": "a calcular…",
}


TIDES = {
             "high": "Preia-mar",
             "highest_on": "máxima {h} a {date}",
             "makeup_key_size": "Cada altura é metade do desnível de baixa-mar a preia-mar devido a essa causa.",
             "makeup_key_far": "o mais a norte, a sul",
             "loading": "A carregar",
}


SUNSHINE = {
                "sky_astronomical": "crepúsculo astronómico",
                "sky_astronomical_dawn": "crepúsculo astronómico matutino",
}


MOON = {
            "dark_good": "culturas de raiz, podar, mondar",
}


HIJRI_MONTHS = {
    "ramadan": "Ramadão",
}


HIJRI_OBSERVANCES = {
    "ramadan": "Início do Ramadão",
}


SKY = {
           "venus": "Vénus",
           "neptune": "Neptuno",
           "overhead": "no zénite",
}


# Portugal's words: guardar, predefinição, definições, vista, fornecedor,
# ficheiro, ecrã, pesquisar, ligação, percentagem, "em toda a parte"
CLI = {
    "section_settings": "definições (sem valor, mostra o valor atual; com um valor, guarda-o)",
    "usage_epilog": ("Para uma única execução, uma opção substitui a definição: --location "
                     "\"Lisboa\" ou 41.88,-87.63, --lang fr, --imperial, --24h. Execute qualquer "
                     "comando com --help para ver as opções."),
    "blurb_sky": "As estrelas, os planetas e a Via Láctea por cima de si, tal como os veria",
    "blurb_doctor": "Onde ficam os ficheiros, o que o terminal suporta, que fornecedores respondem",
    "blurb_dewpoint": ("{choices}: o ponto de orvalho numa linha discreta atrás da curva horária "
                       "de temperatura"),
    "blurb_week": "{choices}: o dia em que a semana começa na vista mensal da Lua",
    "weather_dewpoint_help": ("o ponto de orvalho numa linha discreta atrás da curva horária de "
                              "temperatura"),
    "dewpoint_help_on": ("o ponto de orvalho numa linha discreta atrás da curva horária de "
                         "temperatura"),
    "dewpoint_help_auto": "apaga o valor guardado (off por predefinição)",
    "dewpoint_auto": "Linha do ponto de orvalho definida como auto (off por predefinição)",
    "blurb_dates": "{choices}, para escrever as datas (solar-hijri é a predefinição em persa)",
    "blurb_digits": ("latin (0-9) ou native, para escrever os números (native, ۰-۹, é a "
                     "predefinição em persa)"),
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong e mais dezassete, ou none: a "
                      "tradição cujas constelações o céu desenha"),
    "view_epilog": "Numa vista interativa, prima ? para ver os controlos; Esc fecha a ajuda.",
    "wind_units_help": ("{choices}\nVelocidade do vento nesta unidade, sejam quais forem as outras "
                        "unidades. Predefinição: mph com unidades imperiais; com as métricas, m/s "
                        "nos idiomas cujas previsões a usam, senão km/h; 'linecast wind' guarda "
                        "uma"),
    "lang_help": ("{codes}; ou uma variante regional: {variants}\nO idioma em que o linecast "
                  "fala. Predefinição: o do terminal; 'linecast language' guarda um"),
    "icons_help": ("glifos Nerd Font, emoji padrão ou Unicode simples. Predefinição: o que o "
                   "terminal puder mostrar; 'linecast icons' guarda um"),
    "print_help": "imprime uma vez, em vez de abrir a vista interativa",
    "width_help": ("largura da saída em células ou em percentagem do terminal, p. ex. 80 ou 50% "
                   "(implica --print)"),
    "height_help": ("altura da saída em células ou em percentagem do terminal, p. ex. 24 ou 50% "
                    "(implica --print)"),
    "oneline_help": "uma única linha, para uma barra de estado ou o prompt",
    "search_help": "pesquisa um local e sai",
    "dimension_invalid": ("esperava-se um número positivo de células ou uma percentagem "
                          "(0 < % <= 100)"),
    "size_flags_together": ("--width e --height dão o tamanho de uma vista; não podem ser usados "
                            "com {flags}"),
    "view_flag_refused_today": ("{flag} não tem saída {mode} ({flag} é uma vista; {mode} descreve "
                                "o dia de hoje)"),
    "view_flag_refused_now": ("{flag} não tem saída {mode} ({flag} é uma vista; {mode} descreve o "
                              "momento atual)"),
    "weather_temp_range_help": ("a escala do gráfico de temperatura: um ano típico aqui "
                                "(climate), só esta previsão (forecast) ou de -40 a 50 °C "
                                "(world). Predefinição: auto, que é climate quando a janela é "
                                "alta o suficiente"),
    "weather_year_help": ("abre na vista anual: máximas, mínimas e precipitação comparadas com os "
                          "últimos dez anos (v alterna previsão / mês / ano)"),
    "tides_station_help": "ID ou nome da estação (qualquer fornecedor)",
    "tides_search_help": "pesquisa uma estação e sai; sem termo de pesquisa, equivale a --nearby",
    "tides_month_help": ("abre na vista mensal: uma linha com as marés de cada dia (v percorre as "
                         "vistas)"),
    "tides_year_help": ("abre na vista anual: amplitudes diárias previstas e extremos medidos, onde "
                        "houver; requer uma fonte com previsões para o ano todo"),
    "sunshine_year_help": ("abre na vista anual: cada dia do ano como uma coluna de céu diurno e "
                           "noturno (v alterna entre as vistas)"),
    "sunshine_dst_help": ("na vista anual, mostra as mudanças da hora como degraus, cada dia com a "
                          "sua própria diferença em relação ao UTC (predefinição: a de hoje o ano "
                          "todo)"),
    "sunshine_hours_help": ("{choices}\nConta o dia nas horas de uma tradição. Os horários de "
                            "oração por uma convenção ou escola específica, como islamic-mwl, "
                            "estão listados em 'linecast hours --help'. Predefinição: as do seu "
                            "idioma, se houver; 'linecast hours' guarda uma"),
    "moon_no_text_help": "oculta o texto da vista do disco (t alterna; o calendário não muda)",
    "moon_month_help": ("abre na vista mensal: um calendário das fases do mês (v alterna entre as "
                        "vistas)"),
    "moon_calendar_help": ("{choices}\nAcrescenta um calendário tradicional e as suas festas, ou "
                           "o Old Farmer's Almanac. Predefinição: o calendário do seu idioma, se "
                           "houver; 'linecast calendar' guarda um"),
    "moon_week_start_help": ("o dia em que a semana começa na vista mensal. Predefinição: o que os "
                             "calendários do seu país usam; 'linecast week' guarda um"),
    "sky_facing_help": ("para onde olhar: um ponto cardeal (N, NE, E, …) ou um rumo em graus "
                        "(predefinição: a Lua se estiver acima do horizonte, senão um planeta "
                        "brilhante, senão o sul)"),
    "sky_at_help": ("abre num objeto do céu pelo nome ou identificador de catálogo (Vega, Júpiter, "
                    "Orionte, M31), com zoom para o enquadrar"),
    "sky_fov_help": ("quantos graus de céu cabem na largura do ecrã, de 6 a 236 (predefinição 110; "
                     "+ e - mudam o zoom na vista)"),
    "sky_culture_help": ("{choices}\nDesenha as constelações e os nomes de estrelas de outra "
                         "tradição no lugar dos da UAI; c alterna entre elas na vista. "
                         "Predefinição: o céu do seu idioma, se houver; 'linecast culture' guarda "
                         "uma"),
    "radar_metric_help": ("unidades métricas: graus Celsius, km/h (m/s nos idiomas que o usam), "
                          "quilómetros"),
    "radar_zoom_help": "graus de latitude mostrados de cima a baixo (predefinição 6)",
    "radar_theme_help": ("{choices}\nA escala de cores em que a chuva e a neve são desenhadas; t "
                         "escolhe uma na vista. Predefinição: terminal, uma escala feita com a "
                         "paleta do seu terminal"),
    "radar_layer_help": ("{choices}\nO que o mapa mostra: a chuva e a neve do radar, ou o mosaico "
                         "horário de nuvens por satélite; S alterna entre eles na vista. "
                         "Predefinição: radar"),
    "radar_layers_help": ("{choices}\nCamadas sobrepostas: a temperatura como uma tonalidade e o "
                          "vento como setas; 1 e 2 ligam e desligam cada uma na vista. "
                          "Predefinição: nenhuma"),
    "maps_metric_help": "unidades métricas: quilómetros e metros",
    "maps_zoom_help": ("graus de latitude mostrados de cima a baixo (predefinição 0.05 na vista de "
                       "ruas, 4 na de relevo)"),
    "maps_view_help": ("street (um mapa de ruas), terrain (o relevo do terreno) ou now: o globo em "
                       "relevo com a luz do dia e as nuvens, a rodar devagar, sem texto nem "
                       "rótulos (t, f, espaço alternam). Predefinição: street"),
    "maps_from_help": "rota a partir de um lugar ou 'lat,lng' (predefinição: a sua localização)",
    "maps_profile_help": "{choices}: como percorrer a rota (predefinição car)",
    "completion_epilog": ("Bash e zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: guarde o script em "
                          "~/.config/nushell/completions e carregue-o com `use` a partir do "
                          "config.nu; ele cobre os nomes curtos que `linecast link` tiver criado "
                          "até então."),
    "link_description": "Cria (ou remove) os comandos curtos como ligações ao linecast",
    "link_dir_help": "onde colocar as ligações (predefinição: ao lado do linecast)",
    "link_remove_help": "remove as ligações que este comando criou",
    "link_linked": "{name}: ligação ao linecast criada",
    "link_kept": "ligações já existentes: {names}",
    "link_none_removed": "nada a remover",
    "link_not_ours": "{name}: não é uma ligação ao linecast, deixada intacta",
    "link_cannot_write": ("Não é possível escrever em {directory}: {reason}. --dir coloca as "
                          "ligações num diretório seu que esteja no PATH, como ~/.local/bin."),
    "did_you_mean": "Queria dizer '{command}'?",
    "search_failed": "A pesquisa falhou: {error}",
    "maps_geocoder_unreachable": "maps: não foi possível contactar um geocodificador para {flag}",
    "sky_not_found_near": "nada no céu se chama {name}; queria dizer {near}?",
    "tidecheck_used": "TideCheck: {used} de {limit} pedidos gratuitos usados hoje (UTC)",
    "tidecheck_spent": ("TideCheck: os {limit} pedidos gratuitos de hoje já foram usados (UTC); só "
                        "resultados em cache até à renovação"),
    "tidecheck_sent": "TideCheck: {used} pedidos enviados hoje (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} pedido enviado hoje (UTC)",
    "doctor_description": ("Mostra onde o linecast guarda os seus ficheiros, o que ele vê do "
                           "terminal e que fornecedores respondem"),
    "doctor_offline_help": "ignora as consultas aos fornecedores",
    "setting_overridden": "A definição guardada ({saved}) é substituída por {source}.",
    "setting_run_auto_default": "Execute '{command}' para voltar à predefinição.",
    "setting_help_show": "mostra a definição atual de {name} (predefinição)",
    "setting_help_auto_language": "apaga a definição guardada e segue o idioma",
    "config_unsaved": "Não foi possível guardar as definições em {path}: {reason}",
    "location_help_set": "guarda um local fixo",
    "location_help_search": "lista os lugares que correspondem a uma pesquisa",
    "language_help_action": ("mostra o idioma atual (predefinição), guarda um código de idioma, ou "
                             "auto para seguir o idioma do terminal"),
    "language_epilog": ("Idiomas: {codes}; as variantes regionais: {variants}. O nome de um locale "
                        "também funciona (zh-TW é zh-Hant, pt_BR é pt), e outro código de duas "
                        "letras é mantido para os fornecedores que publicam nesse idioma (os "
                        "alertas da Índia, por exemplo), enquanto o resto fica em inglês."),
    "language_unspoken": ("não é um idioma do linecast, por isso inglês, exceto onde um fornecedor "
                          "o tiver"),
    "language_default": "predefinição",
    "units_help_metric": ("graus Celsius, km/h (m/s em alguns idiomas), mm e metros em toda a "
                          "parte"),
    "units_help_imperial": "graus Fahrenheit, mph, polegadas e pés em toda a parte",
    "units_help_auto": "apaga as unidades guardadas e usa as do seu país",
    "wind_help_kmh": "quilómetros por hora, sejam quais forem as outras unidades",
    "wind_help_auto": "apaga a unidade de vento guardada e segue as unidades e o idioma",
    "clock_help_12": "relógio de 12 horas em toda a parte",
    "clock_help_24": "relógio de 24 horas em toda a parte",
    "clock_help_auto": "apaga o relógio guardado e usa o do seu país",
    "week_description": "Mostra ou define o dia em que a semana começa na vista mensal da Lua",
    "week_help_monday": "a semana começa à segunda-feira em toda a parte",
    "week_help_sunday": "a semana começa ao domingo em toda a parte",
    "week_help_saturday": "a semana começa ao sábado em toda a parte",
    "week_help_auto": "apaga a semana guardada e usa a do seu país",
    "dates_help_solar_hijri": "datas do calendário persa, o civil do Irão, em todos os idiomas",
    "icons_help_nerd": ("glifos Nerd Font em toda a parte (a sua fonte tem de ser uma Nerd "
                        "Font)"),
    "icons_help_emoji": "emoji padrão em toda a parte",
    "icons_help_plain": "Unicode simples em toda a parte",
    "icons_help_auto": "apaga os ícones guardados e deteta-os pelo terminal",
    "icons_detected": "Detetado pelo terminal; a saída redirecionada é sempre plain.",
    "icons_auto": "Ícones definidos como auto (detetados pelo terminal)",
    "calendar_help_islamic": ("Umm al-Qura — a data islâmica pela regra civil da Arábia Saudita, "
                              "com o Ramadão, o Eid al-Fitr, a Festa do Sacrifício e as demais "
                              "celebrações"),
    "calendar_help_auto": "apaga o calendário guardado e segue o idioma",
    "hours_help_islamic": ("os horários de oração, de Fajr a Isha, pela convenção do país, e o "
                           "jejum no Ramadão"),
    "hours_help_auto": "apaga as horas guardadas e segue o idioma",
    "hours_run_auto": "Execute '{command}' para apagar a definição.",
    "hours_set_islamic": ("Horas definidas como {choice}: o sunshine conta o dia nos horários de "
                          "oração, de Fajr a Isha, pela convenção do país, e o jejum no Ramadão"),
    "culture_help_auto": "apaga a tradição guardada e segue o idioma",
}


DOCTOR = {
    "providers": "fornecedores",
    "settings": "definições",
    "cache_exists": "existe; {count} ficheiros, {size}",
    "cache_exists_one": "existe; {count} ficheiro, {size}",
    "theme_tmux": ("dentro do {name}; o reencaminhamento da paleta do terminal requer tmux 3.6 ou "
                   "mais recente"),
    "icons_plain_console": ("plain (não se sabe se esta consola mostra emoji; 'linecast icons' "
                            "escolhe um conjunto)"),
    "bidi_reads_backwards": ("se o persa, o árabe ou o hebraico aparecerem de trás para a frente, a "
                             "renderização bidi do próprio terminal está desligada: defina "
                             "LINECAST_BIDI=linecast"),
}
