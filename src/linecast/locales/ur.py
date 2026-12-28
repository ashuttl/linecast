"""Urdu.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

Standard Pakistani Urdu in the register of the newspapers' weather
pages: the Urdu letters throughout (ک ی ہ ے ھ, not the Arabic ك ي ه),
the Urdu full stop ۔, and the digits 0-9, which the Urdu press, BBC
Urdu and Urdu Wikipedia all print.
"""


LANGUAGE_NAME = "اردو"


SETTINGS = {
    "rtl": True,
    # The press writes a time with the part of the day before it, "شام 5
    # بجے" (_timefmt), on the 12-hour clock Pakistan keeps.
    "sentence_12h": True,
    # "9 گھنٹے 27 منٹ": گھنٹے is the plural and the oblique, which is what
    # a duration takes in "{dur} میں" and in a day's length
    "duration": {"d": "{v} دن", "h": "{v} گھنٹے", "m": "{v} منٹ", "s": "{v} سیکنڈ",
                 "join": " ", "pad": False},
    "script": "ARABIC",
    "capitals": False,
    # Three months start with ج and three with ا
    "numeric_month_axis": True,
    # The Hijri date stands beside the Gregorian on every Urdu
    # newspaper's masthead ("18 جمادی الثانی 1448ھ")
    "calendar": "islamic",
}


# CLDR's Urdu, which does not abbreviate the days or the months: Urdu
# calendars print them whole.
DAY_NAMES = ["پیر", "منگل", "بدھ", "جمعرات", "جمعہ", "ہفتہ", "اتوار"]


FULL_DAY_NAMES = ["پیر", "منگل", "بدھ", "جمعرات", "جمعہ", "ہفتہ", "اتوار"]


MONTHS = ["جنوری", "فروری", "مارچ", "اپریل", "مئی", "جون",
          "جولائی", "اگست", "ستمبر", "اکتوبر", "نومبر", "دسمبر"]


# The Persian months as Urdu Wikipedia titles them (اردی بہشت, تیر
# (ماہ)); آبان and آذر, which it has no article for, as Persian writes
# them, in Urdu letters.
SOLAR_HIJRI_MONTHS = {
    "farvardin": "فروردین",
    "ordibehesht": "اردی بہشت",
    "khordad": "خرداد",
    "tir": "تیر",
    "mordad": "مرداد",
    "shahrivar": "شہریور",
    "mehr": "مہر",
    "aban": "آبان",
    "azar": "آذر",
    "dey": "دی",
    "bahman": "بہمن",
    "esfand": "اسفند",
}


# The everyday words: نیا چاند and پورا چاند, ہلال for a crescent,
# and the quarters as چوتھائی.  A crescent is a ہلال and the fuller
# Moon a چاند, so waxing and waning say which.
MOON_PHASES = ["نیا چاند", "بڑھتا ہلال", "پہلی چوتھائی", "بڑھتا چاند",
               "پورا چاند", "گھٹتا چاند", "آخری چوتھائی", "گھٹتا ہلال"]


# Key legends and help lines in the polite imperative, as Urdu
# software writes an action (تلاش کریں، بند کریں).
HELP = {
    "settings": "ترتیبات",
    "save_settings": "تبدیلیاں محفوظ کریں",
    "unsaved": "غیر محفوظ",
    "saved": "محفوظ",
    "settings_saved": "طے شدہ کے طور پر محفوظ ہو گیا۔",
    "hint_colors": "رنگ",
    "hint_mode": "انداز",
    "hint_view": "منظر بدلیں",
    "weather_views": "پیش گوئی / مہینہ / سال کا منظر",
    "month_colors": "درجہ حرارت / اوسط سے فرق",
    "history_refresh": "گھنٹہ وار ریکارڈ تازہ کریں",
    "hint_help": "مدد",
    "key_wheel": "ماؤس وہیل",
    "key_space": "اسپیس",
    "key_hover": "ماؤس لے جائیں",
    "key_click": "کلک",
    "key_drag": "گھسیٹیں",
    "key_enter": "enter",
    "forecast": "پیش گوئی دیکھیں",
    "now": "ابھی پر واپس جائیں",
    "alert": "انتباہ پڑھیں",
    "radar_hover": "انتباہات، درجہ حرارت اور ہوا پڑھیں",
    "browser": "انتباہ براؤزر میں کھولیں",
    "refresh": "پیش گوئی تازہ کریں",
    "time30": "وقت 30 منٹ آگے پیچھے کریں",
    "time15": "وقت 15 منٹ آگے پیچھے کریں",
    "year": "دن / سال کا منظر",
    "bar_colors": "پٹیوں کے رنگ",
    "sun_times": "طلوع اور غروب آفتاب کے اوقات",
    "turn_moon": "چاند گھمائیں",
    "hide_text": "متن چھپائیں / دکھائیں",
    "calendar": "قرص / کیلنڈر کا منظر",
    "months": "ایک مہینہ آگے پیچھے",
    "years": "ایک سال آگے پیچھے",
    "days": "ایک دن آگے پیچھے",
    "ends": "شروع / آخر",
    "tide_views": "دن / مہینہ / سال / اسباب کا منظر",
    "tide_views_no_year": "دن / مہینے کا منظر",
    "tide_times": "اس وقت پانی کی سطح",
    "moon_times": "چاند کا مرحلہ اور طلوع / غروب کے اوقات",
    "day": "دن قرص کے منظر میں کھولیں",
    "look": "اردگرد دیکھیں",
    "target": "ہدف پر جائیں؛ دوبارہ دبانے پر اس کے طلوع کا وقت",
    "figures": "مجمع النجوم کی شکلیں / نام",
    "cultures": "آسمان کی روایات",
    "calendars": "روایتی کیلنڈر",
    "play_time": "وقت چلائیں: فی سیکنڈ ایک گھنٹہ / دن / ہفتہ",
    "compass": "آٹھ سمتوں کی طرف رخ، شمال سے شمال مغرب تک",
    "zenith": "سیدھا اوپر سمت الراس کی طرف دیکھیں",
    "moon": "چاند افق سے اوپر ہو تو اس کی طرف رخ",
    "frames": "فریم بہ فریم اور وقفہ",
    "play": "چلائیں / روکیں (روکنے پر ابھی پر واپسی)",
    "temperature": "درجہ حرارت کی پرت",
    "wind": "ہوا کی پرت",
    "alerts": "انتباہات کی پرت",
    "theme": "تھیم منتخب کریں",
    "satellite": "ریڈار / سیٹلائٹ",
    "help_title": "کلیدیں",
    "help_close": "esc بند کریں",
    "help_pan": "سرکائیں",
    "help_hover": "شناخت",
    "help_zoom": "زوم",
    "help_search": "تلاش",
    "help_keys": "یہی فہرست",
    "help_quit": "باہر نکلیں",
}


