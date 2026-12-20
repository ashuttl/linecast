"""Hong Kong Chinese: only the words that differ from zh_Hant.py.

A key left out here reads as in Traditional Chinese, then English.
"""


LANGUAGE_NAME = "中文（香港）"


HELP = {
            "key_space": "空格鍵",
            "alert": "閱讀警告",
            "alerts": "警告圖層",
            "browser": "在瀏覽器中開啟警告",
}


WEATHER = {
               "alerts_unavailable": "未能取得警告資訊。",
               "alerts_stale": "警告資訊截至{when}，未能取得更新的資訊。",
               "on_two_days": "{first}及{second}",
               "from_day_to_day": "{first}至{last}",
               "tomorrow_and_day": "明日及{second}",
               "from_tomorrow_to_day": "明日至{last}",
               "on_tomorrow": "明日",
               "credit_alerts": "警告來源：{source}",
               "credit_current": "現時天氣來源：{source}",
               "chance": "降水概率 {p}",
               "chance_of": "降水概率 {p}",
               "space_to_now": "按空格鍵回到現在",
               "will_be_then": "最高氣溫{comparison}",
               "today_ref": "今日",
               "yesterday": "昨日",
               "tomorrow_subj": "明日最高氣溫",
               "today_subj": "今日最高氣溫",
               "early_tomorrow_morning": "明日清晨",
               "tomorrow_morning": "明早",
               "tomorrow_afternoon": "明日下午",
               "tomorrow_evening": "明日傍晚",
               "around_tomorrow": "明日{time}左右",
               "around_noon_tomorrow": "明日中午前後",
               # 上下午相同只寫一次：「上午7時至10時」
               "span_hours": "{start}至{to}",
               "span_hours_tomorrow": "明日{start}至{to}",
               "this_morning": "今早",
               "this_afternoon": "今日下午",
               "this_evening": "今日傍晚",
}


CONDITIONS = {
                  0: "天晴",
                  1: "大致天晴",
                  2: "天晴間中多雲",
                  "mostly_cloudy": "大致多雲",
                  3: "密雲",
                  61: "微雨",
                  80: "幾陣驟雨",
                  81: "驟雨",
                  82: "大驟雨",
                  95: "雷暴",
                  96: "雷暴",
                  99: "雷暴",
}


PRECIP = {
              61: "微雨",
              # Not the header's 幾陣驟雨: a few showers do not stop or turn
              80: "零散驟雨",
              81: "驟雨",
              82: "大驟雨",
              95: "雷暴",
              96: "雷暴",
              99: "雷暴",
}


RADAR = {
             "hint": "空格鍵 播放/暫停 · 捲動/←→ 逐格 · +/- 縮放 · 拖曳平移 / wasd · c 氣溫 · W 風 · t 主題 · S 衛星 · q 離開",
             "no_frames": "無雷達圖像",
}


MAPS = {
            "hov_transit": "公共交通路線",
            "hov_ramp": "支路",
            "hov_trunk": "主幹道",
            "profile_car": "駕車",
            "profile_bike": "單車",
            "poi_ferry": "渡輪 · 碼頭",
            "streets_unavailable": "地圖圖塊不可用 ({err})",
            "offline": "無地圖圖塊",
}


TIDES = {
             "space_to_now": "按空格鍵回到現在",
             "swell": "湧浪",
             "high": "高潮",
             "low": "低潮",
}


SUNSHINE = {
                "solar_noon": "日中天",
}


LUNAR_FESTIVALS = {
    "chinese_new_year": "農曆新年",
    "seollal": "農曆新年",
    "tet": "農曆新年",
}


SKY_CULTURES = {
    "tongan": "湯加",
}


# Hong Kong's metre (米, not Taiwan's 公尺), nautical mile (海里, not 浬),
# 地址 for an address, 沙特阿拉伯, 斯瓦希里, the map tiles as the maps
# name them here (地圖圖塊), and the Observatory's 警告 for an alert
CLI = {
    "blurb_weather": "現時天氣、當天氣溫曲線、預報和警告",
    "blurb_location": "固定地點，代替依 IP 地址推測的地點",
    "tides_metric_help": "潮高以米為單位",
    "maps_metric_help": "公制單位：公里和米",
    "tides_no_station": "100 海里內沒有潮位站，全球潮汐模式也未涵蓋此處（是否在內陸？）。",
    "language_epilog": ("語言：{codes}；地區變體：{variants}。其他兩字母的代碼留給以該語言發布內容的"
                        "資料來源（例如印度的警告），其餘部分仍用英語。地區設定的名稱也可以用："
                        "zh-TW 即 zh-Hant，pt_BR 即 pt。"),
    "units_help_metric": "所有地方都用攝氏、km/h（部分語言為 m/s）、mm 和米",
    "units_set_metric": "單位已設為 metric（攝氏、km/h 或 m/s、mm、米）",
    "wind_help_ms": "米每秒，不受其他單位影響",
    # Hagåtña as Hong Kong writes it, 阿加尼亞, where Taiwan has 亞加納
    "calendar_help_chamorro": "關島 — 從阿加尼亞上空首次可見眉月時起數夜",
    "calendar_help_islamic": ("烏姆古拉曆 — 依沙特阿拉伯官方規則推算的伊斯蘭曆日期，"
                              "含齋戒月、開齋節、宰牲節及其他節日"),
    "hours_help_swahili": "斯瓦希里時間：saa 1 asubuhi 為早上七點，saa 1 usiku 為晚上七點",
    "hours_set_swahili": ("計時法已設為 {choice}：sunshine 依斯瓦希里時間解讀一天：從早上六點起"
                          "十二小時，從晚上六點起十二小時，saa 1 asubuhi 為七點"),
}


DOCTOR = {
    "map_tiles": "地圖圖塊",
}
