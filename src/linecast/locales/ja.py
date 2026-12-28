"""Japanese.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "日本語"


SETTINGS = {
    # kanji and kana: さいたま市 and ファミリーマート are read as they
    # are, not as Saitama-shi
    "script": ("CJK", "HIRAGANA", "KATAKANA", "HALFWIDTH"),
    "capitals": False,
    "numeric_month_axis": True,
    "absolute_seasons": True,
    "metric_wind": "m/s",
    "calendar": "japanese",
}


DAY_NAMES = ["月", "火", "水", "木", "金", "土", "日"]


FULL_DAY_NAMES = ["月曜日", "火曜日", "水曜日", "木曜日", "金曜日", "土曜日", "日曜日"]


# ja.wikipedia「イラン暦」の表記
SOLAR_HIJRI_MONTHS = {
    "farvardin": "ファルヴァルディーン",
    "ordibehesht": "オルディーベヘシュト",
    "khordad": "ホルダード",
    "tir": "ティール",
    "mordad": "モルダード",
    "shahrivar": "シャハリーヴァル",
    "mehr": "メフル",
    "aban": "アーバーン",
    "azar": "アーザル",
    "dey": "デイ",
    "bahman": "バフマン",
    "esfand": "エスファンド",
}


MONTH_DAY = "{mnum}月{day}日"


MOON_PHASES = ["新月", "三日月", "上弦", "十三夜",
               "満月", "寝待月", "下弦", "有明月"]


HELP = {
    "settings": "設定",
    "save_settings": "変更を保存",
    "unsaved": "未保存",
    "saved": "保存済み",
    "settings_saved": "既定として保存しました。",
    "hint_colors": "配色",
    "hint_mode": "モード",
    "hint_view": "表示を切り替え",
    "weather_views": "予報 / 月表示 / 年表示",
    "month_colors": "気温 / 平均からの偏差",
    "history_refresh": "時間別の履歴を更新",
    "hint_help": "ヘルプ",
    "key_wheel": "ホイール",
    "key_space": "スペース",
    "key_hover": "ホバー",
    "key_click": "クリック",
    "key_drag": "ドラッグ",
    "key_enter": "Enter",
    "forecast": "予報を移動",
    "now": "現在に戻る",
    "alert": "警報を読む",
    "radar_hover": "警報・気温・風を読む",
    "browser": "警報をブラウザで開く",
    "refresh": "予報を更新",
    "time30": "時刻を30分移動",
    "time15": "時刻を15分移動",
    "year": "日表示 / 年表示",
    "bar_colors": "棒の色",
    "sun_times": "日の出・日の入り時刻",
    "turn_moon": "月を回す",
    "hide_text": "文字を隠す / 表示",
    "calendar": "月面 / カレンダー",
    "months": "月を移動",
    "years": "年を移動",
    "days": "日を移動",
    "ends": "最初 / 最後",
    "tide_views": "日表示 / 月表示 / 年表示 / 内訳表示",
    "tide_views_no_year": "日表示 / 月表示",
    "tide_times": "その時刻の潮位",
    "moon_times": "月相と月の出・月の入り",
    "day": "その日の月面を開く",
    "look": "見回す",
    "target": "天体へ移動・再度押すと出の時刻へ",
    "figures": "星座の線 / 名前",
    "cultures": "星空の文化",
    "calendars": "伝統的な暦",
    "play_time": "時間再生：毎秒1時間 / 1日 / 1週",
    "compass": "北・北東・東・南東・南・南西・西・北西",
    "zenith": "真上を見る",
    "moon": "月が出ていれば月の方向へ",
    "frames": "コマ送りと一時停止",
    "play": "再生 / 一時停止（現在に戻る）",
    "temperature": "気温レイヤー",
    "wind": "風レイヤー",
    "alerts": "警報レイヤー",
    "theme": "テーマを選ぶ",
    "satellite": "レーダー / 衛星",
    "help_title": "キー",
    "help_close": "esc 閉じる",
    "help_pan": "移動",
    "help_hover": "名称を表示",
    "help_zoom": "拡大縮小",
    "help_search": "検索",
    "help_keys": "このリスト",
    "help_quit": "終了",
}


WEATHER = {
    "month_temperature": "1時間ごとの気温",
    "month_departure": "{span}年の時間別平均からの偏差",
    "month_from_average": "平均との差 {value}",
    "month_at_average": "平均",
    "month_estimate": "直近のモデル推定値",
    "month_repeat": "重複する時刻：2つの値の平均",
    "month_small": "この表示には最低{cols}列、{rows}行が必要です。",
    "month_loading": "時間別の履歴を読み込み中…",
    "month_unavailable": "時間別の履歴を取得できません。",
    "month_partial": "時間別の履歴の一部を取得できません。",
    "month_average": "平均：過去10年の前後7日以内における同じ時刻の値。",
    "month_rows": "高さが足りない端末では1行に2日を表示。ホバーで両日を確認できます。",
    "month_missing": "欠測時間は空白のまま、重複する時刻は平均値を表示します。",
    "month_extremes": "右の列：各行の時間別データの最低値と最高値。",
    "day_of_month": "{d}日",
    "today": "今日",
    "today_short": "今日",
    "forecast_stale": "この予報は{day}のものです。新しい予報を取得できませんでした。",
    "forecast_stale_at": "この予報は{day}のものです。{time}に新しい予報を取得できませんでした。",
    "forecast_fetching": "新しい予報を取得中…",
    "loading": "読み込み中",
    "alerts_unavailable": "警報を取得できませんでした。",
    "alerts_stale": "警報は{when}時点のものです。新しい情報を取得できませんでした。",
    "retry_run": "もう一度実行して再試行してください。",
    "retry_key": "r を押して再試行してください。",
    "credit_forecast": "気象データ提供：{source}",
    "credit_alerts": "警報：{source}",
    "credit_current": "現在の天気：{source}",
    "credit_observed": "{time}観測：{place}（{distance}先）",
    "metric_unit_sep": "",
    "unit_kn": "ノット",
    "feels": "体感",
    "wind": "風",
    "gusts": "突風",
    "humidity": "湿度",
    "chance": "降水確率 {p}",
    "chance_of": "降水確率 {p}",
    "cloud": "雲量 {p}",
    "heaviest_around": "{time}頃に最も強い",
    "amount_between": "{a}〜{b}に{amount}",
    "amount_all_day": "一日を通して{amount}",
    "dew_pt": "露点",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "インチ",
    "until": "{time}まで",
    # Sentence punctuation for the prose lines
    "sentence_end": "。",
    "sentence_join": "。",
    # Feels-like line
    "feels_humid": "湿度が高く、体感温度は高めです",
    "feels_sun": "日差しがあり、体感温度は高めです",
    "feels_wind": "風があり、体感温度は低めです",
    "feels_dry": "空気が乾燥していて、体感温度は低めです",
    # Comparative line
    "degrees": "{n}度",
    "same_temp": "{ref_day}と同じくらいでしょう",
    "bit_warmer": "{ref_day}よりやや高いでしょう",
    "bit_cooler": "{ref_day}よりやや低いでしょう",
    "warmer": "{ref_day}より高いでしょう",
    "cooler": "{ref_day}より低いでしょう",
    "much_warmer": "{ref_day}よりかなり高いでしょう",
    "much_cooler": "{ref_day}よりかなり低いでしょう",
    "warmer_by": "{ref_day}より{diff}高いでしょう",
    "cooler_by": "{ref_day}より{diff}低いでしょう",
    "today_subj": "今日の最高気温",
    "tomorrow_subj": "明日の最高気温",
    "yesterday": "昨日",
    "today_ref": "今日",
    "will_be": "{subject}は{comparison}",
    "will_be_then": "最高気温は{comparison}",
    "high_up_to": "{time}は気温が{temp}まで上がる見込みです",
    "high_only_up_to": "{time}は気温が{temp}までしか上がらない見込みです",
    "highs_warmer": "{day}気温が上がるでしょう",
    "highs_cooler": "{day}気温が下がるでしょう",
    "highs_much_warmer": "{day}気温がかなり上がるでしょう",
    "highs_much_cooler": "{day}気温がかなり下がるでしょう",
    "highs_then_cooler": "{change}。{then}再び下がるでしょう",
    "highs_then_warmer": "{change}。{then}再び上がるでしょう",
    # Precipitation line
    "ending": "{desc}は{time}やむでしょう",
    "continuing": "{desc}は一日中続くでしょう",
    "ending_becoming": "{desc}は{peak_time}{peak}に変わり、{time}やむでしょう",
    "continuing_becoming": "{desc}は{peak_time}{peak}に変わり、一日中続くでしょう",
    "starting": "{time}{desc}となる見込みです",
    "starting_becoming": "{time}{desc}、{peak_time}{peak}となる見込みです",
    "starting_chance": "{time}{desc}になる可能性があります",
    "starting_chance_becoming": "{time}{desc}、{peak_time}{peak}となる可能性があります",
    "starting_sure": "{time}{desc}になるでしょう",
    "starting_sure_becoming": "{time}{desc}、{peak_time}{peak}となるでしょう",
    "continuing_night": "{desc}は一晩中続くでしょう",
    "continuing_night_becoming": "{desc}は{peak_time}{peak}に変わり、一晩中続くでしょう",
    # The same rain, harder: "雨が強まり", where "becoming" would say
    # "雨が強い雨となり".  The "_becoming" forms keep a turn to another
    # kind, drizzle to rain or rain to snow.
    "ending_heavier": "{desc}は{peak_time}強まり、{time}やむでしょう",
    "continuing_heavier": "{desc}は{peak_time}強まり、一日中続くでしょう",
    "starting_heavier": "{time}{desc}になり、{peak_time}強まる見込みです",
    "starting_chance_heavier": "{time}{desc}になり、{peak_time}強まる可能性があります",
    "starting_sure_heavier": "{time}{desc}になり、{peak_time}強まるでしょう",
    "continuing_night_heavier": "{desc}は{peak_time}強まり、一晩中続くでしょう",
    "more_later": "{time}は再び{desc}となる見込みです",
    # 時間帯で言う本降りは「となる」: 「17時から20時にかけて雨となるでしょう」
    "starting_sure_span": "{time}{desc}となるでしょう",
    # やむ時刻は文を分けて添える: 「約1時間後に雨となる見込みです。23時頃には
    # やむでしょう」
    "starting_ending": "{sentence}。{time}はやむでしょう",
    # 降雪量。雪の文のあとに一文で添える
    "snow_about": "約{amt}",
    "snow_about_inch": "約1インチ",
    "snow_under_inch": "1インチ未満",
    "snow_by": "{time}は降雪量が{amount}となる見込みです",
    "snow_first": "降雪量は{amount}の見込みです",
    "snow_more_ending": "{sentence}。それまでにさらに{amount}の雪が降る見込みです",
    "snow_more_by": "{sentence}。{time}はさらに{amount}の雪が積もる見込みです",
    "snow_in_all": "{sentence}。降雪量は{amount}の見込みです",
    "fog_ending": "霧は{time}晴れる見込みです",
    "fog_continuing": "霧は一日中続くでしょう",
    "fog_continuing_night": "霧は一晩中続くでしょう",
    "fog_starting": "{time}霧が出るでしょう",
    "fog_starting_ending": "{time}霧が出て、{end}晴れる見込みです",
    "shortly": "まもなく",
    "in_about_an_hour": "約1時間後に",
    "in_a_couple_hours": "数時間後に",
    "around": "{time}頃に",
    "around_noon": "昼頃に",
    # 明日の時刻と、同じ日のうちの時間帯。真夜中は「日付が変わる頃」、
    # 時間帯の端では「0時」のまま
    "around_tomorrow": "明日の{time}頃に",
    "around_noon_tomorrow": "明日の昼頃に",
    "around_midnight": "日付が変わる頃に",
    "span_hours": "{start}から{end}にかけて",
    "span_hours_tomorrow": "明日の{start}から{end}にかけて",
    "noon": "正午",
    "same_time": "同じ頃",
    # 「…までに」の位置に入る「その頃に（は）」
    "same_time_by": "その頃に",
    "overnight": "夜のうちに",
    "early_tomorrow_morning": "明日の早朝に",
    "tomorrow_morning": "明日の朝に",
    "tomorrow_afternoon": "明日の午後に",
    "tomorrow_evening": "明日の夕方に",
    "on_day": "{day}曜日に",
    "then_early_morning": "早朝に",
    "then_morning": "朝に",
    "then_later_morning": "午前中に",
    "then_afternoon": "午後に",
    "then_later_afternoon": "午後遅くに",
    "then_evening": "夕方に",
    "then_later_evening": "夜に",
    "this_morning": "午前中に",
    "this_afternoon": "午後に",
    "this_evening": "夕方に",
    "tonight": "今夜",
    "sky_clearing": "{time}晴れてくる見込みです",
    "sky_clouding": "{time}曇ってくる見込みです",
    "on_full_day": "{day}は",
    "rain_next_chance": "{time}{desc}になる可能性があります",
    "rain_next_likely": "{time}{desc}となる見込みです",
    "rain_next": "{time}{desc}になるでしょう",
    "on_two_days": "{first}と{second}は",
    "from_day_to_day": "{first}から{last}にかけて",
    "rain_run_heaviest": "{sentence}。特に{day}強く降るでしょう",
    "tomorrow_and_day": "明日と{second}は",
    "from_tomorrow_to_day": "明日から{last}にかけて",
    "on_tomorrow": "明日は",
    "rain_run_with": "{sentence}。{day}{with}も予想されます",
    "rain_run_then": "{sentence}。{day}{with}に変わるでしょう",
    "rain_run_heaviest_with": "{sentence}。特に{day}強く降り、{with}も予想されます",
    "gusts_to": "{time}最大{speed}の突風が吹くでしょう",
    "with_gusts": "{sentence}。風も強まり、最大{speed}の突風が吹くでしょう",
    "freeze_tonight": "{time}は氷点下まで冷え込み、最低{temp}となるでしょう",
    "freeze_light": "{time}は氷点下まで冷え込むでしょう",
    "feels_ahead_hot": "{time}は体感温度が{temp}まで上がる見込みです",
    "feels_ahead_hot_humid": "湿度が高く、{time}は体感温度が{temp}まで上がる見込みです",
    "feels_ahead_hot_sun": "日差しが強く、{time}は体感温度が{temp}まで上がる見込みです",
    "feels_ahead_cold": "{time}は体感温度が{temp}まで下がる見込みです",
    "feels_ahead_cold_wind": "風があり、{time}は体感温度が{temp}まで下がる見込みです",
    # Past precip
    "past_precip": "過去24時間の{ptype}は{amt}でした",
    "snow": "降雪量",
    "rain": "降水量",
    "mixed_precip": "降水量",
    # Daily precip types
    "Snow": "雪",
    "Rain": "雨",
    "Mix": "混合",
    "alert_unnamed": "不明な警報",
    # Alert modal hints
    "q_to_close": "q で閉じる",
    "o_to_open": "o でブラウザを開く",
    "scroll": "スクロール",
    "space_to_now": "スペースで現在に戻る",
    # Historical comparison
    "hist_near_avg": "平年並み",
    "hist_above_avg": "平年より{diff}高い",
    "hist_below_avg": "平年より{diff}低い",
    "avg": "平年",
    "of_water": "水換算{amt}",
}


CONDITIONS = {
    0: "快晴", 1: "おおむね晴れ", 2: "晴れ時々曇り", 3: "曇り",
    45: "霧", 48: "着氷性の霧",
    51: "霧雨", 53: "霧雨", 55: "霧雨",
    56: "着氷性の霧雨", 57: "着氷性の霧雨",
    61: "弱い雨", 63: "雨", 65: "強い雨",
    66: "着氷性の雨", 67: "着氷性の雨",
    71: "弱い雪", 73: "雪", 75: "強い雪", 77: "霧雪",
    80: "弱いにわか雨", 81: "にわか雨", 82: "強いにわか雨",
    85: "にわか雪", 86: "強いにわか雪",
    95: "雷雨", 96: "雷雨", 99: "雷雨",
    "mostly_cloudy": "おおむね曇り",
}


PRECIP = {
    51: "霧雨", 53: "霧雨", 55: "霧雨",
    56: "着氷性の霧雨", 57: "着氷性の霧雨",
    61: "弱い雨", 63: "雨", 65: "強い雨",
    66: "着氷性の雨", 67: "着氷性の雨",
    71: "弱い雪", 73: "雪", 75: "強い雪", 77: "霧雪",
    80: "弱いにわか雨", 81: "にわか雨", 82: "強いにわか雨",
    85: "にわか雪", 86: "強いにわか雪",
    95: "雷雨", 96: "雷雨", 99: "雷雨",
}


LOCATIONS = {
    "locations": "場所",
    "add": "場所を追加",
    "clear": "最近の場所を消去",
    "loading": "{name}を読み込み中…",
    "failed": "{name}の天気を取得できませんでした。もう一度お試しください。",
    "save": "{name}を既定の場所に設定",
    "saved": "すべての表示の既定の場所を{name}に設定しました。",
    "save_failed": "既定の場所を保存できませんでした。もう一度お試しください。",
    "place_failed": "{name}を読み込めませんでした。もう一度お試しください。",
}


RADAR = {
    "loading": "読み込み中…",
    "hint": "スペース 再生/一時停止 · スクロール/←→ コマ送り · +/- ズーム · ドラッグで移動 / wasd · 1 気温 · 2 風 · c テーマ · v 衛星 · q 終了",
    "theme": "テーマ",
    "now": "現在",
    "near": "{name}の{dir} {dist} {unit}",
    "compass": "北 北東 東 南東 南 南西 西 北西",
    "forecast": "予報",
    "echo_pct": "エコー {pct}%",
    "cloud_pct": "雲 {pct}%",
    "water": "水温",
    "radar_unavailable": "レーダー利用不可 ({err})",
    "credit_model": "降水モデル：{source}（ここはレーダー観測なし）",
    "no_frames": "レーダー画像がありません",
}


MAPS = {
    "hint": "wasd · v 表示 · / 検索 · ? ヘルプ",
    "hint_route": "r 経路 · n 消去",
    "credit_terrain": "地形：{source}",
    "credit_lights": "夜間光：{source}",
    "credit_clouds": "雲：{source}",
    "credit_lake_depths": "湖の水深：{source}",
    "credit_directions": "経路：{source}",
    "unavailable": "地形データ利用不可 ({err})",
    "streets_unavailable": "タイル利用不可 ({err})",
    "offline": "タイルなし",
    "mode_terrain": "地形",
    "mode_street": "街路",
    "sun_over": "太陽は{place}の上空",
    "search_prompt": "場所を検索",
    "search_dest_prompt": "目的地を検索",
    "search_origin_prompt": "出発地を検索",
    "search_hint": "↑↓ 選択 · enter 移動 · esc 閉じる",
    "search_none": "該当なし",
    "search_error": "検索利用不可",
    "dir_wait": "経路検索中…",
    "dir_none": "経路なし",
    "dir_unavailable": "経路利用不可",
    "profile_car": "車",
    "profile_bike": "自転車",
    "profile_foot": "徒歩",
    "dir_from": "出発",
    "dir_to": "到着",
    "dir_mode": "手段",
    "steps_hint": "↑↓ 手順 · esc 閉じる",
    "help_zoom_pointer": "ポインタで拡大",
    "help_reset": "最初に戻る",
    "help_view": "街路 · 地形",
    "help_labels": "ラベルと線",
    "help_sky": "昼夜と雲",
    "sky_daylight": "昼夜",
    "sky_clouds": "雲",
    "help_spin": "地球儀を回す",
    "help_directions": "経路",
    "help_origin": "出発地を設定",
    "help_profile": "移動手段",
    "poi_airport": "空港",
    "poi_peak": "山頂",
    "poi_station": "駅",
    "poi_hospital": "病院",
    "poi_civic": "公共 · 学校",
    "poi_lodging": "宿泊",
    "poi_notable": "博物館 · 名所",
    "poi_worship": "宗教施設",
    "poi_ferry": "フェリー · 港",
    "poi_other": "場所",
    "poi_capital": "首都",
    "hov_motorway": "高速道路",
    "hov_ramp": "ランプ",
    "hov_trunk": "幹線道路",
    "hov_primary": "主要道路",
    "hov_secondary": "二級道路",
    "hov_minor": "通り",
    "hov_service": "側道",
    "hov_path": "小道",
    "hov_rail": "鉄道",
    "hov_transit": "交通路線",
    "hov_ferry": "フェリー",
    "hov_river": "川",
    "hov_stream": "小川",
    "hov_runway": "滑走路",
    "hov_taxiway": "誘導路",
    "hov_border": "境界",
    "hov_coast": "海岸線",
    "hov_water": "水域",
    "hov_park": "公園",
    "hov_building": "建物",
    "hov_urban": "市街地",
}


TIDES = {
    "space_to_now": "スペースで現在に戻る",
    "waves": "波",
    "swell": "うねり",
    "water": "水温",
    "tide_model": "Open-Meteo 潮汐モデル",
    "model_point": "潮汐モデル",
    "station_id": "観測点 {id}",
    "loading": "読み込み中",
    "no_tides": "{name}の潮汐予測はありません。",
    "load_failed": "{name}の潮汐を取得できませんでした。もう一度お試しください。",
    "high": "満潮",
    "low": "干潮",
    "no_data": "潮汐データなし",
    "flood_stage": "浸水が始まる潮位",
    "highest_on": "最高潮位 {h} {date}",
    "predicted": "予測",
    "measured": "実測",
    "modeled": "モデル",
    # "tilt" is the north-south position: 月の傾き would be read as the
    # lean of the crescent or of the Moon's axis
    "makeup_headline": "ここの潮を動かすもの",
    "makeup_twice": "1日2回",
    "makeup_once": "1日1回",
    "makeup_moon": "月",
    "makeup_sun": "太陽",
    "makeup_distance": "月の距離",
    "makeup_moon_tilt": "月の南北の位置",
    "makeup_sun_tilt": "太陽の南北の位置",
    "makeup_key_size": "それぞれの高さは、その原因だけで生じる干満の差の半分です。",
    "makeup_key_gain": "×は、理想化した海洋で同じ原因から生じる高さに対する比です。",
    "makeup_key_sea": "ここでの高さは、海の形と深さによって大きくも小さくもなります。",
    "makeup_key_phases": "新月・満月",
    "makeup_mark_near": "p",
    "makeup_key_near": "月が最も近い",
    "makeup_key_far": "最も北・最も南",
    "makeup_key_equator": "赤道の真上",
}


SUNSHINE = {
    "today": "今日",
    "in_day": "{n}日後",
    "in_days": "{n}日後",
    "day_ago": "{n}日前",
    "days_ago": "{n}日前",
    "sky_night": "夜",
    "sky_astronomical": "天文薄明",
    "sky_nautical": "航海薄明",
    "sky_civil": "市民薄明",
    "sky_day": "昼",
    "midnight_sun": "白夜",
    "polar_night": "極夜",
    "solar_noon": "南中",
    "sunrise": "日の出",
    "sunset": "日の入り",
}


CHART_MONTHS = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]


HOURS = {"night": "夜", "in_time": "{dur}後", "koku": "1刻", "fast": "断食",
         "midnight": "夜半", "iftar": "イフタール", "koku_half": "{name}半",
         "candles": "ろうそく", "candle_lighting": "ろうそく点灯"}


EDO_HOURS = {
    "ake_mutsu": "明六つ",
    "ake_mutsu_full": "明六つ",
    "asa_itsutsu": "朝五つ",
    "asa_itsutsu_full": "朝五つ",
    "asa_yotsu": "朝四つ",
    "asa_yotsu_full": "朝四つ",
    "hiru_kokonotsu": "昼九つ",
    "hiru_kokonotsu_full": "昼九つ",
    "hiru_yatsu": "昼八つ",
    "hiru_yatsu_full": "昼八つ",
    "yuu_nanatsu": "夕七つ",
    "yuu_nanatsu_full": "夕七つ",
    "kure_mutsu": "暮六つ",
    "kure_mutsu_full": "暮六つ",
    "yoru_itsutsu": "夜五つ",
    "yoru_itsutsu_full": "夜五つ",
    "yoru_yotsu": "夜四つ",
    "yoru_yotsu_full": "夜四つ",
    "yoru_kokonotsu": "夜九つ",
    "yoru_kokonotsu_full": "夜九つ",
    "yoru_yatsu": "夜八つ",
    "yoru_yatsu_full": "夜八つ",
    "akatsuki_nanatsu": "暁七つ",
    "akatsuki_nanatsu_full": "暁七つ",
}


# 東京ジャーミイなど日本語の礼拝時刻表の表記
PRAYERS = {
    "imsak": "イムサーク",
    "fajr": "ファジュル",
    "dhuhr": "ズフル",
    "asr": "アスル",
    "maghrib": "マグリブ",
    "isha": "イシャー",
}


MOON = {
    "illuminated": "輝面比 {pct}%",
    "age": "月齢 {age} / {total}",
    "lunar_age": "月齢 {age}",
    "up_now": "現在出ています",
    "above_horizon": "高度 {alt}°",
    "below_horizon": "地平線の下",
    "moonrise": "月の出",
    "moonset": "月の入り",
    "in_days": "{days}日後",
    "begins_at_sunset": "日没に始まる",
    "in_time": "{dur}後",
    "year_day": "今年 {n} 日目 / {total} 日",
    "week_of_summer": "夏の第{n}週",
    "week_of_winter": "冬の第{n}週",
    "light_of_moon": "満ちゆく月",
    "dark_of_moon": "欠けゆく月",
    "good_for": "{things}に向く",
    "hold_off": "{things}は控える",
    "light_good": "地上作物の播種、接ぎ木、移植",
    "light_hold": "根菜",
    "dark_good": "根菜、剪定、除草",
    "dark_hold": "地上作物の播種",
    "solunar_major": "ソルナー主要",
    "solunar_minor": "副次",
    "spring_equinox": "春分",
    "summer_solstice": "夏至",
    "autumn_equinox": "秋分",
    "winter_solstice": "冬至",
    "lunar_date": "旧暦{month}月{day}日",
    "lunar_date_leap": "旧暦閏{month}月{day}日",
    "lunar_month_start": "{month}月",
    # タイの陰暦：月は「{month}月」、日は白分・黒分で数える
    # （ja.wikipedia「チャントラカティ」）。月の暦のマスには月だけが入る
    "thai_month": "{month}月",
    "thai_waxing": "陰暦{month} · 白分{day}日",
    "thai_waning": "陰暦{month} · 黒分{day}日",
    "animal_year": "{animal}年",
    # วันพระ：ja.wikipedia「布薩」
    "wan_phra": "布薩日",
    "wan_phra_today": "今日は布薩日",
    # 月名に「月」を添えて「1447年ラマダーン月23日」
    "hijri_date": "{year}{era}{month}月{day}日",
    "hijri_era": "年",
    # 月表示の見出しも年から「1447年ラマダーン月」「1447年ラマダーン月 – シャウワール月」
    "hijri_title": "{year}{era}{month}月",
    "hijri_title_span": "{year}{era}{first}月 – {last}月",
    "year_turn": "ノウルーズ（{year}年）",
    "hebrew_date": "{year}年{month}月{day}日",
    "hebrew_title": "{year}年{month}月",
    "hebrew_title_span": "{year}年{first}月 – {last}月",
    "rosh_chodesh": "{month}月のローシュ・ホデシュ",
}


MOON_CALENDARS = {
    "chinese": "中国",
    "japanese": "日本",
    "korean": "韓国",
    "vietnamese": "ベトナム",
    "thai": "タイ",
    "hawaiian": "ハワイ",
    "samoan": "サモア",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "イスラム",
    "hebrew": "ユダヤ",
    "icelandic": "アイスランド",
    "almanac": "Old Farmer's Almanac",
    "none": "なし",
}


SOLAR_TERMS = {
    "spring_equinox": "春分",
    "clear_and_bright": "清明",
    "grain_rain": "穀雨",
    "start_of_summer": "立夏",
    "grain_buds": "小満",
    "grain_in_ear": "芒種",
    "summer_solstice": "夏至",
    "minor_heat": "小暑",
    "major_heat": "大暑",
    "start_of_autumn": "立秋",
    "end_of_heat": "処暑",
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
    "awakening_of_insects": "啓蟄",
}


LUNAR_FESTIVALS = {
    # 中国
    "chinese_new_year": "春節",
    "lantern_festival": "元宵節",
    "dragon_boat": "端午節",
    "qixi": "七夕",
    "mid_autumn": "中秋節",
    "double_ninth": "重陽節",
    # 日本
    "tsukimi": "十五夜",
    "jusanya": "十三夜",
    # 韓国（ja.wikipedia「ソルラル」「テボルム」「韓国の端午」「秋夕」）
    "seollal": "ソルラル",
    "daeboreum": "テボルム",
    "dano": "端午",
    "chuseok": "秋夕",
    # ベトナム：漢字のある名は漢字で（Tết Nguyên Tiêu 元宵節、
    # Tết Đoan Ngọ 端午節、Vu Lan 盂蘭盆、Tết Trung Thu 中秋節）
    "tet": "テト",
    "tet_nguyen_tieu": "元宵節",
    "hung_kings": "雄王記念日",
    "tet_doan_ngo": "端午節",
    "vu_lan": "盂蘭盆",
    "tet_trung_thu": "中秋節",
    "kitchen_gods": "かまど神の日",
}


# ja.wikipedia「タイ王国の祝日」「ローイクラトン」。オーク・パンサーは
# カウ・パンサーにならった音写
THAI_FESTIVALS = {
    "makha": "マーカブーチャー",
    "visakha": "ウィサーカブーチャー",
    "asalha": "アーサーハブーチャー",
    "khao_phansa": "カウ・パンサー",
    "ok_phansa": "オーク・パンサー",
    "loy_krathong": "ローイクラトン",
    "songkran": "ソンクラーン",
}


PACIFIC_COUNSEL = {
    "source": "出典：{site}",
}


# 十二支の字で「午年」
ZODIAC = {
    "rat": "子",
    "ox": "丑",
    "tiger": "寅",
    "rabbit": "卯",
    "dragon": "辰",
    "snake": "巳",
    "horse": "午",
    "goat": "未",
    "monkey": "申",
    "rooster": "酉",
    "dog": "戌",
    "pig": "亥",
}


# ja.wikipedia「ヒジュラ暦」の月名（ラビーの二つの月は表記をそろえた）
HIJRI_MONTHS = {
    "muharram": "ムハッラム",
    "safar": "サファル",
    "rabi_al_awwal": "ラビー・アル＝アウワル",
    "rabi_al_thani": "ラビー・アッ＝サーニー",
    "jumada_al_ula": "ジュマーダー・アル＝ウーラー",
    "jumada_al_thani": "ジュマーダー・アッ＝サーニヤ",
    "rajab": "ラジャブ",
    "shaban": "シャアバーン",
    "ramadan": "ラマダーン",
    "shawwal": "シャウワール",
    "dhu_al_qadah": "ズー・アル＝カアダ",
    "dhu_al_hijjah": "ズー・アル＝ヒッジャ",
}


# ja.wikipedia の項目名（アーシューラー、預言者生誕祭、ライラトルカドル、
# イード・アル＝フィトル）と、イード・アル＝アドハーの訳語「犠牲祭」
HIJRI_OBSERVANCES = {
    "new_year": "イスラム暦新年",
    "ashura": "アーシューラー",
    "mawlid": "預言者生誕祭",
    "ramadan": "ラマダーン開始",
    "qadr": "ライラトルカドル",
    "eid_fitr": "イード・アル＝フィトル",
    "arafah": "アラファの日",
    "eid_adha": "犠牲祭",
}


# ja.wikipedia「ノウルーズ」「スィーズデ・ベダル」「ヤルダー」
# 「チャハールシャンベ・スーリー」、「イラン暦」のメフラガーン。
# ティールガーンとサデ祭は音写
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "ノウルーズ",
    "sizdah_bedar": "スィーズデ・ベダル",
    "tirgan": "ティールガーン",
    "mehregan": "メフラガーン",
    "yalda": "ヤルダーの夜",
    "sadeh": "サデ祭",
    "chaharshanbe_suri": "チャハールシャンベ・スーリー",
}


SKY = {
    "sun": "太陽", "moon": "月",
    "mercury": "水星", "venus": "金星", "mars": "火星",
    "jupiter": "木星", "saturn": "土星", "uranus": "天王星",
    "neptune": "海王星",
    "facing": "{dir}を向く",
    "field_of_view": "視野{deg}°",
    "overhead": "天頂",
    "planets_none": "見える惑星なし",
    "star": "恒星",
    "magnitude": "{mag}等",
    "search_prompt": "名前またはカタログ番号",
    "search_none": "該当なし",
    "rises_at": "{name}は{time}に{dir}から昇る",
    "never_rises": "{name}はここでは昇らない",
    "search_jump": "もう一度Enterでその時刻へ",
    "tradition": "伝統",
}


SKY_CULTURES = {
    "anutan": "アヌタ",
    "belarusian": "ベラルーシ",
    "blackfoot": "ブラックフット",
    "boorong": "ブーロング",
    "bugis": "ブギス",
    "chinese": "中国",
    "chinese-modern": "現代中国",
    "hawaiian": "ハワイ",
    "indian": "ヴェーダ",
    "japanese": "二十八宿",
    "mandar": "マンダル",
    "maori": "マオリ",
    "mongolian": "モンゴル",
    "norse": "北欧",
    "romanian": "ルーマニア",
    "ruelle": "ルエル",
    "sami": "サーミ",
    "siberian": "シベリア",
    "tongan": "トンガ",
    "tukano": "トゥカノ",
    "snt": "西洋 (Sky & Telescope)",
    "rey": "西洋 (H.A.Rey)",
}


# ja.wikipedia「ユダヤ暦」の月名。閏年の二つのアダルは同記事の
# 「第一アダル」「第二アダル」
HEBREW_MONTHS = {
    "nisan": "ニサン",
    "iyar": "イヤール",
    "sivan": "シバン",
    "tammuz": "タンムーズ",
    "av": "アブ",
    "elul": "エルール",
    "tishrei": "ティシュリー",
    "cheshvan": "マルヘシュヴァン",
    "kislev": "キスレーウ",
    "tevet": "テベット",
    "shevat": "シュバット",
    "adar": "アダル",
    "adar_2": "第二アダル",
    "adar_1": "第一アダル",
}


# ja.wikipedia の項目名（ローシュ・ハッシャーナー、ヨム・キプル、
# 仮庵の祭り、ハヌカー、プーリーム、シャブオット、
# ティシュアー・ベ＝アーブ）と過越祭。項目のない三つは音写
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "ローシュ・ハッシャーナー",
    "yom_kippur": "ヨム・キプル",
    "sukkot": "仮庵の祭り",
    "shemini_atzeret": "シェミニ・アツェレト",
    "simchat_torah": "シムハット・トーラー",
    "shemini_atzeret_simchat_torah": "シェミニ・アツェレト / シムハット・トーラー",
    "hanukkah": "ハヌカー",
    "tu_bishvat": "トゥ・ビシュヴァット",
    "purim": "プーリーム",
    "pesach": "過越祭",
    "shavuot": "シャブオット",
    "tisha_bav": "ティシュアー・ベ＝アーブ",
}


# コマンドラインの文言。ヘルプは体言止めと「〜する」「〜を表示」の
# 形で、メッセージは画面の文言と同じく「〜しました」「〜できません」。
# コマンド名、フラグ、選択肢、引数の大文字の名前、打ち込むコマンドは
# そのまま書き、前後の日本語との間に半角スペースを置く。ヘルプは
# スペースで折り返すので、一文字のキー（tで切り替え）と外国語の名前
# （Gr"aによるzmanim、Hawaiʻiで）は日本語に続けて書く。
CLI = {
    # 選択肢を「または」でつなぐ。{rest} はコードで ", " 区切りになる
    "or_two": "{first} または {last}",
    "or_more": "{rest}, または {last}",

    # 使い方の画面
    "usage_description": "linecast {version} — 天気、日照、月、星空、潮汐、レーダー、地図をターミナルで",
    "section_commands": "コマンド",
    "section_settings": "設定（引数なしで表示、値を渡すと保存）",
    "section_housekeeping": "管理",
    "usage_epilog": ("今回だけ設定を変えるにはフラグを付ける：--location \"京都\" または "
                     "35.01,135.77、--lang fr、--imperial、--24h。各コマンドのオプションは "
                     "--help で表示。"),
    "moon_tonight": "{icon} {name}、輝面比 {percent}",
    "blurb_weather": "現在の天気、一日の気温曲線、予報、警報",
    "blurb_sunshine": "空を渡る太陽の軌跡、夜明けから日暮れまで、または一年分",
    "blurb_moon": "今夜の月の姿、月の出と月の入り、ひと月の暦",
    "blurb_sky": "頭上の星、惑星、天の川を、見えるとおりに",
    "blurb_tides": "最寄りの観測点の潮汐、観測点がなければ全球モデル",
    "blurb_radar": "地図上の気象レーダー、過去1時間と今後1時間",
    "blurb_maps": "街路地図、陰影起伏の地形、経路",
    "blurb_link": "linecastの隣に weather、moon … の短いコマンドを作成",
    "blurb_doctor": "ファイルの場所、ターミナルの対応状況、応答する提供元",
    "blurb_completion": "bash、zsh、fish、nushell 用のシェル補完スクリプト",
    "blurb_location": "IPアドレスからの推定に代わる固定の場所",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}：風速の単位（ほかとは別）",
    "blurb_clock": "12時間制または24時間制",
    "blurb_week": "{choices}：月の暦で週を始める曜日",
    "blurb_dewpoint": "{choices}：時間別の気温の曲線の後ろに露点を淡い線で表示",
    "blurb_dates": "{choices}：日付の暦（ペルシア語では solar-hijri が既定）",
    "blurb_digits": "latin（0-9）または native：数字の書き方（ペルシア語では native、۰-۹ が既定）",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}：月の表示に添える伝統的な暦",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong ほか17種、または none："
                      "sky で描く星座の文化"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili, または none："
                    "sunshine で使う時刻法"),

    # argparse の枠の言葉
    "argparse_usage": "使い方: ",
    "argparse_options": "オプション",
    "argparse_positionals": "位置引数",
    "argparse_heading": "{heading}：",
    "argparse_error": "{prog}: エラー: {message}",

    "help_flag": "このヘルプを表示して終了",
    "version_flag": "バージョン番号を表示して終了",
    "debug_flag": "診断情報を標準エラー出力に表示",

    "view_epilog": "リアルタイム表示では ? キーでキー操作を表示し、Esc キーでヘルプを閉じる。",
    "group_units_clock_language": "単位・時刻表示・言語",
    "group_units_language": "単位・言語",
    "group_clock_language": "時刻表示・言語",
    "group_language": "言語",
    "group_icons_colors": "アイコン・配色",
    "group_output": "出力",
    "group_other": "その他",

    # 多くの表示に共通するフラグ
    "location_help": "場所（'lat,lng' または地名）",
    "celsius_help": "ほかの単位に関係なく気温を摂氏で表示",
    "fahrenheit_help": "ほかの単位に関係なく気温を華氏で表示",
    "kn_knots": "kn（ノット）",
    "wind_units_help": ("{choices}\nほかの単位に関係なく、風速をこの単位で表示。既定：ヤード・ポンド法"
                        "では mph、メートル法では予報が m/s を使う言語で m/s、それ以外は km/h。"
                        "'linecast wind' で保存"),
    "clock_24_help": "24時間制",
    "clock_12_help": "12時間制",
    "lang_help": ("{codes}、または地域版：{variants}\nlinecastの表示言語。既定：ターミナルの言語。"
                  "'linecast language' で保存"),
    "icons_help": ("Nerd Fontのグリフ、標準の絵文字、またはプレーンなUnicode。既定：ターミナルが"
                   "表示できるもの。'linecast icons' で保存"),
    "classic_colors_help": "ターミナルの配色に合わせず、固定のパレットを使う",
    "print_help": "リアルタイム表示の代わりに一度だけ出力",
    "width_help": "描画の幅。列数またはターミナルに対する割合で指定（例：80、50%）。--print も有効にする",
    "height_help": "描画の高さ。行数またはターミナルに対する割合で指定（例：24、50%）。--print も有効にする",
    "oneline_help": "ステータスバーやプロンプト用に1行で出力",
    "prose_help": "予報を文章で出力。--oneline と併用するとその後に続ける",
    "json_help": "機械可読なJSONで出力。--print も有効にする",
    "search_help": "場所を検索して終了",

    # フラグの誤り
    "zoom_invalid": "0 より大きい度数が必要です（指定：{value}）",
    "dimension_invalid": "正の文字数または割合（0 < % <= 100）が必要です",
    "wind_units_invalid": "{choices} のいずれかが必要です（指定：{value}）",
    "flags_together": "{first} と {second} は併用できません",
    "size_flags_together": "--width と --height は表示の大きさを決めるもので、{flags} とは併用できません",
    "view_flag_refused_today": "{flag} には {mode} の出力がありません（{flag} は表示を開き、{mode} は今日を出力します）",
    "view_flag_refused_now": "{flag} には {mode} の出力がありません（{flag} は表示を開き、{mode} は現在を出力します）",

    # weather --help
    "weather_metric_help": "メートル法：摂氏、km/h（使う言語では m/s）、mm",
    "weather_imperial_help": "ヤード・ポンド法：華氏、mph、インチ",
    "weather_temp_range_help": ("気温グラフの目盛り：この場所の平年の一年（climate）、この予報だけ"
                                "（forecast）、-40〜50°C（world）。既定：auto（ウィンドウの高さが"
                                "十分なら climate）"),
    "weather_no_shading_help": "時間別グラフの背景に昼夜の陰影を付けない",
    "weather_dewpoint_help": "時間別の気温の曲線の後ろに露点を淡い線で表示",
    "weather_year_help": ("年表示で開く：最高・最低気温と降水量を過去10年と比べる（vで予報 / "
                          "月表示 / 年表示を切り替え）"),
    "weather_month_help": ("今月の1時間ごとの気温で開く（矢印キーで月を移動、mで気温 / "
                           "平均からの偏差を切り替え）"),
    "weather_month_departure_help": "今月の、過去10年の時間別平均からの偏差で開く",

    # tides --help
    "tides_metric_help": "潮位をメートルで表示",
    "tides_imperial_help": "潮位をフィートで表示",
    "tides_location_help": "現在地の代わりに、'lat,lng' または地名から最寄りの観測点を探す",
    "tides_station_help": "観測点のIDまたは名前（提供元は問わない）",
    "tides_search_help": "観測点を検索して終了。検索語がなければ --nearby と同じ",
    "tides_nearby_help": "最寄りの潮位観測点を一覧表示して終了",
    "tides_month_help": "月表示で開く：1日1行で潮汐を表示（vで表示を切り替え）",
    "tides_year_help": ("年表示で開く：予測による毎日の干満の幅と、あれば実測の極値。"
                        "通年の予測がある観測点が必要"),
    "tides_makeup_help": ("潮を動かすもので開く：ひと月、一年、月の長い周期にわたる潮の要因。"
                          "通年の予測がある観測点が必要"),

    # sunshine --help
    "sunshine_no_text_help": "補足の文字を隠し、場所と時刻だけを残す（tで切り替え）",
    "sunshine_year_help": ("年表示で開く：一年の各日を昼と夜の空の縦一列で表示（vで表示を"
                           "切り替え）"),
    "sunshine_dst_help": ("年表示で時計の切り替え（夏時間）を段差で表示し、各日をその日のUTC"
                          "オフセットで描く（既定：一年中今日のオフセット）"),
    "sunshine_hours_help": ("{choices}\n伝統的な時刻法で一日の時刻を表示。islamic-mwl など、"
                            "特定の計算法や学派による礼拝時刻は 'linecast hours --help' に一覧が"
                            "ある。既定：言語に固有のものがあればそれ。'linecast hours' で保存"),

    # moon --help
    "moon_no_text_help": "月面表示の文字を隠す（tで切り替え。暦の表示は変わらない）",
    "moon_month_help": "ひと月の暦で開く：その月の月相を並べた暦（vで表示を切り替え）",
    "moon_calendar_help": ("{choices}\n伝統的な暦とその行事、または『The Old Farmer's Almanac』を"
                           "加える。既定：言語に固有の暦があればそれ。'linecast calendar' で保存"),
    "moon_week_start_help": ("ひと月の暦で週を始める曜日。既定：その国のカレンダーの慣習。"
                             "'linecast week' で保存"),

    # sky --help
    "sky_facing_help": ("見る方向：方位（N, NE, E, …）または度数での方位角（既定：月が出て"
                        "いれば月、なければ明るい惑星、それもなければ南）"),
    "sky_at_help": "名前またはカタログ番号で天体を開き、全体が収まるように拡大（ベガ、木星、オリオン座、M31）",
    "sky_fov_help": "画面の横幅に収める空の角度、6〜236度（既定 110。表示中は+と-で拡大縮小）",
    "sky_culture_help": ("{choices}\nIAUの星座の代わりに、別の伝統の星座と星の名前を描く。"
                         "表示中はcで順に切り替え。既定：言語に固有の星空があればそれ。"
                         "'linecast culture' で保存"),

    # radar --help
    "radar_metric_help": "メートル法：摂氏、km/h（使う言語では m/s）、キロメートル",
    "radar_imperial_help": "ヤード・ポンド法：華氏、mph、マイル",
    "radar_zoom_help": "上下に表示する緯度の幅（度、既定 6）",
    "radar_theme_help": ("{choices}\n雨と雪を描く配色。表示中はtで選択。既定：terminal"
                         "（ターミナル自身のパレットから作る配色）"),
    "radar_layer_help": ("{choices}\n地図に表示するもの：レーダーによる雨と雪、または1時間ごとの"
                         "雲の衛星モザイク。表示中はSで切り替え。既定：radar"),
    "radar_layers_help": ("{choices}\n重ねて表示するもの：気温を色合いで、風を矢印で。表示中は"
                          "1と2で切り替え。既定：なし"),
    "radar_source_help": ("librewxr, rainviewer, または iem（NEXRAD、米国のみ）：場所に応じて"
                          "選ばれる提供元の代わりに、この提供元の画像を使う（見え方の比較用）"),

    # maps --help
    "maps_metric_help": "メートル法：キロメートルとメートル",
    "maps_imperial_help": "ヤード・ポンド法：マイルとフィート",
    "maps_no_text_help": "ヘッダーとフッターを隠す（tで切り替え、fでラベルを操作）",
    "maps_zoom_help": "上下に表示する緯度の幅（度、既定は街路表示で 0.05、地形表示で 4）",
    "maps_view_help": ("street は街路地図、terrain は地形の起伏、now は昼夜と雲を映した地形の"
                       "地球儀を、文字とラベルを隠してゆっくり回す表示（t、f、スペースで切り替え）。"
                       "既定：street"),
    "maps_to_help": "出発地から、地名または 'lat,lng' までの経路",
    "maps_from_help": "地名または 'lat,lng' からの経路（既定：現在地）",
    "maps_profile_help": "{choices}：経路の移動手段（既定 car）",

    # linecast completion --help
    "completion_description": "シェル用の補完スクリプトを出力。すべてのコマンド、フラグ、短いコマンド名に対応",
    "completion_epilog": ("Bash と zsh：source <(linecast completion bash)。fish：linecast "
                          "completion fish | source。Nushell：スクリプトを "
                          "~/.config/nushell/completions に保存し、config.nu から `use` で"
                          "読み込む。その時点までに `linecast link` が作った短いコマンド名に"
                          "対応。"),
    "completion_shell_help": "bash, zsh, fish, または nu（nushell）",
    "completion_unknown_shell": "linecast completion: 不明なシェル '{shell}'",
    "completion_shells": "次のいずれかを指定してください：{shells}",

    # linecast link
    "link_description": "短いコマンドを linecastへのリンクとして作成（または削除）",
    "link_dir_help": "リンクを置く場所（既定：linecastと同じ場所）",
    "link_remove_help": "このコマンドが作ったリンクを削除",
    "link_in": "{directory} 内：",
    "link_linked": "{name}：linecastにリンクしました",
    "link_copied": "{name}：linecastをコピーしました",
    "link_kept": "リンク済み：{names}",
    "link_refused": ("{name}：ほかのものがインストールされているため、そのままにしました"
                     "（代わりに alias {name}='linecast {name}' を使ってください）"),
    "link_not_on_path": "{directory} は PATH に含まれていません。",
    "link_removed": "削除しました：{names}",
    "link_none_removed": "削除するものはありません",
    "link_not_ours": "{name}：linecastへのリンクではないため、そのままにしました",
    "link_no_binary": ("linecast link には、インストールされたlinecastの実行ファイルが必要です。"
                       "python -m 経由ではなく `linecast link` として実行してください。"),
    "link_not_a_directory": "{directory} はディレクトリではありません。",
    "link_cannot_write": ("{directory} に書き込めません：{reason}。--dir を使うと、~/.local/bin "
                          "など PATH の通った自分のディレクトリにリンクを置けます。"),

    # 表示が開く前にコマンドが終わるときのエラー
    "unknown_command": "linecast: 不明なコマンド '{command}'",
    "did_you_mean": "'{command}' のことですか？",
    "run_help": "使い方は 'linecast --help' で表示できます。",
    "place_not_found": "「{query}」に一致する場所はありません。",
    "place_off_planet": ("「{query}」は地球上の場所ではありません。緯度は -90〜90、経度は "
                         "-180〜180 の範囲です。"),
    "search_failed": "検索に失敗しました：{error}",
    "location_unknown": "場所を特定できませんでした。",
    "weather_unavailable": "気象データを取得できませんでした。",
    # 「または:」は「使い方:」と同じ幅で、コマンドが同じ列から始まる
    "search_usage_flag": "使い方: {prog} --location LAT,LNG",
    "search_usage_or": "または: linecast location set LAT,LNG",
    "search_usage": "使い方: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: 無効な移動手段 '{profile}' — {choices} から選んでください",
    "maps_geocoder_unreachable": "maps: {flag} の地名検索サービスに接続できませんでした",
    "radar_unknown_theme": "レーダーのテーマ「{theme}」はありません。テーマ：{themes}。",
    "radar_unknown_layers": "「{layers}」に不明なレーダーのレイヤーがあります。レイヤー：temp, wind。",
    "radar_unknown_layer": "不明なレーダーのレイヤーです。レイヤー：radar, satellite。",
    "radar_unknown_source": "不明なレーダーの提供元です。提供元：librewxr, rainviewer, iem。",
    "sky_not_a_direction": "方向ではありません：{text}",
    "sky_not_found": "{name} という天体はありません",
    "sky_not_found_near": "{name} という天体はありません。{near} のことですか？",
    "tides_no_station_matching": ("「{query}」に一致する観測点はありません。`linecast tides "
                                  "--nearby` で最寄りの観測点を一覧表示できます。"),
    "tides_location_unknown": "潮位観測点を探すための場所を特定できませんでした。",
    "tides_no_station": ("100海里以内に潮位観測点がなく、全球潮汐モデルもこの場所を対象として"
                         "いません（内陸？）。"),
    "tides_no_station_try": ("`linecast tides --nearby` で最寄りの観測点を一覧表示するか、"
                             "`linecast tides --station <id or name>` を試してください。"),
    "tides_tidecheck_hint": ("より多くの観測点を使うには LINECAST_TIDECHECK_KEY を設定して"
                             "ください（tidecheck.com で無料で取得できます）。"),
    "tides_view_unavailable": ("{station} では {flag} を使えません：この提供元には通年の予測が"
                               "ありません。--month をお試しください"),
    "tides_nearest": "最寄りの潮位観測点：",
    "tides_more_stations": "…ほか {n} か所",
    "tides_station_hint": "表示するには `linecast tides --station <id or name>` を使います。",
    "tidecheck_used": "TideCheck：今日（UTC）は無料枠 {limit} 件のうち {used} 件を使用",
    "tidecheck_spent": ("TideCheck：今日（UTC）は無料枠 {limit} 件をすべて使用。リセットまでは"
                        "キャッシュの結果のみ"),
    "tidecheck_sent": "TideCheck：今日（UTC）は {used} 件のリクエストを送信",

    # doctor --help
    "doctor_description": "linecastのファイルの保存場所、ターミナルについて分かること、応答する提供元を表示",
    "doctor_offline_help": "提供元への接続確認を省略",
    "doctor_json_help": "同じ内容を1つのJSONオブジェクトで出力（バグ報告用）",

    # 設定コマンド
    "setting_fixed": "固定",
    "setting_overridden": "保存された設定（{saved}）は {source} で上書きされています。",
    "setting_run_to_fix": "{commands} を実行すると固定できます。",
    "setting_run_to_fix_one": "{commands} のいずれかを実行すると固定できます。",
    "setting_run_auto_default": "既定に戻すには '{command}' を実行します。",
    "setting_run_auto_again": "再び言語に従うには '{command}' を実行します。",
    "setting_run_auto_instead": "代わりに言語に従うには '{command}' を実行します。",
    "setting_help_show": "現在の {name} の設定を表示（既定）",
    "setting_help_auto_language": "保存した設定を消去し、言語に従う",
    "config_unsaved": "設定を {path} に保存できませんでした：{reason}",
    "config_unreadable": "読み込めません（{error}）。修正するか削除してから、もう一度お試しください",
    "config_not_object": "JSONオブジェクトが含まれていません。修正するか削除してから、もう一度お試しください",

    # linecast location
    "location_description": "IPアドレスからの位置推定より優先する固定の場所を表示・設定",
    "location_help_set": "固定の場所を保存",
    "location_help_place": "地名または 'lat,lng'",
    "location_help_auto": "固定の場所を消去し、IPアドレスからの位置推定を使う",
    "location_help_search": "検索語に一致する場所を一覧表示",
    "location_help_query": "地名の一部",
    "location_auto_tag": "auto（IPアドレスから推定）",
    "location_run_auto": "IPアドレスからの位置推定に戻すには 'linecast location auto' を実行します。",
    "location_set": "場所を{label}（{latlng}）に設定しました",
    "location_auto": "場所を auto（IPアドレスから推定）に設定しました",

    # linecast language
    "language_description": "linecastの表示言語を表示・設定",
    "language_help_action": ("現在の言語を表示（既定）、言語コードを保存、または auto で"
                             "ターミナルの言語に従う"),
    "language_epilog": ("言語：{codes}。地域版：{variants}。ロケール名も使える（zh-TW は "
                        "zh-Hant、pt_BR は pt）。ほかの2文字のコードは、その言語で配信する"
                        "提供元（インドの警報など）のために保存され、それ以外は英語のまま。"),
    "language_invalid": "'{value}' は言語コードではありません。次から選んでください：{codes}",
    "language_unspoken": "linecastの対応言語ではないため英語（提供元がその言語で配信するものを除く）",
    "language_default": "既定",
    "language_pick": "'linecast language <code>' で次から選択：",
    "language_variants": "または地域版：",
    "language_run_auto": "ターミナルの言語に従うには 'linecast language auto' を実行します。",
    "language_set": "言語を {code}（{name}）に設定しました",
    "language_auto_locale": "言語を auto（{source} による {code} {name}）に設定しました",
    "language_auto_english": "言語を auto（英語）に設定しました",

    # linecast units
    "units_description": "単位を表示・設定",
    "units_help_metric": "どこでも摂氏、km/h（一部の言語では m/s）、mm、メートル",
    "units_help_imperial": "どこでも華氏、mph、インチ、フィート",
    "units_help_auto": "保存した単位を消去し、国の単位を使う",
    "units_auto_unknown": "auto: 国が不明のため metric",
    "units_set_metric": "単位を metric（摂氏、km/h または m/s、mm、メートル）に設定しました",
    "units_set_imperial": "単位を imperial（華氏、mph、インチ、フィート）に設定しました",
    "units_auto": "単位を auto（metric、米国では imperial）に設定しました",

    # linecast wind
    "wind_description": "weather と radar の風速の単位を表示・設定",
    "wind_help_kmh": "ほかの単位に関係なくキロメートル毎時",
    "wind_help_ms": "ほかの単位に関係なくメートル毎秒",
    "wind_help_mph": "ほかの単位に関係なくマイル毎時",
    "wind_help_kn": "ほかの単位に関係なくノット",
    "wind_help_auto": "保存した風速の単位を消去し、単位と言語に従う",
    "wind_auto_tag": "auto: 単位 {units}、言語 {code}",
    "wind_set": "風速の単位を {unit} に設定しました",
    "wind_auto": "風速の単位を auto（単位と言語に従う）に設定しました",

    # linecast clock
    "clock_description": "時刻の表示形式（12時間制または24時間制）を表示・設定",
    "clock_help_12": "どこでも12時間制",
    "clock_help_24": "どこでも24時間制",
    "clock_help_auto": "保存した時刻表示を消去し、国の形式を使う",
    "clock_value": "{n}時間制",
    "clock_auto_unknown": "auto: 国が不明のため24時間制",
    "clock_set": "時刻表示を{n}時間制に設定しました",
    "clock_auto": "時刻表示を auto（国に従う）に設定しました",

    # linecast week
    "week_description": "moon のひと月の暦で週を始める曜日を表示・設定",
    "week_help_monday": "どこでも週を月曜日から始める",
    "week_help_sunday": "どこでも週を日曜日から始める",
    "week_help_saturday": "どこでも週を土曜日から始める",
    "week_help_auto": "保存した週の始まりを消去し、国の慣習に従う",
    "week_auto_unknown": "auto: 国が不明のため monday",
    "week_set": "週の始まりを {week} に設定しました",
    "week_auto": "週の始まりを auto（国に従う）に設定しました",

    "dewpoint_description": "時間別グラフの露点の線を表示・設定",
    "dewpoint_help_off": "時間別グラフに露点の線を表示しない",
    "dewpoint_help_on": "時間別の気温の曲線の後ろに露点を淡い線で表示",
    "dewpoint_help_auto": "保存した設定を消去（既定は off）",
    "dewpoint_set": "露点の線を {value} に設定しました",
    "dewpoint_auto": "露点の線を auto（既定は off）に設定しました",

    # linecast dates
    "dates_description": "日付を書く暦を表示・設定",
    "dates_help_gregorian": "すべての言語でグレゴリオ暦の日付",
    "dates_help_solar_hijri": "すべての言語でイラン暦（太陽ヒジュラ暦、イランの公用暦）の日付",
    "dates_auto_tag": "auto: --lang fa では solar-hijri、それ以外は gregorian",
    "dates_set": "すべての言語で日付を {choice} の暦に設定しました",
    "dates_auto": "日付を auto（--lang fa では solar-hijri、それ以外は gregorian）に設定しました",

    # linecast digits
    "digits_description": "数字の書き方を表示・設定",
    "digits_help_latin": "すべての言語で 0-9",
    "digits_help_native": "言語固有の数字（ペルシア語では ۰-۹）。固有の数字がない言語には影響しない",
    "digits_auto_tag": "auto: 固有の数字がある言語ではその数字、それ以外は 0-9",
    "digits_set_latin": "数字をすべての言語で 0-9 に設定しました",
    "digits_set_native": "数字を各言語固有のもの（ある場合）に設定しました",
    "digits_auto": "数字を auto（固有の数字がある言語ではその数字、それ以外は 0-9）に設定しました",

    # linecast icons
    "icons_description": "アイコンのセットを表示・設定",
    "icons_help_nerd": "どこでも Nerd Fontのグリフ（フォントがNerd Fontであること）",
    "icons_help_emoji": "どこでも標準の絵文字",
    "icons_help_plain": "どこでもプレーンなUnicode",
    "icons_help_auto": "保存したアイコンを消去し、ターミナルから判定",
    "icons_detected": "ターミナルから判定。パイプへの出力は常に plain。",
    "icons_set_nerd": "アイコンを nerd（Nerd Fontのグリフ）に設定しました",
    "icons_set_emoji": "アイコンを emoji（標準の絵文字）に設定しました",
    "icons_set_plain": "アイコンを plain（プレーンなUnicode）に設定しました",
    "icons_auto": "アイコンを auto（ターミナルから判定）に設定しました",

    # linecast calendar。各暦の行の頭の名前、地名、祝日名、月名は英語版のまま
    "calendar_description": "月の表示に添える伝統的な暦を表示・設定",
    "calendar_help_chinese": "农历 — UTC+8の新月から月を数える",
    "calendar_help_japanese": "旧暦 — 同じ規則をUTC+9で",
    "calendar_help_korean": "음력 — 同じ規則をUTC+9で",
    "calendar_help_vietnamese": "âm lịch — 同じ規則をUTC+7で",
    "calendar_help_thai": "จันทรคติไทย — Suriyayartの暦算、วันพระと行事つき",
    "calendar_help_hawaiian": "Kaulana Mahina — Hawaiʻiで最初に見える三日月から夜を数える",
    "calendar_help_samoan": "American Samoa — Pago Pagoで最初に見える三日月から夜を数える",
    "calendar_help_chamorro": "Guam — Hagåtñaで最初に見える三日月から夜を数える",
    "calendar_help_refaluwasch": "CNMI — 同じ夜をCHamoruとRefaluwaschの名前で併記",
    "calendar_help_islamic": ("Umm al-Qura — サウジアラビアの公式の規則によるヒジュラ暦の日付。"
                              "ラマダーン、二つのイード、その他の行事つき"),
    "calendar_help_hebrew": "ユダヤ暦 — 固定暦による日付。ローシュ・ハッシャーナー、過越祭、その他の祝日つき",
    "calendar_help_icelandic": ("Misseristal — アイスランドの古い暦の夏と冬の週、HarpaからEinmánuðurまでの"
                                "月、名のある日と月（つき）"),
    "calendar_help_almanac": "Old Farmer's Almanac — 月に合わせた園芸とソルナー期間",
    "calendar_help_none": "言語に関係なく暦の行を表示しない",
    "calendar_help_auto": "保存した暦を消去し、言語に従う",
    "calendar_natural": ("--lang zh では chinese、ja では japanese、ko では korean、vi では "
                         "vietnamese、th では thai、fa, ar と ur では islamic、he では hebrew、is では "
                         "icelandic、それ以外は none"),
    "calendar_set_none": "暦をオフにしました。月のパネルには月相の行だけを表示します",
    "calendar_set_lunisolar": ("暦を {choice} に設定しました：すべての言語で、月の表示に旧暦の"
                               "日付、二十四節気、次の行事を表示します"),
    "calendar_set_hawaiian": ("暦を {choice} に設定しました：すべての言語で、月の表示に毎晩の名前"
                              "（pō mahina、そのanahulu、その助言）を表示します"),
    "calendar_set_samoan": ("暦を {choice} に設定しました：すべての言語で、アメリカ領サモアの"
                            "太陰暦による毎晩の名前（Masina FouからMasina Maunāまで）を"
                            "表示します"),
    "calendar_set_chamorro": ("暦を {choice} に設定しました：すべての言語で、グアムの太陰暦に"
                              "よる毎晩の名前（Sinahen HåchaからSinahiまで）を表示します"),
    "calendar_set_refaluwasch": ("暦を {choice} に設定しました：すべての言語で、北マリアナ諸島の"
                                 "太陰暦による毎晩の名前を、CHamoruの名にRefaluwaschの名を"
                                 "添えて表示します"),
    "calendar_set_islamic": ("暦を {choice} に設定しました：すべての言語で、月の表示にUmm "
                             "al-Qura暦によるヒジュラ暦の日付、次の月、次の行事を表示します"),
    "calendar_set_hebrew": ("暦を {choice} に設定しました：すべての言語で、月の表示にユダヤ暦の"
                            "日付、次の月、次の祝日を表示します"),
    "calendar_set_icelandic": ("暦を {choice} に設定しました：すべての言語で、月の表示に"
                               "アイスランドの古い暦の夏または冬の週、月、名のある日と月（つき）"
                               "を表示します"),
    "calendar_set_thai": ("暦を {choice} に設定しました：すべての言語で、月の表示に陰暦の日付、"
                          "次のวันพระ、次の行事を表示します"),
    "calendar_set_almanac": ("暦を {choice} に設定しました：すべての言語で、月の表示に『Old "
                             "Farmer's Almanac』の園芸の目安とその日のソルナー期間を表示します"),
    "calendar_auto": ("暦を auto（--lang zh では chinese、ja では japanese、ko では korean、vi "
                      "では vietnamese、th では thai、fa, ar と ur では islamic、he では hebrew、is "
                      "では icelandic、それ以外は none）に設定しました"),

    # linecast hours。zmanim、Gr"a、Magen Avraham、alot、tzeit、horae、
    # vigiliae はそのまま、礼拝の名と学派は日本語の表記で
    "hours_description": "sunshine で使う時刻法を表示・設定",
    "hours_help_halachic": "Gr\"aによるzmanim：日の出から日の入りまでを12等分し、一日の区切りを示す",
    "hours_help_halachic_mga": "Magen Avrahamによるzmanim：alotからtzeit、前後72分",
    "hours_help_roman": "昼は12のhorae、夜は4つのvigiliae",
    "hours_help_japanese": "不定時法 — 江戸の時の鐘による昼六刻と夜六刻",
    "hours_help_islamic": "国の計算法による礼拝時刻（ファジュルからイシャーまで）と、ラマダーン中の断食",
    "hours_help_islamic_hanafi": "同上、アスルはハナフィー学派による",
    "hours_help_islamic_shafii": "同上、アスルはシャーフィイー学派による",
    "hours_help_method": "{name}の計算法",
    "hours_help_swahili": "スワヒリ時間：saa 1 asubuhiは午前7時、saa 1 usikuは午後7時",
    "hours_help_none": "言語に関係なく時刻法を使わない",
    "hours_help_auto": "保存した時刻法を消去し、言語に従う",
    "hours_natural": "--lang sw では swahili、それ以外は none",
    "hours_run_to_choose": "{commands} のいずれかを実行すると、その時刻法で表示します。",
    "hours_run_auto": "設定を消去するには '{command}' を実行します。",
    "hours_set_none": "時刻法をオフにしました。sunshine は通常の時刻だけを表示します",
    "hours_set_halachic": ("時刻法を {choice} に設定しました：sunshine は Gr\"aによるzmanimを"
                           "表示します。日の出から日の入りまでの12時間と、alotからtzeitまでの"
                           "一日の区切りです"),
    "hours_set_halachic_mga": ("時刻法を {choice} に設定しました：sunshine は Magen Avrahamに"
                               "よるzmanimを表示します。日の出と日の入りの前後72分ずつを含む、"
                               "alotからtzeitまでの12時間です"),
    "hours_set_roman": ("時刻法を {choice} に設定しました：sunshine は昼の12のhoraeと夜の4つの"
                        "vigiliaeを表示します"),
    "hours_set_japanese": ("時刻法を {choice} に設定しました：sunshine は江戸の時の鐘のとおり、"
                           "明六つから暮六つまで、昼と夜の六刻を表示します"),
    "hours_set_islamic": ("時刻法を {choice} に設定しました：sunshine は国の計算法による礼拝時刻"
                          "（ファジュルからイシャーまで）と、ラマダーン中の断食を表示します"),
    "hours_set_swahili": ("時刻法を {choice} に設定しました：sunshine はスワヒリ時間を表示します。"
                          "朝6時からの12時間と夕方6時からの12時間で、saa 1 asubuhiは午前7時です"),
    "hours_set_islamic_hanafi": ("時刻法を {choice} に設定しました：sunshine はハナフィー学派の"
                                 "遅いアスルで礼拝時刻を表示します"),
    "hours_set_islamic_shafii": ("時刻法を {choice} に設定しました：sunshine は国に関係なく、"
                                 "シャーフィイー学派のアスルで礼拝時刻を表示します"),
    "hours_set_method": ("時刻法を {choice} に設定しました：sunshine は国に関係なく、{name}の"
                         "計算法による礼拝時刻を表示します"),
    "hours_auto": "時刻法を auto（--lang sw では swahili、それ以外は none）に設定しました",

    # linecast culture
    "culture_description": "sky で描く星空の文化（どの伝統の星座と星の名前を使うか）を表示・設定",
    "culture_help_none": "言語に関係なく IAUの星空",
    "culture_help_auto": "保存した文化を消去し、言語に従う",
    "culture_natural": "--lang zh では chinese、それ以外は IAUの星空",
    "culture_run_to_fix": ("固定するには 'linecast culture NAME' を実行します。一覧は "
                           "'linecast culture --help' で表示できます。"),
    "culture_set_none": "星空の文化をオフにしました。sky は IAUの星座と名前を使います",
    "culture_set": ("星空の文化を {choice} に設定しました：すべての言語で、sky は{title}の星座と"
                    "星の名前を描きます"),
    "culture_auto": "星空の文化を auto（--lang zh では chinese、それ以外は IAUの星空）に設定しました",
}


# linecast doctor。ラベルは左の列にそろえるので短く、説明の句は
# 「; 」でつながるので文末の「。」を付けない
DOCTOR = {
    "paths": "パス",
    "terminal": "ターミナル",
    "preferences": "設定",
    "environment": "環境変数",
    "providers": "提供元",
    "version": "バージョン",
    "platform": "実行環境",
    "install": "インストール",
    "settings": "設定ファイル",
    "cache": "キャッシュ",
    "map_tiles": "地図タイル",
    "color": "色",
    "size": "サイズ",
    "icons": "アイコン",
    "glyph_check": "グリフ確認",
    "glyph_width": "グリフ幅",
    "theme": "テーマ",
    "right_to_left": "右から左",
    "script_check": "文字確認",
    "units": "単位",
    "wind": "風速",
    "clock": "時刻表示",
    "dewpoint": "露点",
    "week": "週の始まり",
    "dates": "日付",
    "digits": "数字",
    "location": "場所",
    "language": "言語",
    "calendar": "暦",
    "culture": "星空の文化",
    "hours": "時刻法",
    "install_temporary": "一時的 (get.sh)。残すには `pip install linecast`",
    "settings_exists": "あり、{keys}",
    "settings_ignored": "{name} (無視)",
    "settings_no_keys": "キーなし",
    "not_created": "未作成",
    "cache_exists": "あり、{count} ファイル、{size}",
    "more_than": "{count} 超",
    "cache_writable": "書き込み可",
    "cache_not_writable": "書き込み不可 ({reason})",
    "map_tiles_size": "うち {size} (上限 {cap}、maps の起動時に整理)",
    "cache_legacy": "以前の場所。これを削除すると ~/Library/Caches/linecast に移る",
    "size_unknown": "不明 (ターミナルではない)",
    "unset": "未設定",
    "set": "設定済み",
    "not_tty": "標準出力が tty ではない",
    "theme_classic": "固定パレット (--classic-colors)",
    "theme_probed": "ターミナルのパレット (問い合わせ済み)",
    "theme_not_tty": "固定パレット (問い合わせなし：標準出力が tty ではない)",
    "theme_no_answer": "固定パレット (ターミナルが問い合わせに応答しなかった)",
    "theme_tmux": "{name} 内。ターミナルのパレットの中継には tmux 3.6以降が必要",
    "icons_nerd": "nerd font (このターミナルはグリフを内蔵)",
    "icons_emoji": "emoji (対話型ターミナル。フォントがNerd Fontなら 'linecast icons nerd' を実行)",
    "icons_plain_not_tty": "plain (標準出力が tty ではない)",
    "icons_plain_console": ("plain (このコンソールが絵文字を表示できるかは不明。'linecast icons' "
                            "でセットを選択)"),
    "glyphs_measured": "このターミナル自身の応答",
    "glyphs_assumed": "推定。ターミナルが問い合わせに応答しなかった",
    "bidi_off": "並べ替えなし (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("linecastが配置した位置で、ターミナル (LINECAST_BIDI=terminal) が"
                          "各部分を並べ替えて文字をつなげる"),
    "bidi_terminal_known": "linecastが配置した位置で、{terminal} が各部分を並べ替えて文字をつなげる",
    "bidi_misplaces": ("{terminal} は右から左に書く文字に続く部分を右にずらして描き、linecast "
                       "では補正できない。ペルシア語、アラビア語、ヘブライ語には別のターミナルを"
                       "使うこと"),
    "bidi_reads_backwards": ("ペルシア語、アラビア語、ヘブライ語が逆順に見える場合は、ターミナル"
                             "自身の双方向表示がオフになっている：LINECAST_BIDI=linecast を設定"),
    "bidi_linecast": "linecastが文字を並べ替えてつなげ、送ったとおりに描くようターミナルに依頼",
    "bidi_tmux": ("tmux 内では、'set -g allow-passthrough on' がないとこの依頼は外側のターミナルに"
                  "届かない"),
    "tides_units": "潮汐 {units} ({source})",
    # 全角のセミコロン。行の一つは読点で区切った句を二つつなぐので、読点ではなくこれで区切る
    "joiner": "；",
    "location_auto": "auto (IPアドレスから推定)",
    "nothing_set": "設定なし",
    "providers_skipped": "省略 (--offline)",
}