# The Pakistan Meteorological Department's words, as the Urdu papers
# carry its forecasts: مطلع صاف, جزوی ابر آلود, ابر آلود; بارش,
# بوندا باندی, برف باری, گرج چمک کے ساتھ بارش; دھند; "زیادہ سے زیادہ
# درجہ حرارت"; "ہوا میں نمی"; a hedge by امکان and قوی امکان.  Every
# precipitation noun in PRECIP is feminine and singular (بارش، بوندا
# باندی، برف باری), so the verbs after them agree once, in the
# feminine (شروع ہوگی، رک جائے گی); a masculine noun added there would
# need a class of its own in PRECIP_CLASSES.  Where a slot holds
# something else, a fixed noun carries the verb: درجہ حرارت, مطلع,
# شدت, امکان.
WEATHER = {
    "month_temperature": "گھنٹہ وار درجہ حرارت",
    "month_departure": "{span} کی گھنٹہ وار اوسط سے فرق",
    "month_from_average": "اوسط سے {value}",
    "month_at_average": "اوسط",
    "month_estimate": "ماڈل کا حالیہ تخمینہ",
    "month_repeat": "دہرایا گیا گھنٹہ: دونوں پیمائشوں کی اوسط",
    "month_small": "اس منظر کے لیے کم از کم {cols} کالم اور {rows} قطاریں درکار ہیں۔",
    "month_loading": "گھنٹہ وار ریکارڈ لوڈ ہو رہا ہے…",
    "month_unavailable": "گھنٹہ وار ریکارڈ دستیاب نہیں۔",
    "month_partial": "کچھ گھنٹہ وار ریکارڈ دستیاب نہیں۔",
    "month_average": "اوسط: وہی گھنٹہ، سات دن آگے پیچھے کی تاریخیں، دس سال۔",
    "month_rows": "چھوٹے ٹرمینل میں ایک قطار میں دو دن آتے ہیں؛ ماؤس لے جانے پر دونوں پڑھے جا سکتے ہیں۔",
    "month_missing": "غائب گھنٹے خالی رہتے ہیں؛ دہرائے گئے گھنٹوں کی اوسط لی جاتی ہے۔",
    # The view runs from the right, so the extremes are on the left
    "month_extremes": "بائیں کالم: ہر قطار کی سب سے کم اور سب سے زیادہ گھنٹہ وار پیمائش۔",
    "today": "آج",
    "today_short": "آج",
    "forecast_stale": "یہ پیش گوئی {day} کی ہے؛ نئی پیش گوئی حاصل نہیں ہو سکی۔",
    "forecast_stale_at": "یہ پیش گوئی {day} کی ہے؛ {time} پر نئی پیش گوئی حاصل نہیں ہو سکی۔",
    "forecast_fetching": "نئی پیش گوئی حاصل کی جا رہی ہے…",
    "loading": "لوڈ ہو رہا ہے",
    "alerts_unavailable": "انتباہات دیکھے نہیں جا سکے۔",
    "alerts_stale": "انتباہات {when} تک کے ہیں؛ نئے انتباہات دیکھے نہیں جا سکے۔",
    "retry_run": "دوبارہ کوشش کے لیے پھر سے چلائیں۔",
    "retry_key": "دوبارہ کوشش کے لیے r دبائیں۔",
    "credit_forecast": "موسمی ڈیٹا: {source}",
    "credit_alerts": "انتباہات: {source}",
    "credit_current": "موجودہ موسم: {source}",
    "credit_observed": "{time} پر {place} کا مشاہدہ، {distance} دور",
    # The lengths in words, as the papers write them ("12 ملی میٹر"),
    # set off by a space; the wind keeps km/h, m/s, mph and kn, which
    # Urdu has no short form of, and is spelled out in a sentence
    "metric_unit_sep": "\u00a0",
    "unit_mm": "ملی میٹر",
    "unit_km": "کلومیٹر",
    "unit_mi": "میل",
    "unit_cm": "سینٹی میٹر",
    "feels": "محسوس",
    "wind": "ہوا",
    "gusts": "جھکڑ",
    "humidity": "نمی",
    "chance": "امکان {p}",
    "chance_of": "{what} کا امکان {p}",
    "amount_between": "{a} سے {b} کے درمیان {amount}",
    "amount_all_day": "دن بھر میں {amount}",
    "cloud": "بادل {p}",
    "heaviest_around": "سب سے زیادہ {time} کے قریب",
    "dew_pt": "نقطہ شبنم",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    "metric_unit_sep_prose": "\u00a0",
    "precip_inch_prose": "{n}\u00a0انچ",
    "unit_kmh_prose": "کلومیٹر فی گھنٹہ",
    "unit_ms_prose": "میٹر فی سیکنڈ",
    "unit_mph_prose": "میل فی گھنٹہ",
    "unit_kn_prose": "ناٹ",
    "until": "{time} تک",
    "sentence_end": "۔",
    "sentence_join": "۔ ",
    "feels_humid": "نمی کی وجہ سے گرمی زیادہ محسوس ہو رہی ہے",
    "feels_sun": "دھوپ کی وجہ سے گرمی زیادہ محسوس ہو رہی ہے",
    "feels_wind": "ہوا کی وجہ سے خنکی زیادہ محسوس ہو رہی ہے",
    "feels_dry": "خشک ہوا کی وجہ سے خنکی زیادہ محسوس ہو رہی ہے",
    "feels_wind_cold": "ہوا کی وجہ سے سردی زیادہ محسوس ہو رہی ہے",
    "feels_dry_cold": "خشک ہوا کی وجہ سے سردی زیادہ محسوس ہو رہی ہے",
    # The subject is the day's highest temperature, درجہ حرارت
    # (masculine), as the papers name it; it is more or less than the
    # other day's, and ہوگا agrees with it in every comparison.
    "degrees": "{n}\u00a0ڈگری",
    "same_temp": "تقریباً {ref_day} جتنا",
    "bit_warmer": "{ref_day} سے کچھ زیادہ",
    "bit_cooler": "{ref_day} سے کچھ کم",
    "warmer": "{ref_day} سے زیادہ",
    "cooler": "{ref_day} سے کم",
    "much_warmer": "{ref_day} سے کہیں زیادہ",
    "much_cooler": "{ref_day} سے کہیں کم",
    "warmer_by": "{ref_day} سے {diff} زیادہ",
    "cooler_by": "{ref_day} سے {diff} کم",
    # کل is both tomorrow and yesterday, and the future tense says which;
    # yesterday is گزشتہ روز, as the papers write it
    "today_subj": "آج کا زیادہ سے زیادہ درجہ حرارت",
    "tomorrow_subj": "کل کا زیادہ سے زیادہ درجہ حرارت",
    "yesterday": "گزشتہ روز",
    "today_ref": "آج",
    "will_be": "{subject} {comparison} ہوگا",
    "will_be_then": "زیادہ سے زیادہ درجہ حرارت {comparison} ہوگا",
    "high_up_to": "{time} درجہ حرارت {temp} تک پہنچ جائے گا",
    "high_only_up_to": "{time} درجہ حرارت صرف {temp} تک پہنچے گا",
    "highs_warmer": "{day} درجہ حرارت بڑھ جائے گا",
    "highs_cooler": "{day} درجہ حرارت گر جائے گا",
    "highs_much_warmer": "{day} درجہ حرارت نمایاں طور پر بڑھ جائے گا",
    "highs_much_cooler": "{day} درجہ حرارت نمایاں طور پر گر جائے گا",
    "highs_then_cooler": "{change}، پھر {then} دوبارہ گر جائے گا",
    "highs_then_warmer": "{change}، پھر {then} دوبارہ بڑھ جائے گا",
    # What falls now "ہو رہی ہے"; a turn to another kind is "میں بدل
    # جائے گی", and the same rain harder is "اس میں شدت آ جائے گی",
    # whose verb agrees with شدت
    "ending": "{desc} {time} رک جائے گی",
    "continuing": "{desc} دن بھر جاری رہے گی",
    "ending_becoming": "اس وقت {desc} ہو رہی ہے، جو {peak_time} {peak} میں بدل جائے گی اور {time} رک جائے گی",
    "continuing_becoming": "اس وقت {desc} ہو رہی ہے، جو {peak_time} {peak} میں بدل جائے گی اور دن بھر جاری رہے گی",
    # The odds, as the papers hedge them: امکان below sixty percent, قوی
    # امکان below eighty, and none from eighty up.  Both take the noun
    # before کا, and the verb agrees with امکان.
    "starting": "{time} {desc} شروع ہونے کا قوی امکان ہے",
    "starting_becoming": "{time} {desc} شروع ہونے کا قوی امکان ہے، پھر {peak_time} {peak} ہو سکتی ہے",
    "starting_span": "{time} {desc} کا قوی امکان ہے",
    "starting_span_becoming": "{time} {desc} کا قوی امکان ہے، پھر {peak_time} {peak} ہو سکتی ہے",
    "starting_span_heavier": "{time} {desc} کا قوی امکان ہے، اور {peak_time} اس میں شدت آ سکتی ہے",
    "starting_chance": "{time} {desc} کا امکان ہے",
    "starting_chance_becoming": "{time} {desc} کا امکان ہے، پھر {peak_time} {peak} ہو سکتی ہے",
    "starting_sure": "{desc} {time} شروع ہوگی",
    "starting_sure_becoming": "{desc} {time} شروع ہوگی، پھر {peak_time} {peak} میں بدل جائے گی",
    "continuing_night": "{desc} رات بھر جاری رہے گی",
    "continuing_night_becoming": "اس وقت {desc} ہو رہی ہے، جو {peak_time} {peak} میں بدل جائے گی اور رات بھر جاری رہے گی",
    "ending_heavier": "اس وقت {desc} ہو رہی ہے، {peak_time} اس میں شدت آ جائے گی اور یہ {time} رک جائے گی",
    "continuing_heavier": "اس وقت {desc} ہو رہی ہے، {peak_time} اس میں شدت آ جائے گی اور یہ دن بھر جاری رہے گی",
    "continuing_night_heavier": "اس وقت {desc} ہو رہی ہے، {peak_time} اس میں شدت آ جائے گی اور یہ رات بھر جاری رہے گی",
    "starting_heavier": "{time} {desc} شروع ہونے کا قوی امکان ہے، اور {peak_time} اس میں شدت آ سکتی ہے",
    "starting_chance_heavier": "{time} {desc} کا امکان ہے، اور {peak_time} اس میں شدت آ سکتی ہے",
    "starting_sure_heavier": "{desc} {time} شروع ہوگی اور {peak_time} اس میں شدت آ جائے گی",
    # Over a span of hours the rain "ہوگی", it does not start.  The end
    # after a start said apart is the spell's, سلسلہ, which carries the
    # verb whatever the sentence was hedged with
    "starting_sure_span": "{time} {desc} ہوگی",
    "starting_ending": "{sentence}، اور یہ سلسلہ {time} تھم جائے گا",
    # More of whatever falls, which may be another kind than the one
    # that ended: "there will again be"
    "more_later": "{time} ایک بار پھر {desc} ہوگی",
    # The snowfall, {amount} below, and the total on the sentence about
    # the snow itself.  "By" a time is تک, which the "_by" forms carry,
    # so the same_time word or a day can stand in the slot without it;
    # متوقع agrees with nothing.  "In all" is مجموعی طور پر, کل being
    # tomorrow
    "snow_about": "تقریباً {amt}",
    "snow_about_inch": "تقریباً ایک انچ",
    "snow_under_inch": "ایک انچ سے کم",
    "snow_by": "{time} {amount} برف باری متوقع ہے",
    "snow_first": "پہلے {amount} برف باری متوقع ہے",
    "snow_more_ending": "{sentence}، تب تک مزید {amount} متوقع ہے",
    "snow_more_by": "{sentence}، {time} مزید {amount} متوقع ہے",
    "snow_in_all": "{sentence}، مجموعی طور پر {amount} متوقع ہے",
    # Fog چھا جاتی ہے and چھٹ جاتی ہے
    "fog_ending": "دھند {time} چھٹ جائے گی",
    "fog_continuing": "دن بھر دھند چھائی رہے گی",
    "fog_continuing_night": "رات بھر دھند چھائی رہے گی",
    "fog_starting": "{time} دھند چھا جائے گی",
    "fog_starting_ending": "{time} دھند چھا جائے گی، جو {end} چھٹ جائے گی",
    "shortly": "جلد",
    "in_about_an_hour": "تقریباً ایک گھنٹے میں",
    "in_a_couple_hours": "دو تین گھنٹوں میں",
    "around": "{time} کے قریب",
    "around_noon": "دوپہر کے قریب",
    # Tomorrow's hours and a span of hours in one day, بجے said once
    # and the part of the day once where both hours share it: "کل صبح 7
    # بجے کے قریب", "صبح 7 سے 10 بجے تک", "شام 5 سے رات 8 بجے تک".
    # Midnight has its name.  Noon has it around the hour and at the end
    # of a span, and not at the start, because the hours after it are
    # دوپہر too and "دوپہر سے دوپہر 2 بجے تک" would say the word for two
    # things
    "around_tomorrow": "کل {time} کے قریب",
    "around_noon_tomorrow": "کل دوپہر کے قریب",
    "span_hours": "{from} سے {to} تک",
    "span_hours_tomorrow": "کل {from} سے {to} تک",
    "noon_to": "دوپہر",
    "midnight": "آدھی رات",
    "same_time": "اسی دوران",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "تب تک",
    "same_part_later": "کچھ دیر بعد",
    # The parts of the day as the forecasts name them: صبح, دوپہر, سہ
    # پہر (the afternoon proper, which tomorrow's twelve to five is),
    # شام, رات
    "overnight": "آدھی رات کے بعد",
    "early_tomorrow_morning": "کل صبح سویرے",
    "tomorrow_morning": "کل صبح",
    "tomorrow_afternoon": "کل سہ پہر",
    "tomorrow_evening": "کل شام",
    "on_day": "{day} کو",
    "then_early_morning": "صبح سویرے",
    "then_morning": "صبح",
    "then_later_morning": "صبح کے آخری حصے میں",
    "then_afternoon": "سہ پہر کو",
    "then_later_afternoon": "سہ پہر کے آخری حصے میں",
    "then_evening": "شام کو",
    "then_later_evening": "رات کو",
    "this_morning": "آج صبح",
    "this_afternoon": "آج سہ پہر",
    "this_evening": "آج شام",
    "tonight": "آج رات",
    "this_morning_by": "آج صبح تک",
    "this_afternoon_by": "آج سہ پہر تک",
    "this_evening_by": "آج شام تک",
    "tonight_by": "آج رات تک",
    "tomorrow_morning_by": "کل صبح تک",
    "tomorrow_afternoon_by": "کل سہ پہر تک",
    "tomorrow_evening_by": "کل شام تک",
    # The sky is the مطلع, as the forecasts have it
    "sky_clearing": "{time} مطلع صاف ہو جائے گا",
    "sky_clouding": "{time} مطلع ابر آلود ہو جائے گا",
    "on_full_day": "{day} کو",
    "rain_next_chance": "{time} {desc} کا امکان ہے",
    "rain_next_likely": "{time} {desc} کا قوی امکان ہے",
    "rain_next": "{time} {desc} ہوگی",
    "on_two_days": "{first} اور {second} کو",
    "from_day_to_day": "{first} سے {last} تک",
    # After a clause, what follows carries its hedge without a verb:
    # "…، پھر ہفتہ کو برف باری"
    "rain_run_heaviest": "{sentence}، سب سے زیادہ {day}",
    "tomorrow_and_day": "کل اور {second} کو",
    "from_tomorrow_to_day": "کل سے {last} تک",
    "on_tomorrow": "کل",
    "rain_run_with": "{sentence}، {day} {with_art} کے ساتھ",
    "rain_run_then": "{sentence}، پھر {day} {with}",
    "rain_run_heaviest_with": "{sentence}، سب سے زیادہ {day} {with_art} کے ساتھ",
    # The gusts' speed, رفتار, carries the verb
    "gusts_to": "{time} ہوا کے جھکڑوں کی رفتار {speed} تک ہوگی",
    "with_gusts": "{sentence}، اور جھکڑوں کی رفتار {speed} تک ہوگی",
    "freeze_tonight": "{time} درجہ حرارت نقطہ انجماد سے نیچے، {temp} تک گر جائے گا",
    "freeze_light": "{time} درجہ حرارت نقطہ انجماد سے نیچے گر جائے گا",
    "feels_ahead_hot": "{time} {temp} جتنی گرمی محسوس ہوگی",
    "feels_ahead_hot_humid": "{time} نمی کی وجہ سے {temp} جتنی گرمی محسوس ہوگی",
    "feels_ahead_hot_sun": "{time} دھوپ کی وجہ سے {temp} جتنی گرمی محسوس ہوگی",
    "feels_ahead_cold": "{time} {temp} جتنی سردی محسوس ہوگی",
    "feels_ahead_cold_wind": "{time} ہوا کی وجہ سے {temp} جتنی سردی محسوس ہوگی",
    # As the papers report a gauge: "12 ملی میٹر بارش ریکارڈ کی گئی"
    "past_precip": "گزشتہ 24 گھنٹوں میں {amt} {ptype} ریکارڈ کی گئی",
    "snow": "برف باری",
    "rain": "بارش",
    "mixed_precip": "بارش اور برف باری",
    "Snow": "برف",
    "Rain": "بارش",
    "Mix": "بارش و برف",
    "alert_unnamed": "نامعلوم",
    "q_to_close": "بند کرنے کے لیے q",
    "o_to_open": "براؤزر میں کھولنے کے لیے o",
    "scroll": "اسکرول",
    "space_to_now": "ابھی پر واپسی کے لیے اسپیس",
    "hist_near_avg": "اوسط کے قریب",
    "hist_above_avg": "اوسط سے {diff} زیادہ",
    "hist_below_avg": "اوسط سے {diff} کم",
    "avg": "اوسط",
    "of_water": "{amt} پانی",
}


# The sky by the forecasts' مطلع: صاف, زیادہ تر صاف, جزوی ابر آلود,
# زیادہ تر ابر آلود, and ابر آلود for the sky wholly covered.  Freezing
# rain and drizzle "freeze as they fall", جمنے والی; showers are
# rain "off and on", وقفے وقفے سے, as the forecasts write them;
# snow grains are دانے دار برف, granular snow, and in a sentence
# دانے دار برف باری, which happens as برف باری does.
CONDITIONS = {
    0: "صاف", 1: "زیادہ تر صاف", 2: "جزوی ابر آلود", 3: "ابر آلود",
    45: "دھند", 48: "جمنے والی دھند",
    51: "ہلکی بوندا باندی", 53: "بوندا باندی", 55: "تیز بوندا باندی",
    56: "جمنے والی بوندا باندی", 57: "جمنے والی بوندا باندی",
    61: "ہلکی بارش", 63: "بارش", 65: "تیز بارش",
    66: "جمنے والی بارش", 67: "جمنے والی بارش",
    71: "ہلکی برف باری", 73: "برف باری", 75: "شدید برف باری", 77: "دانے دار برف",
    80: "وقفے وقفے سے ہلکی بارش", 81: "وقفے وقفے سے بارش", 82: "وقفے وقفے سے تیز بارش",
    85: "وقفے وقفے سے برف باری", 86: "وقفے وقفے سے شدید برف باری",
    95: "گرج چمک", 96: "گرج چمک", 99: "گرج چمک",
    "mostly_cloudy": "زیادہ تر ابر آلود",
}


