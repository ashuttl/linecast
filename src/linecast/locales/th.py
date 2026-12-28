"""Thai.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "ไทย"


SETTINGS = {
    "script": "THAI",
    "capitals": False,
    "absolute_seasons": True,
    "calendar": "thai",
}


DAY_NAMES = ["จ.", "อ.", "พ.", "พฤ.", "ศ.", "ส.", "อา."]


FULL_DAY_NAMES = ["วันจันทร์", "วันอังคาร", "วันพุธ", "วันพฤหัสบดี", "วันศุกร์", "วันเสาร์", "วันอาทิตย์"]


MONTHS = ["ม.ค.", "ก.พ.", "มี.ค.", "เม.ย.", "พ.ค.", "มิ.ย.",
          "ก.ค.", "ส.ค.", "ก.ย.", "ต.ค.", "พ.ย.", "ธ.ค."]
FULL_MONTHS = ["มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน",
               "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม"]


# th.wikipedia's ปฏิทินอิหร่าน writes ฟัรวะรดีน and บะห์มัน; the other ten
# are transliterated the same way.
SOLAR_HIJRI_MONTHS = {
    "farvardin": "ฟัรวะรดีน",
    "ordibehesht": "ออร์ดีเบเฮชต์",
    "khordad": "โคร์ดาด",
    "tir": "ตีร์",
    "mordad": "มอร์ดาด",
    "shahrivar": "ชะห์รีวัร",
    "mehr": "เมห์ร",
    "aban": "อาบาน",
    "azar": "อาซัร",
    "dey": "เดย์",
    "bahman": "บะห์มัน",
    "esfand": "เอสฟันด์",
}


MOON_PHASES = ["จันทร์ดับ", "จันทร์เสี้ยวข้างขึ้น", "จันทร์ครึ่งดวงข้างขึ้น", "จันทร์ค่อนดวงข้างขึ้น",
               "จันทร์เต็มดวง", "จันทร์ค่อนดวงข้างแรม", "จันทร์ครึ่งดวงข้างแรม", "จันทร์เสี้ยวข้างแรม"]


HELP = {
    "settings": "การตั้งค่า",
    "save_settings": "บันทึกการเปลี่ยนแปลง",
    "unsaved": "ยังไม่ได้บันทึก",
    "saved": "บันทึกแล้ว",
    "settings_saved": "บันทึกเป็นค่าเริ่มต้นแล้ว",
    "hint_colors": "สี",
    "hint_mode": "โหมด",
    "hint_view": "สลับมุมมอง",
    "weather_views": "มุมมองพยากรณ์ / เดือน / ปี",
    "month_colors": "อุณหภูมิ / ส่วนต่างจากค่าเฉลี่ย",
    "history_refresh": "รีเฟรชประวัติรายชั่วโมง",
    "hint_help": "วิธีใช้",
    "key_wheel": "ล้อเมาส์",
    "key_space": "สเปซ",
    "key_hover": "ชี้",
    "key_click": "คลิก",
    "key_drag": "ลาก",
    "key_enter": "Enter",
    "forecast": "เลื่อนดูพยากรณ์",
    "now": "กลับสู่เวลาปัจจุบัน",
    "alert": "อ่านคำเตือน",
    "radar_hover": "อ่านคำเตือน อุณหภูมิ และลม",
    "browser": "เปิดคำเตือนในเบราว์เซอร์",
    "refresh": "อัปเดตพยากรณ์",
    "time30": "เลื่อนเวลาครั้งละ 30 นาที",
    "time15": "เลื่อนเวลาครั้งละ 15 นาที",
    "year": "มุมมองวัน / ปี",
    "bar_colors": "สีของแท่ง",
    "sun_times": "เวลาพระอาทิตย์ขึ้นและตก",
    "turn_moon": "หมุนดวงจันทร์",
    "hide_text": "ซ่อน / แสดงข้อความ",
    "calendar": "ดวงจันทร์ / ปฏิทิน",
    "months": "เลื่อนเดือน",
    "years": "เลื่อนปี",
    "days": "เลื่อนวัน",
    "ends": "จุดเริ่มต้น / จุดสิ้นสุด",
    "tide_views": "มุมมองวัน / เดือน / ปี / องค์ประกอบ",
    "tide_views_no_year": "มุมมองวัน / เดือน",
    "tide_times": "ระดับน้ำในชั่วโมงนั้น",
    "moon_times": "ข้างขึ้นข้างแรมและเวลาขึ้น / ตก",
    "day": "เปิดดวงจันทร์ของวันนั้น",
    "look": "มองไปรอบ ๆ",
    "target": "ไปยังวัตถุ; กดอีกครั้งไปยังเวลาขึ้น",
    "figures": "เส้น / ชื่อกลุ่มดาว",
    "cultures": "วัฒนธรรมท้องฟ้า",
    "calendars": "ปฏิทินดั้งเดิม",
    "play_time": "เวลา: ชั่วโมง / วัน / สัปดาห์ต่อวินาที",
    "compass": "เหนือ อีสาน ตะวันออก อาคเนย์ ใต้ หรดี ตะวันตก พายัพ",
    "zenith": "มองตรงขึ้นไป",
    "moon": "มองดวงจันทร์เมื่ออยู่เหนือขอบฟ้า",
    "frames": "เลื่อนทีละภาพและหยุด",
    "play": "เล่น / หยุด (กลับสู่ปัจจุบัน)",
    "temperature": "ชั้นอุณหภูมิ",
    "wind": "ชั้นลม",
    "alerts": "ชั้นคำเตือน",
    "theme": "เลือกธีม",
    "satellite": "เรดาร์ / ดาวเทียม",
    "help_title": "ปุ่มลัด",
    "help_close": "esc ปิด",
    "help_pan": "เลื่อน",
    "help_hover": "ดูชื่อ",
    "help_zoom": "ซูม",
    "help_search": "ค้นหา",
    "help_keys": "รายการนี้",
    "help_quit": "ออก",
}


WEATHER = {
    "month_temperature": "อุณหภูมิรายชั่วโมง",
    "month_departure": "ส่วนต่างจากค่าเฉลี่ยรายชั่วโมงช่วง {span}",
    "month_from_average": "{value} เทียบกับค่าเฉลี่ย",
    "month_at_average": "ค่าเฉลี่ย",
    "month_estimate": "ค่าประมาณล่าสุดจากแบบจำลอง",
    "month_repeat": "ชั่วโมงที่ซ้ำ: ค่าเฉลี่ยของทั้งสองค่า",
    "month_small": "มุมมองนี้ต้องมีอย่างน้อย {cols} คอลัมน์และ {rows} แถว",
    "month_loading": "กำลังโหลดประวัติรายชั่วโมง…",
    "month_unavailable": "ไม่มีประวัติรายชั่วโมง",
    "month_partial": "ไม่มีประวัติรายชั่วโมงบางส่วน",
    "month_average": "ค่าเฉลี่ย: เวลาเดียวกัน วันที่ห่างไม่เกินเจ็ดวัน ตลอดสิบปี",
    "month_rows": "เทอร์มินัลที่เตี้ยแสดงสองวันต่อแถว ชี้เพื่ออ่านทั้งสองวัน",
    "month_missing": "ชั่วโมงที่ขาดหายเว้นว่างไว้ ชั่วโมงที่ซ้ำใช้ค่าเฉลี่ย",
    "month_extremes": "คอลัมน์ขวา: ค่ารายชั่วโมงต่ำสุดและสูงสุดของแต่ละแถว",
    "today": "วันนี้",
    "today_short": "วันนี้",
    "forecast_stale": "พยากรณ์นี้เป็นของ{day} ไม่สามารถดึงพยากรณ์ที่ใหม่กว่าได้",
    "forecast_stale_at": "พยากรณ์นี้เป็นของ{day} ไม่สามารถดึงพยากรณ์ที่ใหม่กว่าได้เมื่อ {time}",
    "forecast_fetching": "กำลังดึงพยากรณ์ที่ใหม่กว่า…",
    "loading": "กำลังโหลด",
    "alerts_unavailable": "ไม่สามารถตรวจสอบการแจ้งเตือนได้",
    "alerts_stale": "การแจ้งเตือน ณ {when} ไม่สามารถตรวจสอบการแจ้งเตือนที่ใหม่กว่าได้",
    "retry_run": "เรียกใช้อีกครั้งเพื่อลองใหม่",
    "retry_key": "กด r เพื่อลองใหม่",
    "credit_forecast": "ข้อมูลสภาพอากาศจาก {source}",
    "credit_alerts": "การแจ้งเตือนจาก {source}",
    "credit_current": "สภาพอากาศปัจจุบันจาก {source}",
    "credit_observed": "สังเกตเมื่อ {time} ที่ {place} ห่าง {distance}",
    "unit_kmh": "กม./ชม.",
    "unit_kn": "นอต",
    "unit_mm": "มม.",
    "unit_km": "กม.",
    "unit_cm": "ซม.",
    "feels": "รู้สึกเหมือน",
    "wind": "ลม",
    "gusts": "กระโชก",
    "humidity": "ความชื้น",
    "chance": "โอกาส {p}",
    "chance_of": "โอกาสเกิด{what} {p}",
    "cloud": "เมฆ {p}",
    "heaviest_around": "หนักสุดราว {time}",
    "amount_between": "{amount} ระหว่าง {a} ถึง {b}",
    "amount_all_day": "{amount} ตลอดทั้งวัน",
    "dew_pt": "จุดน้ำค้าง",
    "uv": "UV",
    "aqi": "AQI",
    # Thai sets units off with a space: 0.3 mm, 0.12 นิ้ว.
    "metric_unit_sep": "\u00a0",
    "precip_inch": " นิ้ว",
    "until": "จนถึง {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": "",
    "sentence_join": "  ",
    # Feels-like line
    "feels_humid": "ความชื้นสูงทำให้รู้สึกอุ่นขึ้น",
    "feels_sun": "แดดทำให้รู้สึกอุ่นขึ้น",
    "feels_wind": "ลมทำให้รู้สึกเย็นลง",
    "feels_dry": "อากาศแห้งทำให้รู้สึกเย็นลง",
    "feels_wind_cold": "ลมทำให้รู้สึกหนาวขึ้น",
    "feels_dry_cold": "อากาศแห้งทำให้รู้สึกหนาวขึ้น",
    # Comparative line
    "same_temp": "ใกล้เคียงกับ{ref_day}",
    "bit_warmer": "สูงกว่า{ref_day}เล็กน้อย",
    "bit_cooler": "ต่ำกว่า{ref_day}เล็กน้อย",
    "warmer": "สูงกว่า{ref_day}",
    "cooler": "ต่ำกว่า{ref_day}",
    "much_warmer": "สูงกว่า{ref_day}มาก",
    "much_cooler": "ต่ำกว่า{ref_day}มาก",
    "today_subj": "อุณหภูมิสูงสุดวันนี้",
    "tomorrow_subj": "อุณหภูมิสูงสุดพรุ่งนี้",
    "yesterday": "เมื่อวาน",
    "today_ref": "วันนี้",
    "will_be": "{subject}จะ{comparison}",
    # Precipitation line
    "ending": "คาดว่า{desc}จะหยุด{time}",
    "continuing": "คาดว่า{desc}จะต่อเนื่องตลอดวัน",
    "ending_becoming": "คาดว่า{desc}จะเปลี่ยนเป็น{peak}{peak_time} และหยุด{time}",
    "continuing_becoming": "คาดว่า{desc}จะเปลี่ยนเป็น{peak}{peak_time} และต่อเนื่องตลอดวัน",
    "starting": "คาดว่าจะมี{desc}{time}",
    "starting_becoming": "คาดว่าจะมี{desc}{time} และเปลี่ยนเป็น{peak}{peak_time}",
    "shortly": "ในไม่ช้า",
    "in_about_an_hour": "ในอีกราว 1 ชั่วโมง",
    "in_a_couple_hours": "ในอีกไม่กี่ชั่วโมง",
    "around": "ราว {time}",
    "around_noon": "ช่วงเที่ยง",
    # Tomorrow's hours and a span of hours, for rain and snow:
    # "พรุ่งนี้ตั้งแต่ 07.00 ถึง 10.00 น.", with "น." said once.  The space
    # before a figure goes with the figure, so that noon and midnight
    # join the word before them: "ถึงเที่ยงคืน"
    "around_tomorrow": "พรุ่งนี้ราว {time}",
    "hour_from": " {time}",
    "hour_to": " {time}",
    "span_hours": "ตั้งแต่{from} ถึง{end}",
    "span_hours_tomorrow": "พรุ่งนี้ตั้งแต่{from} ถึง{end}",
    "around_midnight": "ราวเที่ยงคืน",
    "around_noon_tomorrow": "พรุ่งนี้ช่วงเที่ยง",
    "noon_from": "เที่ยง",
    "noon_to": "เที่ยง",
    "midnight_from": "เที่ยงคืน",
    "midnight_to": "เที่ยงคืน",
    "overnight": "ช่วงกลางคืน",
    "early_tomorrow_morning": "เช้ามืดพรุ่งนี้",
    "tomorrow_morning": "พรุ่งนี้เช้า",
    "tomorrow_afternoon": "พรุ่งนี้บ่าย",
    "tomorrow_evening": "พรุ่งนี้เย็น",
    "on_day": "วัน{day}",
    # Past precip
    "past_precip": "ในช่วง 24\u00a0ชั่วโมงที่ผ่านมามี{ptype}ตก {amt}",
    "snow": "หิมะ",
    "rain": "ฝน",
    "mixed_precip": "ฝนปนหิมะ",
    # Daily precip types
    "Snow": "หิมะ",
    "Rain": "ฝน",
    "Mix": "ผสม",
    "alert_unnamed": "ไม่ทราบชื่อ",
    # Alert modal hints
    "q_to_close": "q ปิด",
    "o_to_open": "o เปิดในเบราว์เซอร์",
    "scroll": "เลื่อน",
    "space_to_now": "space กลับสู่ปัจจุบัน",
    # Historical comparison
    "hist_near_avg": "ใกล้เคียงค่าปกติ",
    "hist_above_avg": "สูงกว่าค่าปกติ {diff}",
    "hist_below_avg": "ต่ำกว่าค่าปกติ {diff}",
    "avg": "ค่าปกติ",
    "of_water": "เป็นน้ำ {amt}",
    "degrees": "{n}\u00a0องศา",
    "warmer_by": "สูงกว่า{ref_day} {diff}",
    "cooler_by": "ต่ำกว่า{ref_day} {diff}",
    "starting_chance": "อาจมี{desc}{time}",
    "starting_chance_becoming": "อาจมี{desc}{time} และเปลี่ยนเป็น{peak}{peak_time}",
    "starting_sure": "จะมี{desc}{time}",
    "starting_sure_becoming": "จะมี{desc}{time} และเปลี่ยนเป็น{peak}{peak_time}",
    "continuing_night": "คาดว่า{desc}จะต่อเนื่องตลอดคืน",
    "continuing_night_becoming": "คาดว่า{desc}จะเปลี่ยนเป็น{peak}{peak_time} และต่อเนื่องตลอดคืน",
    "more_later": "จะมี{desc}อีกครั้ง{time}",
    "starting_ending": "{sentence} ก่อนจะหยุด{time}",
    # "ภายในช่วงเวลาดังกล่าว", for a deadline the sentence before has named
    "same_time_by": "ช่วงเวลาดังกล่าว",
    "snow_about": "ราว {amt}",
    "snow_about_inch": "ราว 1 นิ้ว",
    "snow_under_inch": "ไม่ถึง 1 นิ้ว",
    "snow_by": "หิมะจะสะสม{amount} ภายใน{time}",
    "snow_first": "ก่อนหน้านั้นหิมะจะสะสม{amount}",
    "snow_more_ending": "{sentence} หลังสะสมเพิ่มอีก{amount}",
    "snow_more_by": "{sentence} และจะสะสมเพิ่มอีก{amount} ภายใน{time}",
    "snow_in_all": "{sentence} สะสมรวม{amount}",
    "fog_ending": "คาดว่าหมอกจะสลายตัว{time}",
    "fog_continuing": "คาดว่าหมอกจะปกคลุมตลอดวัน",
    "fog_continuing_night": "คาดว่าหมอกจะปกคลุมตลอดคืน",
    "fog_starting": "จะมีหมอก{time}",
    "fog_starting_ending": "จะมีหมอก{time} และจะสลายตัว{end}",
    "then_early_morning": "ตอนเช้ามืด",
    "then_morning": "ตอนเช้า",
    "then_later_morning": "ช่วงสาย",
    "then_afternoon": "ตอนบ่าย",
    "then_later_afternoon": "ช่วงบ่ายแก่",
    "then_evening": "ตอนเย็น",
    "then_later_evening": "ช่วงค่ำ",
    "this_morning": "เช้านี้",
    "this_afternoon": "บ่ายนี้",
    "this_evening": "เย็นนี้",
    "tonight": "คืนนี้",
    "sky_clearing": "ท้องฟ้าจะแจ่มใสขึ้น{time}",
    "sky_clouding": "ท้องฟ้าจะมีเมฆมากขึ้น{time}",
    "on_full_day": "ใน{day}",
    "rain_next_chance": "อาจมี{desc}{time}",
    "rain_next_likely": "คาดว่าจะมี{desc}{time}",
    "rain_next": "จะมี{desc}{time}",
    "on_two_days": "ใน{first}และ{second}",
    "from_day_to_day": "ตั้งแต่{first}ถึง{last}",
    "rain_run_heaviest": "{sentence} โดยจะตกหนักที่สุด{day}",
    "tomorrow_and_day": "พรุ่งนี้และ{second}",
    "from_tomorrow_to_day": "ตั้งแต่พรุ่งนี้ถึง{last}",
    "on_tomorrow": "พรุ่งนี้",
    "rain_run_with": "{sentence} และจะมี{with}{day}",
    "rain_run_then": "{sentence} แล้วจะเปลี่ยนเป็น{with}{day}",
    "rain_run_heaviest_with": "{sentence} โดยจะตกหนักที่สุด{day} และมี{with}",
    "gusts_to": "{time}จะมีลมกระโชกแรงถึง {speed}",
    "with_gusts": "{sentence} พร้อมลมกระโชกแรงถึง {speed}",
    "freeze_tonight": "{time}อุณหภูมิจะลดลงต่ำกว่าจุดเยือกแข็ง ต่ำสุด {temp}",
    "freeze_light": "{time}อุณหภูมิจะลดลงต่ำกว่าจุดเยือกแข็ง",
    "feels_ahead_hot": "{time}จะรู้สึกร้อนถึง {temp}",
    "feels_ahead_hot_humid": "ความชื้นสูงจะทำให้{time}รู้สึกร้อนถึง {temp}",
    "feels_ahead_hot_sun": "แดดจะทำให้{time}รู้สึกร้อนถึง {temp}",
    "feels_ahead_cold": "{time}จะรู้สึกหนาวถึง {temp}",
    "feels_ahead_cold_wind": "ลมจะทำให้{time}รู้สึกหนาวถึง {temp}",
    "will_be_then": "อุณหภูมิสูงสุดจะ{comparison}",
    "high_up_to": "{time}อุณหภูมิจะสูงขึ้นถึง {temp}",
    "high_only_up_to": "{time}อุณหภูมิจะสูงสุดเพียง {temp}",
    "highs_warmer": "อุณหภูมิจะสูงขึ้น{day}",
    "highs_cooler": "อุณหภูมิจะลดลง{day}",
    "highs_much_warmer": "อุณหภูมิจะสูงขึ้นมาก{day}",
    "highs_much_cooler": "อุณหภูมิจะลดลงมาก{day}",
    "highs_then_cooler": "{change} แล้วจะลดลงอีกครั้ง{then}",
    "highs_then_warmer": "{change} แล้วจะสูงขึ้นอีกครั้ง{then}",
}


CONDITIONS = {
    0: "ท้องฟ้าแจ่มใส", 1: "ท้องฟ้าโปร่ง", 2: "มีเมฆบางส่วน", 3: "เมฆเต็มท้องฟ้า",
    45: "หมอก", 48: "หมอกเยือกแข็ง",
    51: "ฝนละอองเบา", 53: "ฝนละออง", 55: "ฝนละอองหนัก",
    56: "ฝนละอองเยือกแข็ง", 57: "ฝนละอองเยือกแข็ง",
    61: "ฝนเล็กน้อย", 63: "ฝน", 65: "ฝนหนัก",
    66: "ฝนเยือกแข็ง", 67: "ฝนเยือกแข็ง",
    71: "หิมะเล็กน้อย", 73: "หิมะ", 75: "หิมะหนัก", 77: "เม็ดหิมะ",
    80: "ฝนซู่เล็กน้อย", 81: "ฝนซู่", 82: "ฝนซู่หนัก",
    85: "หิมะโปรยปราย", 86: "หิมะตกหนักเป็นช่วง",
    95: "ฝนฟ้าคะนอง", 96: "ฝนฟ้าคะนอง", 99: "ฝนฟ้าคะนอง",
    "mostly_cloudy": "มีเมฆเป็นส่วนมาก",
}


PRECIP = {
    51: "ฝนละออง", 53: "ฝนละออง", 55: "ฝนละอองหนัก",
    56: "ฝนละอองเยือกแข็ง", 57: "ฝนละอองเยือกแข็ง",
    61: "ฝนเล็กน้อย", 63: "ฝน", 65: "ฝนหนัก",
    66: "ฝนเยือกแข็ง", 67: "ฝนเยือกแข็ง",
    71: "หิมะเล็กน้อย", 73: "หิมะ", 75: "หิมะหนัก", 77: "เม็ดหิมะ",
    80: "ฝนซู่เล็กน้อย", 81: "ฝนซู่", 82: "ฝนซู่หนัก",
    85: "หิมะโปรยปราย", 86: "หิมะตกหนักเป็นช่วง",
    95: "ฝนฟ้าคะนอง", 96: "ฝนฟ้าคะนอง", 99: "ฝนฟ้าคะนอง",
}


# Thai abbreviates the days as "พ.", which running text does not;
# the sentence names the day in full
ON_DAY = {0: "ในวันจันทร์", 1: "ในวันอังคาร", 2: "ในวันพุธ", 3: "ในวันพฤหัสบดี",
          4: "ในวันศุกร์", 5: "ในวันเสาร์", 6: "ในวันอาทิตย์"}


LOCATIONS = {
    "locations": "สถานที่",
    "add": "เพิ่มสถานที่",
    "clear": "ล้างสถานที่ล่าสุด",
    "loading": "กำลังโหลด {name}…",
    "failed": "โหลดสภาพอากาศสำหรับ {name} ไม่ได้ โปรดลองอีกครั้ง",
    "save": "ตั้ง {name} เป็นค่าเริ่มต้น",
    "saved": "ตั้ง {name} เป็นสถานที่เริ่มต้นสำหรับทุกมุมมองแล้ว",
    "save_failed": "บันทึกสถานที่เริ่มต้นไม่ได้ โปรดลองอีกครั้ง",
    "place_failed": "โหลด {name} ไม่ได้ โปรดลองอีกครั้ง",
}


RADAR = {
    "loading": "กำลังโหลด…",
    "hint": "space เล่น/หยุด · เลื่อน/←→ ทีละภาพ · +/- ซูม · ลากเพื่อเลื่อน / wasd · 1 อุณหภูมิ · 2 ลม · c ธีม · v ดาวเทียม · q ออก",
    "theme": "ธีม",
    "now": "ขณะนี้",
    "near": "{dist} {unit} ทางทิศ{dir}ของ{name}",
    "unit_km": "กม.",
    "compass": "เหนือ ตะวันออกเฉียงเหนือ ตะวันออก ตะวันออกเฉียงใต้ ใต้ ตะวันตกเฉียงใต้ ตะวันตก ตะวันตกเฉียงเหนือ",
    "forecast": "พยากรณ์",
    "echo_pct": "กลุ่มฝน {pct}%",
    "cloud_pct": "เมฆ {pct}%",
    "water": "น้ำ",
    "radar_unavailable": "เรดาร์ใช้งานไม่ได้ ({err})",
    "credit_model": "แบบจำลองฝนจาก {source} (ที่นี่ไม่มีเรดาร์)",
    "no_frames": "ไม่มีภาพเรดาร์",
}


MAPS = {
    "unit_m": "ม.",
    "unit_km": "กม.",
    "unit_ft": "ฟุต",
    "hint": "wasd · v มุมมอง · / ค้นหา · ? วิธีใช้",
    "hint_route": "r เส้นทาง · n ล้าง",
    "credit_terrain": "ภูมิประเทศ: {source}",
    "credit_lights": "แสงไฟ: {source}",
    "credit_clouds": "เมฆ: {source}",
    "credit_lake_depths": "ความลึกน้ำ: {source}",
    "credit_directions": "เส้นทาง {source}",
    "unavailable": "ข้อมูลภูมิประเทศใช้งานไม่ได้ ({err})",
    "streets_unavailable": "ไทล์แผนที่ใช้งานไม่ได้ ({err})",
    "offline": "ไม่มีไทล์",
    "mode_terrain": "ภูมิประเทศ",
    "mode_street": "ถนน",
    # The place may arrive in Latin letters, which Thai sets off with a space
    "sun_over": "ดวงอาทิตย์อยู่เหนือ {place}",
    "search_prompt": "ค้นหาสถานที่",
    "search_dest_prompt": "ค้นหาปลายทาง",
    "search_origin_prompt": "ค้นหาจุดเริ่มต้น",
    "search_hint": "↑↓ เลือก · enter ไป · esc ปิด",
    "search_none": "ไม่พบผลลัพธ์",
    "search_error": "ค้นหาใช้งานไม่ได้",
    "dir_wait": "กำลังค้นหาเส้นทาง…",
    "dir_none": "ไม่พบเส้นทาง",
    "dir_unavailable": "เส้นทางใช้งานไม่ได้",
    "profile_car": "ขับรถ",
    "profile_bike": "จักรยาน",
    "profile_foot": "เดิน",
    "dir_from": "จาก",
    "dir_to": "ถึง",
    "dir_mode": "วิธี",
    "steps_hint": "↑↓ ขั้นตอน · esc ปิด",
    "help_zoom_pointer": "ซูมที่ตัวชี้",
    "help_reset": "กลับจุดเริ่มต้น",
    "help_view": "ถนน · ภูมิประเทศ",
    "help_labels": "ป้ายชื่อและเส้น",
    "help_sky": "แสงกลางวันและเมฆ",
    "sky_daylight": "แสงกลางวัน",
    "sky_clouds": "เมฆ",
    "help_spin": "หมุนลูกโลก",
    "help_directions": "เส้นทาง",
    "help_origin": "ตั้งจุดเริ่มต้น",
    "help_profile": "วิธีเดินทาง",
    "poi_airport": "สนามบิน",
    "poi_peak": "ยอดเขา",
    "poi_station": "สถานี",
    "poi_hospital": "โรงพยาบาล",
    "poi_civic": "ราชการ · โรงเรียน",
    "poi_lodging": "ที่พัก",
    "poi_notable": "พิพิธภัณฑ์ · แหล่งท่องเที่ยว",
    "poi_worship": "ศาสนสถาน",
    "poi_ferry": "เรือข้ามฟาก · ท่าเรือ",
    "poi_other": "สถานที่",
    "poi_capital": "เมืองหลวง",
    "hov_motorway": "มอเตอร์เวย์",
    "hov_ramp": "ทางเชื่อม",
    "hov_trunk": "ทางหลวงสายหลัก",
    "hov_primary": "ถนนสายหลัก",
    "hov_secondary": "ถนนสายรอง",
    "hov_minor": "ถนน",
    "hov_service": "ทางบริการ",
    "hov_path": "ทางเดิน",
    "hov_rail": "ทางรถไฟ",
    "hov_transit": "เส้นทางขนส่ง",
    "hov_ferry": "เรือข้ามฟาก",
    "hov_river": "แม่น้ำ",
    "hov_stream": "ลำธาร",
    "hov_runway": "ทางวิ่ง",
    "hov_taxiway": "ทางขับ",
    "hov_border": "พรมแดน",
    "hov_coast": "ชายฝั่ง",
    "hov_water": "แหล่งน้ำ",
    "hov_park": "สวนสาธารณะ",
    "hov_building": "อาคาร",
    "hov_urban": "เขตเมือง",
}


TIDES = {
    "space_to_now": "space กลับสู่ปัจจุบัน",
    "waves": "คลื่น",
    "swell": "คลื่นใต้น้ำ",
    "water": "น้ำ",
    "tide_model": "แบบจำลองน้ำขึ้นน้ำลง Open-Meteo",
    "model_point": "แบบจำลองน้ำขึ้นน้ำลง",
    "station_id": "สถานี {id}",
    "loading": "กำลังโหลด",
    "no_tides": "ไม่มีการพยากรณ์น้ำขึ้นน้ำลงสำหรับ {name}",
    "load_failed": "โหลดข้อมูลน้ำขึ้นน้ำลงสำหรับ {name} ไม่ได้ โปรดลองอีกครั้ง",
    "high": "น้ำขึ้น",
    "low": "น้ำลง",
    "no_data": "ไม่มีข้อมูลน้ำขึ้นน้ำลง",
    "flood_stage": "ระดับเริ่มท่วม",
    "highest_on": "สูงสุด {h} {date}",
    "predicted": "พยากรณ์",
    "measured": "วัดได้",
    "modeled": "แบบจำลอง",
    "makeup_headline": "สิ่งที่ทำให้น้ำขึ้นน้ำลงที่นี่",
    "makeup_twice": "วันละสองครั้ง",
    "makeup_once": "วันละครั้ง",
    "makeup_moon": "ดวงจันทร์",
    "makeup_sun": "ดวงอาทิตย์",
    "makeup_distance": "ระยะห่างของดวงจันทร์",
    # "Tilt" is standing north or south of the equator: เฉียง, not เอียง (a tilted axis).
    "makeup_moon_tilt": "ดวงจันทร์เฉียงเหนือ-ใต้",
    "makeup_sun_tilt": "ดวงอาทิตย์เฉียงเหนือ-ใต้",
    # The spaces are phrase breaks: the view wraps these lines only at spaces.
    "makeup_key_size": "ความสูงแต่ละค่า คือครึ่งหนึ่งของความต่างระหว่างน้ำลงกับน้ำขึ้น ที่เกิดจากสาเหตุนั้น",
    "makeup_key_gain": "× เทียบความสูงนั้น กับความสูงจากสาเหตุเดียวกัน ในมหาสมุทรอุดมคติ",
    "makeup_key_sea": "รูปร่างและความลึกของทะเลที่นี่ ทำให้ความสูงนั้นมากขึ้นหรือน้อยลง",
    "makeup_key_phases": "จันทร์ดับ จันทร์เต็มดวง",
    # ก for ใกล้: one consonant, with no mark above or below it.
    "makeup_mark_near": "ก",
    "makeup_key_near": "ดวงจันทร์ใกล้โลกที่สุด",
    "makeup_key_far": "เฉียงเหนือสุด ใต้สุด",
    "makeup_key_equator": "ตรงเส้นศูนย์สูตร",
}


SUNSHINE = {
    "today": "วันนี้",
    "in_day": "อีก {n} วัน",
    "in_days": "อีก {n} วัน",
    "day_ago": "{n} วันก่อน",
    "days_ago": "{n} วันก่อน",
    "sky_night": "กลางคืน",
    "sky_astronomical": "แสงสนธยาดาราศาสตร์",
    "sky_nautical": "แสงสนธยาเดินเรือ",
    "sky_civil": "แสงสนธยาพลเรือน",
    "sky_day": "กลางวัน",
    "midnight_sun": "พระอาทิตย์เที่ยงคืน",
    "polar_night": "คืนขั้วโลก",
    "solar_noon": "เที่ยงวันสุริยะ",
    "sunrise": "ดวงอาทิตย์ขึ้น",
    "sunset": "ดวงอาทิตย์ตก",
}


# Thai's dotted abbreviations (ม.ค.) truncate badly at three
# characters; the dotless short forms are the ones used where
# space is tight.
CHART_MONTHS = ["มค", "กพ", "มีค", "เมย", "พค", "มิย",
                "กค", "สค", "กย", "ตค", "พย", "ธค"]


HOURS = {"night": "กลางคืน", "in_time": "อีก {dur}", "koku": "1 โคกุ", "fast": "ถือศีลอด",
         "midnight": "เที่ยงคืน", "iftar": "ละศีลอด",
         "candles": "จุดเทียน", "candle_lighting": "เวลาจุดเทียน"}


# The time of day, then the strokes of the bell; the full name adds the
# animal's hour, ยาม as for the Thai watches of the night.
EDO_HOURS = {
    "ake_mutsu": "รุ่งหก",
    "ake_mutsu_full": "รุ่งหก ยามกระต่าย",
    "asa_itsutsu": "เช้าห้า",
    "asa_itsutsu_full": "เช้าห้า ยามมังกร",
    "asa_yotsu": "เช้าสี่",
    "asa_yotsu_full": "เช้าสี่ ยามงู",
    "hiru_kokonotsu": "เที่ยงเก้า",
    "hiru_kokonotsu_full": "เที่ยงเก้า ยามม้า",
    "hiru_yatsu": "กลางวันแปด",
    "hiru_yatsu_full": "กลางวันแปด ยามแพะ",
    "yuu_nanatsu": "เย็นเจ็ด",
    "yuu_nanatsu_full": "เย็นเจ็ด ยามลิง",
    "kure_mutsu": "ค่ำหก",
    "kure_mutsu_full": "ค่ำหก ยามไก่",
    "yoru_itsutsu": "คืนห้า",
    "yoru_itsutsu_full": "คืนห้า ยามสุนัข",
    "yoru_yotsu": "คืนสี่",
    "yoru_yotsu_full": "คืนสี่ ยามหมู",
    "yoru_kokonotsu": "เที่ยงคืนเก้า",
    "yoru_kokonotsu_full": "เที่ยงคืนเก้า ยามหนู",
    "yoru_yatsu": "คืนแปด",
    "yoru_yatsu_full": "คืนแปด ยามวัว",
    "akatsuki_nanatsu": "ใกล้รุ่งเจ็ด",
    "akatsuki_nanatsu_full": "ใกล้รุ่งเจ็ด ยามเสือ",
}


MOON = {
    "illuminated": "สว่าง {pct}%",
    "age": "คืนที่ {age} / {total}",
    "lunar_age": "ดวงจันทร์อายุ {age} วัน",
    "up_now": "อยู่บนท้องฟ้า",
    "above_horizon": "{alt}° เหนือขอบฟ้า",
    "below_horizon": "ใต้ขอบฟ้า",
    "moonrise": "ดวงจันทร์ขึ้น",
    "moonset": "ดวงจันทร์ตก",
    "in_days": "อีก {days} วัน",
    "begins_at_sunset": "เริ่มเมื่อพระอาทิตย์ตก",
    "in_time": "อีก {dur}",
    "year_day": "วันที่ {n} จาก {total} ของปี",
    "week_of_summer": "สัปดาห์ที่ {n} ของฤดูร้อน",
    "week_of_winter": "สัปดาห์ที่ {n} ของฤดูหนาว",
    "light_of_moon": "ข้างขึ้น",
    "dark_of_moon": "ข้างแรม",
    "good_for": "เหมาะสำหรับ{things}",
    "hold_off": "งดเว้น{things}",
    "light_good": "หว่านพืชเหนือดิน ต่อกิ่ง ย้ายปลูก",
    "light_hold": "พืชหัว",
    "dark_good": "พืชหัว ตัดแต่งกิ่ง ถอนวัชพืช",
    "dark_hold": "หว่านพืชเหนือดิน",
    "solunar_major": "โซลูนาร์ช่วงหลัก",
    "solunar_minor": "ช่วงรอง",
    "spring_equinox": "วสันตวิษุวัต",
    "summer_solstice": "ครีษมายัน",
    "autumn_equinox": "ศารทวิษุวัต",
    "winter_solstice": "เหมายัน",
    "animal_year": "ปี{animal}",
    "wan_phra": "วันพระ",
    "wan_phra_today": "วันนี้วันพระ",
    # The Chinese calendar's date, day before month as Thai writes a
    # date; the leap month is the อธิกมาส
    "lunar_date": "วันที่ {day} เดือน {month}",
    "lunar_date_leap": "วันที่ {day} เดือน {month} (อธิกมาส)",
    "lunar_month_start": "เดือน{month}",
    # The era before the year, as Thai writes ฮ.ศ. and พ.ศ.
    "hijri_date": "{day} {month} {era} {year}",
    "hijri_era": "ฮ.ศ.",
    "year_turn": "โนว์รูซ {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "โรชโฮเดช {month}",
}


MOON_CALENDARS = {
    "chinese": "จีน",
    "japanese": "ญี่ปุ่น",
    "korean": "เกาหลี",
    "vietnamese": "เวียดนาม",
    "thai": "ไทย",
    "hawaiian": "ฮาวาย",
    "samoan": "ซามัว",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "ฮิจเราะห์",
    "hebrew": "ฮีบรู",
    "icelandic": "ไอซ์แลนด์",
    "almanac": "Old Farmer's Almanac",
    "none": "ไม่มี",
}


# The terms by their Mandarin names, as th.wikipedia's สารท (ปฏิทินจีน)
# writes them, with 小 as เสี่ยว throughout; 清明 is เช็งเม้ง, the name
# Thai knows it by.
SOLAR_TERMS = {
    "spring_equinox": "ชุนเฟิน",
    "clear_and_bright": "เช็งเม้ง",
    "grain_rain": "กู๋อวี่",
    "start_of_summer": "ลี่เซี่ย",
    "grain_buds": "เสี่ยวหม่าน",
    "grain_in_ear": "หมางจ้ง",
    "summer_solstice": "เซี่ยจื้อ",
    "minor_heat": "เสี่ยวสู่",
    "major_heat": "ต้าสู่",
    "start_of_autumn": "ลี่ชิว",
    "end_of_heat": "ฉูสู่",
    "white_dew": "ไป๋ลู่",
    "autumn_equinox": "ชิวเฟิน",
    "cold_dew": "หานลู่",
    "frosts_descent": "ซวางเจี้ยง",
    "start_of_winter": "ลี่ตง",
    "minor_snow": "เสี่ยวเสวี่ย",
    "major_snow": "ต้าเสวี่ย",
    "winter_solstice": "ตงจื้อ",
    "minor_cold": "เสี่ยวหาน",
    "major_cold": "ต้าหาน",
    "start_of_spring": "ลี่ชุน",
    "rain_water": "อวี๋สุ่ย",
    "awakening_of_insects": "จิงเจ๋อ",
}


# China's festivals as Thailand keeps them (ตรุษจีน, ไหว้พระจันทร์);
# Korea's and Japan's by the Royal Society's transcription; Vietnam's
# new year is ตรุษญวน.  Three Vietnamese names have no Thai form and
# stay in Vietnamese.
LUNAR_FESTIVALS = {
    "chinese_new_year": "ตรุษจีน",
    "lantern_festival": "เทศกาลโคมไฟ",
    "dragon_boat": "เทศกาลไหว้บ๊ะจ่าง",
    "qixi": "เทศกาลชีซี",
    "mid_autumn": "เทศกาลไหว้พระจันทร์",
    "double_ninth": "เทศกาลฉงหยาง",
    "tsukimi": "สึกิมิ",
    "jusanya": "จูซันยะ",
    "seollal": "ซ็อลลัล",
    "daeboreum": "แทโบรึม",
    "dano": "ทาโน",
    "chuseok": "ชูซ็อก",
    "tet": "ตรุษญวน",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "วันรำลึกกษัตริย์หุ่ง",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "เทศกาลไหว้พระจันทร์",
    "kitchen_gods": "วันส่งเจ้าเตา",
}


THAI_FESTIVALS = {
    "makha": "มาฆบูชา",
    "visakha": "วิสาขบูชา",
    "asalha": "อาสาฬหบูชา",
    "khao_phansa": "เข้าพรรษา",
    "ok_phansa": "ออกพรรษา",
    "loy_krathong": "ลอยกระทง",
    "songkran": "สงกรานต์",
}


PACIFIC_COUNSEL = {
    "source": "ที่มา: {site}",
}


ZODIAC = {
    "rat": "ชวด",
    "ox": "ฉลู",
    "tiger": "ขาล",
    "rabbit": "เถาะ",
    "dragon": "มะโรง",
    "snake": "มะเส็ง",
    "horse": "มะเมีย",
    "goat": "มะแม",
    "monkey": "วอก",
    "rooster": "ระกา",
    "dog": "จอ",
    "pig": "กุน",
}


# As Thai Muslims and the Sheikhul Islam Office write them (รอมฎอน,
# เชาวาล, ซุลฮิจญะฮ์), ญ for the jim throughout.
HIJRI_MONTHS = {
    "muharram": "มุฮัรรอม",
    "safar": "ซอฟัร",
    "rabi_al_awwal": "รอบีอุลเอาวัล",
    "rabi_al_thani": "รอบีอุลอาคิร",
    "jumada_al_ula": "ญะมาดิลอูลา",
    "jumada_al_thani": "ญะมาดิลอาคิร",
    "rajab": "รอญับ",
    "shaban": "ชะอ์บาน",
    "ramadan": "รอมฎอน",
    "shawwal": "เชาวาล",
    "dhu_al_qadah": "ซุลเกาะอ์ดะฮ์",
    "dhu_al_hijjah": "ซุลฮิจญะฮ์",
}


HIJRI_OBSERVANCES = {
    "new_year": "ปีใหม่อิสลาม",
    "ashura": "วันอาชูรออ์",
    "mawlid": "เมาลิดนบี",
    "ramadan": "เริ่มเดือนรอมฎอน",
    "qadr": "ลัยละตุลก็อดร์",
    "eid_fitr": "อีดิลฟิฏรี",
    "arafah": "วันอะรอฟะฮ์",
    "eid_adha": "อีดิลอัฎฮา",
}


# โนว์รูซ and แชฮอร์แชมเบซูรี are th.wikipedia's titles; the rest
# transliterated.
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "โนว์รูซ",
    "sizdah_bedar": "ซีซดะฮ์เบดาร์",
    "tirgan": "ตีร์กาน",
    "mehregan": "เมห์รกาน",
    "yalda": "คืนยัลดา",
    "sadeh": "ซาเดห์",
    "chaharshanbe_suri": "แชฮอร์แชมเบซูรี",
}


SKY = {
    "sun": "ดวงอาทิตย์", "moon": "ดวงจันทร์",
    "mercury": "ดาวพุธ", "venus": "ดาวศุกร์", "mars": "ดาวอังคาร",
    "jupiter": "ดาวพฤหัสบดี", "saturn": "ดาวเสาร์", "uranus": "ดาวยูเรนัส",
    "neptune": "ดาวเนปจูน",
    "facing": "หันไปทาง {dir}",
    "field_of_view": "กว้าง {deg}°",
    "overhead": "กลางศีรษะ",
    "planets_none": "ไม่มีดาวเคราะห์บนท้องฟ้า",
    "star": "ดาวฤกษ์",
    # NARIT writes แมกนิจูด (โชติมาตร), too long for the chip; star
    # charts abbreviate it mag
    "magnitude": "mag {mag}",
    "search_prompt": "ชื่อหรือหมายเลขแค็ตตาล็อก",
    "search_none": "ไม่พบชื่อนี้",
    "rises_at": "{name} ขึ้นเวลา {time} ทาง {dir}",
    "never_rises": "{name} ไม่ขึ้นจากที่นี่",
    "search_jump": "กด Enter อีกครั้งเพื่อไปยังเวลานั้น",
    "tradition": "ประเพณี",
}


SKY_CULTURES = {
    "anutan": "อานูตา",
    "belarusian": "เบลารุส",
    "blackfoot": "แบล็กฟุต",
    "boorong": "บูรอง",
    "bugis": "บูกิซ",
    "chinese": "จีน",
    "chinese-modern": "จีนร่วมสมัย",
    "hawaiian": "ฮาวาย",
    "indian": "อินเดียพระเวท",
    "japanese": "ดาวนักษัตรญี่ปุ่น",
    "mandar": "มันดาร์",
    "maori": "เมารี",
    "mongolian": "มองโกเลีย",
    "norse": "นอร์ส",
    "romanian": "โรมาเนีย",
    "ruelle": "รูแอล",
    "sami": "ซามี",
    "siberian": "ไซบีเรีย",
    "tongan": "ตองกา",
    "tukano": "ตูกาโน",
    "snt": "ตะวันตก (Sky & Telescope)",
    "rey": "ตะวันตก (H.A.Rey)",
}


# The months as the Thai Bible names them where it does (นิสาน, สีวัน,
# เอลูล, คิสเลฟ, เทเบท, เชบัท, อาดาร์), the rest transliterated.
HEBREW_MONTHS = {
    "nisan": "นิสาน",
    "iyar": "อิยาร์",
    "sivan": "สีวัน",
    "tammuz": "ทัมมุส",
    "av": "อัฟ",
    "elul": "เอลูล",
    "tishrei": "ทิชรี",
    "cheshvan": "เฮชวาน",
    "kislev": "คิสเลฟ",
    "tevet": "เทเบท",
    "shevat": "เชบัท",
    "adar": "อาดาร์",
    "adar_2": "อาดาร์ 2",
    "adar_1": "อาดาร์ 1",
}


# th.wikipedia's titles (โรชฮาชานาห์, โยมคิปูร์, ฮานุกกะห์, ปัสคา) and
# the Thai Bible's ปูริม; the rest transliterated.
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "โรชฮาชานาห์",
    "yom_kippur": "โยมคิปูร์",
    "sukkot": "ซุกโคต",
    "shemini_atzeret": "เชมินีอัตเซเรต",
    "simchat_torah": "ซิมฮัตโทราห์",
    "shemini_atzeret_simchat_torah": "เชมินีอัตเซเรต / ซิมฮัตโทราห์",
    "hanukkah": "ฮานุกกะห์",
    "tu_bishvat": "ตูบิชวัต",
    "purim": "ปูริม",
    "pesach": "ปัสคา",
    "shavuot": "ชาวูโอต",
    "tisha_bav": "ทิชาบอัฟ",
}


# The command line, in the words Thai settings and command-line tools
# use: คำสั่ง, ตัวเลือก, ค่าเริ่มต้น, การตั้งค่า, ภาษา; a live view is
# มุมมองแบบโต้ตอบ.  Help wraps only at spaces, so the phrases are spaced
# as th.py spaces its clauses, and a sentence ends at a space, not a
# full stop.  Code (choices, flags, commands) keeps its commas.
CLI = {
    "or_two": "{first} หรือ {last}",
    "or_more": "{rest} หรือ {last}",

    "usage_description": ("linecast {version} — สภาพอากาศ แสงแดด ดวงจันทร์ ท้องฟ้า น้ำขึ้นน้ำลง "
                          "เรดาร์ และแผนที่ สำหรับเทอร์มินัล"),
    "section_commands": "คำสั่ง",
    "section_settings": "การตั้งค่า (เรียกใช้เปล่า ๆ เพื่อดู ใส่ค่าเพื่อตั้ง)",
    "section_housekeeping": "เครื่องมือดูแล",
    "usage_epilog": ("สำหรับการเรียกใช้ครั้งเดียว ใส่ตัวเลือกแทนการตั้งค่าได้: --location "
                     "\"เชียงใหม่\" หรือ 41.88,-87.63, --lang th, --imperial, --24h "
                     "เรียกใช้คำสั่งใดก็ได้พร้อม --help เพื่อดูตัวเลือก"),
    "moon_tonight": "{icon} {name} สว่าง {percent}",
    "blurb_weather": "สภาพอากาศปัจจุบัน กราฟอุณหภูมิของวัน พยากรณ์ และคำเตือน",
    "blurb_sunshine": "เส้นทางของดวงอาทิตย์บนท้องฟ้า ตั้งแต่รุ่งเช้าถึงพลบค่ำ หรือตลอดทั้งปี",
    "blurb_moon": "ดวงจันทร์คืนนี้ เวลาขึ้นและตก และปฏิทินรายเดือน",
    "blurb_sky": "ดาว ดาวเคราะห์ และทางช้างเผือกเหนือศีรษะ อย่างที่คุณจะเห็น",
    "blurb_tides": "กราฟน้ำขึ้นน้ำลงจากสถานีที่ใกล้ที่สุด หรือแบบจำลองทั่วโลกในที่ที่ไม่มีสถานี",
    "blurb_radar": "เรดาร์ตรวจอากาศบนแผนที่ หนึ่งชั่วโมงที่ผ่านมาและหนึ่งชั่วโมงข้างหน้า",
    "blurb_maps": "แผนที่ถนน ภูมิประเทศแรเงา และเส้นทาง",
    "blurb_link": "สร้าง weather, moon, … เป็นคำสั่งสั้นข้าง linecast",
    "blurb_doctor": "ไฟล์อยู่ที่ไหน เทอร์มินัลรองรับอะไร ผู้ให้บริการใดตอบสนอง",
    "blurb_completion": "สคริปต์เติมคำสั่งอัตโนมัติสำหรับ bash, zsh, fish หรือ nushell",
    "blurb_location": "สถานที่คงที่ แทนที่ที่คาดเดาจากที่อยู่ IP ของคุณ",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: หน่วยความเร็วลม ไม่ว่าหน่วยอื่นจะเป็นอะไร",
    "blurb_clock": "แบบ 12 ชั่วโมง หรือ 24 ชั่วโมง",
    "blurb_week": "{choices}: วันแรกของสัปดาห์ในมุมมองรายเดือนของ moon",
    "blurb_dewpoint": "{choices}: เส้นจุดน้ำค้างสีจาง หลังเส้นอุณหภูมิรายชั่วโมง",
    "blurb_dates": "{choices} สำหรับเขียนวันที่ (solar-hijri เป็นค่าเริ่มต้นในภาษาเปอร์เซีย)",
    "blurb_digits": ("latin (0-9) หรือ native สำหรับเขียนตัวเลข (native คือ ۰-۹ "
                     "เป็นค่าเริ่มต้นในภาษาเปอร์เซีย)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: ปฏิทินดั้งเดิมที่มุมมองดวงจันทร์ใช้",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong และอีกสิบเจ็ดแบบ หรือ none: "
                      "กลุ่มดาวตามวัฒนธรรมใดที่ sky วาด"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili หรือ none: "
                    "ระบบชั่วโมงที่ sunshine ใช้อ่านวัน"),

    "argparse_usage": "วิธีใช้: ",
    "argparse_options": "ตัวเลือก",
    "argparse_positionals": "อาร์กิวเมนต์ตามตำแหน่ง",
    "argparse_error": "{prog}: ข้อผิดพลาด: {message}",

    "help_flag": "แสดงข้อความช่วยเหลือนี้แล้วออก",
    "version_flag": "แสดงหมายเลขรุ่นของโปรแกรมแล้วออก",
    "debug_flag": "แสดงข้อมูลวินิจฉัยทาง stderr",

    "view_epilog": "ในมุมมองแบบโต้ตอบ กด ? เพื่อดูปุ่มควบคุม และกด Esc เพื่อปิดวิธีใช้",
    "group_units_clock_language": "หน่วย นาฬิกา และภาษา",
    "group_units_language": "หน่วยและภาษา",
    "group_clock_language": "นาฬิกาและภาษา",
    "group_language": "ภาษา",
    "group_icons_colors": "ไอคอนและสี",
    "group_output": "เอาต์พุต",
    "group_other": "อื่น ๆ",

    "location_help": "สถานที่ในรูป 'lat,lng' หรือชื่อสถานที่",
    "celsius_help": "อุณหภูมิเป็นเซลเซียส ไม่ว่าหน่วยอื่นจะเป็นอะไร",
    "fahrenheit_help": "อุณหภูมิเป็นฟาเรนไฮต์ ไม่ว่าหน่วยอื่นจะเป็นอะไร",
    "kn_knots": "kn (นอต)",
    "wind_units_help": ("{choices}\nความเร็วลมในหน่วยนี้ ไม่ว่าหน่วยอื่นจะเป็นอะไร ค่าเริ่มต้น: "
                        "mph เมื่อใช้หน่วยอิมพีเรียล ส่วนหน่วยเมตริกใช้ m/s "
                        "ในภาษาที่พยากรณ์ใช้หน่วยนี้ นอกนั้นใช้ km/h และ 'linecast wind' "
                        "บันทึกค่าที่เลือกไว้"),
    "clock_24_help": "นาฬิกาแบบ 24 ชั่วโมง",
    "clock_12_help": "นาฬิกาแบบ 12 ชั่วโมง",
    "lang_help": ("{codes} หรือภาษาตามภูมิภาค: {variants}\nภาษาที่ linecast ใช้ ค่าเริ่มต้น: "
                  "ภาษาของเทอร์มินัล และ 'linecast language' บันทึกค่าที่เลือกไว้"),
    "icons_help": ("สัญลักษณ์ Nerd Font อีโมจิมาตรฐาน หรือ Unicode ธรรมดา ค่าเริ่มต้น: "
                   "สิ่งที่เทอร์มินัลแสดงได้ และ 'linecast icons' บันทึกค่าที่เลือกไว้"),
    "classic_colors_help": "ชุดสีคงที่ แทนชุดสีที่เข้ากับสีของเทอร์มินัล",
    "print_help": "พิมพ์ครั้งเดียว แทนมุมมองแบบโต้ตอบ",
    "width_help": ("ความกว้างเป็นจำนวนช่อง หรือเปอร์เซ็นต์ของเทอร์มินัล เช่น 80 หรือ 50% "
                   "(มีผลเป็น --print ด้วย)"),
    "height_help": ("ความสูงเป็นจำนวนช่อง หรือเปอร์เซ็นต์ของเทอร์มินัล เช่น 24 หรือ 50% "
                    "(มีผลเป็น --print ด้วย)"),
    "oneline_help": "บรรทัดเดียว สำหรับแถบสถานะหรือพรอมต์",
    "prose_help": "พิมพ์พยากรณ์แบบข้อความบรรยาย ต่อท้าย --oneline เมื่อใช้ร่วมกัน",
    "json_help": "เอาต์พุต JSON ให้โปรแกรมอ่าน (มีผลเป็น --print ด้วย)",
    "search_help": "ค้นหาสถานที่แล้วออก",

    "zoom_invalid": "ต้องเป็นองศาที่มากกว่า 0 แต่ได้ {value}",
    "dimension_invalid": "ต้องเป็นจำนวนช่องที่เป็นบวกหรือเปอร์เซ็นต์ (0 < % <= 100)",
    "wind_units_invalid": "ต้องเป็น {choices} แต่ได้ {value}",
    "flags_together": "ใช้ {first} ร่วมกับ {second} ไม่ได้",
    "size_flags_together": "--width และ --height กำหนดขนาดของมุมมอง จึงใช้กับ {flags} ไม่ได้",
    "view_flag_refused_today": ("{flag} ไม่มีเอาต์พุต {mode} ({flag} เป็นมุมมอง ส่วน {mode} "
                                "บอกสภาพของวันนี้)"),
    "view_flag_refused_now": ("{flag} ไม่มีเอาต์พุต {mode} ({flag} เป็นมุมมอง ส่วน {mode} "
                              "บอกสภาพขณะนี้)"),

    "weather_metric_help": "หน่วยเมตริก: เซลเซียส กม./ชม. (m/s ในภาษาที่ใช้หน่วยนี้) และมิลลิเมตร",
    "weather_imperial_help": "หน่วยอิมพีเรียล: ฟาเรนไฮต์ mph และนิ้ว",
    "weather_temp_range_help": ("สเกลของกราฟอุณหภูมิ: ปีปกติของที่นี่ (climate) เฉพาะพยากรณ์นี้ "
                                "(forecast) หรือ -40 ถึง 50°C (world) ค่าเริ่มต้น: auto ซึ่งเป็น "
                                "climate เมื่อหน้าต่างสูงพอ"),
    "weather_no_shading_help": "ไม่แรเงากลางวันและกลางคืน หลังกราฟรายชั่วโมง",
    "weather_dewpoint_help": "เส้นจุดน้ำค้างสีจาง หลังเส้นอุณหภูมิรายชั่วโมง",
    "weather_year_help": ("เปิดที่มุมมองรายปี: อุณหภูมิสูงสุด ต่ำสุด และปริมาณฝน "
                          "เทียบกับสิบปีที่ผ่านมา (v สลับ พยากรณ์ / เดือน / ปี)"),
    "weather_month_help": ("เปิดที่อุณหภูมิรายชั่วโมงของเดือนนี้ (ลูกศรเลื่อนเดือน m สลับ "
                           "อุณหภูมิ / ส่วนต่าง)"),
    "weather_month_departure_help": "เปิดที่ส่วนต่างของเดือนนี้ จากค่าเฉลี่ยรายชั่วโมงสิบปี",

    "tides_metric_help": "ความสูงเป็นเมตร",
    "tides_imperial_help": "ความสูงเป็นฟุต",
    "tides_location_help": "หาสถานีที่ใกล้ 'lat,lng' หรือชื่อสถานที่ที่สุด แทนตำแหน่งของคุณ",
    "tides_station_help": "รหัสหรือชื่อสถานี (ผู้ให้บริการใดก็ได้)",
    "tides_search_help": "ค้นหาสถานีแล้วออก ถ้าไม่ใส่คำค้นจะเหมือน --nearby",
    "tides_nearby_help": "แสดงรายการสถานีน้ำขึ้นน้ำลงที่ใกล้ที่สุดแล้วออก",
    "tides_month_help": "เปิดที่มุมมองรายเดือน: น้ำขึ้นน้ำลงแถวละหนึ่งวัน (v สลับมุมมอง)",
    "tides_year_help": ("เปิดที่มุมมองรายปี: ช่วงน้ำขึ้นน้ำลงรายวันที่พยากรณ์ "
                        "และค่าสูงต่ำสุดที่วัดได้ หากมี ต้องใช้แหล่งข้อมูลที่พยากรณ์ได้ตลอดปี"),
    "tides_makeup_help": ("เปิดที่สิ่งที่ทำให้น้ำขึ้นน้ำลง: สาเหตุตลอดเดือน ปี "
                          "และวัฏจักรยาวของดวงจันทร์ ต้องใช้แหล่งข้อมูลที่พยากรณ์ได้ตลอดปี"),

    "sunshine_no_text_help": "ซ่อนข้อความประกอบ คงไว้เฉพาะสถานที่และนาฬิกา (t สลับ)",
    "sunshine_year_help": ("เปิดที่มุมมองรายปี: แต่ละวันของปีเป็นคอลัมน์ท้องฟ้ากลางวันและกลางคืน "
                           "(v สลับมุมมอง)"),
    "sunshine_dst_help": ("ในมุมมองรายปี แสดงการปรับเวลาเป็นขั้น "
                          "แต่ละวันตามเวลาต่างจาก UTC ของวันนั้น (ค่าเริ่มต้น: "
                          "ใช้เวลาต่างจาก UTC ของวันนี้ทั้งปี)"),
    "sunshine_hours_help": ("{choices}\nอ่านวันตามระบบชั่วโมงของธรรมเนียมหนึ่ง "
                            "เวลาละหมาดตามแนวทางหรือมัซฮับที่ระบุ เช่น islamic-mwl มีรายการอยู่ใน "
                            "'linecast hours --help' ค่าเริ่มต้น: ระบบของภาษาคุณเอง หากมี และ "
                            "'linecast hours' บันทึกค่าที่เลือกไว้"),

    "moon_no_text_help": "ซ่อนข้อความของมุมมองดวงจันทร์ (t สลับ ปฏิทินไม่เปลี่ยน)",
    "moon_month_help": "เปิดที่มุมมองรายเดือน: ปฏิทินข้างขึ้นข้างแรมของเดือน (v สลับมุมมอง)",
    "moon_calendar_help": ("{choices}\nเพิ่มปฏิทินดั้งเดิมพร้อมเทศกาล หรือ Old Farmer's "
                           "Almanac ค่าเริ่มต้น: ปฏิทินของภาษาคุณเอง หากมี และ 'linecast "
                           "calendar' บันทึกค่าที่เลือกไว้"),
    "moon_week_start_help": ("วันแรกของสัปดาห์ในมุมมองรายเดือน ค่าเริ่มต้น: "
                             "ตามปฏิทินของประเทศคุณ และ 'linecast week' บันทึกค่าที่เลือกไว้"),

    "sky_facing_help": ("ทิศที่จะมอง: ทิศ (N, NE, E, …) หรือมุมทิศเป็นองศา (ค่าเริ่มต้น: "
                        "ดวงจันทร์ถ้าอยู่เหนือขอบฟ้า ไม่เช่นนั้นดาวเคราะห์ที่สว่าง "
                        "ไม่เช่นนั้นทิศใต้)"),
    "sky_at_help": ("เปิดที่วัตถุบนท้องฟ้า ตามชื่อหรือหมายเลขแค็ตตาล็อก (Vega, Jupiter, Orion, M31) "
                    "ซูมให้พอดีกรอบ"),
    "sky_fov_help": ("ความกว้างของท้องฟ้าบนจอเป็นองศา 6 ถึง 236 (ค่าเริ่มต้น 110 ซูมขณะดูด้วย + "
                     "และ -)"),
    "sky_culture_help": ("{choices}\nวาดกลุ่มดาวและชื่อดาวของวัฒนธรรมอื่นแทนของ IAU และ c "
                         "เปลี่ยนไปทีละแบบขณะดู ค่าเริ่มต้น: ท้องฟ้าของภาษาคุณเอง หากมี และ "
                         "'linecast culture' บันทึกค่าที่เลือกไว้"),

    "radar_metric_help": "หน่วยเมตริก: เซลเซียส กม./ชม. (m/s ในภาษาที่ใช้หน่วยนี้) และกิโลเมตร",
    "radar_imperial_help": "หน่วยอิมพีเรียล: ฟาเรนไฮต์ mph และไมล์",
    "radar_zoom_help": "จำนวนองศาละติจูดที่แสดงจากบนลงล่าง (ค่าเริ่มต้น 6)",
    "radar_theme_help": ("{choices}\nสเกลสีที่ใช้วาดฝนและหิมะ t เลือกขณะดู ค่าเริ่มต้น: "
                         "terminal สเกลที่สร้างจากชุดสีของเทอร์มินัลคุณเอง"),
    "radar_layer_help": ("{choices}\nสิ่งที่แผนที่แสดง: ฝนและหิมะจากเรดาร์ "
                         "หรือภาพรวมเมฆจากดาวเทียมรายชั่วโมง S สลับขณะดู ค่าเริ่มต้น: radar"),
    "radar_layers_help": ("{choices}\nเพิ่มทับ: อุณหภูมิเป็นสีจาง ๆ และลมเป็นลูกศร 1 และ 2 "
                          "เปิดปิดขณะดู ค่าเริ่มต้น: ไม่มีทั้งสองอย่าง"),
    "radar_source_help": ("librewxr, rainviewer หรือ iem (NEXRAD เฉพาะสหรัฐฯ): ใช้แหล่งภาพเดียว "
                          "แทนแหล่งที่เลือกให้ตามสถานที่ เพื่อเทียบสิ่งที่แต่ละแหล่งแสดง"),

    "maps_metric_help": "หน่วยเมตริก: กิโลเมตรและเมตร",
    "maps_imperial_help": "หน่วยอิมพีเรียล: ไมล์และฟุต",
    "maps_no_text_help": "ซ่อนส่วนหัวและส่วนท้าย (t สลับ f ควบคุมป้ายชื่อ)",
    "maps_zoom_help": ("จำนวนองศาละติจูดที่แสดงจากบนลงล่าง (ค่าเริ่มต้น 0.05 ในมุมมองถนน "
                       "และ 4 ในมุมมองภูมิประเทศ)"),
    "maps_view_help": ("แผนที่ถนน (street) ภาพนูนภูมิประเทศ (terrain) หรือ now: "
                       "ลูกโลกภูมิประเทศพร้อมแสงกลางวันและเมฆ หมุนช้า ๆ "
                       "โดยซ่อนข้อความและป้ายชื่อ (t, f, สเปซ สลับ) ค่าเริ่มต้น: street"),
    "maps_to_help": "เส้นทางไปยังสถานที่หรือ 'lat,lng' จากจุดเริ่มต้น",
    "maps_from_help": "เส้นทางจากสถานที่หรือ 'lat,lng' (ค่าเริ่มต้น: ตำแหน่งของคุณ)",
    "maps_profile_help": "{choices}: วิธีเดินทางตามเส้นทาง (ค่าเริ่มต้น car)",

    "completion_description": ("พิมพ์สคริปต์เติมคำสั่งอัตโนมัติสำหรับเชลล์ ครอบคลุมทุกคำสั่ง "
                               "ตัวเลือก และชื่อสั้น"),
    # Two spaces between the shells' instructions, where English has
    # full stops after the commands
    "completion_epilog": ("Bash และ zsh: source <(linecast completion bash)  Fish: linecast "
                          "completion fish | source  Nushell: บันทึกสคริปต์ไว้ใน "
                          "~/.config/nushell/completions แล้ว `use` จาก config.nu "
                          "สคริปต์ครอบคลุมชื่อสั้นที่ `linecast link` สร้างไว้จนถึงตอนนั้น"),
    "completion_shell_help": "bash, zsh, fish หรือ nu (nushell)",
    "completion_unknown_shell": "linecast completion: ไม่รู้จักเชลล์ '{shell}'",
    "completion_shells": "ต้องเป็นหนึ่งใน: {shells}",

    "link_description": "สร้าง (หรือลบ) คำสั่งสั้นเป็นลิงก์ไปยัง linecast",
    "link_dir_help": "ที่วางลิงก์ (ค่าเริ่มต้น: ข้าง linecast)",
    "link_remove_help": "ลบลิงก์ที่คำสั่งนี้สร้างไว้",
    "link_in": "ใน {directory}:",
    "link_linked": "{name}: ลิงก์ไปยัง linecast แล้ว",
    "link_copied": "{name}: คัดลอกจาก linecast แล้ว",
    "link_kept": "ลิงก์ไว้แล้ว: {names}",
    "link_refused": ("{name}: มีโปรแกรมอื่นติดตั้งอยู่ที่นี่ จึงไม่แตะต้อง (ใช้ alias "
                     "{name}='linecast {name}' แทน)"),
    "link_not_on_path": "{directory} ไม่อยู่ใน PATH ของคุณ",
    "link_removed": "ลบแล้ว: {names}",
    "link_none_removed": "ไม่มีอะไรให้ลบ",
    "link_not_ours": "{name}: ไม่ใช่ลิงก์ไปยัง linecast จึงไม่แตะต้อง",
    "link_no_binary": ("linecast link ต้องใช้ไฟล์โปรแกรม linecast ที่ติดตั้งแล้ว ให้เรียกเป็น "
                       "`linecast link` ไม่ใช่ผ่าน python -m"),
    "link_not_a_directory": "{directory} ไม่ใช่ไดเรกทอรี",
    "link_cannot_write": ("เขียนใน {directory} ไม่ได้: {reason} ใช้ --dir เพื่อวางลิงก์ "
                          "ในไดเรกทอรีของคุณเองที่อยู่ใน PATH เช่น ~/.local/bin"),

    "unknown_command": "linecast: ไม่รู้จักคำสั่ง '{command}'",
    "did_you_mean": "หมายถึง '{command}' ใช่ไหม",
    "run_help": "เรียกใช้ 'linecast --help' เพื่อดูวิธีใช้",
    "place_not_found": "ไม่พบสถานที่ที่ตรงกับ \"{query}\"",
    "place_off_planet": ("\"{query}\" ไม่อยู่บนโลก: ละติจูดมีค่าตั้งแต่ -90 ถึง 90 "
                         "และลองจิจูดตั้งแต่ -180 ถึง 180"),
    "search_failed": "ค้นหาไม่สำเร็จ: {error}",
    "location_unknown": "ระบุตำแหน่งไม่ได้",
    "weather_unavailable": "ดึงข้อมูลสภาพอากาศไม่ได้",
    # "หรือ:" is padded to the cells of "วิธีใช้:"
    "search_usage_flag": "วิธีใช้: {prog} --location LAT,LNG",
    "search_usage_or": " หรือ: linecast location set LAT,LNG",
    "search_usage": "วิธีใช้: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: วิธีเดินทาง '{profile}' ไม่ถูกต้อง — เลือก {choices}",
    "maps_geocoder_unreachable": "maps: ติดต่อบริการค้นหาพิกัดสำหรับ {flag} ไม่ได้",
    "radar_unknown_theme": "ไม่รู้จักธีมเรดาร์ \"{theme}\" ธีมที่มี: {themes}",
    "radar_unknown_layers": "มีชั้นเรดาร์ที่ไม่รู้จักใน \"{layers}\" ชั้นที่มี: temp, wind",
    "radar_unknown_layer": "ไม่รู้จักชั้นเรดาร์ ชั้นที่มี: radar, satellite",
    "radar_unknown_source": "ไม่รู้จักแหล่งเรดาร์ แหล่งที่มี: librewxr, rainviewer, iem",
    "sky_not_a_direction": "ไม่ใช่ทิศ: {text}",
    "sky_not_found": "ไม่มีสิ่งใดบนท้องฟ้าชื่อ {name}",
    "sky_not_found_near": "ไม่มีสิ่งใดบนท้องฟ้าชื่อ {name} หมายถึง {near} ใช่ไหม",
    "tides_no_station_matching": ("ไม่พบสถานีที่ตรงกับ \"{query}\" ลอง `linecast tides "
                                  "--nearby` เพื่อแสดงรายการสถานีที่ใกล้ที่สุด"),
    "tides_location_unknown": "ระบุตำแหน่งเพื่อค้นหาสถานีน้ำขึ้นน้ำลงไม่ได้",
    "tides_no_station": ("ไม่มีสถานีน้ำขึ้นน้ำลงภายใน 100 ไมล์ทะเล "
                         "และแบบจำลองน้ำขึ้นน้ำลงทั่วโลกไม่ครอบคลุมที่นี่ (อยู่ในแผ่นดิน?)"),
    "tides_no_station_try": ("ลอง `linecast tides --nearby` เพื่อแสดงรายการสถานีที่ใกล้ที่สุด "
                             "หรือ `linecast tides --station <รหัสหรือชื่อ>`"),
    "tides_tidecheck_hint": ("หากต้องการสถานีมากขึ้น ให้ตั้ง LINECAST_TIDECHECK_KEY "
                             "(ฟรีที่ tidecheck.com)"),
    "tides_view_unavailable": ("ใช้ {flag} กับ {station} ไม่ได้: "
                               "แหล่งข้อมูลนี้ไม่มีพยากรณ์ตลอดปี ลอง --month"),
    "tides_nearest": "สถานีน้ำขึ้นน้ำลงที่ใกล้ที่สุด:",
    "tides_more_stations": "... และอีก {n} สถานี",
    "tides_station_hint": "ใช้ `linecast tides --station <รหัสหรือชื่อ>` เพื่อดูสถานีหนึ่ง",
    "tidecheck_used": "TideCheck: ใช้คำขอแบบฟรีไปแล้ว {used} จาก {limit} ครั้งในวันนี้ (UTC)",
    "tidecheck_spent": ("TideCheck: ใช้คำขอแบบฟรีครบทั้ง {limit} ครั้งแล้วในวันนี้ (UTC) "
                        "ใช้ได้เฉพาะผลที่แคชไว้จนกว่าจะรีเซ็ต"),
    "tidecheck_sent": "TideCheck: ส่งคำขอไปแล้ว {used} ครั้งในวันนี้ (UTC)",

    "doctor_description": ("แสดงว่า linecast เก็บไฟล์ไว้ที่ไหน เห็นอะไรจากเทอร์มินัล "
                           "และผู้ให้บริการใดตอบสนอง"),
    "doctor_offline_help": "ข้ามการตรวจสอบผู้ให้บริการ",
    "doctor_json_help": "รายงานเดียวกันเป็นออบเจ็กต์ JSON เดียว สำหรับรายงานบั๊ก",

    "setting_fixed": "กำหนดไว้",
    "setting_overridden": "การตั้งค่าที่บันทึกไว้ ({saved}) ถูกแทนที่โดย {source}",
    "setting_run_to_fix": "เรียกใช้ {commands} เพื่อกำหนดค่าไว้",
    "setting_run_to_fix_one": "เรียกใช้ {commands} เพื่อกำหนดค่าหนึ่งไว้",
    "setting_run_auto_default": "เรียกใช้ '{command}' เพื่อกลับไปใช้ค่าเริ่มต้น",
    "setting_run_auto_again": "เรียกใช้ '{command}' เพื่อกลับไปใช้ตามภาษาอีกครั้ง",
    "setting_run_auto_instead": "เรียกใช้ '{command}' เพื่อเปลี่ยนไปใช้ตามภาษาแทน",
    "setting_help_show": "แสดงการตั้งค่า {name} ปัจจุบัน (ค่าเริ่มต้น)",
    "setting_help_auto_language": "ล้างการตั้งค่าที่บันทึกไว้ และใช้ตามภาษา",
    "config_unsaved": "บันทึกการตั้งค่าลง {path} ไม่ได้: {reason}",
    "config_unreadable": "อ่านไฟล์ไม่ได้ ({error}) แก้ไขหรือลบไฟล์ แล้วลองอีกครั้ง",
    "config_not_object": "ไฟล์ไม่มีออบเจ็กต์ JSON แก้ไขหรือลบไฟล์ แล้วลองอีกครั้ง",

    "location_description": "แสดงหรือตั้งสถานที่คงที่ ซึ่งใช้แทนการระบุตำแหน่งจาก IP",
    "location_help_set": "บันทึกสถานที่คงที่",
    "location_help_place": "ชื่อสถานที่หรือ 'lat,lng'",
    "location_help_auto": "ล้างสถานที่คงที่ และใช้การระบุตำแหน่งจาก IP",
    "location_help_search": "แสดงรายการสถานที่ที่ตรงกับคำค้น",
    "location_help_query": "ส่วนหนึ่งของชื่อสถานที่",
    "location_auto_tag": "auto (ระบุตำแหน่งจาก IP)",
    "location_run_auto": "เรียกใช้ 'linecast location auto' เพื่อกลับไปใช้การระบุตำแหน่งจาก IP",
    "location_set": "ตั้งสถานที่เป็น {label} ({latlng}) แล้ว",
    "location_auto": "ตั้งสถานที่เป็น auto (ระบุตำแหน่งจาก IP) แล้ว",

    "language_description": "แสดงหรือตั้งภาษาที่ linecast ใช้",
    "language_help_action": ("แสดงภาษาปัจจุบัน (ค่าเริ่มต้น) บันทึกรหัสภาษา หรือ auto "
                             "เพื่อใช้ตามภาษาของเทอร์มินัล"),
    "language_epilog": ("ภาษา: {codes} ภาษาตามภูมิภาค: {variants} ใช้ชื่อโลแคลได้ด้วย "
                        "(zh-TW คือ zh-Hant, pt_BR คือ pt) และรหัสสองตัวอักษรอื่น "
                        "จะเก็บไว้ให้ผู้ให้บริการที่เผยแพร่ในภาษานั้น (เช่น คำเตือนของอินเดีย) "
                        "ส่วนที่เหลือยังเป็นภาษาอังกฤษ"),
    "language_invalid": "'{value}' ไม่ใช่รหัสภาษา เลือกจาก {codes}",
    "language_unspoken": ("linecast ไม่มีภาษานี้ จึงใช้ภาษาอังกฤษ "
                          "เว้นแต่ส่วนที่ผู้ให้บริการมีภาษานี้"),
    "language_default": "ค่าเริ่มต้น",
    "language_pick": "เรียกใช้ 'linecast language <code>' เพื่อเลือกหนึ่งใน:",
    "language_variants": "หรือภาษาตามภูมิภาค:",
    "language_run_auto": "เรียกใช้ 'linecast language auto' เพื่อใช้ตามภาษาของเทอร์มินัล",
    "language_set": "ตั้งภาษาเป็น {code} ({name}) แล้ว",
    "language_auto_locale": "ตั้งภาษาเป็น auto ({code} {name} จาก {source}) แล้ว",
    "language_auto_english": "ตั้งภาษาเป็น auto (ภาษาอังกฤษ) แล้ว",

    "units_description": "แสดงหรือตั้งหน่วยวัดที่ต้องการ",
    "units_help_metric": "เซลเซียส กม./ชม. (m/s ในบางภาษา) มม. และเมตร ในทุกที่",
    "units_help_imperial": "ฟาเรนไฮต์ mph นิ้ว และฟุต ในทุกที่",
    "units_help_auto": "ล้างหน่วยที่บันทึกไว้ และใช้หน่วยของประเทศคุณ",
    "units_auto_unknown": "auto: ไม่ทราบประเทศ จึงใช้ metric",
    "units_set_metric": "ตั้งหน่วยเป็น metric (เซลเซียส กม./ชม. หรือ m/s มม. เมตร) แล้ว",
    "units_set_imperial": "ตั้งหน่วยเป็น imperial (ฟาเรนไฮต์ mph นิ้ว ฟุต) แล้ว",
    "units_auto": "ตั้งหน่วยเป็น auto (เมตริก ส่วนในสหรัฐฯ ใช้อิมพีเรียล) แล้ว",

    "wind_description": "แสดงหรือตั้งหน่วยความเร็วลมใน weather และ radar",
    "wind_help_kmh": "กิโลเมตรต่อชั่วโมง ไม่ว่าหน่วยอื่นจะเป็นอะไร",
    "wind_help_ms": "เมตรต่อวินาที ไม่ว่าหน่วยอื่นจะเป็นอะไร",
    "wind_help_mph": "ไมล์ต่อชั่วโมง ไม่ว่าหน่วยอื่นจะเป็นอะไร",
    "wind_help_kn": "นอต ไม่ว่าหน่วยอื่นจะเป็นอะไร",
    "wind_help_auto": "ล้างหน่วยลมที่บันทึกไว้ และใช้ตามหน่วยและภาษา",
    "wind_auto_tag": "auto: หน่วย {units}, {code}",
    "wind_set": "ตั้งความเร็วลมเป็น {unit} แล้ว",
    "wind_auto": "ตั้งความเร็วลมเป็น auto (ตามหน่วยและภาษา) แล้ว",

    "clock_description": "แสดงหรือตั้งรูปแบบนาฬิกาที่ต้องการ (12 ชั่วโมงหรือ 24 ชั่วโมง)",
    "clock_help_12": "นาฬิกาแบบ 12 ชั่วโมงในทุกที่",
    "clock_help_24": "นาฬิกาแบบ 24 ชั่วโมงในทุกที่",
    "clock_help_auto": "ล้างนาฬิกาที่บันทึกไว้ และใช้แบบของประเทศคุณ",
    "clock_value": "{n} ชั่วโมง",
    "clock_auto_unknown": "auto: ไม่ทราบประเทศ จึงใช้ 24 ชั่วโมง",
    "clock_set": "ตั้งนาฬิกาเป็นแบบ {n} ชั่วโมงแล้ว",
    "clock_auto": "ตั้งนาฬิกาเป็น auto (ตามประเทศ) แล้ว",

    "week_description": "แสดงหรือตั้งวันแรกของสัปดาห์ ในมุมมองรายเดือนของ moon",
    "week_help_monday": "เริ่มสัปดาห์ด้วยวันจันทร์ในทุกที่",
    "week_help_sunday": "เริ่มสัปดาห์ด้วยวันอาทิตย์ในทุกที่",
    "week_help_saturday": "เริ่มสัปดาห์ด้วยวันเสาร์ในทุกที่",
    "week_help_auto": "ล้างการตั้งค่าสัปดาห์ที่บันทึกไว้ และใช้แบบของประเทศคุณ",
    "week_auto_unknown": "auto: ไม่ทราบประเทศ จึงใช้ monday",
    "week_set": "ตั้งให้สัปดาห์เริ่มด้วย {week} แล้ว",
    "week_auto": "ตั้งสัปดาห์เป็น auto (ตามประเทศ) แล้ว",

    "dewpoint_description": "แสดงหรือตั้งเส้นจุดน้ำค้าง บนกราฟรายชั่วโมง",
    "dewpoint_help_off": "ไม่มีเส้นจุดน้ำค้างบนกราฟรายชั่วโมง",
    "dewpoint_help_on": "เส้นจุดน้ำค้างสีจาง หลังเส้นอุณหภูมิรายชั่วโมง",
    "dewpoint_help_auto": "ล้างค่าที่บันทึกไว้ (ค่าเริ่มต้นคือ off)",
    "dewpoint_set": "ตั้งเส้นจุดน้ำค้างเป็น {value} แล้ว",
    "dewpoint_auto": "ตั้งเส้นจุดน้ำค้างเป็น auto (ค่าเริ่มต้นคือ off) แล้ว",

    "dates_description": "แสดงหรือตั้งปฏิทินที่ใช้เขียนวันที่",
    "dates_help_gregorian": "วันที่แบบเกรกอเรียนในทุกภาษา",
    "dates_help_solar_hijri": "วันที่แบบฮิจเราะห์สุริยคติ ปฏิทินราชการของอิหร่าน ในทุกภาษา",
    "dates_auto_tag": "auto: solar-hijri เมื่อใช้ --lang fa นอกนั้น gregorian",
    "dates_set": "ตั้งวันที่เป็นปฏิทิน {choice} ในทุกภาษาแล้ว",
    "dates_auto": "ตั้งวันที่เป็น auto (solar-hijri เมื่อใช้ --lang fa นอกนั้น gregorian) แล้ว",

    "digits_description": "แสดงหรือตั้งตัวเลขที่ใช้เขียนจำนวน",
    "digits_help_latin": "0-9 ในทุกภาษา",
    "digits_help_native": ("ตัวเลขของภาษานั้นเอง (۰-۹ ในภาษาเปอร์เซีย) "
                           "ภาษาที่ไม่มีตัวเลขของตัวเองไม่ได้รับผลกระทบ"),
    "digits_auto_tag": "auto: ตัวเลขของภาษานั้นถ้ามี นอกนั้น 0-9",
    "digits_set_latin": "ตั้งตัวเลขเป็น 0-9 ในทุกภาษาแล้ว",
    "digits_set_native": "ตั้งตัวเลขเป็นตัวเลขของแต่ละภาษาเท่าที่มีแล้ว",
    "digits_auto": "ตั้งตัวเลขเป็น auto (ตัวเลขของภาษานั้นถ้ามี นอกนั้น 0-9) แล้ว",

    "icons_description": "แสดงหรือตั้งชุดไอคอนที่ต้องการ",
    "icons_help_nerd": "สัญลักษณ์ Nerd Font ในทุกที่ (ฟอนต์ของคุณต้องเป็น Nerd Font)",
    "icons_help_emoji": "อีโมจิมาตรฐานในทุกที่",
    "icons_help_plain": "Unicode ธรรมดาในทุกที่",
    "icons_help_auto": "ล้างไอคอนที่บันทึกไว้ และตรวจจับจากเทอร์มินัล",
    "icons_detected": "ตรวจจับจากเทอร์มินัล เอาต์พุตที่ส่งผ่าน pipe เป็น plain เสมอ",
    "icons_set_nerd": "ตั้งไอคอนเป็น nerd (สัญลักษณ์ Nerd Font) แล้ว",
    "icons_set_emoji": "ตั้งไอคอนเป็น emoji (อีโมจิมาตรฐาน) แล้ว",
    "icons_set_plain": "ตั้งไอคอนเป็น plain (Unicode ธรรมดา) แล้ว",
    "icons_auto": "ตั้งไอคอนเป็น auto (ตรวจจับจากเทอร์มินัล) แล้ว",

    "calendar_description": "แสดงหรือตั้งปฏิทินดั้งเดิมที่มุมมองดวงจันทร์ใช้",
    "calendar_help_chinese": "农历 — เดือนนับจากจันทร์ดับที่ UTC+8",
    "calendar_help_japanese": "旧暦 — กฎเดียวกันที่ UTC+9",
    "calendar_help_korean": "음력 — กฎเดียวกันที่ UTC+9",
    "calendar_help_vietnamese": "âm lịch — กฎเดียวกันที่ UTC+7",
    "calendar_help_thai": "จันทรคติไทย — การคำนวณแบบสุริยยาตร์ พร้อมวันพระและเทศกาล",
    "calendar_help_hawaiian": "Kaulana Mahina — นับคืนจากจันทร์เสี้ยวแรกที่มองเห็นเหนือฮาวาย",
    "calendar_help_samoan": "อเมริกันซามัว — นับคืนจากจันทร์เสี้ยวแรกที่มองเห็นเหนือปาโกปาโก",
    "calendar_help_chamorro": "กวม — นับคืนจากจันทร์เสี้ยวแรกที่มองเห็นเหนือฮากัตญา",
    "calendar_help_refaluwasch": "CNMI — คืนเดียวกัน พร้อมชื่อภาษา CHamoru และ Refaluwasch คู่กัน",
    "calendar_help_islamic": ("Umm al-Qura — วันที่ฮิจเราะห์ตามกฎราชการของซาอุดีอาระเบีย "
                              "พร้อมรอมฎอน อีดทั้งสอง และวันสำคัญอื่น ๆ"),
    "calendar_help_hebrew": ("ฮีบรู — วันที่ตามปฏิทินแบบตายตัว พร้อมโรชฮาชานาห์ ปัสคา "
                             "และวันหยุดอื่น ๆ"),
    "calendar_help_icelandic": ("Misseristal — สัปดาห์ของฤดูร้อนและฤดูหนาว ในปฏิทินไอซ์แลนด์โบราณ "
                                "เดือนตั้งแต่ Harpa ถึง Einmánuður และวันกับดวงจันทร์ที่มีชื่อเรียก"),
    "calendar_help_almanac": "Old Farmer's Almanac — การทำสวนตามดวงจันทร์และช่วงโซลูนาร์",
    "calendar_help_none": "ไม่มีบรรทัดปฏิทิน ไม่ว่าจะใช้ภาษาใด",
    "calendar_help_auto": "ล้างปฏิทินที่บันทึกไว้ และใช้ตามภาษา",
    "calendar_natural": ("chinese เมื่อใช้ --lang zh, japanese กับ ja, korean กับ ko, vietnamese "
                         "กับ vi, thai กับ th, islamic กับ fa, ar หรือ ur, hebrew กับ he, icelandic "
                         "กับ is นอกนั้น none"),
    "calendar_set_none": "ปิดปฏิทินแล้ว แผงดวงจันทร์แสดงเฉพาะบรรทัดข้างขึ้นข้างแรม",
    "calendar_set_lunisolar": ("ตั้งปฏิทินเป็น {choice} แล้ว: มุมมองดวงจันทร์แสดงวันที่ทางจันทรคติ "
                               "สารท และเทศกาลถัดไป ในทุกภาษา"),
    "calendar_set_hawaiian": ("ตั้งปฏิทินเป็น {choice} แล้ว: มุมมองดวงจันทร์บอกชื่อแต่ละคืน — "
                              "pō mahina, anahulu และคำแนะนำ — ในทุกภาษา"),
    "calendar_set_samoan": ("ตั้งปฏิทินเป็น {choice} แล้ว: มุมมองดวงจันทร์บอกชื่อแต่ละคืน "
                            "ตามปฏิทินจันทรคติของอเมริกันซามัว — Masina Fou ถึง Masina Maunā — "
                            "ในทุกภาษา"),
    "calendar_set_chamorro": ("ตั้งปฏิทินเป็น {choice} แล้ว: มุมมองดวงจันทร์บอกชื่อแต่ละคืน "
                              "ตามปฏิทินจันทรคติของกวม — Sinahen Håcha ถึง Sinahi — ในทุกภาษา"),
    "calendar_set_refaluwasch": ("ตั้งปฏิทินเป็น {choice} แล้ว: มุมมองดวงจันทร์บอกชื่อแต่ละคืน "
                                 "ตามปฏิทินจันทรคติของ CNMI ชื่อภาษา CHamoru "
                                 "คู่กับชื่อภาษา Refaluwasch ในทุกภาษา"),
    "calendar_set_islamic": ("ตั้งปฏิทินเป็น {choice} แล้ว: มุมมองดวงจันทร์แสดงวันที่ฮิจเราะห์ "
                             "ตามปฏิทิน Umm al-Qura เดือนถัดไป และวันสำคัญถัดไป ในทุกภาษา"),
    "calendar_set_hebrew": ("ตั้งปฏิทินเป็น {choice} แล้ว: มุมมองดวงจันทร์แสดงวันที่ฮีบรู "
                            "เดือนถัดไป และวันหยุดถัดไป ในทุกภาษา"),
    "calendar_set_icelandic": ("ตั้งปฏิทินเป็น {choice} แล้ว: "
                               "มุมมองดวงจันทร์แสดงสัปดาห์ของฤดูร้อนหรือฤดูหนาว เดือน "
                               "และวันกับดวงจันทร์ที่มีชื่อเรียก ของปฏิทินไอซ์แลนด์โบราณ ในทุกภาษา"),
    "calendar_set_thai": ("ตั้งปฏิทินเป็น {choice} แล้ว: มุมมองดวงจันทร์แสดงวันที่ทางจันทรคติ "
                          "วันพระถัดไป และเทศกาลถัดไป ในทุกภาษา"),
    "calendar_set_almanac": ("ตั้งปฏิทินเป็น {choice} แล้ว: มุมมองดวงจันทร์แสดงหลักการทำสวน "
                             "ของ Old Farmer's และช่วงโซลูนาร์ของวัน ในทุกภาษา"),
    "calendar_auto": ("ตั้งปฏิทินเป็น auto แล้ว (chinese เมื่อใช้ --lang zh, japanese กับ ja, "
                      "korean กับ ko, vietnamese กับ vi, thai กับ th, islamic กับ fa, ar หรือ ur, "
                      "hebrew กับ he, icelandic กับ is นอกนั้น none)"),

    # The prayers keep the transliterated names sunshine shows (Fajr,
    # Asr, Isha); the schools are the มัซฮับ, as Thai Muslims write them.
    "hours_description": "แสดงหรือตั้งระบบชั่วโมงที่ sunshine ใช้อ่านวัน",
    "hours_help_halachic": ("zmanim ตาม Gr\"a: แบ่งช่วงดวงอาทิตย์ขึ้นถึงตกเป็นสิบสองส่วน "
                            "พร้อมเวลาสำคัญของวัน"),
    "hours_help_halachic_mga": ("zmanim ตาม Magen Avraham: จาก alot ถึง tzeit "
                                "เผื่อข้างละเจ็ดสิบสองนาที"),
    "hours_help_roman": "สิบสอง horae ในกลางวัน สี่ vigiliae ในกลางคืน",
    "hours_help_japanese": "不定時法 — หกโคกุของกลางวันและหกโคกุของกลางคืน ตามระฆังสมัยเอโดะ",
    "hours_help_islamic": ("เวลาละหมาด ตั้งแต่ Fajr ถึง Isha ตามแนวทางของประเทศ "
                           "และการถือศีลอดในเดือนรอมฎอน"),
    "hours_help_islamic_hanafi": "เหมือนกัน แต่ใช้เวลา Asr ของมัซฮับฮะนะฟี",
    "hours_help_islamic_shafii": "เหมือนกัน แต่ใช้เวลา Asr ของมัซฮับชาฟิอี",
    "hours_help_method": "แนวทางของ {name}",
    "hours_help_swahili": "เวลาแบบสวาฮีลี: saa 1 asubuhi คือเจ็ดโมงเช้า saa 1 usiku คือหนึ่งทุ่ม",
    "hours_help_none": "ไม่ใช้ระบบชั่วโมง ไม่ว่าจะใช้ภาษาใด",
    "hours_help_auto": "ล้างระบบชั่วโมงที่บันทึกไว้ และใช้ตามภาษา",
    "hours_natural": "swahili เมื่อใช้ --lang sw นอกนั้น none",
    "hours_run_to_choose": "เรียกใช้ {commands} เพื่ออ่านวันตามระบบนั้น",
    "hours_run_auto": "เรียกใช้ '{command}' เพื่อล้างการตั้งค่า",
    "hours_set_none": "ปิดระบบชั่วโมงแล้ว sunshine ใช้นาฬิกาปกติ",
    "hours_set_halachic": ("ตั้งระบบชั่วโมงเป็น {choice} แล้ว: sunshine อ่านวันตาม zmanim ของ "
                           "Gr\"a: สิบสองชั่วโมงจากดวงอาทิตย์ขึ้นถึงตก "
                           "และเวลาสำคัญของวันตั้งแต่ alot ถึง tzeit"),
    "hours_set_halachic_mga": ("ตั้งระบบชั่วโมงเป็น {choice} แล้ว: sunshine อ่านวันตาม zmanim "
                               "ของ Magen Avraham: สิบสองชั่วโมงจาก alot ถึง tzeit "
                               "ห่างจากดวงอาทิตย์ข้างละเจ็ดสิบสองนาที"),
    "hours_set_roman": ("ตั้งระบบชั่วโมงเป็น {choice} แล้ว: sunshine อ่านวันตามสิบสอง horae "
                        "ของกลางวันและสี่ vigiliae ของกลางคืน"),
    "hours_set_japanese": ("ตั้งระบบชั่วโมงเป็น {choice} แล้ว: sunshine "
                           "อ่านวันตามหกโคกุของกลางวันและกลางคืน 明六つ ถึง 暮六つ "
                           "ตามที่ระฆังสมัยเอโดะตี"),
    "hours_set_islamic": ("ตั้งระบบชั่วโมงเป็น {choice} แล้ว: sunshine อ่านวันตามเวลาละหมาด "
                          "ตั้งแต่ Fajr ถึง Isha ตามแนวทางของประเทศ และการถือศีลอดในเดือนรอมฎอน"),
    "hours_set_swahili": ("ตั้งระบบชั่วโมงเป็น {choice} แล้ว: sunshine อ่านวันตามเวลาแบบสวาฮีลี: "
                          "สิบสองชั่วโมงนับจากหกโมงเช้า และสิบสองชั่วโมงนับจากหกโมงเย็น "
                          "saa 1 asubuhi คือเจ็ดโมงเช้า"),
    "hours_set_islamic_hanafi": ("ตั้งระบบชั่วโมงเป็น {choice} แล้ว: sunshine อ่านวันตามเวลาละหมาด "
                                 "โดยใช้เวลา Asr ที่ช้ากว่าของมัซฮับฮะนะฟี"),
    "hours_set_islamic_shafii": ("ตั้งระบบชั่วโมงเป็น {choice} แล้ว: sunshine อ่านวันตามเวลาละหมาด "
                                 "โดยใช้เวลา Asr ของมัซฮับชาฟิอี ไม่ว่าจะอยู่ประเทศใด"),
    "hours_set_method": ("ตั้งระบบชั่วโมงเป็น {choice} แล้ว: sunshine อ่านวันตามเวลาละหมาด "
                         "ตามแนวทางของ {name} ไม่ว่าจะอยู่ประเทศใด"),
    "hours_auto": "ตั้งระบบชั่วโมงเป็น auto แล้ว (swahili เมื่อใช้ --lang sw นอกนั้น none)",

    "culture_description": ("แสดงหรือตั้งวัฒนธรรมท้องฟ้าที่คำสั่ง sky วาด: "
                            "ใช้กลุ่มดาวและชื่อดาวของวัฒนธรรมใด"),
    "culture_help_none": "ท้องฟ้าแบบ IAU ไม่ว่าจะใช้ภาษาใด",
    "culture_help_auto": "ล้างวัฒนธรรมที่บันทึกไว้ และใช้ตามภาษา",
    "culture_natural": "chinese เมื่อใช้ --lang zh นอกนั้นท้องฟ้าแบบ IAU",
    "culture_run_to_fix": ("เรียกใช้ 'linecast culture NAME' เพื่อกำหนดค่าหนึ่งไว้ และ "
                           "'linecast culture --help' จะแสดงรายการทั้งหมด"),
    "culture_set_none": "ปิดวัฒนธรรมท้องฟ้าแล้ว sky ใช้กลุ่มดาวและชื่อตาม IAU",
    "culture_set": ("ตั้งวัฒนธรรมท้องฟ้าเป็น {choice} แล้ว: sky "
                    "วาดกลุ่มดาวและชื่อดาวแบบ{title} ในทุกภาษา"),
    "culture_auto": "ตั้งวัฒนธรรมท้องฟ้าเป็น auto แล้ว (chinese เมื่อใช้ --lang zh นอกนั้นท้องฟ้าแบบ IAU)",
}


DOCTOR = {
    "paths": "ตำแหน่งไฟล์",
    "terminal": "เทอร์มินัล",
    "preferences": "การตั้งค่า",
    "environment": "ตัวแปรสภาพแวดล้อม",
    "providers": "ผู้ให้บริการ",
    "version": "รุ่น",
    "platform": "แพลตฟอร์ม",
    "install": "การติดตั้ง",
    "settings": "ไฟล์ตั้งค่า",
    "cache": "แคช",
    "map_tiles": "ไทล์แผนที่",
    "color": "สี",
    "size": "ขนาด",
    "icons": "ไอคอน",
    "glyph_check": "ทดสอบสัญลักษณ์",
    "glyph_width": "ความกว้างสัญลักษณ์",
    "theme": "ธีม",
    "right_to_left": "ขวาไปซ้าย",
    "script_check": "ทดสอบอักษร",
    "units": "หน่วย",
    "wind": "ลม",
    "clock": "นาฬิกา",
    "dewpoint": "จุดน้ำค้าง",
    "week": "สัปดาห์",
    "dates": "วันที่",
    "digits": "ตัวเลข",
    "location": "สถานที่",
    "language": "ภาษา",
    "calendar": "ปฏิทิน",
    "culture": "วัฒนธรรมท้องฟ้า",
    "hours": "ระบบชั่วโมง",
    "install_temporary": "ชั่วคราว (get.sh) ใช้ `pip install linecast` เพื่อติดตั้งไว้ถาวร",
    "settings_exists": "มีอยู่: {keys}",
    "settings_ignored": "{name} (ข้ามไป)",
    "settings_no_keys": "ไม่มีคีย์",
    "not_created": "ยังไม่ได้สร้าง",
    "cache_exists": "มีอยู่: {count} ไฟล์ {size}",
    "more_than": "มากกว่า {count}",
    "cache_writable": "เขียนได้",
    "cache_not_writable": "เขียนไม่ได้ ({reason})",
    "map_tiles_size": "ในจำนวนนี้ {size} (สูงสุด {cap} ล้างเมื่อ maps เริ่มทำงาน)",
    "cache_legacy": "ตำแหน่งเก่า ~/Library/Caches/linecast จะใช้แทนเมื่อลบที่นี่ออก",
    "size_unknown": "ไม่ทราบ (ไม่ใช่เทอร์มินัล)",
    "unset": "ไม่ได้ตั้ง",
    "set": "ตั้งแล้ว",
    "not_tty": "stdout ไม่ใช่ tty",
    "theme_classic": "ชุดสีคงที่ (--classic-colors)",
    "theme_probed": "ชุดสีของเทอร์มินัล (สอบถามแล้ว)",
    "theme_not_tty": "ชุดสีคงที่ (ไม่ได้สอบถาม: stdout ไม่ใช่ tty)",
    "theme_no_answer": "ชุดสีคงที่ (เทอร์มินัลไม่ตอบการสอบถาม)",
    "theme_tmux": "อยู่ใน {name} การส่งต่อชุดสีของเทอร์มินัลต้องใช้ tmux 3.6 ขึ้นไป",
    "icons_nerd": "nerd font (เทอร์มินัลนี้มีสัญลักษณ์ในตัว)",
    "icons_emoji": ("emoji (เทอร์มินัลแบบโต้ตอบ เรียกใช้ 'linecast icons nerd' "
                    "ถ้าฟอนต์ของคุณเป็น Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout ไม่ใช่ tty)",
    "icons_plain_console": ("plain (ไม่ทราบว่าคอนโซลนี้แสดงอีโมจิได้หรือไม่ "
                            "ใช้ 'linecast icons' เพื่อเลือกชุด)"),
    "glyphs_measured": "คำตอบของเทอร์มินัลนี้เอง",
    "glyphs_assumed": "ค่าที่สันนิษฐาน เทอร์มินัลไม่ตอบการสอบถาม",
    "bidi_off": "ไม่จัดลำดับ (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("เทอร์มินัล (LINECAST_BIDI=terminal) จัดลำดับแต่ละส่วนและเชื่อมตัวอักษร "
                          "ในตำแหน่งที่ linecast จัดวาง"),
    "bidi_terminal_known": ("{terminal} จัดลำดับแต่ละส่วนและเชื่อมตัวอักษร "
                            "ในตำแหน่งที่ linecast จัดวาง"),
    "bidi_misplaces": ("{terminal} วาดข้อความที่ตามหลังข้อความขวาไปซ้าย เลยไปทางขวามากเกินไป "
                       "ซึ่ง linecast แก้ไม่ได้ สำหรับภาษาเปอร์เซีย อาหรับ หรือฮีบรู "
                       "ให้ใช้เทอร์มินัลอื่น"),
    "bidi_reads_backwards": ("ถ้าภาษาเปอร์เซีย อาหรับ หรือฮีบรูแสดงกลับด้าน "
                             "แสดงว่าการแสดงผล bidi ของเทอร์มินัลปิดอยู่ ให้ตั้ง "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": "linecast จัดลำดับและเชื่อมตัวอักษร แล้วขอให้เทอร์มินัลวาดตามที่ส่งไป",
    "bidi_tmux": ("ใน tmux คำขอนี้จะถึงเทอร์มินัลชั้นนอกก็ต่อเมื่อมี "
                  "'set -g allow-passthrough on'"),
    "tides_units": "น้ำขึ้นน้ำลง {units} ({source})",
    "location_auto": "auto (ระบุตำแหน่งจาก IP)",
    "nothing_set": "ไม่ได้ตั้งอะไร",
    "providers_skipped": "ข้าม (--offline)",
}
