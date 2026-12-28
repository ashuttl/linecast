"""Russian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Русский"


SETTINGS = {
    "decimal": ",",
    "plural": "east_slavic",
    "script": "CYRILLIC",
    "metric_wind": "m/s",
}


DAY_NAMES = ["пн", "вт", "ср", "чт", "пт", "сб", "вс"]


FULL_DAY_NAMES = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]


MONTHS = ["янв", "фев", "мар", "апр", "май", "июн",
          "июл", "авг", "сен", "окт", "ноя", "дек"]
FULL_MONTHS = ["январь", "февраль", "март", "апрель", "май", "июнь",
               "июль", "август", "сентябрь", "октябрь", "ноябрь", "декабрь"]


# As Russian Wikipedia's "Иранский календарь" writes them, lower-case
# like the other months
SOLAR_HIJRI_MONTHS = {
    "farvardin": "фарвардин",
    "ordibehesht": "ордибехешт",
    "khordad": "хордад",
    "tir": "тир",
    "mordad": "мордад",
    "shahrivar": "шахривар",
    "mehr": "мехр",
    "aban": "абан",
    "azar": "азар",
    "dey": "дей",
    "bahman": "бахман",
    "esfand": "эсфанд",
    # Inside a date the month is in the genitive, as the article's own
    # dates are (1 фарвардина, 12 бахмана)
    "farvardin_in_date": "фарвардина",
    "ordibehesht_in_date": "ордибехешта",
    "khordad_in_date": "хордада",
    "tir_in_date": "тира",
    "mordad_in_date": "мордада",
    "shahrivar_in_date": "шахривара",
    "mehr_in_date": "мехра",
    "aban_in_date": "абана",
    "azar_in_date": "азара",
    "dey_in_date": "дея",
    "bahman_in_date": "бахмана",
    "esfand_in_date": "эсфанда",
}


MOON_PHASES = ["Новолуние", "Растущий серп", "Первая четверть", "Растущая Луна",
               "Полнолуние", "Убывающая Луна", "Последняя четверть", "Убывающий серп"]


HELP = {
    "settings": "настройки",
    "save_settings": "Сохранить изменения",
    "unsaved": "не сохранено",
    "saved": "сохранено",
    "settings_saved": "Сохранено по умолчанию.",
    "hint_colors": "цвета",
    "hint_mode": "режим",
    "hint_view": "сменить вид",
    "weather_views": "прогноз / месяц / год",
    "month_colors": "температура / отклонение от среднего",
    "history_refresh": "обновить почасовую историю",
    "hint_help": "справка",
    "key_wheel": "колёсико",
    "key_space": "пробел",
    "key_hover": "наведение",
    "key_click": "клик",
    "key_drag": "перетаскивание",
    "key_enter": "enter",
    "forecast": "листать прогноз",
    "now": "вернуться к настоящему",
    "alert": "прочитать предупреждение",
    "radar_hover": "прочитать предупреждения, температуру и ветер",
    "browser": "открыть предупреждение в браузере",
    "refresh": "обновить прогноз",
    "time30": "сдвинуть время на 30 минут",
    "time15": "сдвинуть время на 15 минут",
    "year": "вид дня / года",
    "bar_colors": "цвета столбцов",
    "sun_times": "время восхода и захода солнца",
    "turn_moon": "повернуть Луну",
    "hide_text": "скрыть / показать текст",
    "calendar": "диск / календарь",
    "months": "на месяц вперёд или назад",
    "years": "на год вперёд или назад",
    "days": "на день вперёд или назад",
    "ends": "начало / конец",
    "tide_views": "вид дня / месяца / года / состава",
    "tide_views_no_year": "вид дня / месяца",
    "tide_times": "вода в этот час",
    "moon_times": "фаза и время восхода / захода",
    "day": "открыть день в виде диска",
    "look": "осмотреться",
    "target": "к объекту; ещё раз — к его восходу",
    "figures": "фигуры / названия созвездий",
    "cultures": "традиции неба",
    "calendars": "традиционные календари",
    "play_time": "ход времени: час / день / неделя в секунду",
    "compass": "смотреть на С, СВ, В, ЮВ, Ю, ЮЗ, З, СЗ",
    "zenith": "смотреть в зенит",
    "moon": "смотреть на Луну, когда она над горизонтом",
    "frames": "кадр за кадром и пауза",
    "play": "воспроизведение / пауза (пауза возвращает к настоящему)",
    "temperature": "слой температуры",
    "wind": "слой ветра",
    "alerts": "слой предупреждений",
    "theme": "выбрать тему",
    "satellite": "радар / спутник",
    "help_title": "клавиши",
    "help_close": "esc закрыть",
    "help_pan": "сдвинуть",
    "help_hover": "распознать",
    "help_zoom": "масштаб",
    "help_search": "поиск",
    "help_keys": "этот список",
    "help_quit": "выйти",
}


WEATHER = {
    "month_temperature": "Температура по часам",
    "month_departure": "Отклонение от часового среднего за {span}",
    "month_from_average": "{value} от среднего",
    "month_at_average": "среднее",
    "month_estimate": "Недавняя оценка модели",
    "month_repeat": "Повторяющийся час: среднее двух значений",
    "month_small": "Для этого вида нужно не менее {cols} столбцов и {rows} строк.",
    "month_loading": "Загрузка почасовой истории…",
    "month_unavailable": "Почасовая история недоступна.",
    "month_partial": "Часть почасовой истории недоступна.",
    "month_average": "Среднее: тот же час, даты в пределах семи дней, десять лет.",
    "month_rows": "В невысоких окнах два дня на строку; наведите указатель для обоих.",
    "month_missing": "Пропущенные часы остаются пустыми; повторяющиеся усредняются.",
    "month_extremes": "Правый столбец: наименьшее и наибольшее часовое значение в строке.",
    "today": "Сегодня",
    "today_short": "сег.",
    "forecast_stale": "Этот прогноз устарел ({day}); новее получить не удалось.",
    "forecast_stale_at": "Этот прогноз устарел ({day}); новее не удалось получить в {time}.",
    "forecast_fetching": "Получение более свежего прогноза…",
    "loading": "Загрузка",
    "alerts_unavailable": "Не удалось проверить предупреждения.",
    "alerts_stale": "Предупреждения по состоянию на {when}; более новые получить не удалось.",
    "retry_run": "Запустите ещё раз, чтобы повторить.",
    "retry_key": "Нажмите r, чтобы повторить.",
    "credit_forecast": "Данные о погоде: {source}",
    "credit_alerts": "Предупреждения: {source}",
    "credit_current": "Текущая погода: {source}",
    "credit_observed": "Наблюдение в {time}: {place}, в {distance}",
    "precip_inch": "″",
    "metric_unit_sep": "\u00a0",
    "unit_kmh": "км/ч",
    "unit_ms": "м/с",
    "unit_kn": "уз",
    "unit_mm": "мм",
    "unit_km": "км",
    "unit_cm": "см",
    "feels": "ощущ.",
    "wind": "Ветер",
    "gusts": "порывы",
    "humidity": "Влажность",
    "chance": "вероятность {p}",
    # The kind of precipitation takes the genitive after
    # "вероятность" and after an amount alike: дождя, снега.
    "chance_of": "вероятность {what} {p}",
    "amount_between": "{amount} между {a} и {b}",
    "amount_all_day": "{amount} в течение дня",
    "cloud": "Облачность {p}",
    "heaviest_around": "сильнее всего около {time}",
    "dew_pt": "Т. росы",
    "uv": "УФ",
    "aqi": "AQI",
    "until": "до {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Из-за высокой влажности ощущается теплее",
    "feels_sun": "Из-за солнца ощущается теплее",
    "feels_wind": "Из-за ветра ощущается прохладнее",
    "feels_dry": "Из-за сухого воздуха ощущается прохладнее",
    "feels_wind_cold": "Из-за ветра ощущается холоднее",
    "feels_dry_cold": "Из-за сухого воздуха ощущается холоднее",
    "same_temp": "примерно такой же, как {ref_day}",
    "bit_warmer": "немного выше, чем {ref_day}",
    "bit_cooler": "немного ниже, чем {ref_day}",
    "warmer": "выше, чем {ref_day}",
    "cooler": "ниже, чем {ref_day}",
    "much_warmer": "значительно выше, чем {ref_day}",
    "much_cooler": "значительно ниже, чем {ref_day}",
    "today_subj": "Сегодня",
    "tomorrow_subj": "Завтра",
    "yesterday": "вчера",
    "today_ref": "сегодня",
    "will_be": "{subject} максимальная температура будет {comparison}",
    "ending": "{desc} закончится {time}",
    "continuing": "{desc} продлится весь день",
    "ending_becoming": "{desc} {peak_time} сменится {peak_art}, а {time} осадки прекратятся",
    "continuing_becoming": "{desc} {peak_time} сменится {peak_art}, осадки продлятся весь день",
    "starting": "{desc}, вероятно, начнётся {time}",
    "starting_becoming": "{desc}, вероятно, начнётся {time}, а {peak_time} сменится {peak_art}",
    # Over a span of hours, or in a part of the day, nothing "starts":
    # "С 17:00 до 20:00, вероятно, дождь", "Ночью, вероятно, снег"
    "starting_span": "{time}, вероятно, {desc}",
    "starting_span_becoming": "{time}, вероятно, {desc}, а {peak_time} {peak}",
    "starting_span_heavier": "{time}, вероятно, {desc}, а {peak_time} усилится",
    "shortly": "в течение часа",
    "in_about_an_hour": "примерно через час",
    "in_a_couple_hours": "через пару часов",
    "around": "около {time}",
    "around_noon": "около полудня",
    # "Около", "с" and "до" all take the genitive, so one form of noon
    # and midnight serves every slot: "с полудня до 14:00"
    "around_tomorrow": "завтра около {time}",
    "span_hours": "с {start} до {end}",
    "span_hours_tomorrow": "завтра с {start} до {end}",
    "noon": "полудня",
    "midnight": "полуночи",
    "same_time": "тогда же",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "к тому времени",
    "overnight": "ночью",
    "early_tomorrow_morning": "завтра ранним утром",
    "tomorrow_morning": "завтра утром",
    "tomorrow_afternoon": "завтра днём",
    "tomorrow_evening": "завтра вечером",
    "on_day": "в {day}",
    "past_precip": "За последние 24\u00a0часа выпало {amt} {ptype}",
    "snow": "снега",
    "rain": "дождя",
    "mixed_precip": "смешанных осадков",
    "Snow": "Снег",
    "Rain": "Дождь",
    "Mix": "Смесь",
    "alert_unnamed": "Без названия",
    "q_to_close": "q — закрыть",
    "o_to_open": "o — открыть в браузере",
    "scroll": "прокрутка",
    "space_to_now": "пробел — вернуться к настоящему",
    "hist_near_avg": "около нормы",
    "hist_above_avg": "на {diff} выше нормы",
    "hist_below_avg": "на {diff} ниже нормы",
    "avg": "норма",
    "of_water": "{amt} воды",
    "degrees": "{n}\u00a0градусов",
    "warmer_by": "на {diff} выше, чем {ref_day}",
    "cooler_by": "на {diff} ниже, чем {ref_day}",
    "starting_chance": "{desc} может начаться {time}",
    "starting_chance_becoming": "{desc} может начаться {time} и {peak_time} смениться {peak_art}",
    "starting_sure": "{desc} начнётся {time}",
    "starting_sure_becoming": "{desc} начнётся {time}, а {peak_time} сменится {peak_art}",
    "continuing_night": "{desc} продлится всю ночь",
    "continuing_night_becoming": "{desc} {peak_time} сменится {peak_art}, осадки продлятся всю ночь",
    "more_later": "{time} снова {desc}",
    # The end is of the precipitation, as in "ending_becoming": the
    # sentence may have turned from one noun to another by then
    "starting_sure_span": "{time} ожидается {desc}",
    "starting_ending": "{sentence}, осадки прекратятся {time}",
    "snow_about": "около {amt}",
    "snow_about_inch": "около дюйма",
    "snow_under_inch": "менее дюйма",
    "snow_by": "{time} выпадет {amount} снега",
    "snow_first": "сначала выпадет {amount} снега",
    "snow_more_ending": "{sentence}, выпадет ещё {amount}",
    "snow_more_by": "{sentence}, {time} выпадет ещё {amount}",
    # Not "всего", which before a figure reads as "only"
    "snow_in_all": "{sentence}, в общей сложности {amount}",
    "fog_ending": "Туман рассеется {time}",
    "fog_continuing": "Туман сохранится весь день",
    "fog_continuing_night": "Туман сохранится всю ночь",
    "fog_starting": "{time} туман",
    "fog_starting_ending": "{time} туман, {end} рассеется",
    "then_early_morning": "ранним утром",
    "then_morning": "утром",
    "then_later_morning": "ближе к полудню",
    "then_afternoon": "днём",
    "then_later_afternoon": "ближе к вечеру",
    "then_evening": "вечером",
    "then_later_evening": "ближе к ночи",
    "this_morning": "сегодня утром",
    "this_afternoon": "сегодня днём",
    "this_evening": "сегодня вечером",
    "tonight": "сегодня ночью",
    "sky_clearing": "{time} прояснится",
    "sky_clouding": "{time} станет пасмурно",
    "on_full_day": "в {day}",
    "rain_next_chance": "{time}, возможно, {desc}",
    "rain_next_likely": "{time}, вероятно, {desc}",
    "rain_next": "{time} {desc}",
    "on_two_days": "{first} и {second}",
    "from_day_to_day": "{first} по {last}",
    "rain_run_heaviest": "{sentence}, сильнее всего {day}",
    "tomorrow_and_day": "завтра и {second}",
    "from_tomorrow_to_day": "с завтрашнего дня по {last}",
    "on_tomorrow": "завтра",
    "rain_run_with": "{sentence}, {day} с {with_art}",
    "rain_run_then": "{sentence}, а {day} {with}",
    "rain_run_heaviest_with": "{sentence}, сильнее всего {day}, с {with_art}",
    "gusts_to": "{time} порывы ветра до {speed}",
    "with_gusts": "{sentence}, порывы ветра до {speed}",
    "freeze_tonight": "{time} температура опустится ниже нуля, до {temp}",
    "freeze_light": "{time} температура опустится ниже нуля",
    "feels_ahead_hot": "{time} по ощущениям будет до {temp}",
    "feels_ahead_hot_humid": "Из-за высокой влажности {time} по ощущениям будет до {temp}",
    "feels_ahead_hot_sun": "Из-за солнца {time} по ощущениям будет до {temp}",
    "feels_ahead_cold": "{time} по ощущениям будет до {temp}",
    "feels_ahead_cold_wind": "Из-за ветра {time} по ощущениям будет до {temp}",
    "this_morning_by": "к полудню",
    "this_afternoon_by": "к вечеру",
    "this_evening_by": "к ночи",
    "tonight_by": "к полуночи",
    "tomorrow_morning_by": "к завтрашнему утру",
    "tomorrow_afternoon_by": "к середине завтрашнего дня",
    "tomorrow_evening_by": "к завтрашнему вечеру",
    "degrees_one": "{n}\u00a0градуса",
    "degrees_diff": "{n}\u00a0градусов",
    "degrees_diff_one": "{n}\u00a0градус",
    "degrees_diff_few": "{n}\u00a0градуса",
    "will_be_then": "Максимальная температура будет {comparison}",
    "high_up_to": "{time} температура поднимется до {temp}",
    "high_only_up_to": "{time} температура поднимется только до {temp}",
    "highs_warmer": "{day} потеплеет",
    "highs_cooler": "{day} похолодает",
    "highs_much_warmer": "{day} значительно потеплеет",
    "highs_much_cooler": "{day} значительно похолодает",
    "highs_then_cooler": "{change}, а {then} снова похолодает",
    "highs_then_warmer": "{change}, а {then} снова потеплеет",
    "ending_heavier": "{desc} {peak_time} усилится, а {time} закончится",
    "continuing_heavier": "{desc} продлится весь день, а {peak_time} усилится",
    "continuing_night_heavier": "{desc} продлится всю ночь, а {peak_time} усилится",
    "starting_heavier": "{desc}, вероятно, начнётся {time}, а {peak_time} усилится",
    "starting_sure_heavier": "{desc} начнётся {time}, а {peak_time} усилится",
    "starting_chance_heavier": "{desc} может начаться {time} и {peak_time} усилиться",
}


CONDITIONS = {
    0: "Ясно", 1: "Малооблачно", 2: "Переменная облачность", 3: "Пасмурно",
    45: "Туман", 48: "Туман с изморозью",
    51: "Слабая морось", 53: "Морось", 55: "Сильная морось",
    56: "Ледяная морось", 57: "Ледяная морось",
    61: "Небольшой дождь", 63: "Дождь", 65: "Сильный дождь",
    66: "Ледяной дождь", 67: "Ледяной дождь",
    71: "Небольшой снег", 73: "Снег", 75: "Сильный снег", 77: "Снежная крупа",
    80: "Кратковременный дождь", 81: "Кратковременный дождь", 82: "Сильный ливень",
    85: "Кратковременный снег", 86: "Сильный кратковременный снег",
    95: "Гроза", 96: "Гроза", 99: "Гроза",
    "mostly_cloudy": "Облачно с прояснениями",
}


PRECIP = {
    51: "слабая морось", 53: "морось", 55: "сильная морось",
    56: "ледяная морось", 57: "ледяная морось",
    61: "небольшой дождь", 63: "дождь", 65: "сильный дождь",
    66: "ледяной дождь", 67: "ледяной дождь",
    71: "небольшой снег", 73: "снег", 75: "сильный снег", 77: "снежная крупа",
    # Showers as Roshydromet writes them: a showery rain, and a
    # downpour only when heavy
    80: "небольшой кратковременный дождь", 81: "кратковременный дождь", 82: "ливень",
    85: "кратковременный снег", 86: "сильный кратковременный снег",
    95: "гроза", 96: "гроза", 99: "гроза",
}


PRECIP_PARTITIVES = {
    51: "слабой моросью", 53: "моросью", 55: "сильной моросью",
    56: "ледяной моросью", 57: "ледяной моросью",
    61: "небольшим дождём", 63: "дождём", 65: "сильным дождём",
    66: "ледяным дождём", 67: "ледяным дождём",
    71: "небольшим снегом", 73: "снегом", 75: "сильным снегом", 77: "снежной крупой",
    80: "небольшим кратковременным дождём", 81: "кратковременным дождём", 82: "ливнем",
    85: "кратковременным снегом", 86: "сильным кратковременным снегом",
    95: "грозой", 96: "грозой", 99: "грозой",
}


PRECIP_RUNS = {95: "грозы", 96: "грозы", 99: "грозы"}


ON_DAY = {1: "во {day}"}


ON_FULL_DAY = {1: "во вторник", 2: "в среду", 4: "в пятницу", 5: "в субботу"}


DAY_SPANS = {
    "and_first": {0: "в понедельник", 1: "во вторник", 2: "в среду", 3: "в четверг", 4: "в пятницу", 5: "в субботу", 6: "в воскресенье"},
    "and_second": {0: "понедельник", 1: "вторник", 2: "среду", 3: "четверг", 4: "пятницу", 5: "субботу", 6: "воскресенье"},
    "from": {0: "с понедельника", 1: "со вторника", 2: "со среды", 3: "с четверга", 4: "с пятницы", 5: "с субботы", 6: "с воскресенья"},
    "to": {0: "понедельник", 1: "вторник", 2: "среду", 3: "четверг", 4: "пятницу", 5: "субботу", 6: "воскресенье"},
}


LOCATIONS = {
    "locations": "Места",
    "add": "Добавить место",
    "clear": "Очистить недавние места",
    "loading": "Загрузка {name}…",
    "failed": "Не удалось загрузить погоду для {name}. Попробуйте ещё раз.",
    "save": "Сохранить {name} по умолчанию",
    "saved": "{name} — место по умолчанию для всех представлений.",
    "save_failed": "Не удалось сохранить место по умолчанию. Попробуйте ещё раз.",
    "place_failed": "Не удалось загрузить: {name}. Попробуйте ещё раз.",
}


RADAR = {
    "loading": "загрузка…",
    "hint": "пробел воспр./пауза · прокрутка/←→ шаг · +/- масштаб · тянуть / wasd · 1 темп · 2 ветер · c тема · v спутник · q выход",
    "theme": "тема",
    "now": "сейчас",
    # "12 км к СВ от Парижа" would put the genitive on the place
    # name; the place comes first, and the distance after a comma.
    "near": "{name}, {dist} {unit} {dir}",
    "unit_km": "км",
    "compass": "С СВ В ЮВ Ю ЮЗ З СЗ",
    "forecast": "прогноз",
    "echo_pct": "{pct}% эхо",
    "cloud_pct": "{pct}% облаков",
    "water": "вода",
    "radar_unavailable": "радар недоступен ({err})",
    "credit_model": "Модель осадков {source} (здесь нет радара)",
    "no_frames": "нет кадров радара",
}


MAPS = {
    "unit_m": "м",
    "unit_km": "км",
    "unit_ft": "фт",
    "hint": "wasd · v вид · / поиск · ? справка",
    "hint_route": "r маршрут · n очистить",
    "credit_terrain": "Рельеф: {source}",
    "credit_lights": "Огни: {source}",
    "credit_clouds": "Облака: {source}",
    "credit_lake_depths": "Глубины озёр: {source}",
    "credit_directions": "Маршруты: {source}",
    "unavailable": "рельеф недоступен ({err})",
    "streets_unavailable": "тайлы улиц недоступны ({err})",
    "offline": "нет тайлов",
    "mode_terrain": "рельеф",
    "mode_street": "улицы",
    # "солнце над Парижем" would decline the place name; the sun is
    # at the zenith there, and the place follows a colon.
    "sun_over": "солнце в зените: {place}",
    "search_prompt": "поиск места",
    "search_dest_prompt": "поиск пункта назначения",
    "search_origin_prompt": "поиск точки отправления",
    "search_hint": "↑↓ выбор · enter перейти · esc закрыть",
    "search_none": "ничего не найдено",
    "search_error": "поиск недоступен",
    "dir_wait": "построение маршрута…",
    "dir_none": "маршрута нет",
    "dir_unavailable": "маршруты недоступны",
    "profile_car": "на автомобиле",
    "profile_bike": "на велосипеде",
    "profile_foot": "пешком",
    "dir_from": "откуда",
    "dir_to": "куда",
    "dir_mode": "способ",
    "steps_hint": "↑↓ шаг · esc закрыть",
    "help_zoom_pointer": "масштаб у указателя",
    "help_reset": "в начало",
    "help_view": "улицы · рельеф",
    "help_labels": "подписи и линии",
    "help_sky": "дневной свет · облака",
    "sky_daylight": "дневной свет",
    "sky_clouds": "облака",
    "help_spin": "вращать глобус",
    "help_directions": "маршрут",
    "help_origin": "задать точку отправления",
    "help_profile": "способ передвижения",
    "poi_airport": "аэропорт",
    "poi_peak": "вершина",
    "poi_station": "станция",
    "poi_hospital": "больница",
    "poi_civic": "учреждение · школа",
    "poi_lodging": "жильё",
    "poi_notable": "музей · достопримечательность",
    "poi_worship": "храм",
    "poi_ferry": "паром · марина",
    "poi_other": "место",
    "poi_capital": "столица",
    "hov_motorway": "автомагистраль",
    "hov_ramp": "съезд",
    "hov_trunk": "магистральная дорога",
    "hov_primary": "главная дорога",
    "hov_secondary": "второстепенная дорога",
    "hov_minor": "улица",
    "hov_service": "служебный проезд",
    "hov_path": "тропа",
    "hov_rail": "железная дорога",
    "hov_transit": "линия транспорта",
    "hov_ferry": "паром",
    "hov_river": "река",
    "hov_stream": "ручей",
    "hov_runway": "взлётная полоса",
    "hov_taxiway": "рулёжная дорожка",
    "hov_border": "граница",
    "hov_coast": "береговая линия",
    "hov_water": "вода",
    "hov_park": "парк",
    "hov_building": "здание",
    "hov_urban": "застройка",
}


TIDES = {
    "space_to_now": "пробел — вернуться к настоящему",
    "waves": "Волны",
    "swell": "Зыбь",
    "water": "Вода",
    "tide_model": "Модель приливов Open-Meteo",
    "model_point": "Модель приливов",
    "station_id": "Станция {id}",
    "loading": "Загрузка",
    "no_tides": "Нет прогноза приливов для {name}.",
    "load_failed": "Не удалось загрузить приливы для {name}. Попробуйте ещё раз.",
    "high": "Прилив",
    "low": "Отлив",
    "no_data": "Нет данных о приливах",
    # Roshydromet's term for the level past which the water does harm
    "flood_stage": "опасная отметка",
    "highest_on": "максимум {h} {date}",
    "predicted": "прогноз",
    "measured": "измерено",
    "modeled": "модель",
    "makeup_headline": "Что здесь движет приливами",
    "makeup_twice": "Дважды в сутки",
    "makeup_once": "Раз в сутки",
    "makeup_moon": "Луна",
    "makeup_sun": "Солнце",
    "makeup_distance": "Расстояние до Луны",
    # "Наклон Луны" would read as a tilted crescent; this says not over the equator
    "makeup_moon_tilt": "Луна не над экватором",
    "makeup_sun_tilt": "Солнце не над экватором",
    "makeup_key_size": "Каждая высота — половина разницы между отливом и приливом от этой причины.",
    "makeup_key_gain": "× сравнивает её с тем, что та же причина дала бы в идеальном океане.",
    "makeup_key_sea": "Форма и глубина моря меняют то, какой эта высота получается здесь.",
    "makeup_key_phases": "новолуние, полнолуние",
    # Cyrillic п, for перигей: a Latin p would be read as the letter р
    "makeup_mark_near": "п",
    "makeup_key_near": "Луна ближе всего",
    "makeup_key_far": "дальше всего к северу, югу",
    "makeup_key_equator": "над экватором",
}


SUNSHINE = {
    "today": "сегодня",
    "in_day": "через {n} день",
    "in_days_few": "через {n} дня",
    "in_days": "через {n} дней",
    "day_ago": "{n} день назад",
    "days_ago_few": "{n} дня назад",
    "days_ago": "{n} дней назад",
    "sky_night": "ночь",
    "sky_astronomical": "астрономические сумерки",
    "sky_nautical": "навигационные сумерки",
    "sky_civil": "гражданские сумерки",
    "sky_astronomical_dawn": "астрономический рассвет",
    "sky_nautical_dawn": "навигационный рассвет",
    "sky_civil_dawn": "гражданский рассвет",
    "sky_day": "день",
    "midnight_sun": "полярный день",
    "polar_night": "полярная ночь",
    "solar_noon": "солнечный полдень",
    "sunrise": "восход",
    "sunset": "закат",
}


HOURS = {"night": "ночь", "in_time": "через {dur}", "koku": "1 коку", "fast": "пост",
         "midnight": "полночь", "iftar": "ифтар",
         # As Russian Jewish calendars head the Friday column
         "candles": "свечи", "candle_lighting": "зажигание свечей"}


# The koku glossed by their bells: the time of day as an adjective
# before the count of strokes, so "пять утра" is not read as 5 a.m.
EDO_HOURS = {
    "ake_mutsu": "рассветные шесть",
    "ake_mutsu_full": "рассветные шесть, час Кролика",
    "asa_itsutsu": "утренние пять",
    "asa_itsutsu_full": "утренние пять, час Дракона",
    "asa_yotsu": "утренние четыре",
    "asa_yotsu_full": "утренние четыре, час Змеи",
    "hiru_kokonotsu": "полуденные девять",
    "hiru_kokonotsu_full": "полуденные девять, час Лошади",
    "hiru_yatsu": "дневные восемь",
    "hiru_yatsu_full": "дневные восемь, час Козы",
    "yuu_nanatsu": "вечерние семь",
    "yuu_nanatsu_full": "вечерние семь, час Обезьяны",
    "kure_mutsu": "закатные шесть",
    "kure_mutsu_full": "закатные шесть, час Петуха",
    "yoru_itsutsu": "ночные пять",
    "yoru_itsutsu_full": "ночные пять, час Собаки",
    "yoru_yotsu": "ночные четыре",
    "yoru_yotsu_full": "ночные четыре, час Свиньи",
    "yoru_kokonotsu": "полуночные девять",
    "yoru_kokonotsu_full": "полуночные девять, час Крысы",
    "yoru_yatsu": "ночные восемь",
    "yoru_yatsu_full": "ночные восемь, час Быка",
    "akatsuki_nanatsu": "предрассветные семь",
    "akatsuki_nanatsu_full": "предрассветные семь, час Тигра",
}


# As Russian-language prayer timetables (the muftiates') print them
PRAYERS = {
    "imsak": "Имсак",
    "fajr": "Фаджр",
    "dhuhr": "Зухр",
    "asr": "Аср",
    "maghrib": "Магриб",
    "isha": "Иша",
}


MOON = {
    "illuminated": "освещено {pct}%",
    "age": "день {age} из {total}",
    "lunar_age": "возраст Луны {age} д",
    "up_now": "Над горизонтом",
    "above_horizon": "{alt}° над горизонтом",
    "below_horizon": "Под горизонтом",
    "moonrise": "Восход Луны",
    "moonset": "Заход Луны",
    "in_days": "через {days} д",
    "begins_at_sunset": "начинается с заходом солнца",
    "in_time": "через {dur}",
    "year_day": "День {n} из {total}",
    "week_of_summer": "{n}-я неделя лета",
    "week_of_winter": "{n}-я неделя зимы",
    "light_of_moon": "Луна растёт",
    "dark_of_moon": "Луна убывает",
    "good_for": "Благоприятно: {things}",
    "hold_off": "Подождите: {things}",
    "light_good": "посев надземных культур, прививка, пересадка",
    "light_hold": "корнеплоды",
    "dark_good": "корнеплоды, обрезка, прополка",
    "dark_hold": "посев надземных культур",
    "solunar_major": "Солунар главный",
    "solunar_minor": "второстепенный",
    "spring_equinox": "Весеннее равноденствие",
    "summer_solstice": "Летнее солнцестояние",
    "autumn_equinox": "Осеннее равноденствие",
    "winter_solstice": "Зимнее солнцестояние",
    # Numbered labels, the number after the noun ("глава 8"), so no
    # ordinal ending is needed; the extra month is "високосный", as
    # Russian Wikipedia's "Китайский календарь" calls it
    "lunar_date": "месяц {month}, день {day}",
    "lunar_date_leap": "високосный месяц {month}, день {day}",
    "lunar_month_start": "м{month}",
    "thai_month": "месяц {month}",
    "thai_waxing": "{month} · день {day} растущей Луны",
    "thai_waning": "{month} · день {day} убывающей Луны",
    # ZODIAC holds the animals in the genitive: Год Лошади
    "animal_year": "Год {animal}",
    # วันพระ, the uposatha day, in the usual Russian transliteration of Thai
    "wan_phra": "Ван Пхра",
    "wan_phra_today": "Сегодня Ван Пхра",
    # The month stays in the nominative, as the code-built Solar Hijri
    # date ("1 мехр 1405") has it, since the same name heads the month
    # grid and the panel's coming month; г. х. is год хиджры
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "г. х.",
    "year_turn": "Навруз {year}",
    "hebrew_date": "{day} {month} {year}",
    # In apposition, the month stays in the nominative: Рош Ходеш элул
    "rosh_chodesh": "Рош Ходеш {month}",
}


MOON_CALENDARS = {
    "chinese": "китайский",
    "japanese": "японский",
    "korean": "корейский",
    "vietnamese": "вьетнамский",
    "thai": "тайский",
    "hawaiian": "гавайский",
    "samoan": "самоанский",
    "chamorro": "чаморро",
    "refaluwasch": "каролинский",
    "islamic": "исламский",
    "hebrew": "еврейский",
    "icelandic": "исландский",
    "almanac": "Old Farmer's Almanac",
    "none": "нет",
}


# Russian Wikipedia's "Китайский календарь" table, but for 惊蛰, where
# the popular "Пробуждение насекомых" is preferred to its "Пора
# пробуждения личинок"
SOLAR_TERMS = {
    "spring_equinox": "Весеннее равноденствие",
    "clear_and_bright": "Ясно и светло",
    "grain_rain": "Хлебные дожди",
    "start_of_summer": "Начало лета",
    "grain_buds": "Малое изобилие",
    "grain_in_ear": "Колошение хлебов",
    "summer_solstice": "Летнее солнцестояние",
    "minor_heat": "Малая жара",
    "major_heat": "Большая жара",
    "start_of_autumn": "Начало осени",
    "end_of_heat": "Прекращение жары",
    "white_dew": "Белые росы",
    "autumn_equinox": "Осеннее равноденствие",
    "cold_dew": "Холодные росы",
    "frosts_descent": "Выпадение инея",
    "start_of_winter": "Начало зимы",
    "minor_snow": "Малые снега",
    "major_snow": "Большие снега",
    "winter_solstice": "Зимнее солнцестояние",
    "minor_cold": "Малые холода",
    "major_cold": "Большие холода",
    "start_of_spring": "Начало весны",
    "rain_water": "Дождевая вода",
    "awakening_of_insects": "Пробуждение насекомых",
}


# Russian Wikipedia's titles where it has one; the Korean names in the
# Kontsevich transliteration, the Vietnamese and Japanese in the usual
# Russian systems for them
LUNAR_FESTIVALS = {
    "chinese_new_year": "Китайский Новый год",
    "lantern_festival": "Праздник фонарей",
    "dragon_boat": "Праздник драконьих лодок",
    "qixi": "Цисицзе",
    "mid_autumn": "Праздник середины осени",
    "double_ninth": "Праздник двойной девятки",
    "tsukimi": "Цукими",
    "jusanya": "Дзюсанъя",
    "seollal": "Соллаль",
    "daeboreum": "Тэборым",
    "dano": "Тано",
    "chuseok": "Чхусок",
    "tet": "Тет",
    "tet_nguyen_tieu": "Тет Нгуен Тиеу",
    "hung_kings": "День королей Хунгов",
    "tet_doan_ngo": "Тет Доан Нго",
    "vu_lan": "Ву Лан",
    "tet_trung_thu": "Праздник середины осени",
    # Ông Táo về trời: the hearth gods go up to heaven, as Russian
    # writing on Vietnam and China calls it, "проводы бога очага"
    "kitchen_gods": "Проводы богов очага",
}


# As Russian Wikipedia writes them (Макха Буча, Лойкратхонг, Сонгкран),
# the rest in the same Thai forms
THAI_FESTIVALS = {
    "makha": "Макха Буча",
    "visakha": "Висакха Буча",
    "asalha": "Асанха Буча",
    "khao_phansa": "Кхао Пханса",
    "ok_phansa": "Ок Пханса",
    "loy_krathong": "Лойкратхонг",
    "songkran": "Сонгкран",
}


PACIFIC_COUNSEL = {
    "source": "Источник: {site}",
}


# In the genitive, for animal_year: Год Лошади
ZODIAC = {
    "rat": "Крысы",
    "ox": "Быка",
    "tiger": "Тигра",
    "rabbit": "Кролика",
    "dragon": "Дракона",
    "snake": "Змеи",
    "horse": "Лошади",
    "goat": "Козы",
    "monkey": "Обезьяны",
    "rooster": "Петуха",
    "dog": "Собаки",
    "pig": "Свиньи",
}


# Russian Wikipedia's "Исламский календарь", lower-case like the other
# months
HIJRI_MONTHS = {
    "muharram": "мухаррам",
    "safar": "сафар",
    "rabi_al_awwal": "раби аль-авваль",
    "rabi_al_thani": "раби аль-ахир",
    "jumada_al_ula": "джумада аль-уля",
    "jumada_al_thani": "джумада аль-ахира",
    "rajab": "раджаб",
    "shaban": "шабан",
    "ramadan": "рамадан",
    "shawwal": "шавваль",
    "dhu_al_qadah": "зу-ль-када",
    "dhu_al_hijjah": "зу-ль-хиджа",
    # Inside a date the one-word names take the genitive, as Russian
    # Wikipedia writes "10 мухаррама"; the compound names stay as they are
    "muharram_in_date": "мухаррама",
    "safar_in_date": "сафара",
    "rajab_in_date": "раджаба",
    "shaban_in_date": "шабана",
    "ramadan_in_date": "рамадана",
    "shawwal_in_date": "шавваля",
}


# Russian Wikipedia's titles
HIJRI_OBSERVANCES = {
    "new_year": "Мусульманский Новый год",
    "ashura": "Ашура",
    "mawlid": "Мавлид",
    "ramadan": "Начало Рамадана",
    "qadr": "Ночь аль-Кадр",
    "eid_fitr": "Ураза-байрам",
    "arafah": "День Арафат",
    "eid_adha": "Курбан-байрам",
}


# Russian Wikipedia's titles (Навруз, Тирган, Мехреган, Ялда,
# Чахаршанбе-Сури); Сиздах-бедар as its "День природы в Иране" names
# the day, and Саде as Russian writing on Iran does
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Навруз",
    "sizdah_bedar": "Сиздах-бедар",
    "tirgan": "Тирган",
    "mehregan": "Мехреган",
    "yalda": "Ночь Ялда",
    "sadeh": "Саде",
    "chaharshanbe_suri": "Чахаршанбе-Сури",
}


SKY = {
    "sun": "Солнце", "moon": "Луна",
    "mercury": "Меркурий", "venus": "Венера", "mars": "Марс",
    "jupiter": "Юпитер", "saturn": "Сатурн", "uranus": "Уран",
    "neptune": "Нептун",
    "facing": "взгляд на {dir}",
    "field_of_view": "поле {deg}°",
    "overhead": "в зените",
    "planets_none": "планет над горизонтом нет",
    "star": "звезда",
    # блеск, the word Russian star charts use for an object's magnitude
    "magnitude": "блеск {mag}",
    "search_prompt": "название или номер в каталоге",
    "search_none": "ничего с таким названием",
    "rises_at": "{name} восходит в {time} на {dir}",
    "never_rises": "{name} здесь никогда не восходит",
    "search_jump": "enter ещё раз, чтобы перейти к этому моменту",
    "tradition": "традиция",
}


SKY_CULTURES = {
    "anutan": "Анута",
    "belarusian": "белорусская",
    "blackfoot": "Черноногие",
    "boorong": "Бурунг",
    "bugis": "Бугис",
    "chinese": "китайская",
    "chinese-modern": "китайская современная",
    "hawaiian": "гавайская",
    "indian": "ведическая (Индия)",
    "japanese": "японские лунные стоянки",
    "mandar": "Мандар",
    "maori": "маори",
    "mongolian": "монгольская",
    "norse": "скандинавская",
    "romanian": "румынская",
    "ruelle": "Рюэль",
    "sami": "саамская",
    "siberian": "сибирская",
    "tongan": "тонганская",
    "tukano": "Тукано",
    "snt": "западная (Sky & Telescope)",
    "rey": "западная (H.A.Rey)",
}


# Russian Wikipedia's "Еврейский календарь", lower-case like the other
# months
HEBREW_MONTHS = {
    "nisan": "нисан",
    "iyar": "ияр",
    "sivan": "сиван",
    "tammuz": "таммуз",
    "av": "ав",
    "elul": "элул",
    "tishrei": "тишрей",
    "cheshvan": "хешван",
    "kislev": "кислев",
    "tevet": "тевет",
    "shevat": "шват",
    "adar": "адар",
    "adar_2": "адар II",
    "adar_1": "адар I",
    # Inside a date the month is in the genitive, as the article's own
    # dates are (15-го нисана, 10-е тишрея)
    "nisan_in_date": "нисана",
    "iyar_in_date": "ияра",
    "sivan_in_date": "сивана",
    "tammuz_in_date": "таммуза",
    "av_in_date": "ава",
    "elul_in_date": "элула",
    "tishrei_in_date": "тишрея",
    "cheshvan_in_date": "хешвана",
    "kislev_in_date": "кислева",
    "tevet_in_date": "тевета",
    "shevat_in_date": "швата",
    "adar_in_date": "адара",
    "adar_2_in_date": "адара II",
    "adar_1_in_date": "адара I",
}


# Russian Wikipedia's titles
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Рош ха-Шана",
    "yom_kippur": "Йом-кипур",
    "sukkot": "Суккот",
    "shemini_atzeret": "Шмини Ацерет",
    "simchat_torah": "Симхат Тора",
    "shemini_atzeret_simchat_torah": "Шмини Ацерет / Симхат Тора",
    "hanukkah": "Ханука",
    "tu_bishvat": "Ту би-Шват",
    "purim": "Пурим",
    "pesach": "Песах",
    "shavuot": "Шавуот",
    "tisha_bav": "Девятое ава",
}


# The command line.  "Вид Луны" and "карта неба" stand for the moon and
# sky views, so the Moon itself never "shows" anything; a slotted value
# follows a colon or a dash, or stands in quotes, so nothing has to
# decline it.
CLI = {
    "or_two": "{first} или {last}",
    "or_more": "{rest} или {last}",

    "usage_description": ("linecast {version} — погода, солнечный свет, Луна, небо, приливы, "
                          "радар и карты в терминале"),
    "section_commands": "команды",
    "section_settings": "настройки (без значения — показать, со значением — сохранить)",
    "section_housekeeping": "служебные",
    "usage_epilog": ("На один запуск флаг заменяет настройку: --location \"Казань\" или "
                     "41.88,-87.63, --lang fr, --imperial, --24h. Любая команда с --help "
                     "покажет свои параметры."),
    "moon_tonight": "{icon} {name}, освещено {percent}",
    "blurb_weather": "Погода сейчас, ход температуры, прогноз, предупреждения",
    "blurb_sunshine": "Путь солнца по небу, от рассвета до заката или за год",
    "blurb_moon": "Сегодняшняя Луна, её восход и заход, календарь на месяц",
    "blurb_sky": "Звёзды, планеты и Млечный Путь над вами, как их видно",
    "blurb_tides": "Приливы на ближайшей станции, а где её нет — по модели",
    "blurb_radar": "Метеорадар на карте: последний час и следующий",
    "blurb_maps": "Карты улиц, рельеф с отмывкой и маршруты",
    "blurb_link": "Короткие команды weather, moon, … рядом с linecast",
    "blurb_doctor": "Где файлы, что умеет терминал, какие источники отвечают",
    "blurb_completion": "Скрипт автодополнения для bash, zsh, fish или nushell",
    "blurb_location": "Постоянное место вместо определённого по IP-адресу",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: единицы скорости ветра, независимо от прочих",
    "blurb_clock": "12-часовой или 24-часовой формат",
    "blurb_week": "{choices}: первый день недели в календаре Луны",
    "blurb_dewpoint": "{choices}: точка росы бледной линией за почасовой кривой температуры",
    "blurb_dates": "{choices}, для записи дат (в персидском по умолчанию solar-hijri)",
    "blurb_digits": ("latin (0-9) или native, для записи чисел (в персидском по умолчанию "
                     "native, ۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: традиционный календарь на панели Луны",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong и ещё семнадцать или none: "
                      "чьи созвездия рисует карта неба"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili или none: "
                    "система часов, по которой sunshine делит день"),

    "argparse_usage": "использование: ",
    "argparse_options": "параметры",
    "argparse_positionals": "позиционные аргументы",
    "argparse_error": "{prog}: ошибка: {message}",

    "help_flag": "показать эту справку и выйти",
    "version_flag": "показать номер версии программы и выйти",
    "debug_flag": "выводить диагностику в stderr",

    "view_epilog": "В интерактивном режиме нажмите ?, чтобы увидеть клавиши; Esc закрывает справку.",
    "group_units_clock_language": "единицы, формат времени и язык",
    "group_units_language": "единицы и язык",
    "group_clock_language": "формат времени и язык",
    "group_language": "язык",
    "group_icons_colors": "значки и цвета",
    "group_output": "вывод",
    "group_other": "прочее",

    "location_help": "место: 'lat,lng' или название",
    "celsius_help": "температура по Цельсию, независимо от прочих единиц",
    "fahrenheit_help": "температура по Фаренгейту, независимо от прочих единиц",
    "kn_knots": "kn (узлы)",
    "wind_units_help": ("{choices}\nСкорость ветра в этих единицах, независимо от прочих. "
                        "По умолчанию: mph при имперских единицах; при метрических — m/s в "
                        "языках, чьи прогнозы дают её так, иначе km/h; 'linecast wind' "
                        "сохраняет выбор"),
    "clock_24_help": "24-часовой формат времени",
    "clock_12_help": "12-часовой формат времени",
    "lang_help": ("{codes}; или региональный вариант: {variants}\nЯзык, на котором говорит "
                  "linecast. По умолчанию: язык терминала; 'linecast language' сохраняет выбор"),
    "icons_help": ("глифы Nerd Font, стандартные эмодзи или простой Unicode. По умолчанию: "
                   "то, что может показать терминал; 'linecast icons' сохраняет выбор"),
    "classic_colors_help": "фиксированная палитра вместо подобранной под цвета терминала",
    "print_help": "вывести один раз вместо интерактивного режима",
    "width_help": ("ширина вывода в ячейках или в процентах от терминала, например 80 или 50% "
                   "(подразумевает --print)"),
    "height_help": ("высота вывода в ячейках или в процентах от терминала, например 24 или 50% "
                    "(подразумевает --print)"),
    "oneline_help": "одна строка, для строки состояния или приглашения оболочки",
    "prose_help": "вывести прогноз текстом; вместе с --oneline — после однострочной сводки",
    "json_help": "машиночитаемый вывод в JSON (подразумевает --print)",
    "search_help": "найти место и выйти",

    "zoom_invalid": "ожидалось число градусов больше 0, получено {value}",
    "dimension_invalid": "ожидалось положительное число ячеек или процент (0 < % <= 100)",
    "wind_units_invalid": "ожидалось {choices}, получено {value}",
    "flags_together": "{first} нельзя сочетать с {second}",
    "size_flags_together": "--width и --height задают размер вида; с {flags} их использовать нельзя",
    "view_flag_refused_today": ("{flag} не поддерживает {mode} ({flag} открывает вид; {mode} "
                                "описывает сегодняшний день)"),
    "view_flag_refused_now": ("{flag} не поддерживает {mode} ({flag} открывает вид; {mode} "
                              "описывает текущий момент)"),

    "weather_metric_help": ("метрические единицы: градусы Цельсия, км/ч (м/с в языках, где так "
                            "принято), мм"),
    "weather_imperial_help": "имперские единицы: градусы Фаренгейта, мили в час, дюймы",
    "weather_temp_range_help": ("шкала графика температуры: типичный год в этом месте (climate), "
                                "только этот прогноз (forecast) или от -40 до 50 °C (world). "
                                "По умолчанию: auto, то есть climate, если окно достаточно "
                                "высокое"),
    "weather_no_shading_help": "без затенения дня и ночи за почасовым графиком",
    "weather_dewpoint_help": "точка росы бледной линией за почасовой кривой температуры",
    "weather_year_help": ("открыть вид года: максимумы, минимумы и осадки на фоне последних "
                          "десяти лет (v переключает прогноз / месяц / год)"),
    "weather_month_help": ("открыть почасовую температуру этого месяца (стрелки листают месяцы; "
                           "m переключает температуру / отклонение)"),
    "weather_month_departure_help": ("открыть отклонения этого месяца от почасового среднего "
                                     "за десять лет"),

    "tides_metric_help": "высоты в метрах",
    "tides_imperial_help": "высоты в футах",
    "tides_location_help": ("искать ближайшую станцию к 'lat,lng' или к месту по названию, "
                            "а не к вашему местоположению"),
    "tides_station_help": "код или название станции (любой источник)",
    "tides_search_help": "найти станцию и выйти; без запроса — то же, что --nearby",
    "tides_nearby_help": "показать ближайшие станции приливов и выйти",
    "tides_month_help": ("открыть вид месяца: по строке приливов на каждый день (v переключает "
                         "виды)"),
    "tides_year_help": ("открыть вид года: прогноз суточного размаха и измеренные крайние "
                        "значения, где они есть; нужен источник с прогнозами на весь год"),
    "tides_makeup_help": ("открыть вид состава: причины прилива за месяц, год и долгий цикл "
                          "Луны; нужен источник с прогнозами на весь год"),

    "sunshine_no_text_help": "скрыть пояснительный текст, оставив место и часы (t переключает)",
    "sunshine_year_help": ("открыть вид года: каждый день года — столбец дневного и ночного неба "
                           "(v переключает виды)"),
    "sunshine_dst_help": ("в виде года показывать переводы часов ступенями, каждый день в своём "
                          "смещении от UTC (по умолчанию: сегодняшнее смещение весь год)"),
    "sunshine_hours_help": ("{choices}\nДелит день на часы одной из традиций. Время намазов "
                            "по определённой методике или мазхабу, например islamic-mwl, "
                            "перечислено в 'linecast hours --help'. По умолчанию: система "
                            "вашего языка, если она есть; 'linecast hours' сохраняет выбор"),

    "moon_no_text_help": "скрыть текст вида с диском (t переключает; календарь не меняется)",
    "moon_month_help": "открыть календарь: фазы Луны за месяц (v переключает виды)",
    "moon_calendar_help": ("{choices}\nДобавляет традиционный календарь и его праздники или "
                           "Old Farmer's Almanac. По умолчанию: календарь вашего языка, если "
                           "он есть; 'linecast calendar' сохраняет выбор"),
    "moon_week_start_help": ("день, с которого начинается неделя в календаре. По умолчанию: "
                             "как в календарях вашей страны; 'linecast week' сохраняет выбор"),

    "sky_facing_help": ("куда смотреть: сторона света (N, NE, E, …) или азимут в градусах "
                        "(по умолчанию: на Луну, если она над горизонтом, иначе на яркую "
                        "планету, иначе на юг)"),
    "sky_at_help": ("открыть на объекте по названию или номеру в каталоге (Вега, Юпитер, "
                    "Орион, M31) так, чтобы он был в кадре"),
    "sky_fov_help": ("сколько градусов неба по ширине экрана, от 6 до 236 (по умолчанию 110; "
                     "масштаб на ходу — + и -)"),
    "sky_culture_help": ("{choices}\nРисует созвездия и названия звёзд другой традиции вместо "
                         "созвездий МАС; c перебирает их на ходу. По умолчанию: небо вашего "
                         "языка, если оно есть; 'linecast culture' сохраняет выбор"),

    "radar_metric_help": ("метрические единицы: градусы Цельсия, км/ч (м/с в языках, где так "
                          "принято), километры"),
    "radar_imperial_help": "имперские единицы: градусы Фаренгейта, мили в час, мили",
    "radar_zoom_help": "сколько градусов широты видно сверху донизу (по умолчанию 6)",
    "radar_theme_help": ("{choices}\nЦветовая шкала для дождя и снега; t выбирает её на ходу. "
                         "По умолчанию: terminal — шкала из собственной палитры терминала"),
    "radar_layer_help": ("{choices}\nЧто показывает карта: дождь и снег по данным радара или "
                         "ежечасную спутниковую мозаику облаков; S переключает их на ходу. "
                         "По умолчанию: radar"),
    "radar_layers_help": ("{choices}\nПоверх карты: температура оттенком и ветер стрелками; 1 и 2 "
                          "включают их на ходу. По умолчанию: ни то, ни другое"),
    "radar_source_help": ("librewxr, rainviewer или iem (NEXRAD, только США): один источник "
                          "кадров вместо выбранного для места, чтобы сравнить, что показывает "
                          "каждый"),

    "maps_metric_help": "метрические единицы: километры и метры",
    "maps_imperial_help": "имперские единицы: мили и футы",
    "maps_no_text_help": "скрыть верхнюю и нижнюю строки (t переключает; f управляет подписями)",
    "maps_zoom_help": ("сколько градусов широты видно сверху донизу (по умолчанию 0.05 в виде "
                       "улиц, 4 в рельефе)"),
    "maps_view_help": ("карта улиц (street), рельеф (terrain) или now: глобус с рельефом, "
                       "дневным светом и облаками, который медленно вращается, а текст и "
                       "подписи скрыты (t, f, пробел переключают). По умолчанию: street"),
    "maps_to_help": "маршрут до места или 'lat,lng' от точки отправления",
    "maps_from_help": "маршрут от места или 'lat,lng' (по умолчанию: ваше местоположение)",
    "maps_profile_help": "{choices}: как двигаться по маршруту (по умолчанию car)",

    "completion_description": ("Вывести скрипт автодополнения для оболочки: все команды, флаги "
                               "и короткие имена"),
    "completion_epilog": ("Bash и zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: сохраните скрипт в "
                          "~/.config/nushell/completions и подключите его через `use` в "
                          "config.nu; он охватывает короткие имена, которые `linecast link` "
                          "успел создать к этому времени."),
    "completion_shell_help": "bash, zsh, fish или nu (nushell)",
    "completion_unknown_shell": "linecast completion: неизвестная оболочка '{shell}'",
    "completion_shells": "Ожидалась одна из: {shells}",

    "link_description": "Создать (или удалить) короткие команды как ссылки на linecast",
    "link_dir_help": "куда поместить ссылки (по умолчанию: рядом с linecast)",
    "link_remove_help": "удалить ссылки, созданные этой командой",
    "link_in": "в {directory}:",
    "link_linked": "{name}: ссылка на linecast",
    "link_copied": "{name}: копия linecast",
    "link_kept": "ссылки уже есть: {names}",
    "link_refused": ("{name}: здесь установлено что-то другое, оставлено как есть (вместо "
                     "этого: alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} нет в вашем PATH.",
    "link_removed": "удалено: {names}",
    "link_none_removed": "удалять нечего",
    "link_not_ours": "{name}: не ссылка на linecast, оставлено как есть",
    "link_no_binary": ("Для linecast link нужен установленный исполняемый файл linecast; "
                       "запускайте его как `linecast link`, а не через python -m."),
    "link_not_a_directory": "{directory} — не каталог.",
    "link_cannot_write": ("Не удаётся записать в {directory}: {reason}. --dir помещает ссылки в "
                          "ваш собственный каталог из PATH, например ~/.local/bin."),

    "unknown_command": "linecast: неизвестная команда '{command}'",
    "did_you_mean": "Возможно, вы имели в виду '{command}'?",
    "run_help": "Подробнее: 'linecast --help'.",
    "place_not_found": "По запросу «{query}» мест не найдено.",
    "place_off_planet": ("«{query}» — не на этой планете: широта лежит в пределах от -90 до 90, "
                         "а долгота — от -180 до 180."),
    "search_failed": "Поиск не удался: {error}",
    "location_unknown": "Не удалось определить местоположение.",
    "weather_unavailable": "Не удалось получить данные о погоде.",
    "search_usage_flag": "Использование: {prog} --location LAT,LNG",
    "search_usage_or": "          или: linecast location set LAT,LNG",
    "search_usage": "Использование: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: недопустимый профиль '{profile}' — выберите {choices}",
    "maps_geocoder_unreachable": "maps: не удалось связаться с геокодером для {flag}",
    "radar_unknown_theme": "Неизвестная тема радара «{theme}». Темы: {themes}.",
    "radar_unknown_layers": "Неизвестный слой радара в «{layers}». Слои: temp, wind.",
    "radar_unknown_layer": "Неизвестный слой радара. Слои: radar, satellite.",
    "radar_unknown_source": "Неизвестный источник радара. Источники: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "не направление: {text}",
    "sky_not_found": "на небе нет ничего с названием {name}",
    "sky_not_found_near": "на небе нет ничего с названием {name}; может быть, {near}?",
    "tides_no_station_matching": ("По запросу «{query}» станций нет. `linecast tides --nearby` "
                                  "покажет ближайшие станции."),
    "tides_location_unknown": "Не удалось определить местоположение для поиска станции приливов.",
    "tides_no_station": ("В пределах 100 морских миль нет станции приливов, а глобальная модель "
                         "приливов здесь не действует (вдали от моря?)."),
    "tides_no_station_try": ("`linecast tides --nearby` покажет ближайшие станции; или "
                             "выполните `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Чтобы охватить больше станций, задайте LINECAST_TIDECHECK_KEY "
                             "(бесплатно на tidecheck.com)."),
    "tides_view_unavailable": ("{station}: {flag} недоступен — у этого источника нет прогнозов "
                               "на весь год; попробуйте --month"),
    "tides_nearest": "Ближайшие станции приливов:",
    "tides_more_stations": "... и ещё {n}",
    "tides_station_hint": "Открыть станцию: `linecast tides --station <id or name>`.",
    "unit_km": "км",
    # The count follows a colon, so no plural forms are needed
    "tidecheck_used": ("TideCheck: использовано бесплатных запросов за сегодня (UTC): {used} "
                       "из {limit}"),
    "tidecheck_spent": ("TideCheck: все бесплатные запросы за сегодня (UTC) израсходованы "
                        "({limit}); до сброса — только сохранённые результаты"),
    "tidecheck_sent": "TideCheck: отправлено запросов за сегодня (UTC): {used}",

    "doctor_description": ("Показать, где linecast хранит файлы, что он видит в терминале и "
                           "какие источники отвечают"),
    "doctor_offline_help": "не опрашивать источники",
    "doctor_json_help": "тот же отчёт одним объектом JSON, для сообщений об ошибках",

    "setting_fixed": "закреплено",
    "setting_overridden": "Сохранённая настройка ({saved}) переопределена: {source}.",
    "setting_run_to_fix": "Выполните {commands}, чтобы закрепить значение.",
    "setting_run_to_fix_one": "Выполните {commands}, чтобы закрепить один из вариантов.",
    "setting_run_auto_default": "Выполните '{command}', чтобы вернуться к значению по умолчанию.",
    "setting_run_auto_again": "Выполните '{command}', чтобы снова определять это по языку.",
    "setting_run_auto_instead": "Выполните '{command}', чтобы вместо этого определять это по языку.",
    "setting_help_show": "показать текущую настройку {name} (по умолчанию)",
    "setting_help_auto_language": "сбросить сохранённую настройку и определять её по языку",
    "config_unsaved": "Не удалось сохранить настройки в {path}: {reason}",
    "config_unreadable": ("файл не удаётся прочитать ({error}); исправьте или удалите его и "
                          "попробуйте снова"),
    "config_not_object": ("в файле нет объекта JSON; исправьте или удалите его и попробуйте "
                          "снова"),

    "location_description": "Показать или задать постоянное место вместо определения по IP",
    "location_help_set": "сохранить постоянное место",
    "location_help_place": "название места или 'lat,lng'",
    "location_help_auto": "сбросить постоянное место и определять его по IP",
    "location_help_search": "показать места по запросу",
    "location_help_query": "часть названия места",
    "location_auto_tag": "auto (по IP-адресу)",
    "location_run_auto": "Выполните 'linecast location auto', чтобы вернуться к определению по IP.",
    "location_set": "Место задано: {label} ({latlng})",
    "location_auto": "Место задано: auto (по IP-адресу)",

    "language_description": "Показать или задать язык, на котором говорит linecast",
    "language_help_action": ("показать текущий язык (по умолчанию), сохранить код языка или auto, "
                             "чтобы использовать язык терминала"),
    "language_epilog": ("Языки: {codes}; региональные варианты: {variants}. Подходит и название "
                        "локали (zh-TW — это zh-Hant, pt_BR — pt), а другой двухбуквенный код "
                        "сохраняется для источников, которые публикуют на этом языке (например, "
                        "предупреждения Индии), тогда как всё остальное остаётся на английском."),
    "language_invalid": "'{value}' — не код языка; выберите из: {codes}",
    "language_unspoken": ("на этом языке linecast не говорит: английский, кроме того, что "
                          "источник публикует на нём"),
    "language_default": "по умолчанию",
    "language_pick": "Выполните 'linecast language <code>', чтобы выбрать один из языков:",
    "language_variants": "или региональный вариант:",
    "language_run_auto": "Выполните 'linecast language auto', чтобы использовать язык терминала.",
    "language_set": "Язык задан: {code} ({name})",
    "language_auto_locale": "Язык задан: auto ({code} {name}, из {source})",
    "language_auto_english": "Язык задан: auto (английский)",

    "units_description": "Показать или задать единицы измерения",
    "units_help_metric": "градусы Цельсия, км/ч (в некоторых языках м/с), мм и метры везде",
    "units_help_imperial": "градусы Фаренгейта, мили в час, дюймы и футы везде",
    "units_help_auto": "сбросить сохранённые единицы и использовать единицы вашей страны",
    "units_auto_unknown": "auto: страна неизвестна, поэтому metric",
    "units_set_metric": "Единицы заданы: metric (°C, км/ч или м/с, мм, метры)",
    "units_set_imperial": "Единицы заданы: imperial (°F, мили в час, дюймы, футы)",
    "units_auto": "Единицы заданы: auto (metric; imperial в США)",

    "wind_description": "Показать или задать единицы скорости ветра в weather и radar",
    "wind_help_kmh": "километры в час, независимо от прочих единиц",
    "wind_help_ms": "метры в секунду, независимо от прочих единиц",
    "wind_help_mph": "мили в час, независимо от прочих единиц",
    "wind_help_kn": "узлы, независимо от прочих единиц",
    "wind_help_auto": "сбросить сохранённые единицы ветра и определять их по единицам и языку",
    "wind_auto_tag": "auto: единицы {units}, {code}",
    "wind_set": "Единицы скорости ветра заданы: {unit}",
    "wind_auto": "Единицы скорости ветра заданы: auto (по единицам и языку)",

    "clock_description": "Показать или задать формат времени (12- или 24-часовой)",
    "clock_help_12": "12-часовой формат везде",
    "clock_help_24": "24-часовой формат везде",
    "clock_help_auto": "сбросить сохранённый формат и использовать формат вашей страны",
    "clock_value": "{n}-часовой",
    "clock_auto_unknown": "auto: страна неизвестна, поэтому 24-часовой",
    "clock_set": "Формат времени задан: {n}-часовой",
    "clock_auto": "Формат времени задан: auto (по стране)",

    "week_description": "Показать или задать первый день недели в календаре Луны",
    "week_help_monday": "неделя везде начинается с понедельника",
    "week_help_sunday": "неделя везде начинается с воскресенья",
    "week_help_saturday": "неделя везде начинается с субботы",
    "week_help_auto": "сбросить сохранённый день и использовать первый день недели вашей страны",
    "week_auto_unknown": "auto: страна неизвестна, поэтому monday",
    "week_set": "Первый день недели задан: {week}",
    "week_auto": "Первый день недели задан: auto (по стране)",

    "dewpoint_description": "Показать или задать линию точки росы на почасовом графике",
    "dewpoint_help_off": "без линии точки росы на почасовом графике",
    "dewpoint_help_on": "точка росы бледной линией за почасовой кривой температуры",
    "dewpoint_help_auto": "сбросить сохранённую настройку (по умолчанию off)",
    "dewpoint_set": "Линия точки росы задана: {value}",
    "dewpoint_auto": "Линия точки росы задана: auto (по умолчанию off)",

    "dates_description": "Показать или задать календарь, в котором записываются даты",
    "dates_help_gregorian": "григорианские даты на любом языке",
    "dates_help_solar_hijri": ("даты по солнечной хиджре, гражданскому календарю Ирана, на "
                               "любом языке"),
    "dates_auto_tag": "auto: solar-hijri с --lang fa, иначе gregorian",
    "dates_set": "Календарь дат задан: {choice}, на любом языке",
    "dates_auto": "Календарь дат задан: auto (solar-hijri с --lang fa, иначе gregorian)",

    "digits_description": "Показать или задать цифры, которыми записываются числа",
    "digits_help_latin": "0-9 на любом языке",
    "digits_help_native": ("собственные цифры языка (в персидском ۰-۹); языков без своих цифр "
                           "это не касается"),
    "digits_auto_tag": "auto: собственные цифры языка, где они есть, иначе 0-9",
    "digits_set_latin": "Цифры заданы: 0-9 на любом языке",
    "digits_set_native": "Цифры заданы: собственные для каждого языка, где они есть",
    "digits_auto": "Цифры заданы: auto (собственные цифры языка, где они есть, иначе 0-9)",

    "icons_description": "Показать или задать набор значков",
    "icons_help_nerd": "глифы Nerd Font везде (ваш шрифт должен быть Nerd Font)",
    "icons_help_emoji": "стандартные эмодзи везде",
    "icons_help_plain": "простой Unicode везде",
    "icons_help_auto": "сбросить сохранённые значки и определять их по терминалу",
    "icons_detected": "Определено по терминалу; при выводе в конвейер всегда plain.",
    "icons_set_nerd": "Значки заданы: nerd (глифы Nerd Font)",
    "icons_set_emoji": "Значки заданы: emoji (стандартные эмодзи)",
    "icons_set_plain": "Значки заданы: plain (простой Unicode)",
    "icons_auto": "Значки заданы: auto (по терминалу)",

    "calendar_description": "Показать или задать традиционный календарь на панели Луны",
    "calendar_help_chinese": "农历 — месяцы от новолуний по UTC+8",
    "calendar_help_japanese": "旧暦 — те же правила по UTC+9",
    "calendar_help_korean": "음력 — те же правила по UTC+9",
    "calendar_help_vietnamese": "âm lịch — те же правила по UTC+7",
    "calendar_help_thai": "จันทรคติไทย — арифметика Suriyayart, с วันพระ и праздниками",
    "calendar_help_hawaiian": ("Kaulana Mahina — ночи от первого видимого серпа над Гавайскими "
                               "островами"),
    "calendar_help_samoan": ("Американское Самоа — ночи от первого видимого серпа над "
                             "Паго-Паго"),
    "calendar_help_chamorro": "Гуам — ночи от первого видимого серпа над Хагатной",
    "calendar_help_refaluwasch": ("Северные Марианские Острова — те же ночи, с названиями на "
                                  "чаморро и каролинском вместе"),
    "calendar_help_islamic": ("Умм аль-Кура — дата по хиджре по гражданскому правилу Саудовской "
                              "Аравии, с Рамаданом, Ураза-байрамом, Курбан-байрамом и другими "
                              "памятными днями"),
    "calendar_help_hebrew": ("Еврейский — дата по постоянному календарю, с Рош ха-Шана, Песахом "
                             "и другими праздниками"),
    "calendar_help_icelandic": ("Misseristal — недели лета и зимы старого исландского календаря, "
                                "его месяцы от Harpa до Einmánuður, а также дни и луны, у которых "
                                "есть имена"),
    "calendar_help_almanac": "Old Farmer's Almanac — садоводство по Луне и солунарные периоды",
    "calendar_help_none": "без строк календаря, независимо от языка",
    "calendar_help_auto": "сбросить сохранённый календарь и выбирать его по языку",
    "calendar_natural": ("chinese с --lang zh, japanese с ja, korean с ko, vietnamese с vi, "
                         "thai с th, islamic с fa, ar или ur, hebrew с he, icelandic с is; иначе "
                         "none"),
    "calendar_set_none": "Календарь выключен; на панели Луны остаются только строки фазы",
    "calendar_set_lunisolar": ("Календарь задан: {choice} — на панели Луны лунная дата, "
                               "солнечный сезон и ближайший праздник, на любом языке"),
    "calendar_set_hawaiian": ("Календарь задан: {choice} — панель Луны называет каждую ночь "
                              "(pō mahina, её anahulu и совет к ней), на любом языке"),
    "calendar_set_samoan": ("Календарь задан: {choice} — панель Луны называет каждую ночь по "
                            "лунному календарю Американского Самоа, от Masina Fou до Masina "
                            "Maunā, на любом языке"),
    "calendar_set_chamorro": ("Календарь задан: {choice} — панель Луны называет каждую ночь по "
                              "лунному календарю Гуама, от Sinahen Håcha до Sinahi, на любом "
                              "языке"),
    "calendar_set_refaluwasch": ("Календарь задан: {choice} — панель Луны называет каждую ночь "
                                 "по лунному календарю Северных Марианских Островов: название "
                                 "на чаморро и рядом на каролинском, на любом языке"),
    "calendar_set_islamic": ("Календарь задан: {choice} — на панели Луны дата по хиджре по "
                             "календарю Умм аль-Кура, следующий месяц и ближайший памятный день, "
                             "на любом языке"),
    "calendar_set_hebrew": ("Календарь задан: {choice} — на панели Луны дата по еврейскому "
                            "календарю, следующий месяц и ближайший праздник, на любом языке"),
    "calendar_set_icelandic": ("Календарь задан: {choice} — на панели Луны неделя лета или "
                               "зимы, месяц, а также дни и луны с именами по старому "
                               "исландскому календарю, на любом языке"),
    "calendar_set_thai": ("Календарь задан: {choice} — на панели Луны лунная дата, ближайший "
                          "วันพระ и ближайший праздник, на любом языке"),
    "calendar_set_almanac": ("Календарь задан: {choice} — на панели Луны садоводческое правило "
                             "Old Farmer's Almanac и солунарные периоды дня, на любом языке"),
    "calendar_auto": ("Календарь задан: auto (chinese с --lang zh, japanese с ja, korean с ko, "
                      "vietnamese с vi, thai с th, islamic с fa, ar или ur, hebrew с he, icelandic "
                      "с is; иначе none)"),

    "hours_description": "Показать или задать систему часов, по которой sunshine делит день",
    "hours_help_halachic": ("зманим по Гра: от восхода до заката двенадцать часов, с отметками "
                            "дня"),
    "hours_help_halachic_mga": ("зманим по Маген Авраам: от алот до цеит, по семьдесят две "
                                "минуты с каждой стороны"),
    "hours_help_roman": "двенадцать часов (horae) днём, четыре стражи (vigiliae) ночью",
    "hours_help_japanese": "不定時法 — шесть коку дня и шесть ночи, по колоколам Эдо",
    "hours_help_islamic": ("время намазов, от фаджра до иши, по методике страны, и пост в "
                           "Рамадан"),
    "hours_help_islamic_hanafi": "то же, с асром по ханафитскому мазхабу",
    "hours_help_islamic_shafii": "то же, с асром по шафиитскому мазхабу",
    "hours_help_method": "методика {name}",
    "hours_help_swahili": ("время суахили: saa 1 asubuhi в семь утра, saa 1 usiku в семь "
                           "вечера"),
    "hours_help_none": "без системы часов, независимо от языка",
    "hours_help_auto": "сбросить сохранённую систему часов и выбирать её по языку",
    "hours_natural": "swahili с --lang sw, иначе none",
    "hours_run_to_choose": "Выполните {commands}, чтобы делить день по одной из них.",
    "hours_run_auto": "Выполните '{command}', чтобы сбросить настройку.",
    "hours_set_none": "Система часов выключена; sunshine показывает гражданское время",
    "hours_set_halachic": ("Система часов задана: {choice} — sunshine делит день по зманим Гра: "
                           "двенадцать часов от восхода до заката и отметки дня от алот до цеит"),
    "hours_set_halachic_mga": ("Система часов задана: {choice} — sunshine делит день по зманим "
                               "Маген Авраам: двенадцать часов от алот до цеит, по семьдесят две "
                               "минуты до восхода и после заката"),
    "hours_set_roman": ("Система часов задана: {choice} — sunshine делит день на двенадцать "
                        "часов (horae) дня и четыре стражи (vigiliae) ночи"),
    "hours_set_japanese": ("Система часов задана: {choice} — sunshine делит день на шесть коку "
                           "дня и шесть ночи, от 明六つ до 暮六つ, как их отбивали колокола Эдо"),
    "hours_set_islamic": ("Система часов задана: {choice} — sunshine показывает время намазов, "
                          "от фаджра до иши, по методике страны, и пост в Рамадан"),
    "hours_set_swahili": ("Система часов задана: {choice} — sunshine показывает время суахили: "
                          "двенадцать часов с шести утра и двенадцать с шести вечера, saa 1 "
                          "asubuhi в семь"),
    "hours_set_islamic_hanafi": ("Система часов задана: {choice} — sunshine показывает время "
                                 "намазов с более поздним асром ханафитского мазхаба"),
    "hours_set_islamic_shafii": ("Система часов задана: {choice} — sunshine показывает время "
                                 "намазов с асром шафиитского мазхаба, независимо от страны"),
    "hours_set_method": ("Система часов задана: {choice} — sunshine показывает время намазов по "
                         "методике {name}, независимо от страны"),
    "hours_auto": "Система часов задана: auto (swahili с --lang sw, иначе none)",

    "culture_description": ("Показать или задать традицию неба для sky: чьи созвездия и названия "
                            "звёзд рисует карта неба"),
    "culture_help_none": "небо МАС, независимо от языка",
    "culture_help_auto": "сбросить сохранённую традицию и выбирать её по языку",
    "culture_natural": "chinese с --lang zh; иначе небо МАС",
    "culture_run_to_fix": ("Выполните 'linecast culture NAME', чтобы закрепить одну из них; "
                           "'linecast culture --help' их перечисляет."),
    "culture_set_none": "Традиция выключена; на карте неба остаются созвездия и названия МАС",
    "culture_set": ("Традиция задана: {choice} — карта неба рисует созвездия и названия звёзд "
                    "традиции «{title}» на любом языке"),
    "culture_auto": "Традиция задана: auto (chinese с --lang zh; иначе небо МАС)",
}


DOCTOR = {
    "paths": "пути",
    "terminal": "терминал",
    "preferences": "настройки",
    "environment": "окружение",
    "providers": "источники",
    "version": "версия",
    "platform": "платформа",
    "install": "установка",
    "settings": "файл настроек",
    "cache": "кэш",
    "map_tiles": "тайлы карт",
    "color": "цвет",
    "size": "размер",
    "icons": "значки",
    "glyph_check": "проверка глифов",
    "glyph_width": "ширина глифов",
    "theme": "тема",
    "right_to_left": "справа налево",
    "script_check": "письменности",
    "units": "единицы",
    "wind": "ветер",
    "clock": "формат времени",
    "dewpoint": "точка росы",
    "week": "неделя",
    "dates": "даты",
    "digits": "цифры",
    "location": "место",
    "language": "язык",
    "calendar": "календарь",
    "culture": "традиция неба",
    "hours": "система часов",
    "install_temporary": "временная (get.sh); `pip install linecast`, чтобы оставить",
    "settings_exists": "существует; {keys}",
    "settings_ignored": "{name} (не учитывается)",
    "settings_no_keys": "ключей нет",
    "not_created": "ещё не создан",
    # The count follows a colon, so no plural forms are needed
    "cache_exists": "существует; файлов: {count}, {size}",
    "more_than": "более {count}",
    # As Russian file managers write sizes
    "unit_b": "Б",
    "unit_kb": "кБ",
    "unit_mb": "МБ",
    "unit_gb": "ГБ",
    "cache_writable": "доступен для записи",
    "cache_not_writable": "НЕ доступен для записи ({reason})",
    "map_tiles_size": "из них {size} (предел {cap}, чистится при запуске maps)",
    "cache_legacy": ("старое расположение; ~/Library/Caches/linecast заменит его, когда этот "
                     "каталог будет удалён"),
    "size_unknown": "неизвестен (не терминал)",
    "unset": "не задана",
    # The location row's value: место задано
    "set": "задано",
    "not_tty": "stdout — не tty",
    "theme_classic": "фиксированная палитра (--classic-colors)",
    "theme_probed": "палитра терминала (получена запросом)",
    "theme_not_tty": "фиксированная палитра (без запроса: stdout — не tty)",
    "theme_no_answer": "фиксированная палитра (терминал не ответил на запрос)",
    "theme_tmux": "внутри {name}; передача палитры терминала требует tmux 3.6 или новее",
    "icons_nerd": "nerd font (в этом терминале глифы встроены)",
    "icons_emoji": ("emoji (интерактивный терминал; выполните 'linecast icons nerd', если ваш "
                    "шрифт — Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout — не tty)",
    "icons_plain_console": ("plain (неизвестно, умеет ли эта консоль рисовать эмодзи; "
                            "'linecast icons' выбирает набор)"),
    "glyphs_measured": "ответы самого терминала",
    "glyphs_assumed": "предполагается; терминал не ответил на запрос",
    "bidi_off": "не упорядочивается (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("терминал (LINECAST_BIDI=terminal) упорядочивает каждый фрагмент и "
                          "соединяет буквы там, где их расставляет linecast"),
    "bidi_terminal_known": ("{terminal} упорядочивает каждый фрагмент и соединяет буквы там, где "
                            "их расставляет linecast"),
    "bidi_misplaces": ("{terminal} рисует то, что идёт после текста справа налево, слишком "
                       "далеко вправо, и linecast не может это исправить; для персидского, "
                       "арабского или иврита используйте другой терминал"),
    "bidi_reads_backwards": ("если персидский, арабский или иврит читается задом наперёд, "
                             "собственная отрисовка bidi в терминале выключена; задайте "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast упорядочивает и соединяет буквы и просит терминал рисовать их "
                      "как есть"),
    "bidi_tmux": ("внутри tmux запрос доходит до внешнего терминала только с 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "приливы: {units} ({source})",
    "location_auto": "auto (по IP-адресу)",
    "nothing_set": "ничего не задано",
    "providers_skipped": "пропущено (--offline)",
}