# Every noun feminine and singular (see WEATHER).  A thunderstorm is
# what the forecasts call it, گرج چمک کے ساتھ بارش.
PRECIP = {
    51: "ہلکی بوندا باندی", 53: "بوندا باندی", 55: "تیز بوندا باندی",
    56: "جمنے والی بوندا باندی", 57: "جمنے والی بوندا باندی",
    61: "ہلکی بارش", 63: "بارش", 65: "تیز بارش",
    66: "جمنے والی بارش", 67: "جمنے والی بارش",
    71: "ہلکی برف باری", 73: "برف باری", 75: "شدید برف باری", 77: "دانے دار برف باری",
    80: "وقفے وقفے سے ہلکی بارش", 81: "وقفے وقفے سے بارش", 82: "وقفے وقفے سے تیز بارش",
    85: "وقفے وقفے سے برف باری", 86: "وقفے وقفے سے شدید برف باری",
    95: "گرج چمک کے ساتھ بارش", 96: "گرج چمک کے ساتھ بارش", 99: "گرج چمک کے ساتھ بارش",
}


# The thunder alone, for the week's "with thunderstorms" ({with_art}):
# "ہفتہ کو گرج چمک کے ساتھ"
PRECIP_PARTITIVES = {95: "گرج چمک", 96: "گرج چمک", 99: "گرج چمک"}


LOCATIONS = {
    "locations": "مقامات",
    "add": "مقام شامل کریں",
    "clear": "حالیہ مقامات صاف کریں",
    "loading": "{name} کا موسم لوڈ ہو رہا ہے…",
    "failed": "{name} کا موسم لوڈ نہیں ہو سکا۔ براہ کرم دوبارہ کوشش کریں۔",
    "save": "{name} کو طے شدہ مقام بنائیں",
    "saved": "تمام مناظر کے لیے طے شدہ مقام محفوظ ہو گیا: {name}۔",
    "save_failed": "طے شدہ مقام محفوظ نہیں ہو سکا۔ براہ کرم دوبارہ کوشش کریں۔",
    "place_failed": "{name} لوڈ نہیں ہو سکا۔ براہ کرم دوبارہ کوشش کریں۔",
}


RADAR = {
    "loading": "لوڈ ہو رہا ہے…",
    "hint": "اسپیس چلائیں/روکیں · اسکرول/←→ فریم · +/- زوم · گھسیٹیں / wasd سرکائیں · 1 درجہ حرارت · 2 ہوا · c تھیم · v سیٹلائٹ · q باہر",
    "theme": "تھیم",
    "now": "ابھی",
    # "لاہور سے 12 کلومیٹر شمال مشرق میں"
    "near": "{name} سے {dist} {unit} {dir} میں",
    "unit_km": "کلومیٹر",
    "unit_mi": "میل",
    # The points as words, one to each, the intermediates joined with a
    # zero-width non-joiner: Urdu prints no letters for them
    "compass": "شمال شمال\u200cمشرق مشرق جنوب\u200cمشرق جنوب جنوب\u200cمغرب مغرب شمال\u200cمغرب",
    "forecast": "پیش گوئی",
    "echo_pct": "ایکو {pct}%",
    "cloud_pct": "بادل {pct}%",
    "water": "پانی",
    "radar_unavailable": "ریڈار دستیاب نہیں ({err})",
    "no_frames": "ریڈار کا کوئی فریم دستیاب نہیں",
    "credit_model": "بارش کا ماڈل: {source} (یہاں ریڈار نہیں)",
}


# Pakistan's road classes: موٹروے for the M roads, شاہراہ for the
# national highways
MAPS = {
    "unit_m": "میٹر",
    "unit_km": "کلومیٹر",
    "unit_ft": "فٹ",
    "unit_mi": "میل",
    "hint": "wasd · v منظر · / تلاش · ? مدد",
    "hint_route": "r راستہ · n صاف کریں",
    "credit_terrain": "زمینی خدوخال: {source}",
    "credit_lights": "روشنیاں: {source}",
    "credit_clouds": "بادل: {source}",
    "credit_lake_depths": "آبی گہرائی: {source}",
    "credit_directions": "راستے: {source}",
    "unavailable": "زمینی خدوخال کا نقشہ دستیاب نہیں ({err})",
    "streets_unavailable": "سڑکوں کی ٹائلیں دستیاب نہیں ({err})",
    "offline": "ٹائلیں نہیں",
    "mode_terrain": "خدوخال",
    "mode_street": "سڑکیں",
    "sun_over": "سورج عین اوپر: {place}",
    "search_prompt": "جگہ تلاش کریں",
    "search_dest_prompt": "منزل تلاش کریں",
    "search_origin_prompt": "روانگی کی جگہ تلاش کریں",
    "search_hint": "↑↓ انتخاب · enter جائیں · esc بند کریں",
    "search_none": "کوئی نتیجہ نہیں",
    "search_error": "تلاش دستیاب نہیں",
    "dir_wait": "راستہ نکالا جا رہا ہے…",
    "dir_none": "کوئی راستہ نہیں",
    "dir_unavailable": "راستے دستیاب نہیں",
    "profile_car": "گاڑی",
    "profile_bike": "سائیکل",
    "profile_foot": "پیدل",
    # Labels before the places' names, which stand as they are
    "dir_from": "روانگی",
    "dir_to": "منزل",
    "dir_mode": "ذریعہ",
    "steps_hint": "↑↓ مرحلہ · esc بند کریں",
    "help_zoom_pointer": "پوائنٹر پر زوم",
    "help_reset": "شروع پر واپس",
    "help_view": "سڑکیں · خدوخال",
    "help_labels": "نام اور لکیریں",
    "help_sky": "دن کی روشنی · بادل",
    "sky_daylight": "دن کی روشنی",
    "sky_clouds": "بادل",
    "help_spin": "کرہ گھمائیں",
    "help_directions": "راستہ",
    "help_origin": "روانگی کی جگہ طے کریں",
    "help_profile": "سفر کا ذریعہ",
    "poi_airport": "ہوائی اڈا",
    "poi_peak": "چوٹی",
    "poi_station": "اسٹیشن",
    "poi_hospital": "ہسپتال",
    "poi_civic": "سرکاری دفتر · اسکول",
    "poi_lodging": "رہائش",
    "poi_notable": "عجائب گھر · قابل دید",
    "poi_worship": "عبادت گاہ",
    "poi_ferry": "فیری · بندرگاہ",
    "poi_other": "جگہ",
    "poi_capital": "دارالحکومت",
    "hov_motorway": "موٹروے",
    "hov_ramp": "سلپ روڈ",
    "hov_trunk": "شاہراہ",
    "hov_primary": "مرکزی سڑک",
    "hov_secondary": "ثانوی سڑک",
    "hov_minor": "گلی",
    "hov_service": "سروس روڈ",
    "hov_path": "پگڈنڈی",
    "hov_rail": "ریلوے لائن",
    "hov_transit": "پبلک ٹرانسپورٹ لائن",
    "hov_ferry": "فیری",
    "hov_river": "دریا",
    "hov_stream": "ندی",
    "hov_runway": "رن وے",
    "hov_taxiway": "ٹیکسی وے",
    "hov_border": "سرحد",
    "hov_coast": "ساحل",
    "hov_water": "پانی",
    "hov_park": "پارک",
    "hov_building": "عمارت",
    "hov_urban": "آبادی",
}


# The tide is مد و جزر, high water مد and low جزر, as Urdu Wikipedia's
# مدوجزر has them
TIDES = {
    "space_to_now": "ابھی پر واپسی کے لیے اسپیس",
    "waves": "لہریں",
    "swell": "لمبی لہریں",
    "water": "پانی",
    "tide_model": "Open-Meteo کا مد و جزر ماڈل",
    "model_point": "مد و جزر ماڈل",
    "station_id": "اسٹیشن {id}",
    "loading": "لوڈ ہو رہا ہے",
    "period": " ({s} سیکنڈ)",
    "no_tides": "{name} کے لیے مد و جزر کی پیش گوئی دستیاب نہیں۔",
    "load_failed": "{name} کا مد و جزر لوڈ نہیں ہو سکا۔ براہ کرم دوبارہ کوشش کریں۔",
    "high": "مد",
    "low": "جزر",
    "no_data": "مد و جزر کا ڈیٹا نہیں",
    "flood_stage": "سیلاب کی حد",
    "highest_on": "{date} کو بلند ترین {h}",
    "predicted": "پیش گوئی",
    "measured": "پیمائش",
    "modeled": "ماڈل",
    "makeup_headline": "یہاں مد و جزر کے اسباب",
    "makeup_twice": "دن میں دو بار",
    "makeup_once": "دن میں ایک بار",
    "makeup_moon": "چاند",
    "makeup_sun": "سورج",
    "makeup_distance": "زمین سے چاند کا فاصلہ",
    # Declination said plainly, as how far from the equator each
    # stands: میل, the astronomers' word, is also the mile
    "makeup_moon_tilt": "خط استوا سے چاند کی دوری",
    "makeup_sun_tilt": "خط استوا سے سورج کی دوری",
    "makeup_key_size": "ہر بلندی اس سبب سے آنے والے اتار چڑھاؤ کا نصف ہے۔",
    "makeup_key_gain": "× اس کا موازنہ ایک مثالی سمندر میں اسی سبب کے حصے سے کرتا ہے۔",
    "makeup_key_sea": "سمندر کی شکل اور گہرائی طے کرتی ہیں کہ یہاں یہ کتنا بڑا ہوتا ہے۔",
    "makeup_key_phases": "نیا چاند، پورا چاند",
    # The first letter of قریب ترین
    "makeup_mark_near": "ق",
    "makeup_key_near": "چاند قریب ترین",
    # After the marks, which are the words شمال and جنوب themselves
    "makeup_key_far": "خط استوا سے سب سے زیادہ دوری",
    "makeup_key_equator": "خط استوا کے اوپر",
}


# شفق, morning and evening, as Urdu Wikipedia defines it; آفتاب نصف
# شب and قطبی رات are its titles
SUNSHINE = {
    "today": "آج",
    "in_day": "{n} دن میں",
    "in_days": "{n} دن میں",
    "day_ago": "{n} دن پہلے",
    "days_ago": "{n} دن پہلے",
    "sky_night": "رات",
    "sky_astronomical": "فلکیاتی شفق",
    "sky_nautical": "بحری شفق",
    "sky_civil": "شہری شفق",
    "sky_day": "دن",
    "midnight_sun": "آفتاب نصف شب",
    "polar_night": "قطبی رات",
    "solar_noon": "شمسی دوپہر",
    "sunrise": "طلوع آفتاب",
    "sunset": "غروب آفتاب",
}


# جون and جولائی share their first letter, and so do جنوری and
# جون, and اپریل, اگست and اکتوبر: month numbers, as Persian has them
CHART_MONTHS = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"]


HOURS = {"night": "رات", "in_time": "{dur} میں", "koku": "1 کوکو", "fast": "روزہ",
         "midnight": "آدھی رات", "iftar": "افطار",
         # The Sabbath candles, on the marks line and in --json
         "candles": "شمعیں", "candle_lighting": "شمعیں روشن کرنا"}


# The time of day, then the bell's count, as the kanji have it ("صبح
# پانچ", not "پانچ بجے"); the full name adds the animal's پہر
EDO_HOURS = {
    "ake_mutsu": "پو پھٹے چھ",
    "ake_mutsu_full": "پو پھٹے چھ، خرگوش کا پہر",
    "asa_itsutsu": "صبح پانچ",
    "asa_itsutsu_full": "صبح پانچ، ڈریگن کا پہر",
    "asa_yotsu": "صبح چار",
    "asa_yotsu_full": "صبح چار، سانپ کا پہر",
    "hiru_kokonotsu": "دوپہر نو",
    "hiru_kokonotsu_full": "دوپہر نو، گھوڑے کا پہر",
    "hiru_yatsu": "دن آٹھ",
    "hiru_yatsu_full": "دن آٹھ، بکری کا پہر",
    "yuu_nanatsu": "عصر سات",
    "yuu_nanatsu_full": "عصر سات، بندر کا پہر",
    "kure_mutsu": "شام چھ",
    "kure_mutsu_full": "شام چھ، مرغ کا پہر",
    "yoru_itsutsu": "رات پانچ",
    "yoru_itsutsu_full": "رات پانچ، کتے کا پہر",
    "yoru_yotsu": "رات چار",
    "yoru_yotsu_full": "رات چار، سؤر کا پہر",
    "yoru_kokonotsu": "آدھی رات نو",
    "yoru_kokonotsu_full": "آدھی رات نو، چوہے کا پہر",
    "yoru_yatsu": "رات آٹھ",
    "yoru_yatsu_full": "رات آٹھ، بیل کا پہر",
    "akatsuki_nanatsu": "سحر سات",
    "akatsuki_nanatsu_full": "سحر سات، شیر کا پہر",
}


# The prayers as Pakistani timetables print them; the fast's start in
# Ramadan is سحری, the column those timetables give it
PRAYERS = {
    "imsak": "سحری",
    "fajr": "فجر",
    "dhuhr": "ظہر",
    "asr": "عصر",
    "maghrib": "مغرب",
    "isha": "عشاء",
}


