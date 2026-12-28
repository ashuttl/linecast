"""Ukrainian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Українська"


SETTINGS = {
    "decimal": ",",
    "plural": "east_slavic",
    "script": "CYRILLIC",
    "metric_wind": "m/s",
}


DAY_NAMES = ["пн", "вт", "ср", "чт", "пт", "сб", "нд"]


FULL_DAY_NAMES = ["понеділок", "вівторок", "середа", "четвер", "п’ятниця", "субота", "неділя"]


MONTHS = ["січ", "лют", "бер", "кві", "тра", "чер",
          "лип", "сер", "вер", "жов", "лис", "гру"]
FULL_MONTHS = ["січень", "лютий", "березень", "квітень", "травень", "червень",
               "липень", "серпень", "вересень", "жовтень", "листопад", "грудень"]


# As Ukrainian Wikipedia's "Іранський календар" writes them, lower-case
# like the other months
SOLAR_HIJRI_MONTHS = {
    "farvardin": "фарвардин",
    "ordibehesht": "ордібегешт",
    "khordad": "хордад",
    "tir": "тир",
    "mordad": "мордад",
    "shahrivar": "шагрівар",
    "mehr": "мегр",
    "aban": "абан",
    "azar": "азар",
    "dey": "дей",
    "bahman": "багман",
    "esfand": "есфанд",
    # Inside a date the month is in the genitive, in -а as the months'
    # names take it (листопада)
    "farvardin_in_date": "фарвардина",
    "ordibehesht_in_date": "ордібегешта",
    "khordad_in_date": "хордада",
    "tir_in_date": "тира",
    "mordad_in_date": "мордада",
    "shahrivar_in_date": "шагрівара",
    "mehr_in_date": "мегра",
    "aban_in_date": "абана",
    "azar_in_date": "азара",
    "dey_in_date": "дея",
    "bahman_in_date": "багмана",
    "esfand_in_date": "есфанда",
}


MOON_PHASES = ["Новий Місяць", "Зростаючий серп", "Перша чверть", "Зростаючий Місяць",
               "Повний Місяць", "Спадний Місяць", "Остання чверть", "Спадний серп"]


HELP = {
    "settings": "налаштування",
    "save_settings": "Зберегти зміни",
    "unsaved": "не збережено",
    "saved": "збережено",
    "settings_saved": "Збережено як типове.",
    "hint_colors": "кольори",
    "hint_mode": "режим",
    "hint_view": "змінити вигляд",
    "weather_views": "прогноз / місяць / рік",
    "month_colors": "температура / відхилення від середнього",
    "history_refresh": "оновити погодинну історію",
    "hint_help": "довідка",
    "key_wheel": "коліщатко",
    "key_space": "пробіл",
    "key_hover": "наведення",
    "key_click": "клік",
    "key_drag": "перетягування",
    "key_enter": "enter",
    "forecast": "гортати прогноз",
    "now": "повернутися до тепер",
    "alert": "прочитати попередження",
    "radar_hover": "прочитати попередження, температуру й вітер",
    "browser": "відкрити попередження у браузері",
    "refresh": "оновити прогноз",
    "time30": "зсунути час на 30 хвилин",
    "time15": "зсунути час на 15 хвилин",
    "year": "вигляд дня / року",
    "bar_colors": "кольори стовпців",
    "sun_times": "час сходу й заходу сонця",
    "turn_moon": "обернути Місяць",
    "hide_text": "сховати / показати текст",
    "calendar": "диск / календар",
    "months": "на місяць уперед чи назад",
    "years": "на рік уперед чи назад",
    "days": "на день уперед чи назад",
    "ends": "початок / кінець",
    "tide_views": "вигляд дня / місяця / року / складників",
    "tide_views_no_year": "вигляд дня / місяця",
    "tide_times": "вода о цій годині",
    "moon_times": "фаза та час сходу / заходу",
    "day": "відкрити день у вигляді диска",
    "look": "озирнутися",
    "target": "до об’єкта; ще раз — до його сходу",
    "figures": "фігури / назви сузір’їв",
    "cultures": "традиції неба",
    "calendars": "традиційні календарі",
    "play_time": "хід часу: година / день / тиждень за секунду",
    "compass": "дивитися на Пн, ПнС, С, ПдС, Пд, ПдЗ, З, ПнЗ",
    "zenith": "дивитися в зеніт",
    "moon": "дивитися на Місяць, коли він над обрієм",
    "frames": "кадр за кадром і пауза",
    "play": "відтворення / пауза (пауза повертає до тепер)",
    "temperature": "шар температури",
    "wind": "шар вітру",
    "alerts": "шар попереджень",
    "theme": "обрати тему",
    "satellite": "радар / супутник",
    "help_title": "клавіші",
    "help_close": "esc закрити",
    "help_pan": "пересунути",
    "help_hover": "розпізнати",
    "help_zoom": "масштаб",
    "help_search": "пошук",
    "help_keys": "цей список",
    "help_quit": "вийти",
}


WEATHER = {
    "month_temperature": "Температура за годинами",
    "month_departure": "Відхилення від годинного середнього за {span}",
    "month_from_average": "{value} від середнього",
    "month_at_average": "середнє",
    "month_estimate": "Нещодавня оцінка моделі",
    "month_repeat": "Повторювана година: середнє двох значень",
    "month_small": "Для цього вигляду потрібно щонайменше {cols} стовпців і {rows} рядків.",
    "month_loading": "Завантаження погодинної історії…",
    "month_unavailable": "Погодинна історія недоступна.",
    "month_partial": "Частина погодинної історії недоступна.",
    "month_average": "Середнє: та сама година, дати в межах семи днів, десять років.",
    "month_rows": "У невисоких вікнах два дні на рядок; наведіть вказівник для обох.",
    "month_missing": "Пропущені години залишаються порожніми; повторювані усереднюються.",
    "month_extremes": "Правий стовпець: найменше й найбільше годинне значення в рядку.",
    "today": "Сьогодні",
    "today_short": "сьог.",
    "forecast_stale": "Цей прогноз застарів ({day}); новіший отримати не вдалося.",
    "forecast_stale_at": "Цей прогноз застарів ({day}); новіший не вдалося отримати о {time}.",
    "forecast_fetching": "Отримання новішого прогнозу…",
    "loading": "Завантаження",
    "alerts_unavailable": "Не вдалося перевірити попередження.",
    "alerts_stale": "Попередження станом на {when}; новіші отримати не вдалося.",
    "retry_run": "Запустіть ще раз, щоб спробувати знову.",
    "retry_key": "Натисніть r, щоб спробувати знову.",
    "credit_forecast": "Дані про погоду: {source}",
    "credit_alerts": "Попередження: {source}",
    "credit_current": "Поточна погода: {source}",
    "credit_observed": "Спостереження о {time}: {place}, за {distance}",
    "precip_inch": "″",
    "metric_unit_sep": "\u00a0",
    "unit_kmh": "км/год",
    "unit_ms": "м/с",
    "unit_kn": "вуз",
    "unit_mm": "мм",
    "unit_km": "км",
    "unit_cm": "см",
    "feels": "відч.",
    "wind": "Вітер",
    "gusts": "пориви",
    "humidity": "Вологість",
    "chance": "ймовірність {p}",
    "chance_of": "ймовірність {what} {p}",
    "amount_between": "{amount} між {a} та {b}",
    "amount_all_day": "{amount} протягом дня",
    "cloud": "Хмарність {p}",
    "heaviest_around": "найсильніше близько {time}",
    "dew_pt": "Т. роси",
    "uv": "УФ",
    "aqi": "AQI",
    "until": "до {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Через високу вологість відчувається тепліше",
    "feels_sun": "Через сонце відчувається тепліше",
    "feels_wind": "Через вітер відчувається прохолодніше",
    "feels_dry": "Через сухе повітря відчувається прохолодніше",
    "feels_wind_cold": "Через вітер відчувається холодніше",
    "feels_dry_cold": "Через сухе повітря відчувається холодніше",
    "same_temp": "приблизно такою ж, як {ref_day}",
    "bit_warmer": "трохи вищою, ніж {ref_day}",
    "bit_cooler": "трохи нижчою, ніж {ref_day}",
    "warmer": "вищою, ніж {ref_day}",
    "cooler": "нижчою, ніж {ref_day}",
    "much_warmer": "значно вищою, ніж {ref_day}",
    "much_cooler": "значно нижчою, ніж {ref_day}",
    "today_subj": "Сьогодні",
    "tomorrow_subj": "Завтра",
    "yesterday": "учора",
    "today_ref": "сьогодні",
    "will_be": "{subject} максимальна температура буде {comparison}",
    "ending": "{desc} закінчиться {time}",
    "continuing": "{desc} триватиме весь день",
    "ending_becoming": "{desc} {peak_time} зміниться {peak_art}, а {time} опади припиняться",
    "continuing_becoming": "{desc} {peak_time} зміниться {peak_art}, опади триватимуть весь день",
    "starting": "{desc}, ймовірно, почнеться {time}",
    "starting_becoming": "{desc}, ймовірно, почнеться {time}, а {peak_time} зміниться {peak_art}",
    # Over a span of hours, or in a part of the day, nothing "starts":
    # "З 17:00 до 20:00, ймовірно, дощ", "Вночі, ймовірно, сніг"
    "starting_span": "{time}, ймовірно, {desc}",
    "starting_span_becoming": "{time}, ймовірно, {desc}, а {peak_time} {peak}",
    "starting_span_heavier": "{time}, ймовірно, {desc}, а {peak_time} посилиться",
    "shortly": "протягом години",
    "in_about_an_hour": "приблизно за годину",
    "in_a_couple_hours": "за кілька годин",
    "around": "близько {time}",
    "around_noon": "близько полудня",
    # "Близько", "з" and "до" all take the genitive, so one form of
    # noon and midnight serves every slot: "з полудня до 14:00"
    "around_tomorrow": "завтра близько {time}",
    "span_hours": "з {start} до {end}",
    "span_hours_tomorrow": "завтра з {start} до {end}",
    "noon": "полудня",
    "midnight": "півночі",
    "same_time": "тоді ж",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "до того часу",
    "overnight": "вночі",
    "early_tomorrow_morning": "завтра рано-вранці",
    "tomorrow_morning": "завтра вранці",
    "tomorrow_afternoon": "завтра вдень",
    "tomorrow_evening": "завтра ввечері",
    "on_day": "у {day}",
    "past_precip": "За останні 24\u00a0години випало {amt} {ptype}",
    "snow": "снігу",
    "rain": "дощу",
    "mixed_precip": "змішаних опадів",
    "Snow": "Сніг",
    "Rain": "Дощ",
    "Mix": "Суміш",
    "alert_unnamed": "Без назви",
    "q_to_close": "q — закрити",
    "o_to_open": "o — відкрити у браузері",
    "scroll": "прокрутка",
    "space_to_now": "пробіл, щоб повернутися до тепер",
    "hist_near_avg": "близько норми",
    "hist_above_avg": "{diff} вище норми",
    "hist_below_avg": "{diff} нижче норми",
    "avg": "норма",
    "of_water": "{amt} води",
    "degrees": "{n}\u00a0градусів",
    "warmer_by": "на {diff} вищою, ніж {ref_day}",
    "cooler_by": "на {diff} нижчою, ніж {ref_day}",
    "starting_chance": "{desc} може початися {time}",
    "starting_chance_becoming": "{desc} може початися {time} і {peak_time} змінитися {peak_art}",
    "starting_sure": "{desc} почнеться {time}",
    "starting_sure_becoming": "{desc} почнеться {time}, а {peak_time} зміниться {peak_art}",
    "continuing_night": "{desc} триватиме всю ніч",
    "continuing_night_becoming": "{desc} {peak_time} зміниться {peak_art}, опади триватимуть усю ніч",
    "more_later": "{time} знову {desc}",
    # The end is of the precipitation, as in "ending_becoming": the
    # sentence may have turned from one noun to another by then
    "starting_sure_span": "{time} очікується {desc}",
    "starting_ending": "{sentence}, опади припиняться {time}",
    "snow_about": "близько {amt}",
    "snow_about_inch": "близько дюйма",
    "snow_under_inch": "менше дюйма",
    "snow_by": "{time} випаде {amount} снігу",
    "snow_first": "спершу випаде {amount} снігу",
    "snow_more_ending": "{sentence}, випаде ще {amount}",
    "snow_more_by": "{sentence}, {time} випаде ще {amount}",
    # Not "всього", which before a figure reads as "only"
    "snow_in_all": "{sentence}, загалом {amount}",
    "fog_ending": "Туман розсіється {time}",
    "fog_continuing": "Туман триватиме весь день",
    "fog_continuing_night": "Туман триватиме всю ніч",
    "fog_starting": "{time} туман",
    "fog_starting_ending": "{time} туман, {end} розсіється",
    "then_early_morning": "рано-вранці",
    "then_morning": "вранці",
    "then_later_morning": "ближче до полудня",
    "then_afternoon": "вдень",
    "then_later_afternoon": "ближче до вечора",
    "then_evening": "ввечері",
    "then_later_evening": "ближче до ночі",
    "this_morning": "сьогодні вранці",
    "this_afternoon": "сьогодні вдень",
    "this_evening": "сьогодні ввечері",
    "tonight": "сьогодні вночі",
    "sky_clearing": "{time} проясниться",
    "sky_clouding": "{time} стане похмуро",
    "on_full_day": "у {day}",
    "rain_next_chance": "{time}, можливо, {desc}",
    "rain_next_likely": "{time}, ймовірно, {desc}",
    "rain_next": "{time} {desc}",
    "on_two_days": "{first} та {second}",
    "from_day_to_day": "{first} до {last}",
    "rain_run_heaviest": "{sentence}, найсильніше {day}",
    "tomorrow_and_day": "завтра та {second}",
    "from_tomorrow_to_day": "від завтра до {last}",
    "on_tomorrow": "завтра",
    "rain_run_with": "{sentence}, {day} з {with_art}",
    "rain_run_then": "{sentence}, а {day} {with}",
    "rain_run_heaviest_with": "{sentence}, найсильніше {day}, з {with_art}",
    "gusts_to": "{time} пориви вітру до {speed}",
    "with_gusts": "{sentence}, пориви вітру до {speed}",
    "freeze_tonight": "{time} температура опуститься нижче нуля, до {temp}",
    "freeze_light": "{time} температура опуститься нижче нуля",
    "feels_ahead_hot": "{time} за відчуттями буде до {temp}",
    "feels_ahead_hot_humid": "Через високу вологість {time} за відчуттями буде до {temp}",
    "feels_ahead_hot_sun": "Через сонце {time} за відчуттями буде до {temp}",
    "feels_ahead_cold": "{time} за відчуттями буде до {temp}",
    "feels_ahead_cold_wind": "Через вітер {time} за відчуттями буде до {temp}",
    "this_morning_by": "до полудня",
    "this_afternoon_by": "до вечора",
    "this_evening_by": "до ночі",
    "tonight_by": "до півночі",
    "tomorrow_morning_by": "до завтрашнього ранку",
    "tomorrow_afternoon_by": "до середини завтрашнього дня",
    "tomorrow_evening_by": "до завтрашнього вечора",
    "degrees_one": "{n}\u00a0градуса",
    "degrees_diff": "{n}\u00a0градусів",
    "degrees_diff_one": "{n}\u00a0градус",
    "degrees_diff_few": "{n}\u00a0градуси",
    "will_be_then": "Максимальна температура буде {comparison}",
    "high_up_to": "{time} температура підніметься до {temp}",
    "high_only_up_to": "{time} температура підніметься лише до {temp}",
    "highs_warmer": "{day} потеплішає",
    "highs_cooler": "{day} похолоднішає",
    "highs_much_warmer": "{day} значно потеплішає",
    "highs_much_cooler": "{day} значно похолоднішає",
    "highs_then_cooler": "{change}, а {then} знову похолоднішає",
    "highs_then_warmer": "{change}, а {then} знову потеплішає",
    "ending_heavier": "{desc} {peak_time} посилиться, а {time} закінчиться",
    "continuing_heavier": "{desc} триватиме весь день, а {peak_time} посилиться",
    "continuing_night_heavier": "{desc} триватиме всю ніч, а {peak_time} посилиться",
    "starting_heavier": "{desc}, ймовірно, почнеться {time}, а {peak_time} посилиться",
    "starting_sure_heavier": "{desc} почнеться {time}, а {peak_time} посилиться",
    "starting_chance_heavier": "{desc} може початися {time} і {peak_time} посилитися",
}


CONDITIONS = {
    0: "Ясно", 1: "Переважно ясно", 2: "Мінлива хмарність", 3: "Похмуро",
    45: "Туман", 48: "Туман з памороззю",
    51: "Слабка мряка", 53: "Мряка", 55: "Сильна мряка",
    56: "Крижана мряка", 57: "Крижана мряка",
    61: "Невеликий дощ", 63: "Дощ", 65: "Сильний дощ",
    66: "Крижаний дощ", 67: "Крижаний дощ",
    71: "Невеликий сніг", 73: "Сніг", 75: "Сильний сніг", 77: "Снігова крупа",
    80: "Короткочасний дощ", 81: "Короткочасний дощ", 82: "Сильна злива",
    85: "Короткочасний сніг", 86: "Сильний короткочасний сніг",
    95: "Гроза", 96: "Гроза", 99: "Гроза",
    "mostly_cloudy": "Хмарно з проясненнями",
}


PRECIP = {
    51: "слабка мряка", 53: "мряка", 55: "сильна мряка",
    56: "крижана мряка", 57: "крижана мряка",
    61: "невеликий дощ", 63: "дощ", 65: "сильний дощ",
    66: "крижаний дощ", 67: "крижаний дощ",
    71: "невеликий сніг", 73: "сніг", 75: "сильний сніг", 77: "снігова крупа",
    # Showers as Ukrhydromet writes them: a showery rain, and a
    # downpour only when heavy
    80: "невеликий короткочасний дощ", 81: "короткочасний дощ", 82: "злива",
    85: "короткочасний сніг", 86: "сильний короткочасний сніг",
    95: "гроза", 96: "гроза", 99: "гроза",
}


PRECIP_PARTITIVES = {
    51: "слабкою мрякою", 53: "мрякою", 55: "сильною мрякою",
    56: "крижаною мрякою", 57: "крижаною мрякою",
    61: "невеликим дощем", 63: "дощем", 65: "сильним дощем",
    66: "крижаним дощем", 67: "крижаним дощем",
    71: "невеликим снігом", 73: "снігом", 75: "сильним снігом", 77: "сніговою крупою",
    80: "невеликим короткочасним дощем", 81: "короткочасним дощем", 82: "зливою",
    85: "короткочасним снігом", 86: "сильним короткочасним снігом",
    95: "грозою", 96: "грозою", 99: "грозою",
}


PRECIP_RUNS = {95: "грози", 96: "грози", 99: "грози"}


ON_FULL_DAY = {2: "у середу", 4: "у п’ятницю", 5: "у суботу", 6: "у неділю"}


DAY_SPANS = {
    "and_first": {0: "у понеділок", 1: "у вівторок", 2: "у середу", 3: "у четвер", 4: "у п’ятницю", 5: "у суботу", 6: "у неділю"},
    "and_second": {0: "понеділок", 1: "вівторок", 2: "середу", 3: "четвер", 4: "п’ятницю", 5: "суботу", 6: "неділю"},
    "from": {0: "з понеділка", 1: "з вівторка", 2: "із середи", 3: "з четверга", 4: "з п’ятниці", 5: "із суботи", 6: "з неділі"},
    "to": {0: "понеділка", 1: "вівторка", 2: "середи", 3: "четверга", 4: "п’ятниці", 5: "суботи", 6: "неділі"},
}


LOCATIONS = {
    "locations": "Місця",
    "add": "Додати місце",
    "clear": "Очистити недавні місця",
    "loading": "Завантаження {name}…",
    "failed": "Не вдалося завантажити погоду для {name}. Спробуйте ще раз.",
    "save": "Зберегти {name} як типове місце",
    "saved": "{name} — типове місце для всіх подань.",
    "save_failed": "Не вдалося зберегти типове місце. Спробуйте ще раз.",
    "place_failed": "Не вдалося завантажити: {name}. Спробуйте ще раз.",
}


RADAR = {
    "loading": "завантаження…",
    "hint": "пробіл відтворення/пауза · прокрутка/←→ крок · +/- масштаб · перетягнути / wasd · 1 темп · 2 вітер · c тема · v супутник · q вийти",
    "theme": "тема",
    "now": "зараз",
    "near": "{dist} {unit} на {dir} від {name}",
    "unit_km": "км",
    "compass": "Пн ПнС С ПдС Пд ПдЗ З ПнЗ",
    "forecast": "прогноз",
    "echo_pct": "{pct}% відлуння",
    "cloud_pct": "{pct}% хмар",
    "water": "вода",
    "radar_unavailable": "радар недоступний ({err})",
    "credit_model": "Модель опадів {source} (тут немає радара)",
    "no_frames": "немає кадрів радара",
}


MAPS = {
    "unit_m": "м",
    "unit_km": "км",
    "unit_ft": "фт",
    "hint": "wasd · v вигляд · / пошук · ? довідка",
    "hint_route": "r маршрут · n очистити",
    "credit_terrain": "Рельєф: {source}",
    "credit_lights": "Вогні: {source}",
    "credit_clouds": "Хмари: {source}",
    "credit_lake_depths": "Глибини озер: {source}",
    "credit_directions": "Маршрути: {source}",
    "unavailable": "рельєф недоступний ({err})",
    "streets_unavailable": "тайли вулиць недоступні ({err})",
    "offline": "немає тайлів",
    "mode_terrain": "рельєф",
    "mode_street": "вулиці",
    # "сонце над Парижем" would decline the place name; the sun is at
    # the zenith there, and the place follows a colon.
    "sun_over": "сонце в зеніті: {place}",
    "search_prompt": "пошук місць",
    "search_dest_prompt": "пошук пункту призначення",
    "search_origin_prompt": "пошук відправної точки",
    "search_hint": "↑↓ вибір · enter перейти · esc закрити",
    "search_none": "нічого не знайдено",
    "search_error": "пошук недоступний",
    "dir_wait": "прокладання…",
    "dir_none": "маршруту немає",
    "dir_unavailable": "маршрути недоступні",
    "profile_car": "автомобілем",
    "profile_bike": "велосипедом",
    "profile_foot": "пішки",
    "dir_from": "з",
    "dir_to": "до",
    "dir_mode": "спосіб",
    "steps_hint": "↑↓ крок · esc закрити",
    "help_zoom_pointer": "масштаб біля вказівника",
    "help_reset": "на початок",
    "help_view": "вулиці · рельєф",
    "help_labels": "підписи й лінії",
    "help_sky": "денне світло · хмари",
    "sky_daylight": "денне світло",
    "sky_clouds": "хмари",
    "help_spin": "обертати глобус",
    "help_directions": "маршрут",
    "help_origin": "задати відправну точку",
    "help_profile": "спосіб пересування",
    "poi_airport": "аеропорт",
    "poi_peak": "вершина",
    "poi_station": "станція",
    "poi_hospital": "лікарня",
    "poi_civic": "установа · школа",
    "poi_lodging": "житло",
    "poi_notable": "музей · пам’ятка",
    "poi_worship": "храм",
    "poi_ferry": "пором · марина",
    "poi_other": "місце",
    "poi_capital": "столиця",
    "hov_motorway": "автомагістраль",
    "hov_ramp": "з’їзд",
    "hov_trunk": "магістральна дорога",
    "hov_primary": "головна дорога",
    "hov_secondary": "другорядна дорога",
    "hov_minor": "вулиця",
    "hov_service": "службовий проїзд",
    "hov_path": "стежка",
    "hov_rail": "залізниця",
    "hov_transit": "лінія транспорту",
    "hov_ferry": "пором",
    "hov_river": "річка",
    "hov_stream": "струмок",
    "hov_runway": "злітна смуга",
    "hov_taxiway": "руліжна доріжка",
    "hov_border": "кордон",
    "hov_coast": "берегова лінія",
    "hov_water": "вода",
    "hov_park": "парк",
    "hov_building": "будівля",
    "hov_urban": "забудова",
}


TIDES = {
    "space_to_now": "пробіл, щоб повернутися до тепер",
    "waves": "Хвилі",
    "swell": "Зиб",
    "water": "Вода",
    "tide_model": "Модель припливів Open-Meteo",
    "model_point": "Модель припливів",
    "station_id": "Станція {id}",
    "loading": "Завантаження",
    "no_tides": "Немає прогнозу припливів для {name}.",
    "load_failed": "Не вдалося завантажити припливи для {name}. Спробуйте ще раз.",
    "high": "Приплив",
    "low": "Відплив",
    "no_data": "Немає даних про припливи",
    # Ukrhydrometcentre's term for the level where flooding begins
    "flood_stage": "небезпечна відмітка",
    "highest_on": "максимум {h} {date}",
    "predicted": "прогноз",
    "measured": "виміряно",
    "modeled": "модель",
    "makeup_headline": "Що тут рухає припливами",
    "makeup_twice": "Двічі на добу",
    "makeup_once": "Раз на добу",
    "makeup_moon": "Місяць",
    "makeup_sun": "Сонце",
    "makeup_distance": "Відстань до Місяця",
    # "Нахил Місяця" would read as a tilted crescent; this says not over the equator
    "makeup_moon_tilt": "Місяць не над екватором",
    "makeup_sun_tilt": "Сонце не над екватором",
    "makeup_key_size": "Кожна висота — половина різниці між відпливом і припливом від цієї причини.",
    "makeup_key_gain": "× порівнює її з тим, що та сама причина дала б в ідеальному океані.",
    "makeup_key_sea": "Форма й глибина моря змінюють те, якою ця висота виходить тут.",
    "makeup_key_phases": "новий, повний Місяць",
    # б for найближче: п (перигей) would sit beside the compass's Пн and Пд
    "makeup_mark_near": "б",
    "makeup_key_near": "Місяць найближче",
    "makeup_key_far": "найдалі на північ, південь",
    "makeup_key_equator": "над екватором",
}


SUNSHINE = {
    "today": "сьогодні",
    "in_day": "через {n} день",
    "in_days_few": "через {n} дні",
    "in_days": "через {n} днів",
    "day_ago": "{n} день тому",
    "days_ago_few": "{n} дні тому",
    "days_ago": "{n} днів тому",
    "sky_night": "ніч",
    "sky_astronomical": "астрономічні сутінки",
    "sky_nautical": "навігаційні сутінки",
    "sky_civil": "цивільні сутінки",
    "sky_astronomical_dawn": "астрономічний світанок",
    "sky_nautical_dawn": "навігаційний світанок",
    "sky_civil_dawn": "цивільний світанок",
    "sky_day": "день",
    "midnight_sun": "полярний день",
    "polar_night": "полярна ніч",
    "solar_noon": "сонячний полудень",
    "sunrise": "схід сонця",
    "sunset": "захід сонця",
}


HOURS = {"night": "ніч", "in_time": "через {dur}", "koku": "1 коку", "fast": "піст",
         "midnight": "північ", "iftar": "іфтар",
         # As Ukrainian Jewish calendars head the Friday column
         "candles": "свічки", "candle_lighting": "запалювання свічок"}


# The koku glossed by their bells: the time of day as an adjective
# before the count of strokes, so "п’ять ранку" is not read as 5 a.m.
EDO_HOURS = {
    "ake_mutsu": "світанкові шість",
    "ake_mutsu_full": "світанкові шість, година Кролика",
    "asa_itsutsu": "ранкові п’ять",
    "asa_itsutsu_full": "ранкові п’ять, година Дракона",
    "asa_yotsu": "ранкові чотири",
    "asa_yotsu_full": "ранкові чотири, година Змії",
    "hiru_kokonotsu": "полуденні дев’ять",
    "hiru_kokonotsu_full": "полуденні дев’ять, година Коня",
    "hiru_yatsu": "денні вісім",
    "hiru_yatsu_full": "денні вісім, година Кози",
    "yuu_nanatsu": "вечірні сім",
    "yuu_nanatsu_full": "вечірні сім, година Мавпи",
    "kure_mutsu": "сутінкові шість",
    "kure_mutsu_full": "сутінкові шість, година Півня",
    "yoru_itsutsu": "нічні п’ять",
    "yoru_itsutsu_full": "нічні п’ять, година Собаки",
    "yoru_yotsu": "нічні чотири",
    "yoru_yotsu_full": "нічні чотири, година Свині",
    "yoru_kokonotsu": "опівнічні дев’ять",
    "yoru_kokonotsu_full": "опівнічні дев’ять, година Щура",
    "yoru_yatsu": "нічні вісім",
    "yoru_yatsu_full": "нічні вісім, година Бика",
    "akatsuki_nanatsu": "досвітні сім",
    "akatsuki_nanatsu_full": "досвітні сім, година Тигра",
}


# As Ukrainian Wikipedia names them (Фаджр, Аср, Магриб, Іша) and
# Ukrainian prayer timetables print them
PRAYERS = {
    "imsak": "Імсак",
    "fajr": "Фаджр",
    "dhuhr": "Зухр",
    "asr": "Аср",
    "maghrib": "Магриб",
    "isha": "Іша",
}


MOON = {
    "illuminated": "освітлено {pct}%",
    "age": "день {age} з {total}",
    "lunar_age": "вік Місяця {age} д",
    "up_now": "Над обрієм",
    "above_horizon": "{alt}° над обрієм",
    "below_horizon": "Під обрієм",
    "moonrise": "Схід Місяця",
    "moonset": "Захід Місяця",
    "in_days": "через {days} д",
    "begins_at_sunset": "починається із заходом сонця",
    "in_time": "через {dur}",
    "year_day": "День {n} з {total}",
    "week_of_summer": "{n}-й тиждень літа",
    "week_of_winter": "{n}-й тиждень зими",
    "light_of_moon": "Місяць росте",
    "dark_of_moon": "Місяць спадає",
    "good_for": "Сприятливо: {things}",
    "hold_off": "Зачекайте: {things}",
    "light_good": "сівба надземних культур, щеплення, пересаджування",
    "light_hold": "коренеплоди",
    "dark_good": "коренеплоди, обрізання, прополювання",
    "dark_hold": "сівба надземних культур",
    "solunar_major": "Солунар головний",
    "solunar_minor": "другорядний",
    "spring_equinox": "Весняне рівнодення",
    "summer_solstice": "Літнє сонцестояння",
    "autumn_equinox": "Осіннє рівнодення",
    "winter_solstice": "Зимове сонцестояння",
    # Numbered labels, the number after the noun ("розділ 8"), so no
    # ordinal ending is needed; the extra month is "високосний"
    "lunar_date": "місяць {month}, день {day}",
    "lunar_date_leap": "високосний місяць {month}, день {day}",
    "lunar_month_start": "м{month}",
    "thai_month": "місяць {month}",
    "thai_waxing": "{month} · день {day} зростаючого Місяця",
    "thai_waning": "{month} · день {day} спадного Місяця",
    # ZODIAC holds the animals in the genitive: Рік Коня
    "animal_year": "Рік {animal}",
    # วันพระ, the uposatha day, in the usual transliteration of Thai
    "wan_phra": "Ван Пхра",
    "wan_phra_today": "Сьогодні Ван Пхра",
    # The month stays in the nominative, as the code-built Solar Hijri
    # date ("1 мегр 1405") has it, since the same name heads the month
    # grid and the panel's coming month; р. х. is рік хіджри
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "р. х.",
    "year_turn": "Навруз {year}",
    "hebrew_date": "{day} {month} {year}",
    # In apposition, the month stays in the nominative: Рош Ходеш елул
    "rosh_chodesh": "Рош Ходеш {month}",
}


MOON_CALENDARS = {
    "chinese": "китайський",
    "japanese": "японський",
    "korean": "корейський",
    "vietnamese": "в’єтнамський",
    "thai": "тайський",
    "hawaiian": "гавайський",
    "samoan": "самоанський",
    "chamorro": "чаморро",
    "refaluwasch": "каролінський",
    "islamic": "ісламський",
    "hebrew": "єврейський",
    "icelandic": "ісландський",
    "almanac": "Old Farmer's Almanac",
    "none": "немає",
}


# The names in 24 сезони колеса року (Ґао Чвеньсян and Шао Мінь, tr.
# М. Нікулін; Kyiv: Сафран, 2020), the one Ukrainian set in print,
# translated from the English edition.  Where the book loses the Chinese
# sense the name is ours: Пробудження комах for 惊蛰, where the book's
# Пробудження життя drops the insects.  The equinoxes and solstices as
# MOON names them, as the book does.
SOLAR_TERMS = {
    "spring_equinox": "Весняне рівнодення",
    "clear_and_bright": "Дні чистого світла",
    "grain_rain": "Зерновий дощ",
    "start_of_summer": "Початок літа",
    "grain_buds": "Наливання зерна",
    "grain_in_ear": "Визрівання зерна",
    "summer_solstice": "Літнє сонцестояння",
    "minor_heat": "Легка спека",
    "major_heat": "Сильна спека",
    "start_of_autumn": "Початок осені",
    "end_of_heat": "Спадання спеки",
    "white_dew": "Біла роса",
    "autumn_equinox": "Осіннє рівнодення",
    "cold_dew": "Холодна роса",
    "frosts_descent": "Заморозки",
    "start_of_winter": "Початок зими",
    "minor_snow": "Слабкий снігопад",
    "major_snow": "Сильний снігопад",
    "winter_solstice": "Зимове сонцестояння",
    "minor_cold": "Легкі холоди",
    "major_cold": "Сильні холоди",
    "start_of_spring": "Початок весни",
    "rain_water": "Весняний дощ",
    "awakening_of_insects": "Пробудження комах",
}


# Ukrainian Wikipedia's titles where it has one (Свято ліхтарів, Свято
# човнів-драконів, Свято двох дев’яток, Цукімі, Тано, Чхусок, Тет); the
# rest transliterated as Ukrainian writes Chinese, Japanese, Korean and
# Vietnamese names
LUNAR_FESTIVALS = {
    "chinese_new_year": "Китайський Новий рік",
    "lantern_festival": "Свято ліхтарів",
    "dragon_boat": "Свято човнів-драконів",
    "qixi": "Цісі",
    "mid_autumn": "Свято середини осені",
    "double_ninth": "Свято двох дев’яток",
    "tsukimi": "Цукімі",
    "jusanya": "Дзюсан’я",
    "seollal": "Соллаль",
    "daeboreum": "Теборим",
    "dano": "Тано",
    "chuseok": "Чхусок",
    "tet": "Тет",
    "tet_nguyen_tieu": "Тет Нгуєн Тієу",
    "hung_kings": "День королів Хунгів",
    "tet_doan_ngo": "Тет Доан Нго",
    "vu_lan": "Ву Лан",
    "tet_trung_thu": "Свято середини осені",
    # Ông Táo về trời: the hearth gods go up to heaven
    "kitchen_gods": "Проводи богів вогнища",
}


# Ukrainian Wikipedia's Лойкратхонг and Сонгкран; the rest in the same
# Thai forms
THAI_FESTIVALS = {
    "makha": "Макха Буча",
    "visakha": "Вісакха Буча",
    "asalha": "Асанха Буча",
    "khao_phansa": "Кхао Пханса",
    "ok_phansa": "Ок Пханса",
    "loy_krathong": "Лойкратхонг",
    "songkran": "Сонгкран",
}


PACIFIC_COUNSEL = {
    "source": "Джерело: {site}",
}


# In the genitive, for animal_year: Рік Коня
ZODIAC = {
    "rat": "Щура",
    "ox": "Бика",
    "tiger": "Тигра",
    "rabbit": "Кролика",
    "dragon": "Дракона",
    "snake": "Змії",
    "horse": "Коня",
    "goat": "Кози",
    "monkey": "Мавпи",
    "rooster": "Півня",
    "dog": "Собаки",
    "pig": "Свині",
}


# Ukrainian Wikipedia's "Мусульманський календар", lower-case like the
# other months
HIJRI_MONTHS = {
    "muharram": "мухаррам",
    "safar": "сафар",
    "rabi_al_awwal": "рабі-аль-авваль",
    "rabi_al_thani": "рабі-ассані",
    "jumada_al_ula": "джумада-аль-уля",
    "jumada_al_thani": "джумада-аль-ахіра",
    "rajab": "раджаб",
    "shaban": "шаабан",
    "ramadan": "рамадан",
    "shawwal": "шавваль",
    "dhu_al_qadah": "зуль-каада",
    "dhu_al_hijjah": "зуль-хіджжа",
    # Inside a date the one-word names take the genitive, as Ukrainian
    # Wikipedia writes "10 мухаррама", "6 шаабана"; the compound names
    # stay as they are
    "muharram_in_date": "мухаррама",
    "safar_in_date": "сафара",
    "rajab_in_date": "раджаба",
    "shaban_in_date": "шаабана",
    "ramadan_in_date": "рамадана",
    "shawwal_in_date": "шавваля",
}


# Ukrainian Wikipedia's titles (Рамазан-байрам for Eid al-Fitr)
HIJRI_OBSERVANCES = {
    "new_year": "Мусульманський Новий рік",
    "ashura": "Ашура",
    "mawlid": "Мавлід",
    "ramadan": "Початок Рамадану",
    "qadr": "Ніч аль-Кадр",
    "eid_fitr": "Рамазан-байрам",
    "arafah": "День Арафат",
    "eid_adha": "Курбан-байрам",
}


# Ukrainian Wikipedia's Навруз, Мехреґан and Чахаршанбе-Сурі; the rest
# transliterated as those are
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Навруз",
    "sizdah_bedar": "Сіздах-бедар",
    "tirgan": "Тірґан",
    "mehregan": "Мехреґан",
    "yalda": "Ніч Ялда",
    "sadeh": "Саде",
    "chaharshanbe_suri": "Чахаршанбе-Сурі",
}


SKY = {
    "sun": "Сонце", "moon": "Місяць",
    "mercury": "Меркурій", "venus": "Венера", "mars": "Марс",
    "jupiter": "Юпітер", "saturn": "Сатурн", "uranus": "Уран",
    "neptune": "Нептун",
    "facing": "погляд на {dir}",
    "field_of_view": "поле {deg}°",
    "overhead": "у зеніті",
    "planets_none": "планет над обрієм немає",
    "star": "зоря",
    # блиск, the word Ukrainian star charts use for an object's magnitude
    "magnitude": "блиск {mag}",
    "search_prompt": "назва або номер у каталозі",
    "search_none": "нічого з такою назвою",
    "rises_at": "{name} сходить о {time} на {dir}",
    "never_rises": "{name} тут ніколи не сходить",
    "search_jump": "enter ще раз, щоб перейти до цієї миті",
    "tradition": "традиція",
}


SKY_CULTURES = {
    "anutan": "Анута",
    "belarusian": "білоруська",
    "blackfoot": "Чорноногі",
    "boorong": "Бурунг",
    "bugis": "Бугіс",
    "chinese": "китайська",
    "chinese-modern": "китайська сучасна",
    "hawaiian": "гавайська",
    "indian": "ведична (Індія)",
    "japanese": "японські місячні стоянки",
    "mandar": "Мандар",
    "maori": "маорійська",
    "mongolian": "монгольська",
    "norse": "скандинавська",
    "romanian": "румунська",
    "ruelle": "Рюель",
    "sami": "саамська",
    "siberian": "сибірська",
    "tongan": "тонганська",
    "tukano": "Тукано",
    "snt": "західна (Sky & Telescope)",
    "rey": "західна (H.A.Rey)",
}


# Ukrainian Wikipedia's "Єврейський календар", lower-case like the other
# months
HEBREW_MONTHS = {
    "nisan": "нісан",
    "iyar": "іяр",
    "sivan": "сиван",
    "tammuz": "таммуз",
    "av": "ав",
    "elul": "елул",
    "tishrei": "тішрей",
    "cheshvan": "хешван",
    "kislev": "кіслев",
    "tevet": "тевет",
    "shevat": "шват",
    "adar": "адар",
    "adar_2": "адар II",
    "adar_1": "адар I",
    # Inside a date the month is in the genitive, as the article's own
    # dates are (15-го нісана, 5 іяра, 1-го тішрея)
    "nisan_in_date": "нісана",
    "iyar_in_date": "іяра",
    "sivan_in_date": "сивана",
    "tammuz_in_date": "таммуза",
    "av_in_date": "ава",
    "elul_in_date": "елула",
    "tishrei_in_date": "тішрея",
    "cheshvan_in_date": "хешвана",
    "kislev_in_date": "кіслева",
    "tevet_in_date": "тевета",
    "shevat_in_date": "швата",
    "adar_in_date": "адара",
    "adar_2_in_date": "адара II",
    "adar_1_in_date": "адара I",
}


# Ukrainian Wikipedia's titles
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Рош га-Шана",
    "yom_kippur": "Йом Кіпур",
    "sukkot": "Сукот",
    "shemini_atzeret": "Шміні Ацерет",
    "simchat_torah": "Сімхат Тора",
    "shemini_atzeret_simchat_torah": "Шміні Ацерет / Сімхат Тора",
    "hanukkah": "Ханука",
    "tu_bishvat": "Ту бі-Шват",
    "purim": "Пурим",
    "pesach": "Песах",
    "shavuot": "Шавуот",
    "tisha_bav": "Тиша бе-ав",
}


# The command line.  "Панель Місяця" and "карта неба" stand for the moon
# and sky views, and "календар" for the moon's month view, so the Moon
# itself never "shows" anything and Місяць never meets місяць; a slotted
# value follows a colon or a dash, or stands in quotes, so nothing has
# to decline it.  Типово is the default, as Ukrainian software says it.
CLI = {
    "or_two": "{first} або {last}",
    "or_more": "{rest} або {last}",

    "usage_description": ("linecast {version} — погода, сонячне світло, Місяць, небо, припливи, "
                          "радар і карти в терміналі"),
    "section_commands": "команди",
    "section_settings": "налаштування (без значення — показати, зі значенням — зберегти)",
    "section_housekeeping": "службові",
    "usage_epilog": ("На один запуск прапорець замінює налаштування: --location \"Львів\" або "
                     "41.88,-87.63, --lang fr, --imperial, --24h. Будь-яка команда з --help "
                     "покаже свої параметри."),
    "moon_tonight": "{icon} {name}, освітлено {percent}",
    "blurb_weather": "Погода зараз, хід температури, прогноз, попередження",
    "blurb_sunshine": "Шлях сонця небом, від світанку до смерку або за рік",
    "blurb_moon": "Місяць сьогодні, його схід і захід, календар фаз",
    "blurb_sky": "Зорі, планети й Чумацький Шлях над вами, як їх видно",
    "blurb_tides": "Припливи найближчої станції, а де її немає — за моделлю",
    "blurb_radar": "Метеорадар на карті: остання година й наступна",
    "blurb_maps": "Карти вулиць, рельєф із відмиванням і маршрути",
    "blurb_link": "Короткі команди weather, moon, … поруч із linecast",
    "blurb_doctor": "Де файли, що вміє термінал, які джерела відповідають",
    "blurb_completion": "Скрипт автодоповнення для bash, zsh, fish або nushell",
    "blurb_location": "Постійне місце замість визначеного за IP-адресою",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: одиниці швидкості вітру, незалежно від інших",
    "blurb_clock": "12-годинний або 24-годинний формат",
    "blurb_week": "{choices}: перший день тижня в календарі Місяця",
    "blurb_dewpoint": "{choices}: точка роси блідою лінією за погодинною кривою температури",
    "blurb_dates": "{choices}, для запису дат (у перській типово solar-hijri)",
    "blurb_digits": "latin (0-9) або native, для запису чисел (у перській типово native, ۰-۹)",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: традиційний календар на панелі Місяця",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong і ще сімнадцять або none: "
                      "чиї сузір’я малює карта неба"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili або none: "
                    "система годин, за якою sunshine ділить день"),

    "argparse_usage": "використання: ",
    "argparse_options": "параметри",
    "argparse_positionals": "позиційні аргументи",
    "argparse_error": "{prog}: помилка: {message}",

    "help_flag": "показати цю довідку та вийти",
    "version_flag": "показати номер версії програми та вийти",
    "debug_flag": "виводити діагностику в stderr",

    "view_epilog": ("В інтерактивному режимі натисніть ?, щоб побачити клавіші; Esc закриває "
                    "довідку."),
    "group_units_clock_language": "одиниці, формат часу й мова",
    "group_units_language": "одиниці й мова",
    "group_clock_language": "формат часу й мова",
    "group_language": "мова",
    "group_icons_colors": "піктограми й кольори",
    "group_output": "виведення",
    "group_other": "інше",

    "location_help": "місце: 'lat,lng' або назва",
    "celsius_help": "температура за Цельсієм, незалежно від інших одиниць",
    "fahrenheit_help": "температура за Фаренгейтом, незалежно від інших одиниць",
    "kn_knots": "kn (вузли)",
    "wind_units_help": ("{choices}\nШвидкість вітру в цих одиницях, незалежно від інших. "
                        "Типово: mph з імперськими одиницями; з метричними — m/s у мовах, чиї "
                        "прогнози подають її так, інакше km/h; 'linecast wind' зберігає вибір"),
    "clock_24_help": "24-годинний формат часу",
    "clock_12_help": "12-годинний формат часу",
    "lang_help": ("{codes}; або регіональний варіант: {variants}\nМова, якою говорить "
                  "linecast. Типово: мова термінала; 'linecast language' зберігає вибір"),
    "icons_help": ("гліфи Nerd Font, стандартні емодзі або простий Unicode. Типово: те, що може "
                   "показати термінал; 'linecast icons' зберігає вибір"),
    "classic_colors_help": "фіксована палітра замість підібраної під кольори термінала",
    "print_help": "вивести один раз замість інтерактивного режиму",
    "width_help": ("ширина виведення в комірках або у відсотках від термінала, наприклад 80 або "
                   "50% (передбачає --print)"),
    "height_help": ("висота виведення в комірках або у відсотках від термінала, наприклад 24 або "
                    "50% (передбачає --print)"),
    "oneline_help": "один рядок, для рядка стану або запрошення оболонки",
    "prose_help": "вивести прогноз текстом; разом з --oneline — після однорядкового зведення",
    "json_help": "машиночитне виведення в JSON (передбачає --print)",
    "search_help": "знайти місце й вийти",

    "zoom_invalid": "очікувалося число градусів більше за 0, отримано {value}",
    "dimension_invalid": "очікувалася додатна кількість комірок або відсоток (0 < % <= 100)",
    "wind_units_invalid": "очікувалося {choices}, отримано {value}",
    "flags_together": "{first} не можна поєднувати з {second}",
    "size_flags_together": ("--width і --height задають розмір вигляду; з {flags} їх не можна "
                            "використовувати"),
    "view_flag_refused_today": ("{flag} не підтримує {mode} ({flag} відкриває вигляд; {mode} "
                                "описує сьогоднішній день)"),
    "view_flag_refused_now": ("{flag} не підтримує {mode} ({flag} відкриває вигляд; {mode} "
                              "описує поточну мить)"),

    "weather_metric_help": ("метричні одиниці: градуси Цельсія, км/год (м/с у мовах, де так "
                            "прийнято), мм"),
    "weather_imperial_help": "імперські одиниці: градуси Фаренгейта, милі на годину, дюйми",
    "weather_temp_range_help": ("шкала графіка температури: типовий рік у цьому місці (climate), "
                                "лише цей прогноз (forecast) або від -40 до 50 °C (world). "
                                "Типово: auto, тобто climate, якщо вікно досить високе"),
    "weather_no_shading_help": "без затінення дня й ночі за погодинним графіком",
    "weather_dewpoint_help": "точка роси блідою лінією за погодинною кривою температури",
    "weather_year_help": ("відкрити вигляд року: максимуми, мінімуми й опади на тлі останніх "
                          "десяти років (v перемикає прогноз / місяць / рік)"),
    "weather_month_help": ("відкрити погодинну температуру цього місяця (стрілки гортають "
                           "місяці; m перемикає температуру / відхилення)"),
    "weather_month_departure_help": ("відкрити відхилення цього місяця від погодинного "
                                     "середнього за десять років"),

    "tides_metric_help": "висоти в метрах",
    "tides_imperial_help": "висоти у футах",
    "tides_location_help": ("шукати найближчу станцію до 'lat,lng' або до місця за назвою, а не "
                            "до вашого місцезнаходження"),
    "tides_station_help": "код або назва станції (будь-яке джерело)",
    "tides_search_help": "знайти станцію й вийти; без запиту — те саме, що --nearby",
    "tides_nearby_help": "показати найближчі станції припливів і вийти",
    "tides_month_help": ("відкрити вигляд місяця: рядок припливів на кожен день (v перемикає "
                         "вигляди)"),
    "tides_year_help": ("відкрити вигляд року: прогноз добового розмаху й виміряні крайні "
                        "значення, де вони є; потрібне джерело з прогнозами на весь рік"),
    "tides_makeup_help": ("відкрити вигляд складників: причини припливу за місяць, рік і довгий "
                          "цикл Місяця; потрібне джерело з прогнозами на весь рік"),

    "sunshine_no_text_help": ("сховати пояснювальний текст, залишивши місце й годинник "
                              "(t перемикає)"),
    "sunshine_year_help": ("відкрити вигляд року: кожен день року — стовпець денного й нічного "
                           "неба (v перемикає вигляди)"),
    "sunshine_dst_help": ("у вигляді року показувати переведення годинника сходинками, кожен "
                          "день у своєму зсуві від UTC (типово: сьогоднішній зсув увесь рік)"),
    "sunshine_hours_help": ("{choices}\nДілить день на години однієї з традицій. Час намазів "
                            "за певною методикою чи мазхабом, як-от islamic-mwl, перелічено в "
                            "'linecast hours --help'. Типово: система вашої мови, якщо вона є; "
                            "'linecast hours' зберігає вибір"),

    "moon_no_text_help": "сховати текст вигляду з диском (t перемикає; календар не змінюється)",
    "moon_month_help": "відкрити календар: фази Місяця за місяць (v перемикає вигляди)",
    "moon_calendar_help": ("{choices}\nДодає традиційний календар і його свята або Old Farmer's "
                           "Almanac. Типово: календар вашої мови, якщо він є; 'linecast "
                           "calendar' зберігає вибір"),
    "moon_week_start_help": ("день, з якого починається тиждень у календарі. Типово: як у "
                             "календарях вашої країни; 'linecast week' зберігає вибір"),

    "sky_facing_help": ("куди дивитися: сторона світу (N, NE, E, …) або азимут у градусах "
                        "(типово: на Місяць, якщо він над обрієм, інакше на яскраву планету, "
                        "інакше на південь)"),
    "sky_at_help": ("відкрити на об’єкті за назвою або номером у каталозі (Вега, Юпітер, Оріон, "
                    "M31) так, щоб він був у кадрі"),
    "sky_fov_help": ("скільки градусів неба по ширині екрана, від 6 до 236 (типово 110; масштаб "
                     "на льоту — + і -)"),
    "sky_culture_help": ("{choices}\nМалює сузір’я й назви зір іншої традиції замість сузір’їв "
                         "МАС; c перебирає їх на льоту. Типово: небо вашої мови, якщо воно є; "
                         "'linecast culture' зберігає вибір"),

    "radar_metric_help": ("метричні одиниці: градуси Цельсія, км/год (м/с у мовах, де так "
                          "прийнято), кілометри"),
    "radar_imperial_help": "імперські одиниці: градуси Фаренгейта, милі на годину, милі",
    "radar_zoom_help": "скільки градусів широти видно згори донизу (типово 6)",
    "radar_theme_help": ("{choices}\nКольорова шкала для дощу й снігу; t вибирає її на льоту. "
                         "Типово: terminal — шкала з власної палітри термінала"),
    "radar_layer_help": ("{choices}\nЩо показує карта: дощ і сніг за даними радара або "
                         "щогодинну супутникову мозаїку хмар; S перемикає їх на льоту. "
                         "Типово: radar"),
    "radar_layers_help": ("{choices}\nПоверх карти: температура відтінком і вітер стрілками; 1 і "
                          "2 вмикають їх на льоту. Типово: жодного"),
    "radar_source_help": ("librewxr, rainviewer або iem (NEXRAD, лише США): одне джерело кадрів "
                          "замість вибраного для місця, щоб порівняти, що показує кожне"),

    "maps_metric_help": "метричні одиниці: кілометри й метри",
    "maps_imperial_help": "імперські одиниці: милі й фути",
    "maps_no_text_help": "сховати верхній і нижній рядки (t перемикає; f керує підписами)",
    "maps_zoom_help": ("скільки градусів широти видно згори донизу (типово 0.05 у вигляді "
                       "вулиць, 4 у рельєфі)"),
    "maps_view_help": ("карта вулиць (street), рельєф (terrain) або now: глобус із рельєфом, "
                       "денним світлом і хмарами, що повільно обертається, а текст і підписи "
                       "сховано (t, f, пробіл перемикають). Типово: street"),
    "maps_to_help": "маршрут до місця або 'lat,lng' від точки відправлення",
    "maps_from_help": "маршрут від місця або 'lat,lng' (типово: ваше місцезнаходження)",
    "maps_profile_help": "{choices}: як рухатися маршрутом (типово car)",

    "completion_description": ("Вивести скрипт автодоповнення для оболонки: усі команди, "
                               "прапорці й короткі імена"),
    "completion_epilog": ("Bash і zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: збережіть скрипт у "
                          "~/.config/nushell/completions і підключіть його через `use` у "
                          "config.nu; він охоплює короткі імена, які `linecast link` встиг "
                          "створити до того часу."),
    "completion_shell_help": "bash, zsh, fish або nu (nushell)",
    "completion_unknown_shell": "linecast completion: невідома оболонка '{shell}'",
    "completion_shells": "Очікувалася одна з: {shells}",

    "link_description": "Створити (або вилучити) короткі команди як посилання на linecast",
    "link_dir_help": "куди помістити посилання (типово: поруч із linecast)",
    "link_remove_help": "вилучити посилання, створені цією командою",
    "link_in": "у {directory}:",
    "link_linked": "{name}: посилання на linecast",
    "link_copied": "{name}: копія linecast",
    "link_kept": "посилання вже є: {names}",
    "link_refused": ("{name}: тут установлено щось інше, залишено як є (натомість: alias "
                     "{name}='linecast {name}')"),
    "link_not_on_path": "{directory} немає у вашому PATH.",
    "link_removed": "вилучено: {names}",
    "link_none_removed": "нічого вилучати",
    "link_not_ours": "{name}: не посилання на linecast, залишено як є",
    "link_no_binary": ("linecast link потребує встановленого виконуваного файлу linecast; "
                       "запускайте його як `linecast link`, а не через python -m."),
    "link_not_a_directory": "{directory} — не каталог.",
    "link_cannot_write": ("Не вдається записати в {directory}: {reason}. --dir поміщає посилання "
                          "у ваш власний каталог із PATH, наприклад ~/.local/bin."),

    "unknown_command": "linecast: невідома команда '{command}'",
    "did_you_mean": "Можливо, ви мали на увазі '{command}'?",
    "run_help": "Докладніше: 'linecast --help'.",
    "place_not_found": "За запитом «{query}» місць не знайдено.",
    "place_off_planet": ("«{query}» — не на цій планеті: широта лежить у межах від -90 до 90, "
                         "а довгота — від -180 до 180."),
    "search_failed": "Пошук не вдався: {error}",
    "location_unknown": "Не вдалося визначити місцезнаходження.",
    "weather_unavailable": "Не вдалося отримати дані про погоду.",
    "search_usage_flag": "Використання: {prog} --location LAT,LNG",
    "search_usage_or": "         або: linecast location set LAT,LNG",
    "search_usage": "Використання: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: неприпустимий профіль '{profile}' — виберіть {choices}",
    "maps_geocoder_unreachable": "maps: не вдалося зв’язатися з геокодером для {flag}",
    "radar_unknown_theme": "Невідома тема радара «{theme}». Теми: {themes}.",
    "radar_unknown_layers": "Невідомий шар радара в «{layers}». Шари: temp, wind.",
    "radar_unknown_layer": "Невідомий шар радара. Шари: radar, satellite.",
    "radar_unknown_source": "Невідоме джерело радара. Джерела: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "не напрямок: {text}",
    "sky_not_found": "на небі немає нічого з назвою {name}",
    "sky_not_found_near": "на небі немає нічого з назвою {name}; можливо, {near}?",
    "tides_no_station_matching": ("За запитом «{query}» станцій немає. `linecast tides --nearby` "
                                  "покаже найближчі станції."),
    "tides_location_unknown": "Не вдалося визначити місцезнаходження для пошуку станції припливів.",
    "tides_no_station": ("У межах 100 морських миль немає станції припливів, а глобальна модель "
                         "припливів тут не діє (далеко від моря?)."),
    "tides_no_station_try": ("`linecast tides --nearby` покаже найближчі станції; або виконайте "
                             "`linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Щоб охопити більше станцій, задайте LINECAST_TIDECHECK_KEY "
                             "(безкоштовно на tidecheck.com)."),
    "tides_view_unavailable": ("{station}: {flag} недоступний — це джерело не має прогнозів на "
                               "весь рік; спробуйте --month"),
    "tides_nearest": "Найближчі станції припливів:",
    "tides_more_stations": "... і ще {n}",
    "tides_station_hint": "Відкрити станцію: `linecast tides --station <id or name>`.",
    "unit_km": "км",
    # The count follows a colon, so no plural forms are needed
    "tidecheck_used": ("TideCheck: використано безкоштовних запитів за сьогодні (UTC): {used} "
                       "з {limit}"),
    "tidecheck_spent": ("TideCheck: усі безкоштовні запити за сьогодні (UTC) вичерпано "
                        "({limit}); до скидання — лише збережені результати"),
    "tidecheck_sent": "TideCheck: надіслано запитів за сьогодні (UTC): {used}",

    "doctor_description": ("Показати, де linecast зберігає файли, що він бачить у терміналі і "
                           "які джерела відповідають"),
    "doctor_offline_help": "не опитувати джерела",
    "doctor_json_help": "той самий звіт одним об’єктом JSON, для звітів про помилки",

    "setting_fixed": "закріплено",
    "setting_overridden": "Збережене налаштування ({saved}) перевизначено: {source}.",
    "setting_run_to_fix": "Виконайте {commands}, щоб закріпити значення.",
    "setting_run_to_fix_one": "Виконайте {commands}, щоб закріпити один із варіантів.",
    "setting_run_auto_default": "Виконайте '{command}', щоб повернутися до типового значення.",
    "setting_run_auto_again": "Виконайте '{command}', щоб знову визначати це за мовою.",
    "setting_run_auto_instead": "Виконайте '{command}', щоб натомість визначати це за мовою.",
    "setting_help_show": "показати поточне налаштування {name} (типово)",
    "setting_help_auto_language": "скинути збережене налаштування й визначати його за мовою",
    "config_unsaved": "Не вдалося зберегти налаштування в {path}: {reason}",
    "config_unreadable": ("файл не вдається прочитати ({error}); виправте або вилучіть його й "
                          "спробуйте знову"),
    "config_not_object": "у файлі немає об’єкта JSON; виправте або вилучіть його й спробуйте знову",

    "location_description": "Показати або задати постійне місце замість визначення за IP",
    "location_help_set": "зберегти постійне місце",
    "location_help_place": "назва місця або 'lat,lng'",
    "location_help_auto": "скинути постійне місце й визначати його за IP",
    "location_help_search": "показати місця за запитом",
    "location_help_query": "частина назви місця",
    "location_auto_tag": "auto (за IP-адресою)",
    "location_run_auto": "Виконайте 'linecast location auto', щоб повернутися до визначення за IP.",
    "location_set": "Місце задано: {label} ({latlng})",
    "location_auto": "Місце задано: auto (за IP-адресою)",

    "language_description": "Показати або задати мову, якою говорить linecast",
    "language_help_action": ("показати поточну мову (типово), зберегти код мови або auto, щоб "
                             "використовувати мову термінала"),
    "language_epilog": ("Мови: {codes}; регіональні варіанти: {variants}. Підходить і назва "
                        "локалі (zh-TW — це zh-Hant, pt_BR — pt), а інший дволітерний код "
                        "зберігається для джерел, що публікують цією мовою (наприклад, "
                        "попередження Індії), тоді як усе інше залишається англійською."),
    "language_invalid": "'{value}' — не код мови; виберіть із: {codes}",
    "language_unspoken": ("цією мовою linecast не говорить: усе англійською, окрім текстів, "
                          "які джерело публікує нею"),
    "language_default": "типово",
    "language_pick": "Виконайте 'linecast language <code>', щоб вибрати одну з мов:",
    "language_variants": "або регіональний варіант:",
    "language_run_auto": ("Виконайте 'linecast language auto', щоб використовувати мову "
                          "термінала."),
    "language_set": "Мову задано: {code} ({name})",
    "language_auto_locale": "Мову задано: auto ({code} {name}, з {source})",
    "language_auto_english": "Мову задано: auto (англійська)",

    "units_description": "Показати або задати одиниці вимірювання",
    "units_help_metric": "градуси Цельсія, км/год (у деяких мовах м/с), мм і метри всюди",
    "units_help_imperial": "градуси Фаренгейта, милі на годину, дюйми й фути всюди",
    "units_help_auto": "скинути збережені одиниці й використовувати одиниці вашої країни",
    "units_auto_unknown": "auto: країна невідома, тож metric",
    "units_set_metric": "Одиниці задано: metric (°C, км/год або м/с, мм, метри)",
    "units_set_imperial": "Одиниці задано: imperial (°F, милі на годину, дюйми, фути)",
    "units_auto": "Одиниці задано: auto (metric; imperial у США)",

    "wind_description": "Показати або задати одиниці швидкості вітру в weather і radar",
    "wind_help_kmh": "кілометри на годину, незалежно від інших одиниць",
    "wind_help_ms": "метри на секунду, незалежно від інших одиниць",
    "wind_help_mph": "милі на годину, незалежно від інших одиниць",
    "wind_help_kn": "вузли, незалежно від інших одиниць",
    "wind_help_auto": "скинути збережені одиниці вітру й визначати їх за одиницями та мовою",
    "wind_auto_tag": "auto: одиниці {units}, {code}",
    "wind_set": "Одиниці швидкості вітру задано: {unit}",
    "wind_auto": "Одиниці швидкості вітру задано: auto (за одиницями та мовою)",

    "clock_description": "Показати або задати формат часу (12- або 24-годинний)",
    "clock_help_12": "12-годинний формат усюди",
    "clock_help_24": "24-годинний формат усюди",
    "clock_help_auto": "скинути збережений формат і використовувати формат вашої країни",
    "clock_value": "{n}-годинний",
    "clock_auto_unknown": "auto: країна невідома, тож 24-годинний",
    "clock_set": "Формат часу задано: {n}-годинний",
    "clock_auto": "Формат часу задано: auto (за країною)",

    "week_description": "Показати або задати перший день тижня в календарі Місяця",
    "week_help_monday": "тиждень усюди починається з понеділка",
    "week_help_sunday": "тиждень усюди починається з неділі",
    "week_help_saturday": "тиждень усюди починається із суботи",
    "week_help_auto": "скинути збережений день і використовувати перший день тижня вашої країни",
    "week_auto_unknown": "auto: країна невідома, тож monday",
    "week_set": "Перший день тижня задано: {week}",
    "week_auto": "Перший день тижня задано: auto (за країною)",

    "dewpoint_description": "Показати або задати лінію точки роси на погодинному графіку",
    "dewpoint_help_off": "без лінії точки роси на погодинному графіку",
    "dewpoint_help_on": "точка роси блідою лінією за погодинною кривою температури",
    "dewpoint_help_auto": "скинути збережене налаштування (типово off)",
    "dewpoint_set": "Лінію точки роси задано: {value}",
    "dewpoint_auto": "Лінію точки роси задано: auto (типово off)",

    "dates_description": "Показати або задати календар, яким записуються дати",
    "dates_help_gregorian": "григоріанські дати будь-якою мовою",
    "dates_help_solar_hijri": ("дати за сонячною хіджрою, цивільним календарем Ірану, будь-якою "
                               "мовою"),
    "dates_auto_tag": "auto: solar-hijri з --lang fa, інакше gregorian",
    "dates_set": "Календар дат задано: {choice}, будь-якою мовою",
    "dates_auto": "Календар дат задано: auto (solar-hijri з --lang fa, інакше gregorian)",

    "digits_description": "Показати або задати цифри, якими записуються числа",
    "digits_help_latin": "0-9 будь-якою мовою",
    "digits_help_native": ("власні цифри мови (у перській ۰-۹); мов без власних цифр це не "
                           "стосується"),
    "digits_auto_tag": "auto: власні цифри мови, де вони є, інакше 0-9",
    "digits_set_latin": "Цифри задано: 0-9 будь-якою мовою",
    "digits_set_native": "Цифри задано: власні для кожної мови, де вони є",
    "digits_auto": "Цифри задано: auto (власні цифри мови, де вони є, інакше 0-9)",

    "icons_description": "Показати або задати набір піктограм",
    "icons_help_nerd": "гліфи Nerd Font усюди (ваш шрифт має бути Nerd Font)",
    "icons_help_emoji": "стандартні емодзі всюди",
    "icons_help_plain": "простий Unicode всюди",
    "icons_help_auto": "скинути збережені піктограми й визначати їх за терміналом",
    "icons_detected": "Визначено за терміналом; у конвеєрі завжди plain.",
    "icons_set_nerd": "Піктограми задано: nerd (гліфи Nerd Font)",
    "icons_set_emoji": "Піктограми задано: emoji (стандартні емодзі)",
    "icons_set_plain": "Піктограми задано: plain (простий Unicode)",
    "icons_auto": "Піктограми задано: auto (за терміналом)",

    "calendar_description": "Показати або задати традиційний календар на панелі Місяця",
    "calendar_help_chinese": "农历 — місяці від молодиків за UTC+8",
    "calendar_help_japanese": "旧暦 — ті самі правила за UTC+9",
    "calendar_help_korean": "음력 — ті самі правила за UTC+9",
    "calendar_help_vietnamese": "âm lịch — ті самі правила за UTC+7",
    "calendar_help_thai": "จันทรคติไทย — арифметика Suriyayart, з วันพระ і святами",
    "calendar_help_hawaiian": "Kaulana Mahina — ночі від першого видимого серпа над Гаваями",
    "calendar_help_samoan": ("Американське Самоа — ночі від першого видимого серпа над "
                             "Паго-Паго"),
    "calendar_help_chamorro": "Гуам — ночі від першого видимого серпа над Хагатною",
    "calendar_help_refaluwasch": ("Північні Маріанські Острови — ті самі ночі, з назвами "
                                  "мовою чаморро й каролінською"),
    "calendar_help_islamic": ("Умм аль-Кура — дата за хіджрою за цивільним правилом Саудівської "
                              "Аравії, з Рамаданом, Рамазан-байрамом, Курбан-байрамом та іншими "
                              "пам’ятними днями"),
    "calendar_help_hebrew": ("Єврейський — дата за сталим календарем, з Рош га-Шана, Песахом та "
                             "іншими святами"),
    "calendar_help_icelandic": ("Misseristal — тижні літа й зими старого ісландського "
                                "календаря, його місяці від Harpa до Einmánuður, а також дні й "
                                "молодики, що мають імена"),
    "calendar_help_almanac": "Old Farmer's Almanac — садівництво за Місяцем і солунарні періоди",
    "calendar_help_none": "без рядків календаря, незалежно від мови",
    "calendar_help_auto": "скинути збережений календар і вибирати його за мовою",
    "calendar_natural": ("chinese з --lang zh, japanese з ja, korean з ko, vietnamese з vi, "
                         "thai з th, islamic з fa, ar або ur, hebrew з he, icelandic з is; інакше "
                         "none"),
    "calendar_set_none": "Календар вимкнено; на панелі Місяця залишаються лише рядки фази",
    "calendar_set_lunisolar": ("Календар задано: {choice} — на панелі Місяця місячна дата, "
                               "сонячний сезон і найближче свято, будь-якою мовою"),
    "calendar_set_hawaiian": ("Календар задано: {choice} — панель Місяця називає кожну ніч "
                              "(pō mahina, її anahulu і пораду до неї), будь-якою мовою"),
    "calendar_set_samoan": ("Календар задано: {choice} — панель Місяця називає кожну ніч за "
                            "місячним календарем Американського Самоа, від Masina Fou до Masina "
                            "Maunā, будь-якою мовою"),
    "calendar_set_chamorro": ("Календар задано: {choice} — панель Місяця називає кожну ніч за "
                              "місячним календарем Гуаму, від Sinahen Håcha до Sinahi, будь-якою "
                              "мовою"),
    "calendar_set_refaluwasch": ("Календар задано: {choice} — панель Місяця називає кожну ніч за "
                                 "місячним календарем Північних Маріанських Островів: назва "
                                 "мовою чаморро, а поруч — каролінською, будь-якою мовою"),
    "calendar_set_islamic": ("Календар задано: {choice} — на панелі Місяця дата за хіджрою за "
                             "календарем Умм аль-Кура, наступний місяць і найближчий пам’ятний "
                             "день, будь-якою мовою"),
    "calendar_set_hebrew": ("Календар задано: {choice} — на панелі Місяця дата за єврейським "
                            "календарем, наступний місяць і найближче свято, будь-якою мовою"),
    "calendar_set_icelandic": ("Календар задано: {choice} — на панелі Місяця тиждень літа чи "
                               "зими, місяць, а також дні й молодики з іменами за старим "
                               "ісландським календарем, будь-якою мовою"),
    "calendar_set_thai": ("Календар задано: {choice} — на панелі Місяця місячна дата, "
                          "найближчий วันพระ і найближче свято, будь-якою мовою"),
    "calendar_set_almanac": ("Календар задано: {choice} — на панелі Місяця садівниче правило "
                             "Old Farmer's Almanac і солунарні періоди дня, будь-якою мовою"),
    "calendar_auto": ("Календар задано: auto (chinese з --lang zh, japanese з ja, korean з ko, "
                      "vietnamese з vi, thai з th, islamic з fa, ar або ur, hebrew з he, icelandic "
                      "з is; інакше none)"),

    "hours_description": "Показати або задати систему годин, за якою sunshine ділить день",
    "hours_help_halachic": ("зманім за Гра: від сходу до заходу сонця дванадцять годин, з "
                            "позначками дня"),
    "hours_help_halachic_mga": ("зманім за Маген Авраамом: від алот до цеіт, по сімдесят дві "
                                "хвилини з кожного боку"),
    "hours_help_roman": "дванадцять годин (horae) удень, чотири сторожі (vigiliae) вночі",
    "hours_help_japanese": "不定時法 — шість коку дня й шість ночі, за дзвонами Едо",
    "hours_help_islamic": ("час намазів, від фаджру до іші, за методикою країни, і піст у "
                           "Рамадан"),
    "hours_help_islamic_hanafi": "те саме, з асром за ханафітським мазхабом",
    "hours_help_islamic_shafii": "те саме, з асром за шафіїтським мазхабом",
    "hours_help_method": "методика {name}",
    "hours_help_swahili": ("час суахілі: saa 1 asubuhi о сьомій ранку, saa 1 usiku о сьомій "
                           "вечора"),
    "hours_help_none": "без системи годин, незалежно від мови",
    "hours_help_auto": "скинути збережену систему годин і вибирати її за мовою",
    "hours_natural": "swahili з --lang sw, інакше none",
    "hours_run_to_choose": "Виконайте {commands}, щоб ділити день за однією з них.",
    "hours_run_auto": "Виконайте '{command}', щоб скинути налаштування.",
    "hours_set_none": "Систему годин вимкнено; sunshine показує цивільний час",
    "hours_set_halachic": ("Систему годин задано: {choice} — sunshine ділить день за зманім "
                           "Гра: дванадцять годин від сходу до заходу сонця й позначки дня від "
                           "алот до цеіт"),
    "hours_set_halachic_mga": ("Систему годин задано: {choice} — sunshine ділить день за зманім "
                               "Маген Авраама: дванадцять годин від алот до цеіт, по сімдесят "
                               "дві хвилини до сходу й після заходу сонця"),
    "hours_set_roman": ("Систему годин задано: {choice} — sunshine ділить день на дванадцять "
                        "годин (horae) дня й чотири сторожі (vigiliae) ночі"),
    "hours_set_japanese": ("Систему годин задано: {choice} — sunshine ділить день на шість коку "
                           "дня й шість ночі, від 明六つ до 暮六つ, як їх відбивали дзвони Едо"),
    "hours_set_islamic": ("Систему годин задано: {choice} — sunshine показує час намазів, від "
                          "фаджру до іші, за методикою країни, і піст у Рамадан"),
    "hours_set_swahili": ("Систему годин задано: {choice} — sunshine показує час суахілі: "
                          "дванадцять годин від шостої ранку й дванадцять від шостої вечора, "
                          "saa 1 asubuhi о сьомій"),
    "hours_set_islamic_hanafi": ("Систему годин задано: {choice} — sunshine показує час намазів "
                                 "із пізнішим асром ханафітського мазхабу"),
    "hours_set_islamic_shafii": ("Систему годин задано: {choice} — sunshine показує час намазів "
                                 "з асром шафіїтського мазхабу, незалежно від країни"),
    "hours_set_method": ("Систему годин задано: {choice} — sunshine показує час намазів за "
                         "методикою {name}, незалежно від країни"),
    "hours_auto": "Систему годин задано: auto (swahili з --lang sw, інакше none)",

    "culture_description": ("Показати або задати традицію неба для sky: чиї сузір’я й назви зір "
                            "малює карта неба"),
    "culture_help_none": "небо МАС, незалежно від мови",
    "culture_help_auto": "скинути збережену традицію й вибирати її за мовою",
    "culture_natural": "chinese з --lang zh; інакше небо МАС",
    "culture_run_to_fix": ("Виконайте 'linecast culture NAME', щоб закріпити одну з них; "
                           "'linecast culture --help' їх перелічує."),
    "culture_set_none": "Традицію вимкнено; на карті неба залишаються сузір’я й назви МАС",
    "culture_set": ("Традицію задано: {choice} — карта неба малює сузір’я й назви зір традиції "
                    "«{title}» будь-якою мовою"),
    "culture_auto": "Традицію задано: auto (chinese з --lang zh; інакше небо МАС)",
}


DOCTOR = {
    "paths": "шляхи",
    "terminal": "термінал",
    "preferences": "налаштування",
    "environment": "середовище",
    "providers": "джерела",
    "version": "версія",
    "platform": "платформа",
    "install": "встановлення",
    "settings": "файл налаштувань",
    "cache": "кеш",
    "map_tiles": "тайли карт",
    "color": "колір",
    "size": "розмір",
    "icons": "піктограми",
    "glyph_check": "перевірка гліфів",
    "glyph_width": "ширина гліфів",
    "theme": "тема",
    "right_to_left": "справа наліво",
    "script_check": "писемності",
    "units": "одиниці",
    "wind": "вітер",
    "clock": "формат часу",
    "dewpoint": "точка роси",
    "week": "тиждень",
    "dates": "дати",
    "digits": "цифри",
    "location": "місце",
    "language": "мова",
    "calendar": "календар",
    "culture": "традиція неба",
    "hours": "система годин",
    "install_temporary": "тимчасове (get.sh); `pip install linecast`, щоб залишити",
    "settings_exists": "існує; {keys}",
    "settings_ignored": "{name} (ігнорується)",
    "settings_no_keys": "ключів немає",
    "not_created": "ще не створено",
    # The count follows a colon, so no plural forms are needed
    "cache_exists": "існує; файлів: {count}, {size}",
    "more_than": "понад {count}",
    # As Ukrainian file managers write sizes
    "unit_b": "Б",
    "unit_kb": "кБ",
    "unit_mb": "МБ",
    "unit_gb": "ГБ",
    "cache_writable": "доступний для запису",
    "cache_not_writable": "НЕДОСТУПНИЙ для запису ({reason})",
    "map_tiles_size": "з них {size} (межа {cap}, чиститься під час запуску maps)",
    "cache_legacy": ("старе розташування; ~/Library/Caches/linecast замінить його, щойно цей "
                     "каталог буде вилучено"),
    "size_unknown": "невідомий (не термінал)",
    "unset": "не задано",
    # The location row's value: місце задано
    "set": "задано",
    "not_tty": "stdout — не tty",
    "theme_classic": "фіксована палітра (--classic-colors)",
    "theme_probed": "палітра термінала (отримана запитом)",
    "theme_not_tty": "фіксована палітра (без запиту: stdout — не tty)",
    "theme_no_answer": "фіксована палітра (термінал не відповів на запит)",
    "theme_tmux": "усередині {name}; передавання палітри термінала потребує tmux 3.6 або новішого",
    "icons_nerd": "nerd font (у цьому терміналі гліфи вбудовано)",
    "icons_emoji": ("emoji (інтерактивний термінал; виконайте 'linecast icons nerd', якщо ваш "
                    "шрифт — Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout — не tty)",
    "icons_plain_console": ("plain (невідомо, чи вміє ця консоль малювати емодзі; 'linecast "
                            "icons' вибирає набір)"),
    "glyphs_measured": "відповіді самого термінала",
    "glyphs_assumed": "припущено; термінал не відповів на запит",
    "bidi_off": "не впорядковується (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("термінал (LINECAST_BIDI=terminal) впорядковує кожен фрагмент і "
                          "з’єднує літери там, де їх розставляє linecast"),
    "bidi_terminal_known": ("{terminal} впорядковує кожен фрагмент і з’єднує літери там, де їх "
                            "розставляє linecast"),
    "bidi_misplaces": ("{terminal} малює те, що йде після тексту справа наліво, надто далеко "
                       "праворуч, і linecast не може цього виправити; для перської, арабської "
                       "чи івриту використовуйте інший термінал"),
    "bidi_reads_backwards": ("якщо перська, арабська чи іврит читаються задом наперед, власне "
                             "відображення bidi в терміналі вимкнено; задайте "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast впорядковує й з’єднує літери і просить термінал малювати їх "
                      "як є"),
    "bidi_tmux": ("усередині tmux запит доходить до зовнішнього термінала лише з 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "припливи: {units} ({source})",
    "location_auto": "auto (за IP-адресою)",
    "nothing_set": "нічого не задано",
    "providers_skipped": "пропущено (--offline)",
}
