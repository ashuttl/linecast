"""Traditional Chinese.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "繁體中文"


SETTINGS = {
    "script": "CJK",
    "capitals": False,
    "numeric_month_axis": True,
    "absolute_seasons": True,
    "calendar": "chinese",
    "sky_culture": "chinese",
}


DAY_NAMES = ["週一", "週二", "週三", "週四", "週五", "週六", "週日"]


FULL_DAY_NAMES = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]


# The Iranian months have no Chinese names in zh.wikipedia (伊朗曆 lists
# them in Latin letters), so they stay in the transliteration.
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


MONTH_DAY = "{mnum}月{day}日"


MOON_PHASES = ["新月", "眉月", "上弦月", "盈凸月",
               "滿月", "虧凸月", "下弦月", "殘月"]


HELP = {
    "settings": "設定",
    "save_settings": "儲存變更",
    "unsaved": "未儲存",
    "saved": "已儲存",
    "settings_saved": "已設為預設。",
    "hint_colors": "配色",
    "hint_mode": "模式",
    "hint_view": "切換檢視",
    "weather_views": "預報 / 月檢視 / 年檢視",
    "month_colors": "氣溫 / 與平均值的偏差",
    "history_refresh": "重新整理逐小時歷史資料",
    "hint_help": "說明",
    "key_wheel": "滾輪",
    "key_space": "空白鍵",
    "key_hover": "懸停",
    "key_click": "點擊",
    "key_drag": "拖曳",
    "key_enter": "Enter",
    "forecast": "瀏覽預報",
    "now": "回到現在",
    "alert": "閱讀警報",
    "radar_hover": "閱讀警報、氣溫和風",
    "browser": "在瀏覽器中開啟警報",
    "refresh": "重新整理預報",
    "time30": "時間移動30分鐘",
    "time15": "時間移動15分鐘",
    "year": "日視圖 / 年視圖",
    "bar_colors": "柱的顏色",
    "sun_times": "日出和日落時間",
    "turn_moon": "轉動月球",
    "hide_text": "隱藏 / 顯示文字",
    "calendar": "月面 / 月曆",
    "months": "移動月份",
    "years": "移動年份",
    "days": "前後移動一天",
    "ends": "開頭 / 結尾",
    "tide_views": "日視圖 / 月視圖 / 年視圖 / 構成視圖",
    "tide_views_no_year": "日視圖 / 月視圖",
    "tide_times": "該時刻的潮位",
    "moon_times": "月相及月出月落時間",
    "day": "開啟當天的月面",
    "look": "環顧四周",
    "target": "前往天體；再按前往升起時刻",
    "figures": "星座連線 / 名稱",
    "cultures": "星空文化",
    "calendars": "傳統曆法",
    "play_time": "播放時間：每秒一小時 / 一天 / 一週",
    "compass": "朝向北、東北、東、東南、南、西南、西、西北",
    "zenith": "看向天頂",
    "moon": "月亮升起時看向月亮",
    "frames": "逐格移動並暫停",
    "play": "播放 / 暫停（回到現在）",
    "temperature": "氣溫圖層",
    "wind": "風圖層",
    "alerts": "警報圖層",
    "theme": "選擇主題",
    "satellite": "雷達 / 衛星",
    "help_title": "按鍵",
    "help_close": "esc 關閉",
    "help_pan": "平移",
    "help_hover": "顯示名稱",
    "help_zoom": "縮放",
    "help_search": "搜尋",
    "help_keys": "此清單",
    "help_quit": "離開",
}


WEATHER = {
    "month_temperature": "逐小時氣溫",
    "month_departure": "與 {span} 年逐小時平均值的偏差",
    "month_from_average": "較平均值 {value}",
    "month_at_average": "平均值",
    "month_estimate": "近期模型估算",
    "month_repeat": "重複時刻：兩次讀數的平均值",
    "month_small": "此檢視至少需要 {cols} 欄和 {rows} 列。",
    "month_loading": "正在載入逐小時歷史資料…",
    "month_unavailable": "逐小時歷史資料無法取得。",
    "month_partial": "部分逐小時歷史資料無法取得。",
    "month_average": "平均值：十年間前後七天內同一時刻的資料。",
    "month_rows": "較矮的終端機每列顯示兩天；懸停可查看兩天的資料。",
    "month_missing": "缺少的小時留空；重複的時刻取平均值。",
    "month_extremes": "右側欄：每列最低和最高的小時讀數。",
    "today": "今天",
    "today_short": "今天",
    "forecast_stale": "此預報來自{day}，無法取得更新的預報。",
    "forecast_stale_at": "此預報來自{day}，{time}未能取得更新的預報。",
    "forecast_fetching": "正在取得更新的預報…",
    "alerts_unavailable": "未能取得警報資訊。",
    "alerts_stale": "警報資訊截至{when}，未能取得更新的資訊。",
    "retry_run": "請重新執行以重試。",
    "retry_key": "按 r 重試。",
    "credit_forecast": "氣象資料來源：{source}",
    "credit_alerts": "警報來源：{source}",
    "credit_current": "目前天氣來源：{source}",
    "credit_observed": "{time}觀測於{place}（相距{distance}）",
    "metric_unit_sep": "",
    "unit_kn": "節",
    "precip_inch": "英寸",
    "feels": "體感",
    "wind": "風",
    "gusts": "陣風",
    "humidity": "濕度",
    "chance": "降水機率 {p}",
    "chance_of": "降水機率 {p}",
    "cloud": "雲量 {p}",
    "heaviest_around": "{time}左右最強",
    "amount_between": "{a}至{b} {amount}",
    "amount_all_day": "全天 {amount}",
    "dew_pt": "露點",
    "uv": "UV",
    "aqi": "AQI",
    "until": "到 {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": "。",
    "sentence_join": "。",
    # Feels-like line
    "feels_humid": "濕度高，體感偏暖",
    "feels_sun": "受陽光影響，體感偏暖",
    "feels_wind": "受風影響，體感偏涼",
    "feels_dry": "空氣乾燥，體感偏涼",
    "feels_wind_cold": "受風影響，體感偏冷",
    "feels_dry_cold": "空氣乾燥，體感偏冷",
    # Comparative line
    "same_temp": "與{ref_day}相近",
    "bit_warmer": "比{ref_day}略高",
    "bit_cooler": "比{ref_day}略低",
    "warmer": "比{ref_day}高",
    "cooler": "比{ref_day}低",
    "much_warmer": "比{ref_day}高很多",
    "much_cooler": "比{ref_day}低很多",
    "today_subj": "今天高溫",
    "tomorrow_subj": "明天高溫",
    "yesterday": "昨天",
    "today_ref": "今天",
    "will_be": "{subject}{comparison}",
    # Precipitation line
    "ending": "{desc}{time}停止",
    "continuing": "{desc}將持續一整天",
    "ending_becoming": "{desc}{peak_time}轉{peak}，{time}停止",
    "continuing_becoming": "{desc}{peak_time}轉{peak}，並將持續一整天",
    "starting": "{time}可能有{desc}",
    "starting_becoming": "{time}可能有{desc}，{peak_time}轉{peak}",
    "shortly": "即將",
    "in_about_an_hour": "約一小時後",
    "in_a_couple_hours": "幾小時後",
    "around": "{time}左右",
    "around_noon": "中午前後",
    "around_tomorrow": "明天{time}左右",
    "around_noon_tomorrow": "明天中午前後",
    "around_midnight": "午夜前後",
    "span_hours": "{start}至{end}",
    "span_hours_tomorrow": "明天{start}至{end}",
    "noon": "中午",
    "midnight": "午夜",
    "same_time": "屆時",
    # 「到」之后说「那時」
    "same_time_by": "那時",
    "overnight": "夜間",
    "early_tomorrow_morning": "明天清晨",
    "tomorrow_morning": "明天早上",
    "tomorrow_afternoon": "明天下午",
    "tomorrow_evening": "明天晚上",
    "on_day": "{day}",
    # Past precip
    "past_precip": "過去24小時{ptype}量為{amt}",
    "snow": "降雪",
    "rain": "降雨",
    "mixed_precip": "混合降水",
    # Daily precip types
    "Snow": "雪",
    "Rain": "雨",
    "Mix": "混合",
    # Alert modal hints
    "q_to_close": "q 關閉",
    "o_to_open": "o 在瀏覽器中開啟",
    "scroll": "捲動",
    "space_to_now": "按空白鍵回到現在",
    "loading": "載入中",
    "alert_unnamed": "未知",
    # Historical comparison
    "hist_near_avg": "接近平均",
    "hist_above_avg": "比平均高{diff}",
    "hist_below_avg": "比平均低{diff}",
    "avg": "平均",
    "of_water": "折合水量{amt}",
    "degrees": "{n}度",
    "warmer_by": "比{ref_day}高{diff}",
    "cooler_by": "比{ref_day}低{diff}",
    "starting_chance": "{time}有機會出現{desc}",
    "starting_chance_becoming": "{time}有機會出現{desc}，{peak_time}轉{peak}",
    "starting_sure": "{time}有{desc}",
    "starting_sure_becoming": "{time}有{desc}，{peak_time}轉{peak}",
    "continuing_night": "{desc}將持續整夜",
    "continuing_night_becoming": "{desc}{peak_time}轉{peak}，並將持續整夜",
    "more_later": "{time}還會有{desc}",
    "starting_ending": "{sentence}，{time}停止",
    "snow_about": "約{amt}",
    "snow_about_inch": "約1英寸",
    "snow_under_inch": "不足1英寸",
    "snow_by": "到{time}新增積雪{amount}",
    "snow_first": "新增積雪{amount}",
    "snow_more_ending": "{sentence}，此前還將新增積雪{amount}",
    "snow_more_by": "{sentence}，到{time}新增積雪{amount}",
    "snow_in_all": "{sentence}，新增積雪{amount}",
    "fog_ending": "霧{time}消散",
    "fog_continuing": "霧將持續一整天",
    "fog_continuing_night": "霧將持續整夜",
    "fog_starting": "{time}有霧",
    "fog_starting_ending": "{time}有霧，{end}消散",
    "then_early_morning": "清晨",
    "then_morning": "早上",
    "then_later_morning": "上午",
    "then_afternoon": "下午",
    "then_later_afternoon": "下午晚些時候",
    "then_evening": "晚上",
    "then_later_evening": "夜裡",
    "this_morning": "今天上午",
    "this_afternoon": "今天下午",
    "this_evening": "今天傍晚",
    "tonight": "今晚",
    "sky_clearing": "{time}轉晴",
    "sky_clouding": "{time}轉陰",
    "on_full_day": "{day}",
    "rain_next_chance": "{time}有機會出現{desc}",
    "rain_next_likely": "{time}可能有{desc}",
    "rain_next": "{time}有{desc}",
    "on_two_days": "{first}和{second}",
    "from_day_to_day": "{first}到{last}",
    "rain_run_heaviest": "{sentence}，其中{day}降水最多",
    "tomorrow_and_day": "明天和{second}",
    "from_tomorrow_to_day": "明天到{last}",
    "on_tomorrow": "明天",
    "rain_run_with": "{sentence}，{day}伴有{with}",
    "rain_run_then": "{sentence}，{day}轉{with}",
    "rain_run_heaviest_with": "{sentence}，其中{day}降水最多並伴有{with}",
    "gusts_to": "{time}陣風可達{speed}",
    "with_gusts": "{sentence}，陣風可達{speed}",
    "freeze_tonight": "{time}氣溫降至冰點以下，最低{temp}",
    "freeze_light": "{time}氣溫降至冰點以下",
    "feels_ahead_hot": "{time}體感溫度將高達{temp}",
    "feels_ahead_hot_humid": "濕度高，{time}體感溫度將高達{temp}",
    "feels_ahead_hot_sun": "受陽光影響，{time}體感溫度將高達{temp}",
    "feels_ahead_cold": "{time}體感溫度將低至{temp}",
    "feels_ahead_cold_wind": "受風影響，{time}體感溫度將低至{temp}",
    "will_be_then": "高溫{comparison}",
    "high_up_to": "{time}氣溫將升至{temp}",
    "high_only_up_to": "{time}氣溫最高只有{temp}",
    "highs_warmer": "{day}氣溫上升",
    "highs_cooler": "{day}氣溫下降",
    "highs_much_warmer": "{day}氣溫明顯上升",
    "highs_much_cooler": "{day}氣溫明顯下降",
    "highs_then_cooler": "{change}，{then}再度下降",
    "highs_then_warmer": "{change}，{then}再度回升",
}


CONDITIONS = {
    0: "晴朗", 1: "晴時多雲", 2: "多雲時晴", 3: "陰天",
    45: "霧", 48: "凍霧",
    51: "小毛毛雨", 53: "毛毛雨", 55: "大毛毛雨",
    56: "凍毛毛雨", 57: "凍毛毛雨",
    61: "小雨", 63: "雨", 65: "大雨",
    66: "凍雨", 67: "凍雨",
    71: "小雪", 73: "雪", 75: "大雪", 77: "雪粒",
    80: "小陣雨", 81: "陣雨", 82: "大陣雨",
    85: "陣雪", 86: "大陣雪",
    95: "雷雨", 96: "雷雨", 99: "雷雨",
    "mostly_cloudy": "多雲",
}


PRECIP = {
    51: "毛毛雨", 53: "毛毛雨", 55: "較強的毛毛雨",
    56: "凍毛毛雨", 57: "凍毛毛雨",
    61: "小雨", 63: "雨", 65: "大雨",
    66: "凍雨", 67: "凍雨",
    71: "小雪", 73: "雪", 75: "大雪", 77: "雪粒",
    80: "小陣雨", 81: "陣雨", 82: "大陣雨",
    85: "陣雪", 86: "大陣雪",
    95: "雷雨", 96: "雷雨", 99: "雷雨",
}


LOCATIONS = {
    "locations": "地點",
    "add": "新增地點",
    "clear": "清除最近地點",
    "loading": "正在載入{name}…",
    "failed": "無法載入{name}的天氣。請重試。",
    "save": "將{name}設為預設地點",
    "saved": "已將{name}儲存為所有檢視的預設地點。",
    "save_failed": "無法儲存預設地點。請重試。",
    "place_failed": "無法載入{name}。請重試。",
}


RADAR = {
    "loading": "載入中…",
    "hint": "空白鍵 播放/暫停 · 捲動/←→ 逐格 · +/- 縮放 · 拖曳平移 / wasd · 1 氣溫 · 2 風 · c 主題 · v 衛星 · q 離開",
    "theme": "主題",
    "now": "現在",
    "near": "{name}{dir} {dist} {unit}",
    "compass": "北 東北 東 東南 南 西南 西 西北",
    "forecast": "預報",
    "echo_pct": "回波 {pct}%",
    "cloud_pct": "雲量 {pct}%",
    "water": "水溫",
    "radar_unavailable": "雷達不可用 ({err})",
    "credit_model": "降水模式：{source}（此處無雷達）",
    "no_frames": "無雷達影像",
}


MAPS = {
    "hint": "wasd · v 視圖 · / 搜尋 · ? 說明",
    "hint_route": "r 路線 · n 清除",
    "credit_terrain": "地形：{source}",
    "credit_lights": "燈光：{source}",
    "credit_clouds": "雲層：{source}",
    "credit_lake_depths": "湖泊深度：{source}",
    "credit_directions": "路線 {source}",
    "unavailable": "地形不可用 ({err})",
    "streets_unavailable": "圖磚不可用 ({err})",
    "offline": "無圖磚",
    "mode_terrain": "地形",
    "mode_street": "街道",
    "sun_over": "太陽在{place}上空",
    "search_prompt": "搜尋地點",
    "search_dest_prompt": "搜尋目的地",
    "search_origin_prompt": "搜尋出發地",
    "search_hint": "↑↓ 選擇 · enter 前往 · esc 關閉",
    "search_none": "無結果",
    "search_error": "搜尋不可用",
    "dir_wait": "規劃中…",
    "dir_none": "無路線",
    "dir_unavailable": "路線不可用",
    "profile_car": "開車",
    "profile_bike": "騎車",
    "profile_foot": "步行",
    "dir_from": "起點",
    "dir_to": "終點",
    "dir_mode": "方式",
    "steps_hint": "↑↓ 步驟 · esc 關閉",
    "help_zoom_pointer": "在游標處縮放",
    "help_reset": "回到起點",
    "help_view": "街道 · 地形",
    "help_labels": "標籤與線條",
    "help_sky": "晝夜與雲",
    "sky_daylight": "晝夜",
    "sky_clouds": "雲",
    "help_spin": "旋轉地球儀",
    "help_directions": "路線",
    "help_origin": "設定出發地",
    "help_profile": "交通方式",
    "poi_airport": "機場",
    "poi_peak": "山峰",
    "poi_station": "車站",
    "poi_hospital": "醫院",
    "poi_civic": "公共 · 學校",
    "poi_lodging": "住宿",
    "poi_notable": "博物館 · 景點",
    "poi_worship": "宗教場所",
    "poi_ferry": "渡輪 · 港口",
    "poi_other": "地點",
    "poi_capital": "首都",
    "hov_motorway": "高速公路",
    "hov_ramp": "匝道",
    "hov_trunk": "快速道路",
    "hov_primary": "主要道路",
    "hov_secondary": "次要道路",
    "hov_minor": "街道",
    "hov_service": "服務道路",
    "hov_path": "小徑",
    "hov_rail": "鐵路",
    "hov_transit": "大眾運輸路線",
    "hov_ferry": "渡輪",
    "hov_river": "河流",
    "hov_stream": "溪流",
    "hov_runway": "跑道",
    "hov_taxiway": "滑行道",
    "hov_border": "邊界",
    "hov_coast": "海岸線",
    "hov_water": "水域",
    "hov_park": "公園",
    "hov_building": "建築",
    "hov_urban": "市區",
}


TIDES = {
    "space_to_now": "按空白鍵回到現在",
    "waves": "海浪",
    "swell": "長浪",
    "water": "水溫",
    "tide_model": "Open-Meteo 潮汐模式",
    "model_point": "潮汐模式",
    "station_id": "測站 {id}",
    "loading": "載入中",
    "no_tides": "沒有{name}的潮汐預報。",
    "load_failed": "無法載入{name}的潮汐。請重試。",
    "high": "滿潮",
    "low": "乾潮",
    "no_data": "無潮汐資料",
    "flood_stage": "警戒值",
    "highest_on": "最高潮位 {h} {date}",
    "predicted": "預報",
    "measured": "實測",
    "modeled": "模式",
    # "tilt" is said as standing off the equator; 月亮最近 alone would
    # read "the Moon lately", so the legend names the Earth
    "makeup_headline": "牽動這裡潮汐的因素",
    "makeup_twice": "每日兩次",
    "makeup_once": "每日一次",
    "makeup_moon": "月亮",
    "makeup_sun": "太陽",
    "makeup_distance": "月亮的遠近",
    "makeup_moon_tilt": "月亮偏離赤道",
    "makeup_sun_tilt": "太陽偏離赤道",
    "makeup_key_size": "表中每個高度，是對應因素單獨造成的潮差的一半。",
    "makeup_key_gain": "×是這一高度與同一因素在理想化海洋中造成的高度之比。",
    "makeup_key_sea": "海的形狀和深度，會讓這裡的高度變大或變小。",
    "makeup_key_phases": "新月、滿月",
    "makeup_mark_near": "p",
    "makeup_key_near": "月亮離地球最近",
    "makeup_key_far": "最北、最南",
    "makeup_key_equator": "赤道上空",
}


SUNSHINE = {
    "today": "今天",
    "in_day": "{n}天後",
    "in_days": "{n}天後",
    "day_ago": "{n}天前",
    "days_ago": "{n}天前",
    "sky_night": "夜晚",
    "sky_astronomical": "天文曙暮光",
    "sky_nautical": "航海曙暮光",
    "sky_civil": "民用曙暮光",
    "sky_astronomical_dawn": "天文晨光",
    "sky_nautical_dawn": "航海晨光",
    "sky_civil_dawn": "民用晨光",
    "sky_astronomical_dusk": "天文昏影",
    "sky_nautical_dusk": "航海昏影",
    "sky_civil_dusk": "民用昏影",
    "sky_day": "白天",
    "midnight_sun": "永晝",
    "polar_night": "永夜",
    "solar_noon": "太陽正午",
    "sunrise": "日出",
    "sunset": "日落",
}


CHART_MONTHS = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]


HOURS = {"night": "夜", "in_time": "{dur}後", "koku": "1刻", "fast": "齋戒",
         "midnight": "子夜", "iftar": "開齋",
         "candles": "點燭", "candle_lighting": "點燃安息日蠟燭",
         "koku_half": "{name}半"}


# The Edo hours by their kanji without the kana (明六つ is 明六), and
# the full name with the Chinese double hour of the same animal (卯時)
EDO_HOURS = {
    "ake_mutsu": "明六",
    "ake_mutsu_full": "明六，卯時",
    "asa_itsutsu": "朝五",
    "asa_itsutsu_full": "朝五，辰時",
    "asa_yotsu": "朝四",
    "asa_yotsu_full": "朝四，巳時",
    "hiru_kokonotsu": "晝九",
    "hiru_kokonotsu_full": "晝九，午時",
    "hiru_yatsu": "晝八",
    "hiru_yatsu_full": "晝八，未時",
    "yuu_nanatsu": "夕七",
    "yuu_nanatsu_full": "夕七，申時",
    "kure_mutsu": "暮六",
    "kure_mutsu_full": "暮六，酉時",
    "yoru_itsutsu": "夜五",
    "yoru_itsutsu_full": "夜五，戌時",
    "yoru_yotsu": "夜四",
    "yoru_yotsu_full": "夜四，亥時",
    "yoru_kokonotsu": "夜九",
    "yoru_kokonotsu_full": "夜九，子時",
    "yoru_yatsu": "夜八",
    "yoru_yatsu_full": "夜八，丑時",
    "akatsuki_nanatsu": "曉七",
    "akatsuki_nanatsu_full": "曉七，寅時",
}


# The five prayers as Chinese Muslims name them (zh.wikipedia 禮拜
# (伊斯蘭教)), and 封齋 for the start of the fast
PRAYERS = {
    "imsak": "封齋",
    "fajr": "晨禮",
    "dhuhr": "晌禮",
    "asr": "晡禮",
    "maghrib": "昏禮",
    "isha": "宵禮",
}


MOON = {
    "illuminated": "亮面 {pct}%",
    "age": "月齡 {age} / {total}",
    "lunar_age": "月齡 {age}",
    "up_now": "現在已升起",
    "above_horizon": "高度 {alt}°",
    "below_horizon": "在地平線下",
    "moonrise": "月出",
    "moonset": "月落",
    "in_days": "{days}天後",
    "begins_at_sunset": "日落開始",
    "in_time": "{dur}後",
    "year_day": "今年第 {n} 天 / {total} 天",
    "week_of_summer": "夏季第{n}週",
    "week_of_winter": "冬季第{n}週",
    "light_of_moon": "月盈期",
    "dark_of_moon": "月虧期",
    "good_for": "宜{things}",
    "hold_off": "忌{things}",
    "light_good": "播種地上作物、嫁接、移栽",
    "light_hold": "根菜",
    "dark_good": "根菜、修剪、除草",
    "dark_hold": "播種地上作物",
    "solunar_major": "日月主時段",
    "solunar_minor": "次時段",
    "spring_equinox": "春分",
    "summer_solstice": "夏至",
    "autumn_equinox": "秋分",
    "winter_solstice": "冬至",
    # The Thai months by number, as zh.wikipedia's 泰國陰曆 writes them
    # (8/8月), named 泰曆 as the Chinese date is named 農曆; the day counts
    # the nights of the waxing or waning moon (第15個虧月夜)
    "thai_month": "泰曆{month}月",
    "thai_waxing": "{month} · 盈月第{day}夜",
    "thai_waning": "{month} · 虧月第{day}夜",
    "animal_year": "{animal}年",
    # วันพระ is the uposatha, 布薩日 in zh.wikipedia's 泰國陰曆
    "wan_phra": "布薩日",
    "wan_phra_today": "今天是布薩日",
    # Chinese writes the year first and counts it with 年, so the era is
    # 年: "1447年賴買丹月23日", and the grid's title "1447年賴買丹月"
    "hijri_date": "{year}{era}{month}{day}日",
    "hijri_era": "年",
    "hijri_title": "{year}{era}{month}",
    "hijri_title_span": "{year}{era}{first} – {last}",
    "year_turn": "{year}年諾魯孜節",
    "hebrew_date": "{year}年{month}{day}日",
    "hebrew_title": "{year}年{month}",
    "hebrew_title_span": "{year}年{first} – {last}",
    # The month's 朔, as 正月朔 is written: "尼散月朔" holds 月朔, the
    # new-moon feast of the Chinese Bible, without "尼散月月朔"'s second 月
    "rosh_chodesh": "{month}朔",
}


MOON_CALENDARS = {
    "chinese": "中國",
    "japanese": "日本",
    "korean": "韓國",
    "vietnamese": "越南",
    "thai": "泰國",
    "hawaiian": "夏威夷",
    "samoan": "薩摩亞",
    "chamorro": "查莫羅",
    "refaluwasch": "加羅林",
    "islamic": "伊斯蘭",
    "hebrew": "希伯來",
    "icelandic": "冰島",
    "almanac": "Old Farmer's Almanac",
    "none": "無",
}


SOLAR_TERMS = {
    "spring_equinox": "春分",
    "clear_and_bright": "清明",
    "grain_rain": "穀雨",
    "start_of_summer": "立夏",
    "grain_buds": "小滿",
    "grain_in_ear": "芒種",
    "summer_solstice": "夏至",
    "minor_heat": "小暑",
    "major_heat": "大暑",
    "start_of_autumn": "立秋",
    "end_of_heat": "處暑",
    "white_dew": "白露",
    "autumn_equinox": "秋分",
    "cold_dew": "寒露",
    "frosts_descent": "霜降",
    "start_of_winter": "立冬",
    "minor_snow": "小雪",
    "major_snow": "大雪",
    "winter_solstice": "冬至",
    "minor_cold": "小寒",
    "major_cold": "大寒",
    "start_of_spring": "立春",
    "rain_water": "雨水",
    "awakening_of_insects": "驚蟄",
}


LUNAR_FESTIVALS = {
    "chinese_new_year": "春節",
    "lantern_festival": "元宵節",
    "dragon_boat": "端午節",
    "qixi": "七夕",
    "mid_autumn": "中秋節",
    "double_ninth": "重陽節",
    # Japan: zh.wikipedia's 八月十五夜 (日本), "又叫十五夜", and its
    # 九月十三夜
    "tsukimi": "十五夜",
    "jusanya": "十三夜",
    # Korea: the new year as the Chinese one is called; 大滿月 and 秋夕 are
    # zh.wikipedia's titles, 端午 the festival's hanja
    "seollal": "春節",
    "daeboreum": "大滿月",
    "dano": "端午",
    "chuseok": "秋夕",
    # Vietnam: the festivals' Hán-Việt names (Tết Nguyên Tiêu 元宵節,
    # Tết Táo Quân 灶君節); 雄王節 is zh.wikipedia's
    "tet": "春節",
    "tet_nguyen_tieu": "元宵節",
    "hung_kings": "雄王節",
    "tet_doan_ngo": "端午節",
    "vu_lan": "盂蘭盆節",
    "tet_trung_thu": "中秋節",
    "kitchen_gods": "灶君節",
}


# zh.wikipedia's titles (衛塞節, 轉法輪日); 萬佛節 and 守夏節 as its 泰國陰曆
# has them, and 解夏節 for the retreat's end, which it writes 出夏節
THAI_FESTIVALS = {
    "makha": "萬佛節",
    "visakha": "衛塞節",
    "asalha": "轉法輪日",
    "khao_phansa": "守夏節",
    "ok_phansa": "解夏節",
    "loy_krathong": "水燈節",
    "songkran": "宋干節",
}


PACIFIC_COUNSEL = {
    "source": "來源：{site}",
}


ZODIAC = {
    "rat": "鼠",
    "ox": "牛",
    "tiger": "虎",
    "rabbit": "兔",
    "dragon": "龍",
    "snake": "蛇",
    "horse": "馬",
    "goat": "羊",
    "monkey": "猴",
    "rooster": "雞",
    "dog": "狗",
    "pig": "豬",
}


# The months as zh.wikipedia's 伊斯蘭曆 tabulates them
HIJRI_MONTHS = {
    "muharram": "穆哈蘭姆月",
    "safar": "色法爾月",
    "rabi_al_awwal": "賴比兒·敖外魯月",
    "rabi_al_thani": "賴比兒·阿赫爾月",
    "jumada_al_ula": "主馬達·敖外魯月",
    "jumada_al_thani": "主馬達·阿赫爾月",
    "rajab": "賴哲卜月",
    "shaban": "舍爾邦月",
    "ramadan": "賴買丹月",
    "shawwal": "閃瓦魯月",
    "dhu_al_qadah": "都爾喀爾德月",
    "dhu_al_hijjah": "都爾黑哲月",
}


# zh.wikipedia's titles, but for 宰牲節, which it redirects to 古爾邦節
# and which Taiwan's press writes
HIJRI_OBSERVANCES = {
    "new_year": "回曆新年",
    "ashura": "阿舒拉節",
    "mawlid": "聖紀節",
    "ramadan": "齋戒月開始",
    "qadr": "貴夜",
    "eid_fitr": "開齋節",
    "arafah": "阿拉法日",
    "eid_adha": "宰牲節",
}


# zh.wikipedia's titles (諾魯孜節 its name for the Persian new year in
# 納吾肉孜節); Tirgan and Sadeh have no Chinese name there and stay as
# they are
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "諾魯孜節",
    "sizdah_bedar": "自然日",
    "tirgan": "Tirgan",
    "mehregan": "邁赫爾甘",
    "yalda": "雅爾達之夜",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "跳火節",
}


SKY = {
    "sun": "太陽", "moon": "月亮",
    "mercury": "水星", "venus": "金星", "mars": "火星",
    "jupiter": "木星", "saturn": "土星", "uranus": "天王星",
    "neptune": "海王星",
    "facing": "面向{dir}",
    "field_of_view": "視野{deg}°",
    "overhead": "天頂",
    "planets_none": "無可見行星",
    "star": "恆星",
    "magnitude": "{mag}等",
    "search_prompt": "名稱或星表編號",
    "search_none": "沒有這個名字",
    "rises_at": "{name}於{time}從{dir}升起",
    "never_rises": "{name}在此地永不升起",
    "search_jump": "再按 Enter 前往該時刻",
    "tradition": "傳統",
}


SKY_CULTURES = {
    "anutan": "阿努塔",
    "belarusian": "白俄羅斯",
    "blackfoot": "黑腳族",
    "boorong": "布榮",
    "bugis": "布吉斯",
    "chinese": "中國傳統",
    "chinese-modern": "中國現代",
    "hawaiian": "夏威夷",
    "indian": "印度吠陀",
    "japanese": "日本二十八宿",
    "mandar": "曼達爾",
    "maori": "毛利",
    "mongolian": "蒙古",
    "norse": "北歐",
    "romanian": "羅馬尼亞",
    "ruelle": "呂埃勒",
    "sami": "薩米",
    "siberian": "西伯利亞",
    "tongan": "東加",
    "tukano": "圖卡諾",
    "snt": "西方 (Sky & Telescope)",
    "rey": "西方 (H.A.Rey)",
}


# The months as zh.wikipedia's 希伯來曆 tabulates them
HEBREW_MONTHS = {
    "nisan": "尼散月",
    "iyar": "以珥月",
    "sivan": "西彎月",
    "tammuz": "搭模斯月",
    "av": "埃波月",
    "elul": "以祿月",
    "tishrei": "提斯利月",
    "cheshvan": "瑪西班月",
    "kislev": "基斯流月",
    "tevet": "提別月",
    "shevat": "細罷特月",
    "adar": "亞達月",
    "adar_2": "第二亞達月",
    "adar_1": "第一亞達月",
}


# zh.wikipedia's titles
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "猶太新年",
    "yom_kippur": "贖罪日",
    "sukkot": "住棚節",
    "shemini_atzeret": "聖會節",
    "simchat_torah": "喜賀妥拉節",
    "shemini_atzeret_simchat_torah": "聖會節 / 喜賀妥拉節",
    "hanukkah": "光明節",
    "tu_bishvat": "猶太植樹節",
    "purim": "普珥節",
    "pesach": "逾越節",
    "shavuot": "七七節",
    "tisha_bav": "聖殿被毀日",
}


CLI = {
    "or_two": "{first} 或 {last}",
    "or_more": "{rest} 或 {last}",

    "usage_description": "linecast {version} — 終端機裡的天氣、日照、月亮、星空、潮汐、雷達和地圖",
    "section_commands": "指令",
    "section_settings": "設定（單獨執行即顯示，給出值即儲存）",
    "section_housekeeping": "維護",
    "usage_epilog": ("單次執行時，可用參數代替設定：--lang fr、--imperial、--24h、"
                     "--location \"台北\" 或 41.88,-87.63。任何指令加上 --help 即可查看其選項。"),
    "moon_tonight": "{icon} {name}，亮面 {percent}",
    "blurb_weather": "目前天氣、當天氣溫曲線、預報和警報",
    "blurb_sunshine": "太陽劃過天空的軌跡，從黎明到黃昏，或全年",
    "blurb_moon": "今晚月亮的樣子、月出月落，以及月曆",
    "blurb_sky": "你頭頂的恆星、行星和銀河，如肉眼所見",
    "blurb_tides": "最近潮位站的潮汐圖，沒有潮位站時用全球模式",
    "blurb_radar": "地圖上的天氣雷達，過去一小時和未來一小時",
    "blurb_maps": "街道地圖、地形陰影和路線",
    "blurb_link": "在 linecast 旁建立 weather、moon 等短指令",
    "blurb_doctor": "檔案在哪裡、終端機支援什麼、哪些資料來源有回應",
    "blurb_completion": "bash、zsh、fish 或 nushell 的自動補全指令碼",
    "blurb_location": "固定地點，代替依 IP 位址推測的地點",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}：風速單位，不受其他單位影響",
    "blurb_clock": "12 小時制或 24 小時制",
    "blurb_week": "{choices}：月亮月檢視中每週的起始日",
    "blurb_dewpoint": "{choices}：在逐小時氣溫曲線後面以暗線畫出露點",
    "blurb_dates": "{choices}，日期所用的曆法（波斯語預設 solar-hijri）",
    "blurb_digits": "latin (0-9) 或 native，數字的寫法（波斯語預設 native，即 ۰-۹）",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}：月亮所依循的傳統曆法",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong 及另外十七種，或 none："
                      "星空畫哪種文化的星座"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili 或 none："
                    "sunshine 依哪種計時法解讀一天"),

    "argparse_usage": "用法：",
    "argparse_options": "選項",
    "argparse_positionals": "位置引數",
    "argparse_heading": "{heading}：",
    "argparse_error": "{prog}: 錯誤：{message}",

    "help_flag": "顯示此說明訊息並結束",
    "version_flag": "顯示程式的版本號碼並結束",
    "debug_flag": "在 stderr 顯示診斷資訊",

    "view_epilog": "在即時檢視中，按 ? 查看操作鍵；按 Esc 關閉說明。",
    "group_units_clock_language": "單位、時鐘和語言",
    "group_units_language": "單位和語言",
    "group_clock_language": "時鐘和語言",
    "group_language": "語言",
    "group_icons_colors": "圖示和顏色",
    "group_output": "輸出",
    "group_other": "其他",

    "location_help": "地點，格式為 'lat,lng' 或地名",
    "celsius_help": "攝氏溫度，不受其他單位影響",
    "fahrenheit_help": "華氏溫度，不受其他單位影響",
    "kn_knots": "kn（節）",
    "wind_units_help": ("{choices}\n風速使用此單位，不受其他單位影響。預設：英制單位時為 mph；"
                        "公制單位時，在天氣預報使用 m/s 的語言中為 m/s，否則為 km/h；"
                        "可用 'linecast wind' 儲存設定"),
    "clock_24_help": "24 小時制",
    "clock_12_help": "12 小時制",
    "lang_help": ("{codes}；或地區變體：{variants}\nlinecast 使用的語言。預設依終端機；"
                  "'linecast language' 可儲存設定"),
    "icons_help": ("Nerd Font 字形、標準表情符號或純 Unicode。預設：終端機能顯示的那種；"
                   "'linecast icons' 可儲存設定"),
    "classic_colors_help": "使用固定調色盤，而不是與終端機配色相符的調色盤",
    "print_help": "只輸出一次，不進入即時檢視",
    "width_help": "繪製寬度，以欄數或終端機寬度的百分比表示，如 80 或 50%（同時啟用 --print）",
    "height_help": "繪製高度，以列數或終端機高度的百分比表示，如 24 或 50%（同時啟用 --print）",
    "oneline_help": "單行輸出，用於狀態列或命令提示字元",
    "prose_help": "輸出文字預報；與 --oneline 一起使用時接在其後",
    "json_help": "機器可讀的 JSON 輸出（同時啟用 --print）",
    "search_help": "搜尋地點後結束",

    "zoom_invalid": "應為大於 0 的度數，實際為 {value}",
    "dimension_invalid": "應為大於 0 的格數或百分比（0 < % <= 100）",
    "wind_units_invalid": "應為 {choices}，實際為 {value}",
    "flags_together": "{first} 不能與 {second} 同時使用",
    "size_flags_together": "--width 和 --height 用於設定檢視尺寸，不能與 {flags} 同時使用",
    "view_flag_refused_today": "{flag} 沒有 {mode} 輸出（{flag} 是一個檢視；{mode} 描述的是今天）",
    "view_flag_refused_now": "{flag} 沒有 {mode} 輸出（{flag} 是一個檢視；{mode} 描述的是此刻）",

    "weather_metric_help": "公制單位：攝氏、km/h（在使用 m/s 的語言中為 m/s）、mm",
    "weather_imperial_help": "英制單位：華氏、mph、英寸",
    "weather_temp_range_help": ("氣溫圖的刻度：本地的典型年份（climate）、僅本次預報（forecast），"
                                "或 -40 至 50°C（world）。預設：auto，視窗夠高時即為 climate"),
    "weather_no_shading_help": "逐小時圖後面不畫晝夜陰影",
    "weather_dewpoint_help": "在逐小時氣溫曲線後面以暗線畫出露點",
    "weather_year_help": ("以年檢視開啟：最高氣溫、最低氣溫和降水，與過去十年比較"
                          "（v 在預報 / 月 / 年之間切換）"),
    "weather_month_help": "以本月的逐小時氣溫開啟（方向鍵切換月份；m 在氣溫 / 偏差之間切換）",
    "weather_month_departure_help": "以本月相對十年逐小時平均值的偏差開啟",

    "tides_metric_help": "潮高以公尺為單位",
    "tides_imperial_help": "潮高以英尺為單位",
    "tides_location_help": "尋找離 'lat,lng' 或某個地名最近的潮位站，而不是離你所在位置最近的",
    "tides_station_help": "潮位站 ID 或名稱（任何資料來源）",
    "tides_search_help": "搜尋潮位站後結束；不提供查詢字詞時等同於 --nearby",
    "tides_nearby_help": "列出最近的潮位站後結束",
    "tides_month_help": "以月檢視開啟：每天的潮汐佔一列（v 在各檢視之間切換）",
    "tides_year_help": ("以年檢視開啟：每天的預報潮差和實測極值（如有）；"
                        "需要提供全年預報的資料來源"),
    "tides_makeup_help": ("以構成檢視開啟：一個月、一年和月亮長週期中牽動潮汐的因素；"
                          "需要提供全年預報的資料來源"),

    "sunshine_no_text_help": "隱藏輔助文字，保留地點和時鐘（t 切換）",
    "sunshine_year_help": "以年檢視開啟：一年中每天一欄，顯示白晝和夜空（v 在兩個檢視之間切換）",
    "sunshine_dst_help": ("在年檢視中把時鐘調整畫成階梯，每天依各自的 UTC 偏移"
                          "（預設：全年依今天的偏移）"),
    "sunshine_hours_help": ("{choices}\n依某種傳統的計時法解讀一天。依特定慣例或學派計算的禮拜時間"
                            "（如 islamic-mwl）列在 'linecast hours --help' 中。"
                            "預設用你的語言的計時法（如有）；'linecast hours' 可儲存設定"),

    "moon_no_text_help": "隱藏月面檢視的文字（t 切換；月曆不受影響）",
    "moon_month_help": "以月檢視開啟：本月月相的月曆（v 在兩個檢視之間切換）",
    "moon_calendar_help": ("{choices}\n加入一種傳統曆法及其節日，或 Old Farmer's Almanac。"
                           "預設：你的語言自有的曆法（如有）；可用 'linecast calendar' 儲存設定"),
    "moon_week_start_help": ("月檢視中每週的第一天。預設：你所在國家的日曆通常用的那天；"
                             "可用 'linecast week' 儲存設定"),

    "sky_facing_help": ("朝哪個方向看：羅盤方位（N、NE、E 等）或以度為單位的方位角"
                        "（預設：月亮在天上時朝向月亮，否則朝向一顆亮行星，再否則朝南）"),
    "sky_at_help": "依名稱或星表編號開啟某個天體（織女一、木星、獵戶座、M31），並縮放到合適大小",
    "sky_fov_help": "螢幕橫向顯示的天空度數，6 到 236（預設 110；即時檢視中用 + 和 - 縮放）",
    "sky_culture_help": ("{choices}\n用另一種文化的星座和星名代替 IAU 的；c 可即時切換。"
                         "預設：你的語言自有的星空（如有）；可用 'linecast culture' 儲存設定"),

    "radar_metric_help": "公制單位：攝氏、km/h（在使用 m/s 的語言中為 m/s）、公里",
    "radar_imperial_help": "英制單位：華氏、mph、英里",
    "radar_zoom_help": "由上到下顯示的緯度範圍，以度為單位（預設 6）",
    "radar_theme_help": ("{choices}\n畫雨雪所用的色階；t 可即時選擇。"
                         "預設：terminal，即由終端機自身調色盤產生的色階"),
    "radar_layer_help": ("{choices}\n地圖顯示的內容：雷達偵測到的雨雪，或逐小時的衛星雲圖拼接圖；"
                         "S 可即時切換。預設：radar"),
    "radar_layers_help": ("{choices}\n疊加的內容：以色調表示氣溫，以箭頭表示風；1 和 2 可即時開關。"
                          "預設：都不疊加"),
    "radar_source_help": ("librewxr, rainviewer 或 iem（NEXRAD，僅限美國）：雷達圖只用這一個資料來源，"
                          "而不是為該地點選定的資料來源，以便比較各資料來源的顯示"),

    "maps_metric_help": "公制單位：公里和公尺",
    "maps_imperial_help": "英制單位：英里和英尺",
    "maps_no_text_help": "隱藏頁首和頁尾（t 切換；f 控制標籤）",
    "maps_zoom_help": "由上到下顯示的緯度範圍，以度為單位（街道檢視預設 0.05，地形檢視預設 4）",
    "maps_view_help": ("street 為街道地圖，terrain 為地形陰影，now 為帶晝夜和雲層、"
                       "緩慢旋轉的地形地球儀，隱藏文字和標籤（t、f、空白鍵 切換）。預設：street"),
    "maps_to_help": "從起點到某個地點或 'lat,lng' 的路線",
    "maps_from_help": "從某個地點或 'lat,lng' 出發的路線（預設：你的位置）",
    "maps_profile_help": "{choices}：路線的交通方式（預設 car）",

    "completion_description": "輸出該 shell 的自動補全指令碼，涵蓋所有指令、參數和短指令",
    "completion_epilog": ("Bash 和 zsh：source <(linecast completion bash)。Fish：linecast "
                          "completion fish | source。Nushell：把指令碼儲存在 "
                          "~/.config/nushell/completions 下，並在 config.nu 中 `use` 它；"
                          "它涵蓋屆時 `linecast link` 已建立的短指令。"),
    "completion_shell_help": "bash, zsh, fish 或 nu (nushell)",
    "completion_unknown_shell": "linecast completion: 未知的 shell '{shell}'",
    "completion_shells": "應為以下之一：{shells}",

    "link_description": "建立（或移除）指向 linecast 的短指令連結",
    "link_dir_help": "連結放在哪裡（預設：與 linecast 放在一起）",
    "link_remove_help": "移除此指令建立的連結",
    "link_in": "在 {directory} 中：",
    "link_linked": "{name}: 已連結到 linecast",
    "link_copied": "{name}: 已複製自 linecast",
    "link_kept": "已連結：{names}",
    "link_refused": ("{name}: 此處已安裝了別的程式，未更動"
                     "（可改用 alias {name}='linecast {name}'）"),
    "link_not_on_path": "{directory} 不在你的 PATH 中。",
    "link_removed": "已移除：{names}",
    "link_none_removed": "沒有可移除的連結",
    "link_not_ours": "{name}: 不是指向 linecast 的連結，未更動",
    "link_no_binary": ("linecast link 需要已安裝的 linecast 執行檔；請以 `linecast link` "
                       "執行，而不是透過 python -m 執行。"),
    "link_not_a_directory": "{directory} 不是目錄。",
    "link_cannot_write": ("無法寫入 {directory}：{reason}。--dir 可把連結放到你自己的、"
                          "位於 PATH 中的目錄裡，例如 ~/.local/bin。"),

    "unknown_command": "linecast: 未知的指令 '{command}'",
    "did_you_mean": "你是不是要用 '{command}'？",
    "run_help": "執行 'linecast --help' 查看用法。",
    "place_not_found": "沒有與 \"{query}\" 相符的地點。",
    "place_off_planet": "\"{query}\" 不在地球上：緯度範圍為 -90 到 90，經度範圍為 -180 到 180。",
    "search_failed": "搜尋失敗：{error}",
    "location_unknown": "無法確定位置。",
    "weather_unavailable": "無法取得天氣資料。",
    "search_usage_flag": "用法：{prog} --location LAT,LNG",
    "search_usage_or": "  或：linecast location set LAT,LNG",
    "search_usage": "用法：linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: 無效的交通方式 '{profile}'，請選擇 {choices}",
    "maps_geocoder_unreachable": "maps: 無法連線到地理編碼服務來查詢 {flag}",
    "radar_unknown_theme": "未知的雷達主題 \"{theme}\"。可用主題：{themes}。",
    "radar_unknown_layers": "\"{layers}\" 中有未知的雷達圖層。可用圖層：temp, wind。",
    "radar_unknown_layer": "未知的雷達圖層。可用圖層：radar, satellite。",
    "radar_unknown_source": "未知的雷達資料來源。可用資料來源：librewxr, rainviewer, iem。",
    "sky_not_a_direction": "不是方向：{text}",
    "sky_not_found": "天空中沒有名為 {name} 的天體",
    "sky_not_found_near": "天空中沒有名為 {name} 的天體；你是不是要找「{near}」？",
    "tides_no_station_matching": ("沒有與 \"{query}\" 相符的潮位站。試試用 "
                                  "`linecast tides --nearby` 列出最近的潮位站。"),
    "tides_location_unknown": "無法確定位置，因此無法查詢潮位站。",
    "tides_no_station": "100 浬內沒有潮位站，全球潮汐模式也未涵蓋此處（是否在內陸？）。",
    "tides_no_station_try": ("試試用 `linecast tides --nearby` 列出最近的潮位站，"
                             "或用 `linecast tides --station <id or name>`。"),
    "tides_tidecheck_hint": ("如需涵蓋更多潮位站，請設定 LINECAST_TIDECHECK_KEY"
                             "（可在 tidecheck.com 免費取得）。"),
    "tides_view_unavailable": "{flag} 不適用於 {station}：此資料來源沒有全年預報；試試 --month",
    "tides_nearest": "最近的潮位站：",
    "tides_more_stations": "……另有 {n} 個",
    "tides_station_hint": "用 `linecast tides --station <id or name>` 查看其中一個。",
    "tidecheck_used": "TideCheck：今天（UTC）已用 {used} 次免費請求，共 {limit} 次",
    "tidecheck_spent": "TideCheck：今天（UTC）{limit} 次免費請求已全部用完；重設前只能使用快取結果",
    "tidecheck_sent": "TideCheck：今天（UTC）已傳送 {used} 次請求",

    "doctor_description": "顯示 linecast 把檔案放在哪裡、它對終端機的了解，以及哪些資料來源有回應",
    "doctor_offline_help": "略過對資料來源的偵測",
    "doctor_json_help": "以一個 JSON 物件輸出同樣的報告，供錯誤回報使用",

    "setting_fixed": "已固定",
    "setting_overridden": "儲存的設定（{saved}）被 {source} 覆寫。",
    "setting_run_to_fix": "執行 {commands} 即可固定設定。",
    "setting_run_to_fix_one": "執行 {commands} 即可固定其中一種。",
    "setting_run_auto_default": "執行 '{command}' 恢復預設。",
    "setting_run_auto_again": "執行 '{command}' 重新跟隨語言。",
    "setting_run_auto_instead": "執行 '{command}' 改為跟隨語言。",
    "setting_help_show": "顯示目前的 {name} 設定（預設）",
    "setting_help_auto_language": "清除儲存的設定，跟隨語言",
    "config_unsaved": "無法把設定儲存到 {path}：{reason}",
    "config_unreadable": "無法讀取該檔案（{error}）；請修正或刪除後再試一次",
    "config_not_object": "該檔案不是一個 JSON 物件；請修正或刪除後再試一次",

    "location_description": "顯示或設定一個固定地點，代替 IP 地理定位",
    "location_help_set": "儲存一個固定地點",
    "location_help_place": "地名或 'lat,lng'",
    "location_help_auto": "清除固定地點，改用 IP 地理定位",
    "location_help_search": "列出與查詢字詞相符的地點",
    "location_help_query": "地名的一部分",
    "location_auto_tag": "auto（IP 地理定位）",
    "location_run_auto": "執行 'linecast location auto' 恢復 IP 地理定位。",
    "location_set": "地點已設為 {label}（{latlng}）",
    "location_auto": "地點已設為 auto（IP 地理定位）",

    "language_description": "顯示或設定 linecast 使用的語言",
    "language_help_action": "顯示目前的語言（預設）、儲存一個語言代碼，或用 auto 跟隨終端機的語言",
    "language_epilog": ("語言：{codes}；地區變體：{variants}。其他兩字母的代碼留給以該語言發布內容的"
                        "資料來源（例如印度的警報），其餘部分仍用英語。地區設定的名稱也可以用："
                        "zh-TW 即 zh-Hant，pt_BR 即 pt。"),
    "language_invalid": "'{value}' 不是語言代碼；請從以下代碼中選擇：{codes}",
    "language_unspoken": "linecast 不支援該語言，因此除資料來源提供的內容外均為英語",
    "language_default": "預設",
    "language_pick": "執行 'linecast language <code>' 從以下語言中選擇一種：",
    "language_variants": "或地區變體：",
    "language_run_auto": "執行 'linecast language auto' 跟隨終端機的語言。",
    "language_set": "語言已設為 {code}（{name}）",
    "language_auto_locale": "語言已設為 auto（{code} {name}，來自 {source}）",
    "language_auto_english": "語言已設為 auto（英語）",

    "units_description": "顯示或設定偏好的度量單位",
    "units_help_metric": "所有地方都用攝氏、km/h（部分語言為 m/s）、mm 和公尺",
    "units_help_imperial": "所有地方都用華氏、mph、英寸和英尺",
    "units_help_auto": "清除儲存的單位，使用你所在國家的單位",
    "units_auto_unknown": "auto: 國家不明，因此用 metric",
    "units_set_metric": "單位已設為 metric（攝氏、km/h 或 m/s、mm、公尺）",
    "units_set_imperial": "單位已設為 imperial（華氏、mph、英寸、英尺）",
    "units_auto": "單位已設為 auto（公制；在美國為英制）",

    "wind_description": "顯示或設定天氣和雷達中的風速單位",
    "wind_help_kmh": "公里每小時，不受其他單位影響",
    "wind_help_ms": "公尺每秒，不受其他單位影響",
    "wind_help_mph": "英里每小時，不受其他單位影響",
    "wind_help_kn": "節，不受其他單位影響",
    "wind_help_auto": "清除儲存的風速單位，跟隨單位和語言",
    "wind_auto_tag": "auto: {units} 單位，{code}",
    "wind_set": "風速單位已設為 {unit}",
    "wind_auto": "風速單位已設為 auto（跟隨單位和語言）",

    "clock_description": "顯示或設定偏好的時鐘格式（12 小時制或 24 小時制）",
    "clock_help_12": "所有地方都用 12 小時制",
    "clock_help_24": "所有地方都用 24 小時制",
    "clock_help_auto": "清除儲存的時鐘格式，使用你所在國家的格式",
    "clock_value": "{n} 小時制",
    "clock_auto_unknown": "auto: 國家不明，因此用 24 小時制",
    "clock_set": "時鐘已設為 {n} 小時制",
    "clock_auto": "時鐘已設為 auto（跟隨國家）",

    "week_description": "顯示或設定月亮月檢視中每週的起始日",
    "week_help_monday": "所有地方都以星期一為一週的開始",
    "week_help_sunday": "所有地方都以星期日為一週的開始",
    "week_help_saturday": "所有地方都以星期六為一週的開始",
    "week_help_auto": "清除儲存的起始日，使用你所在國家的習慣",
    "week_auto_unknown": "auto: 國家不明，因此用 monday",
    "week_set": "每週起始日已設為 {week}",
    "week_auto": "每週起始日已設為 auto（跟隨國家）",

    "dewpoint_description": "顯示或設定逐小時圖上是否畫露點線",
    "dewpoint_help_off": "逐小時圖上不畫露點線",
    "dewpoint_help_on": "在逐小時氣溫曲線後面以暗線畫出露點",
    "dewpoint_help_auto": "清除儲存的設定（預設為 off）",
    "dewpoint_set": "露點線已設為 {value}",
    "dewpoint_auto": "露點線已設為 auto（預設為 off）",

    "dates_description": "顯示或設定日期所用的曆法",
    "dates_help_gregorian": "所有語言都用公曆日期",
    "dates_help_solar_hijri": "所有語言都用伊朗曆（伊朗的民用曆法）日期",
    "dates_auto_tag": "auto: 使用 --lang fa 時為 solar-hijri，否則為 gregorian",
    "dates_set": "所有語言的日期已設為 {choice} 曆法",
    "dates_auto": "日期已設為 auto（使用 --lang fa 時為 solar-hijri，否則為 gregorian）",

    "digits_description": "顯示或設定數字的寫法",
    "digits_help_latin": "所有語言都用 0-9",
    "digits_help_native": "語言自有的數字（波斯語為 ۰-۹）；沒有自有數字的語言不受影響",
    "digits_auto_tag": "auto: 語言有自有數字時用自有數字，否則用 0-9",
    "digits_set_latin": "所有語言的數字已設為 0-9",
    "digits_set_native": "數字已設為各語言自有的數字（如有）",
    "digits_auto": "數字已設為 auto（語言有自有數字時用自有數字，否則用 0-9）",

    "icons_description": "顯示或設定偏好的圖示集",
    "icons_help_nerd": "所有地方都用 Nerd Font 字形（你的字型須為 Nerd Font）",
    "icons_help_emoji": "所有地方都用標準表情符號",
    "icons_help_plain": "所有地方都用純 Unicode",
    "icons_help_auto": "清除儲存的圖示集，依終端機偵測",
    "icons_detected": "依終端機偵測；透過管線輸出時一律為 plain。",
    "icons_set_nerd": "圖示已設為 nerd（Nerd Font 字形）",
    "icons_set_emoji": "圖示已設為 emoji（標準表情符號）",
    "icons_set_plain": "圖示已設為 plain（純 Unicode）",
    "icons_auto": "圖示已設為 auto（依終端機偵測）",

    "calendar_description": "顯示或設定月亮所依循的傳統曆法",
    "calendar_help_chinese": "農曆 — 以 UTC+8 的朔日定月",
    "calendar_help_japanese": "旧暦 — 規則相同，以 UTC+9 計算",
    "calendar_help_korean": "음력 — 規則相同，以 UTC+9 計算",
    "calendar_help_vietnamese": "âm lịch — 規則相同，以 UTC+7 計算",
    "calendar_help_thai": "จันทรคติไทย — 依 Suriyayart 演算法推算，含 วันพระ 和節日",
    "calendar_help_hawaiian": "Kaulana Mahina — 從夏威夷上空首次可見眉月時起數夜",
    "calendar_help_samoan": "美屬薩摩亞 — 從帕果帕果上空首次可見眉月時起數夜",
    # Hagåtña as Taiwan writes it (zh.wikipedia's zh-tw title, 亞加納);
    # the mainland and Hong Kong write 阿加尼亞
    "calendar_help_chamorro": "關島 — 從亞加納上空首次可見眉月時起數夜",
    "calendar_help_refaluwasch": "北馬里亞納群島 — 同樣的夜，查莫羅語和加羅林語名稱並列",
    "calendar_help_islamic": ("烏姆古拉曆 — 依沙烏地阿拉伯官方規則推算的伊斯蘭曆日期，"
                              "含齋戒月、開齋節、宰牲節及其他節日"),
    "calendar_help_hebrew": "希伯來曆 — 依固定曆法推算日期，含猶太新年、逾越節及其他節日",
    "calendar_help_icelandic": ("Misseristal — 古冰島曆的夏季和冬季各週、從 Harpa 到 "
                                "Einmánuður 的月份，以及有名稱的日子和月亮"),
    "calendar_help_almanac": "Old Farmer's Almanac — 依月亮安排園藝，以及日月時段",
    "calendar_help_none": "不顯示曆法資訊，不論使用何種語言",
    "calendar_help_auto": "清除儲存的曆法，跟隨語言",
    "calendar_natural": ("--lang zh 時為 chinese，ja 時為 japanese，ko 時為 korean，"
                         "vi 時為 vietnamese，th 時為 thai，fa、ar 或 ur 時為 islamic，"
                         "he 時為 hebrew，is 時為 icelandic；其他為 none"),
    "calendar_set_none": "已關閉曆法；月亮面板只保留月相資訊",
    "calendar_set_lunisolar": ("曆法已設為 {choice}：在所有語言中，月亮檢視都顯示其陰曆日期、"
                               "節氣和下一個節日"),
    "calendar_set_hawaiian": ("曆法已設為 {choice}：在所有語言中，月亮檢視都為每夜命名，"
                              "顯示 pō mahina、所屬的 anahulu 及其建議"),
    "calendar_set_samoan": ("曆法已設為 {choice}：在所有語言中，月亮檢視都依美屬薩摩亞陰曆"
                            "為每夜命名，從 Masina Fou 到 Masina Maunā"),
    "calendar_set_chamorro": ("曆法已設為 {choice}：在所有語言中，月亮檢視都依關島陰曆為每夜命名，"
                              "從 Sinahen Håcha 到 Sinahi"),
    "calendar_set_refaluwasch": ("曆法已設為 {choice}：在所有語言中，月亮檢視都依北馬里亞納群島"
                                 "陰曆為每夜命名，查莫羅語名稱旁附上加羅林語名稱"),
    "calendar_set_islamic": ("曆法已設為 {choice}：在所有語言中，月亮檢視都顯示烏姆古拉曆的"
                             "伊斯蘭曆日期、下個月和下一個節日"),
    "calendar_set_hebrew": ("曆法已設為 {choice}：在所有語言中，月亮檢視都顯示希伯來曆日期、"
                            "下個月和下一個節日"),
    "calendar_set_icelandic": ("曆法已設為 {choice}：在所有語言中，月亮檢視都顯示古冰島曆的"
                               "夏季或冬季第幾週、月份，以及有名稱的日子和月亮"),
    "calendar_set_thai": ("曆法已設為 {choice}：在所有語言中，月亮檢視都顯示其陰曆日期、"
                          "下一個 วันพระ 和下一個節日"),
    "calendar_set_almanac": ("曆法已設為 {choice}：在所有語言中，月亮檢視都顯示 Old Farmer's "
                             "Almanac 的園藝規則和當天的日月時段"),
    "calendar_auto": ("曆法已設為 auto（--lang zh 時為 chinese，ja 時為 japanese，"
                      "ko 時為 korean，vi 時為 vietnamese，th 時為 thai，fa、ar 或 ur 時為 islamic，"
                      "he 時為 hebrew，is 時為 icelandic；其他為 none）"),

    "hours_description": "顯示或設定 sunshine 解讀一天所用的計時法",
    "hours_help_halachic": "依 Gr\"a 計算的 zmanim：日出到日落分為十二份，並標出當天的各個時刻",
    "hours_help_halachic_mga": "依 Magen Avraham 計算的 zmanim：從 alot 到 tzeit，即日出日落前後各七十二分鐘",
    "hours_help_roman": "白天十二個 horae，夜間四個 vigiliae",
    "hours_help_japanese": "不定時法 — 白天六刻、夜間六刻，依江戶時代的鐘聲",
    "hours_help_islamic": "禮拜時間，從晨禮到宵禮，依所在國家的慣例，以及齋戒月的齋戒",
    "hours_help_islamic_hanafi": "同上，晡禮依哈乃斐派",
    "hours_help_islamic_shafii": "同上，晡禮依沙斐儀派",
    "hours_help_method": "{name} 的慣例",
    "hours_help_swahili": "史瓦希里時間：saa 1 asubuhi 為早上七點，saa 1 usiku 為晚上七點",
    "hours_help_none": "不用傳統計時法，不論使用何種語言",
    "hours_help_auto": "清除儲存的計時法，跟隨語言",
    "hours_natural": "--lang sw 時為 swahili，否則為 none",
    "hours_run_to_choose": "執行 {commands} 即可選用一種計時法。",
    "hours_run_auto": "執行 '{command}' 清除此設定。",
    "hours_set_none": "已關閉傳統計時法；sunshine 保留民用時鐘",
    "hours_set_halachic": ("計時法已設為 {choice}：sunshine 依 Gr\"a 的 zmanim 解讀一天："
                           "從日出到日落共十二小時，以及當天從 alot 到 tzeit 的各個時刻"),
    "hours_set_halachic_mga": ("計時法已設為 {choice}：sunshine 依 Magen Avraham 的 zmanim 解讀一天："
                               "從 alot 到 tzeit 共十二小時，即太陽出沒前後各七十二分鐘"),
    "hours_set_roman": ("計時法已設為 {choice}：sunshine 依白天的十二個 horae 和夜間的"
                        "四個 vigiliae 解讀一天"),
    "hours_set_japanese": ("計時法已設為 {choice}：sunshine 依江戶時代鐘聲所報的晝夜各六刻"
                           "（明六至暮六）解讀一天"),
    "hours_set_islamic": ("計時法已設為 {choice}：sunshine 依禮拜時間解讀一天，從晨禮到宵禮，"
                          "依所在國家的慣例，以及齋戒月的齋戒"),
    "hours_set_swahili": ("計時法已設為 {choice}：sunshine 依史瓦希里時間解讀一天：從早上六點起"
                          "十二小時，從晚上六點起十二小時，saa 1 asubuhi 為七點"),
    "hours_set_islamic_hanafi": ("計時法已設為 {choice}：sunshine 依禮拜時間解讀一天，"
                                 "晡禮依哈乃斐派較晚的時間"),
    "hours_set_islamic_shafii": ("計時法已設為 {choice}：sunshine 依禮拜時間解讀一天，"
                                 "晡禮依沙斐儀派，不論所在國家"),
    "hours_set_method": ("計時法已設為 {choice}：sunshine 依 {name} 的慣例計算的禮拜時間解讀一天，"
                         "不論所在國家"),
    "hours_auto": "計時法已設為 auto（--lang sw 時為 swahili，否則為 none）",

    "culture_description": "顯示或設定 sky 指令所畫的星空文化：用誰的星座和星名",
    "culture_help_none": "IAU 星空，不論使用何種語言",
    "culture_help_auto": "清除儲存的星空文化，跟隨語言",
    "culture_natural": "--lang zh 時為 chinese；否則為 IAU 星空",
    "culture_run_to_fix": "執行 'linecast culture NAME' 即可固定一種；'linecast culture --help' 會列出全部。",
    "culture_set_none": "已關閉星空文化；星空保留 IAU 星座和名稱",
    "culture_set": "星空文化已設為 {choice}：在所有語言中，星空都畫{title}的星座和星名",
    "culture_auto": "星空文化已設為 auto（--lang zh 時為 chinese；否則為 IAU 星空）",
}


DOCTOR = {
    "paths": "路徑",
    "terminal": "終端機",
    "preferences": "偏好設定",
    "environment": "環境變數",
    "providers": "資料來源",
    "version": "版本",
    "platform": "平台",
    "install": "安裝",
    "settings": "設定",
    "cache": "快取",
    "map_tiles": "地圖圖磚",
    "color": "顏色",
    "size": "尺寸",
    "icons": "圖示",
    "glyph_check": "字形檢查",
    "glyph_width": "字形寬度",
    "theme": "主題",
    "right_to_left": "由右至左",
    "script_check": "文字檢查",
    "units": "單位",
    "wind": "風速",
    "clock": "時鐘",
    "dewpoint": "露點",
    "week": "一週起始",
    "dates": "日期",
    "digits": "數字",
    "location": "地點",
    "language": "語言",
    "calendar": "曆法",
    "culture": "星空文化",
    "hours": "計時法",
    "install_temporary": "暫時（get.sh）；執行 `pip install linecast` 即可保留",
    "settings_exists": "已存在，含 {keys}",
    "settings_ignored": "{name}（已忽略）",
    "settings_no_keys": "無設定項目",
    "not_created": "尚未建立",
    "cache_exists": "已存在，{count} 個檔案，{size}",
    "more_than": "超過 {count}",
    "cache_writable": "可寫入",
    "cache_not_writable": "無法寫入（{reason}）",
    "map_tiles_size": "其中 {size}（上限 {cap}，啟動 maps 時清理）",
    "cache_legacy": "舊位置；刪除它之後由 ~/Library/Caches/linecast 接替",
    "size_unknown": "不明（不是終端機）",
    "unset": "未設定",
    "set": "已設定",
    "not_tty": "stdout 不是 tty",
    "theme_classic": "固定調色盤（--classic-colors）",
    "theme_probed": "終端機調色盤（已偵測）",
    "theme_not_tty": "固定調色盤（未偵測：stdout 不是 tty）",
    "theme_no_answer": "固定調色盤（終端機未回應偵測）",
    "theme_tmux": "在 {name} 中；轉送終端機調色盤需要 tmux 3.6 或更新版本",
    "icons_nerd": "nerd font（此終端機內建這些字形）",
    "icons_emoji": "emoji（互動式終端機；如果你的字型是 Nerd Font，請執行 'linecast icons nerd'）",
    "icons_plain_not_tty": "plain（stdout 不是 tty）",
    "icons_plain_console": "plain（不確定此主控台能否顯示 emoji；可用 'linecast icons' 選擇圖示集）",
    "glyphs_measured": "由此終端機實測",
    "glyphs_assumed": "推定值；終端機未回應偵測",
    "bidi_off": "不重排（LINECAST_BIDI=off）",
    "bidi_terminal_set": "由終端機（LINECAST_BIDI=terminal）為 linecast 排好的每段文字排序並連接字母",
    "bidi_terminal_known": "由 {terminal} 為 linecast 排好的每段文字排序並連接字母",
    "bidi_misplaces": ("{terminal} 會把由右至左文字後面的內容畫得太靠右，linecast 無法修正："
                       "要顯示波斯語、阿拉伯語或希伯來語，請改用其他終端機"),
    "bidi_reads_backwards": ("如果波斯語、阿拉伯語或希伯來語顯示成倒序，表示終端機自身的雙向文字算繪已關閉："
                             "請設定 LINECAST_BIDI=linecast"),
    "bidi_linecast": "由 linecast 排序並連接字母，並要求終端機依原樣繪製",
    "bidi_tmux": "在 tmux 中，只有設定了 'set -g allow-passthrough on'，此請求才能到達外層終端機",
    "tides_units": "潮汐 {units}（{source}）",
    # The full-width semicolon, as the rows' own commas are full-width
    "joiner": "；",
    "location_auto": "auto（IP 地理定位）",
    "nothing_set": "未設定任何變數",
    "providers_skipped": "已略過（--offline）",
}