MOON = {
    "illuminated": "{pct}% روشن",
    "age": "{total} میں سے دن {age}",
    "lunar_age": "چاند کی عمر {age} دن",
    "up_now": "اس وقت آسمان پر",
    "above_horizon": "افق سے {alt}° اوپر",
    "below_horizon": "افق سے نیچے",
    "moonrise": "چاند کا طلوع",
    "moonset": "چاند کا غروب",
    "in_days": "{days} دن میں",
    "begins_at_sunset": "غروب آفتاب سے شروع",
    "in_time": "{dur} میں",
    "year_day": "{total} میں سے دن {n}",
    "week_of_summer": "گرمیوں کا ہفتہ {n}",
    "week_of_winter": "سردیوں کا ہفتہ {n}",
    # The almanac's halves of the month, after the phase on its line
    # (which already says بڑھتا or گھٹتا چاند): the moonlit evenings and
    # the dark ones, as the Thai dates below count them too
    "light_of_moon": "چاندنی راتیں",
    "dark_of_moon": "اندھیری راتیں",
    "good_for": "{things} کے لیے موزوں",
    "hold_off": "{things} مؤخر کریں",
    "light_good": "زمین کے اوپر اگنے والی فصلوں کی بوائی، پیوند کاری، پنیری لگانا",
    "light_hold": "جڑ والی فصلیں",
    "dark_good": "جڑ والی فصلیں، کانٹ چھانٹ، گوڈی",
    "dark_hold": "زمین کے اوپر اگنے والی فصلوں کی بوائی",
    "solunar_major": "سولونر کے بڑے اوقات",
    "solunar_minor": "چھوٹے اوقات",
    # Urdu Wikipedia's titles
    "spring_equinox": "اعتدال ربیعی",
    "summer_solstice": "گرمائی انقلاب شمسی",
    "autumn_equinox": "اعتدال خریفی",
    "winter_solstice": "سرمائی انقلاب شمسی",
    "lunar_date": "مہینہ {month}، دن {day}",
    "lunar_date_leap": "اضافی مہینہ {month}، دن {day}",
    "lunar_month_start": "ماہ {month}",
    "thai_month": "مہینہ {month}",
    # The Thai count is of nights (ค่ำ) in the light half and the dark
    "thai_waxing": "{month} · چاندنی رات {day}",
    "thai_waning": "{month} · اندھیری رات {day}",
    # {animal} in the oblique case that کا asks for (ZODIAC)
    "animal_year": "{animal} کا سال",
    "wan_phra": "وان پھرا",
    "wan_phra_today": "آج وان پھرا",
    # As the papers' mastheads write it: "18 جمادی الثانی 1448ھ", the
    # era's ھ written onto the year
    "hijri_date": "{day} {month} {year}{era}",
    "hijri_era": "ھ",
    "hijri_title": "{month} {year}{era}",
    "hijri_title_span": "{first} – {last} {year}{era}",
    "year_turn": "نوروز {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "{month} کا آغاز",
}


MOON_CALENDARS = {
    "chinese": "چینی",
    "japanese": "جاپانی",
    "korean": "کوریائی",
    "vietnamese": "ویتنامی",
    "thai": "تھائی",
    "hawaiian": "ہوائی",
    "samoan": "ساموائی",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "ہجری",
    "hebrew": "عبرانی",
    "icelandic": "آئس لینڈی",
    "almanac": "Old Farmer's Almanac",
    "none": "کوئی نہیں",
}


# No Urdu source names the solar terms: the equinoxes and solstices as
# Urdu Wikipedia titles them (as in MOON), the other twenty in pinyin.
SOLAR_TERMS = {
    "spring_equinox": "اعتدال ربیعی",
    "clear_and_bright": "Qingming",
    "grain_rain": "Guyu",
    "start_of_summer": "Lixia",
    "grain_buds": "Xiaoman",
    "grain_in_ear": "Mangzhong",
    "summer_solstice": "گرمائی انقلاب شمسی",
    "minor_heat": "Xiaoshu",
    "major_heat": "Dashu",
    "start_of_autumn": "Liqiu",
    "end_of_heat": "Chushu",
    "white_dew": "Bailu",
    "autumn_equinox": "اعتدال خریفی",
    "cold_dew": "Hanlu",
    "frosts_descent": "Shuangjiang",
    "start_of_winter": "Lidong",
    "minor_snow": "Xiaoxue",
    "major_snow": "Daxue",
    "winter_solstice": "سرمائی انقلاب شمسی",
    "minor_cold": "Xiaohan",
    "major_cold": "Dahan",
    "start_of_spring": "Lichun",
    "rain_water": "Yushui",
    "awakening_of_insects": "Jingzhe",
}


# Urdu Wikipedia's titles where it has them: چینی سال نو, لالٹین
# تہوار.  The Dragon Boat and Mid-Autumn festivals are named after the
# pattern of لالٹین تہوار; the rest have no Urdu name and keep their
# own (the Vietnamese where the English is a gloss).
LUNAR_FESTIVALS = {
    "chinese_new_year": "چینی سال نو",
    "lantern_festival": "لالٹین تہوار",
    "dragon_boat": "ڈریگن بوٹ تہوار",
    "qixi": "Qixi",
    "mid_autumn": "وسط خزاں کا تہوار",
    "double_ninth": "Chongyang",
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
    "tet_trung_thu": "وسط خزاں کا تہوار",
    "kitchen_gods": "Ông Táo",
}


# سونگ کران and لوے کراتھونگ as Urdu Wikipedia titles them; the
# Buddhist holy days, which it has no article for, as the Thai calendar
# names them.
THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Visakha Bucha",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "لوے کراتھونگ",
    "songkran": "سونگ کران",
}


# The counsel itself stays in the Council's English words.
PACIFIC_COUNSEL = {
    "source": "ماخذ: {site}",
}


# In the oblique case, as animal_year's "{animal} کا سال" has them:
# "گھوڑے کا سال".  شیر is the tiger in Urdu.
ZODIAC = {
    "rat": "چوہے",
    "ox": "بیل",
    "tiger": "شیر",
    "rabbit": "خرگوش",
    "dragon": "ڈریگن",
    "snake": "سانپ",
    "horse": "گھوڑے",
    "goat": "بکری",
    "monkey": "بندر",
    "rooster": "مرغ",
    "dog": "کتے",
    "pig": "سؤر",
}


# As Urdu Wikipedia's اسلامی تقویم lists them, and the mastheads print
# them
HIJRI_MONTHS = {
    "muharram": "محرم",
    "safar": "صفر",
    "rabi_al_awwal": "ربیع الاول",
    "rabi_al_thani": "ربیع الثانی",
    "jumada_al_ula": "جمادی الاول",
    "jumada_al_thani": "جمادی الثانی",
    "rajab": "رجب",
    "shaban": "شعبان",
    "ramadan": "رمضان",
    "shawwal": "شوال",
    "dhu_al_qadah": "ذوالقعدہ",
    "dhu_al_hijjah": "ذوالحجہ",
}


# Urdu Wikipedia's titles (اسلامی نیا سال، شب قدر، یوم عرفہ، عید
# الفطر), with عاشورہ, عید میلاد النبی and عید الاضحیٰ as Pakistan's
# calendars and papers write them, which Urdu Wikipedia redirects
HIJRI_OBSERVANCES = {
    "new_year": "اسلامی نیا سال",
    "ashura": "عاشورہ",
    "mawlid": "عید میلاد النبی",
    "ramadan": "رمضان کا آغاز",
    "qadr": "شب قدر",
    "eid_fitr": "عید الفطر",
    "arafah": "یوم عرفہ",
    "eid_adha": "عید الاضحیٰ",
}


# Pakistan's months begin with its own sighting of the crescent, the
# مرکزی رویت ہلال کمیٹی's, and India's with local sightings
HIJRI_SIGHTING_NOTE = "ام القریٰ کے مطابق؛ مقامی رویت ہلال سے ایک دن کا فرق ہو سکتا ہے"


# Urdu Wikipedia's نوروز, شب یلدا, چہار شنبہ سوری and مہرگان; the
# others, which it has no article for, in their Persian spelling
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "نوروز",
    "sizdah_bedar": "سیزدہ بدر",
    "tirgan": "تیرگان",
    "mehregan": "مہرگان",
    "yalda": "شب یلدا",
    "sadeh": "جشن سدہ",
    "chaharshanbe_suri": "چہار شنبہ سوری",
}


SKY = {
    "sun": "سورج", "moon": "چاند",
    "mercury": "عطارد", "venus": "زہرہ", "mars": "مریخ",
    "jupiter": "مشتری", "saturn": "زحل", "uranus": "یورینس",
    "neptune": "نیپچون",
    "facing": "{dir} کی طرف",
    "field_of_view": "میدان نظر {deg}°",
    "overhead": "سمت الراس پر",
    "planets_none": "کوئی سیارہ افق سے اوپر نہیں",
    "star": "ستارہ",
    "magnitude": "قدر {mag}",
    "search_prompt": "نام یا کیٹلاگ نمبر",
    "search_none": "اس نام کا کچھ نہیں ملا",
    # The rising is the subject, so nothing agrees with the name
    "rises_at": "{name} کا طلوع: {time}، {dir} میں",
    "never_rises": "یہاں سے {name} کا طلوع کبھی نہیں ہوتا",
    "search_jump": "اس لمحے پر جانے کے لیے دوبارہ enter",
    "tradition": "روایت",
}


# The adjectives as Urdu forms them from the names; the proper names in
# Urdu letters
SKY_CULTURES = {
    "anutan": "انوتا",
    "belarusian": "بیلاروسی",
    "blackfoot": "بلیک فٹ",
    "boorong": "بورونگ",
    "bugis": "بوگس",
    "chinese": "چینی",
    "chinese-modern": "جدید چینی",
    "hawaiian": "ہوائی",
    "indian": "ہندوستانی ویدک",
    "japanese": "جاپانی منازل قمر",
    "mandar": "مندار",
    "maori": "ماؤری",
    "mongolian": "منگول",
    "norse": "اسکینڈے نیویائی",
    "romanian": "رومانیائی",
    "ruelle": "روئیل",
    "sami": "سامی",
    "siberian": "سائبیریائی",
    "tongan": "ٹونگائی",
    "tukano": "ٹوکانو",
    "snt": "مغربی (Sky & Telescope)",
    "rey": "مغربی (H.A.Rey)",
}


# The months as Urdu Wikipedia titles each one (نیسان، ایار، سیوان،
# تموز، ایلول، تیشری، حشوان، کیسلو، تیوت، شواط، آذار); Av, which has
# no article of its own, as its تشعا بآب writes it; the two Adars as
# its عبرانی تقویم counts them, اول and دوم.
HEBREW_MONTHS = {
    "nisan": "نیسان",
    "iyar": "ایار",
    "sivan": "سیوان",
    "tammuz": "تموز",
    "av": "آب",
    "elul": "ایلول",
    "tishrei": "تیشری",
    "cheshvan": "حشوان",
    "kislev": "کیسلو",
    "tevet": "تیوت",
    "shevat": "شواط",
    "adar": "آذار",
    "adar_2": "آذار دوم",
    "adar_1": "آذار اول",
}


# Urdu Wikipedia's titles: روش ہشاناہ، یوم کپور، عید خیام، حنوکاہ،
# عید پوریم، عید فسح، شبوعوت، تشعا بآب.  Shemini Atzeret, Simchat Torah
# and Tu BiShvat have no Urdu name and keep their own.
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "روش ہشاناہ",
    "yom_kippur": "یوم کپور",
    "sukkot": "عید خیام",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simchat Torah",
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simchat Torah",
    "hanukkah": "حنوکاہ",
    "tu_bishvat": "Tu BiShvat",
    "purim": "عید پوریم",
    "pesach": "عید فسح",
    "shavuot": "شبوعوت",
    "tisha_bav": "تشعا بآب",
}


