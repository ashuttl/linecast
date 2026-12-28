"""Persian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "فارسی"


SETTINGS = {
    "digits": "۰۱۲۳۴۵۶۷۸۹",
    "rtl": True,
    "duration": {"d": "{v} روز", "h": "{v} ساعت", "m": "{v} دقیقه", "s": "{v} ثانیه", "join": " و ", "pad": False},
    "script": "ARABIC",
    "capitals": False,
    # The short day names (۲ش for دوشنبه) are a calendar grid's, not a
    # list's, and the full names are at most eight cells.
    "list_full_day_names": True,
    "numeric_month_axis": True,
    # Iran's calendars print the lunar Hijri date beside the solar one,
    # whose dates are the civil ones, and its religious holidays fall by it.
    "calendar": "islamic",
    "civil_calendar": "solar_hijri",
}


# CLDR's short forms, as Iranian calendars head their columns: the
# days counted from Saturday, "۲ش" the second after it.  A sentence
# names the day in full, by ON_DAY.
DAY_NAMES = ["۲ش", "۳ش", "۴ش", "۵ش", "ج", "ش", "۱ش"]


FULL_DAY_NAMES = ["دوشنبه", "سه\u200cشنبه", "چهارشنبه", "پنجشنبه", "جمعه", "شنبه", "یکشنبه"]


# Persian does not abbreviate the months: ۲۱ مارس.
MONTHS = ["ژانویه", "فوریه", "مارس", "آوریل", "مه", "ژوئن",
          "ژوئیه", "اوت", "سپتامبر", "اکتبر", "نوامبر", "دسامبر"]


SOLAR_HIJRI_MONTHS = {
    "farvardin": "فروردین",
    "ordibehesht": "اردیبهشت",
    "khordad": "خرداد",
    "tir": "تیر",
    "mordad": "مرداد",
    "shahrivar": "شهریور",
    "mehr": "مهر",
    "aban": "آبان",
    "azar": "آذر",
    "dey": "دی",
    "bahman": "بهمن",
    "esfand": "اسفند",
}


# After fa.wikipedia's گام\u200cهای ماه: ماه نو, تربیع اول, تربیع دوم, and
# افزاینده and کاهنده for waxing and waning; کوژ for gibbous, and
# ماه کامل, the everyday name for بدر.
MOON_PHASES = ["ماه نو", "هلال افزاینده", "تربیع اول", "کوژ افزاینده",
               "ماه کامل", "کوژ کاهنده", "تربیع دوم", "هلال کاهنده"]


# Persian interfaces name an action by its noun or infinitive
# (جستجو، خروج), not by an imperative.
HELP = {
    "settings": "تنظیمات",
    "save_settings": "ذخیرهٔ تغییرات",
    "unsaved": "ذخیره نشده",
    "saved": "ذخیره شده",
    "settings_saved": "به‌عنوان پیش‌فرض ذخیره شد.",
    "hint_colors": "رنگ‌ها",
    "hint_mode": "حالت",
    "hint_view": "تغییر نما",
    "weather_views": "نمای پیش‌بینی / ماه / سال",
    "month_colors": "دما / اختلاف با میانگین",
    "history_refresh": "تازه‌سازی تاریخچهٔ ساعتی",
    "hint_help": "راهنما",
    "key_wheel": "چرخ ماوس",
    "key_space": "فاصله",
    "key_hover": "بردن نشانگر",
    "key_click": "کلیک",
    "key_drag": "کشیدن",
    "key_enter": "enter",
    "forecast": "مرور پیش\u200cبینی",
    "now": "بازگشت به اکنون",
    "alert": "خواندن هشدار",
    "radar_hover": "خواندن هشدارها، دما و باد",
    "browser": "باز کردن هشدار در مرورگر",
    "refresh": "به\u200cروزرسانی پیش\u200cبینی",
    "time30": "جابه\u200cجایی زمان به اندازهٔ ۳۰ دقیقه",
    "time15": "جابه\u200cجایی زمان به اندازهٔ ۱۵ دقیقه",
    "year": "نمای روز / سال",
    "bar_colors": "رنگ میله\u200cها",
    "sun_times": "ساعت طلوع و غروب آفتاب",
    "turn_moon": "چرخاندن ماه",
    "hide_text": "پنهان / نمایش متن",
    "calendar": "نمای قرص / تقویم",
    "months": "جابه\u200cجایی یک ماه",
    "years": "جابه\u200cجایی یک سال",
    "days": "جابه\u200cجایی یک روز",
    "ends": "آغاز / پایان",
    "tide_views": "نمای روز / ماه / سال / ترکیب",
    "tide_views_no_year": "نمای روز / ماه",
    "tide_times": "سطح آب در آن ساعت",
    "moon_times": "گام ماه و ساعت طلوع / غروب",
    "day": "باز کردن روز در نمای قرص",
    "look": "نگاه به اطراف",
    "target": "رفتن به جرم؛ بار دوم، به زمان طلوع آن",
    "figures": "شکل / نام صورت\u200cهای فلکی",
    "cultures": "آسمان در فرهنگ\u200cها",
    "calendars": "تقویم‌های سنتی",
    "play_time": "گذر زمان: ساعت / روز / هفته در هر ثانیه",
    "compass": "رو به هشت جهت، از شمال تا شمال\u200cغرب",
    "zenith": "نگاه به سمت\u200cالرأس",
    "moon": "رو به ماه، وقتی بالای افق است",
    "frames": "فریم به فریم و توقف",
    "play": "پخش / توقف (توقف: بازگشت به اکنون)",
    "temperature": "لایهٔ دما",
    "wind": "لایهٔ باد",
    "alerts": "لایهٔ هشدارها",
    "theme": "انتخاب پوسته",
    "satellite": "رادار / ماهواره",
    "help_title": "کلیدها",
    "help_close": "esc بستن",
    "help_pan": "جابه\u200cجایی",
    "help_hover": "شناسایی",
    "help_zoom": "بزرگ\u200cنمایی",
    "help_search": "جستجو",
    "help_keys": "همین فهرست",
    "help_quit": "خروج",
}


# Standard written Persian, as IRIMO's bulletins and the news sites
# write a forecast: the subject first, the verb last, and the future
# in the present tense (آغاز می\u200cشود).  Numbers in the tables are
# Persian digits; the placeholders are localised on output.
WEATHER = {
    "month_temperature": "دمای ساعتی",
    "month_departure": "اختلاف با میانگین ساعتی {span}",
    "month_from_average": "{value} نسبت به میانگین",
    "month_at_average": "میانگین",
    "month_estimate": "برآورد اخیر مدل",
    "month_repeat": "ساعت تکراری: میانگین دو مقدار",
    "month_small": "این نما به حداقل {cols} ستون و {rows} ردیف نیاز دارد.",
    "month_loading": "در حال بارگیری تاریخچهٔ ساعتی…",
    "month_unavailable": "تاریخچهٔ ساعتی در دسترس نیست.",
    "month_partial": "بخشی از تاریخچهٔ ساعتی در دسترس نیست.",
    "month_average": "میانگین: همان ساعت، تاریخ‌ها در فاصلهٔ هفت روز، طی ده سال.",
    "month_rows": "در پایانه‌های کوتاه هر ردیف دو روز دارد؛ با بردن نشانگر هر دو را بخوانید.",
    "month_missing": "ساعت‌های گمشده خالی می‌مانند؛ ساعت‌های تکراری میانگین‌گیری می‌شوند.",
    "month_extremes": "ستون چپ: کمترین و بیشترین مقدار ساعتی هر ردیف.",
    "today": "امروز",
    "today_short": "امروز",
    "forecast_stale": "این پیش\u200cبینی مربوط به {day} است؛ پیش\u200cبینی تازه\u200cتری دریافت نشد.",
    "forecast_stale_at": ("این پیش\u200cبینی مربوط به {day} است؛ دریافت پیش\u200cبینی تازه\u200cتر "
                          "در ساعت {time} ناموفق بود."),
    "forecast_fetching": "در حال دریافت پیش\u200cبینی تازه\u200cتر…",
    "loading": "در حال بارگیری",
    "alerts_unavailable": "بررسی هشدارها ممکن نشد.",
    "alerts_stale": "هشدارها مربوط به {when} است؛ هشدارهای تازه\u200cتر دریافت نشد.",
    "retry_run": "برای تلاش دوباره، برنامه را دوباره اجرا کنید.",
    "retry_key": "برای تلاش دوباره، کلید r را فشار دهید.",
    "credit_forecast": "داده\u200cهای هواشناسی: {source}",
    "credit_alerts": "هشدارها: {source}",
    "credit_current": "وضعیت کنونی: {source}",
    "credit_observed": "دیدبانی ساعت {time} در {place}، به فاصلهٔ {distance}",
    # Units as CLDR's short Persian forms have them: the wind in Latin
    # letters, km/h, as Persian technical text writes it, and the
    # lengths in words, "۱۲ میلی\u200cمتر", which have no Persian
    # abbreviation.  A space sets each off.
    "metric_unit_sep": "\u00a0",
    "unit_mm": "میلی\u200cمتر",
    "unit_km": "کیلومتر",
    "unit_mi": "مایل",
    "unit_cm": "سانتی\u200cمتر",
    "feels": "دمای احساسی",
    "wind": "باد",
    "gusts": "تندباد",
    "humidity": "رطوبت",
    "chance": "احتمال {p}",
    "chance_of": "احتمال {what} {p}",
    "amount_between": "{amount} از {a} تا {b}",
    "amount_all_day": "{amount} در طول روز",
    "cloud": "پوشش ابر {p}",
    "heaviest_around": "بیشترین شدت حدود {time}",
    "dew_pt": "نقطهٔ شبنم",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    "metric_unit_sep_prose": "\u00a0",
    "precip_inch_prose": "{n}\u00a0اینچ",
    # A sentence spells the wind's unit out, as the forecasts do:
    # "۵۰ کیلومتر بر ساعت"
    "unit_kmh_prose": "کیلومتر بر ساعت",
    "unit_ms_prose": "متر بر ثانیه",
    "unit_mph_prose": "مایل بر ساعت",
    "unit_kn_prose": "گره",
    "until": "تا {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "به دلیل رطوبت بالا، هوا گرم\u200cتر احساس می\u200cشود",
    "feels_sun": "به دلیل تابش آفتاب، هوا گرم\u200cتر احساس می\u200cشود",
    "feels_wind": "به دلیل وزش باد، هوا خنک\u200cتر احساس می\u200cشود",
    "feels_dry": "به دلیل خشکی هوا، خنک\u200cتر احساس می\u200cشود",
    "feels_wind_cold": "به دلیل وزش باد، هوا سردتر احساس می\u200cشود",
    "feels_dry_cold": "به دلیل خشکی هوا، سردتر احساس می\u200cشود",
    # The high is a temperature, so it is higher or lower (بالاتر،
    # پایین\u200cتر), not warmer; the verb is in "will_be".
    "degrees": "{n}\u00a0درجه",
    "same_temp": "تقریباً برابر با {ref_day}",
    "bit_warmer": "کمی بالاتر از {ref_day}",
    "bit_cooler": "کمی پایین\u200cتر از {ref_day}",
    "warmer": "بالاتر از {ref_day}",
    "cooler": "پایین\u200cتر از {ref_day}",
    "much_warmer": "بسیار بالاتر از {ref_day}",
    "much_cooler": "بسیار پایین\u200cتر از {ref_day}",
    "warmer_by": "{diff} بالاتر از {ref_day}",
    "cooler_by": "{diff} پایین\u200cتر از {ref_day}",
    "today_subj": "دمای بیشینهٔ امروز",
    "tomorrow_subj": "دمای بیشینهٔ فردا",
    "yesterday": "دیروز",
    "today_ref": "امروز",
    "will_be": "{subject} {comparison} خواهد بود",
    "will_be_then": "دمای بیشینه {comparison} خواهد بود",
    "high_up_to": "{time} دما تا {temp} بالا می\u200cرود",
    "high_only_up_to": "{time} دما فقط تا {temp} بالا می\u200cرود",
    "highs_warmer": "{day} هوا گرم\u200cتر می\u200cشود",
    "highs_cooler": "{day} هوا خنک\u200cتر می\u200cشود",
    "highs_much_warmer": "{day} هوا بسیار گرم\u200cتر می\u200cشود",
    "highs_much_cooler": "{day} هوا بسیار خنک\u200cتر می\u200cشود",
    "highs_then_cooler": "{change}؛ سپس {then} دوباره خنک\u200cتر می\u200cشود",
    "highs_then_warmer": "{change}؛ سپس {then} دوباره گرم\u200cتر می\u200cشود",
    # Precipitation: a turn to another kind is "تبدیل می\u200cشود", and the
    # same rain harder "شدت می\u200cگیرد"
    "ending": "{desc} {time} قطع می\u200cشود",
    "continuing": "{desc} در تمام طول روز ادامه دارد",
    "ending_becoming": "{desc} {peak_time} به {peak} تبدیل می\u200cشود و {time} قطع می\u200cشود",
    "continuing_becoming": "{desc} {peak_time} به {peak} تبدیل می\u200cشود و تا پایان روز ادامه دارد",
    "starting": "{desc} احتمالاً {time} آغاز می\u200cشود",
    "starting_becoming": "{desc} احتمالاً {time} آغاز می\u200cشود، سپس {peak_time} به {peak} تبدیل می\u200cشود",
    # Likely over a span of hours, or in a part of the day, nothing
    # "آغاز می\u200cشود": "از ساعت 17 تا ساعت 20 احتمال باران زیاد است".
    # احتمال is the subject there, so what follows names its own, بارش
    "starting_span": "{time} احتمال {desc} زیاد است",
    "starting_span_becoming": "{time} احتمال {desc} زیاد است، سپس {peak_time} بارش به {peak} تبدیل می\u200cشود",
    "starting_span_heavier": "{time} احتمال {desc} زیاد است، سپس {peak_time} بارش شدت می\u200cگیرد",
    # A chance takes the subjunctive: "احتمال دارد باران … آغاز شود"
    "starting_chance": "احتمال دارد {desc} {time} آغاز شود",
    "starting_chance_becoming": "احتمال دارد {desc} {time} آغاز شود، سپس {peak_time} به {peak} تبدیل شود",
    "starting_sure": "{desc} {time} آغاز می\u200cشود",
    "starting_sure_becoming": "{desc} {time} آغاز می\u200cشود، سپس {peak_time} به {peak} تبدیل می\u200cشود",
    "continuing_night": "{desc} در تمام طول شب ادامه دارد",
    "continuing_night_becoming": "{desc} {peak_time} به {peak} تبدیل می\u200cشود و تا پایان شب ادامه دارد",
    "ending_heavier": "{desc} {peak_time} شدت می\u200cگیرد و {time} قطع می\u200cشود",
    "continuing_heavier": "{desc} {peak_time} شدت می\u200cگیرد و تا پایان روز ادامه دارد",
    "continuing_night_heavier": "{desc} {peak_time} شدت می\u200cگیرد و تا پایان شب ادامه دارد",
    "starting_heavier": "{desc} احتمالاً {time} آغاز می\u200cشود، سپس {peak_time} شدت می\u200cگیرد",
    "starting_chance_heavier": "احتمال دارد {desc} {time} آغاز شود، سپس {peak_time} شدت بگیرد",
    "starting_sure_heavier": "{desc} {time} آغاز می\u200cشود، سپس {peak_time} شدت می\u200cگیرد",
    "starting_sure_span": "{time} {desc} پیش\u200cبینی می\u200cشود",
    "starting_ending": "{sentence} و بارش {time} قطع می\u200cشود",
    "more_later": "{time} دوباره {desc} پیش\u200cبینی می\u200cشود",
    # The snowfall, {amount} below.  "By" a time is "تا": the "_by"
    # forms carry it, so the "same_time" word can stand in the slot
    # without it.  The total still to come has no verb, so it reads
    # whole after a subjunctive chance
    "snow_about": "حدود {amt}",
    "snow_about_inch": "حدود یک اینچ",
    "snow_under_inch": "کمتر از یک اینچ",
    "snow_by": "{time} {amount} برف می\u200cبارد",
    "snow_first": "ابتدا {amount} برف می\u200cبارد",
    "snow_more_ending": "{sentence} و تا آن زمان {amount} دیگر می\u200cبارد",
    "snow_more_by": "{sentence} و {time} {amount} دیگر می\u200cبارد",
    "snow_in_all": "{sentence}، در مجموع {amount}",
    "fog_ending": "مه {time} برطرف می\u200cشود",
    "fog_continuing": "مه در تمام طول روز ادامه دارد",
    "fog_continuing_night": "مه در تمام طول شب ادامه دارد",
    "fog_starting": "{time} مه تشکیل می\u200cشود",
    "fog_starting_ending": "{time} مه تشکیل می\u200cشود و {end} برطرف می\u200cشود",
    "shortly": "به\u200cزودی",
    "in_about_an_hour": "حدود یک ساعت دیگر",
    "in_a_couple_hours": "تا چند ساعت دیگر",
    "around": "حدود {time}",
    "around_noon": "حدود ظهر",
    # Tomorrow's hours and a span of hours in one day, ساعت said once:
    # "فردا حدود ساعت 7", "از ساعت 17 تا 20", "از ساعت 21 تا نیمه\u200cشب"
    "around_tomorrow": "فردا حدود {time}",
    "span_hours": "از {start} تا {to}",
    "span_hours_tomorrow": "فردا از {start} تا {to}",
    "noon": "ظهر",
    "midnight": "نیمه\u200cشب",
    "same_time": "در همان ساعات",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "تا آن زمان",
    "same_part_later": "کمی بعد",
    # The small hours are "پس از نیمه\u200cشب"; the evening is "عصر", and
    # later in it the night, "شب"
    "overnight": "پس از نیمه\u200cشب",
    "early_tomorrow_morning": "فردا صبح زود",
    "tomorrow_morning": "فردا صبح",
    "tomorrow_afternoon": "فردا بعدازظهر",
    "tomorrow_evening": "فردا عصر",
    "on_day": "روز {day}",
    "then_early_morning": "صبح زود",
    "then_morning": "صبح",
    "then_later_morning": "اواخر صبح",
    "then_afternoon": "بعدازظهر",
    "then_later_afternoon": "اواخر بعدازظهر",
    "then_evening": "عصر",
    "then_later_evening": "شب",
    "this_morning": "امروز صبح",
    "this_afternoon": "امروز بعدازظهر",
    "this_evening": "امروز عصر",
    "tonight": "امشب",
    "this_morning_by": "تا امروز صبح",
    "this_afternoon_by": "تا امروز بعدازظهر",
    "this_evening_by": "تا امروز عصر",
    "tonight_by": "تا امشب",
    "tomorrow_morning_by": "تا فردا صبح",
    "tomorrow_afternoon_by": "تا فردا بعدازظهر",
    "tomorrow_evening_by": "تا فردا عصر",
    "sky_clearing": "آسمان {time} صاف می\u200cشود",
    "sky_clouding": "آسمان {time} ابری می\u200cشود",
    "on_full_day": "روز {day}",
    "rain_next_chance": "{time} احتمال {desc} وجود دارد",
    "rain_next_likely": "{time} احتمال {desc} زیاد است",
    "rain_next": "{time} {desc} پیش\u200cبینی می\u200cشود",
    "on_two_days": "روزهای {first} و {second}",
    "from_day_to_day": "از {first} تا {last}",
    "rain_run_heaviest": "{sentence}؛ بیشترین بارش {day} خواهد بود",
    "tomorrow_and_day": "فردا و روز {second}",
    "from_tomorrow_to_day": "از فردا تا {last}",
    "on_tomorrow": "فردا",
    "rain_run_with": "{sentence}؛ {day} {with} نیز پیش\u200cبینی می\u200cشود",
    "rain_run_then": "{sentence}؛ سپس {day} {with} پیش\u200cبینی می\u200cشود",
    "rain_run_heaviest_with": "{sentence}؛ بیشترین بارش {day} خواهد بود، همراه با {with}",
    "gusts_to": "{time} سرعت تندباد به {speed} می\u200cرسد",
    # A clause of its own, so it reads whole after a subjunctive chance
    "with_gusts": "{sentence}؛ سرعت تندباد نیز به {speed} می\u200cرسد",
    "freeze_tonight": "{time} دمای هوا به زیر صفر می\u200cرسد و تا {temp} پایین می\u200cآید",
    "freeze_light": "{time} دمای هوا به زیر صفر می\u200cرسد",
    "feels_ahead_hot": "{time} دمای احساسی تا {temp} بالا می\u200cرود",
    "feels_ahead_hot_humid": "{time} به دلیل رطوبت بالا، دمای احساسی تا {temp} بالا می\u200cرود",
    "feels_ahead_hot_sun": "{time} به دلیل تابش آفتاب، دمای احساسی تا {temp} بالا می\u200cرود",
    "feels_ahead_cold": "{time} دمای احساسی تا {temp} پایین می\u200cآید",
    "feels_ahead_cold_wind": "{time} به دلیل وزش باد، دمای احساسی تا {temp} پایین می\u200cآید",
    "past_precip": "در ۲۴ ساعت گذشته {amt} {ptype} باریده است",
    "snow": "برف",
    "rain": "باران",
    "mixed_precip": "برف و باران",
    "Snow": "برف",
    "Rain": "باران",
    "Mix": "برف و باران",
    "alert_unnamed": "نامشخص",
    # Key legends in the noun form Persian interfaces use
    "q_to_close": "بستن با q",
    "o_to_open": "باز کردن در مرورگر با o",
    "scroll": "پیمایش",
    "space_to_now": "بازگشت به اکنون با فاصله",
    "hist_near_avg": "نزدیک به میانگین",
    "hist_above_avg": "{diff} بالاتر از میانگین",
    "hist_below_avg": "{diff} پایین\u200cتر از میانگین",
    "avg": "میانگین",
    "of_water": "{amt} آب",
}


# The sky as IRIMO grades it: صاف، کمی ابری، نیمه\u200cابری، ابری،
# تمام\u200cابری.  Drizzle is نم\u200cنم باران, and a thunderstorm what
# people call it, رعد و برق.
CONDITIONS = {
    0: "صاف", 1: "کمی ابری", 2: "نیمه\u200cابری", 3: "تمام\u200cابری",
    45: "مه", 48: "مه یخ\u200cزده",
    51: "نم\u200cنم باران", 53: "نم\u200cنم باران", 55: "نم\u200cنم باران شدید",
    56: "نم\u200cنم باران یخ\u200cزده", 57: "نم\u200cنم باران یخ\u200cزده",
    61: "باران خفیف", 63: "باران", 65: "باران شدید",
    66: "باران یخ\u200cزده", 67: "باران یخ\u200cزده",
    71: "برف خفیف", 73: "برف", 75: "برف شدید", 77: "برف دانه\u200cای",
    80: "رگبار خفیف", 81: "رگبار", 82: "رگبار شدید",
    85: "رگبار برف", 86: "رگبار شدید برف",
    95: "رعد و برق", 96: "رعد و برق", 99: "رعد و برق",
    "mostly_cloudy": "ابری",
}


# IRIMO names a thunderstorm by what comes with it, "رگبار و رعد و
# برق".  The templates' verbs (آغاز می\u200cشود، قطع می\u200cشود، ادامه
# دارد) fit every noun here, so no code needs a variant.
PRECIP = {
    51: "نم\u200cنم باران", 53: "نم\u200cنم باران", 55: "نم\u200cنم باران شدید",
    56: "نم\u200cنم باران یخ\u200cزده", 57: "نم\u200cنم باران یخ\u200cزده",
    61: "باران خفیف", 63: "باران", 65: "باران شدید",
    66: "باران یخ\u200cزده", 67: "باران یخ\u200cزده",
    71: "برف خفیف", 73: "برف", 75: "برف شدید", 77: "برف دانه\u200cای",
    80: "رگبار خفیف", 81: "رگبار", 82: "رگبار شدید",
    85: "رگبار برف", 86: "رگبار شدید برف",
    95: "رگبار و رعد و برق", 96: "رگبار و رعد و برق", 99: "رگبار و رعد و برق",
}


# Persian abbreviates the days by number ("۲ش"), which running text
# does not; the sentence names the day in full
ON_DAY = {0: "روز دوشنبه", 1: "روز سه\u200cشنبه", 2: "روز چهارشنبه", 3: "روز پنجشنبه",
          4: "روز جمعه", 5: "روز شنبه", 6: "روز یکشنبه"}


LOCATIONS = {
    "locations": "مکان\u200cها",
    "add": "افزودن مکان",
    "clear": "پاک کردن مکان\u200cهای اخیر",
    "loading": "در حال بارگذاری {name}…",
    "failed": "بارگذاری وضعیت هوای {name} ممکن نشد. لطفاً دوباره امتحان کنید.",
    "save": "ذخیرهٔ {name} به\u200cعنوان پیش\u200cفرض",
    "saved": "{name} به\u200cعنوان مکان پیش\u200cفرض همهٔ نماها ذخیره شد.",
    "save_failed": "ذخیرهٔ مکان پیش\u200cفرض ممکن نشد. لطفاً دوباره امتحان کنید.",
    "place_failed": "بارگیری {name} ممکن نشد. لطفاً دوباره امتحان کنید.",
}


RADAR = {
    "loading": "در حال بارگیری…",
    "hint": "فاصله پخش/توقف · چرخ ماوس/←→ فریم · +/- بزرگ\u200cنمایی · کشیدن / wasd جابه\u200cجایی · 1 دما · 2 باد · c پوسته · v ماهواره · q خروج",
    "theme": "پوسته",
    "now": "اکنون",
    # "۱۲ کیلومتری شمال\u200cشرق تهران": the distance takes the -ی of
    # an adverb of place, so the unit is written into the phrase.
    "near": "{dist} {unit}ی {dir} {name}",
    "unit_km": "کیلومتر",
    "unit_mi": "مایل",
    "compass": "شمال شمال\u200cشرق شرق جنوب\u200cشرق جنوب جنوب\u200cغرب غرب شمال\u200cغرب",
    "forecast": "پیش\u200cبینی",
    "echo_pct": "بازتاب {pct}٪",
    "cloud_pct": "ابر {pct}٪",
    "water": "آب",
    "radar_unavailable": "رادار در دسترس نیست ({err})",
    "no_frames": "هیچ فریم راداری در دسترس نیست",
    # The rain on the map is computed, not observed
    "credit_model": "مدل بارش از {source} (اینجا رادار نیست)",
}


# The road classes are Iran's own: آزادراه, بزرگراه, راه اصلی,
# راه فرعی, the ladder Iranian road law and signage use; OSM's
# Persian wiki also gives آزادراه for a motorway.
MAPS = {
    "unit_m": "متر",
    "unit_km": "کیلومتر",
    "unit_ft": "فوت",
    "unit_mi": "مایل",
    "hint": "wasd · v نما · / جستجو · ? راهنما",
    "hint_route": "r مسیریابی · n پاک کردن",
    "credit_terrain": "عوارض زمین: {source}",
    "credit_lights": "نورهای شب: {source}",
    "credit_clouds": "ابرها: {source}",
    "credit_lake_depths": "عمق دریاچه\u200cها: {source}",
    "credit_directions": "مسیریابی: {source}",
    "unavailable": "نقشهٔ عوارض زمین در دسترس نیست ({err})",
    "streets_unavailable": "کاشی\u200cهای نقشهٔ خیابان در دسترس نیست ({err})",
    "offline": "بدون کاشی",
    "mode_terrain": "عوارض زمین",
    "mode_street": "خیابان",
    "sun_over": "خورشید بر فراز {place}",
    "search_prompt": "جستجوی مکان",
    "search_dest_prompt": "جستجوی مقصد",
    "search_origin_prompt": "جستجوی مبدأ",
    "search_hint": "↑↓ انتخاب · enter رفتن · esc بستن",
    "search_none": "نتیجه\u200cای پیدا نشد",
    "search_error": "جستجو در دسترس نیست",
    "dir_wait": "در حال مسیریابی…",
    "dir_none": "مسیری پیدا نشد",
    "dir_unavailable": "مسیریابی در دسترس نیست",
    "profile_car": "خودرو",
    "profile_bike": "دوچرخه",
    "profile_foot": "پیاده",
    "dir_from": "مبدأ",
    "dir_to": "مقصد",
    "dir_mode": "وسیله",
    "steps_hint": "↑↓ مرحله · esc بستن",
    "help_zoom_pointer": "بزرگ\u200cنمایی در محل نشانگر",
    "help_reset": "بازگشت به آغاز",
    "help_view": "خیابان · عوارض زمین",
    "help_labels": "برچسب\u200cها و خطوط",
    "help_sky": "روشنایی روز · ابرها",
    "sky_daylight": "روشنایی روز",
    "sky_clouds": "ابرها",
    "help_spin": "چرخاندن کره",
    "help_directions": "مسیریابی",
    "help_origin": "تعیین مبدأ",
    "help_profile": "شیوهٔ سفر",
    "poi_airport": "فرودگاه",
    "poi_peak": "قله",
    "poi_station": "ایستگاه",
    "poi_hospital": "بیمارستان",
    "poi_civic": "اداره · مدرسه",
    "poi_lodging": "اقامتگاه",
    "poi_notable": "موزه · جاذبه",
    "poi_worship": "عبادتگاه",
    "poi_ferry": "کشتی · اسکله",
    "poi_other": "مکان",
    "poi_capital": "پایتخت",
    "hov_motorway": "آزادراه",
    "hov_ramp": "رمپ",
    "hov_trunk": "بزرگراه",
    "hov_primary": "راه اصلی",
    "hov_secondary": "راه فرعی",
    "hov_minor": "خیابان",
    "hov_service": "راه دسترسی",
    "hov_path": "مسیر پیاده",
    "hov_rail": "راه\u200cآهن",
    "hov_transit": "خط حمل\u200cونقل عمومی",
    "hov_ferry": "خط کشتی",
    "hov_river": "رود",
    "hov_stream": "نهر",
    "hov_runway": "باند فرودگاه",
    "hov_taxiway": "خزش\u200cراه",
    "hov_border": "مرز",
    "hov_coast": "خط ساحلی",
    "hov_water": "آب",
    "hov_park": "پارک",
    "hov_building": "ساختمان",
    "hov_urban": "منطقهٔ شهری",
}


TIDES = {
    "space_to_now": "فاصله برای بازگشت به اکنون",
    "waves": "امواج",
    "swell": "خیزاب",
    "water": "آب",
    "tide_model": "مدل جزر و مد Open-Meteo",
    "model_point": "مدل جزر و مد",
    "station_id": "ایستگاه {id}",
    "loading": "در حال بارگیری",
    "period": " ({s} ثانیه)",
    "no_tides": "پیش\u200cبینی جزر و مد برای {name} در دسترس نیست.",
    "load_failed": "بارگیری جزر و مد {name} ممکن نشد. لطفاً دوباره امتحان کنید.",
    "high": "مد",
    "low": "جزر",
    "no_data": "بدون داده\u200cهای جزر و مد",
    "flood_stage": "آستانهٔ سیلاب",
    "highest_on": "بالاترین {h} در {date}",
    "predicted": "پیش\u200cبینی",
    "measured": "اندازه\u200cگیری",
    "modeled": "مدل",
    "makeup_headline": "آنچه اینجا جزر و مد را پدید می\u200cآورد",
    "makeup_twice": "روزی دو بار",
    "makeup_once": "روزی یک بار",
    "makeup_moon": "ماه",
    "makeup_sun": "خورشید",
    "makeup_distance": "فاصلهٔ ماه از زمین",
    # "Tilt" is standing north or south of the equator;فاصله is kept for the Moon's distance.
    "makeup_moon_tilt": "دوری ماه از استوا",
    "makeup_sun_tilt": "دوری خورشید از استوا",
    "makeup_key_size": "هر ارتفاع نصف اختلاف جزر و مدی است که آن عامل پدید می\u200cآورد.",
    "makeup_key_gain": "× آن ارتفاع را با سهم همان عامل در اقیانوسی ایده\u200cآل می\u200cسنجد.",
    "makeup_key_sea": "شکل و عمق دریا آن ارتفاع را در اینجا بیشتر یا کمتر می\u200cکنند.",
    "makeup_key_phases": "ماه نو، ماه کامل",
    # The first letter of the legend's words.
    "makeup_mark_near": "ن",
    "makeup_key_near": "نزدیک\u200cترین فاصلهٔ ماه",
    # The marks before this are the words شمال and جنوب themselves.
    "makeup_key_far": "بیشترین دوری از استوا",
    "makeup_key_equator": "روی استوا",
}


# The twilights as fa.wikipedia's شفق names them; شفق is the
# twilight at either end of the night, so one word serves both.
SUNSHINE = {
    "today": "امروز",
    "in_day": "{n} روز دیگر",
    "in_days": "{n} روز دیگر",
    "day_ago": "{n} روز پیش",
    "days_ago": "{n} روز پیش",
    "sky_night": "شب",
    "sky_astronomical": "شفق اخترشناختی",
    "sky_nautical": "شفق دریایی",
    "sky_civil": "شفق مدنی",
    "sky_day": "روز",
    "midnight_sun": "خورشید نیمه\u200cشب",
    "polar_night": "شب قطبی",
    "solar_noon": "ظهر خورشیدی",
    "sunrise": "طلوع آفتاب",
    "sunset": "غروب آفتاب",
}


# ژوئن and ژوئیه share their first letters, and the rest are too
# long to cut; month numbers, as for Greek.
CHART_MONTHS = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"]


HOURS = {"night": "شب", "in_time": "{dur} دیگر", "koku": "۱ کوکو", "fast": "روزه",
         "midnight": "نیمه\u200cشب شرعی", "iftar": "افطار",
         # The Sabbath candles, on the marks line and in --json
         "candles": "شمع\u200cها", "candle_lighting": "روشن کردن شمع\u200cها"}


# The Edo hours: the time of day, then the bell's count, as the kanji
# have it ("صبح پنج", not "پنج صبح", which would be five o'clock);
# the full name adds the zodiac animal's hour.
EDO_HOURS = {
    "ake_mutsu": "سپیده\u200cدم شش",
    "ake_mutsu_full": "سپیده\u200cدم شش، ساعت خرگوش",
    "asa_itsutsu": "صبح پنج",
    "asa_itsutsu_full": "صبح پنج، ساعت اژدها",
    "asa_yotsu": "صبح چهار",
    "asa_yotsu_full": "صبح چهار، ساعت مار",
    "hiru_kokonotsu": "ظهر نه",
    "hiru_kokonotsu_full": "ظهر نه، ساعت اسب",
    "hiru_yatsu": "روز هشت",
    "hiru_yatsu_full": "روز هشت، ساعت بز",
    "yuu_nanatsu": "عصر هفت",
    "yuu_nanatsu_full": "عصر هفت، ساعت میمون",
    "kure_mutsu": "شامگاه شش",
    "kure_mutsu_full": "شامگاه شش، ساعت خروس",
    "yoru_itsutsu": "شب پنج",
    "yoru_itsutsu_full": "شب پنج، ساعت سگ",
    "yoru_yotsu": "شب چهار",
    "yoru_yotsu_full": "شب چهار، ساعت خوک",
    "yoru_kokonotsu": "نیمه\u200cشب نه",
    "yoru_kokonotsu_full": "نیمه\u200cشب نه، ساعت موش",
    "yoru_yatsu": "شب هشت",
    "yoru_yatsu_full": "شب هشت، ساعت گاو",
    "akatsuki_nanatsu": "سحر هفت",
    "akatsuki_nanatsu_full": "سحر هفت، ساعت ببر",
}

PRAYERS = {
    "imsak": "امساک",
    "fajr": "اذان صبح",
    "sunrise": "طلوع آفتاب",
    "dhuhr": "اذان ظهر",
    "asr": "عصر",
    "maghrib": "اذان مغرب",
    "isha": "عشا",
    "sunset": "غروب آفتاب",
    "midnight": "نیمه\u200cشب شرعی",
}


MOON = {
    "illuminated": "روشنایی {pct}٪",
    "age": "روز {age} از {total}",
    "lunar_age": "سن ماه {age} روز",
    "up_now": "اکنون در آسمان",
    "above_horizon": "{alt}° بالای افق",
    "below_horizon": "زیر افق",
    "moonrise": "طلوع ماه",
    "moonset": "غروب ماه",
    "in_days": "{days} روز دیگر",
    "begins_at_sunset": "از غروب آفتاب آغاز می\u200cشود",
    "in_time": "{dur} دیگر",
    "year_day": "روز {n} از {total}",
    "week_of_summer": "هفتهٔ {n} تابستان",
    "week_of_winter": "هفتهٔ {n} زمستان",
    "light_of_moon": "ماه افزاینده",
    "dark_of_moon": "ماه کاهنده",
    "good_for": "مناسب برای {things}",
    "hold_off": "{things} را به بعد موکول کنید",
    "light_good": "کاشت محصولات روی\u200cزمینی، پیوند زدن، نشاکاری",
    "light_hold": "کاشت محصولات ریشه\u200cای",
    "dark_good": "کاشت محصولات ریشه\u200cای، هرس، وجین",
    "dark_hold": "کاشت محصولات روی\u200cزمینی",
    "solunar_major": "دورهٔ اصلی سولونار",
    "solunar_minor": "فرعی",
    "spring_equinox": "اعتدال بهاری",
    "summer_solstice": "انقلاب تابستانی",
    "autumn_equinox": "اعتدال پاییزی",
    "winter_solstice": "انقلاب زمستانی",
    # The lunisolar date: "روز ۱۵ ماه ۸"; a leap month is ماه کبیسه
    "lunar_date": "روز {day} ماه {month}",
    "lunar_date_leap": "روز {day} ماه کبیسهٔ {month}",
    "lunar_month_start": "ماه {month}",
    "thai_month": "ماه {month}",
    "thai_waxing": "{month} · افزاینده، روز {day}",
    "thai_waning": "{month} · کاهنده، روز {day}",
    "animal_year": "سال {animal}",
    "wan_phra": "وان پرا",
    "wan_phra_today": "امروز، وان پرا",
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "ق",
    "year_turn": "تحویل سال {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "آغاز ماه {month}",
}


MOON_CALENDARS = {
    "chinese": "چینی",
    "japanese": "ژاپنی",
    "korean": "کره‌ای",
    "vietnamese": "ویتنامی",
    "thai": "تایلندی",
    "hawaiian": "هاوایی",
    "samoan": "ساموآیی",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "هجری قمری",
    "hebrew": "عبری",
    "icelandic": "ایسلندی",
    "almanac": "Old Farmer's Almanac",
    "none": "هیچ‌کدام",
}


# The solar terms have no standard Persian names.  The one Persian has
# is چینگ\u200cمینگ for 清明, as fa.wikipedia's جشنواره چینگ\u200cمینگ names
# the term.  The others are linecast's own glosses of the Chinese, with
# no published Persian source.  The equinoxes and solstices as MOON
# names them.
SOLAR_TERMS = {
    "spring_equinox": "اعتدال بهاری",
    "clear_and_bright": "چینگ\u200cمینگ",
    "grain_rain": "باران غله",
    "start_of_summer": "آغاز تابستان",
    "grain_buds": "پر شدن دانه",
    "grain_in_ear": "خوشه\u200cدادن غله",
    "summer_solstice": "انقلاب تابستانی",
    "minor_heat": "گرمای اندک",
    "major_heat": "گرمای سخت",
    "start_of_autumn": "آغاز پاییز",
    "end_of_heat": "پایان گرما",
    "white_dew": "شبنم سفید",
    "autumn_equinox": "اعتدال پاییزی",
    "cold_dew": "شبنم سرد",
    "frosts_descent": "فرود یخبندان",
    "start_of_winter": "آغاز زمستان",
    "minor_snow": "برف اندک",
    "major_snow": "برف سنگین",
    "winter_solstice": "انقلاب زمستانی",
    "minor_cold": "سرمای اندک",
    "major_cold": "سرمای سخت",
    "start_of_spring": "آغاز بهار",
    "rain_water": "آب باران",
    "awakening_of_insects": "بیداری حشرات",
}


# fa.wikipedia's titles where it has them (سال نو چینی، جشن فانوس،
# جشنواره قایق اژدها، جشن نیمه پاییز، سال نو کره\u200cای، ته\u200cبروم،
# چوسوک، عید تت; دانو from گاه\u200cشماری کره\u200cای); the rest transliterated.
LUNAR_FESTIVALS = {
    "chinese_new_year": "سال نو چینی",
    "lantern_festival": "جشن فانوس",
    "dragon_boat": "جشنواره قایق اژدها",
    "qixi": "چی\u200cشی",
    "mid_autumn": "جشن نیمهٔ پاییز",
    "double_ninth": "جشن چونگ\u200cیانگ",
    "tsukimi": "تسوکیمی",
    "jusanya": "جوسان\u200cیا",
    "seollal": "سال نو کره\u200cای",
    "daeboreum": "ته\u200cبروم",
    "dano": "دانو",
    "chuseok": "چوسوک",
    "tet": "عید تت",
    "tet_nguyen_tieu": "تت نگوین تیئو",
    "hung_kings": "روز پادشاهان هونگ",
    "tet_doan_ngo": "تت دوان نگو",
    "vu_lan": "وو لان",
    "tet_trung_thu": "جشن نیمهٔ پاییز",
    "kitchen_gods": "روز خدایان آشپزخانه",
}


# سونگکران and لوی کراتونگ as fa.wikipedia titles them; the rest
# transliterated from the Thai.
THAI_FESTIVALS = {
    "makha": "ماکا بوچا",
    "visakha": "ویساکا بوچا",
    "asalha": "آسالها بوچا",
    "khao_phansa": "کائو پانسا",
    "ok_phansa": "اوک پانسا",
    "loy_krathong": "لوی کراتونگ",
    "songkran": "سونگکران",
}


# The counsel itself stays in the Council's English words.
PACIFIC_COUNSEL = {
    "source": "منبع: {site}",
}


# The animals as Persian news names the Chinese years: سال اژدها
ZODIAC = {
    "rat": "موش",
    "ox": "گاو",
    "tiger": "ببر",
    "rabbit": "خرگوش",
    "dragon": "اژدها",
    "snake": "مار",
    "horse": "اسب",
    "goat": "بز",
    "monkey": "میمون",
    "rooster": "خروس",
    "dog": "سگ",
    "pig": "خوک",
}

HIJRI_MONTHS = {
    "muharram": "محرم",
    "safar": "صفر",
    "rabi_al_awwal": "ربیع\u200cالاول",
    "rabi_al_thani": "ربیع\u200cالثانی",
    "jumada_al_ula": "جمادی\u200cالاول",
    "jumada_al_thani": "جمادی\u200cالثانی",
    "rajab": "رجب",
    "shaban": "شعبان",
    "ramadan": "رمضان",
    "shawwal": "شوال",
    "dhu_al_qadah": "ذی\u200cالقعده",
    "dhu_al_hijjah": "ذی\u200cالحجه",
}


HIJRI_OBSERVANCES = {
    "new_year": "آغاز سال قمری",
    "ashura": "عاشورا",
    "mawlid": "میلاد پیامبر",
    "ramadan": "آغاز ماه رمضان",
    "qadr": "شب قدر",
    "eid_fitr": "عید فطر",
    "arafah": "روز عرفه",
    "eid_adha": "عید قربان",
}


HIJRI_SIGHTING_NOTE = "به تقویم ام\u200cالقری؛ در ایران ممکن است یک روز فرق کند"


SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "نوروز",
    "sizdah_bedar": "سیزده\u200cبدر",
    "tirgan": "جشن تیرگان",
    "mehregan": "جشن مهرگان",
    "yalda": "شب یلدا",
    "sadeh": "جشن سده",
    "chaharshanbe_suri": "چهارشنبه\u200cسوری",
}


SKY = {
    "sun": "خورشید", "moon": "ماه",
    "mercury": "عطارد", "venus": "زهره", "mars": "مریخ",
    "jupiter": "مشتری", "saturn": "زحل", "uranus": "اورانوس",
    "neptune": "نپتون",
    "facing": "رو به {dir}",
    "field_of_view": "میدان دید {deg}°",
    "overhead": "در سمت\u200cالرأس",
    "planets_none": "هیچ سیاره\u200cای بالای افق نیست",
    "star": "ستاره",
    "magnitude": "قدر {mag}",
    "search_prompt": "نام یا شمارهٔ کاتالوگ",
    "search_none": "چیزی با این نام پیدا نشد",
    "rises_at": "{name} ساعت {time} از {dir} طلوع می\u200cکند",
    "never_rises": "{name} از اینجا هرگز طلوع نمی\u200cکند",
    "search_jump": "برای رفتن به آن لحظه، دوباره enter",
    "tradition": "سنت",
}


SKY_CULTURES = {
    "anutan": "آنوتا",
    "belarusian": "بلاروسی",
    "blackfoot": "بلک\u200cفوت",
    "boorong": "بورونگ",
    "bugis": "بوگیس",
    "chinese": "چینی",
    "chinese-modern": "چینی معاصر",
    "hawaiian": "هاوایی",
    "indian": "ودایی هند",
    "japanese": "منازل قمر ژاپنی",
    "mandar": "ماندار",
    "maori": "مائوری",
    "mongolian": "مغولی",
    "norse": "اسکاندیناویایی",
    "romanian": "رومانیایی",
    "ruelle": "روئل",
    "sami": "سامی",
    "siberian": "سیبریایی",
    "tongan": "تونگایی",
    "tukano": "توکانو",
    "snt": "غربی (Sky & Telescope)",
    "rey": "غربی (H.A.Rey)",
}


# As fa.wikipedia's گاه\u200cشماری عبری writes them
HEBREW_MONTHS = {
    "nisan": "نیسان",
    "iyar": "ایار",
    "sivan": "سیوان",
    "tammuz": "تموز",
    "av": "آو",
    "elul": "ایلول",
    "tishrei": "تیشری",
    "cheshvan": "حشوان",
    "kislev": "کیسلو",
    "tevet": "طوت",
    "shevat": "شواط",
    "adar": "آدار",
    "adar_2": "آدار دوم",
    "adar_1": "آدار اول",
}


# fa.wikipedia's titles and spellings: روش هشانا، یوم کیپور، سوکوت،
# حنوکا، تو بشوات، پوریم، پسح، شاووعوت، تیشا بآو; شمینی عصرت as the
# شاووعوت article writes it, سیمحات تورا after its سیمحاط تورا.
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "روش هشانا",
    "yom_kippur": "یوم کیپور",
    "sukkot": "سوکوت",
    "shemini_atzeret": "شمینی عصرت",
    "simchat_torah": "سیمحات تورا",
    "shemini_atzeret_simchat_torah": "شمینی عصرت / سیمحات تورا",
    "hanukkah": "حنوکا",
    "tu_bishvat": "تو بشوات",
    "purim": "پوریم",
    "pesach": "پسح",
    "shavuot": "شاووعوت",
    "tisha_bav": "تیشا بآو",
}


# The command line.  Help describes an option by its noun (نمایش،
# جستجو), as HELP does, and asks the reader to run something politely
# ("… را اجرا کنید").  Commands, flags, choices, variables and paths
# stay in Latin letters; a value to type stays in 0-9, and other
# numbers are Persian.  A command is a فرمان, a flag a گزینه, a
# file a پرونده, a directory a پوشه, the shell شل (پوسته is the theme).
CLI = {
    "or_two": "{first} یا {last}",
    "or_more": "{rest} یا {last}",

    # The usage screen
    "usage_description": "linecast {version} — وضعیت هوا، آفتاب، ماه، آسمان، جزر و مد، رادار و نقشه در پایانه",
    "section_commands": "فرمان\u200cها",
    "section_settings": "تنظیمات (بدون مقدار نشان می\u200cدهد، با مقدار تنظیم می\u200cکند)",
    "section_housekeeping": "نگهداری",
    "usage_epilog": ("برای یک بار اجرا، یک گزینه جای تنظیم را می\u200cگیرد: --location \"شیراز\" "
                     "یا 41.88,-87.63, --lang fr, --imperial, --24h. برای دیدن گزینه\u200cها، "
                     "هر فرمانی را با --help اجرا کنید."),
    "moon_tonight": "{icon} {name}، روشنایی {percent}",
    "blurb_weather": "وضعیت کنونی، منحنی دمای روز، پیش\u200cبینی و هشدارها",
    "blurb_sunshine": "مسیر خورشید در آسمان، از سپیده\u200cدم تا شامگاه، یا تمام سال",
    "blurb_moon": "چهرهٔ امشب ماه، طلوع و غروبش و تقویم ماهانه",
    "blurb_sky": "ستارگان، سیاره\u200cها و راه شیری بالای سرتان، چنان که پیداست",
    "blurb_tides": "جزر و مد نزدیک\u200cترین ایستگاه، یا مدل جهانی جایی که نیست",
    "blurb_radar": "رادار هواشناسی روی نقشه، یک ساعت گذشته و یک ساعت آینده",
    "blurb_maps": "نقشهٔ خیابان\u200cها، عوارض زمین با سایه\u200cروشن، و مسیریابی",
    "blurb_link": "ساخت فرمان\u200cهای کوتاه weather, moon, … در کنار linecast",
    "blurb_doctor": "محل پرونده\u200cها، توان پایانه، و پاسخ ارائه\u200cدهندگان",
    "blurb_completion": "اسکریپت تکمیل خودکار شل برای bash, zsh, fish یا nushell",
    "blurb_location": "مکانی ثابت، به\u200cجای مکانی که نشانی IP شما نشان می\u200cدهد",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: واحد سرعت باد، صرف\u200cنظر از واحدهای دیگر",
    "blurb_clock": "۱۲ ساعته یا ۲۴ ساعته",
    "blurb_week": "{choices}: نخستین روز هفته در نمای تقویم ماه",
    "blurb_dewpoint": "{choices}: خط کم\u200cرنگ نقطهٔ شبنم پشت منحنی دمای ساعتی",
    "blurb_dates": "{choices}، برای نوشتن تاریخ (پیش\u200cفرض فارسی: solar-hijri)",
    "blurb_digits": "latin (0-9) یا native، برای نوشتن عددها (پیش\u200cفرض فارسی: native، ۰ تا ۹)",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: تقویم سنتی نمای ماه",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong و هفده فرهنگ دیگر، یا none: "
                      "صورت\u200cهای فلکی کدام فرهنگ در آسمان کشیده شود"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili یا none: "
                    "نظام ساعتی که sunshine روز را با آن نشان می\u200cدهد"),

    # argparse's own words
    "argparse_usage": "استفاده: ",
    "argparse_options": "گزینه\u200cها",
    "argparse_positionals": "آرگومان\u200cهای جایگاهی",
    "argparse_error": "{prog}: خطا: {message}",

    "help_flag": "نمایش این راهنما و خروج",
    "version_flag": "نمایش شمارهٔ نسخهٔ برنامه و خروج",
    "debug_flag": "نمایش اطلاعات عیب\u200cیابی در stderr",

    # A view's --help
    "view_epilog": "در نمای زنده، برای دیدن کلیدها ? را فشار دهید؛ Esc راهنما را می\u200cبندد.",
    "group_units_clock_language": "واحدها، ساعت و زبان",
    "group_units_language": "واحدها و زبان",
    "group_clock_language": "ساعت و زبان",
    "group_language": "زبان",
    "group_icons_colors": "نمادها و رنگ\u200cها",
    "group_output": "خروجی",
    "group_other": "سایر",

    # The flags most views share
    "location_help": "مکان به صورت 'lat,lng' یا نام مکان",
    "celsius_help": "دما به سلسیوس، صرف\u200cنظر از واحدهای دیگر",
    "fahrenheit_help": "دما به فارنهایت، صرف\u200cنظر از واحدهای دیگر",
    "kn_knots": "kn (گره)",
    "wind_units_help": ("{choices}\nسرعت باد با این واحد، صرف\u200cنظر از واحدهای دیگر. پیش\u200cفرض: "
                        "با واحدهای امپریال mph؛ با واحدهای متریک، m/s در زبان\u200cهایی که "
                        "پیش\u200cبینی\u200cهایشان آن را به کار می\u200cبرند و km/h در بقیه؛ 'linecast wind' "
                        "یکی را ذخیره می\u200cکند"),
    "clock_24_help": "ساعت ۲۴ ساعته",
    "clock_12_help": "ساعت ۱۲ ساعته",
    "lang_help": ("{codes}؛ یا یک گونهٔ منطقه\u200cای: {variants}\nزبانی که linecast با آن سخن "
                  "می\u200cگوید. پیش\u200cفرض: زبان پایانه؛ 'linecast language' یکی را ذخیره می\u200cکند"),
    "icons_help": ("نمادهای Nerd Font، ایموجی استاندارد یا یونیکد ساده. پیش\u200cفرض: آنچه پایانه "
                   "می\u200cتواند نشان دهد؛ 'linecast icons' یکی را ذخیره می\u200cکند"),
    "classic_colors_help": "پالت رنگی ثابت، به\u200cجای پالتی هماهنگ با رنگ\u200cهای پایانه",
    "print_help": "یک بار چاپ در خروجی، به\u200cجای نمای زنده",
    "width_help": "پهنای ترسیم بر حسب خانه یا درصدی از پایانه، مثلاً 80 یا 50% (یعنی --print هم)",
    "height_help": "بلندی ترسیم بر حسب خانه یا درصدی از پایانه، مثلاً 24 یا 50% (یعنی --print هم)",
    "oneline_help": "یک خط، برای نوار وضعیت یا اعلان شل",
    "prose_help": "چاپ پیش\u200cبینی به صورت متن؛ همراه با --oneline، پس از آن می\u200cآید",
    "json_help": "خروجی JSON ماشین\u200cخوان (یعنی --print هم)",
    "search_help": "جستجوی مکان و خروج",

    # Errors in the flags
    "zoom_invalid": "مقدار مورد انتظار: درجه\u200cای بیشتر از صفر؛ مقدار داده\u200cشده: {value}",
    "dimension_invalid": "مقدار مورد انتظار: تعداد مثبتی از خانه\u200cها یا درصد (0 < % <= 100)",
    "wind_units_invalid": "مقدار مورد انتظار: {choices}؛ مقدار داده\u200cشده: {value}",
    "flags_together": "{first} را نمی\u200cتوان با {second} به کار برد",
    "size_flags_together": "--width و --height اندازهٔ نما را تعیین می\u200cکنند؛ با {flags} به کار نمی\u200cروند",
    "view_flag_refused_today": "{flag} خروجی {mode} ندارد ({flag} یک نماست؛ {mode} امروز را توصیف می\u200cکند)",
    "view_flag_refused_now": "{flag} خروجی {mode} ندارد ({flag} یک نماست؛ {mode} اکنون را توصیف می\u200cکند)",

    # weather --help
    "weather_metric_help": "واحدهای متریک: سلسیوس، km/h (یا m/s در زبان\u200cهایی که آن را به کار می\u200cبرند)، میلی\u200cمتر",
    "weather_imperial_help": "واحدهای امپریال: فارنهایت، mph، اینچ",
    "weather_temp_range_help": ("مقیاس نمودار دما: یک سال معمول در اینجا (climate)، فقط همین "
                                "پیش\u200cبینی (forecast)، یا از -40 تا 50°C (world). پیش\u200cفرض: auto، "
                                "که اگر پنجره به اندازهٔ کافی بلند باشد climate است"),
    "weather_no_shading_help": "بدون سایهٔ روز و شب در پس\u200cزمینهٔ نمودار ساعتی",
    "weather_dewpoint_help": "خط کم\u200cرنگ نقطهٔ شبنم پشت منحنی دمای ساعتی",
    "weather_year_help": ("باز شدن در نمای سالانه: بیشینه\u200cها، کمینه\u200cها و بارش در مقایسه با ده "
                          "سال گذشته (v میان پیش\u200cبینی / ماه / سال می\u200cچرخد)"),
    "weather_month_help": ("باز شدن در دمای ساعتی این ماه (کلیدهای جهت\u200cنما ماه\u200cها را مرور "
                           "می\u200cکنند؛ m میان دما / اختلاف جابه\u200cجا می\u200cکند)"),
    "weather_month_departure_help": "باز شدن در اختلاف دمای این ماه با میانگین ساعتی ده\u200cساله",

    # tides --help
    "tides_metric_help": "ارتفاع به متر",
    "tides_imperial_help": "ارتفاع به فوت",
    "tides_location_help": "یافتن نزدیک\u200cترین ایستگاه به 'lat,lng' یا نام یک مکان، به\u200cجای مکان شما",
    "tides_station_help": "شناسه یا نام ایستگاه (از هر ارائه\u200cدهنده\u200cای)",
    "tides_search_help": "جستجوی ایستگاه و خروج؛ بدون عبارت جستجو، همانند --nearby",
    "tides_nearby_help": "فهرست نزدیک\u200cترین ایستگاه\u200cهای جزر و مد و خروج",
    "tides_month_help": "باز شدن در نمای ماهانه: یک ردیف برای جزر و مد هر روز (v میان نماها می\u200cچرخد)",
    "tides_year_help": ("باز شدن در نمای سالانه: دامنهٔ روزانهٔ پیش\u200cبینی\u200cشده و حدهای "
                        "اندازه\u200cگیری\u200cشده، هر جا که باشد؛ به منبعی با پیش\u200cبینی تمام سال نیاز دارد"),
    "tides_makeup_help": ("باز شدن در عوامل جزر و مد: علت\u200cهای آن در طول ماه، سال و چرخهٔ "
                          "بلند کرهٔ ماه؛ به منبعی با پیش\u200cبینی تمام سال نیاز دارد"),

    # sunshine --help
    "sunshine_no_text_help": "پنهان کردن متن\u200cهای کمکی، با نگه\u200cداشتن مکان و ساعت (t روشن و خاموش می\u200cکند)",
    "sunshine_year_help": ("باز شدن در نمای سالانه: هر روز سال به صورت ستونی از آسمان روز و شب "
                           "(v میان نماها جابه\u200cجا می\u200cکند)"),
    "sunshine_dst_help": ("نمایش تغییر ساعت به صورت پله در نمای سالانه، هر روز با اختلاف UTC "
                          "خودش (پیش\u200cفرض: اختلاف امروز برای تمام سال)"),
    "sunshine_hours_help": ("{choices}\nروز را با ساعت\u200cهای یک سنت نشان می\u200cدهد. اوقات شرعی به "
                            "روش یا مذهبی مشخص، مانند islamic-mwl، در 'linecast hours --help' "
                            "فهرست شده\u200cاند. پیش\u200cفرض: ساعت\u200cهای زبان شما، اگر داشته باشد؛ "
                            "'linecast hours' یکی را ذخیره می\u200cکند"),

    # moon --help
    "moon_no_text_help": "پنهان کردن متن نمای قرص (t روشن و خاموش می\u200cکند؛ تقویم تغییری نمی\u200cکند)",
    "moon_month_help": ("باز شدن در نمای تقویم: تقویم گام\u200cهای ماه در طول ماه (v میان نماها "
                        "جابه\u200cجا می\u200cکند)"),
    "moon_calendar_help": ("{choices}\nیک تقویم سنتی و جشن\u200cهایش را می\u200cافزاید، یا سالنامهٔ "
                           "Old Farmer's Almanac را. پیش\u200cفرض: تقویم زبان شما، اگر داشته باشد؛ "
                           "'linecast calendar' یکی را ذخیره می\u200cکند"),
    "moon_week_start_help": ("نخستین روز هفته در نمای تقویم. پیش\u200cفرض: همان که تقویم\u200cهای کشور "
                             "شما به کار می\u200cبرند؛ 'linecast week' یکی را ذخیره می\u200cکند"),

    # sky --help
    "sky_facing_help": ("جهت نگاه: یکی از جهت\u200cهای قطب\u200cنما (N, NE, E, …) یا سمت بر حسب درجه "
                        "(پیش\u200cفرض: ماه اگر بالای افق باشد، وگرنه سیاره\u200cای درخشان، وگرنه جنوب)"),
    "sky_at_help": ("باز شدن روی یک جرم آسمانی با نام یا شمارهٔ کاتالوگ (Vega, Jupiter, "
                    "Orion, M31)، با بزرگ\u200cنمایی\u200cای که آن را در کادر بگیرد"),
    "sky_fov_help": ("چند درجه از آسمان در پهنای صفحه، از 6 تا 236 (پیش\u200cفرض 110؛ بزرگ\u200cنمایی "
                     "در نمای زنده با + و -)"),
    "sky_culture_help": ("{choices}\nصورت\u200cهای فلکی و نام ستارگان سنتی دیگر را به\u200cجای صورت\u200cهای "
                         "فلکی IAU می\u200cکشد؛ c در نمای زنده یکی\u200cیکی از آن\u200cها می\u200cگذرد. پیش\u200cفرض: "
                         "آسمان زبان شما، اگر داشته باشد؛ 'linecast culture' یکی را ذخیره می\u200cکند"),

    # radar --help
    "radar_metric_help": "واحدهای متریک: سلسیوس، km/h (یا m/s در زبان\u200cهایی که آن را به کار می\u200cبرند)، کیلومتر",
    "radar_imperial_help": "واحدهای امپریال: فارنهایت، mph، مایل",
    "radar_zoom_help": "درجه\u200cهای عرض جغرافیایی از بالا تا پایین صفحه (پیش\u200cفرض 6)",
    "radar_theme_help": ("{choices}\nطیف رنگی که باران و برف با آن کشیده می\u200cشوند؛ t در نمای "
                         "زنده یکی را برمی\u200cگزیند. پیش\u200cفرض: terminal، طیفی ساخته از پالت خود "
                         "پایانهٔ شما"),
    "radar_layer_help": ("{choices}\nآنچه نقشه نشان می\u200cدهد: باران و برف از رادار، یا موزاییک "
                         "ساعتی ابرها از ماهواره؛ S در نمای زنده میان آن\u200cها جابه\u200cجا می\u200cکند. "
                         "پیش\u200cفرض: radar"),
    "radar_layers_help": ("{choices}\nافزوده بر آن: دما به صورت ته\u200cرنگ و باد به صورت پیکان؛ "
                          "1 و 2 در نمای زنده آن\u200cها را روشن و خاموش می\u200cکنند. پیش\u200cفرض: هیچ\u200cکدام"),
    "radar_source_help": ("librewxr, rainviewer یا iem (NEXRAD، فقط ایالات متحده): یک منبع "
                          "برای فریم\u200cها، به\u200cجای منبعی که برای مکان برگزیده شده، تا آنچه هر "
                          "کدام نشان می\u200cدهد مقایسه شود"),

    # maps --help
    "maps_metric_help": "واحدهای متریک: کیلومتر و متر",
    "maps_imperial_help": "واحدهای امپریال: مایل و فوت",
    "maps_no_text_help": "پنهان کردن سرصفحه و پاصفحه (t روشن و خاموش می\u200cکند؛ f برچسب\u200cها را تنظیم می\u200cکند)",
    "maps_zoom_help": ("درجه\u200cهای عرض جغرافیایی از بالا تا پایین صفحه (پیش\u200cفرض 0.05 در نمای "
                       "خیابان، 4 در عوارض زمین)"),
    # The choices beside their descriptions, since they are typed in Latin
    "maps_view_help": ("نقشهٔ خیابان (street)، برجستگی عوارض زمین (terrain)، یا now: کرهٔ "
                       "زمین با روشنایی روز و ابرها که آرام می\u200cچرخد و متن و برچسب\u200cهایش پنهان "
                       "است (t, f, فاصله روشن و خاموش می\u200cکنند). پیش\u200cفرض: street"),
    "maps_to_help": "مسیر از مبدأ تا یک مکان یا 'lat,lng'",
    "maps_from_help": "مسیر از یک مکان یا 'lat,lng' (پیش\u200cفرض: مکان شما)",
    "maps_profile_help": "{choices}: شیوهٔ پیمودن مسیر (پیش\u200cفرض car)",

    # completion --help
    "completion_description": ("چاپ اسکریپت تکمیل خودکار برای شل، شامل همهٔ فرمان\u200cها، گزینه\u200cها "
                               "و نام\u200cهای کوتاه"),
    "completion_epilog": ("برای Bash و zsh: source <(linecast completion bash). برای Fish: "
                          "linecast completion fish | source. برای Nushell: اسکریپت را در "
                          "~/.config/nushell/completions ذخیره کنید و در config.nu با `use` "
                          "به کار ببرید؛ نام\u200cهای کوتاهی را در بر می\u200cگیرد که `linecast link` تا "
                          "آن زمان ساخته است."),
    "completion_shell_help": "bash, zsh, fish یا nu (nushell)",
    "completion_unknown_shell": "linecast completion: شل ناشناخته '{shell}'",
    "completion_shells": "باید یکی از این\u200cها باشد: {shells}",

    # link
    "link_description": "ساخت (یا حذف) فرمان\u200cهای کوتاه به صورت پیوند به linecast",
    "link_dir_help": "محل پیوندها (پیش\u200cفرض: کنار linecast)",
    "link_remove_help": "حذف پیوندهایی که این فرمان ساخته است",
    "link_in": "در {directory}:",
    "link_linked": "{name}: به linecast پیوند داده شد",
    "link_copied": "{name}: رونوشتی از linecast ساخته شد",
    "link_kept": "از پیش پیوند داده شده: {names}",
    "link_refused": ("{name}: چیز دیگری اینجا نصب است و دست\u200cنخورده ماند (به\u200cجای آن: alias "
                     "{name}='linecast {name}')"),
    "link_not_on_path": "{directory} در PATH شما نیست.",
    "link_removed": "حذف شد: {names}",
    "link_none_removed": "چیزی برای حذف نیست",
    "link_not_ours": "{name}: پیوندی به linecast نیست و دست\u200cنخورده ماند",
    "link_no_binary": ("linecast link به پروندهٔ اجرایی نصب\u200cشدهٔ linecast نیاز دارد؛ آن را به "
                       "صورت `linecast link` اجرا کنید، نه از راه python -m."),
    "link_not_a_directory": "{directory} پوشه نیست.",
    "link_cannot_write": ("نوشتن در {directory} ممکن نیست: {reason}. --dir پیوندها را در "
                          "پوشه\u200cای از خودتان می\u200cگذارد که در PATH است، مانند ~/.local/bin."),

    # Errors a command ends with
    "unknown_command": "linecast: فرمان ناشناخته '{command}'",
    "did_you_mean": "منظورتان '{command}' بود؟",
    "run_help": "برای راهنمای استفاده، 'linecast --help' را اجرا کنید.",
    "place_not_found": "مکانی مطابق با «{query}» پیدا نشد.",
    "place_off_planet": ("«{query}» روی کرهٔ زمین نیست: عرض جغرافیایی از -90 تا 90 است و طول "
                         "جغرافیایی از -180 تا 180."),
    "search_failed": "جستجو ناموفق بود: {error}",
    "location_unknown": "تعیین مکان ممکن نشد.",
    "weather_unavailable": "دریافت داده\u200cهای هواشناسی ممکن نشد.",
    # "یا:" padded to the width of "استفاده:"
    "search_usage_flag": "استفاده: {prog} --location LAT,LNG",
    "search_usage_or": "     یا: linecast location set LAT,LNG",
    "search_usage": "استفاده: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: شیوهٔ سفر نامعتبر '{profile}' — یکی را برگزینید: {choices}",
    "maps_geocoder_unreachable": "maps: برای {flag} به هیچ سرویس مکان\u200cیابی دسترسی نشد",
    "radar_unknown_theme": "پوستهٔ رادار ناشناخته: «{theme}». پوسته\u200cها: {themes}.",
    "radar_unknown_layers": "لایهٔ رادار ناشناخته در «{layers}». لایه\u200cها: temp, wind.",
    "radar_unknown_layer": "لایهٔ رادار ناشناخته است. لایه\u200cها: radar, satellite.",
    "radar_unknown_source": "منبع رادار ناشناخته است. منبع\u200cها: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "جهت نیست: {text}",
    "sky_not_found": "در آسمان چیزی به نام {name} نیست",
    "sky_not_found_near": "در آسمان چیزی به نام {name} نیست؛ منظورتان {near} بود؟",
    "tides_no_station_matching": ("ایستگاهی مطابق با «{query}» پیدا نشد. برای فهرست نزدیک\u200cترین "
                                  "ایستگاه\u200cها، `linecast tides --nearby` را امتحان کنید."),
    "tides_location_unknown": "تعیین مکان برای یافتن ایستگاه جزر و مد ممکن نشد.",
    "tides_no_station": ("در فاصلهٔ ۱۰۰ مایل دریایی هیچ ایستگاه جزر و مدی نیست و مدل جهانی جزر "
                         "و مد هم اینجا را پوشش نمی\u200cدهد (دور از دریا؟)."),
    "tides_no_station_try": ("برای فهرست نزدیک\u200cترین ایستگاه\u200cها `linecast tides --nearby` را "
                             "امتحان کنید، یا `linecast tides --station <id or name>` را."),
    "tides_tidecheck_hint": ("برای پوشش ایستگاه\u200cهای بیشتر، LINECAST_TIDECHECK_KEY را تنظیم کنید "
                             "(رایگان در tidecheck.com)."),
    "tides_view_unavailable": ("{flag} برای {station} در دسترس نیست: این منبع پیش\u200cبینی تمام سال "
                               "را ندارد؛ --month را امتحان کنید"),
    "tides_nearest": "نزدیک\u200cترین ایستگاه\u200cهای جزر و مد:",
    "tides_more_stations": "… و {n} ایستگاه دیگر",
    "tides_station_hint": "برای دیدن یکی از آن\u200cها، از `linecast tides --station <id or name>` استفاده کنید.",
    "unit_km": "کیلومتر",
    "unit_mi": "مایل",
    "tidecheck_used": "TideCheck: امروز {used} از {limit} درخواست رایگان مصرف شده است (UTC)",
    "tidecheck_spent": ("TideCheck: هر {limit} درخواست رایگان امروز مصرف شده است (UTC)؛ تا "
                        "بازنشانی، فقط نتایج ذخیره\u200cشده"),
    "tidecheck_sent": "TideCheck: امروز {used} درخواست فرستاده شده است (UTC)",

    # doctor --help
    "doctor_description": ("نمایش محل نگهداری پرونده\u200cهای linecast، آنچه از پایانه می\u200cبیند و "
                           "ارائه\u200cدهندگانی که پاسخ می\u200cدهند"),
    "doctor_offline_help": "بدون آزمودن ارائه\u200cدهندگان",
    "doctor_json_help": "همین گزارش به صورت یک شیء JSON، برای گزارش اشکال",

    # The settings commands
    "setting_fixed": "ثابت",
    "setting_overridden": "{source} تنظیم ذخیره\u200cشده ({saved}) را نادیده می\u200cگیرد.",
    "setting_run_to_fix": "برای ثابت کردن آن، {commands} را اجرا کنید.",
    "setting_run_to_fix_one": "برای ثابت کردن یکی، {commands} را اجرا کنید.",
    "setting_run_auto_default": "برای بازگشت به پیش\u200cفرض، '{command}' را اجرا کنید.",
    "setting_run_auto_again": "برای پیروی دوباره از زبان، '{command}' را اجرا کنید.",
    "setting_run_auto_instead": "برای پیروی از زبان به\u200cجای آن، '{command}' را اجرا کنید.",
    "setting_help_show": "نمایش تنظیم کنونی {name} (پیش\u200cفرض)",
    "setting_help_auto_language": "پاک کردن تنظیم ذخیره\u200cشده و پیروی از زبان",
    "config_unsaved": "ذخیرهٔ تنظیمات در {path} ممکن نشد: {reason}",
    "config_unreadable": "خواندن آن ممکن نشد ({error})؛ آن را درست یا حذف کنید و دوباره امتحان کنید",
    "config_not_object": "شیء JSON در آن نیست؛ آن را درست یا حذف کنید و دوباره امتحان کنید",

    # linecast location
    "location_description": "نمایش یا تعیین مکانی ثابت که جای مکان\u200cیابی با IP را می\u200cگیرد",
    "location_help_set": "ذخیرهٔ مکانی ثابت",
    "location_help_place": "نام مکان یا 'lat,lng'",
    "location_help_auto": "پاک کردن مکان ثابت و استفاده از مکان\u200cیابی با IP",
    "location_help_search": "فهرست مکان\u200cهای مطابق با یک عبارت",
    "location_help_query": "بخشی از نام یک مکان",
    "location_auto_tag": "auto (مکان\u200cیابی با IP)",
    "location_run_auto": "برای بازگشت به مکان\u200cیابی با IP، 'linecast location auto' را اجرا کنید.",
    "location_set": "مکان روی {label} ({latlng}) تنظیم شد",
    "location_auto": "مکان روی auto (مکان\u200cیابی با IP) تنظیم شد",

    # linecast language
    "language_description": "نمایش یا تعیین زبان linecast",
    "language_help_action": ("نمایش زبان کنونی (پیش\u200cفرض)، ذخیرهٔ کد یک زبان، یا auto برای پیروی "
                             "از زبان پایانه"),
    "language_epilog": ("زبان\u200cها: {codes}؛ گونه\u200cهای منطقه\u200cای: {variants}. نام یک locale هم "
                        "پذیرفته می\u200cشود (zh-TW همان zh-Hant است و pt_BR همان pt)، و کد دوحرفی "
                        "دیگری برای ارائه\u200cدهندگانی که به آن زبان منتشر می\u200cکنند نگه داشته "
                        "می\u200cشود (مثلاً هشدارهای هند)، در حالی که باقی به انگلیسی می\u200cماند."),
    "language_invalid": "'{value}' کد زبان نیست؛ یکی از این\u200cها را برگزینید: {codes}",
    "language_unspoken": "linecast این زبان را ندارد؛ پس انگلیسی، مگر جایی که ارائه\u200cدهنده\u200cای آن را داشته باشد",
    "language_default": "پیش\u200cفرض",
    "language_pick": "برای انتخاب یکی از این\u200cها، 'linecast language <code>' را اجرا کنید:",
    "language_variants": "یا یک گونهٔ منطقه\u200cای:",
    "language_run_auto": "برای پیروی از زبان پایانه، 'linecast language auto' را اجرا کنید.",
    "language_set": "زبان روی {code} ({name}) تنظیم شد",
    "language_auto_locale": "زبان روی auto تنظیم شد ({code} {name}، از {source})",
    "language_auto_english": "زبان روی auto تنظیم شد (انگلیسی)",

    # linecast units
    "units_description": "نمایش یا تعیین واحدهای اندازه\u200cگیری دلخواه",
    "units_help_metric": "سلسیوس، km/h (در برخی زبان\u200cها m/s)، میلی\u200cمتر و متر در همه\u200cجا",
    "units_help_imperial": "فارنهایت، mph، اینچ و فوت در همه\u200cجا",
    "units_help_auto": "پاک کردن واحدهای ذخیره\u200cشده و استفاده از واحدهای کشور شما",
    "units_auto_unknown": "auto: کشور نامشخص، پس metric",
    "units_set_metric": "واحدها روی metric تنظیم شد (سلسیوس، km/h یا m/s، میلی\u200cمتر، متر)",
    "units_set_imperial": "واحدها روی imperial تنظیم شد (فارنهایت، mph، اینچ، فوت)",
    "units_auto": "واحدها روی auto تنظیم شد (metric؛ در ایالات متحده imperial)",

    # linecast wind
    "wind_description": "نمایش یا تعیین واحد سرعت باد در weather و radar",
    "wind_help_kmh": "کیلومتر بر ساعت، صرف\u200cنظر از واحدهای دیگر",
    "wind_help_ms": "متر بر ثانیه، صرف\u200cنظر از واحدهای دیگر",
    "wind_help_mph": "مایل بر ساعت، صرف\u200cنظر از واحدهای دیگر",
    "wind_help_kn": "گره، صرف\u200cنظر از واحدهای دیگر",
    "wind_help_auto": "پاک کردن واحد ذخیره\u200cشدهٔ باد و پیروی از واحدها و زبان",
    "wind_auto_tag": "auto: واحدهای {units}، {code}",
    "wind_set": "سرعت باد روی {unit} تنظیم شد",
    "wind_auto": "سرعت باد روی auto تنظیم شد (پیرو واحدها و زبان)",

    # linecast clock
    "clock_description": "نمایش یا تعیین شیوهٔ ساعت دلخواه (۱۲ ساعته یا ۲۴ ساعته)",
    "clock_help_12": "ساعت ۱۲ ساعته در همه\u200cجا",
    "clock_help_24": "ساعت ۲۴ ساعته در همه\u200cجا",
    "clock_help_auto": "پاک کردن ساعت ذخیره\u200cشده و استفاده از شیوهٔ کشور شما",
    "clock_value": "{n} ساعته",
    "clock_auto_unknown": "auto: کشور نامشخص، پس ۲۴ ساعته",
    "clock_set": "ساعت روی {n} ساعته تنظیم شد",
    "clock_auto": "ساعت روی auto تنظیم شد (پیرو کشور)",

    # linecast week
    "week_description": "نمایش یا تعیین نخستین روز هفته در نمای تقویم ماه",
    "week_help_monday": "آغاز هفته از دوشنبه در همه\u200cجا",
    "week_help_sunday": "آغاز هفته از یکشنبه در همه\u200cجا",
    "week_help_saturday": "آغاز هفته از شنبه در همه\u200cجا",
    "week_help_auto": "پاک کردن هفتهٔ ذخیره\u200cشده و استفاده از هفتهٔ کشور شما",
    "week_auto_unknown": "auto: کشور نامشخص، پس monday",
    "week_set": "آغاز هفته روی {week} تنظیم شد",
    "week_auto": "هفته روی auto تنظیم شد (پیرو کشور)",

    "dewpoint_description": "نمایش یا تعیین خط نقطهٔ شبنم در نمودار ساعتی",
    "dewpoint_help_off": "بدون خط نقطهٔ شبنم در نمودار ساعتی",
    "dewpoint_help_on": "خط کم\u200cرنگ نقطهٔ شبنم پشت منحنی دمای ساعتی",
    "dewpoint_help_auto": "پاک کردن تنظیم ذخیره\u200cشده (پیش\u200cفرض: off)",
    "dewpoint_set": "خط نقطهٔ شبنم روی {value} تنظیم شد",
    "dewpoint_auto": "خط نقطهٔ شبنم روی auto تنظیم شد (پیش\u200cفرض: off)",

    # linecast dates
    "dates_description": "نمایش یا تعیین تقویمی که تاریخ\u200cها با آن نوشته می\u200cشوند",
    "dates_help_gregorian": "تاریخ میلادی در همهٔ زبان\u200cها",
    "dates_help_solar_hijri": "تاریخ هجری خورشیدی، تقویم رسمی ایران، در همهٔ زبان\u200cها",
    "dates_auto_tag": "auto: solar-hijri با --lang fa، در غیر این صورت gregorian",
    "dates_set": "تاریخ\u200cها در همهٔ زبان\u200cها روی تقویم {choice} تنظیم شد",
    "dates_auto": "تاریخ\u200cها روی auto تنظیم شد (solar-hijri با --lang fa، در غیر این صورت gregorian)",

    # linecast digits
    "digits_description": "نمایش یا تعیین رقم\u200cهایی که عددها با آن نوشته می\u200cشوند",
    "digits_help_latin": "0-9 در همهٔ زبان\u200cها",
    "digits_help_native": "رقم\u200cهای خود زبان (در فارسی، ۰ تا ۹)؛ زبان\u200cهایی که رقم خود را ندارند تغییری نمی\u200cکنند",
    "digits_auto_tag": "auto: رقم\u200cهای خود زبان اگر داشته باشد، در غیر این صورت 0 تا 9",
    "digits_set_latin": "رقم\u200cها در همهٔ زبان\u200cها روی 0 تا 9 تنظیم شد",
    "digits_set_native": "رقم\u200cها روی رقم\u200cهای خود هر زبان تنظیم شد، هر جا که داشته باشد",
    "digits_auto": "رقم\u200cها روی auto تنظیم شد (رقم\u200cهای خود زبان اگر داشته باشد، در غیر این صورت 0 تا 9)",

    # linecast icons
    "icons_description": "نمایش یا تعیین مجموعهٔ نمادهای دلخواه",
    "icons_help_nerd": "نمادهای Nerd Font در همه\u200cجا (قلم شما باید Nerd Font باشد)",
    "icons_help_emoji": "ایموجی استاندارد در همه\u200cجا",
    "icons_help_plain": "یونیکد ساده در همه\u200cجا",
    "icons_help_auto": "پاک کردن نمادهای ذخیره\u200cشده و تشخیص از روی پایانه",
    "icons_detected": "از روی پایانه تشخیص داده شد؛ خروجی\u200cای که به pipe برود همیشه plain است.",
    "icons_set_nerd": "نمادها روی nerd تنظیم شد (نمادهای Nerd Font)",
    "icons_set_emoji": "نمادها روی emoji تنظیم شد (ایموجی استاندارد)",
    "icons_set_plain": "نمادها روی plain تنظیم شد (یونیکد ساده)",
    "icons_auto": "نمادها روی auto تنظیم شد (تشخیص از روی پایانه)",

    # linecast calendar.  The places by their Persian names (هاوایی،
    # پاگو پاگو، هاگاتنا، گوام); Umm al-Qura is ام\u200cالقری, as
    # HIJRI_SIGHTING_NOTE has it.
    "calendar_description": "نمایش یا تعیین تقویم سنتی نمای ماه",
    "calendar_help_chinese": "农历 — آغاز ماه\u200cها با ماه نو، به وقت UTC+8",
    "calendar_help_japanese": "旧暦 — همان قاعده\u200cها، به وقت UTC+9",
    "calendar_help_korean": "음력 — همان قاعده\u200cها، به وقت UTC+9",
    "calendar_help_vietnamese": "âm lịch — همان قاعده\u200cها، به وقت UTC+7",
    "calendar_help_thai": "จันทรคติไทย — محاسبهٔ Suriyayart، با วันพระ و جشن\u200cها",
    "calendar_help_hawaiian": "Kaulana Mahina — شب\u200cها از نخستین هلال دیدنی بر فراز هاوایی شمرده می\u200cشوند",
    "calendar_help_samoan": "ساموآی آمریکا — شب\u200cها از نخستین هلال دیدنی بر فراز پاگو پاگو شمرده می\u200cشوند",
    "calendar_help_chamorro": "گوام — شب\u200cها از نخستین هلال دیدنی بر فراز هاگاتنا شمرده می\u200cشوند",
    "calendar_help_refaluwasch": "ماریانای شمالی — همان شب\u200cها، با نام\u200cهای CHamoru و Refaluwasch در کنار هم",
    "calendar_help_islamic": ("ام\u200cالقری — تاریخ هجری قمری به قاعدهٔ رسمی عربستان سعودی، با رمضان، "
                              "عیدها و دیگر مناسبت\u200cها"),
    "calendar_help_hebrew": "عبری — تاریخ به تقویم ثابت، با روش هشانا، پسح و دیگر جشن\u200cها",
    "calendar_help_icelandic": ("Misseristal — هفته\u200cهای تابستان و زمستان در تقویم کهن ایسلندی، "
                                "ماه\u200cهایش از Harpa تا Einmánuður، و روزها و ماه\u200cهای قمری نام\u200cدارش"),
    "calendar_help_almanac": "Old Farmer's Almanac — باغبانی بر پایهٔ ماه و دوره\u200cهای سولونار",
    "calendar_help_none": "بدون سطرهای تقویم، صرف\u200cنظر از زبان",
    "calendar_help_auto": "پاک کردن تقویم ذخیره\u200cشده و پیروی از زبان",
    "calendar_natural": ("chinese با --lang zh، japanese با ja، korean با ko، vietnamese با vi، "
                         "thai با th، islamic با fa, ar یا ur، hebrew با he، icelandic با is؛ در غیر "
                         "این صورت none"),
    "calendar_set_none": "تقویم خاموش شد؛ پنل ماه فقط سطرهای گام ماه را نگه می\u200cدارد",
    "calendar_set_lunisolar": ("تقویم روی {choice} تنظیم شد: نمای ماه در همهٔ زبان\u200cها تاریخ "
                               "قمری، دورهٔ خورشیدی و جشن بعدی را نشان می\u200cدهد"),
    "calendar_set_hawaiian": ("تقویم روی {choice} تنظیم شد: نمای ماه در همهٔ زبان\u200cها نام هر شب "
                              "را نشان می\u200cدهد — pō mahina، anahulu و رهنمود آن"),
    "calendar_set_samoan": ("تقویم روی {choice} تنظیم شد: نمای ماه در همهٔ زبان\u200cها هر شب را به "
                            "تقویم قمری ساموآی آمریکا نام می\u200cبرد — از Masina Fou تا Masina Maunā"),
    "calendar_set_chamorro": ("تقویم روی {choice} تنظیم شد: نمای ماه در همهٔ زبان\u200cها هر شب را "
                              "به تقویم قمری گوام نام می\u200cبرد — از Sinahen Håcha تا Sinahi"),
    "calendar_set_refaluwasch": ("تقویم روی {choice} تنظیم شد: نمای ماه در همهٔ زبان\u200cها هر شب را "
                                 "به تقویم قمری ماریانای شمالی نام می\u200cبرد، نام CHamoru و در "
                                 "کنارش نام Refaluwasch"),
    "calendar_set_islamic": ("تقویم روی {choice} تنظیم شد: نمای ماه در همهٔ زبان\u200cها تاریخ هجری "
                             "قمری به تقویم ام\u200cالقری، ماه آینده و مناسبت بعدی را نشان می\u200cدهد"),
    "calendar_set_hebrew": ("تقویم روی {choice} تنظیم شد: نمای ماه در همهٔ زبان\u200cها تاریخ عبری، "
                            "ماه آینده و جشن بعدی را نشان می\u200cدهد"),
    "calendar_set_icelandic": ("تقویم روی {choice} تنظیم شد: نمای ماه در همهٔ زبان\u200cها هفتهٔ "
                               "تابستان یا زمستان، ماه، و روزها و ماه\u200cهای قمری نام\u200cدار تقویم "
                               "کهن ایسلندی را نشان می\u200cدهد"),
    "calendar_set_thai": ("تقویم روی {choice} تنظیم شد: نمای ماه در همهٔ زبان\u200cها تاریخ قمری، "
                          "วันพระ آینده و جشن بعدی را نشان می\u200cدهد"),
    "calendar_set_almanac": ("تقویم روی {choice} تنظیم شد: نمای ماه در همهٔ زبان\u200cها قاعدهٔ "
                             "باغبانی Old Farmer's Almanac و دوره\u200cهای سولونار روز را نشان می\u200cدهد"),
    "calendar_auto": ("تقویم روی auto تنظیم شد (chinese با --lang zh، japanese با ja، korean "
                      "با ko، vietnamese با vi، thai با th، islamic با fa, ar یا ur، hebrew با he، "
                      "icelandic با is؛ در غیر این صورت none)"),

    # linecast hours.  The prayers as PRAYERS names them (اذان صبح،
    # عشا) and the prayer times as Iran calls them, اوقات شرعی; the
    # zmanim transliterated; alot and tzeit by their sense, dawn and
    # nightfall; the Roman horae and vigiliae as hours and night watches.
    "hours_description": "نمایش یا تعیین نظام ساعتی که sunshine روز را با آن نشان می\u200cدهد",
    "hours_help_halachic": "زمانیم به روش گائون ویلنا: از طلوع تا غروب آفتاب در دوازده بخش، با نشانه\u200cهای روز",
    "hours_help_halachic_mga": ("زمانیم به روش ماگن آوراهام: از سپیده\u200cدم تا شامگاه، هفتاد و دو "
                                "دقیقه پیش از طلوع و پس از غروب"),
    "hours_help_roman": "دوازده ساعت در روز و چهار پاس در شب، به شیوهٔ رومی",
    "hours_help_japanese": "不定時法 — شش کوکوی روز و شش کوکوی شب، با ناقوس\u200cهای دورهٔ ادو",
    "hours_help_islamic": "اوقات شرعی، از اذان صبح تا عشا، به روش کشور، و روزه در ماه رمضان",
    "hours_help_islamic_hanafi": "همان، با وقت عصر در فقه حنفی",
    "hours_help_islamic_shafii": "همان، با وقت عصر در فقه شافعی",
    "hours_help_method": "روش {name}",
    "hours_help_swahili": ("وقت سواحیلی: saa 1 asubuhi یعنی ساعت هفت صبح، saa 1 usiku یعنی "
                           "ساعت هفت شب"),
    "hours_help_none": "بدون نظام ساعت، صرف\u200cنظر از زبان",
    "hours_help_auto": "پاک کردن نظام ساعت ذخیره\u200cشده و پیروی از زبان",
    "hours_natural": "swahili با --lang sw، وگرنه none",
    "hours_run_to_choose": "برای نشان دادن روز با یکی از آن\u200cها، {commands} را اجرا کنید.",
    "hours_run_auto": "برای پاک کردن این تنظیم، '{command}' را اجرا کنید.",
    "hours_set_none": "نظام ساعت خاموش شد؛ sunshine ساعت معمولی را نگه می\u200cدارد",
    "hours_set_halachic": ("نظام ساعت روی {choice} تنظیم شد: sunshine روز را با زمانیم به روش "
                           "گائون ویلنا نشان می\u200cدهد: دوازده ساعت از طلوع تا غروب آفتاب، و "
                           "نشانه\u200cهای روز از سپیده\u200cدم تا شامگاه"),
    "hours_set_halachic_mga": ("نظام ساعت روی {choice} تنظیم شد: sunshine روز را با زمانیم به روش "
                               "ماگن آوراهام نشان می\u200cدهد: دوازده ساعت از سپیده\u200cدم تا شامگاه، "
                               "هفتاد و دو دقیقه پیش از طلوع و پس از غروب آفتاب"),
    "hours_set_roman": ("نظام ساعت روی {choice} تنظیم شد: sunshine روز را با دوازده ساعت روز و "
                        "چهار پاس شب به شیوهٔ رومی نشان می\u200cدهد"),
    "hours_set_japanese": ("نظام ساعت روی {choice} تنظیم شد: sunshine روز را با شش کوکوی روز و "
                           "شش کوکوی شب، از 明六つ تا 暮六つ، همان\u200cگونه که ناقوس\u200cهای دورهٔ ادو "
                           "می\u200cنواختند، نشان می\u200cدهد"),
    "hours_set_islamic": ("نظام ساعت روی {choice} تنظیم شد: sunshine روز را با اوقات شرعی، از "
                          "اذان صبح تا عشا، به روش کشور، و روزهٔ ماه رمضان نشان می\u200cدهد"),
    "hours_set_swahili": ("نظام ساعت روی {choice} تنظیم شد: sunshine روز را با وقت سواحیلی "
                          "نشان می\u200cدهد: دوازده ساعت از شش صبح و دوازده ساعت از شش عصر؛ saa 1 "
                          "asubuhi یعنی ساعت هفت"),
    "hours_set_islamic_hanafi": ("نظام ساعت روی {choice} تنظیم شد: sunshine روز را با اوقات "
                                 "شرعی و وقت دیرتر عصر در فقه حنفی نشان می\u200cدهد"),
    "hours_set_islamic_shafii": ("نظام ساعت روی {choice} تنظیم شد: sunshine روز را با اوقات "
                                 "شرعی و وقت عصر در فقه شافعی نشان می\u200cدهد، صرف\u200cنظر از کشور"),
    "hours_set_method": ("نظام ساعت روی {choice} تنظیم شد: sunshine روز را با اوقات شرعی به روش "
                         "{name} نشان می\u200cدهد، صرف\u200cنظر از کشور"),
    "hours_auto": "نظام ساعت روی auto تنظیم شد (swahili با --lang sw، وگرنه none)",

    # linecast culture.  The culture's title follows "به سنت", where
    # any of SKY_CULTURES reads as it stands.
    "culture_description": ("نمایش یا تعیین فرهنگ آسمانی که فرمان sky می\u200cکشد: صورت\u200cهای فلکی و "
                            "نام ستارگان کدام فرهنگ را به کار می\u200cبرد"),
    "culture_help_none": "آسمان IAU، صرف\u200cنظر از زبان",
    "culture_help_auto": "پاک کردن فرهنگ ذخیره\u200cشده و پیروی از زبان",
    "culture_natural": "chinese با --lang zh؛ در غیر این صورت آسمان IAU",
    "culture_run_to_fix": ("برای ثابت کردن یکی، 'linecast culture NAME' را اجرا کنید؛ "
                           "'linecast culture --help' فهرستشان را نشان می\u200cدهد."),
    "culture_set_none": "فرهنگ آسمان خاموش شد؛ نمای آسمان صورت\u200cهای فلکی و نام\u200cهای IAU را نگه می\u200cدارد",
    "culture_set": ("فرهنگ آسمان روی {choice} تنظیم شد: نمای آسمان در همهٔ زبان\u200cها صورت\u200cهای فلکی و "
                    "نام ستارگان را به سنت {title} می\u200cکشد"),
    "culture_auto": "فرهنگ آسمان روی auto تنظیم شد (chinese با --lang zh؛ در غیر این صورت آسمان IAU)",
}


# linecast doctor.  Labels kept short; the values stay as they are.
DOCTOR = {
    "paths": "مسیرها",
    "terminal": "پایانه",
    "preferences": "ترجیحات",
    "environment": "محیط",
    "providers": "ارائه\u200cدهندگان",
    "version": "نسخه",
    "platform": "سکو",
    "install": "نصب",
    "settings": "تنظیمات",
    "cache": "حافظهٔ نهان",
    "map_tiles": "کاشی\u200cهای نقشه",
    "color": "رنگ",
    "size": "اندازه",
    "icons": "نمادها",
    "glyph_check": "آزمون نمادها",
    "glyph_width": "پهنای نمادها",
    "theme": "پوسته",
    "right_to_left": "راست به چپ",
    "script_check": "آزمون خط",
    "units": "واحدها",
    "wind": "باد",
    "clock": "ساعت",
    "dewpoint": "نقطهٔ شبنم",
    "week": "هفته",
    "dates": "تاریخ\u200cها",
    "digits": "رقم\u200cها",
    "location": "مکان",
    "language": "زبان",
    "calendar": "تقویم",
    "culture": "فرهنگ آسمان",
    "hours": "نظام ساعت",
    "install_temporary": "موقت (get.sh)؛ برای نگه\u200cداشتن: `pip install linecast`",
    "settings_exists": "موجود است؛ {keys}",
    "settings_ignored": "{name} (نادیده گرفته شد)",
    "settings_no_keys": "بدون کلید",
    "not_created": "هنوز ساخته نشده",
    "cache_exists": "موجود است؛ {count} پرونده، {size}",
    "more_than": "بیش از {count}",
    "cache_writable": "نوشتنی",
    "cache_not_writable": "نوشتنی نیست ({reason})",
    "map_tiles_size": "{size} از آن (سقف {cap}؛ با آغاز maps پاک\u200cسازی می\u200cشود)",
    "cache_legacy": "محل قدیمی\u200cتر؛ پس از حذف آن، ~/Library/Caches/linecast جایش را می\u200cگیرد",
    "size_unknown": "نامشخص (پایانه نیست)",
    "unset": "تنظیم\u200cنشده",
    "set": "تنظیم\u200cشده",
    "not_tty": "stdout یک tty نیست",
    "theme_classic": "پالت ثابت (--classic-colors)",
    "theme_probed": "پالت پایانه (از خود پایانه پرسیده شد)",
    "theme_not_tty": "پالت ثابت (پرسیده نشد: stdout یک tty نیست)",
    "theme_no_answer": "پالت ثابت (پایانه به پرسش پاسخ نداد)",
    "theme_tmux": "درون {name}؛ رساندن پالت پایانه به tmux 3.6 یا جدیدتر نیاز دارد",
    "icons_nerd": "nerd font (این پایانه نمادها را همراه دارد)",
    "icons_emoji": "emoji (پایانهٔ تعاملی؛ اگر قلم شما Nerd Font است، 'linecast icons nerd' را اجرا کنید)",
    "icons_plain_not_tty": "plain (stdout یک tty نیست)",
    "icons_plain_console": "plain (معلوم نیست این کنسول ایموجی بکشد؛ 'linecast icons' مجموعه\u200cای برمی\u200cگزیند)",
    "glyphs_measured": "پاسخ\u200cهای خود این پایانه",
    "glyphs_assumed": "فرضی؛ پایانه به پرسش پاسخ نداد",
    "bidi_off": "بدون مرتب\u200cسازی (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("پایانه (LINECAST_BIDI=terminal) هر تکه را مرتب می\u200cکند و حرف\u200cها را به "
                          "هم می\u200cچسباند؛ چیدمان با linecast است"),
    "bidi_terminal_known": "{terminal} هر تکه را مرتب می\u200cکند و حرف\u200cها را به هم می\u200cچسباند؛ چیدمان با linecast است",
    "bidi_misplaces": ("{terminal} آنچه را پس از متن راست\u200cبه\u200cچپ می\u200cآید بیش از حد به راست می\u200cکشد "
                       "و linecast نمی\u200cتواند آن را درست کند: برای فارسی، عربی یا عبری از پایانهٔ "
                       "دیگری استفاده کنید"),
    "bidi_reads_backwards": ("اگر فارسی، عربی یا عبری وارونه خوانده می\u200cشود، نمایش دوسویهٔ خود "
                             "پایانه خاموش است: LINECAST_BIDI=linecast را تنظیم کنید"),
    "bidi_linecast": ("linecast حرف\u200cها را مرتب می\u200cکند و به هم می\u200cچسباند و از پایانه می\u200cخواهد "
                      "آن\u200cها را همان\u200cگونه که فرستاده شده بکشد"),
    "bidi_tmux": "درون tmux این درخواست فقط با 'set -g allow-passthrough on' به پایانهٔ بیرونی می\u200cرسد",
    "tides_units": "جزر و مد {units} ({source})",
    # The Persian semicolon
    "joiner": "؛ ",
    "location_auto": "auto (مکان\u200cیابی با IP)",
    "nothing_set": "چیزی تنظیم نشده",
    "providers_skipped": "رد شد (--offline)",
}
