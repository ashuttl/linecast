"""Korean.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "한국어"


SETTINGS = {
    "script": "HANGUL",
    "capitals": False,
    "numeric_month_axis": True,
    "absolute_seasons": True,
    "metric_wind": "m/s",
    "calendar": "korean",
}


DAY_NAMES = ["월", "화", "수", "목", "금", "토", "일"]


FULL_DAY_NAMES = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]


# ko.wikipedia「이란력」의 표기
SOLAR_HIJRI_MONTHS = {
    "farvardin": "파르바딘",
    "ordibehesht": "오르디베헤슈트",
    "khordad": "호르더드",
    "tir": "티르",
    "mordad": "모르더드",
    "shahrivar": "샤흐리바르",
    "mehr": "메흐르",
    "aban": "어번",
    "azar": "어자르",
    "dey": "데이",
    "bahman": "바흐만",
    "esfand": "에스판드",
}


MONTH_DAY = "{mnum}월 {day}일"


MOON_PHASES = ["삭", "초승달", "상현달", "차오르는 달",
               "보름달", "기우는 달", "하현달", "그믐달"]


HELP = {
    "settings": "설정",
    "save_settings": "변경 사항 저장",
    "unsaved": "저장 안 됨",
    "saved": "저장됨",
    "settings_saved": "기본값으로 저장했습니다.",
    "hint_colors": "색상",
    "hint_mode": "모드",
    "hint_view": "보기 전환",
    "weather_views": "예보 / 월 / 연 보기",
    "month_colors": "기온 / 평균과의 편차",
    "history_refresh": "시간별 기록 새로 고침",
    "hint_help": "도움말",
    "key_wheel": "휠",
    "key_space": "스페이스",
    "key_hover": "호버",
    "key_click": "클릭",
    "key_drag": "드래그",
    "key_enter": "엔터",
    "forecast": "예보 탐색",
    "now": "현재로 돌아가기",
    "alert": "특보 읽기",
    "radar_hover": "특보, 기온, 바람 읽기",
    "browser": "브라우저에서 특보 열기",
    "refresh": "예보 새로고침",
    "time30": "시간을 30분 이동",
    "time15": "시간을 15분 이동",
    "year": "일간 / 연간 보기",
    "bar_colors": "막대 색",
    "sun_times": "일출과 일몰 시각",
    "turn_moon": "달 돌리기",
    "hide_text": "글자 숨기기 / 보이기",
    "calendar": "달 표면 / 달력",
    "months": "월 이동",
    "years": "연도 이동",
    "days": "하루 이동",
    "ends": "처음 / 끝",
    "tide_views": "일간 / 월간 / 연간 / 구성 보기",
    "tide_views_no_year": "일간 / 월간 보기",
    "tide_times": "그 시각의 조위",
    "moon_times": "달 위상과 뜨고 지는 시각",
    "day": "해당 날짜의 달 열기",
    "look": "둘러보기",
    "target": "천체로 이동; 다시 누르면 뜨는 시각으로",
    "figures": "별자리 선 / 이름",
    "cultures": "별자리 문화",
    "calendars": "전통 달력",
    "play_time": "시간 재생: 초당 한 시간 / 하루 / 한 주",
    "compass": "북, 북동, 동, 남동, 남, 남서, 서, 북서",
    "zenith": "천정 보기",
    "moon": "달이 떠 있으면 달 방향으로",
    "frames": "프레임 이동 및 일시정지",
    "play": "재생 / 일시정지 (현재로 돌아감)",
    "temperature": "기온 레이어",
    "wind": "바람 레이어",
    "alerts": "특보 레이어",
    "theme": "테마 선택",
    "satellite": "레이더 / 위성",
    "help_title": "키",
    "help_close": "esc 닫기",
    "help_pan": "이동",
    "help_hover": "이름 보기",
    "help_zoom": "확대 축소",
    "help_search": "검색",
    "help_keys": "이 목록",
    "help_quit": "종료",
}


WEATHER = {
    "month_temperature": "시간별 기온",
    "month_departure": "{span}년 시간별 평균과의 편차",
    "month_from_average": "평균 대비 {value}",
    "month_at_average": "평균",
    "month_estimate": "최근 모델 추정값",
    "month_repeat": "중복 시간: 두 측정값의 평균",
    "month_small": "이 보기는 최소 {cols}열, {rows}행이 필요합니다.",
    "month_loading": "시간별 기록 불러오는 중…",
    "month_unavailable": "시간별 기록을 사용할 수 없습니다.",
    "month_partial": "일부 시간별 기록을 사용할 수 없습니다.",
    "month_average": "평균: 10년간 전후 7일 이내 같은 시각의 값.",
    "month_rows": "높이가 낮은 터미널에서는 한 행에 이틀을 표시합니다. 마우스를 올려 두 날을 확인하세요.",
    "month_missing": "누락된 시간은 빈칸으로, 중복 시간은 평균값으로 표시합니다.",
    "month_extremes": "오른쪽 열: 각 행의 시간별 최저값과 최고값.",
    "day_of_month": "{d}일",
    "today": "오늘",
    "today_short": "오늘",
    "forecast_stale": "이 예보는 {day}의 예보입니다. 최신 예보를 가져오지 못했습니다.",
    "forecast_stale_at": "이 예보는 {day}의 예보입니다. {time}에 최신 예보를 가져오지 못했습니다.",
    "forecast_fetching": "최신 예보를 가져오는 중…",
    "loading": "불러오는 중",
    "alerts_unavailable": "특보를 가져오지 못했습니다.",
    "alerts_stale": "특보는 {when} 기준입니다. 최신 특보를 가져오지 못했습니다.",
    "retry_run": "다시 실행하여 재시도하세요.",
    "retry_key": "r 키를 눌러 재시도하세요.",
    "credit_forecast": "기상 데이터 제공: {source}",
    "credit_alerts": "특보: {source}",
    "credit_current": "현재 날씨: {source}",
    "credit_observed": "{time} 관측: {place} ({distance} 거리)",
    "metric_unit_sep": "",
    "unit_kn": "노트",
    "precip_inch": "인치",
    "feels": "체감",
    "wind": "바람",
    "gusts": "돌풍",
    "humidity": "습도",
    "chance": "강수 확률 {p}",
    "chance_of": "강수 확률 {p}",
    "cloud": "구름 {p}",
    "heaviest_around": "{time}경 가장 강함",
    "amount_between": "{a}~{b} {amount}",
    "amount_all_day": "하루 종일 {amount}",
    "dew_pt": "이슬점",
    "uv": "UV",
    "aqi": "AQI",
    "until": "{time}까지",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "습도가 높아 체감온도가 높습니다",
    "feels_sun": "햇볕이 강해 체감온도가 높습니다",
    "feels_wind": "바람이 불어 체감온도가 낮습니다",
    "feels_dry": "공기가 건조해 체감온도가 낮습니다",
    # Comparative line
    "same_temp": "{ref_day_with} 비슷하겠습니다",
    "bit_warmer": "{ref_day}보다 조금 높겠습니다",
    "bit_cooler": "{ref_day}보다 조금 낮겠습니다",
    "warmer": "{ref_day}보다 높겠습니다",
    "cooler": "{ref_day}보다 낮겠습니다",
    "much_warmer": "{ref_day}보다 훨씬 높겠습니다",
    "much_cooler": "{ref_day}보다 훨씬 낮겠습니다",
    "today_subj": "오늘 최고기온",
    "tomorrow_subj": "내일 최고기온",
    "yesterday": "어제",
    "today_ref": "오늘",
    "will_be": "{subject}은 {comparison}",
    # Precipitation line
    "ending": "{desc}는 {time} 그치겠습니다",
    "continuing": "{desc}는 하루 종일 이어지겠습니다",
    "ending_becoming": "{desc}는 {peak_time} {peak_art} 바뀐 뒤 {time} 그치겠습니다",
    "continuing_becoming": "{desc}는 {peak_time} {peak_art} 바뀌어 하루 종일 이어지겠습니다",
    "starting": "{time} {desc}가 올 것으로 예상됩니다",
    "starting_becoming": "{time} {desc}가 오다가 {peak_time} {peak_art} 바뀔 것으로 예상됩니다",
    "shortly": "곧",
    "in_about_an_hour": "약 1시간 후",
    "in_a_couple_hours": "몇 시간 후",
    "around": "{time}경",
    "around_noon": "정오경",
    "around_tomorrow": "내일 {time}경",
    "around_midnight": "자정 무렵",
    "span_hours": "{start}부터 {end}까지",
    "span_hours_tomorrow": "내일 {start}부터 {end}까지",
    "noon": "정오",
    "midnight": "자정",
    "same_time": "이때",
    "same_time_by": "그때",
    "overnight": "밤사이",
    "early_tomorrow_morning": "내일 이른 아침",
    "tomorrow_morning": "내일 아침",
    "tomorrow_afternoon": "내일 오후",
    "tomorrow_evening": "내일 저녁",
    "on_day": "{day}요일에",
    # Past precip
    "past_precip": "지난 24시간 {ptype}량은 {amt}였습니다",
    "snow": "강설",
    "rain": "강우",
    "mixed_precip": "혼합 강수",
    # Daily precip types
    "Snow": "눈",
    "Rain": "비",
    "Mix": "혼합",
    "alert_unnamed": "알 수 없는 특보",
    # Alert modal hints
    "q_to_close": "q 닫기",
    "o_to_open": "o 브라우저에서 열기",
    "scroll": "스크롤",
    "space_to_now": "스페이스로 현재로 돌아가기",
    # Historical comparison
    "hist_near_avg": "평년과 비슷",
    "hist_above_avg": "평년보다 {diff} 높음",
    "hist_below_avg": "평년보다 {diff} 낮음",
    "avg": "평년",
    "of_water": "물 환산 {amt}",
    "degrees": "{n}도",
    "warmer_by": "{ref_day}보다 {diff} 높겠습니다",
    "cooler_by": "{ref_day}보다 {diff} 낮겠습니다",
    "starting_chance": "{time} {desc}가 올 가능성이 있습니다",
    "starting_chance_becoming": "{time} {desc}가 오다가 {peak_time} {peak_art} 바뀔 가능성이 있습니다",
    "starting_sure": "{time} {desc}가 오겠습니다",
    "starting_sure_becoming": "{time} {desc}가 오다가 {peak_time} {peak_art} 바뀌겠습니다",
    "continuing_night": "{desc}는 밤새 이어지겠습니다",
    "continuing_night_becoming": "{desc}는 {peak_time} {peak_art} 바뀌어 밤새 이어지겠습니다",
    "more_later": "{time} 다시 {desc}가 오겠습니다",
    # 그치는 때는 문장을 나누어 덧붙인다: "약 1시간 후 비가 올 것으로
    # 예상됩니다. 23시경에는 그치겠습니다"
    "starting_ending": "{sentence}. {time}에는 그치겠습니다",
    # 적설량. 눈을 말한 문장 뒤에 한 문장으로 덧붙인다
    "snow_about": "약 {amt}",
    "snow_about_inch": "약 1인치",
    "snow_under_inch": "1인치 미만",
    "snow_by": "{time}까지 {amount}의 눈이 쌓이겠습니다",
    "snow_first": "예상 적설량은 {amount}입니다",
    "snow_more_ending": "{sentence}. 그때까지 {amount} 더 쌓이겠습니다",
    "snow_more_by": "{sentence}. {time}까지 {amount} 더 쌓이겠습니다",
    "snow_in_all": "{sentence}. 예상 적설량은 {amount}입니다",
    "fog_ending": "안개는 {time} 걷히겠습니다",
    "fog_continuing": "안개는 하루 종일 이어지겠습니다",
    "fog_continuing_night": "안개는 밤새 이어지겠습니다",
    "fog_starting": "{time} 안개가 끼겠습니다",
    "fog_starting_ending": "{time} 안개가 끼었다가 {end} 걷히겠습니다",
    "then_early_morning": "이른 아침에",
    "then_morning": "아침에",
    "then_later_morning": "오전에",
    "then_afternoon": "오후에",
    "then_later_afternoon": "오후 늦게",
    "then_evening": "저녁에",
    "then_later_evening": "저녁 늦게",
    "this_morning": "오늘 오전",
    "this_afternoon": "오늘 오후",
    "this_evening": "오늘 저녁",
    "tonight": "오늘 밤",
    "sky_clearing": "{time} 맑아지겠습니다",
    "sky_clouding": "{time} 흐려지겠습니다",
    "on_full_day": "{day}에",
    "rain_next_chance": "{time} {desc}가 올 가능성이 있습니다",
    "rain_next_likely": "{time} {desc}가 올 것으로 예상됩니다",
    "rain_next": "{time} {desc}가 오겠습니다",
    "on_two_days": "{first}과 {second}에",
    "from_day_to_day": "{first}부터 {last}까지",
    "rain_run_heaviest": "{sentence}. {day} 가장 강하게 내리겠습니다",
    "tomorrow_and_day": "내일과 {second}에",
    "from_tomorrow_to_day": "내일부터 {last}까지",
    "on_tomorrow": "내일",
    "rain_run_with": "{sentence}. {day} {with}도 예상됩니다",
    "rain_run_then": "{sentence}. {day} {with_art} 바뀌겠습니다",
    "rain_run_heaviest_with": "{sentence}. {day} 가장 강하게 내리고 {with}도 예상됩니다",
    "gusts_to": "{time} 최대 {speed}의 돌풍이 불겠습니다",
    "with_gusts": "{sentence}. 최대 {speed}의 돌풍도 불겠습니다",
    "freeze_tonight": "{time} 영하로 떨어져 {temp}까지 내려가겠습니다",
    "freeze_light": "{time} 영하로 떨어지겠습니다",
    "feels_ahead_hot": "{time} 체감온도가 {temp}까지 오르겠습니다",
    "feels_ahead_hot_humid": "습도가 높아 {time} 체감온도가 {temp}까지 오르겠습니다",
    "feels_ahead_hot_sun": "햇볕이 강해 {time} 체감온도가 {temp}까지 오르겠습니다",
    "feels_ahead_cold": "{time} 체감온도가 {temp}까지 떨어지겠습니다",
    "feels_ahead_cold_wind": "바람이 불어 {time} 체감온도가 {temp}까지 떨어지겠습니다",
    "will_be_then": "최고기온은 {comparison}",
    "high_up_to": "{time} 기온이 {temp}까지 오르겠습니다",
    "high_only_up_to": "{time} 기온이 {temp}까지만 오르겠습니다",
    "highs_warmer": "{day} 기온이 오르겠습니다",
    "highs_cooler": "{day} 기온이 떨어지겠습니다",
    "highs_much_warmer": "{day} 기온이 크게 오르겠습니다",
    "highs_much_cooler": "{day} 기온이 크게 떨어지겠습니다",
    "highs_then_cooler": "{change}. {then} 다시 떨어지겠습니다",
    "highs_then_warmer": "{change}. {then} 다시 오르겠습니다",
    "today_ref_with": "오늘과",
    "yesterday_with": "어제와",
    "ending_heavier": "{desc}는 {peak_time} 강해졌다가 {time} 그치겠습니다",
    "continuing_heavier": "{desc}는 {peak_time} 강해지며 하루 종일 이어지겠습니다",
    "continuing_night_heavier": "{desc}는 {peak_time} 강해지며 밤새 이어지겠습니다",
    "starting_sure_heavier": "{time} {desc}가 오다가 {peak_time} 강해지겠습니다",
    "starting_heavier": "{time} {desc}가 오다가 {peak_time} 강해질 것으로 예상됩니다",
    "starting_chance_heavier": "{time} {desc}가 오다가 {peak_time} 강해질 가능성이 있습니다",
    "ending_batchim": "{desc}은 {time} 그치겠습니다",
    "continuing_batchim": "{desc}은 하루 종일 이어지겠습니다",
    "continuing_night_batchim": "{desc}은 밤새 이어지겠습니다",
    "ending_becoming_batchim": "{desc}은 {peak_time} {peak_art} 바뀐 뒤 {time} 그치겠습니다",
    "continuing_becoming_batchim": "{desc}은 {peak_time} {peak_art} 바뀌어 하루 종일 이어지겠습니다",
    "continuing_night_becoming_batchim": "{desc}은 {peak_time} {peak_art} 바뀌어 밤새 이어지겠습니다",
    "ending_heavier_batchim": "{desc}은 {peak_time} 강해졌다가 {time} 그치겠습니다",
    "continuing_heavier_batchim": "{desc}은 {peak_time} 강해지며 하루 종일 이어지겠습니다",
    "continuing_night_heavier_batchim": "{desc}은 {peak_time} 강해지며 밤새 이어지겠습니다",
    "starting_sure_batchim": "{time} {desc}이 오겠습니다",
    "starting_batchim": "{time} {desc}이 올 것으로 예상됩니다",
    "starting_chance_batchim": "{time} {desc}이 올 가능성이 있습니다",
    "starting_sure_becoming_batchim": "{time} {desc}이 오다가 {peak_time} {peak_art} 바뀌겠습니다",
    "starting_becoming_batchim": "{time} {desc}이 오다가 {peak_time} {peak_art} 바뀔 것으로 예상됩니다",
    "starting_chance_becoming_batchim": "{time} {desc}이 오다가 {peak_time} {peak_art} 바뀔 가능성이 있습니다",
    "starting_sure_heavier_batchim": "{time} {desc}이 오다가 {peak_time} 강해지겠습니다",
    "starting_heavier_batchim": "{time} {desc}이 오다가 {peak_time} 강해질 것으로 예상됩니다",
    "starting_chance_heavier_batchim": "{time} {desc}이 오다가 {peak_time} 강해질 가능성이 있습니다",
    "more_later_batchim": "{time} 다시 {desc}이 오겠습니다",
    "rain_next_batchim": "{time} {desc}이 오겠습니다",
    "rain_next_likely_batchim": "{time} {desc}이 올 것으로 예상됩니다",
    "rain_next_chance_batchim": "{time} {desc}이 올 가능성이 있습니다",
}


CONDITIONS = {
    0: "맑음", 1: "대체로 맑음", 2: "구름 조금", 3: "흐림",
    45: "안개", 48: "서리 안개",
    51: "약한 이슬비", 53: "이슬비", 55: "강한 이슬비",
    56: "어는 이슬비", 57: "어는 이슬비",
    61: "약한 비", 63: "비", 65: "강한 비",
    66: "어는 비", 67: "어는 비",
    71: "약한 눈", 73: "눈", 75: "강한 눈", 77: "싸라기눈",
    80: "약한 소나기", 81: "소나기", 82: "강한 소나기",
    85: "눈 소나기", 86: "강한 눈 소나기",
    95: "뇌우", 96: "뇌우", 99: "뇌우",
    "mostly_cloudy": "구름 많음",
}


PRECIP = {
    51: "약한 이슬비", 53: "이슬비", 55: "강한 이슬비",
    56: "어는 이슬비", 57: "어는 이슬비",
    61: "약한 비", 63: "비", 65: "강한 비",
    66: "어는 비", 67: "어는 비",
    71: "약한 눈", 73: "눈", 75: "강한 눈", 77: "싸라기눈",
    80: "약한 소나기", 81: "소나기", 82: "강한 소나기",
    85: "눈 소나기", 86: "강한 눈 소나기",
    # A thunderstorm as KMA forecasts it: rain with thunder and lightning
    95: "천둥·번개를 동반한 비", 96: "천둥·번개를 동반한 비", 99: "천둥·번개를 동반한 비",
}


# Korean particles follow the sound of the noun: 눈 ends in a
# consonant and takes 은/이 where the vowel-final nouns take 는/가
PRECIP_CLASSES = {"_batchim": {71, 73, 75, 77}}


# Korean takes the particle for "into" instead: 로 after a vowel,
# 으로 after a final consonant, "비로 바뀌겠습니다", "눈으로 바뀌겠습니다"
PRECIP_PARTITIVES = {
    51: "약한 이슬비로", 53: "이슬비로", 55: "강한 이슬비로",
    56: "어는 이슬비로", 57: "어는 이슬비로",
    61: "약한 비로", 63: "비로", 65: "강한 비로",
    66: "어는 비로", 67: "어는 비로",
    71: "약한 눈으로", 73: "눈으로", 75: "강한 눈으로", 77: "싸라기눈으로",
    80: "약한 소나기로", 81: "소나기로", 82: "강한 소나기로",
    85: "눈 소나기로", 86: "강한 눈 소나기로",
    95: "천둥·번개를 동반한 비로", 96: "천둥·번개를 동반한 비로",
    99: "천둥·번개를 동반한 비로",
}


LOCATIONS = {
    "locations": "위치",
    "add": "위치 추가",
    "clear": "최근 위치 지우기",
    "loading": "{name} 불러오는 중…",
    "failed": "{name}의 날씨를 불러오지 못했습니다. 다시 시도해 주세요.",
    "save": "{name}을(를) 기본 위치로 저장",
    "saved": "모든 보기의 기본 위치를 {name}(으)로 저장했습니다.",
    "save_failed": "기본 위치를 저장하지 못했습니다. 다시 시도해 주세요.",
    "place_failed": "{name}: 불러오지 못했습니다. 다시 시도해 주세요.",
}


RADAR = {
    "loading": "로딩 중…",
    "hint": "스페이스 재생/일시정지 · 스크롤/←→ 프레임 · +/- 줌 · 드래그로 이동 / wasd · 1 기온 · 2 바람 · c 테마 · v 위성 · q 종료",
    "theme": "테마",
    "now": "현재",
    "near": "{name} {dir}쪽 {dist} {unit}",
    "compass": "북 북동 동 남동 남 남서 서 북서",
    "forecast": "예보",
    "echo_pct": "에코 {pct}%",
    "cloud_pct": "구름 {pct}%",
    "water": "수온",
    "radar_unavailable": "레이더 사용 불가 ({err})",
    "credit_model": "강수 모델: {source} (이 지역은 레이더 관측 없음)",
    "no_frames": "레이더 이미지 없음",
}


MAPS = {
    "hint": "wasd · v 보기 · / 검색 · ? 도움말",
    "hint_route": "r 경로 · n 지우기",
    "credit_terrain": "지형: {source}",
    "credit_lights": "야간 조명: {source}",
    "credit_clouds": "구름: {source}",
    "credit_lake_depths": "호수 수심: {source}",
    "credit_directions": "경로: {source}",
    "unavailable": "지형 사용 불가 ({err})",
    "streets_unavailable": "타일 사용 불가 ({err})",
    "offline": "타일 없음",
    "mode_terrain": "지형",
    "mode_street": "거리",
    "sun_over": "태양은 {place} 상공",
    "search_prompt": "장소 검색",
    "search_dest_prompt": "목적지 검색",
    "search_origin_prompt": "출발지 검색",
    "search_hint": "↑↓ 선택 · enter 이동 · esc 닫기",
    "search_none": "결과 없음",
    "search_error": "검색 사용 불가",
    "dir_wait": "경로 탐색…",
    "dir_none": "경로 없음",
    "dir_unavailable": "경로 사용 불가",
    "profile_car": "자동차",
    "profile_bike": "자전거",
    "profile_foot": "도보",
    "dir_from": "출발",
    "dir_to": "도착",
    "dir_mode": "수단",
    "steps_hint": "↑↓ 단계 · esc 닫기",
    "help_zoom_pointer": "포인터 기준 확대",
    "help_reset": "처음으로",
    "help_view": "거리 · 지형",
    "help_labels": "라벨과 선",
    "help_sky": "낮과 밤 · 구름",
    "sky_daylight": "낮과 밤",
    "sky_clouds": "구름",
    "help_spin": "지구본 회전",
    "help_directions": "경로",
    "help_origin": "출발지 설정",
    "help_profile": "이동 수단",
    "poi_airport": "공항",
    "poi_peak": "봉우리",
    "poi_station": "역",
    "poi_hospital": "병원",
    "poi_civic": "공공 · 학교",
    "poi_lodging": "숙박",
    "poi_notable": "박물관 · 명소",
    "poi_worship": "종교 시설",
    "poi_ferry": "페리 · 항구",
    "poi_other": "장소",
    "poi_capital": "수도",
    "hov_motorway": "고속도로",
    "hov_ramp": "램프",
    "hov_trunk": "간선도로",
    "hov_primary": "주요도로",
    "hov_secondary": "보조도로",
    "hov_minor": "도로",
    "hov_service": "서비스도로",
    "hov_path": "오솔길",
    "hov_rail": "철도",
    "hov_transit": "대중교통 노선",
    "hov_ferry": "페리",
    "hov_river": "강",
    "hov_stream": "개울",
    "hov_runway": "활주로",
    "hov_taxiway": "유도로",
    "hov_border": "경계",
    "hov_coast": "해안선",
    "hov_water": "물",
    "hov_park": "공원",
    "hov_building": "건물",
    "hov_urban": "시가지",
}


TIDES = {
    "space_to_now": "스페이스로 현재로 돌아가기",
    "waves": "파도",
    "swell": "너울",
    "water": "수온",
    "tide_model": "Open-Meteo 조석 모델",
    "model_point": "조석 모델",
    "station_id": "관측소 {id}",
    "loading": "불러오는 중",
    "no_tides": "{name}의 조석 예보가 없습니다.",
    "load_failed": "{name}의 조석 정보를 불러오지 못했습니다. 다시 시도해 주세요.",
    "high": "만조",
    "low": "간조",
    "no_data": "조석 정보 없음",
    "flood_stage": "침수 시작 조위",
    "highest_on": "최고 조위 {h} {date}",
    "predicted": "예측",
    "measured": "실측",
    "modeled": "모델",
    # "tilt" is the north-south position: 달의 기울기 would be read as
    # the Moon's own lean. 이상 alone also means "abnormal" (이상 기후)
    # and 이상적인 "perfect", so the ideal ocean is 이론상의 바다, the
    # sea in theory, set against 실제 바다
    "makeup_headline": "이곳의 조석을 움직이는 것",
    "makeup_twice": "하루 두 번",
    "makeup_once": "하루 한 번",
    "makeup_moon": "달",
    "makeup_sun": "태양",
    "makeup_distance": "달과의 거리",
    "makeup_moon_tilt": "달의 남북 위치",
    "makeup_sun_tilt": "태양의 남북 위치",
    "makeup_key_size": "각 높이는 그 원인만으로 생기는 만조와 간조 차이의 절반입니다.",
    "makeup_key_gain": "×는 이론상의 바다에서 같은 원인이 만드는 높이에 대한 비율입니다.",
    "makeup_key_sea": "실제 바다의 모양과 깊이에 따라 이곳의 높이는 커지거나 작아집니다.",
    "makeup_key_phases": "삭, 보름달",
    "makeup_mark_near": "p",
    "makeup_key_near": "달이 가장 가까움",
    "makeup_key_far": "가장 북쪽, 남쪽",
    "makeup_key_equator": "적도 바로 위",
}


SUNSHINE = {
    "today": "오늘",
    "in_day": "{n}일 후",
    "in_days": "{n}일 후",
    "day_ago": "{n}일 전",
    "days_ago": "{n}일 전",
    "sky_night": "밤",
    "sky_astronomical": "천문박명",
    "sky_nautical": "항해박명",
    "sky_civil": "시민박명",
    "sky_day": "낮",
    "midnight_sun": "백야",
    "polar_night": "극야",
    "solar_noon": "남중",
    "sunrise": "일출",
    "sunset": "일몰",
}


CHART_MONTHS = ["1월", "2월", "3월", "4월", "5월", "6월", "7월", "8월", "9월", "10월", "11월", "12월"]


HOURS = {"night": "밤", "in_time": "{dur} 후", "koku": "1코쿠", "fast": "금식",
         "midnight": "자정", "iftar": "이프타르",
         "candles": "촛불", "candle_lighting": "촛불 켜기", "koku_half": "{name} 반"}


# 에도의 시각: 종을 친 횟수는 시계가 치는 횟수처럼 "점"으로 세고,
# 십이지의 시각은 한국에서 부르는 이름(묘시, 진시…)으로
EDO_HOURS = {
    "ake_mutsu": "동틀 녘 여섯 점",
    "ake_mutsu_full": "동틀 녘 여섯 점, 묘시",
    "asa_itsutsu": "아침 다섯 점",
    "asa_itsutsu_full": "아침 다섯 점, 진시",
    "asa_yotsu": "아침 네 점",
    "asa_yotsu_full": "아침 네 점, 사시",
    "hiru_kokonotsu": "한낮 아홉 점",
    "hiru_kokonotsu_full": "한낮 아홉 점, 오시",
    "hiru_yatsu": "낮 여덟 점",
    "hiru_yatsu_full": "낮 여덟 점, 미시",
    "yuu_nanatsu": "저녁 일곱 점",
    "yuu_nanatsu_full": "저녁 일곱 점, 신시",
    "kure_mutsu": "저물녘 여섯 점",
    "kure_mutsu_full": "저물녘 여섯 점, 유시",
    "yoru_itsutsu": "밤 다섯 점",
    "yoru_itsutsu_full": "밤 다섯 점, 술시",
    "yoru_yotsu": "밤 네 점",
    "yoru_yotsu_full": "밤 네 점, 해시",
    "yoru_kokonotsu": "한밤 아홉 점",
    "yoru_kokonotsu_full": "한밤 아홉 점, 자시",
    "yoru_yatsu": "밤 여덟 점",
    "yoru_yatsu_full": "밤 여덟 점, 축시",
    "akatsuki_nanatsu": "새벽 일곱 점",
    "akatsuki_nanatsu_full": "새벽 일곱 점, 인시",
}


MOON = {
    "illuminated": "{pct}% 밝음",
    "age": "월령 {age} / {total}",
    "lunar_age": "월령 {age}",
    "up_now": "지금 떠 있음",
    "above_horizon": "고도 {alt}°",
    "below_horizon": "지평선 아래",
    "moonrise": "월출",
    "moonset": "월몰",
    "in_days": "{days}일 후",
    "begins_at_sunset": "일몰에 시작",
    "in_time": "{dur} 후",
    "year_day": "올해 {n}일째 / {total}일",
    "week_of_summer": "여름 {n}주째",
    "week_of_winter": "겨울 {n}주째",
    "light_of_moon": "차오르는 달",
    "dark_of_moon": "기우는 달",
    "good_for": "{things}에 좋음",
    "hold_off": "{things}은 보류",
    "light_good": "지상 작물 파종, 접목, 이식",
    "light_hold": "뿌리 작물",
    "dark_good": "뿌리 작물, 가지치기, 김매기",
    "dark_hold": "지상 작물 파종",
    "solunar_major": "솔루나 주요",
    "solunar_minor": "보조",
    "spring_equinox": "춘분",
    "summer_solstice": "하지",
    "autumn_equinox": "추분",
    "winter_solstice": "동지",
    "lunar_date": "음력 {month}월 {day}일",
    "lunar_date_leap": "음력 윤{month}월 {day}일",
    "lunar_month_start": "{month}월",
    # 태국 음력: 달력 칸에는 달만("12월"), 날짜에는 "음력"과 차오르는
    # 달·기우는 달의 날 수를 붙인다
    "thai_month": "{month}월",
    "thai_waxing": "음력 {month} · 차오르는 달 {day}일째",
    "thai_waning": "음력 {month} · 기우는 달 {day}일째",
    "animal_year": "{animal}의 해",
    # วันพระ: ko.wikipedia「태국 태음력」의 포살(불교 안식일)
    "wan_phra": "포살일",
    "wan_phra_today": "오늘은 포살일",
    "hijri_date": "{year}{era} {month} {day}일",
    "hijri_era": "년",
    # 월 보기 제목도 연도부터: "1447년 라마단", "1447년 라마단 – 샤우왈"
    "hijri_title": "{year}{era} {month}",
    "hijri_title_span": "{year}{era} {first} – {last}",
    "year_turn": "노루즈 ({year}년)",
    "hebrew_date": "{year}년 {month} {day}일",
    "hebrew_title": "{year}년 {month}",
    "hebrew_title_span": "{year}년 {first} – {last}",
    # ko.wikipedia「신월제」(Rosh Chodesh)
    "rosh_chodesh": "{month} 신월제",
}


MOON_CALENDARS = {
    "chinese": "중국",
    "japanese": "일본",
    "korean": "한국",
    "vietnamese": "베트남",
    "thai": "태국",
    "hawaiian": "하와이",
    "samoan": "사모아",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "이슬람",
    "hebrew": "히브리",
    "icelandic": "아이슬란드",
    "almanac": "Old Farmer's Almanac",
    "none": "없음",
}


SOLAR_TERMS = {
    "spring_equinox": "춘분",
    "clear_and_bright": "청명",
    "grain_rain": "곡우",
    "start_of_summer": "입하",
    "grain_buds": "소만",
    "grain_in_ear": "망종",
    "summer_solstice": "하지",
    "minor_heat": "소서",
    "major_heat": "대서",
    "start_of_autumn": "입추",
    "end_of_heat": "처서",
    "white_dew": "백로",
    "autumn_equinox": "추분",
    "cold_dew": "한로",
    "frosts_descent": "상강",
    "start_of_winter": "입동",
    "minor_snow": "소설",
    "major_snow": "대설",
    "winter_solstice": "동지",
    "minor_cold": "소한",
    "major_cold": "대한",
    "start_of_spring": "입춘",
    "rain_water": "우수",
    "awakening_of_insects": "경칩",
}


LUNAR_FESTIVALS = {
    # 중국 (ko.wikipedia「춘절」「원소절」「단오」「칠석」「중추절」「중양절」)
    "chinese_new_year": "춘절",
    "lantern_festival": "원소절",
    "dragon_boat": "단오",
    "qixi": "칠석",
    "mid_autumn": "중추절",
    "double_ninth": "중양절",
    # 일본 (ko.wikipedia「쓰키미」의 십오야, 십삼야)
    "tsukimi": "십오야",
    "jusanya": "십삼야",
    # 한국
    "seollal": "설날",
    "daeboreum": "정월대보름",
    "dano": "단오",
    "chuseok": "추석",
    # 베트남: 한자 이름이 있는 명절은 그 한국 한자음으로 (Tết Nguyên
    # Tiêu 원소절, Tết Đoan Ngọ 단오, Vu Lan 우란분절, Tết Trung Thu
    # 중추절), 뗏과 웅왕은 ko.wikipedia의 표기
    "tet": "뗏",
    "tet_nguyen_tieu": "원소절",
    "hung_kings": "웅왕 기념일",
    "tet_doan_ngo": "단오",
    "vu_lan": "우란분절",
    "tet_trung_thu": "중추절",
    "kitchen_gods": "부엌신의 날",
}


# ko.wikipedia「태국의 공휴일」「러이끄라통」「송끄란」. 카오 판사와 옥 판사는
# 음역
THAI_FESTIVALS = {
    "makha": "마카 부차",
    "visakha": "비사카 부차",
    "asalha": "아살라 부차",
    "khao_phansa": "카오 판사",
    "ok_phansa": "옥 판사",
    "loy_krathong": "러이끄라통",
    "songkran": "송끄란",
}


PACIFIC_COUNSEL = {
    "source": "출처: {site}",
}


# "{animal}의 해": 말의 해
ZODIAC = {
    "rat": "쥐",
    "ox": "소",
    "tiger": "호랑이",
    "rabbit": "토끼",
    "dragon": "용",
    "snake": "뱀",
    "horse": "말",
    "goat": "양",
    "monkey": "원숭이",
    "rooster": "닭",
    "dog": "개",
    "pig": "돼지",
}


# ko.wikipedia의 각 달 문서 제목
HIJRI_MONTHS = {
    "muharram": "무하람",
    "safar": "사파르",
    "rabi_al_awwal": "라비 알아우왈",
    "rabi_al_thani": "라비 알타니",
    "jumada_al_ula": "주마다 알아우왈",
    "jumada_al_thani": "주마다 알타니",
    "rajab": "라자브",
    "shaban": "샤아반",
    "ramadan": "라마단",
    "shawwal": "샤우왈",
    "dhu_al_qadah": "두 알카이다",
    "dhu_al_hijjah": "두 알히자",
}


# ko.wikipedia 문서 제목 (이슬람의 설, 아슈라, 마울리드, 라일라트 알카다르,
# 이드 알피트르, 아라파의 날, 이드 알아드하)
HIJRI_OBSERVANCES = {
    "new_year": "이슬람의 설",
    "ashura": "아슈라",
    "mawlid": "마울리드",
    "ramadan": "라마단 시작",
    "qadr": "라일라트 알카다르",
    "eid_fitr": "이드 알피트르",
    "arafah": "아라파의 날",
    "eid_adha": "이드 알아드하",
}


# ko.wikipedia「노루즈」「얄다」「사데」. 나머지는 음역
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "노루즈",
    "sizdah_bedar": "시즈다 베다르",
    "tirgan": "티르간",
    "mehregan": "메흐레간",
    "yalda": "얄다의 밤",
    "sadeh": "사데",
    "chaharshanbe_suri": "차하르샨베 수리",
}


SKY = {
    "sun": "태양", "moon": "달",
    "mercury": "수성", "venus": "금성", "mars": "화성",
    "jupiter": "목성", "saturn": "토성", "uranus": "천왕성",
    "neptune": "해왕성",
    "facing": "{dir} 방향",
    "field_of_view": "시야 {deg}°",
    "overhead": "천정",
    "planets_none": "보이는 행성 없음",
    "star": "별",
    "magnitude": "{mag}등급",
    "search_prompt": "이름 또는 목록 번호",
    "search_none": "해당 이름 없음",
    "rises_at": "{name}은(는) {time}에 {dir}에서 뜸",
    "never_rises": "{name}은(는) 여기서 뜨지 않음",
    "search_jump": "다시 Enter로 그 시각으로 이동",
    "tradition": "전통",
}


SKY_CULTURES = {
    "anutan": "아누타",
    "belarusian": "벨라루스",
    "blackfoot": "블랙풋",
    "boorong": "부롱",
    "bugis": "부기스",
    "chinese": "중국",
    "chinese-modern": "현대 중국",
    "hawaiian": "하와이",
    "indian": "인도 베다",
    "japanese": "일본 28수",
    "mandar": "만다르",
    "maori": "마오리",
    "mongolian": "몽골",
    "norse": "노르드",
    "romanian": "루마니아",
    "ruelle": "뤼엘",
    "sami": "사미",
    "siberian": "시베리아",
    "tongan": "통가",
    "tukano": "투카노",
    "snt": "서양 (Sky & Telescope)",
    "rey": "서양 (H.A.Rey)",
}


# ko.wikipedia「히브리력」의 월 이름 표 (니산월은 문서 제목). 윤년의 두
# 아달월은 같은 문서의 "첫째 아달월", "둘째 아달월"
HEBREW_MONTHS = {
    "nisan": "니산월",
    "iyar": "시브월",
    "sivan": "시완월",
    "tammuz": "담무스월",
    "av": "아브월",
    "elul": "엘룰월",
    "tishrei": "디스리월",
    "cheshvan": "말케스월",
    "kislev": "키슬레브월",
    "tevet": "데벳월",
    "shevat": "스밧월",
    "adar": "아달월",
    "adar_2": "둘째 아달월",
    "adar_1": "첫째 아달월",
}


# ko.wikipedia 문서 제목 (욤 키푸르, 초막절, 하누카, 부림절, 유월절,
# 칠칠절, 티샤 바브)과「나팔절」문서의 로슈 하샤나. 문서가 없는 셋은 음역
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "로슈 하샤나",
    "yom_kippur": "욤 키푸르",
    "sukkot": "초막절",
    "shemini_atzeret": "셰미니 아체레트",
    "simchat_torah": "심하트 토라",
    "shemini_atzeret_simchat_torah": "셰미니 아체레트 / 심하트 토라",
    "hanukkah": "하누카",
    "tu_bishvat": "투 비슈바트",
    "purim": "부림절",
    "pesach": "유월절",
    "shavuot": "칠칠절",
    "tisha_bav": "티샤 바브",
}


# 명령줄의 문구. 도움말은 "…표시", "…설정" 같은 명사형으로 끝내고, 결과와
# 오류 메시지는 화면의 문구처럼 합니다체로 쓴다. 명령 이름, 플래그, 선택지,
# 대문자 자리표시자, 입력할 명령은 그대로 둔다. 조사는 읽는 소리에 맞추고
# ("metric으로", "imperial로"), 무엇이 들어올지 모르는 자리 뒤에서는
# (으)로처럼 쓰거나 "옵션", "명령" 같은 명사를 붙여 피한다.
CLI = {
    # 선택지를 "또는"으로 잇는다. {rest}는 코드에서 ", "로 이어진다
    "or_two": "{first} 또는 {last}",
    "or_more": "{rest} 또는 {last}",

    # 사용법 화면
    "usage_description": "linecast {version} — 터미널에서 보는 날씨, 햇빛, 달, 하늘, 조석, 레이더, 지도",
    "section_commands": "명령",
    "section_settings": "설정 (값 없이 실행하면 표시, 값을 주면 저장)",
    "section_housekeeping": "관리",
    "usage_epilog": ("플래그로 한 번만 설정을 바꿀 수 있음: --location \"서울\" 또는 "
                     "37.57,126.98, --lang fr, --imperial, --24h. 각 명령의 옵션은 --help로 "
                     "확인."),
    "moon_tonight": "{icon} {name}, {percent} 밝음",
    "blurb_weather": "현재 날씨, 하루 기온 곡선, 예보, 특보",
    "blurb_sunshine": "새벽부터 해 질 녘까지 태양의 궤적, 또는 1년 전체",
    "blurb_moon": "오늘 밤 달의 모습, 월출과 월몰, 한 달 달력",
    "blurb_sky": "머리 위의 별, 행성, 은하수를 보이는 그대로",
    "blurb_tides": "가장 가까운 관측소의 조석, 없으면 전 지구 모델",
    "blurb_radar": "지도 위의 기상 레이더, 지난 1시간과 앞으로 1시간",
    "blurb_maps": "거리 지도, 음영 기복 지형, 경로",
    "blurb_link": "linecast 옆에 weather, moon … 같은 짧은 명령 생성",
    "blurb_doctor": "파일 위치, 터미널 지원 기능, 응답하는 제공자",
    "blurb_completion": "bash, zsh, fish, nushell용 셸 자동 완성 스크립트",
    "blurb_location": "IP 주소로 추정한 위치 대신 쓸 고정 위치",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: 풍속 단위 (다른 단위와 별개)",
    "blurb_clock": "12시간제 또는 24시간제",
    "blurb_week": "{choices}: 달력 보기의 주 시작 요일",
    "blurb_dewpoint": "{choices}: 시간별 기온 곡선 뒤에 이슬점을 흐린 선으로 표시",
    "blurb_dates": "{choices}: 날짜를 쓰는 달력 (페르시아어 기본값은 solar-hijri)",
    "blurb_digits": "latin (0-9) 또는 native: 숫자 표기 (페르시아어 기본값은 native, ۰-۹)",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: 달 보기에 함께 표시할 전통 달력",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong 외 17개 또는 none: sky가 그리는 "
                      "별자리 문화"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili 또는 none: "
                    "sunshine에서 쓸 시간 체계"),

    # argparse의 틀
    "argparse_usage": "사용법: ",
    "argparse_options": "옵션",
    "argparse_positionals": "위치 인수",
    "argparse_error": "{prog}: 오류: {message}",

    "help_flag": "이 도움말을 표시하고 종료",
    "version_flag": "프로그램 버전을 표시하고 종료",
    "debug_flag": "진단 정보를 표준 오류로 출력",

    "view_epilog": "실시간 보기에서 ? 키로 조작법 표시, Esc 키로 도움말 닫기.",
    "group_units_clock_language": "단위, 시간 형식, 언어",
    "group_units_language": "단위, 언어",
    "group_clock_language": "시간 형식, 언어",
    "group_language": "언어",
    "group_icons_colors": "아이콘, 색상",
    "group_output": "출력",
    "group_other": "기타",

    # 여러 보기에 공통인 플래그
    "location_help": "위치 ('lat,lng' 또는 장소 이름)",
    "celsius_help": "다른 단위와 관계없이 기온을 섭씨로",
    "fahrenheit_help": "다른 단위와 관계없이 기온을 화씨로",
    "kn_knots": "kn (노트)",
    "wind_units_help": ("{choices}\n다른 단위와 관계없이 풍속을 이 단위로 표시. 기본값: 야드파운드법"
                        "이면 mph, 미터법이면 예보에서 m/s를 쓰는 언어는 m/s, 그 외는 km/h. "
                        "'linecast wind' 명령으로 저장"),
    "clock_24_help": "24시간제",
    "clock_12_help": "12시간제",
    "lang_help": ("{codes}, 또는 지역 변형: {variants}\nlinecast가 쓰는 언어. 기본값: 터미널의 "
                  "언어. 'linecast language' 명령으로 저장"),
    "icons_help": ("Nerd Font 글리프, 표준 이모지 또는 일반 유니코드. 기본값: 터미널이 표시할 수 "
                   "있는 것. 'linecast icons' 명령으로 저장"),
    "classic_colors_help": "터미널 색상에 맞추지 않고 고정 팔레트 사용",
    "print_help": "실시간 보기 대신 한 번만 출력",
    "width_help": "렌더링 너비. 셀 수 또는 터미널 대비 비율 (예: 80, 50%). --print 포함",
    "height_help": "렌더링 높이. 셀 수 또는 터미널 대비 비율 (예: 24, 50%). --print 포함",
    "oneline_help": "상태 표시줄이나 프롬프트용 한 줄 출력",
    "prose_help": "예보를 문장으로 출력. --oneline과 함께 쓰면 그 뒤에 이어짐",
    "json_help": "기계가 읽을 수 있는 JSON 출력 (--print 포함)",
    "search_help": "위치를 검색하고 종료",

    # 플래그 오류
    "zoom_invalid": "0보다 큰 도 단위 값이 필요합니다 (입력값: {value})",
    "dimension_invalid": "양의 셀 수 또는 비율이 필요합니다 (0 < % <= 100)",
    "wind_units_invalid": "{choices} 중 하나가 필요합니다 (입력값: {value})",
    "flags_together": "{first} 옵션은 {second} 옵션과 함께 쓸 수 없습니다",
    "size_flags_together": "--width와 --height는 보기 크기를 정하므로 {flags} 옵션과 함께 쓸 수 없습니다",
    "view_flag_refused_today": ("{flag} 옵션에는 {mode} 출력이 없습니다 ({flag} 옵션은 보기를 열고, "
                                "{mode} 옵션은 오늘을 출력)"),
    "view_flag_refused_now": ("{flag} 옵션에는 {mode} 출력이 없습니다 ({flag} 옵션은 보기를 열고, "
                              "{mode} 옵션은 현재를 출력)"),

    # weather --help
    "weather_metric_help": "미터법: 섭씨, km/h (쓰는 언어에서는 m/s), mm",
    "weather_imperial_help": "야드파운드법: 화씨, mph, 인치",
    "weather_temp_range_help": ("기온 그래프의 눈금: 이곳의 평년 1년 (climate), 이 예보만 "
                                "(forecast), -40~50°C (world). 기본값: auto, 창 높이가 충분하면 "
                                "climate"),
    "weather_no_shading_help": "시간별 그래프 뒤에 낮과 밤 음영을 넣지 않음",
    "weather_dewpoint_help": "시간별 기온 곡선 뒤에 이슬점을 흐린 선으로 표시",
    "weather_year_help": ("연 보기로 열기: 최고·최저 기온과 강수량을 지난 10년과 비교 (v로 예보 / "
                          "월 / 연 보기 전환)"),
    "weather_month_help": ("이번 달 시간별 기온으로 열기 (화살표로 달 이동, m으로 기온 / 평균과의 "
                           "편차 전환)"),
    "weather_month_departure_help": "이번 달의 10년 시간별 평균과의 편차로 열기",

    # tides --help
    "tides_metric_help": "조위를 미터로 표시",
    "tides_imperial_help": "조위를 피트로 표시",
    "tides_location_help": "현재 위치 대신 'lat,lng' 또는 장소 이름에서 가장 가까운 관측소 찾기",
    "tides_station_help": "관측소 ID 또는 이름 (제공자 무관)",
    "tides_search_help": "관측소를 검색하고 종료. 검색어가 없으면 --nearby와 같음",
    "tides_nearby_help": "가장 가까운 조위 관측소 목록을 표시하고 종료",
    "tides_month_help": "월 보기로 열기: 하루 한 줄씩 조석 표시 (v로 보기 전환)",
    "tides_year_help": ("연 보기로 열기: 예측한 하루 조차와, 있으면 실측 극값. 연중 예측이 있는 "
                        "제공자 필요"),
    "tides_makeup_help": ("조석을 움직이는 것으로 열기: 한 달, 1년, 달의 긴 주기에 걸친 원인. 연중 "
                          "예측이 있는 제공자 필요"),

    # sunshine --help
    "sunshine_no_text_help": "위치와 시계만 남기고 보조 글자 숨기기 (t로 전환)",
    "sunshine_year_help": ("연 보기로 열기: 1년의 하루하루를 낮과 밤 하늘의 세로줄로 표시 (v로 보기 "
                           "전환)"),
    "sunshine_dst_help": ("연 보기에서 시계 변경 (서머타임)을 계단으로 표시하고, 각 날을 그날의 UTC "
                          "오프셋으로 그림 (기본값: 1년 내내 오늘의 오프셋)"),
    "sunshine_hours_help": ("{choices}\n전통적인 시간 체계로 하루를 표시. islamic-mwl처럼 특정 "
                            "계산법이나 학파에 따른 기도 시간은 'linecast hours --help'에 목록이 "
                            "있음. 기본값: 언어 고유의 체계가 있으면 그것. 'linecast hours' 명령으로 "
                            "저장"),

    # moon --help
    "moon_no_text_help": "달 표면 보기의 글자 숨기기 (t로 전환, 달력은 그대로)",
    "moon_month_help": "월 보기로 열기: 한 달의 위상을 담은 달력 (v로 보기 전환)",
    "moon_calendar_help": ("{choices}\n전통 달력과 그 명절, 또는 『The Old Farmer's Almanac』을 "
                           "추가. 기본값: 언어 고유의 달력이 있으면 그것. 'linecast calendar' "
                           "명령으로 저장"),
    "moon_week_start_help": ("월 보기에서 주가 시작하는 요일. 기본값: 그 나라 달력의 관습. "
                             "'linecast week' 명령으로 저장"),

    # sky --help
    "sky_facing_help": ("바라볼 방향: 방위 (N, NE, E, …) 또는 각도로 나타낸 방위각 (기본값: 달이 "
                        "떠 있으면 달, 아니면 밝은 행성, 그것도 없으면 남쪽)"),
    "sky_at_help": "이름이나 목록 번호로 천체를 열고 화면에 맞게 확대 (베가, 목성, 오리온자리, M31)",
    "sky_fov_help": "화면 가로에 담을 하늘의 각도, 6~236도 (기본값 110, 실시간으로 +와 -로 확대·축소)",
    "sky_culture_help": ("{choices}\nIAU 별자리 대신 다른 전통의 별자리와 별 이름을 그림. 실시간으로 "
                         "c를 눌러 차례로 전환. 기본값: 언어 고유의 하늘이 있으면 그것. "
                         "'linecast culture' 명령으로 저장"),

    # radar --help
    "radar_metric_help": "미터법: 섭씨, km/h (쓰는 언어에서는 m/s), 킬로미터",
    "radar_imperial_help": "야드파운드법: 화씨, mph, 마일",
    "radar_zoom_help": "위아래로 보여 줄 위도 범위 (도, 기본값 6)",
    "radar_theme_help": ("{choices}\n비와 눈을 그리는 색 단계. 실시간으로 t를 눌러 선택. 기본값: "
                         "terminal, 터미널 자체 팔레트로 만든 색 단계"),
    "radar_layer_help": ("{choices}\n지도에 표시할 것: 레이더로 본 비와 눈, 또는 1시간마다 갱신되는 "
                         "구름 위성 모자이크. 실시간으로 S를 눌러 전환. 기본값: radar"),
    "radar_layers_help": ("{choices}\n겹쳐 표시할 것: 기온은 색조로, 바람은 화살표로. 실시간으로 1와 "
                          "2로 켜고 끔. 기본값: 없음"),
    "radar_source_help": ("librewxr, rainviewer 또는 iem (NEXRAD, 미국만): 장소에 맞춰 고른 제공자 "
                          "대신 이 제공자의 영상을 사용 (비교용)"),

    # maps --help
    "maps_metric_help": "미터법: 킬로미터와 미터",
    "maps_imperial_help": "야드파운드법: 마일과 피트",
    "maps_no_text_help": "머리말과 꼬리말 숨기기 (t로 전환, f로 라벨 조절)",
    "maps_zoom_help": "위아래로 보여 줄 위도 범위 (도, 기본값: 거리 보기 0.05, 지형 보기 4)",
    "maps_view_help": ("street는 거리 지도, terrain은 지형 기복, now는 낮과 밤, 구름을 담은 지형 "
                       "지구본을 글자와 라벨 없이 천천히 돌리는 보기 (t, f, 스페이스로 전환). 기본값: "
                       "street"),
    "maps_to_help": "출발지에서 장소 또는 'lat,lng'까지의 경로",
    "maps_from_help": "장소 또는 'lat,lng'에서 출발하는 경로 (기본값: 현재 위치)",
    "maps_profile_help": "{choices}: 경로의 이동 수단 (기본값 car)",

    # linecast completion --help
    "completion_description": "셸 자동 완성 스크립트를 출력. 모든 명령, 플래그, 짧은 명령 이름 포함",
    "completion_epilog": ("Bash와 zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: 스크립트를 "
                          "~/.config/nushell/completions에 저장하고 config.nu에서 `use`로 불러옴. "
                          "그때까지 `linecast link`가 만든 짧은 명령 이름도 포함."),
    "completion_shell_help": "bash, zsh, fish 또는 nu (nushell)",
    "completion_unknown_shell": "linecast completion: 알 수 없는 셸 '{shell}'",
    "completion_shells": "다음 중 하나를 지정하세요: {shells}",

    # linecast link
    "link_description": "짧은 명령을 linecast 링크로 생성 (또는 제거)",
    "link_dir_help": "링크를 둘 위치 (기본값: linecast와 같은 위치)",
    "link_remove_help": "이 명령이 만든 링크 제거",
    "link_in": "{directory}에:",
    "link_linked": "{name}: linecast에 링크했습니다",
    "link_copied": "{name}: linecast를 복사했습니다",
    "link_kept": "이미 링크됨: {names}",
    "link_refused": ("{name}: 다른 프로그램이 이미 설치되어 있어 그대로 두었습니다 (대신 alias "
                     "{name}='linecast {name}' 사용)"),
    "link_not_on_path": "{directory} 경로가 PATH에 없습니다.",
    "link_removed": "제거했습니다: {names}",
    "link_none_removed": "제거할 것이 없습니다",
    "link_not_ours": "{name}: linecast 링크가 아니므로 그대로 두었습니다",
    "link_no_binary": ("linecast link에는 설치된 linecast 실행 파일이 필요합니다. python -m이 아니라 "
                       "`linecast link`로 실행하세요."),
    "link_not_a_directory": "{directory} 경로는 디렉터리가 아닙니다.",
    "link_cannot_write": ("{directory}에 쓸 수 없습니다: {reason}. --dir 옵션으로 ~/.local/bin처럼 "
                          "PATH에 있는 자신의 디렉터리에 링크를 둘 수 있습니다."),

    # 보기를 열기 전에 끝나는 명령의 오류
    "unknown_command": "linecast: 알 수 없는 명령 '{command}'",
    "did_you_mean": "'{command}' 명령을 찾으셨나요?",
    "run_help": "사용법은 'linecast --help'로 확인하세요.",
    "place_not_found": "일치하는 위치가 없습니다: \"{query}\"",
    "place_off_planet": ("지구 위의 위치가 아닙니다: \"{query}\". 위도는 -90~90, 경도는 -180~180 "
                         "범위입니다."),
    "search_failed": "검색하지 못했습니다: {error}",
    "location_unknown": "위치를 확인할 수 없습니다.",
    "weather_unavailable": "날씨 데이터를 가져오지 못했습니다.",
    # "또는:"은 "사용법:"과 같은 너비로 맞춰 명령이 같은 열에서 시작한다
    "search_usage_flag": "사용법: {prog} --location LAT,LNG",
    "search_usage_or": "  또는: linecast location set LAT,LNG",
    "search_usage": "사용법: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: 잘못된 이동 수단 '{profile}' — {choices} 중에서 선택하세요",
    "maps_geocoder_unreachable": "maps: {flag} 옵션의 장소를 찾을 지오코딩 서비스에 연결할 수 없습니다",
    "radar_unknown_theme": "알 수 없는 레이더 테마 \"{theme}\". 테마: {themes}.",
    "radar_unknown_layers": "\"{layers}\"에 알 수 없는 레이더 레이어가 있습니다. 레이어: temp, wind.",
    "radar_unknown_layer": "알 수 없는 레이더 레이어입니다. 레이어: radar, satellite.",
    "radar_unknown_source": "알 수 없는 레이더 제공자입니다. 제공자: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "방향이 아닙니다: {text}",
    "sky_not_found": "하늘에 그런 이름이 없습니다: {name}",
    "sky_not_found_near": "하늘에 그런 이름이 없습니다: {name}. 혹시 {near} 아닌가요?",
    "tides_no_station_matching": ("일치하는 관측소가 없습니다: \"{query}\". `linecast tides "
                                  "--nearby`로 가장 가까운 관측소 목록을 볼 수 있습니다."),
    "tides_location_unknown": "조위 관측소를 찾을 위치를 확인할 수 없습니다.",
    "tides_no_station": ("100해리 안에 조위 관측소가 없고, 전 지구 조석 모델도 이곳을 다루지 "
                         "않습니다 (내륙?)."),
    "tides_no_station_try": ("`linecast tides --nearby`로 가장 가까운 관측소를 보거나 `linecast "
                             "tides --station <id or name>` 명령을 써 보세요."),
    "tides_tidecheck_hint": ("더 많은 관측소를 쓰려면 LINECAST_TIDECHECK_KEY를 설정하세요 "
                             "(tidecheck.com에서 무료)."),
    "tides_view_unavailable": ("{station}에서는 {flag} 옵션을 쓸 수 없습니다: 이 제공자는 연중 예측이 "
                               "없습니다. --month를 써 보세요"),
    "tides_nearest": "가장 가까운 조위 관측소:",
    "tides_more_stations": "... 외 {n}곳",
    "tides_station_hint": "하나를 보려면 `linecast tides --station <id or name>` 명령을 쓰세요.",
    "tidecheck_used": "TideCheck: 오늘 (UTC) 무료 요청 {limit}회 중 {used}회 사용",
    "tidecheck_spent": ("TideCheck: 오늘 (UTC) 무료 요청 {limit}회를 모두 사용, 초기화될 때까지 "
                        "캐시된 결과만 사용"),
    "tidecheck_sent": "TideCheck: 오늘 (UTC) 보낸 요청 {used}회",

    # doctor --help
    "doctor_description": "linecast가 파일을 두는 곳, 터미널에 대해 아는 것, 응답하는 제공자를 표시",
    "doctor_offline_help": "제공자 응답 확인 건너뛰기",
    "doctor_json_help": "같은 보고서를 JSON 객체 하나로 출력 (버그 보고용)",

    # 설정 명령
    "setting_fixed": "고정",
    "setting_overridden": "저장된 설정 ({saved})보다 {source} 값이 우선합니다.",
    "setting_run_to_fix": "고정하려면 {commands} 명령을 실행하세요.",
    "setting_run_to_fix_one": "고정하려면 {commands} 중 하나를 실행하세요.",
    "setting_run_auto_default": "기본값으로 돌아가려면 '{command}' 명령을 실행하세요.",
    "setting_run_auto_again": "다시 언어를 따르려면 '{command}' 명령을 실행하세요.",
    "setting_run_auto_instead": "대신 언어를 따르려면 '{command}' 명령을 실행하세요.",
    "setting_help_show": "현재 {name} 설정 표시 (기본값)",
    "setting_help_auto_language": "저장된 설정을 지우고 언어를 따름",
    "config_unsaved": "설정을 {path}에 저장하지 못했습니다: {reason}",
    "config_unreadable": "읽을 수 없습니다 ({error}). 고치거나 지운 뒤 다시 시도하세요",
    "config_not_object": "JSON 객체가 들어 있지 않습니다. 고치거나 지운 뒤 다시 시도하세요",

    # linecast location
    "location_description": "IP 위치 추정보다 우선하는 고정 위치를 표시하거나 설정",
    "location_help_set": "고정 위치 저장",
    "location_help_place": "장소 이름 또는 'lat,lng'",
    "location_help_auto": "고정 위치를 지우고 IP 위치 추정 사용",
    "location_help_search": "검색어와 일치하는 장소 목록 표시",
    "location_help_query": "장소 이름의 일부",
    "location_auto_tag": "auto (IP 위치 추정)",
    "location_run_auto": "IP 위치 추정으로 돌아가려면 'linecast location auto' 명령을 실행하세요.",
    "location_set": "위치를 {label}(으)로 설정했습니다 ({latlng})",
    "location_auto": "위치를 auto로 설정했습니다 (IP 위치 추정)",

    # linecast language
    "language_description": "linecast가 쓰는 언어를 표시하거나 설정",
    "language_help_action": "현재 언어 표시 (기본값), 언어 코드 저장, 또는 auto로 터미널 언어 따르기",
    "language_epilog": ("언어: {codes}. 지역 변형: {variants}. 로캘 이름도 쓸 수 있음 (zh-TW는 "
                        "zh-Hant, pt_BR은 pt). 그 밖의 두 글자 코드는 그 언어로 제공하는 제공자 "
                        "(예: 인도의 특보)를 위해 저장되며, 나머지는 영어로 표시."),
    "language_invalid": "언어 코드가 아닙니다: '{value}'. 다음 중에서 고르세요: {codes}",
    "language_unspoken": "linecast가 지원하지 않는 언어이므로 영어 (제공자가 그 언어로 제공하는 부분 제외)",
    "language_default": "기본값",
    "language_pick": "'linecast language <code>' 명령으로 다음 중 하나를 고르세요:",
    "language_variants": "또는 지역 변형:",
    "language_run_auto": "터미널 언어를 따르려면 'linecast language auto' 명령을 실행하세요.",
    "language_set": "언어를 {code}(으)로 설정했습니다 ({name})",
    "language_auto_locale": "언어를 auto로 설정했습니다 ({source}에서 {code} {name})",
    "language_auto_english": "언어를 auto로 설정했습니다 (영어)",

    # linecast units
    "units_description": "측정 단위를 표시하거나 설정",
    "units_help_metric": "어디서나 섭씨, km/h (일부 언어는 m/s), mm, 미터",
    "units_help_imperial": "어디서나 화씨, mph, 인치, 피트",
    "units_help_auto": "저장된 단위를 지우고 국가의 단위 사용",
    "units_auto_unknown": "auto: 국가를 알 수 없어 metric",
    "units_set_metric": "단위를 metric으로 설정했습니다 (섭씨, km/h 또는 m/s, mm, 미터)",
    "units_set_imperial": "단위를 imperial로 설정했습니다 (화씨, mph, 인치, 피트)",
    "units_auto": "단위를 auto로 설정했습니다 (metric, 미국에서는 imperial)",

    # linecast wind
    "wind_description": "weather와 radar의 풍속 단위를 표시하거나 설정",
    "wind_help_kmh": "다른 단위와 관계없이 시속 킬로미터",
    "wind_help_ms": "다른 단위와 관계없이 초속 미터",
    "wind_help_mph": "다른 단위와 관계없이 시속 마일",
    "wind_help_kn": "다른 단위와 관계없이 노트",
    "wind_help_auto": "저장된 풍속 단위를 지우고 단위와 언어를 따름",
    "wind_auto_tag": "auto: {units} 단위, {code}",
    "wind_set": "풍속 단위를 {unit}(으)로 설정했습니다",
    "wind_auto": "풍속 단위를 auto로 설정했습니다 (단위와 언어를 따름)",

    # linecast clock
    "clock_description": "시간 형식 (12시간제 또는 24시간제)을 표시하거나 설정",
    "clock_help_12": "어디서나 12시간제",
    "clock_help_24": "어디서나 24시간제",
    "clock_help_auto": "저장된 시간 형식을 지우고 국가의 형식 사용",
    "clock_value": "{n}시간제",
    "clock_auto_unknown": "auto: 국가를 알 수 없어 24시간제",
    "clock_set": "시간 형식을 {n}시간제로 설정했습니다",
    "clock_auto": "시간 형식을 auto로 설정했습니다 (국가를 따름)",

    # linecast week
    "week_description": "달의 월 보기에서 주가 시작하는 요일을 표시하거나 설정",
    "week_help_monday": "어디서나 월요일부터 주 시작",
    "week_help_sunday": "어디서나 일요일부터 주 시작",
    "week_help_saturday": "어디서나 토요일부터 주 시작",
    "week_help_auto": "저장된 주 시작 요일을 지우고 국가의 관습 사용",
    "week_auto_unknown": "auto: 국가를 알 수 없어 monday",
    "week_set": "주 시작 요일을 {week}(으)로 설정했습니다",
    "week_auto": "주 시작 요일을 auto로 설정했습니다 (국가를 따름)",

    "dewpoint_description": "시간별 그래프의 이슬점 선을 표시하거나 설정",
    "dewpoint_help_off": "시간별 그래프에 이슬점 선을 넣지 않음",
    "dewpoint_help_on": "시간별 기온 곡선 뒤에 이슬점을 흐린 선으로 표시",
    "dewpoint_help_auto": "저장된 설정을 지움 (기본값: off)",
    "dewpoint_set": "이슬점 선 설정: {value}",
    "dewpoint_auto": "이슬점 선 설정: auto (기본값: off)",

    # linecast dates
    "dates_description": "날짜를 쓰는 달력을 표시하거나 설정",
    "dates_help_gregorian": "모든 언어에서 그레고리력 날짜",
    "dates_help_solar_hijri": "모든 언어에서 이란의 공식 달력인 이란력 (태양 헤지라력) 날짜",
    "dates_auto_tag": "auto: --lang fa에서는 solar-hijri, 그 외에는 gregorian",
    "dates_set": "모든 언어에서 날짜를 {choice} 달력으로 설정했습니다",
    "dates_auto": "날짜를 auto로 설정했습니다 (--lang fa에서는 solar-hijri, 그 외에는 gregorian)",

    # linecast digits
    "digits_description": "숫자를 쓰는 방식을 표시하거나 설정",
    "digits_help_latin": "모든 언어에서 0-9",
    "digits_help_native": "언어 고유의 숫자 (페르시아어는 ۰-۹). 고유 숫자가 없는 언어는 영향 없음",
    "digits_auto_tag": "auto: 고유 숫자가 있는 언어는 그 숫자, 그 외에는 0-9",
    "digits_set_latin": "숫자를 모든 언어에서 0-9로 설정했습니다",
    "digits_set_native": "숫자를 각 언어 고유의 숫자로 설정했습니다 (있는 경우)",
    "digits_auto": "숫자를 auto로 설정했습니다 (고유 숫자가 있는 언어는 그 숫자, 그 외에는 0-9)",

    # linecast icons
    "icons_description": "아이콘 세트를 표시하거나 설정",
    "icons_help_nerd": "어디서나 Nerd Font 글리프 (글꼴이 Nerd Font여야 함)",
    "icons_help_emoji": "어디서나 표준 이모지",
    "icons_help_plain": "어디서나 일반 유니코드",
    "icons_help_auto": "저장된 아이콘을 지우고 터미널에서 감지",
    "icons_detected": "터미널에서 감지했습니다. 파이프로 출력할 때는 항상 plain입니다.",
    "icons_set_nerd": "아이콘을 nerd로 설정했습니다 (Nerd Font 글리프)",
    "icons_set_emoji": "아이콘을 emoji로 설정했습니다 (표준 이모지)",
    "icons_set_plain": "아이콘을 plain으로 설정했습니다 (일반 유니코드)",
    "icons_auto": "아이콘을 auto로 설정했습니다 (터미널에서 감지)",

    # linecast calendar. 각 달력 줄 첫머리의 이름, 장소, 명절과 달 이름은
    # 영어판 그대로
    "calendar_description": "달 보기에 함께 표시할 전통 달력을 표시하거나 설정",
    "calendar_help_chinese": "农历 — UTC+8 기준 삭에서 달을 나눔",
    "calendar_help_japanese": "旧暦 — 같은 규칙, UTC+9 기준",
    "calendar_help_korean": "음력 — 같은 규칙, UTC+9 기준",
    "calendar_help_vietnamese": "âm lịch — 같은 규칙, UTC+7 기준",
    "calendar_help_thai": "จันทรคติไทย — Suriyayart 계산법, วันพระ와 명절 포함",
    "calendar_help_hawaiian": "Kaulana Mahina — Hawaiʻi에서 처음 보이는 초승달부터 밤을 셈",
    "calendar_help_samoan": "American Samoa — Pago Pago에서 처음 보이는 초승달부터 밤을 셈",
    "calendar_help_chamorro": "Guam — Hagåtña에서 처음 보이는 초승달부터 밤을 셈",
    "calendar_help_refaluwasch": "CNMI — 같은 밤, CHamoru와 Refaluwasch 이름을 함께 표시",
    "calendar_help_islamic": ("Umm al-Qura — 사우디아라비아의 공식 규칙에 따른 이슬람력 날짜, 라마단, "
                              "두 이드와 그 밖의 기념일 포함"),
    "calendar_help_hebrew": "히브리력 — 고정 달력에 따른 날짜, 로슈 하샤나, 유월절과 그 밖의 명절 포함",
    "calendar_help_icelandic": ("Misseristal — 옛 아이슬란드 달력의 여름과 겨울 주, Harpa부터 "
                                "Einmánuður까지의 달, 이름 있는 날과 달"),
    "calendar_help_almanac": "Old Farmer's Almanac — 달에 따른 원예와 솔루나 시간대",
    "calendar_help_none": "언어와 관계없이 달력 줄을 표시하지 않음",
    "calendar_help_auto": "저장된 달력을 지우고 언어를 따름",
    "calendar_natural": ("--lang zh에서는 chinese, ja에서는 japanese, ko에서는 korean, vi에서는 "
                         "vietnamese, th에서는 thai, fa, ar, ur에서는 islamic, he에서는 hebrew, is에서는 "
                         "icelandic, 그 외에는 none"),
    "calendar_set_none": "달력을 껐습니다. 달 패널에는 위상 줄만 남습니다",
    "calendar_set_lunisolar": ("달력을 {choice}(으)로 설정했습니다: 모든 언어에서 달 보기에 음력 날짜, "
                               "절기, 다음 명절을 표시합니다"),
    "calendar_set_hawaiian": ("달력을 {choice}(으)로 설정했습니다: 모든 언어에서 달 보기에 밤마다의 "
                              "이름 (pō mahina, 그 anahulu, 그 조언)을 표시합니다"),
    "calendar_set_samoan": ("달력을 {choice}(으)로 설정했습니다: 모든 언어에서 아메리칸사모아 태음력에 "
                            "따른 밤마다의 이름 (Masina Fou부터 Masina Maunā까지)을 표시합니다"),
    "calendar_set_chamorro": ("달력을 {choice}(으)로 설정했습니다: 모든 언어에서 괌 태음력에 따른 "
                              "밤마다의 이름 (Sinahen Håcha부터 Sinahi까지)을 표시합니다"),
    "calendar_set_refaluwasch": ("달력을 {choice}(으)로 설정했습니다: 모든 언어에서 북마리아나 제도 "
                                 "태음력에 따른 밤마다의 이름을 CHamoru 이름 옆에 Refaluwasch 이름을 "
                                 "곁들여 표시합니다"),
    "calendar_set_islamic": ("달력을 {choice}(으)로 설정했습니다: 모든 언어에서 달 보기에 Umm al-Qura "
                             "달력에 따른 이슬람력 날짜, 다음 달, 다음 기념일을 표시합니다"),
    "calendar_set_hebrew": ("달력을 {choice}(으)로 설정했습니다: 모든 언어에서 달 보기에 히브리력 "
                            "날짜, 다음 달, 다음 명절을 표시합니다"),
    "calendar_set_icelandic": ("달력을 {choice}(으)로 설정했습니다: 모든 언어에서 달 보기에 옛 "
                               "아이슬란드 달력의 여름 또는 겨울 주, 달, 이름 있는 날과 달을 "
                               "표시합니다"),
    "calendar_set_thai": ("달력을 {choice}(으)로 설정했습니다: 모든 언어에서 달 보기에 음력 날짜, "
                          "다음 วันพระ, 다음 명절을 표시합니다"),
    "calendar_set_almanac": ("달력을 {choice}(으)로 설정했습니다: 모든 언어에서 달 보기에 『Old "
                             "Farmer's Almanac』의 원예 규칙과 그날의 솔루나 시간대를 표시합니다"),
    "calendar_auto": ("달력을 auto로 설정했습니다 (--lang zh에서는 chinese, ja에서는 japanese, "
                      "ko에서는 korean, vi에서는 vietnamese, th에서는 thai, fa, ar, ur에서는 islamic, "
                      "he에서는 hebrew, is에서는 icelandic, 그 외에는 none)"),

    # linecast hours. zmanim, Gr"a, Magen Avraham, alot, tzeit, horae,
    # vigiliae와 기도 이름 (Fajr, Asr, Isha)은 그대로, 학파는
    # ko.wikipedia의 하나피파, 샤피이파
    "hours_description": "sunshine이 하루를 나누는 시간 체계를 표시하거나 설정",
    "hours_help_halachic": "Gr\"a에 따른 zmanim: 해 뜰 때부터 해 질 때까지를 12로 나누고 하루의 기준 시각 표시",
    "hours_help_halachic_mga": "Magen Avraham에 따른 zmanim: alot부터 tzeit까지, 양쪽 72분",
    "hours_help_roman": "낮의 horae 12개, 밤의 vigiliae 4개",
    "hours_help_japanese": "不定時法 — 에도의 종에 따른 낮 6코쿠, 밤 6코쿠",
    "hours_help_islamic": "나라의 계산법에 따른 기도 시간 (Fajr부터 Isha까지)과 라마단 금식",
    "hours_help_islamic_hanafi": "위와 같음, Asr는 하나피파 기준",
    "hours_help_islamic_shafii": "위와 같음, Asr는 샤피이파 기준",
    "hours_help_method": "{name} 계산법",
    "hours_help_swahili": "스와힐리 시간: saa 1 asubuhi는 오전 7시, saa 1 usiku는 오후 7시",
    "hours_help_none": "언어와 관계없이 시간 체계 없음",
    "hours_help_auto": "저장된 시간 체계를 지우고 언어를 따름",
    "hours_natural": "--lang sw에서는 swahili, 그 외에는 none",
    "hours_run_to_choose": "{commands} 중 하나를 실행하면 그 체계로 하루를 표시합니다.",
    "hours_run_auto": "설정을 지우려면 '{command}' 명령을 실행하세요.",
    "hours_set_none": "시간 체계를 껐습니다. sunshine은 일반 시계만 표시합니다",
    "hours_set_halachic": ("시간 체계를 {choice}(으)로 설정했습니다: sunshine은 Gr\"a에 따른 "
                           "zmanim으로 하루를 표시합니다. 해 뜰 때부터 해 질 때까지 12시간과, "
                           "alot부터 tzeit까지의 하루 기준 시각입니다"),
    "hours_set_halachic_mga": ("시간 체계를 {choice}(으)로 설정했습니다: sunshine은 Magen Avraham에 "
                               "따른 zmanim으로 하루를 표시합니다. 해 뜨기 전과 해 진 뒤 72분씩을 "
                               "포함해 alot부터 tzeit까지 12시간입니다"),
    "hours_set_roman": ("시간 체계를 {choice}(으)로 설정했습니다: sunshine은 낮의 horae 12개와 밤의 "
                        "vigiliae 4개로 하루를 표시합니다"),
    "hours_set_japanese": ("시간 체계를 {choice}(으)로 설정했습니다: sunshine은 에도의 종이 치던 대로 "
                           "明六つ부터 暮六つ까지 낮과 밤의 6코쿠로 하루를 표시합니다"),
    "hours_set_islamic": ("시간 체계를 {choice}(으)로 설정했습니다: sunshine은 나라의 계산법에 따른 "
                          "기도 시간 (Fajr부터 Isha까지)과 라마단 금식을 표시합니다"),
    "hours_set_swahili": ("시간 체계를 {choice}(으)로 설정했습니다: sunshine은 스와힐리 시간으로 "
                          "하루를 표시합니다. 오전 6시부터 12시간, 오후 6시부터 12시간이며 saa 1 "
                          "asubuhi는 오전 7시입니다"),
    "hours_set_islamic_hanafi": ("시간 체계를 {choice}(으)로 설정했습니다: sunshine은 하나피파의 늦은 "
                                 "Asr로 기도 시간을 표시합니다"),
    "hours_set_islamic_shafii": ("시간 체계를 {choice}(으)로 설정했습니다: sunshine은 나라와 관계없이 "
                                 "샤피이파의 Asr로 기도 시간을 표시합니다"),
    "hours_set_method": ("시간 체계를 {choice}(으)로 설정했습니다: sunshine은 나라와 관계없이 {name} "
                         "계산법에 따른 기도 시간을 표시합니다"),
    "hours_auto": "시간 체계를 auto로 설정했습니다 (--lang sw에서는 swahili, 그 외에는 none)",

    # linecast culture
    "culture_description": "sky 명령이 그리는 별자리 문화 (어느 전통의 별자리와 별 이름을 쓸지)를 표시하거나 설정",
    "culture_help_none": "언어와 관계없이 IAU 하늘",
    "culture_help_auto": "저장된 문화를 지우고 언어를 따름",
    "culture_natural": "--lang zh에서는 chinese, 그 외에는 IAU 하늘",
    "culture_run_to_fix": ("고정하려면 'linecast culture NAME' 명령을 실행하세요. 목록은 'linecast "
                           "culture --help'에 있습니다."),
    "culture_set_none": "별자리 문화를 껐습니다. sky는 IAU 별자리와 이름을 씁니다",
    "culture_set": ("별자리 문화를 {choice}(으)로 설정했습니다: 모든 언어에서 sky는 {title} 별자리와 "
                    "별 이름을 그립니다"),
    "culture_auto": "별자리 문화를 auto로 설정했습니다 (--lang zh에서는 chinese, 그 외에는 IAU 하늘)",
}


# linecast doctor. 이름표는 왼쪽 열에 맞추므로 짧게, 설명은 "; "로 이어지므로
# 끝에 마침표를 찍지 않는다
DOCTOR = {
    "paths": "경로",
    "terminal": "터미널",
    "preferences": "설정",
    "environment": "환경 변수",
    "providers": "제공자",
    "version": "버전",
    "platform": "플랫폼",
    "install": "설치",
    "settings": "설정 파일",
    "cache": "캐시",
    "map_tiles": "지도 타일",
    "color": "색상",
    "size": "크기",
    "icons": "아이콘",
    "glyph_check": "글리프 확인",
    "glyph_width": "글리프 너비",
    "theme": "테마",
    "right_to_left": "오른쪽→왼쪽",
    "script_check": "문자 확인",
    "units": "단위",
    "wind": "풍속",
    "clock": "시간 형식",
    "dewpoint": "이슬점",
    "week": "주 시작",
    "dates": "날짜",
    "digits": "숫자",
    "location": "위치",
    "language": "언어",
    "calendar": "달력",
    "culture": "별자리 문화",
    "hours": "시간 체계",
    "install_temporary": "임시 (get.sh). 계속 쓰려면 `pip install linecast`",
    "settings_exists": "있음, {keys}",
    "settings_ignored": "{name} (무시됨)",
    "settings_no_keys": "키 없음",
    "not_created": "아직 만들어지지 않음",
    "cache_exists": "있음, 파일 {count}개, {size}",
    "more_than": "{count} 초과",
    "cache_writable": "쓰기 가능",
    "cache_not_writable": "쓰기 불가 ({reason})",
    "map_tiles_size": "그중 {size} (상한 {cap}, maps 시작 시 정리)",
    "cache_legacy": "예전 위치. 이것을 지우면 ~/Library/Caches/linecast가 대신 쓰임",
    "size_unknown": "알 수 없음 (터미널 아님)",
    "unset": "설정 안 됨",
    "set": "설정됨",
    "not_tty": "표준 출력이 tty가 아님",
    "theme_classic": "고정 팔레트 (--classic-colors)",
    "theme_probed": "터미널 팔레트 (조회함)",
    "theme_not_tty": "고정 팔레트 (조회 안 함: 표준 출력이 tty가 아님)",
    "theme_no_answer": "고정 팔레트 (터미널이 조회에 응답하지 않음)",
    "theme_tmux": "{name} 안. 터미널 팔레트를 전달하려면 tmux 3.6 이상 필요",
    "icons_nerd": "nerd font (이 터미널에 글리프가 내장됨)",
    "icons_emoji": "emoji (대화형 터미널. 글꼴이 Nerd Font라면 'linecast icons nerd' 실행)",
    "icons_plain_not_tty": "plain (표준 출력이 tty가 아님)",
    "icons_plain_console": "plain (이 콘솔이 이모지를 그리는지 알 수 없음. 'linecast icons'로 세트 선택)",
    "glyphs_measured": "이 터미널 자체의 응답",
    "glyphs_assumed": "추정. 터미널이 조회에 응답하지 않음",
    "bidi_off": "정렬 안 함 (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("linecast가 배치한 자리에서 터미널 (LINECAST_BIDI=terminal)이 각 부분을 "
                          "정렬하고 글자를 이음"),
    "bidi_terminal_known": "linecast가 배치한 자리에서 {terminal} 터미널이 각 부분을 정렬하고 글자를 이음",
    "bidi_misplaces": ("{terminal} 터미널은 오른쪽에서 왼쪽으로 쓰는 글 뒤의 내용을 너무 오른쪽에 "
                       "그리며, linecast가 바로잡을 수 없음. 페르시아어, 아랍어, 히브리어에는 다른 "
                       "터미널 사용"),
    "bidi_reads_backwards": ("페르시아어, 아랍어, 히브리어가 거꾸로 보이면 터미널 자체의 양방향 "
                             "렌더링이 꺼져 있는 것: LINECAST_BIDI=linecast로 설정"),
    "bidi_linecast": "linecast가 글자를 정렬하고 이은 뒤, 보낸 그대로 그리도록 터미널에 요청",
    "bidi_tmux": "tmux 안에서는 'set -g allow-passthrough on'이 있어야 요청이 바깥 터미널에 전달됨",
    "tides_units": "조석 {units} ({source})",
    "location_auto": "auto (IP 위치 추정)",
    "nothing_set": "설정된 것 없음",
    "providers_skipped": "건너뜀 (--offline)",
}