# The command line.  What a person tells the program is in the polite
# imperative (دکھائیں، محفوظ کریں), as HELP's; what the program asks of
# them too ("… چلائیں").  Commands, flags, choices, variables and paths
# stay in Latin letters, and a list of choices is joined by ", " as the
# code joins one.  A command is a کمانڈ, a flag a فلیگ, a setting a
# ترتیب, a default طے شدہ, a directory a ڈائریکٹری, the shell شیل.
CLI = {
    "or_two": "{first} یا {last}",
    "or_more": "{rest} یا {last}",

    # The usage screen
    "usage_description": ("linecast {version} — موسم، دھوپ، چاند، آسمان، مد و جزر، ریڈار اور "
                          "نقشے، ٹرمینل کے لیے"),
    "section_commands": "کمانڈز",
    "section_settings": "ترتیبات (اکیلے چلانے پر دکھاتی ہیں، قدر دینے پر محفوظ کرتی ہیں)",
    "section_housekeeping": "دیکھ بھال",
    "usage_epilog": ("ایک بار کے لیے فلیگ ترتیب کی جگہ لے لیتا ہے: --location \"ملتان\" "
                     "یا 41.88,-87.63، --lang fr، --imperial، --24h۔ اختیارات دیکھنے کے لیے "
                     "کسی بھی کمانڈ کو --help کے ساتھ چلائیں۔"),
    "moon_tonight": "{icon} {name}، {percent} روشن",
    "blurb_weather": "موجودہ موسم، دن کا درجہ حرارت، پیش گوئی اور انتباہات",
    "blurb_sunshine": "آسمان میں سورج کا راستہ، صبح سے شام تک، یا پورا سال",
    "blurb_moon": "آج رات کا چاند، اس کا طلوع و غروب اور مہینے کا کیلنڈر",
    "blurb_sky": "آپ کے اوپر ستارے، سیارے اور کہکشاں، جیسے آپ دیکھیں گے",
    "blurb_tides": "قریب ترین اسٹیشن کا مد و جزر، یا نہ ہو تو عالمی ماڈل",
    "blurb_radar": "نقشے پر موسمی ریڈار، گزشتہ گھنٹہ اور اگلا",
    "blurb_maps": "سڑکوں کے نقشے، سایہ دار زمینی خدوخال اور راستے",
    "blurb_link": "linecast کے ساتھ مختصر کمانڈز: weather, moon وغیرہ",
    "blurb_doctor": "فائلیں کہاں ہیں، ٹرمینل کیا دکھاتا ہے، کون جواب دیتا ہے",
    "blurb_completion": "bash, zsh, fish یا nushell کے لیے تکمیل کا اسکرپٹ",
    "blurb_location": "ایک مقررہ جگہ، اس جگہ کے بجائے جو آپ کا IP پتا بتاتا ہے",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: ہوا کی رفتار کی اکائی، باقی اکائیاں جو بھی ہوں",
    "blurb_clock": "12 گھنٹے یا 24 گھنٹے",
    "blurb_week": "{choices}: چاند کے مہینے والے منظر میں ہفتے کا پہلا دن",
    "blurb_dewpoint": "{choices}: گھنٹہ وار درجہ حرارت کے خم کے پیچھے نقطہ شبنم کی مدھم لکیر",
    "blurb_dates": "{choices}، تاریخیں لکھنے کے لیے (فارسی میں solar-hijri طے شدہ)",
    "blurb_digits": "latin (0-9) یا native، اعداد لکھنے کے لیے (فارسی میں طے شدہ native، ۰-۹)",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: چاند کے ساتھ دکھایا جانے والا روایتی کیلنڈر",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong اور سترہ مزید، یا none: "
                      "آسمان کس روایت کے مجمع النجوم بنائے"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili یا none: "
                    "وہ گھنٹے جن میں sunshine دن پڑھتا ہے"),

    # argparse's own words
    "argparse_usage": "استعمال: ",
    "argparse_options": "اختیارات",
    "argparse_positionals": "مقام کے لحاظ سے دلائل",
    "argparse_error": "{prog}: خرابی: {message}",

    "help_flag": "یہ مدد دکھائیں اور باہر نکلیں",
    "version_flag": "پروگرام کا ورژن نمبر دکھائیں اور باہر نکلیں",
    "debug_flag": "تشخیصی معلومات stderr پر دکھائیں",

    # A view's --help
    "view_epilog": "لائیو منظر میں کنٹرول دیکھنے کے لیے ? دبائیں؛ Esc مدد بند کرتا ہے۔",
    "group_units_clock_language": "اکائیاں، گھڑی اور زبان",
    "group_units_language": "اکائیاں اور زبان",
    "group_clock_language": "گھڑی اور زبان",
    "group_language": "زبان",
    "group_icons_colors": "آئیکن اور رنگ",
    "group_output": "آؤٹ پٹ",
    "group_other": "دیگر",

    # The flags most views share
    "location_help": "مقام، 'lat,lng' یا جگہ کے نام کی صورت میں",
    "celsius_help": "درجہ حرارت سیلسیئس میں، باقی اکائیاں جو بھی ہوں",
    "fahrenheit_help": "درجہ حرارت فارن ہائیٹ میں، باقی اکائیاں جو بھی ہوں",
    "kn_knots": "kn (ناٹ)",
    "wind_units_help": ("{choices}\nہوا کی رفتار اسی اکائی میں، باقی اکائیاں جو بھی ہوں۔ طے شدہ: "
                        "امپیریل اکائیوں کے ساتھ mph؛ میٹرک کے ساتھ ان زبانوں میں m/s جن کی "
                        "پیش گوئیاں اسے استعمال کرتی ہیں، ورنہ km/h؛ 'linecast wind' ایک کو "
                        "محفوظ کرتا ہے"),
    "clock_24_help": "24 گھنٹے کی گھڑی",
    "clock_12_help": "12 گھنٹے کی گھڑی",
    "lang_help": ("{codes}؛ یا کوئی علاقائی شکل: {variants}\nوہ زبان جس میں linecast بات کرتا "
                  "ہے۔ طے شدہ: ٹرمینل کی زبان؛ 'linecast language' ایک کو محفوظ کرتا ہے"),
    "icons_help": ("Nerd Font کے آئیکن، معیاری ایموجی یا سادہ یونیکوڈ۔ طے شدہ: جو ٹرمینل دکھا "
                   "سکے؛ 'linecast icons' ایک کو محفوظ کرتا ہے"),
    "classic_colors_help": "رنگوں کا ایک مقررہ سیٹ، ٹرمینل کے رنگوں سے ملائے گئے سیٹ کے بجائے",
    "print_help": "لائیو منظر کے بجائے ایک بار پرنٹ کریں",
    "width_help": "خانوں میں یا ٹرمینل کے فیصد میں چوڑائی، مثلاً 80 یا 50% (یعنی --print بھی)",
    "height_help": "خانوں میں یا ٹرمینل کے فیصد میں اونچائی، مثلاً 24 یا 50% (یعنی --print بھی)",
    "oneline_help": "ایک سطر، اسٹیٹس بار یا پرامپٹ کے لیے",
    "prose_help": "پیش گوئی عبارت کی صورت میں پرنٹ کریں؛ --oneline کے ساتھ اس کے بعد آتی ہے",
    "json_help": "مشین کے پڑھنے کے لیے JSON آؤٹ پٹ (یعنی --print بھی)",
    "search_help": "مقام تلاش کریں اور باہر نکلیں",

    # Errors in the flags
    "zoom_invalid": "صفر سے زیادہ ڈگری درکار تھی، ملی: {value}",
    "dimension_invalid": "خانوں کی مثبت تعداد یا فیصد درکار ہے (0 < % <= 100)",
    "wind_units_invalid": "{choices} درکار تھا، ملا: {value}",
    "flags_together": "{first} کو {second} کے ساتھ استعمال نہیں کیا جا سکتا",
    "size_flags_together": "--width اور --height منظر کا سائز طے کرتے ہیں؛ {flags} کے ساتھ استعمال نہیں ہو سکتے",
    "view_flag_refused_today": "{flag} کا کوئی {mode} آؤٹ پٹ نہیں ({flag} ایک منظر ہے؛ {mode} آج کا حال بتاتا ہے)",
    "view_flag_refused_now": "{flag} کا کوئی {mode} آؤٹ پٹ نہیں ({flag} ایک منظر ہے؛ {mode} اس لمحے کا حال بتاتا ہے)",

    # weather --help
    "weather_metric_help": "میٹرک اکائیاں: سیلسیئس، km/h (جو زبانیں m/s استعمال کرتی ہیں ان میں m/s)، ملی میٹر",
    "weather_imperial_help": "امپیریل اکائیاں: فارن ہائیٹ، mph، انچ",
    "weather_temp_range_help": ("درجہ حرارت کے گراف کا پیمانہ: یہاں کا ایک عام سال (climate)، صرف یہ "
                                "پیش گوئی (forecast)، یا -40 سے 50°C (world)۔ طے شدہ: auto، جو "
                                "کھڑکی کافی اونچی ہو تو climate ہے"),
    "weather_no_shading_help": "گھنٹہ وار گراف کے پیچھے دن اور رات کا سایہ نہیں",
    "weather_dewpoint_help": "گھنٹہ وار درجہ حرارت کے خم کے پیچھے نقطہ شبنم کی مدھم لکیر",
    "weather_year_help": ("سال کے منظر پر کھولیں: زیادہ سے زیادہ، کم سے کم درجہ حرارت اور بارش، "
                          "گزشتہ دس سال کے مقابلے میں (v پیش گوئی / مہینہ / سال بدلتا ہے)"),
    "weather_month_help": ("اس مہینے کے گھنٹہ وار درجہ حرارت پر کھولیں (تیر کی کلیدیں مہینے بدلتی ہیں؛ "
                           "m درجہ حرارت / فرق بدلتا ہے)"),
    "weather_month_departure_help": "اس مہینے میں دس سالہ گھنٹہ وار اوسط سے فرق پر کھولیں",

    # tides --help
    "tides_metric_help": "اونچائیاں میٹر میں",
    "tides_imperial_help": "اونچائیاں فٹ میں",
    "tides_location_help": "آپ کے مقام کے بجائے 'lat,lng' یا کسی جگہ کے نام کا قریب ترین اسٹیشن تلاش کریں",
    "tides_station_help": "اسٹیشن کی شناخت یا نام (کسی بھی فراہم کنندہ کا)",
    "tides_search_help": "اسٹیشن تلاش کریں اور باہر نکلیں؛ تلاش کے الفاظ کے بغیر --nearby جیسا",
    "tides_nearby_help": "مد و جزر کے قریب ترین اسٹیشنوں کی فہرست دکھائیں اور باہر نکلیں",
    "tides_month_help": "مہینے کے منظر پر کھولیں: ہر دن کے مد و جزر کی ایک قطار (v مناظر بدلتا ہے)",
    "tides_year_help": ("سال کے منظر پر کھولیں: روزانہ کی متوقع حد اور ناپی گئی انتہائیں، جہاں دستیاب "
                        "ہوں؛ ایسا ماخذ درکار ہے جس کے پاس پورے سال کی پیش گوئی ہو"),
    "tides_makeup_help": ("اسباب کے منظر پر کھولیں: مہینے، سال اور چاند کے لمبے چکر میں مد و جزر کے "
                          "اسباب؛ ایسا ماخذ درکار ہے جس کے پاس پورے سال کی پیش گوئی ہو"),

    # sunshine --help
    "sunshine_no_text_help": "معاون متن چھپائیں، مقام اور گھڑی رہنے دیں (t آن / آف کرتا ہے)",
    "sunshine_year_help": ("سال کے منظر پر کھولیں: سال کا ہر دن دن اور رات کے آسمان کے ایک کالم کی "
                           "صورت میں (v مناظر بدلتا ہے)"),
    "sunshine_dst_help": ("سال کے منظر میں گھڑی کی تبدیلیاں سیڑھی کی طرح دکھائیں، ہر دن اپنے UTC "
                          "فرق کے ساتھ (طے شدہ: پورے سال آج کا فرق)"),
    "sunshine_hours_help": ("{choices}\nدن کو کسی روایت کے گھنٹوں میں پڑھتا ہے۔ کسی مخصوص طریقے یا "
                            "مسلک کے مطابق نماز کے اوقات، جیسے islamic-mwl، 'linecast hours "
                            "--help' میں درج ہیں۔ طے شدہ: آپ کی زبان کے اپنے گھنٹے، اگر ہوں؛ "
                            "'linecast hours' ایک کو محفوظ کرتا ہے"),

    # moon --help
    "moon_no_text_help": "قرص والے منظر کا متن چھپائیں (t آن / آف کرتا ہے؛ کیلنڈر وہی رہتا ہے)",
    "moon_month_help": ("مہینے کے منظر پر کھولیں: مہینے بھر کے چاند کے مراحل کا کیلنڈر (v مناظر "
                        "بدلتا ہے)"),
    "moon_calendar_help": ("{choices}\nایک روایتی کیلنڈر اور اس کے تہوار، یا Old Farmer's Almanac "
                           "شامل کرتا ہے۔ طے شدہ: آپ کی زبان کا اپنا کیلنڈر، اگر ہو؛ 'linecast "
                           "calendar' ایک کو محفوظ کرتا ہے"),
    "moon_week_start_help": ("مہینے والے منظر میں ہفتے کا پہلا دن۔ طے شدہ: جو آپ کے ملک کے کیلنڈر "
                             "استعمال کرتے ہیں؛ 'linecast week' ایک کو محفوظ کرتا ہے"),

    # sky --help.  The examples are the catalogue's names, which the sky
    # finds: it has no Urdu names yet.
    "sky_facing_help": ("کس طرف دیکھنا ہے: قطب نما کی کوئی سمت (N, NE, E, …) یا ڈگریوں میں زاویہ "
                        "(طے شدہ: چاند اگر افق سے اوپر ہو، ورنہ کوئی روشن سیارہ، ورنہ جنوب)"),
    "sky_at_help": ("آسمان کی کسی چیز پر اس کے نام یا کیٹلاگ نمبر سے کھولیں (Vega, Jupiter, "
                    "Orion, M31)، اسے پورا دکھانے والے زوم کے ساتھ"),
    "sky_fov_help": ("اسکرین پر آسمان کتنے ڈگری چوڑا ہو، 6 سے 236 تک (طے شدہ 110؛ لائیو زوم + "
                     "اور - سے)"),
    "sky_culture_help": ("{choices}\nIAU کے بجائے کسی اور روایت کے مجمع النجوم اور ستاروں کے نام "
                         "بناتا ہے؛ c لائیو منظر میں انہیں ایک ایک کر کے بدلتا ہے۔ طے شدہ: آپ کی "
                         "زبان کا اپنا آسمان، اگر ہو؛ 'linecast culture' ایک کو محفوظ کرتا ہے"),

    # radar --help
    "radar_metric_help": ("میٹرک اکائیاں: سیلسیئس، km/h (جو زبانیں m/s استعمال کرتی ہیں ان میں "
                          "m/s)، کلومیٹر"),
    "radar_imperial_help": "امپیریل اکائیاں: فارن ہائیٹ، mph، میل",
    "radar_zoom_help": "اوپر سے نیچے تک دکھائے گئے عرض بلد کے درجے (طے شدہ 6)",
    "radar_theme_help": ("{choices}\nوہ رنگ جن میں بارش اور برف دکھائی جاتی ہے؛ t لائیو منظر میں "
                         "ایک چنتا ہے۔ طے شدہ: terminal، آپ کے ٹرمینل کے اپنے رنگوں سے بنا پیمانہ"),
    "radar_layer_help": ("{choices}\nنقشہ کیا دکھاتا ہے: ریڈار سے بارش اور برف، یا سیٹلائٹ سے "
                         "بادلوں کی گھنٹہ وار تصویر؛ S لائیو منظر میں ان کے درمیان بدلتا ہے۔ "
                         "طے شدہ: radar"),
    "radar_layers_help": ("{choices}\nاس کے اوپر: درجہ حرارت رنگت کی صورت میں اور ہوا تیروں کی "
                          "صورت میں؛ 1 اور 2 لائیو منظر میں انہیں آن / آف کرتے ہیں۔ طے شدہ: کوئی نہیں"),
    "radar_source_help": ("librewxr, rainviewer یا iem (NEXRAD، صرف امریکا): فریموں کا ایک ماخذ، "
                          "اس جگہ کے لیے چنے گئے ماخذ کے بجائے، تاکہ دیکھا جا سکے کہ ہر ایک کیا "
                          "دکھاتا ہے"),

    # maps --help
    "maps_metric_help": "میٹرک اکائیاں: کلومیٹر اور میٹر",
    "maps_imperial_help": "امپیریل اکائیاں: میل اور فٹ",
    "maps_no_text_help": "اوپر اور نیچے کی سطریں چھپائیں (t آن / آف کرتا ہے؛ f نام سنبھالتا ہے)",
    "maps_zoom_help": ("اوپر سے نیچے تک دکھائے گئے عرض بلد کے درجے (طے شدہ: سڑکوں کے منظر میں "
                       "0.05، خدوخال میں 4)"),
    # The choices beside what they are, since they are typed in Latin
    "maps_view_help": ("سڑکوں کا نقشہ (street)، زمینی خدوخال (terrain)، یا now: دن کی روشنی اور "
                       "بادلوں کے ساتھ آہستہ گھومتا ہوا کرہ ارض، متن اور نام چھپے ہوئے (t, f, اسپیس "
                       "آن / آف کرتے ہیں)۔ طے شدہ: street"),
    "maps_to_help": "روانگی کی جگہ سے کسی جگہ یا 'lat,lng' تک راستہ",
    "maps_from_help": "کسی جگہ یا 'lat,lng' سے راستہ (طے شدہ: آپ کا مقام)",
    "maps_profile_help": "{choices}: راستہ کیسے طے کرنا ہے (طے شدہ car)",

    # completion --help
    "completion_description": ("شیل کے لیے تکمیل کا اسکرپٹ پرنٹ کریں، جس میں ہر کمانڈ، فلیگ اور "
                               "مختصر نام شامل ہوں"),
    "completion_epilog": ("Bash اور zsh: source <(linecast completion bash)۔ Fish: linecast "
                          "completion fish | source۔ Nushell: اسکرپٹ "
                          "~/.config/nushell/completions میں محفوظ کریں اور config.nu میں `use` "
                          "کریں؛ اس میں وہ مختصر نام آتے ہیں جو `linecast link` تب تک بنا چکا ہو۔"),
    "completion_shell_help": "bash, zsh, fish یا nu (nushell)",
    "completion_unknown_shell": "linecast completion: نامعلوم شیل '{shell}'",
    "completion_shells": "ان میں سے ایک درکار ہے: {shells}",

    # link
    "link_description": "مختصر کمانڈز linecast کے لنک کی صورت میں بنائیں (یا ہٹائیں)",
    "link_dir_help": "لنک کہاں رکھنے ہیں (طے شدہ: linecast کے ساتھ)",
    "link_remove_help": "اس کمانڈ کے بنائے ہوئے لنک ہٹائیں",
    "link_in": "{directory} میں:",
    "link_linked": "{name}: linecast سے لنک کر دیا گیا",
    "link_copied": "{name}: linecast کی نقل بنا دی گئی",
    "link_kept": "پہلے سے لنک شدہ: {names}",
    "link_refused": ("{name}: یہاں کوئی اور چیز انسٹال ہے، اسے چھیڑا نہیں گیا (اس کے بجائے alias "
                     "{name}='linecast {name}')"),
    "link_not_on_path": "{directory} آپ کے PATH میں نہیں ہے۔",
    "link_removed": "ہٹا دیے گئے: {names}",
    "link_none_removed": "ہٹانے کو کچھ نہیں",
    "link_not_ours": "{name}: linecast کا لنک نہیں، اسے چھیڑا نہیں گیا",
    "link_no_binary": ("linecast link کو انسٹال شدہ linecast فائل درکار ہے؛ اسے `linecast link` "
                       "کی صورت میں چلائیں، python -m کے ذریعے نہیں۔"),
    "link_not_a_directory": "{directory} ڈائریکٹری نہیں ہے۔",
    "link_cannot_write": ("{directory} میں لکھا نہیں جا سکتا: {reason}۔ --dir لنک آپ کی اپنی کسی "
                          "ایسی ڈائریکٹری میں رکھتا ہے جو PATH میں ہو، جیسے ~/.local/bin۔"),

    # Errors a command ends with
    "unknown_command": "linecast: نامعلوم کمانڈ '{command}'",
    "did_you_mean": "کیا آپ کا مطلب '{command}' تھا؟",
    "run_help": "استعمال کے لیے 'linecast --help' چلائیں۔",
    "place_not_found": "\"{query}\" سے ملتی کوئی جگہ نہیں ملی۔",
    "place_off_planet": ("\"{query}\" زمین پر نہیں: عرض بلد -90 سے 90 تک ہوتا ہے اور طول بلد -180 "
                         "سے 180 تک۔"),
    "search_failed": "تلاش ناکام رہی: {error}",
    "location_unknown": "مقام معلوم نہیں ہو سکا۔",
    "weather_unavailable": "موسمی ڈیٹا حاصل نہیں ہو سکا۔",
    # "یا:" padded to the width of "استعمال:"
    "search_usage_flag": "استعمال: {prog} --location LAT,LNG",
    "search_usage_or": "     یا: linecast location set LAT,LNG",
    "search_usage": "استعمال: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: غلط پروفائل '{profile}' — ان میں سے چنیں: {choices}",
    "maps_geocoder_unreachable": "maps: {flag} کے لیے کسی جیو کوڈر تک رسائی نہیں ہو سکی",
    "radar_unknown_theme": "ریڈار کی نامعلوم تھیم \"{theme}\"۔ تھیمیں: {themes}۔",
    "radar_unknown_layers": "\"{layers}\" میں ریڈار کی نامعلوم پرت۔ پرتیں: temp, wind۔",
    "radar_unknown_layer": "ریڈار کی نامعلوم پرت۔ پرتیں: radar, satellite۔",
    "radar_unknown_source": "ریڈار کا نامعلوم ماخذ۔ ماخذ: librewxr, rainviewer, iem۔",
    "sky_not_a_direction": "یہ کوئی سمت نہیں: {text}",
    "sky_not_found": "آسمان میں {name} نام کی کوئی چیز نہیں",
    "sky_not_found_near": "آسمان میں {name} نام کی کوئی چیز نہیں؛ کیا آپ کا مطلب یہ تھا: {near}؟",
    "tides_no_station_matching": ("\"{query}\" سے ملتا کوئی اسٹیشن نہیں ملا۔ قریب ترین اسٹیشنوں کی "
                                  "فہرست کے لیے `linecast tides --nearby` آزمائیں۔"),
    "tides_location_unknown": "مد و جزر کا اسٹیشن تلاش کرنے کے لیے مقام معلوم نہیں ہو سکا۔",
    "tides_no_station": ("100 بحری میل کے اندر مد و جزر کا کوئی اسٹیشن نہیں، اور عالمی ماڈل بھی "
                         "یہاں کا احاطہ نہیں کرتا (خشکی پر؟)۔"),
    "tides_no_station_try": ("قریب ترین اسٹیشنوں کی فہرست کے لیے `linecast tides --nearby` آزمائیں، "
                             "یا `linecast tides --station <id or name>`۔"),
    "tides_tidecheck_hint": ("مزید اسٹیشنوں کے لیے LINECAST_TIDECHECK_KEY مقرر کریں (tidecheck.com "
                             "پر مفت)۔"),
    "tides_view_unavailable": ("{station} کے لیے {flag} دستیاب نہیں: اس ماخذ کے پاس پورے سال کی "
                               "پیش گوئی نہیں؛ --month آزمائیں"),
    "tides_nearest": "مد و جزر کے قریب ترین اسٹیشن:",
    "tides_more_stations": "… اور {n} مزید اسٹیشن",
    "tides_station_hint": "کوئی ایک دیکھنے کے لیے `linecast tides --station <id or name>` استعمال کریں۔",
    "unit_km": "کلومیٹر",
    "unit_mi": "میل",
    # درخواست is feminine; one takes the singular
    "tidecheck_used": "TideCheck: آج مفت درجے کی {limit} میں سے {used} درخواستیں استعمال ہوئیں (UTC)",
    "tidecheck_used_one": "TideCheck: آج مفت درجے کی {limit} میں سے {used} درخواست استعمال ہوئی (UTC)",
    "tidecheck_spent": ("TideCheck: آج مفت درجے کی تمام {limit} درخواستیں استعمال ہو چکیں (UTC)؛ "
                        "دوبارہ شروع ہونے تک صرف محفوظ شدہ نتائج"),
    "tidecheck_sent": "TideCheck: آج {used} درخواستیں بھیجی گئیں (UTC)",
    "tidecheck_sent_one": "TideCheck: آج {used} درخواست بھیجی گئی (UTC)",

    # doctor --help
    "doctor_description": ("دکھائیں کہ linecast اپنی فائلیں کہاں رکھتا ہے، ٹرمینل کے بارے میں کیا "
                           "دیکھتا ہے، اور کون سے فراہم کنندگان جواب دیتے ہیں"),
    "doctor_offline_help": "فراہم کنندگان کی جانچ چھوڑ دیں",
    "doctor_json_help": "یہی رپورٹ ایک JSON آبجیکٹ کی صورت میں، خرابی کی رپورٹ کے لیے",

    # The settings commands
    "setting_fixed": "مقررہ",
    "setting_overridden": "محفوظ شدہ ترتیب ({saved}) کی جگہ {source} لاگو ہے۔",
    "setting_run_to_fix": "اسے مقرر کرنے کے لیے {commands} چلائیں۔",
    "setting_run_to_fix_one": "کوئی ایک مقرر کرنے کے لیے {commands} چلائیں۔",
    "setting_run_auto_default": "طے شدہ پر واپس جانے کے لیے '{command}' چلائیں۔",
    "setting_run_auto_again": "دوبارہ زبان کے مطابق کرنے کے لیے '{command}' چلائیں۔",
    "setting_run_auto_instead": "اس کے بجائے زبان کے مطابق کرنے کے لیے '{command}' چلائیں۔",
    "setting_help_show": "{name} کی موجودہ ترتیب دکھائیں (طے شدہ)",
    "setting_help_auto_language": "محفوظ شدہ ترتیب صاف کریں اور زبان کے مطابق چلیں",
    "config_unsaved": "ترتیبات {path} میں محفوظ نہیں ہو سکیں: {reason}",
    "config_unreadable": "اسے پڑھا نہیں جا سکا ({error})؛ اسے درست کریں یا ہٹائیں، پھر دوبارہ کوشش کریں",
    "config_not_object": "اس میں JSON آبجیکٹ نہیں؛ اسے درست کریں یا ہٹائیں، پھر دوبارہ کوشش کریں",

    # linecast location
    "location_description": "ایک مقررہ مقام دکھائیں یا طے کریں جو IP سے معلوم کیے گئے مقام کی جگہ لے",
    "location_help_set": "ایک مقررہ مقام محفوظ کریں",
    "location_help_place": "جگہ کا نام یا 'lat,lng'",
    "location_help_auto": "مقررہ مقام صاف کریں اور IP سے مقام معلوم کریں",
    "location_help_search": "تلاش کے الفاظ سے ملتی جگہوں کی فہرست",
    "location_help_query": "جگہ کے نام کا کچھ حصہ",
    "location_auto_tag": "auto (IP سے معلوم مقام)",
    "location_run_auto": "IP سے معلوم مقام پر واپس جانے کے لیے 'linecast location auto' چلائیں۔",
    "location_set": "مقام طے ہو گیا: {label} ({latlng})",
    "location_auto": "مقام auto پر طے ہو گیا (IP سے معلوم مقام)",

    # linecast language
    "language_description": "وہ زبان دکھائیں یا طے کریں جس میں linecast بات کرتا ہے",
    "language_help_action": ("موجودہ زبان دکھائیں (طے شدہ)، کسی زبان کا کوڈ محفوظ کریں، یا ٹرمینل کی "
                             "زبان کے مطابق چلنے کے لیے auto"),
    "language_epilog": ("زبانیں: {codes}؛ علاقائی شکلیں: {variants}۔ لوکیل کا نام بھی چلتا ہے "
                        "(zh-TW یعنی zh-Hant، pt_BR یعنی pt)، اور کوئی اور دو حرفی کوڈ ان فراہم "
                        "کنندگان کے لیے رکھا جاتا ہے جو اس زبان میں شائع کرتے ہیں (مثلاً بھارت کے "
                        "انتباہات)، جبکہ باقی سب انگریزی میں رہتا ہے۔"),
    "language_invalid": "'{value}' زبان کا کوڈ نہیں؛ ان میں سے چنیں: {codes}",
    "language_unspoken": "linecast یہ زبان نہیں بولتا، اس لیے انگریزی، سوائے وہاں جہاں کوئی فراہم کنندہ اس میں شائع کرے",
    "language_default": "طے شدہ",
    "language_pick": "ان میں سے کوئی ایک چننے کے لیے 'linecast language <code>' چلائیں:",
    "language_variants": "یا کوئی علاقائی شکل:",
    "language_run_auto": "ٹرمینل کی زبان کے مطابق چلنے کے لیے 'linecast language auto' چلائیں۔",
    "language_set": "زبان طے ہو گئی: {code} ({name})",
    "language_auto_locale": "زبان auto پر طے ہو گئی ({code} {name}، {source} سے)",
    "language_auto_english": "زبان auto پر طے ہو گئی (انگریزی)",

    # linecast units
    "units_description": "پسندیدہ پیمائشی اکائیاں دکھائیں یا طے کریں",
    "units_help_metric": "ہر جگہ سیلسیئس، km/h (کچھ زبانوں میں m/s)، ملی میٹر اور میٹر",
    "units_help_imperial": "ہر جگہ فارن ہائیٹ، mph، انچ اور فٹ",
    "units_help_auto": "محفوظ شدہ اکائیاں صاف کریں اور اپنے ملک کی اکائیاں استعمال کریں",
    "units_auto_unknown": "auto: ملک نامعلوم، اس لیے metric",
    "units_set_metric": "اکائیاں metric پر طے ہو گئیں (سیلسیئس، km/h یا m/s، ملی میٹر، میٹر)",
    "units_set_imperial": "اکائیاں imperial پر طے ہو گئیں (فارن ہائیٹ، mph، انچ، فٹ)",
    "units_auto": "اکائیاں auto پر طے ہو گئیں (metric؛ امریکا میں imperial)",

    # linecast wind
    "wind_description": "weather اور radar میں ہوا کی رفتار کی اکائی دکھائیں یا طے کریں",
    "wind_help_kmh": "کلومیٹر فی گھنٹہ، باقی اکائیاں جو بھی ہوں",
    "wind_help_ms": "میٹر فی سیکنڈ، باقی اکائیاں جو بھی ہوں",
    "wind_help_mph": "میل فی گھنٹہ، باقی اکائیاں جو بھی ہوں",
    "wind_help_kn": "ناٹ، باقی اکائیاں جو بھی ہوں",
    "wind_help_auto": "ہوا کی محفوظ شدہ اکائی صاف کریں اور اکائیوں اور زبان کے مطابق چلیں",
    "wind_auto_tag": "auto: {units} اکائیاں، {code}",
    "wind_set": "ہوا کی رفتار {unit} پر طے ہو گئی",
    "wind_auto": "ہوا کی رفتار auto پر طے ہو گئی (اکائیوں اور زبان کے مطابق)",

    # linecast clock
    "clock_description": "پسندیدہ گھڑی دکھائیں یا طے کریں (12 گھنٹے یا 24 گھنٹے)",
    "clock_help_12": "ہر جگہ 12 گھنٹے کی گھڑی",
    "clock_help_24": "ہر جگہ 24 گھنٹے کی گھڑی",
    "clock_help_auto": "محفوظ شدہ گھڑی صاف کریں اور اپنے ملک کی گھڑی استعمال کریں",
    "clock_value": "{n} گھنٹے",
    "clock_auto_unknown": "auto: ملک نامعلوم، اس لیے 24 گھنٹے",
    "clock_set": "گھڑی {n} گھنٹے پر طے ہو گئی",
    "clock_auto": "گھڑی auto پر طے ہو گئی (ملک کے مطابق)",

    # linecast week
    "week_description": "چاند کے مہینے والے منظر میں ہفتے کا پہلا دن دکھائیں یا طے کریں",
    "week_help_monday": "ہر جگہ ہفتے کا پہلا دن پیر رکھیں",
    "week_help_sunday": "ہر جگہ ہفتے کا پہلا دن اتوار رکھیں",
    "week_help_saturday": "ہر جگہ ہفتے کا پہلا دن ہفتہ رکھیں",
    "week_help_auto": "محفوظ شدہ ہفتہ صاف کریں اور اپنے ملک کا ہفتہ استعمال کریں",
    "week_auto_unknown": "auto: ملک نامعلوم، اس لیے monday",
    "week_set": "ہفتے کا آغاز {week} پر طے ہو گیا",
    "week_auto": "ہفتہ auto پر طے ہو گیا (ملک کے مطابق)",

    "dewpoint_description": "گھنٹہ وار گراف پر نقطہ شبنم کی لکیر دکھائیں یا طے کریں",
    "dewpoint_help_off": "گھنٹہ وار گراف پر نقطہ شبنم کی لکیر نہیں",
    "dewpoint_help_on": "گھنٹہ وار درجہ حرارت کے خم کے پیچھے نقطہ شبنم کی مدھم لکیر",
    "dewpoint_help_auto": "محفوظ شدہ ترتیب صاف کریں (طے شدہ: off)",
    "dewpoint_set": "نقطہ شبنم کی لکیر {value} پر طے ہو گئی",
    "dewpoint_auto": "نقطہ شبنم کی لکیر auto پر طے ہو گئی (طے شدہ: off)",

    # linecast dates
    "dates_description": "وہ کیلنڈر دکھائیں یا طے کریں جس میں تاریخیں لکھی جاتی ہیں",
    "dates_help_gregorian": "ہر زبان میں عیسوی تاریخیں",
    "dates_help_solar_hijri": "ہر زبان میں ہجری شمسی تاریخیں، ایران کا سرکاری کیلنڈر",
    "dates_auto_tag": "auto: --lang fa کے ساتھ solar-hijri، ورنہ gregorian",
    "dates_set": "تاریخیں ہر زبان میں {choice} کیلنڈر پر طے ہو گئیں",
    "dates_auto": "تاریخیں auto پر طے ہو گئیں (--lang fa کے ساتھ solar-hijri، ورنہ gregorian)",

    # linecast digits
    "digits_description": "وہ ہندسے دکھائیں یا طے کریں جن میں اعداد لکھے جاتے ہیں",
    "digits_help_latin": "ہر زبان میں 0-9",
    "digits_help_native": "زبان کے اپنے ہندسے (فارسی میں ۰-۹)؛ جن زبانوں کے اپنے نہیں ان پر کوئی اثر نہیں",
    "digits_auto_tag": "auto: زبان کے اپنے ہندسے جہاں ہوں، ورنہ 0-9",
    "digits_set_latin": "ہندسے ہر زبان میں 0-9 پر طے ہو گئے",
    "digits_set_native": "ہندسے ہر زبان کے اپنے ہندسوں پر طے ہو گئے، جہاں ہوں",
    "digits_auto": "ہندسے auto پر طے ہو گئے (زبان کے اپنے ہندسے جہاں ہوں، ورنہ 0-9)",

    # linecast icons
    "icons_description": "پسندیدہ آئیکن سیٹ دکھائیں یا طے کریں",
    "icons_help_nerd": "ہر جگہ Nerd Font کے آئیکن (آپ کا فونٹ Nerd Font ہونا چاہیے)",
    "icons_help_emoji": "ہر جگہ معیاری ایموجی",
    "icons_help_plain": "ہر جگہ سادہ یونیکوڈ",
    "icons_help_auto": "محفوظ شدہ آئیکن صاف کریں اور ٹرمینل سے پہچانیں",
    "icons_detected": "ٹرمینل سے پہچانا گیا؛ پائپ میں جانے والا آؤٹ پٹ ہمیشہ plain ہوتا ہے۔",
    "icons_set_nerd": "آئیکن nerd پر طے ہو گئے (Nerd Font کے آئیکن)",
    "icons_set_emoji": "آئیکن emoji پر طے ہو گئے (معیاری ایموجی)",
    "icons_set_plain": "آئیکن plain پر طے ہو گئے (سادہ یونیکوڈ)",
    "icons_auto": "آئیکن auto پر طے ہو گئے (ٹرمینل سے پہچانے گئے)",

    # linecast calendar.  The places as Urdu writes them (ہوائی، پاگو
    # پاگو، گوام); Umm al-Qura is ام القریٰ, as HIJRI_SIGHTING_NOTE has it.
    "calendar_description": "وہ روایتی کیلنڈر دکھائیں یا طے کریں جو چاند کے ساتھ دکھایا جاتا ہے",
    "calendar_help_chinese": "农历 — UTC+8 پر نئے چاند سے شروع ہونے والے مہینے",
    "calendar_help_japanese": "旧暦 — وہی اصول UTC+9 پر",
    "calendar_help_korean": "음력 — وہی اصول UTC+9 پر",
    "calendar_help_vietnamese": "âm lịch — وہی اصول UTC+7 پر",
    "calendar_help_thai": "จันทรคติไทย — Suriyayart کا حساب، วันพระ اور تہواروں کے ساتھ",
    "calendar_help_hawaiian": "Kaulana Mahina — ہوائی پر پہلے نظر آنے والے ہلال سے گنی گئی راتیں",
    "calendar_help_samoan": "امریکی ساموا — پاگو پاگو پر پہلے نظر آنے والے ہلال سے گنی گئی راتیں",
    "calendar_help_chamorro": "گوام — ہاگاتنا پر پہلے نظر آنے والے ہلال سے گنی گئی راتیں",
    "calendar_help_refaluwasch": "شمالی ماریانا — وہی راتیں، CHamoru اور Refaluwasch نام ساتھ ساتھ",
    "calendar_help_islamic": ("ام القریٰ — سعودی عرب کے سرکاری اصول کے مطابق ہجری تاریخ، رمضان، "
                              "عیدوں اور دیگر مواقع کے ساتھ"),
    "calendar_help_hebrew": "عبرانی — مقررہ کیلنڈر کے مطابق تاریخ، روش ہشاناہ، عید فسح اور دیگر تہواروں کے ساتھ",
    "calendar_help_icelandic": ("Misseristal — قدیم آئس لینڈی کیلنڈر کے گرمیوں اور سردیوں کے ہفتے، "
                                "Harpa سے Einmánuður تک اس کے مہینے، اور اس کے نامزد دن اور چاند"),
    "calendar_help_almanac": "Old Farmer's Almanac — چاند کے مطابق باغبانی اور سولونر اوقات",
    "calendar_help_none": "کیلنڈر کی کوئی سطر نہیں، زبان جو بھی ہو",
    "calendar_help_auto": "محفوظ شدہ کیلنڈر صاف کریں اور زبان کے مطابق چلیں",
    "calendar_natural": ("--lang zh کے ساتھ chinese، ja کے ساتھ japanese، ko کے ساتھ korean، vi کے "
                         "ساتھ vietnamese، th کے ساتھ thai، fa, ar یا ur کے ساتھ islamic، he کے "
                         "ساتھ hebrew، is کے ساتھ icelandic؛ ورنہ none"),
    "calendar_set_none": "کیلنڈر بند ہو گیا؛ چاند کا پینل صرف مرحلے کی سطریں دکھاتا ہے",
    "calendar_set_lunisolar": ("کیلنڈر {choice} پر طے ہو گیا: چاند ہر زبان میں اپنی قمری تاریخ، "
                               "شمسی دور اور اگلا تہوار دکھاتا ہے"),
    "calendar_set_hawaiian": ("کیلنڈر {choice} پر طے ہو گیا: چاند ہر زبان میں ہر رات کا نام دکھاتا "
                              "ہے — pō mahina، اس کا anahulu اور اس کی ہدایت"),
    "calendar_set_samoan": ("کیلنڈر {choice} پر طے ہو گیا: چاند ہر زبان میں امریکی ساموا کے قمری "
                            "کیلنڈر کے مطابق ہر رات کا نام دکھاتا ہے — Masina Fou سے Masina Maunā تک"),
    "calendar_set_chamorro": ("کیلنڈر {choice} پر طے ہو گیا: چاند ہر زبان میں گوام کے قمری کیلنڈر "
                              "کے مطابق ہر رات کا نام دکھاتا ہے — Sinahen Håcha سے Sinahi تک"),
    "calendar_set_refaluwasch": ("کیلنڈر {choice} پر طے ہو گیا: چاند ہر زبان میں شمالی ماریانا کے "
                                 "قمری کیلنڈر کے مطابق ہر رات کا نام دکھاتا ہے، CHamoru نام اور اس "
                                 "کے ساتھ Refaluwasch نام"),
    "calendar_set_islamic": ("کیلنڈر {choice} پر طے ہو گیا: چاند ہر زبان میں ام القریٰ کیلنڈر کے "
                             "مطابق ہجری تاریخ، آنے والا مہینہ اور اگلا موقع دکھاتا ہے"),
    "calendar_set_hebrew": ("کیلنڈر {choice} پر طے ہو گیا: چاند ہر زبان میں عبرانی تاریخ، آنے والا "
                            "مہینہ اور اگلا تہوار دکھاتا ہے"),
    "calendar_set_icelandic": ("کیلنڈر {choice} پر طے ہو گیا: چاند ہر زبان میں قدیم آئس لینڈی "
                               "کیلنڈر کا گرمیوں یا سردیوں کا ہفتہ، مہینہ، اور نامزد دن اور چاند "
                               "دکھاتا ہے"),
    "calendar_set_thai": ("کیلنڈر {choice} پر طے ہو گیا: چاند ہر زبان میں اپنی قمری تاریخ، آنے والا "
                          "วันพระ اور اگلا تہوار دکھاتا ہے"),
    "calendar_set_almanac": ("کیلنڈر {choice} پر طے ہو گیا: چاند ہر زبان میں Old Farmer's Almanac کا "
                             "باغبانی کا اصول اور دن کے سولونر اوقات دکھاتا ہے"),
    "calendar_auto": ("کیلنڈر auto پر طے ہو گیا (--lang zh کے ساتھ chinese، ja کے ساتھ japanese، ko "
                      "کے ساتھ korean، vi کے ساتھ vietnamese، th کے ساتھ thai، fa, ar یا ur کے "
                      "ساتھ islamic، he کے ساتھ hebrew، is کے ساتھ icelandic؛ ورنہ none)"),

    # linecast hours.  The prayers as PRAYERS names them; the zmanim
    # transliterated, alot and tzeit by their sense, dawn and nightfall;
    # the Roman horae and vigiliae as hours and night watches, پہر.
    "hours_description": "وہ گھنٹے دکھائیں یا طے کریں جن میں sunshine دن پڑھتا ہے",
    "hours_help_halachic": "Gr\"a کے مطابق زمانیم: طلوع سے غروب آفتاب تک بارہ حصے، دن کے نشانات کے ساتھ",
    "hours_help_halachic_mga": ("Magen Avraham کے مطابق زمانیم: صبح صادق سے رات تک، دونوں طرف بہتر "
                                "منٹ"),
    "hours_help_roman": "رومی طریقے سے دن کے بارہ گھنٹے اور رات کے چار پہر",
    "hours_help_japanese": "不定時法 — ادو دور کی گھنٹیوں کے مطابق دن کے چھ اور رات کے چھ کوکو",
    "hours_help_islamic": "نماز کے اوقات، فجر سے عشاء تک، ملک کے طریقے کے مطابق، اور رمضان میں روزہ",
    "hours_help_islamic_hanafi": "وہی، حنفی عصر کے ساتھ",
    "hours_help_islamic_shafii": "وہی، شافعی عصر کے ساتھ",
    "hours_help_method": "طریقہ: {name}",
    "hours_help_swahili": "سواحلی وقت: saa 1 asubuhi یعنی صبح سات بجے، saa 1 usiku یعنی شام سات بجے",
    "hours_help_none": "کوئی گھنٹے نہیں، زبان جو بھی ہو",
    "hours_help_auto": "محفوظ شدہ گھنٹے صاف کریں اور زبان کے مطابق چلیں",
    "hours_natural": "--lang sw کے ساتھ swahili، ورنہ none",
    "hours_run_to_choose": "دن کو ان میں سے کسی ایک میں پڑھنے کے لیے {commands} چلائیں۔",
    "hours_run_auto": "یہ ترتیب صاف کرنے کے لیے '{command}' چلائیں۔",
    "hours_set_none": "گھنٹے بند ہو گئے؛ sunshine عام گھڑی رکھتا ہے",
    "hours_set_halachic": ("گھنٹے {choice} پر طے ہو گئے: sunshine دن کو Gr\"a کے مطابق زمانیم میں "
                           "پڑھتا ہے: طلوع سے غروب آفتاب تک بارہ گھنٹے، اور صبح صادق سے رات تک دن "
                           "کے نشانات"),
    "hours_set_halachic_mga": ("گھنٹے {choice} پر طے ہو گئے: sunshine دن کو Magen Avraham کے مطابق "
                               "زمانیم میں پڑھتا ہے: صبح صادق سے رات تک بارہ گھنٹے، سورج کے دونوں "
                               "طرف بہتر منٹ"),
    "hours_set_roman": ("گھنٹے {choice} پر طے ہو گئے: sunshine دن کو رومی طریقے سے دن کے بارہ گھنٹوں "
                        "اور رات کے چار پہروں میں پڑھتا ہے"),
    "hours_set_japanese": ("گھنٹے {choice} پر طے ہو گئے: sunshine دن کو دن اور رات کے چھ چھ کوکو میں "
                           "پڑھتا ہے، 明六つ سے 暮六つ تک، جیسے ادو دور کی گھنٹیاں بجتی تھیں"),
    "hours_set_islamic": ("گھنٹے {choice} پر طے ہو گئے: sunshine دن کو نماز کے اوقات میں پڑھتا ہے، "
                          "فجر سے عشاء تک، ملک کے طریقے کے مطابق، اور رمضان میں روزہ"),
    "hours_set_swahili": ("گھنٹے {choice} پر طے ہو گئے: sunshine دن کو سواحلی وقت میں پڑھتا ہے: صبح "
                          "چھ بجے سے بارہ گھنٹے اور شام چھ بجے سے بارہ، saa 1 asubuhi یعنی سات بجے"),
    "hours_set_islamic_hanafi": ("گھنٹے {choice} پر طے ہو گئے: sunshine دن کو نماز کے اوقات میں "
                                 "حنفی مسلک کے بعد والے عصر کے ساتھ پڑھتا ہے"),
    "hours_set_islamic_shafii": ("گھنٹے {choice} پر طے ہو گئے: sunshine دن کو نماز کے اوقات میں "
                                 "شافعی عصر کے ساتھ پڑھتا ہے، ملک جو بھی ہو"),
    "hours_set_method": ("گھنٹے {choice} پر طے ہو گئے: sunshine دن کو نماز کے اوقات میں اس طریقے کے "
                         "مطابق پڑھتا ہے: {name}، ملک جو بھی ہو"),
    "hours_auto": "گھنٹے auto پر طے ہو گئے (--lang sw کے ساتھ swahili، ورنہ none)",

    # linecast culture.  The culture's title before روایت, where any of
    # SKY_CULTURES reads as it stands.
    "culture_description": ("وہ آسمانی روایت دکھائیں یا طے کریں جو sky کمانڈ بناتی ہے: کس کے "
                            "مجمع النجوم اور ستاروں کے نام"),
    "culture_help_none": "IAU کا آسمان، زبان جو بھی ہو",
    "culture_help_auto": "محفوظ شدہ روایت صاف کریں اور زبان کے مطابق چلیں",
    "culture_natural": "--lang zh کے ساتھ chinese؛ ورنہ IAU کا آسمان",
    "culture_run_to_fix": ("کوئی ایک مقرر کرنے کے لیے 'linecast culture NAME' چلائیں؛ 'linecast "
                           "culture --help' ان کی فہرست دیتا ہے۔"),
    "culture_set_none": "روایت بند ہو گئی؛ آسمان IAU کے مجمع النجوم اور نام رکھتا ہے",
    "culture_set": ("روایت {choice} پر طے ہو گئی: آسمان ہر زبان میں {title} روایت کے مجمع النجوم "
                    "اور ستاروں کے نام بناتا ہے"),
    "culture_auto": "روایت auto پر طے ہو گئی (--lang zh کے ساتھ chinese؛ ورنہ IAU کا آسمان)",
}


