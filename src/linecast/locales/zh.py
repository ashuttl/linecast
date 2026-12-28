"""Simplified Chinese.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "简体中文"


SETTINGS = {
    "script": "CJK",
    "capitals": False,
    "numeric_month_axis": True,
    "absolute_seasons": True,
    "calendar": "chinese",
    "sky_culture": "chinese",
}


DAY_NAMES = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]


FULL_DAY_NAMES = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]


# The Iranian months have no Chinese names in zh.wikipedia (伊朗历 lists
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


MOON_PHASES = ["新月", "蛾眉月", "上弦月", "盈凸月",
               "满月", "亏凸月", "下弦月", "残月"]


HELP = {
    "settings": "设置",
    "save_settings": "保存更改",
    "unsaved": "未保存",
    "saved": "已保存",
    "settings_saved": "已设为默认。",
    "hint_colors": "配色",
    "hint_mode": "模式",
    "hint_view": "切换视图",
    "weather_views": "预报 / 月视图 / 年视图",
    "month_colors": "气温 / 与平均值的偏差",
    "history_refresh": "刷新逐小时历史数据",
    "hint_help": "帮助",
    "key_wheel": "滚轮",
    "key_space": "空格",
    "key_hover": "悬停",
    "key_click": "点击",
    "key_drag": "拖动",
    "key_enter": "回车",
    "forecast": "浏览预报",
    "now": "返回现在",
    "alert": "阅读预警",
    "radar_hover": "阅读预警、气温和风",
    "browser": "在浏览器中打开预警",
    "refresh": "刷新预报",
    "time30": "时间移动30分钟",
    "time15": "时间移动15分钟",
    "year": "日视图 / 年视图",
    "bar_colors": "柱的颜色",
    "sun_times": "日出和日落时间",
    "turn_moon": "转动月球",
    "hide_text": "隐藏 / 显示文字",
    "calendar": "月面 / 月历",
    "months": "移动月份",
    "years": "移动年份",
    "days": "前后移动一天",
    "ends": "开头 / 结尾",
    "tide_views": "日视图 / 月视图 / 年视图 / 构成视图",
    "tide_views_no_year": "日视图 / 月视图",
    "tide_times": "该时刻的潮位",
    "moon_times": "月相及月出月落时间",
    "day": "打开当天的月面",
    "look": "环顾四周",
    "target": "前往天体；再按前往升起时刻",
    "figures": "星座连线 / 名称",
    "cultures": "星空文化",
    "calendars": "传统历法",
    "play_time": "播放时间：每秒一小时 / 一天 / 一周",
    "compass": "朝向北、东北、东、东南、南、西南、西、西北",
    "zenith": "看向天顶",
    "moon": "月亮升起时看向月亮",
    "frames": "逐帧移动并暂停",
    "play": "播放 / 暂停（返回现在）",
    "temperature": "气温图层",
    "wind": "风图层",
    "alerts": "预警图层",
    "theme": "选择主题",
    "satellite": "雷达 / 卫星",
    "help_title": "按键",
    "help_close": "esc 关闭",
    "help_pan": "平移",
    "help_hover": "显示名称",
    "help_zoom": "缩放",
    "help_search": "搜索",
    "help_keys": "此列表",
    "help_quit": "退出",
}


WEATHER = {
    "month_temperature": "逐小时气温",
    "month_departure": "与 {span} 年逐小时平均值的偏差",
    "month_from_average": "较平均值 {value}",
    "month_at_average": "平均值",
    "month_estimate": "近期模型估算",
    "month_repeat": "重复时刻：两次读数的平均值",
    "month_small": "此视图至少需要 {cols} 列和 {rows} 行。",
    "month_loading": "正在加载逐小时历史数据…",
    "month_unavailable": "逐小时历史数据不可用。",
    "month_partial": "部分逐小时历史数据不可用。",
    "month_average": "平均值：十年中前后七天内同一时刻的数据。",
    "month_rows": "较矮的终端每行显示两天；悬停可查看两天的数据。",
    "month_missing": "缺失的小时留空；重复的时刻取平均值。",
    "month_extremes": "右侧列：每行最低和最高的小时读数。",
    "day_of_month": "{d}日",
    "today": "今天",
    "today_short": "今天",
    "forecast_stale": "此预报来自{day}，无法获取更新的预报。",
    "forecast_stale_at": "此预报来自{day}，{time}未能获取更新的预报。",
    "forecast_fetching": "正在获取更新的预报…",
    "alerts_unavailable": "未能获取预警信息。",
    "alerts_stale": "预警信息截至{when}，未能获取更新的信息。",
    "retry_run": "请重新运行以重试。",
    "retry_key": "按 r 重试。",
    "credit_forecast": "气象数据来源：{source}",
    "credit_alerts": "预警来源：{source}",
    "credit_current": "天气实况来源：{source}",
    "credit_observed": "{time}观测于{place}（相距{distance}）",
    "metric_unit_sep": "",
    "unit_kn": "节",
    "precip_inch": "英寸",
    "feels": "体感",
    "wind": "风",
    "gusts": "阵风",
    "humidity": "湿度",
    "chance": "降水概率 {p}",
    "chance_of": "降水概率 {p}",
    "cloud": "云量 {p}",
    "heaviest_around": "{time}左右最强",
    "amount_between": "{a}至{b} {amount}",
    "amount_all_day": "全天 {amount}",
    "dew_pt": "露点",
    "uv": "UV",
    "aqi": "AQI",
    "until": "到 {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": "。",
    "sentence_join": "。",
    # Feels-like line
    "feels_humid": "湿度大，体感偏暖",
    "feels_sun": "受阳光影响，体感偏暖",
    "feels_wind": "受风影响，体感偏凉",
    "feels_dry": "空气干燥，体感偏凉",
    "feels_wind_cold": "受风影响，体感偏冷",
    "feels_dry_cold": "空气干燥，体感偏冷",
    # Comparative line
    "same_temp": "与{ref_day}相近",
    "bit_warmer": "比{ref_day}略高",
    "bit_cooler": "比{ref_day}略低",
    "warmer": "比{ref_day}高",
    "cooler": "比{ref_day}低",
    "much_warmer": "比{ref_day}高很多",
    "much_cooler": "比{ref_day}低很多",
    "today_subj": "今天最高气温",
    "tomorrow_subj": "明天最高气温",
    "yesterday": "昨天",
    "today_ref": "今天",
    "will_be": "{subject}{comparison}",
    # Precipitation line
    "ending": "{desc}{time}停止",
    "continuing": "{desc}将持续一整天",
    "ending_becoming": "{desc}{peak_time}转{peak}，{time}停止",
    "continuing_becoming": "{desc}{peak_time}转{peak}，并将持续一整天",
    "starting": "{time}很可能有{desc}",
    "starting_becoming": "{time}很可能有{desc}，{peak_time}转{peak}",
    "shortly": "即将",
    "in_about_an_hour": "约一小时后",
    "in_a_couple_hours": "几小时后",
    "around": "{time}左右",
    "around_noon": "中午前后",
    "around_tomorrow": "明天{time}左右",
    "around_noon_tomorrow": "明天中午前后",
    "around_midnight": "午夜前后",
    "span_hours": "{start}至{end}",
    "span_hours_tomorrow": "明天{start}至{end}",
    "noon": "中午",
    "midnight": "午夜",
    "same_time": "届时",
    # 「到」之后说「那时」
    "same_time_by": "那时",
    "overnight": "夜间",
    "early_tomorrow_morning": "明天清晨",
    "tomorrow_morning": "明天早上",
    "tomorrow_afternoon": "明天下午",
    "tomorrow_evening": "明天晚上",
    "on_day": "{day}",
    # Past precip
    "past_precip": "过去24小时{ptype}量为{amt}",
    "snow": "降雪",
    "rain": "降雨",
    "mixed_precip": "混合降水",
    # Daily precip types
    "Snow": "雪",
    "Rain": "雨",
    "Mix": "混合",
    # Alert modal hints
    "q_to_close": "q 关闭",
    "o_to_open": "o 在浏览器中打开",
    "scroll": "滚动",
    "space_to_now": "按空格返回当前",
    "loading": "加载中",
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
    "starting_chance": "{time}可能有{desc}",
    "starting_chance_becoming": "{time}可能有{desc}，{peak_time}转{peak}",
    "starting_sure": "{time}有{desc}",
    "starting_sure_becoming": "{time}有{desc}，{peak_time}转{peak}",
    "continuing_night": "{desc}将持续整夜",
    "continuing_night_becoming": "{desc}{peak_time}转{peak}，并将持续整夜",
    "more_later": "{time}还会有{desc}",
    "starting_ending": "{sentence}，{time}停止",
    "snow_about": "约{amt}",
    "snow_about_inch": "约1英寸",
    "snow_under_inch": "不足1英寸",
    "snow_by": "到{time}新增积雪{amount}",
    "snow_first": "新增积雪{amount}",
    "snow_more_ending": "{sentence}，此前还将新增积雪{amount}",
    "snow_more_by": "{sentence}，到{time}新增积雪{amount}",
    "snow_in_all": "{sentence}，新增积雪{amount}",
    # The fog leads, so that a time phrase which is an adverb --
    # 即将, 约一小时后 -- reads as one: "雾即将消散".
    "fog_ending": "雾{time}消散",
    "fog_continuing": "雾将持续一整天",
    "fog_continuing_night": "雾将持续整夜",
    "fog_starting": "{time}有雾",
    "fog_starting_ending": "{time}有雾，{end}消散",
    "then_early_morning": "清晨",
    "then_morning": "早上",
    "then_later_morning": "上午",
    "then_afternoon": "下午",
    "then_later_afternoon": "下午晚些时候",
    "then_evening": "晚上",
    "then_later_evening": "夜里",
    "this_morning": "今天上午",
    "this_afternoon": "今天下午",
    "this_evening": "今天傍晚",
    "tonight": "今晚",
    "sky_clearing": "{time}转晴",
    "sky_clouding": "{time}转阴",
    "on_full_day": "{day}",
    "rain_next_chance": "{time}可能有{desc}",
    "rain_next_likely": "{time}很可能有{desc}",
    "rain_next": "{time}有{desc}",
    "on_two_days": "{first}和{second}",
    "from_day_to_day": "{first}到{last}",
    "rain_run_heaviest": "{sentence}，其中{day}降水最多",
    "tomorrow_and_day": "明天和{second}",
    "from_tomorrow_to_day": "明天到{last}",
    "on_tomorrow": "明天",
    "rain_run_with": "{sentence}，{day}伴有{with}",
    "rain_run_then": "{sentence}，{day}转{with}",
    "rain_run_heaviest_with": "{sentence}，其中{day}降水最多并伴有{with}",
    "gusts_to": "{time}阵风可达{speed}",
    "with_gusts": "{sentence}，阵风可达{speed}",
    "freeze_tonight": "{time}气温降至冰点以下，最低{temp}",
    "freeze_light": "{time}气温降至冰点以下",
    "feels_ahead_hot": "{time}体感温度将高达{temp}",
    "feels_ahead_hot_humid": "湿度大，{time}体感温度将高达{temp}",
    "feels_ahead_hot_sun": "受阳光影响，{time}体感温度将高达{temp}",
    "feels_ahead_cold": "{time}体感温度将低至{temp}",
    "feels_ahead_cold_wind": "受风影响，{time}体感温度将低至{temp}",
    "will_be_then": "最高气温{comparison}",
    "high_up_to": "{time}气温将升至{temp}",
    "high_only_up_to": "{time}气温最高只有{temp}",
    "highs_warmer": "{day}气温上升",
    "highs_cooler": "{day}气温下降",
    "highs_much_warmer": "{day}气温明显上升",
    "highs_much_cooler": "{day}气温明显下降",
    "highs_then_cooler": "{change}，{then}再度下降",
    "highs_then_warmer": "{change}，{then}再度回升",
}


CONDITIONS = {
    0: "晴朗", 1: "少云", 2: "局部多云", 3: "阴天",
    45: "雾", 48: "冻雾",
    51: "小毛毛雨", 53: "毛毛雨", 55: "大毛毛雨",
    56: "冻毛毛雨", 57: "冻毛毛雨",
    61: "小雨", 63: "雨", 65: "大雨",
    66: "冻雨", 67: "冻雨",
    71: "小雪", 73: "雪", 75: "大雪", 77: "雪粒",
    80: "小阵雨", 81: "阵雨", 82: "大阵雨",
    85: "阵雪", 86: "大阵雪",
    95: "雷暴雨", 96: "雷暴雨", 99: "雷暴雨",
    "mostly_cloudy": "多云",
}


PRECIP = {
    51: "毛毛雨", 53: "毛毛雨", 55: "较强的毛毛雨",
    56: "冻毛毛雨", 57: "冻毛毛雨",
    61: "小雨", 63: "雨", 65: "大雨",
    66: "冻雨", 67: "冻雨",
    71: "小雪", 73: "雪", 75: "大雪", 77: "雪粒",
    80: "小阵雨", 81: "阵雨", 82: "大阵雨",
    85: "阵雪", 86: "大阵雪",
    95: "雷阵雨", 96: "雷阵雨", 99: "雷阵雨",
}


LOCATIONS = {
    "locations": "地点",
    "add": "添加地点",
    "clear": "清除最近地点",
    "loading": "正在加载{name}…",
    "failed": "无法加载{name}的天气。请重试。",
    "save": "将{name}设为默认地点",
    "saved": "已将{name}保存为所有视图的默认地点。",
    "save_failed": "无法保存默认地点。请重试。",
    "place_failed": "无法加载{name}。请重试。",
}


RADAR = {
    "loading": "加载中…",
    "hint": "空格 播放/暂停 · 滚动/←→ 单帧 · +/- 缩放 · 拖动平移 / wasd · 1 气温 · 2 风 · c 主题 · v 卫星 · q 退出",
    "theme": "主题",
    "now": "当前",
    "near": "{name}{dir} {dist} {unit}",
    "compass": "北 东北 东 东南 南 西南 西 西北",
    "forecast": "预报",
    "echo_pct": "回波 {pct}%",
    "cloud_pct": "云量 {pct}%",
    "water": "水温",
    "radar_unavailable": "雷达不可用 ({err})",
    "credit_model": "降水模型：{source}（此处无雷达）",
    "no_frames": "无雷达图像",
}


MAPS = {
    "hint": "wasd · v 视图 · / 搜索 · ? 帮助",
    "hint_route": "r 路线 · n 清除",
    "credit_terrain": "地形：{source}",
    "credit_lights": "灯光：{source}",
    "credit_clouds": "云层：{source}",
    "credit_lake_depths": "湖泊深度：{source}",
    "credit_directions": "路线 {source}",
    "unavailable": "地形不可用 ({err})",
    "streets_unavailable": "瓦片不可用 ({err})",
    "offline": "无瓦片",
    "mode_terrain": "地形",
    "mode_street": "街道",
    "sun_over": "太阳在{place}上空",
    "search_prompt": "搜索地点",
    "search_dest_prompt": "搜索目的地",
    "search_origin_prompt": "搜索出发地",
    "search_hint": "↑↓ 选择 · enter 前往 · esc 关闭",
    "search_none": "无结果",
    "search_error": "搜索不可用",
    "dir_wait": "规划中…",
    "dir_none": "无路线",
    "dir_unavailable": "路线不可用",
    "profile_car": "驾车",
    "profile_bike": "骑行",
    "profile_foot": "步行",
    "dir_from": "起点",
    "dir_to": "终点",
    "dir_mode": "方式",
    "steps_hint": "↑↓ 步骤 · esc 关闭",
    "help_zoom_pointer": "在指针处缩放",
    "help_reset": "回到起点",
    "help_view": "街道 · 地形",
    "help_labels": "标签与线条",
    "help_sky": "昼夜与云",
    "sky_daylight": "昼夜",
    "sky_clouds": "云",
    "help_spin": "旋转地球仪",
    "help_directions": "路线",
    "help_origin": "设置出发地",
    "help_profile": "出行方式",
    "poi_airport": "机场",
    "poi_peak": "山峰",
    "poi_station": "车站",
    "poi_hospital": "医院",
    "poi_civic": "公共 · 学校",
    "poi_lodging": "住宿",
    "poi_notable": "博物馆 · 景点",
    "poi_worship": "宗教场所",
    "poi_ferry": "渡轮 · 港口",
    "poi_other": "地点",
    "poi_capital": "首都",
    "hov_motorway": "高速公路",
    "hov_ramp": "匝道",
    "hov_trunk": "快速路",
    "hov_primary": "主干道",
    "hov_secondary": "次干道",
    "hov_minor": "街道",
    "hov_service": "服务道路",
    "hov_path": "小路",
    "hov_rail": "铁路",
    "hov_transit": "公交线路",
    "hov_ferry": "渡轮",
    "hov_river": "河流",
    "hov_stream": "溪流",
    "hov_runway": "跑道",
    "hov_taxiway": "滑行道",
    "hov_border": "边界",
    "hov_coast": "海岸线",
    "hov_water": "水域",
    "hov_park": "公园",
    "hov_building": "建筑",
    "hov_urban": "城区",
}


TIDES = {
    "space_to_now": "按空格返回当前",
    "waves": "海浪",
    "swell": "涌浪",
    "water": "水温",
    "tide_model": "Open-Meteo 潮汐模型",
    "model_point": "潮汐模型",
    "station_id": "站点 {id}",
    "loading": "加载中",
    "no_tides": "没有{name}的潮汐预报。",
    "load_failed": "无法加载{name}的潮汐。请重试。",
    "high": "高潮",
    "low": "低潮",
    "no_data": "无潮汐数据",
    "flood_stage": "警戒潮位",
    "highest_on": "最高潮位 {h} {date}",
    "predicted": "预报",
    "measured": "实测",
    "modeled": "模型",
    # "tilt" is said as standing off the equator; 月亮最近 alone would
    # read "the Moon lately", so the legend names the Earth
    "makeup_headline": "牵动这里潮汐的因素",
    "makeup_twice": "每日两次",
    "makeup_once": "每日一次",
    "makeup_moon": "月亮",
    "makeup_sun": "太阳",
    "makeup_distance": "月亮的远近",
    "makeup_moon_tilt": "月亮偏离赤道",
    "makeup_sun_tilt": "太阳偏离赤道",
    "makeup_key_size": "表中每个高度，是对应因素单独造成的潮差的一半。",
    "makeup_key_gain": "×是这一高度与同一因素在理想化海洋中造成的高度之比。",
    "makeup_key_sea": "海的形状和深度，会让这里的高度变大或变小。",
    "makeup_key_phases": "新月、满月",
    "makeup_mark_near": "p",
    "makeup_key_near": "月亮离地球最近",
    "makeup_key_far": "最北、最南",
    "makeup_key_equator": "赤道上空",
}


SUNSHINE = {
    "today": "今天",
    "in_day": "{n}天后",
    "in_days": "{n}天后",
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
    "midnight_sun": "极昼",
    "polar_night": "极夜",
    "solar_noon": "太阳正午",
    "sunrise": "日出",
    "sunset": "日落",
}


CHART_MONTHS = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]


HOURS = {"night": "夜", "in_time": "{dur}后", "koku": "1刻", "fast": "斋戒",
         "midnight": "子夜", "iftar": "开斋",
         "candles": "点烛", "candle_lighting": "点燃安息日蜡烛",
         "koku_half": "{name}半"}


# The Edo hours by their kanji without the kana (明六つ is 明六), and
# the full name with the Chinese double hour of the same animal (卯时)
EDO_HOURS = {
    "ake_mutsu": "明六",
    "ake_mutsu_full": "明六，卯时",
    "asa_itsutsu": "朝五",
    "asa_itsutsu_full": "朝五，辰时",
    "asa_yotsu": "朝四",
    "asa_yotsu_full": "朝四，巳时",
    "hiru_kokonotsu": "昼九",
    "hiru_kokonotsu_full": "昼九，午时",
    "hiru_yatsu": "昼八",
    "hiru_yatsu_full": "昼八，未时",
    "yuu_nanatsu": "夕七",
    "yuu_nanatsu_full": "夕七，申时",
    "kure_mutsu": "暮六",
    "kure_mutsu_full": "暮六，酉时",
    "yoru_itsutsu": "夜五",
    "yoru_itsutsu_full": "夜五，戌时",
    "yoru_yotsu": "夜四",
    "yoru_yotsu_full": "夜四，亥时",
    "yoru_kokonotsu": "夜九",
    "yoru_kokonotsu_full": "夜九，子时",
    "yoru_yatsu": "夜八",
    "yoru_yatsu_full": "夜八，丑时",
    "akatsuki_nanatsu": "晓七",
    "akatsuki_nanatsu_full": "晓七，寅时",
}


# The five prayers as Chinese Muslims name them (zh.wikipedia 礼拜
# (伊斯兰教)), and 封斋 for the start of the fast
PRAYERS = {
    "imsak": "封斋",
    "fajr": "晨礼",
    "dhuhr": "晌礼",
    "asr": "晡礼",
    "maghrib": "昏礼",
    "isha": "宵礼",
}


MOON = {
    "illuminated": "亮面 {pct}%",
    "age": "月龄 {age} / {total}",
    "lunar_age": "月龄 {age}",
    "up_now": "现在已升起",
    "above_horizon": "高度 {alt}°",
    "below_horizon": "在地平线下",
    "moonrise": "月出",
    "moonset": "月落",
    "in_days": "{days}天后",
    "begins_at_sunset": "日落开始",
    "in_time": "{dur}后",
    "year_day": "今年第 {n} 天 / {total} 天",
    "week_of_summer": "夏季第{n}周",
    "week_of_winter": "冬季第{n}周",
    "light_of_moon": "月盈期",
    "dark_of_moon": "月亏期",
    "good_for": "宜{things}",
    "hold_off": "忌{things}",
    "light_good": "播种地上作物、嫁接、移栽",
    "light_hold": "根菜",
    "dark_good": "根菜、修剪、除草",
    "dark_hold": "播种地上作物",
    "solunar_major": "日月主时段",
    "solunar_minor": "次时段",
    "spring_equinox": "春分",
    "summer_solstice": "夏至",
    "autumn_equinox": "秋分",
    "winter_solstice": "冬至",
    # The Thai months by number, as zh.wikipedia's 泰国阴历 writes them
    # (8/8月), named 泰历 as the Chinese date is named 农历; the day counts
    # the nights of the waxing or waning moon (第15个亏月夜)
    "thai_month": "泰历{month}月",
    "thai_waxing": "{month} · 盈月第{day}夜",
    "thai_waning": "{month} · 亏月第{day}夜",
    "animal_year": "{animal}年",
    # วันพระ is the uposatha, 布萨日 in zh.wikipedia's 泰国阴历
    "wan_phra": "布萨日",
    "wan_phra_today": "今天是布萨日",
    # Chinese writes the year first and counts it with 年, so the era is
    # 年: "1447年赖买丹月23日", and the grid's title "1447年赖买丹月"
    "hijri_date": "{year}{era}{month}{day}日",
    "hijri_era": "年",
    "hijri_title": "{year}{era}{month}",
    "hijri_title_span": "{year}{era}{first} – {last}",
    "year_turn": "{year}年诺鲁孜节",
    "hebrew_date": "{year}年{month}{day}日",
    "hebrew_title": "{year}年{month}",
    "hebrew_title_span": "{year}年{first} – {last}",
    # The month's 朔, as 正月朔 is written: "尼散月朔" holds 月朔, the
    # new-moon feast of the Chinese Bible, without "尼散月月朔"'s second 月
    "rosh_chodesh": "{month}朔",
}


MOON_CALENDARS = {
    "chinese": "中国",
    "japanese": "日本",
    "korean": "韩国",
    "vietnamese": "越南",
    "thai": "泰国",
    "hawaiian": "夏威夷",
    "samoan": "萨摩亚",
    "chamorro": "查莫罗",
    "refaluwasch": "加罗林",
    "islamic": "伊斯兰",
    "hebrew": "希伯来",
    "icelandic": "冰岛",
    "almanac": "Old Farmer's Almanac",
    "none": "无",
}


SOLAR_TERMS = {
    "spring_equinox": "春分",
    "clear_and_bright": "清明",
    "grain_rain": "谷雨",
    "start_of_summer": "立夏",
    "grain_buds": "小满",
    "grain_in_ear": "芒种",
    "summer_solstice": "夏至",
    "minor_heat": "小暑",
    "major_heat": "大暑",
    "start_of_autumn": "立秋",
    "end_of_heat": "处暑",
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
    "awakening_of_insects": "惊蛰",
}


LUNAR_FESTIVALS = {
    "chinese_new_year": "春节",
    "lantern_festival": "元宵节",
    "dragon_boat": "端午节",
    "qixi": "七夕",
    "mid_autumn": "中秋节",
    "double_ninth": "重阳节",
    # Japan: zh.wikipedia's 八月十五夜 (日本), "又叫十五夜", and its
    # 九月十三夜
    "tsukimi": "十五夜",
    "jusanya": "十三夜",
    # Korea: the new year as the Chinese one is called; 大满月 and 秋夕 are
    # zh.wikipedia's titles, 端午 the festival's hanja
    "seollal": "春节",
    "daeboreum": "大满月",
    "dano": "端午",
    "chuseok": "秋夕",
    # Vietnam: the festivals' Hán-Việt names (Tết Nguyên Tiêu 元宵节,
    # Tết Táo Quân 灶君节); 雄王节 is zh.wikipedia's
    "tet": "春节",
    "tet_nguyen_tieu": "元宵节",
    "hung_kings": "雄王节",
    "tet_doan_ngo": "端午节",
    "vu_lan": "盂兰盆节",
    "tet_trung_thu": "中秋节",
    "kitchen_gods": "灶君节",
}


# zh.wikipedia's titles (卫塞节, 转法轮日); 万佛节 and 守夏节 as its 泰国阴历
# has them, and 解夏节 for the retreat's end, which it writes 出夏节
THAI_FESTIVALS = {
    "makha": "万佛节",
    "visakha": "卫塞节",
    "asalha": "转法轮日",
    "khao_phansa": "守夏节",
    "ok_phansa": "解夏节",
    "loy_krathong": "水灯节",
    "songkran": "宋干节",
}


PACIFIC_COUNSEL = {
    "source": "来源：{site}",
}


ZODIAC = {
    "rat": "鼠",
    "ox": "牛",
    "tiger": "虎",
    "rabbit": "兔",
    "dragon": "龙",
    "snake": "蛇",
    "horse": "马",
    "goat": "羊",
    "monkey": "猴",
    "rooster": "鸡",
    "dog": "狗",
    "pig": "猪",
}


# The months as zh.wikipedia's 伊斯兰历 tabulates them
HIJRI_MONTHS = {
    "muharram": "穆哈兰姆月",
    "safar": "色法尔月",
    "rabi_al_awwal": "赖比儿·敖外鲁月",
    "rabi_al_thani": "赖比儿·阿赫尔月",
    "jumada_al_ula": "主马达·敖外鲁月",
    "jumada_al_thani": "主马达·阿赫尔月",
    "rajab": "赖哲卜月",
    "shaban": "舍尔邦月",
    "ramadan": "赖买丹月",
    "shawwal": "闪瓦鲁月",
    "dhu_al_qadah": "都尔喀尔德月",
    "dhu_al_hijjah": "都尔黑哲月",
}


# zh.wikipedia's titles
HIJRI_OBSERVANCES = {
    "new_year": "回历新年",
    "ashura": "阿舒拉节",
    "mawlid": "圣纪节",
    "ramadan": "斋月开始",
    "qadr": "贵夜",
    "eid_fitr": "开斋节",
    "arafah": "阿拉法日",
    "eid_adha": "古尔邦节",
}


# zh.wikipedia's titles (诺鲁孜节 its name for the Persian new year in
# 纳吾肉孜节); Tirgan and Sadeh have no Chinese name there and stay as
# they are
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "诺鲁孜节",
    "sizdah_bedar": "自然日",
    "tirgan": "Tirgan",
    "mehregan": "迈赫尔甘",
    "yalda": "雅尔达之夜",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "跳火节",
}


SKY = {
    "sun": "太阳", "moon": "月亮",
    "mercury": "水星", "venus": "金星", "mars": "火星",
    "jupiter": "木星", "saturn": "土星", "uranus": "天王星",
    "neptune": "海王星",
    "facing": "面向{dir}",
    "field_of_view": "视野{deg}°",
    "overhead": "天顶",
    "planets_none": "无可见行星",
    "star": "恒星",
    "magnitude": "{mag}等",
    "search_prompt": "名称或星表编号",
    "search_none": "没有这个名字",
    "rises_at": "{name}于{time}从{dir}升起",
    "never_rises": "{name}在此地永不升起",
    "search_jump": "再按回车前往该时刻",
    "tradition": "传统",
}


SKY_CULTURES = {
    "anutan": "阿努塔",
    "belarusian": "白俄罗斯",
    "blackfoot": "黑脚族",
    "boorong": "布荣",
    "bugis": "布吉斯",
    "chinese": "中国传统",
    "chinese-modern": "中国现代",
    "hawaiian": "夏威夷",
    "indian": "印度吠陀",
    "japanese": "日本二十八宿",
    "mandar": "曼达尔",
    "maori": "毛利",
    "mongolian": "蒙古",
    "norse": "北欧",
    "romanian": "罗马尼亚",
    "ruelle": "吕埃勒",
    "sami": "萨米",
    "siberian": "西伯利亚",
    "tongan": "汤加",
    "tukano": "图卡诺",
    "snt": "西方 (Sky & Telescope)",
    "rey": "西方 (H.A.Rey)",
}


# The months as zh.wikipedia's 希伯来历 tabulates them
HEBREW_MONTHS = {
    "nisan": "尼散月",
    "iyar": "以珥月",
    "sivan": "西弯月",
    "tammuz": "搭模斯月",
    "av": "埃波月",
    "elul": "以禄月",
    "tishrei": "提斯利月",
    "cheshvan": "玛西班月",
    "kislev": "基斯流月",
    "tevet": "提别月",
    "shevat": "细罢特月",
    "adar": "亚达月",
    "adar_2": "第二亚达月",
    "adar_1": "第一亚达月",
}


# zh.wikipedia's titles
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "犹太新年",
    "yom_kippur": "赎罪日",
    "sukkot": "住棚节",
    "shemini_atzeret": "圣会节",
    "simchat_torah": "喜贺妥拉节",
    "shemini_atzeret_simchat_torah": "圣会节 / 喜贺妥拉节",
    "hanukkah": "光明节",
    "tu_bishvat": "犹太植树节",
    "purim": "普珥节",
    "pesach": "逾越节",
    "shavuot": "七七节",
    "tisha_bav": "圣殿被毁日",
}


CLI = {
    "or_two": "{first} 或 {last}",
    "or_more": "{rest} 或 {last}",

    "usage_description": "linecast {version} — 终端里的天气、日照、月亮、星空、潮汐、雷达和地图",
    "section_commands": "命令",
    "section_settings": "设置（单独运行即显示，给出值即保存）",
    "section_housekeeping": "维护",
    "usage_epilog": ("单次运行时，可用参数代替设置：--lang fr、--imperial、--24h、"
                     "--location \"北京\" 或 41.88,-87.63。任何命令加上 --help 即可查看其选项。"),
    "moon_tonight": "{icon} {name}，亮面 {percent}",
    "blurb_weather": "当前天气、当天气温曲线、预报和预警",
    "blurb_sunshine": "太阳划过天空的轨迹，从黎明到黄昏，或全年",
    "blurb_moon": "今晚月亮的样子、月出月落，以及月历",
    "blurb_sky": "你头顶的恒星、行星和银河，如肉眼所见",
    "blurb_tides": "最近潮汐站的潮汐图，没有潮汐站时用全球模型",
    "blurb_radar": "地图上的天气雷达，过去一小时和未来一小时",
    "blurb_maps": "街道地图、晕渲地形和路线",
    "blurb_link": "在 linecast 旁创建 weather、moon 等短命令",
    "blurb_doctor": "文件在哪里、终端支持什么、哪些数据源有响应",
    "blurb_completion": "bash、zsh、fish 或 nushell 的命令补全脚本",
    "blurb_location": "固定地点，代替根据 IP 地址推测的地点",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}：风速单位，不受其他单位影响",
    "blurb_clock": "12 小时制或 24 小时制",
    "blurb_week": "{choices}：月亮月视图中每周的起始日",
    "blurb_dewpoint": "{choices}：在逐小时气温曲线后面用暗线画出露点",
    "blurb_dates": "{choices}，日期所用的历法（波斯语默认 solar-hijri）",
    "blurb_digits": "latin (0-9) 或 native，数字的写法（波斯语默认 native，即 ۰-۹）",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}：月亮所依照的传统历法",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong 及另外十七种，或 none："
                      "星空画哪种文化的星座"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili 或 none："
                    "sunshine 按哪种计时法解读一天"),

    "argparse_usage": "用法：",
    "argparse_options": "选项",
    "argparse_positionals": "位置参数",
    "argparse_heading": "{heading}：",
    "argparse_error": "{prog}: 错误：{message}",

    "help_flag": "显示此帮助信息并退出",
    "version_flag": "显示程序的版本号并退出",
    "debug_flag": "在 stderr 上显示诊断信息",

    "view_epilog": "在实时视图中，按 ? 查看操作键；按 Esc 关闭帮助。",
    "group_units_clock_language": "单位、时钟和语言",
    "group_units_language": "单位和语言",
    "group_clock_language": "时钟和语言",
    "group_language": "语言",
    "group_icons_colors": "图标和颜色",
    "group_output": "输出",
    "group_other": "其他",

    "location_help": "地点，格式为 'lat,lng' 或地名",
    "celsius_help": "摄氏温度，不受其他单位影响",
    "fahrenheit_help": "华氏温度，不受其他单位影响",
    "kn_knots": "kn（节）",
    "wind_units_help": ("{choices}\n风速使用此单位，不受其他单位影响。默认：英制单位时为 mph；"
                        "公制单位时，在天气预报使用 m/s 的语言中为 m/s，否则为 km/h；"
                        "可用 'linecast wind' 保存设置"),
    "clock_24_help": "24 小时制",
    "clock_12_help": "12 小时制",
    "lang_help": ("{codes}；或地区变体：{variants}\nlinecast 使用的语言。默认跟随终端；"
                  "'linecast language' 可保存设置"),
    "icons_help": ("Nerd Font 字形、标准表情符号或纯 Unicode。默认：终端能显示的那种；"
                   "可用 'linecast icons' 保存设置"),
    "classic_colors_help": "使用固定调色板，而不是与终端配色匹配的调色板",
    "print_help": "只输出一次，不进入实时视图",
    "width_help": "渲染宽度，以列数或终端宽度的百分比表示，如 80 或 50%（同时启用 --print）",
    "height_help": "渲染高度，以行数或终端高度的百分比表示，如 24 或 50%（同时启用 --print）",
    "oneline_help": "单行输出，用于状态栏或命令提示符",
    "prose_help": "输出文字预报；与 --oneline 一起使用时接在其后",
    "json_help": "机器可读的 JSON 输出（同时启用 --print）",
    "search_help": "搜索地点后退出",

    "zoom_invalid": "应为大于 0 的度数，实际为 {value}",
    "dimension_invalid": "应为大于 0 的格数或百分比（0 < % <= 100）",
    "wind_units_invalid": "应为 {choices}，实际为 {value}",
    "flags_together": "{first} 不能与 {second} 同时使用",
    "size_flags_together": "--width 和 --height 用于设定视图尺寸，不能与 {flags} 同时使用",
    "view_flag_refused_today": "{flag} 没有 {mode} 输出（{flag} 是一个视图；{mode} 描述的是今天）",
    "view_flag_refused_now": "{flag} 没有 {mode} 输出（{flag} 是一个视图；{mode} 描述的是此刻）",

    "weather_metric_help": "公制单位：摄氏度、km/h（在使用 m/s 的语言中为 m/s）、mm",
    "weather_imperial_help": "英制单位：华氏度、mph、英寸",
    "weather_temp_range_help": ("气温图的刻度：本地的典型年份（climate）、仅本次预报（forecast），"
                                "或 -40 至 50°C（world）。默认：auto，窗口够高时即为 climate"),
    "weather_no_shading_help": "逐小时图后面不画昼夜阴影",
    "weather_dewpoint_help": "在逐小时气温曲线后面用暗线画出露点",
    "weather_year_help": ("以年视图打开：最高气温、最低气温和降水，与过去十年对比"
                          "（v 在预报 / 月 / 年之间切换）"),
    "weather_month_help": "以本月的逐小时气温打开（方向键切换月份；m 在气温 / 偏差之间切换）",
    "weather_month_departure_help": "以本月相对十年逐小时平均值的偏差打开",

    "tides_metric_help": "潮高以米为单位",
    "tides_imperial_help": "潮高以英尺为单位",
    "tides_location_help": "查找离 'lat,lng' 或某个地名最近的潮汐站，而不是离你所在位置最近的",
    "tides_station_help": "潮汐站 ID 或名称（任何数据源）",
    "tides_search_help": "搜索潮汐站后退出；不给查询词时等同于 --nearby",
    "tides_nearby_help": "列出最近的潮汐站后退出",
    "tides_month_help": "以月视图打开：每天的潮汐占一行（v 在各视图之间切换）",
    "tides_year_help": ("以年视图打开：每天的预报潮差和实测极值（如有）；"
                        "需要提供全年预报的数据源"),
    "tides_makeup_help": ("以构成视图打开：一个月、一年和月亮长周期中牵动潮汐的因素；"
                          "需要提供全年预报的数据源"),

    "sunshine_no_text_help": "隐藏辅助文字，保留地点和时钟（t 切换）",
    "sunshine_year_help": "以年视图打开：一年中每天一列，显示白昼和夜空（v 在两个视图之间切换）",
    "sunshine_dst_help": ("在年视图中把时钟调整画成台阶，每天按各自的 UTC 偏移"
                          "（默认：全年按今天的偏移）"),
    "sunshine_hours_help": ("{choices}\n按某种传统的计时法解读一天。按特定惯例或学派计算的礼拜时间"
                            "（如 islamic-mwl）列在 'linecast hours --help' 中。"
                            "默认用你的语言的计时法（如有）；'linecast hours' 可保存设置"),

    "moon_no_text_help": "隐藏月面视图的文字（t 切换；月历不受影响）",
    "moon_month_help": "以月视图打开：本月月相的日历（v 在两个视图之间切换）",
    "moon_calendar_help": ("{choices}\n加入一种传统历法及其节日，或 Old Farmer's Almanac。"
                           "默认：你的语言自有的历法（如有）；可用 'linecast calendar' 保存设置"),
    "moon_week_start_help": ("月视图中每周的第一天。默认：你所在国家的日历通常用的那天；"
                             "可用 'linecast week' 保存设置"),

    "sky_facing_help": ("朝哪个方向看：罗盘方位（N、NE、E 等）或以度为单位的方位角"
                        "（默认：月亮在天上时朝向月亮，否则朝向一颗亮行星，再否则朝南）"),
    "sky_at_help": "按名称或星表编号打开某个天体（织女一、木星、猎户座、M31），并缩放到合适大小",
    "sky_fov_help": "屏幕横向显示的天空度数，6 到 236（默认 110；实时视图中用 + 和 - 缩放）",
    "sky_culture_help": ("{choices}\n用另一种文化的星座和星名代替 IAU 的；c 可实时切换。"
                         "默认：你的语言自有的星空（如有）；可用 'linecast culture' 保存设置"),

    "radar_metric_help": "公制单位：摄氏度、km/h（在使用 m/s 的语言中为 m/s）、公里",
    "radar_imperial_help": "英制单位：华氏度、mph、英里",
    "radar_zoom_help": "从上到下显示的纬度范围，以度为单位（默认 6）",
    "radar_theme_help": ("{choices}\n画雨雪所用的色阶；t 可实时选择。"
                         "默认：terminal，即由终端自身调色板生成的色阶"),
    "radar_layer_help": ("{choices}\n地图显示的内容：雷达探测到的雨雪，或逐小时的卫星云图拼图；"
                         "S 可实时切换。默认：radar"),
    "radar_layers_help": ("{choices}\n叠加的内容：以色调表示气温，以箭头表示风；1 和 2 可实时开关。"
                          "默认：都不叠加"),
    "radar_source_help": ("librewxr, rainviewer 或 iem（NEXRAD，仅限美国）：雷达图只用这一个数据源，"
                          "而不是为该地点选定的数据源，以便比较各数据源的显示"),

    "maps_metric_help": "公制单位：公里和米",
    "maps_imperial_help": "英制单位：英里和英尺",
    "maps_no_text_help": "隐藏页眉和页脚（t 切换；f 控制标签）",
    "maps_zoom_help": "从上到下显示的纬度范围，以度为单位（街道视图默认 0.05，地形视图默认 4）",
    "maps_view_help": ("street 为街道地图，terrain 为地形晕渲，now 为带昼夜和云层、"
                       "缓慢旋转的地形地球仪，隐藏文字和标签（t、f、空格 切换）。默认：street"),
    "maps_to_help": "从起点到某个地点或 'lat,lng' 的路线",
    "maps_from_help": "从某个地点或 'lat,lng' 出发的路线（默认：你的位置）",
    "maps_profile_help": "{choices}：路线的出行方式（默认 car）",

    "completion_description": "输出该 shell 的补全脚本，涵盖所有命令、参数和短命令",
    "completion_epilog": ("Bash 和 zsh：source <(linecast completion bash)。Fish：linecast "
                          "completion fish | source。Nushell：把脚本保存在 "
                          "~/.config/nushell/completions 下，并在 config.nu 中 `use` 它；"
                          "它涵盖届时 `linecast link` 已创建的短命令。"),
    "completion_shell_help": "bash, zsh, fish 或 nu (nushell)",
    "completion_unknown_shell": "linecast completion: 未知的 shell '{shell}'",
    "completion_shells": "应为以下之一：{shells}",

    "link_description": "创建（或删除）指向 linecast 的短命令链接",
    "link_dir_help": "链接放在哪里（默认：与 linecast 放在一起）",
    "link_remove_help": "删除此命令创建的链接",
    "link_in": "在 {directory} 中：",
    "link_linked": "{name}: 已链接到 linecast",
    "link_copied": "{name}: 已复制自 linecast",
    "link_kept": "已链接：{names}",
    "link_refused": ("{name}: 此处已安装了别的程序，未改动"
                     "（可改用 alias {name}='linecast {name}'）"),
    "link_not_on_path": "{directory} 不在你的 PATH 中。",
    "link_removed": "已删除：{names}",
    "link_none_removed": "没有可删除的链接",
    "link_not_ours": "{name}: 不是指向 linecast 的链接，未改动",
    "link_no_binary": ("linecast link 需要已安装的 linecast 可执行文件；请以 `linecast link` "
                       "运行，而不是通过 python -m 运行。"),
    "link_not_a_directory": "{directory} 不是目录。",
    "link_cannot_write": ("无法写入 {directory}：{reason}。--dir 可把链接放到你自己的、"
                          "位于 PATH 中的目录里，例如 ~/.local/bin。"),

    "unknown_command": "linecast: 未知命令 '{command}'",
    "did_you_mean": "你是不是想用 '{command}'？",
    "run_help": "运行 'linecast --help' 查看用法。",
    "place_not_found": "没有与 \"{query}\" 匹配的地点。",
    "place_off_planet": "\"{query}\" 不在地球上：纬度范围为 -90 到 90，经度范围为 -180 到 180。",
    "search_failed": "搜索失败：{error}",
    "location_unknown": "无法确定位置。",
    "weather_unavailable": "无法获取天气数据。",
    "search_usage_flag": "用法：{prog} --location LAT,LNG",
    "search_usage_or": "  或：linecast location set LAT,LNG",
    "search_usage": "用法：linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: 无效的出行方式 '{profile}'，请选择 {choices}",
    "maps_geocoder_unreachable": "maps: 无法连接地理编码服务来查找 {flag}",
    "radar_unknown_theme": "未知的雷达主题 \"{theme}\"。可用主题：{themes}。",
    "radar_unknown_layers": "\"{layers}\" 中有未知的雷达图层。可用图层：temp, wind。",
    "radar_unknown_layer": "未知的雷达图层。可用图层：radar, satellite。",
    "radar_unknown_source": "未知的雷达数据源。可用数据源：librewxr, rainviewer, iem。",
    "sky_not_a_direction": "不是方向：{text}",
    "sky_not_found": "天空中没有名为 {name} 的天体",
    "sky_not_found_near": "天空中没有名为 {name} 的天体；你是不是想找“{near}”？",
    "tides_no_station_matching": ("没有与 \"{query}\" 匹配的潮汐站。试试用 "
                                  "`linecast tides --nearby` 列出最近的潮汐站。"),
    "tides_location_unknown": "无法确定位置，因此无法查找潮汐站。",
    "tides_no_station": "100 海里内没有潮汐站，全球潮汐模型也未覆盖此处（是否在内陆？）。",
    "tides_no_station_try": ("试试用 `linecast tides --nearby` 列出最近的潮汐站，"
                             "或用 `linecast tides --station <id or name>`。"),
    "tides_tidecheck_hint": ("如需覆盖更多潮汐站，请设置 LINECAST_TIDECHECK_KEY"
                             "（可在 tidecheck.com 免费获取）。"),
    "tides_view_unavailable": "{flag} 不适用于 {station}：此数据源没有全年预报；试试 --month",
    "tides_nearest": "最近的潮汐站：",
    "tides_more_stations": "……另有 {n} 个",
    "tides_station_hint": "用 `linecast tides --station <id or name>` 查看其中一个。",
    "tidecheck_used": "TideCheck：今天（UTC）已用 {used} 次免费请求，共 {limit} 次",
    "tidecheck_spent": "TideCheck：今天（UTC）{limit} 次免费请求已全部用完；重置前只能使用缓存结果",
    "tidecheck_sent": "TideCheck：今天（UTC）已发送 {used} 次请求",

    "doctor_description": "显示 linecast 把文件放在哪里、它对终端的了解，以及哪些数据源有响应",
    "doctor_offline_help": "跳过对数据源的探测",
    "doctor_json_help": "以一个 JSON 对象输出同样的报告，供错误报告使用",

    "setting_fixed": "已固定",
    "setting_overridden": "保存的设置（{saved}）被 {source} 覆盖。",
    "setting_run_to_fix": "运行 {commands} 即可固定设置。",
    "setting_run_to_fix_one": "运行 {commands} 即可固定其中一种。",
    "setting_run_auto_default": "运行 '{command}' 恢复默认。",
    "setting_run_auto_again": "运行 '{command}' 重新跟随语言。",
    "setting_run_auto_instead": "运行 '{command}' 改为跟随语言。",
    "setting_help_show": "显示当前的 {name} 设置（默认）",
    "setting_help_auto_language": "清除保存的设置，跟随语言",
    "config_unsaved": "无法把设置保存到 {path}：{reason}",
    "config_unreadable": "无法读取该文件（{error}）；请修复或删除后重试",
    "config_not_object": "该文件不是一个 JSON 对象；请修复或删除后重试",

    "location_description": "显示或设置一个固定地点，代替 IP 地理定位",
    "location_help_set": "保存一个固定地点",
    "location_help_place": "地名或 'lat,lng'",
    "location_help_auto": "清除固定地点，改用 IP 地理定位",
    "location_help_search": "列出与查询词匹配的地点",
    "location_help_query": "地名的一部分",
    "location_auto_tag": "auto（IP 地理定位）",
    "location_run_auto": "运行 'linecast location auto' 恢复 IP 地理定位。",
    "location_set": "地点已设为 {label}（{latlng}）",
    "location_auto": "地点已设为 auto（IP 地理定位）",

    "language_description": "显示或设置 linecast 使用的语言",
    "language_help_action": "显示当前语言（默认）、保存一个语言代码，或用 auto 跟随终端的语言",
    "language_epilog": ("语言：{codes}；地区变体：{variants}。其他两字母的代码留给以该语言发布内容的"
                        "数据源（例如印度的预警），其余部分仍用英语。区域设置的名称也可以用："
                        "zh-TW 即 zh-Hant，pt_BR 即 pt。"),
    "language_invalid": "'{value}' 不是语言代码；请从以下代码中选择：{codes}",
    "language_unspoken": "linecast 不支持该语言，因此除数据源提供的内容外均为英语",
    "language_default": "默认",
    "language_pick": "运行 'linecast language <code>' 从以下语言中选择一种：",
    "language_variants": "或地区变体：",
    "language_run_auto": "运行 'linecast language auto' 跟随终端的语言。",
    "language_set": "语言已设为 {code}（{name}）",
    "language_auto_locale": "语言已设为 auto（{code} {name}，来自 {source}）",
    "language_auto_english": "语言已设为 auto（英语）",

    "units_description": "显示或设置首选的计量单位",
    "units_help_metric": "所有地方都用摄氏度、km/h（部分语言为 m/s）、mm 和米",
    "units_help_imperial": "所有地方都用华氏度、mph、英寸和英尺",
    "units_help_auto": "清除保存的单位，使用你所在国家的单位",
    "units_auto_unknown": "auto: 国家未知，因此用 metric",
    "units_set_metric": "单位已设为 metric（摄氏度、km/h 或 m/s、mm、米）",
    "units_set_imperial": "单位已设为 imperial（华氏度、mph、英寸、英尺）",
    "units_auto": "单位已设为 auto（公制；在美国为英制）",

    "wind_description": "显示或设置天气和雷达中的风速单位",
    "wind_help_kmh": "公里每小时，不受其他单位影响",
    "wind_help_ms": "米每秒，不受其他单位影响",
    "wind_help_mph": "英里每小时，不受其他单位影响",
    "wind_help_kn": "节，不受其他单位影响",
    "wind_help_auto": "清除保存的风速单位，跟随单位和语言",
    "wind_auto_tag": "auto: {units} 单位，{code}",
    "wind_set": "风速单位已设为 {unit}",
    "wind_auto": "风速单位已设为 auto（跟随单位和语言）",

    "clock_description": "显示或设置首选的时钟格式（12 小时制或 24 小时制）",
    "clock_help_12": "所有地方都用 12 小时制",
    "clock_help_24": "所有地方都用 24 小时制",
    "clock_help_auto": "清除保存的时钟格式，使用你所在国家的格式",
    "clock_value": "{n} 小时制",
    "clock_auto_unknown": "auto: 国家未知，因此用 24 小时制",
    "clock_set": "时钟已设为 {n} 小时制",
    "clock_auto": "时钟已设为 auto（跟随国家）",

    "week_description": "显示或设置月亮的月视图中每周的起始日",
    "week_help_monday": "所有地方都以星期一为一周的开始",
    "week_help_sunday": "所有地方都以星期日为一周的开始",
    "week_help_saturday": "所有地方都以星期六为一周的开始",
    "week_help_auto": "清除保存的起始日，使用你所在国家的习惯",
    "week_auto_unknown": "auto: 国家未知，因此用 monday",
    "week_set": "每周起始日已设为 {week}",
    "week_auto": "每周起始日已设为 auto（跟随国家）",

    "dewpoint_description": "显示或设置逐小时图上是否画露点线",
    "dewpoint_help_off": "逐小时图上不画露点线",
    "dewpoint_help_on": "在逐小时气温曲线后面用暗线画出露点",
    "dewpoint_help_auto": "清除保存的设置（默认为 off）",
    "dewpoint_set": "露点线已设为 {value}",
    "dewpoint_auto": "露点线已设为 auto（默认为 off）",

    "dates_description": "显示或设置日期所用的历法",
    "dates_help_gregorian": "所有语言都用公历日期",
    "dates_help_solar_hijri": "所有语言都用伊朗历（伊朗的民用历法）日期",
    "dates_auto_tag": "auto: 使用 --lang fa 时为 solar-hijri，否则为 gregorian",
    "dates_set": "所有语言的日期已设为 {choice} 历法",
    "dates_auto": "日期已设为 auto（使用 --lang fa 时为 solar-hijri，否则为 gregorian）",

    "digits_description": "显示或设置数字的写法",
    "digits_help_latin": "所有语言都用 0-9",
    "digits_help_native": "语言自有的数字（波斯语为 ۰-۹）；没有自有数字的语言不受影响",
    "digits_auto_tag": "auto: 语言有自有数字时用自有数字，否则用 0-9",
    "digits_set_latin": "所有语言的数字已设为 0-9",
    "digits_set_native": "数字已设为各语言自有的数字（如有）",
    "digits_auto": "数字已设为 auto（语言有自有数字时用自有数字，否则用 0-9）",

    "icons_description": "显示或设置首选的图标集",
    "icons_help_nerd": "所有地方都用 Nerd Font 字形（你的字体须为 Nerd Font）",
    "icons_help_emoji": "所有地方都用标准表情符号",
    "icons_help_plain": "所有地方都用纯 Unicode",
    "icons_help_auto": "清除保存的图标集，根据终端检测",
    "icons_detected": "根据终端检测；通过管道输出时总是 plain。",
    "icons_set_nerd": "图标已设为 nerd（Nerd Font 字形）",
    "icons_set_emoji": "图标已设为 emoji（标准表情符号）",
    "icons_set_plain": "图标已设为 plain（纯 Unicode）",
    "icons_auto": "图标已设为 auto（根据终端检测）",

    "calendar_description": "显示或设置月亮所依照的传统历法",
    "calendar_help_chinese": "农历 — 以 UTC+8 的朔日定月",
    "calendar_help_japanese": "旧暦 — 规则相同，以 UTC+9 计算",
    "calendar_help_korean": "음력 — 规则相同，以 UTC+9 计算",
    "calendar_help_vietnamese": "âm lịch — 规则相同，以 UTC+7 计算",
    "calendar_help_thai": "จันทรคติไทย — 按 Suriyayart 算法推算，含 วันพระ 和节日",
    "calendar_help_hawaiian": "Kaulana Mahina — 从夏威夷上空首次可见蛾眉月时起数夜",
    "calendar_help_samoan": "美属萨摩亚 — 从帕果帕果上空首次可见蛾眉月时起数夜",
    "calendar_help_chamorro": "关岛 — 从阿加尼亚上空首次可见蛾眉月时起数夜",
    "calendar_help_refaluwasch": "北马里亚纳群岛 — 同样的夜，查莫罗语和加罗林语名称并列",
    "calendar_help_islamic": ("乌姆古拉历 — 按沙特阿拉伯官方规则推算的伊斯兰历日期，"
                              "含斋月、开斋节、古尔邦节及其他节日"),
    "calendar_help_hebrew": "希伯来历 — 按固定历法推算日期，含犹太新年、逾越节及其他节日",
    "calendar_help_icelandic": ("Misseristal — 古冰岛历的夏季和冬季各周、从 Harpa 到 "
                                "Einmánuður 的月份，以及有名称的日子和月亮"),
    "calendar_help_almanac": "Old Farmer's Almanac — 按月亮安排园艺，以及日月时段",
    "calendar_help_none": "不显示历法信息，不论使用何种语言",
    "calendar_help_auto": "清除保存的历法，跟随语言",
    "calendar_natural": ("--lang zh 时为 chinese，ja 时为 japanese，ko 时为 korean，"
                         "vi 时为 vietnamese，th 时为 thai，fa、ar 或 ur 时为 islamic，"
                         "he 时为 hebrew，is 时为 icelandic；其他为 none"),
    "calendar_set_none": "已关闭历法；月亮面板只保留月相信息",
    "calendar_set_lunisolar": ("历法已设为 {choice}：在所有语言中，月亮视图都显示其阴历日期、"
                               "节气和下一个节日"),
    "calendar_set_hawaiian": ("历法已设为 {choice}：在所有语言中，月亮视图都为每夜命名，"
                              "显示 pō mahina、所属的 anahulu 及其建议"),
    "calendar_set_samoan": ("历法已设为 {choice}：在所有语言中，月亮视图都按美属萨摩亚阴历"
                            "为每夜命名，从 Masina Fou 到 Masina Maunā"),
    "calendar_set_chamorro": ("历法已设为 {choice}：在所有语言中，月亮视图都按关岛阴历为每夜命名，"
                              "从 Sinahen Håcha 到 Sinahi"),
    "calendar_set_refaluwasch": ("历法已设为 {choice}：在所有语言中，月亮视图都按北马里亚纳群岛"
                                 "阴历为每夜命名，查莫罗语名称旁附上加罗林语名称"),
    "calendar_set_islamic": ("历法已设为 {choice}：在所有语言中，月亮视图都显示乌姆古拉历的"
                             "伊斯兰历日期、下个月和下一个节日"),
    "calendar_set_hebrew": ("历法已设为 {choice}：在所有语言中，月亮视图都显示希伯来历日期、"
                            "下个月和下一个节日"),
    "calendar_set_icelandic": ("历法已设为 {choice}：在所有语言中，月亮视图都显示古冰岛历的"
                               "夏季或冬季第几周、月份，以及有名称的日子和月亮"),
    "calendar_set_thai": ("历法已设为 {choice}：在所有语言中，月亮视图都显示其阴历日期、"
                          "下一个 วันพระ 和下一个节日"),
    "calendar_set_almanac": ("历法已设为 {choice}：在所有语言中，月亮视图都显示 Old Farmer's "
                             "Almanac 的园艺规则和当天的日月时段"),
    "calendar_auto": ("历法已设为 auto（--lang zh 时为 chinese，ja 时为 japanese，"
                      "ko 时为 korean，vi 时为 vietnamese，th 时为 thai，fa、ar 或 ur 时为 islamic，"
                      "he 时为 hebrew，is 时为 icelandic；其他为 none）"),

    "hours_description": "显示或设置 sunshine 解读一天所用的计时法",
    "hours_help_halachic": "按 Gr\"a 计算的 zmanim：日出到日落分为十二份，并标出当天的各个时刻",
    "hours_help_halachic_mga": "按 Magen Avraham 计算的 zmanim：从 alot 到 tzeit，即日出日落前后各七十二分钟",
    "hours_help_roman": "白天十二个 horae，夜间四个 vigiliae",
    "hours_help_japanese": "不定時法 — 白天六刻、夜间六刻，按江户时代的钟声",
    "hours_help_islamic": "礼拜时间，从晨礼到宵礼，按所在国家的惯例，以及斋月的斋戒",
    "hours_help_islamic_hanafi": "同上，晡礼按哈乃斐派",
    "hours_help_islamic_shafii": "同上，晡礼按沙斐仪派",
    "hours_help_method": "{name} 的惯例",
    "hours_help_swahili": "斯瓦希里时间：saa 1 asubuhi 为早上七点，saa 1 usiku 为晚上七点",
    "hours_help_none": "不用传统计时法，不论使用何种语言",
    "hours_help_auto": "清除保存的计时法，跟随语言",
    "hours_natural": "--lang sw 时为 swahili，否则为 none",
    "hours_run_to_choose": "运行 {commands} 即可选用一种计时法。",
    "hours_run_auto": "运行 '{command}' 清除此设置。",
    "hours_set_none": "已关闭传统计时法；sunshine 保留民用时钟",
    "hours_set_halachic": ("计时法已设为 {choice}：sunshine 按 Gr\"a 的 zmanim 解读一天："
                           "从日出到日落共十二小时，以及当天从 alot 到 tzeit 的各个时刻"),
    "hours_set_halachic_mga": ("计时法已设为 {choice}：sunshine 按 Magen Avraham 的 zmanim 解读一天："
                               "从 alot 到 tzeit 共十二小时，即太阳出没前后各七十二分钟"),
    "hours_set_roman": ("计时法已设为 {choice}：sunshine 按白天的十二个 horae 和夜间的"
                        "四个 vigiliae 解读一天"),
    "hours_set_japanese": ("计时法已设为 {choice}：sunshine 按江户时代钟声所报的昼夜各六刻"
                           "（明六至暮六）解读一天"),
    "hours_set_islamic": ("计时法已设为 {choice}：sunshine 按礼拜时间解读一天，从晨礼到宵礼，"
                          "按所在国家的惯例，以及斋月的斋戒"),
    "hours_set_swahili": ("计时法已设为 {choice}：sunshine 按斯瓦希里时间解读一天：从早上六点起"
                          "十二小时，从晚上六点起十二小时，saa 1 asubuhi 为七点"),
    "hours_set_islamic_hanafi": ("计时法已设为 {choice}：sunshine 按礼拜时间解读一天，"
                                 "晡礼按哈乃斐派较晚的时间"),
    "hours_set_islamic_shafii": ("计时法已设为 {choice}：sunshine 按礼拜时间解读一天，"
                                 "晡礼按沙斐仪派，不论所在国家"),
    "hours_set_method": ("计时法已设为 {choice}：sunshine 按 {name} 的惯例计算的礼拜时间解读一天，"
                         "不论所在国家"),
    "hours_auto": "计时法已设为 auto（--lang sw 时为 swahili，否则为 none）",

    "culture_description": "显示或设置 sky 命令所画的星空文化：用谁的星座和星名",
    "culture_help_none": "IAU 星空，不论使用何种语言",
    "culture_help_auto": "清除保存的星空文化，跟随语言",
    "culture_natural": "--lang zh 时为 chinese；否则为 IAU 星空",
    "culture_run_to_fix": "运行 'linecast culture NAME' 即可固定一种；'linecast culture --help' 会列出全部。",
    "culture_set_none": "已关闭星空文化；星空保留 IAU 星座和名称",
    "culture_set": "星空文化已设为 {choice}：在所有语言中，星空都画{title}的星座和星名",
    "culture_auto": "星空文化已设为 auto（--lang zh 时为 chinese；否则为 IAU 星空）",
}


DOCTOR = {
    "paths": "路径",
    "terminal": "终端",
    "preferences": "偏好设置",
    "environment": "环境变量",
    "providers": "数据源",
    "version": "版本",
    "platform": "平台",
    "install": "安装",
    "settings": "设置",
    "cache": "缓存",
    "map_tiles": "地图瓦片",
    "color": "颜色",
    "size": "尺寸",
    "icons": "图标",
    "glyph_check": "字形检查",
    "glyph_width": "字形宽度",
    "theme": "主题",
    "right_to_left": "从右到左",
    "script_check": "文字检查",
    "units": "单位",
    "wind": "风速",
    "clock": "时钟",
    "dewpoint": "露点",
    "week": "一周起始",
    "dates": "日期",
    "digits": "数字",
    "location": "地点",
    "language": "语言",
    "calendar": "历法",
    "culture": "星空文化",
    "hours": "计时法",
    "install_temporary": "临时（get.sh）；运行 `pip install linecast` 即可保留",
    "settings_exists": "已存在，含 {keys}",
    "settings_ignored": "{name}（已忽略）",
    "settings_no_keys": "无设置项",
    "not_created": "尚未创建",
    "cache_exists": "已存在，{count} 个文件，{size}",
    "more_than": "超过 {count}",
    "cache_writable": "可写",
    "cache_not_writable": "不可写（{reason}）",
    "map_tiles_size": "其中 {size}（上限 {cap}，启动 maps 时清理）",
    "cache_legacy": "旧位置；删除它之后由 ~/Library/Caches/linecast 接替",
    "size_unknown": "未知（不是终端）",
    "unset": "未设置",
    "set": "已设置",
    "not_tty": "stdout 不是 tty",
    "theme_classic": "固定调色板（--classic-colors）",
    "theme_probed": "终端调色板（已探测）",
    "theme_not_tty": "固定调色板（未探测：stdout 不是 tty）",
    "theme_no_answer": "固定调色板（终端未响应探测）",
    "theme_tmux": "在 {name} 中；转发终端调色板需要 tmux 3.6 或更高版本",
    "icons_nerd": "nerd font（此终端自带这些字形）",
    "icons_emoji": "emoji（交互式终端；如果你的字体是 Nerd Font，请运行 'linecast icons nerd'）",
    "icons_plain_not_tty": "plain（stdout 不是 tty）",
    "icons_plain_console": "plain（不确定此控制台能否显示 emoji；可用 'linecast icons' 选择图标集）",
    "glyphs_measured": "由此终端实测",
    "glyphs_assumed": "推定值；终端未响应探测",
    "bidi_off": "不重排（LINECAST_BIDI=off）",
    "bidi_terminal_set": "由终端（LINECAST_BIDI=terminal）为 linecast 排好的每段文字排序并连接字母",
    "bidi_terminal_known": "由 {terminal} 为 linecast 排好的每段文字排序并连接字母",
    "bidi_misplaces": ("{terminal} 会把从右到左文字后面的内容画得太靠右，linecast 无法纠正："
                       "要显示波斯语、阿拉伯语或希伯来语，请换用其他终端"),
    "bidi_reads_backwards": ("如果波斯语、阿拉伯语或希伯来语显示成倒序，说明终端自身的双向文字渲染已关闭："
                             "请设置 LINECAST_BIDI=linecast"),
    "bidi_linecast": "由 linecast 排序并连接字母，并要求终端按原样绘制",
    "bidi_tmux": "在 tmux 中，只有设置了 'set -g allow-passthrough on'，此请求才能到达外层终端",
    "tides_units": "潮汐 {units}（{source}）",
    # The full-width semicolon, as the rows' own commas are full-width
    "joiner": "；",
    "location_auto": "auto（IP 地理定位）",
    "nothing_set": "未设置任何变量",
    "providers_skipped": "已跳过（--offline）",
}