# linecast doctor.  Labels kept short; the values stay as they are.
DOCTOR = {
    "paths": "راستے",
    "terminal": "ٹرمینل",
    "preferences": "ترجیحات",
    "environment": "ماحول",
    "providers": "فراہم کنندگان",
    "version": "ورژن",
    "platform": "پلیٹ فارم",
    "install": "انسٹال",
    "settings": "ترتیبات",
    "cache": "کیش",
    "map_tiles": "نقشے کی ٹائلیں",
    "color": "رنگ",
    "size": "سائز",
    "icons": "آئیکن",
    "glyph_check": "آئیکن کی جانچ",
    "glyph_width": "آئیکن کی چوڑائی",
    "theme": "تھیم",
    "right_to_left": "دائیں سے بائیں",
    "script_check": "رسم الخط کی جانچ",
    "units": "اکائیاں",
    "wind": "ہوا",
    "clock": "گھڑی",
    "dewpoint": "نقطہ شبنم",
    "week": "ہفتہ",
    "dates": "تاریخیں",
    "digits": "ہندسے",
    "location": "مقام",
    "language": "زبان",
    "calendar": "کیلنڈر",
    "culture": "آسمانی روایت",
    "hours": "گھنٹے",
    "install_temporary": "عارضی (get.sh)؛ رکھنے کے لیے `pip install linecast`",
    "settings_exists": "موجود ہے؛ {keys}",
    "settings_ignored": "{name} (نظر انداز)",
    "settings_no_keys": "کوئی کلید نہیں",
    "not_created": "ابھی نہیں بنی",
    # فائل is feminine, and one takes the singular
    "cache_exists": "موجود ہے؛ {count} فائلیں، {size}",
    "cache_exists_one": "موجود ہے؛ {count} فائل، {size}",
    "more_than": "{count} سے زیادہ",
    "cache_writable": "لکھنے کے قابل",
    "cache_not_writable": "لکھنے کے قابل نہیں ({reason})",
    "map_tiles_size": "اس میں سے {size} (حد {cap}، maps شروع ہونے پر صفائی ہوتی ہے)",
    "cache_legacy": "پرانی جگہ؛ اسے ہٹانے پر ~/Library/Caches/linecast اس کی جگہ لے لیتی ہے",
    "size_unknown": "نامعلوم (ٹرمینل نہیں)",
    "unset": "مقرر نہیں",
    "set": "مقرر",
    "not_tty": "stdout کوئی tty نہیں",
    "theme_classic": "مقررہ رنگ (--classic-colors)",
    "theme_probed": "ٹرمینل کے رنگ (ٹرمینل سے پوچھے گئے)",
    "theme_not_tty": "مقررہ رنگ (پوچھے نہیں گئے: stdout کوئی tty نہیں)",
    "theme_no_answer": "مقررہ رنگ (ٹرمینل نے جواب نہیں دیا)",
    "theme_tmux": "{name} کے اندر؛ ٹرمینل کے رنگ آگے پہنچانے کے لیے tmux 3.6 یا نیا درکار ہے",
    "icons_nerd": "nerd font (اس ٹرمینل میں آئیکن شامل ہیں)",
    "icons_emoji": "emoji (انٹرایکٹو ٹرمینل؛ اگر آپ کا فونٹ Nerd Font ہے تو 'linecast icons nerd' چلائیں)",
    "icons_plain_not_tty": "plain (stdout کوئی tty نہیں)",
    "icons_plain_console": "plain (معلوم نہیں کہ یہ کنسول ایموجی دکھاتا ہے؛ 'linecast icons' ایک سیٹ چنتا ہے)",
    "glyphs_measured": "اس ٹرمینل کے اپنے جواب",
    "glyphs_assumed": "فرض کردہ؛ ٹرمینل نے جواب نہیں دیا",
    "bidi_off": "ترتیب نہیں دی گئی (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("ٹرمینل (LINECAST_BIDI=terminal) ہر ٹکڑے کو ترتیب دیتا اور حروف جوڑتا "
                          "ہے، جبکہ صفحے کی ترتیب linecast کی ہے"),
    "bidi_terminal_known": "{terminal} ہر ٹکڑے کو ترتیب دیتا اور حروف جوڑتا ہے، جبکہ صفحے کی ترتیب linecast کی ہے",
    "bidi_misplaces": ("{terminal} دائیں سے بائیں متن کے بعد آنے والی چیز کو بہت دائیں دکھاتا ہے، جو "
                       "linecast درست نہیں کر سکتا: اردو، فارسی، عربی یا عبرانی کے لیے کوئی اور ٹرمینل "
                       "استعمال کریں"),
    "bidi_reads_backwards": ("اگر اردو، فارسی، عربی یا عبرانی الٹی پڑھی جائے تو ٹرمینل کی اپنی "
                             "دو طرفہ ترتیب بند ہے: LINECAST_BIDI=linecast مقرر کریں"),
    "bidi_linecast": "linecast حروف کو ترتیب دیتا اور جوڑتا ہے، اور ٹرمینل سے کہتا ہے کہ انہیں جیسے بھیجا گیا ویسے ہی دکھائے",
    "bidi_tmux": "tmux کے اندر یہ درخواست بیرونی ٹرمینل تک صرف 'set -g allow-passthrough on' کے ساتھ پہنچتی ہے",
    "tides_units": "مد و جزر {units} ({source})",
    # The Urdu semicolon
    "joiner": "؛ ",
    "location_auto": "auto (IP سے معلوم مقام)",
    "nothing_set": "کچھ مقرر نہیں",
    "providers_skipped": "چھوڑ دیا گیا (--offline)",
}
