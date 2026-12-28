"""Amharic.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

The weather's words are those of the Ethiopian Meteorological
Institute's Amharic daily reports (ዝናብ, ደመና, የሙቀት መጠን, ቀላል,
መካከለኛ, ከፍተኛ, ትንበያ, "ሊኖር ይችላል") and of BBC Amharic's reporting
(በረዶ for snow, ጭጋግ and ጭጋጋማ for fog, ካፊያ for drizzle, ዶፍ for a
downpour, ደመናማ, "በአብዛኛው ፀሐያማ", "መብረቅ የቀላቀለ ዝናብ" for a
thunderstorm).  Snow is በረዶ, as the press writes it; ice turns up only
in "ሲያርፍ በረዶ የሚሆን ዝናብ", rain that turns to ice where it lands, and
frost is ውርጭ.  Where neither source has a word the file describes the
thing in the sources' words: showers are ጊዜያዊ ዝናብ, passing rain.

Each word is spelled one way throughout, the way BBC Amharic spells it
most often (ምሥራቅ, ዓመት, ፀሐይ, ሰዓት, ጠዋት, ንፋስ, ባህር, እድል, ጾም);
the weekdays and the months are CLDR's (እሑድ, ዓርብ; ጃንዋሪ, ፌብሩዋሪ).
Units are CLDR's short forms (ኪሜ/ሰ, ሚሜ, ሴሜ).

What a person tells the program (option help, the keys' legend) is in
the masculine singular imperative, and what the program tells a person
in the polite plural (ያሂዱ, ይሞክሩ, ይጫኑ), as Microsoft's Amharic style
guide sets it and MediaWiki's Amharic interface writes it.  A slot that
holds a name the file does not control (a place, a station, a flag)
stands free, after a colon or as a subject, so no prefix or suffix has
to attach to it.  Every precipitation noun is headed by a masculine
singular (ዝናብ, በረዶ, ካፊያ, ዶፍ), so the verbs need no classes.
"""


LANGUAGE_NAME = "አማርኛ"


SETTINGS = {
    # Ethiopic, so a map place with no Amharic name shows its local name
    # when that is written in Ethiopic, before the Latin
    "script": "ETHIOPIC",
    # Ethiopic has no capitals
    "capitals": False,
    # A duration in words, the noun singular after the number as Amharic
    # writes it ("11 ሰዓት 20 ደቂቃ"); CLDR's narrow units give hours and
    # seconds the same letter
    "duration": {"d": "{v} ቀን", "h": "{v} ሰዓት", "m": "{v} ደቂቃ", "s": "{v} ሰከንድ",
                 "join": " ", "pad": False},
}


# CLDR's abbreviations, which abbreviate Tuesday alone
DAY_NAMES = ["ሰኞ", "ማክሰ", "ረቡዕ", "ሐሙስ", "ዓርብ", "ቅዳሜ", "እሑድ"]


FULL_DAY_NAMES = ["ሰኞ", "ማክሰኞ", "ረቡዕ", "ሐሙስ", "ዓርብ", "ቅዳሜ", "እሑድ"]


# The Gregorian months as CLDR and BBC Amharic write them
MONTHS = ["ጃን", "ፌብ", "ማርች", "ኤፕሪ", "ሜይ", "ጁን",
          "ጁላይ", "ኦገስ", "ሴፕቴ", "ኦክቶ", "ኖቬም", "ዲሴም"]
FULL_MONTHS = ["ጃንዋሪ", "ፌብሩዋሪ", "ማርች", "ኤፕሪል", "ሜይ", "ጁን",
               "ጁላይ", "ኦገስት", "ሴፕቴምበር", "ኦክቶበር", "ኖቬምበር", "ዲሴምበር"]


# No Amharic source names the Solar Hijri months, so they keep the
# customary transliteration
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


# ሙሉ ጨረቃ is BBC Amharic's; the rest describe the phase.  ጨረቃ is
# feminine.  A crescent is ቀጭን, thin; the gibbous moon is the one near
# full, before it and after
MOON_PHASES = ["አዲስ ጨረቃ", "እያደገች ቀጭን ጨረቃ", "የመጀመሪያ ሩብ", "ሙሉ ልትሆን የቀረበች ጨረቃ",
               "ሙሉ ጨረቃ", "ከሙሉ የቀነሰች ጨረቃ", "የመጨረሻ ሩብ", "እየቀነሰች ቀጭን ጨረቃ"]


HELP = {
    "settings": "ቅንብሮች",
    "save_settings": "ለውጦችን አስቀምጥ",
    "unsaved": "አልተቀመጠም",
    "saved": "ተቀምጧል",
    "settings_saved": "እንደ ነባሪ ተቀምጧል።",
    "hint_colors": "ቀለሞች",
    "hint_mode": "ሁነታ",
    "hint_view": "እይታ ቀይር",
    "weather_views": "ትንበያ / ወር / ዓመት እይታ",
    "month_colors": "የሙቀት መጠን / ከአማካይ ያለው ልዩነት",
    "history_refresh": "የሰዓት በሰዓት ታሪኩን አድስ",
    "hint_help": "እርዳታ",
    "key_wheel": "ጎማ",
    "key_space": "space",
    "key_hover": "ጠቋሚ",
    "key_click": "ጠቅ",
    "key_drag": "ጎትት",
    "key_enter": "enter",
    "forecast": "ትንበያውን ቃኝ",
    "now": "ወደ አሁን ተመለስ",
    "alert": "ማስጠንቀቂያ አንብብ",
    "radar_hover": "ማስጠንቀቂያ፣ የሙቀት መጠንና ንፋስ አንብብ",
    "browser": "ማስጠንቀቂያውን በአሳሽ ክፈት",
    "refresh": "ትንበያውን አድስ",
    "time30": "ጊዜውን በ30 ደቂቃ አንቀሳቅስ",
    "time15": "ጊዜውን በ15 ደቂቃ አንቀሳቅስ",
    "year": "የቀን / የዓመት እይታ",
    "bar_colors": "የአምዶቹ ቀለሞች",
    "sun_times": "የፀሐይ መውጫና መግቢያ ሰዓት",
    "turn_moon": "ጨረቃን አዙር",
    "hide_text": "ጽሑፉን ደብቅ / አሳይ",
    "calendar": "የዲስክ / የቀን መቁጠሪያ እይታ",
    "months": "በአንድ ወር አንቀሳቅስ",
    "years": "በአንድ ዓመት አንቀሳቅስ",
    "days": "በአንድ ቀን አንቀሳቅስ",
    "ends": "መጀመሪያ / መጨረሻ",
    "tide_views": "የቀን / ወር / ዓመት / ምክንያቶች እይታ",
    "tide_views_no_year": "የቀን / ወር እይታ",
    "tide_times": "በዚያ ሰዓት ያለው ውሃ",
    "moon_times": "ደረጃና የመውጫ / መግቢያ ሰዓት",
    "day": "ቀኑን በዲስክ እይታ ክፈት",
    "look": "ዙሪያውን ተመልከት",
    "target": "ወደ ዒላማው ሂድ፤ ዳግመኛ፣ ወደሚወጣበት ሰዓት",
    "figures": "የህብረ ከዋክብት ቅርጾች / ስሞች",
    "cultures": "የሰማይ ባህሎች",
    "calendars": "ባህላዊ የቀን መቁጠሪያዎች",
    "play_time": "ጊዜውን አጫውት: በሰከንድ አንድ ሰዓት / ቀን / ሳምንት",
    "compass": "ወደ ሰሜን፣ ምሥራቅ፣ ደቡብ፣ ምዕራብ እና መካከላቸው ዙር",
    "zenith": "ቀጥታ ወደ ላይ ተመልከት",
    "moon": "ጨረቃ ከአድማስ በላይ ስትሆን ወደ እሷ ዙር",
    "frames": "ምስል በምስል ሂድ፤ ቁም",
    "play": "አጫውት / ቁም (ማቆም ወደ አሁን ይመልሳል)",
    "temperature": "የሙቀት መጠን ንብርብር",
    "wind": "የንፋስ ንብርብር",
    "alerts": "የማስጠንቀቂያ ንብርብር",
    "theme": "ገጽታ ምረጥ",
    "satellite": "ራዳር / ሳተላይት",
    "help_title": "ቁልፎች",
    "help_close": "esc ዝጋ",
    "help_pan": "አንቀሳቅስ",
    "help_hover": "ለይ",
    "help_zoom": "አጉላ",
    "help_search": "ፈልግ",
    "help_keys": "ይህ ዝርዝር",
    "help_quit": "ውጣ",
}


WEATHER = {
    "month_temperature": "የሰዓት በሰዓት የሙቀት መጠን",
    "month_departure": "ከ{span} የሰዓት አማካይ ያለው ልዩነት",
    "month_from_average": "ከአማካይ {value}",
    "month_at_average": "አማካይ",
    "month_estimate": "የቅርብ ጊዜ የሞዴል ግምት",
    "month_repeat": "የተደገመ ሰዓት: የሁለቱ ንባቦች አማካይ",
    "month_small": "ይህ እይታ ቢያንስ {cols} አምድና {rows} ረድፍ ይፈልጋል።",
    "month_loading": "የሰዓት በሰዓት ታሪክ በመጫን ላይ…",
    "month_unavailable": "የሰዓት በሰዓት ታሪክ አይገኝም።",
    "month_partial": "ከሰዓት በሰዓት ታሪኩ ከፊሉ አይገኝም።",
    "month_average": "አማካይ: ያው ሰዓት፣ በ7 ቀን ርቀት ውስጥ ያሉ ቀናት፣ ባለፉት 10 ዓመታት።",
    "month_rows": "አጭር ተርሚናል ላይ ሁለት ቀናት አንድ ረድፍ ይጋራሉ፤ ጠቋሚው ሁለቱንም ያነባል።",
    "month_missing": "የጎደሉ ሰዓታት ባዶ ይቀራሉ፤ የተደገሙ ሰዓታት አማካያቸው ይወሰዳል።",
    "month_extremes": "የቀኝ አምድ: በየረድፉ ዝቅተኛውና ከፍተኛው የሰዓት ንባብ።",
    "today": "ዛሬ",
    "today_short": "ዛሬ",
    # {day} is a weekday in full or a date: "የሰኞ ነው", "የ2026-11-20 ነው"
    "forecast_stale": "ይህ ትንበያ የ{day} ነው፤ አዲስ ትንበያ ማግኘት አልተቻለም።",
    "forecast_stale_at": "ይህ ትንበያ የ{day} ነው፤ {time} ላይ አዲስ ትንበያ ማግኘት አልተቻለም።",
    "forecast_fetching": "አዲስ ትንበያ በማምጣት ላይ…",
    "loading": "በመጫን ላይ",
    "alerts_unavailable": "ማስጠንቀቂያዎችን ማረጋገጥ አልተቻለም።",
    "alerts_stale": "ማስጠንቀቂያዎቹ የ{when} ናቸው፤ አዳዲሶችን ማረጋገጥ አልተቻለም።",
    "retry_run": "እንደገና ለመሞከር ዳግመኛ ያሂዱ።",
    "retry_key": "እንደገና ለመሞከር r ይጫኑ።",
    # A colon, so the source's own name takes no prefix
    "credit_forecast": "የአየር ሁኔታ መረጃ: {source}",
    "credit_alerts": "ማስጠንቀቂያዎች: {source}",
    "credit_current": "የአሁኑ ሁኔታ: {source}",
    "credit_observed": "{place} ({distance} ርቀት)፣ {time} ላይ የታየ",
    "metric_unit_sep": "\u00a0",
    # CLDR's short units
    "unit_kmh": "ኪሜ/ሰ",
    "unit_ms": "ሜ/ሴ",
    "unit_mph": "ማይል/ሰ",
    "unit_mm": "ሚሜ",
    "unit_km": "ኪሜ",
    "unit_mi": "ማይል",
    "unit_cm": "ሴሜ",
    "feels": "የሚሰማው",
    "wind": "ንፋስ",
    "gusts": "ኃይለኛ",
    "humidity": "እርጥበት",
    "chance": "{p} እድል",
    # {what} is snow, rain, or mixed_precip below: "የዝናብ እድል 40%"
    "chance_of": "የ{what} እድል {p}",
    "amount_between": "ከ{a} እስከ {b} {amount}",
    "amount_all_day": "ቀኑን ሙሉ {amount}",
    "cloud": "ደመና {p}",
    "heaviest_around": "ከፍተኛው {time} አካባቢ",
    "dew_pt": "የጤዛ ነጥብ",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    "precip_inch_prose": "{n}\u00a0ኢንች",
    "until": "እስከ {time}",
    "sentence_end": "።",
    "sentence_join": "። ",
    # Feels-like line.  ፀሐይ is feminine, so its verb is too
    "feels_humid": "እርጥበቱ ሙቀቱ የበለጠ እንዲሰማ እያደረገ ነው",
    "feels_sun": "ፀሐይዋ ሙቀቱ የበለጠ እንዲሰማ እያደረገች ነው",
    "feels_wind": "ንፋሱ አየሩ ቀዝቀዝ ብሎ እንዲሰማ እያደረገ ነው",
    "feels_dry": "ደረቁ አየር ቀዝቀዝ ብሎ እንዲሰማ እያደረገ ነው",
    "feels_wind_cold": "ንፋሱ ቅዝቃዜው የበለጠ እንዲሰማ እያደረገ ነው",
    "feels_dry_cold": "ደረቁ አየር ቅዝቃዜው የበለጠ እንዲሰማ እያደረገ ነው",
    # Comparative line.  The subject is the day's maximum, the Institute's
    # "ከፍተኛ የሙቀት መጠን"; the comparison carries its verb and takes ከ
    # before the reference day, which is ትናንትናው or ዛሬው
    "degrees": "{n}\u00a0ዲግሪ",
    "same_temp": "ከ{ref_day} ጋር ተቀራራቢ ይሆናል",
    "bit_warmer": "ከ{ref_day} በትንሹ ከፍ ይላል",
    "bit_cooler": "ከ{ref_day} በትንሹ ዝቅ ይላል",
    "warmer": "ከ{ref_day} ከፍ ይላል",
    "cooler": "ከ{ref_day} ዝቅ ይላል",
    "much_warmer": "ከ{ref_day} በእጅጉ ከፍ ይላል",
    "much_cooler": "ከ{ref_day} በእጅጉ ዝቅ ይላል",
    "warmer_by": "ከ{ref_day} በ{diff} ከፍ ይላል",
    "cooler_by": "ከ{ref_day} በ{diff} ዝቅ ይላል",
    "today_subj": "የዛሬው ከፍተኛ የሙቀት መጠን",
    "tomorrow_subj": "የነገው ከፍተኛ የሙቀት መጠን",
    "yesterday": "ትናንትናው",
    "today_ref": "ዛሬው",
    "will_be": "{subject} {comparison}",
    "will_be_then": "ከፍተኛው የሙቀት መጠን {comparison}",
    "high_up_to": "{time} የሙቀት መጠኑ እስከ {temp} ከፍ ይላል",
    "high_only_up_to": "{time} የሙቀት መጠኑ እስከ {temp} ብቻ ከፍ ይላል",
    # A rise or a fall in the highs, never "hot" or "cold": a rise to −25°
    # is still cold
    "highs_warmer": "{day} የሙቀት መጠኑ ከፍ ይላል",
    "highs_cooler": "{day} የሙቀት መጠኑ ዝቅ ይላል",
    "highs_much_warmer": "{day} የሙቀት መጠኑ በእጅጉ ከፍ ይላል",
    "highs_much_cooler": "{day} የሙቀት መጠኑ በእጅጉ ዝቅ ይላል",
    "highs_then_cooler": "{change}፤ {then} ደግሞ እንደገና ዝቅ ይላል",
    "highs_then_warmer": "{change}፤ {then} ደግሞ እንደገና ከፍ ይላል",
    # Precipitation line.  The verb comes last.  What falls now is said
    # to be falling, እየጣለ ነው; what has been named takes the definite
    # ({desc_def}: ዝናቡ, ቀላሉ ዝናብ, on the first word of the phrase).  The
    # hedges are the Institute's "ሊኖር ይችላል", may, for a chance and the
    # press's "ይጠበቃል", is expected, for likely; the turn is "ወደ …
    # ይቀየራል", and rain that only turns heavy "ይበረታል"
    "ending": "{desc_def} {time} ይቆማል",
    "continuing": "{desc_def} ቀኑን ሙሉ ይቀጥላል",
    "ending_becoming": "አሁን {desc} እየጣለ ነው፤ {peak_time} ወደ {peak} ተቀይሮ {time} ይቆማል",
    "continuing_becoming": "አሁን {desc} እየጣለ ነው፤ {peak_time} ወደ {peak} ተቀይሮ ቀኑን ሙሉ ይቀጥላል",
    "starting": "{desc} {time} ይጀምራል ተብሎ ይጠበቃል",
    "starting_becoming": ("{desc} {time} ይጀምራል ተብሎ ይጠበቃል፤ {peak_time} ደግሞ ወደ {peak} "
                          "ይቀየራል"),
    "starting_span": "{time} {desc} ይጠበቃል",
    "starting_span_becoming": "{time} {desc} ይጠበቃል፤ {peak_time} ደግሞ ወደ {peak} ይቀየራል",
    "starting_span_heavier": "{time} {desc} ይጠበቃል፤ {peak_time} ደግሞ ይበረታል",
    "starting_chance": "{time} {desc} ሊኖር ይችላል",
    "starting_chance_becoming": "{time} {desc} ሊኖር ይችላል፤ {peak_time} ደግሞ ወደ {peak} ሊቀየር ይችላል",
    "starting_sure": "{desc} {time} ይጀምራል",
    "starting_sure_becoming": "{desc} {time} ይጀምርና {peak_time} ወደ {peak} ይቀየራል",
    "continuing_night": "{desc_def} ሌሊቱን ሙሉ ይቀጥላል",
    "continuing_night_becoming": ("አሁን {desc} እየጣለ ነው፤ {peak_time} ወደ {peak} ተቀይሮ ሌሊቱን ሙሉ "
                                  "ይቀጥላል"),
    "ending_heavier": "አሁን {desc} እየጣለ ነው፤ {peak_time} በርትቶ {time} ይቆማል",
    "continuing_heavier": "አሁን {desc} እየጣለ ነው፤ {peak_time} በርትቶ ቀኑን ሙሉ ይቀጥላል",
    "continuing_night_heavier": "አሁን {desc} እየጣለ ነው፤ {peak_time} በርትቶ ሌሊቱን ሙሉ ይቀጥላል",
    "starting_heavier": "{desc} {time} ይጀምራል ተብሎ ይጠበቃል፤ {peak_time} ደግሞ ይበረታል",
    "starting_chance_heavier": "{time} {desc} ሊኖር ይችላል፤ {peak_time} ደግሞ ሊበረታ ይችላል",
    "starting_sure_heavier": "{desc} {time} ይጀምርና {peak_time} ይበረታል",
    # Whatever falls next, which need not be what fell before: "and at
    # that time there will be …", not "more of it"
    "more_later": "{time} ደግሞ {desc} ይኖራል",
    # Sure rain over a span of hours does not "start" across it
    "starting_sure_span": "{time} {desc} ይኖራል",
    "starting_ending": "{sentence}፤ {time} ይቆማል",
    # "4 ሴሜ ገደማ", standing where a sentence needs the amount alone
    "snow_about": "{amt} ገደማ",
    "snow_about_inch": "አንድ ኢንች ገደማ",
    "snow_under_inch": "ከአንድ ኢንች ያነሰ",
    # {time} is a deadline, from the "_by" forms: "እስከ ነገ ጠዋት ድረስ"
    "snow_by": "{time} {amount} በረዶ ይጥላል",
    "snow_first": "ከዚያ በፊት {amount} በረዶ ይጥላል",
    "snow_more_ending": "{sentence}፤ እስከዚያ ድረስ ተጨማሪ {amount} ይጥላል",
    "snow_more_by": "{sentence}፤ {time} ተጨማሪ {amount} ይጥላል",
    "snow_in_all": "{sentence}፤ በአጠቃላይ {amount} ይሆናል",
    # Fog: BBC Amharic's ጭጋግ
    "fog_ending": "ጭጋጉ {time} ይጠፋል",
    "fog_continuing": "ጭጋጉ ቀኑን ሙሉ ይቆያል",
    "fog_continuing_night": "ጭጋጉ ሌሊቱን ሙሉ ይቆያል",
    "fog_starting": "{time} ጭጋግ ይኖራል",
    "fog_starting_ending": "{time} ጭጋግ ይኖራል፤ {end} ይጠፋል",
    "shortly": "ብዙም ሳይቆይ",
    "in_about_an_hour": "ከአንድ ሰዓት ገደማ በኋላ",
    "in_a_couple_hours": "ከሁለት ሦስት ሰዓት በኋላ",
    # The hour is Ethiopian time with the part of the day before it, as
    # the press writes it (_timefmt): "ከቀኑ 9 ሰዓት አካባቢ"
    "around": "{time} አካባቢ",
    "around_noon": "እኩለ ቀን አካባቢ",
    # Tomorrow's hours and a span of hours, for rain and snow: "ነገ
    # ከጠዋቱ 1 ሰዓት እስከ ጠዋቱ 4 ሰዓት".  The hour a span starts on carries
    # its own "ከ", and so must noon and midnight there
    "around_tomorrow": "ነገ {time} አካባቢ",
    "span_hours": "{start} እስከ {end}",
    "span_hours_tomorrow": "ነገ {start} እስከ {end}",
    # From the small hours into the morning: the Ethiopian day turns at
    # dawn, so the start is tonight's and only the end is tomorrow's
    "span_hours_overnight": "ዛሬ {start} እስከ ነገ {end}",
    "noon": "እኩለ ቀን",
    "midnight": "እኩለ ሌሊት",
    "noon_from": "ከእኩለ ቀን",
    "midnight_from": "ከእኩለ ሌሊት",
    "same_time": "በዚያው ጊዜ",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "እስከዚያ ድረስ",
    "same_part_later": "ቆየት ብሎ",
    "overnight": "በሌሊት",
    "early_tomorrow_morning": "ነገ ማለዳ",
    "tomorrow_morning": "ነገ ጠዋት",
    "tomorrow_afternoon": "ነገ ከሰዓት በኋላ",
    "tomorrow_evening": "ነገ ምሽት",
    "on_day": "{day}",
    "then_early_morning": "በማለዳ",
    "then_morning": "ጠዋት ላይ",
    "then_later_morning": "ረፋድ ላይ",
    "then_afternoon": "ከሰዓት በኋላ",
    "then_later_afternoon": "አመሻሽ ላይ",
    "then_evening": "ምሽት ላይ",
    "then_later_evening": "ምሽቱ ሲገፋ",
    "this_morning": "ዛሬ ጠዋት",
    "this_afternoon": "ዛሬ ከሰዓት በኋላ",
    "this_evening": "ዛሬ ምሽት",
    "tonight": "ዛሬ ሌሊት",
    # The snow total's deadline
    "this_morning_by": "እስከ ዛሬ ጠዋት ድረስ",
    "this_afternoon_by": "እስከ ዛሬ ከሰዓት በኋላ ድረስ",
    "this_evening_by": "እስከ ዛሬ ምሽት ድረስ",
    "tonight_by": "እስከ ዛሬ ሌሊት ድረስ",
    "tomorrow_morning_by": "እስከ ነገ ጠዋት ድረስ",
    "tomorrow_afternoon_by": "እስከ ነገ ከሰዓት በኋላ ድረስ",
    "tomorrow_evening_by": "እስከ ነገ ምሽት ድረስ",
    # The sky, the week, the wind, the cold, the heat
    "sky_clearing": "ሰማዩ {time} ይጠራል",
    "sky_clouding": "{time} ሰማዩ በደመና ይሸፈናል",
    "on_full_day": "{day}",
    "rain_next_chance": "{time} {desc} ሊኖር ይችላል",
    "rain_next_likely": "{time} {desc} ይጠበቃል",
    "rain_next": "{time} {desc} ይኖራል",
    "on_two_days": "{first} እና {second}",
    "from_day_to_day": "ከ{first} እስከ {last}",
    "rain_run_heaviest": "{sentence}፤ በተለይ {day} ይበረታል",
    "tomorrow_and_day": "ነገ እና {second}",
    "from_tomorrow_to_day": "ከነገ እስከ {last}",
    "on_tomorrow": "ነገ",
    "rain_run_with": "{sentence}፤ {day} ደግሞ {with} ይኖራል",
    "rain_run_then": "{sentence}፤ ከዚያም {day} {with} ይኖራል",
    "rain_run_heaviest_with": "{sentence}፤ በተለይ {day} ይበረታል፣ {with}ም ይኖራል",
    # The gust clause names the wind, so it never seems to be the rain
    "gusts_to": "{time} እስከ {speed} የሚደርስ ኃይለኛ ንፋስ ይኖራል",
    "with_gusts": "{sentence}፤ እስከ {speed} የሚደርስ ኃይለኛ ንፋስም ይኖራል",
    # Frost, ውርጭ, which is right under °F and °C alike
    "freeze_tonight": "{time} ውርጭ ይኖራል፤ የሙቀት መጠኑ እስከ {temp} ይወርዳል",
    "freeze_light": "{time} ውርጭ ይኖራል",
    "feels_ahead_hot": "{time} ሙቀቱ እስከ {temp} ድረስ ይሰማል",
    "feels_ahead_hot_humid": "{time} እርጥበቱ ሙቀቱ እስከ {temp} ድረስ እንዲሰማ ያደርጋል",
    "feels_ahead_hot_sun": "{time} ፀሐይዋ ሙቀቱ እስከ {temp} ድረስ እንዲሰማ ታደርጋለች",
    "feels_ahead_cold": "{time} ቅዝቃዜው እስከ {temp} ድረስ ይሰማል",
    "feels_ahead_cold_wind": "{time} ንፋሱ ቅዝቃዜው እስከ {temp} ድረስ እንዲሰማ ያደርጋል",
    # Past precip, with the Institute's verb for what was measured
    "past_precip": "ባለፉት 24 ሰዓታት ውስጥ {amt} {ptype} ተመዝግቧል",
    "snow": "በረዶ",
    "rain": "ዝናብ",
    "mixed_precip": "ዝናብና በረዶ",
    # Daily precip types
    "Snow": "በረዶ",
    "Rain": "ዝናብ",
    "Mix": "ቅልቅል",
    "alert_unnamed": "ያልታወቀ",
    # Alert modal hints
    "q_to_close": "ለመዝጋት q",
    "o_to_open": "በአሳሽ ለመክፈት o",
    "scroll": "ሸብልል",
    "space_to_now": "ወደ አሁን ለመመለስ space",
    # Historical comparison
    "hist_near_avg": "ከአማካይ ጋር ተቀራራቢ",
    "hist_above_avg": "ከአማካይ {diff} በላይ",
    "hist_below_avg": "ከአማካይ {diff} በታች",
    "avg": "አማካይ",
    "of_water": "{amt} ውሃ",
}


# The sky's states: ደመናማ, "በከፊል" and "በአብዛኛው" as BBC Amharic writes
# them.  Fog is ጭጋግ; rime fog is fog that brings frost.  Drizzle is
# ካፊያ; a heavy shower is ዶፍ, a downpour, as BBC Amharic has it; other
# showers are ጊዜያዊ ዝናብ, passing rain.  Snow is በረዶ; snow grains are
# fine snow; freezing rain is rain that turns to ice where it lands.  A
# thunderstorm is BBC Amharic's "መብረቅ የቀላቀለ ዝናብ", rain mixed with
# lightning.
CONDITIONS = {
    0: "ጥርት ያለ ሰማይ", 1: "በአብዛኛው ጥርት ያለ ሰማይ", 2: "በከፊል ደመናማ", 3: "ሙሉ በሙሉ ደመናማ",
    45: "ጭጋግ", 48: "ውርጭ የሚያስከትል ጭጋግ",
    51: "ቀላል ካፊያ", 53: "ካፊያ", 55: "ጠንከር ያለ ካፊያ",
    56: "ሲያርፍ በረዶ የሚሆን ካፊያ", 57: "ሲያርፍ በረዶ የሚሆን ካፊያ",
    61: "ቀላል ዝናብ", 63: "ዝናብ", 65: "ከባድ ዝናብ",
    66: "ሲያርፍ በረዶ የሚሆን ዝናብ", 67: "ሲያርፍ በረዶ የሚሆን ዝናብ",
    71: "ቀላል በረዶ", 73: "በረዶ", 75: "ከባድ በረዶ", 77: "ደቃቅ በረዶ",
    80: "ቀላል ጊዜያዊ ዝናብ", 81: "ጊዜያዊ ዝናብ", 82: "ዶፍ",
    85: "ጊዜያዊ በረዶ", 86: "ከባድ ጊዜያዊ በረዶ",
    95: "መብረቅ የቀላቀለ ዝናብ", 96: "መብረቅ የቀላቀለ ዝናብ", 99: "መብረቅ የቀላቀለ ዝናብ",
    "mostly_cloudy": "በአብዛኛው ደመናማ",
}


# Every noun phrase here is headed by a masculine singular noun, so a verb
# after it takes one form
PRECIP = {
    51: "ቀላል ካፊያ", 53: "ካፊያ", 55: "ጠንከር ያለ ካፊያ",
    56: "ሲያርፍ በረዶ የሚሆን ካፊያ", 57: "ሲያርፍ በረዶ የሚሆን ካፊያ",
    61: "ቀላል ዝናብ", 63: "ዝናብ", 65: "ከባድ ዝናብ",
    66: "ሲያርፍ በረዶ የሚሆን ዝናብ", 67: "ሲያርፍ በረዶ የሚሆን ዝናብ",
    71: "ቀላል በረዶ", 73: "በረዶ", 75: "ከባድ በረዶ", 77: "ደቃቅ በረዶ",
    80: "ቀላል ጊዜያዊ ዝናብ", 81: "ጊዜያዊ ዝናብ", 82: "ዶፍ",
    85: "ጊዜያዊ በረዶ", 86: "ከባድ ጊዜያዊ በረዶ",
    95: "መብረቅ የቀላቀለ ዝናብ", 96: "መብረቅ የቀላቀለ ዝናብ", 99: "መብረቅ የቀላቀለ ዝናብ",
}


# The same with the definite article, which Amharic puts on the first
# word of the phrase: the adjective, or the relative verb
PRECIP_DEFINITES = {
    51: "ቀላሉ ካፊያ", 53: "ካፊያው", 55: "ጠንከር ያለው ካፊያ",
    56: "ሲያርፍ በረዶ የሚሆነው ካፊያ", 57: "ሲያርፍ በረዶ የሚሆነው ካፊያ",
    61: "ቀላሉ ዝናብ", 63: "ዝናቡ", 65: "ከባዱ ዝናብ",
    66: "ሲያርፍ በረዶ የሚሆነው ዝናብ", 67: "ሲያርፍ በረዶ የሚሆነው ዝናብ",
    71: "ቀላሉ በረዶ", 73: "በረዶው", 75: "ከባዱ በረዶ", 77: "ደቃቁ በረዶ",
    80: "ቀላሉ ጊዜያዊ ዝናብ", 81: "ጊዜያዊው ዝናብ", 82: "ዶፉ",
    85: "ጊዜያዊው በረዶ", 86: "ከባዱ ጊዜያዊ በረዶ",
    95: "መብረቅ የቀላቀለው ዝናብ", 96: "መብረቅ የቀላቀለው ዝናብ", 99: "መብረቅ የቀላቀለው ዝናብ",
}


# The weekday in full in the prose; it stands alone for "on": "ቅዳሜ"
ON_DAY = {0: "ሰኞ", 1: "ማክሰኞ", 2: "ረቡዕ", 3: "ሐሙስ", 4: "ዓርብ", 5: "ቅዳሜ", 6: "እሑድ"}


LOCATIONS = {
    "locations": "ቦታዎች",
    "add": "ቦታ ጨምር",
    "clear": "የቅርብ ጊዜ ቦታዎችን አጽዳ",
    "loading": "{name} በመጫን ላይ…",
    "failed": "የአየር ሁኔታውን መጫን አልተቻለም: {name}። እባክዎ እንደገና ይሞክሩ።",
    "save": "እንደ ነባሪ አስቀምጥ: {name}",
    "saved": "{name} ለሁሉም እይታዎች ነባሪ ቦታ ሆኖ ተቀምጧል።",
    "save_failed": "ነባሪውን ቦታ ማስቀመጥ አልተቻለም። እባክዎ እንደገና ይሞክሩ።",
    "place_failed": "መጫን አልተቻለም: {name}። እባክዎ እንደገና ይሞክሩ።",
}


RADAR = {
    "loading": "በመጫን ላይ…",
    "hint": ("space አጫውት/ቁም · ←→ ደረጃ · +/- አጉላ · ጎትት / wasd · 1 ሙቀት · 2 ንፋስ · c ገጽታ · "
             "v ሳተላይት · q ውጣ"),
    "theme": "ገጽታ",
    "now": "አሁን",
    # The place first, so no prefix has to attach to its name
    "near": "{name}፣ {dist} {unit} ወደ {dir}",
    "unit_km": "ኪሜ",
    "unit_mi": "ማይል",
    # The Institute's words for the points; no Amharic source abbreviates
    # them, so they are written whole, and a hyphen joins the two words of
    # an intermediate point, since the list is split on spaces
    "compass": "ሰሜን ሰሜን-ምሥራቅ ምሥራቅ ደቡብ-ምሥራቅ ደቡብ ደቡብ-ምዕራብ ምዕራብ ሰሜን-ምዕራብ",
    "forecast": "ትንበያ",
    "echo_pct": "{pct}% ነፀብራቅ",
    "cloud_pct": "{pct}% ደመና",
    "water": "ውሃ",
    "radar_unavailable": "ራዳር አይገኝም ({err})",
    "credit_model": "የዝናብ ሞዴል: {source} (እዚህ ራዳር የለም)",
    "no_frames": "የራዳር ምስሎች የሉም",
}


MAPS = {
    # CLDR's short units
    "unit_m": "ሜ",
    "unit_km": "ኪሜ",
    "unit_ft": "ጫማ",
    "unit_mi": "ማይል",
    "hint": "wasd · v እይታ · / ፈልግ · ? እርዳታ",
    "hint_route": "r አቅጣጫ · n አጽዳ",
    "credit_terrain": "የመሬት ገጽታ: {source}",
    "credit_lights": "መብራቶች: {source}",
    "credit_clouds": "ደመናዎች: {source}",
    "credit_lake_depths": "የሐይቅ ጥልቀት: {source}",
    "credit_directions": "አቅጣጫ: {source}",
    "unavailable": "የመሬት ገጽታ አይገኝም ({err})",
    "streets_unavailable": "የመንገድ ካርታዎች አይገኙም ({err})",
    "offline": "ካርታ የለም",
    "mode_terrain": "የመሬት ገጽታ",
    "mode_street": "መንገድ",
    "sun_over": "ፀሐይ በአናት: {place}",
    "search_prompt": "ቦታ ፈልግ",
    "search_dest_prompt": "መድረሻ ፈልግ",
    "search_origin_prompt": "መነሻ ፈልግ",
    "search_hint": "↑↓ ምረጥ · enter ሂድ · esc ዝጋ",
    "search_none": "ምንም አልተገኘም",
    "search_error": "ፍለጋ አይገኝም",
    "dir_wait": "መንገድ በመፈለግ ላይ…",
    "dir_none": "መንገድ የለም",
    "dir_unavailable": "አቅጣጫ አይገኝም",
    "profile_car": "በመኪና",
    "profile_bike": "በብስክሌት",
    "profile_foot": "በእግር",
    "dir_from": "መነሻ",
    "dir_to": "መድረሻ",
    # Beside the mode: "ጉዞ በመኪና", travel by car
    "dir_mode": "ጉዞ",
    "steps_hint": "↑↓ ደረጃ · esc ዝጋ",
    "help_zoom_pointer": "ጠቋሚው ላይ አጉላ",
    "help_reset": "ወደ መጀመሪያው ተመለስ",
    "help_view": "መንገድ · የመሬት ገጽታ",
    "help_labels": "ስሞችና መስመሮች",
    "help_sky": "የቀን ብርሃን · ደመናዎች",
    "sky_daylight": "የቀን ብርሃን",
    "sky_clouds": "ደመናዎች",
    "help_spin": "ሉሉን አሽከርክር",
    "help_directions": "አቅጣጫ",
    "help_origin": "መነሻ ምረጥ",
    "help_profile": "የጉዞ ዘዴ",
    "poi_airport": "አውሮፕላን ማረፊያ",
    "poi_peak": "የተራራ ጫፍ",
    "poi_station": "ጣቢያ",
    "poi_hospital": "ሆስፒታል",
    "poi_civic": "ሕዝባዊ ተቋም · ትምህርት ቤት",
    "poi_lodging": "ማረፊያ",
    "poi_notable": "ሙዚየም · መስህብ",
    "poi_worship": "የአምልኮ ቦታ",
    "poi_ferry": "ጀልባ · ወደብ",
    "poi_other": "ቦታ",
    "poi_capital": "ዋና ከተማ",
    "hov_motorway": "የፍጥነት መንገድ",
    "hov_ramp": "መግቢያ መንገድ",
    "hov_trunk": "ዋና መንገድ",
    "hov_primary": "አንደኛ ደረጃ መንገድ",
    "hov_secondary": "ሁለተኛ ደረጃ መንገድ",
    "hov_minor": "ጎዳና",
    "hov_service": "የአገልግሎት መንገድ",
    "hov_path": "የእግር መንገድ",
    "hov_rail": "የባቡር ሃዲድ",
    "hov_transit": "የትራንስፖርት መስመር",
    "hov_ferry": "ጀልባ",
    "hov_river": "ወንዝ",
    "hov_stream": "ጅረት",
    "hov_runway": "ማኮብኮቢያ",
    "hov_taxiway": "የአውሮፕላን መተላለፊያ",
    "hov_border": "ድንበር",
    "hov_coast": "የባህር ዳርቻ",
    "hov_water": "ውሃ",
    "hov_park": "ፓርክ",
    "hov_building": "ህንፃ",
    "hov_urban": "የተገነባ አካባቢ",
}


# The tide is ማዕበል, and a wave ሞገድ; high and low water are ከፍተኛ and
# ዝቅተኛ, high and low
TIDES = {
    "space_to_now": "ወደ አሁን ለመመለስ space",
    "waves": "ሞገድ",
    "swell": "የሩቅ ሞገድ",
    "water": "ውሃ",
    "tide_model": "Open-Meteo የማዕበል ሞዴል",
    "model_point": "የማዕበል ሞዴል",
    "station_id": "ጣቢያ {id}",
    "loading": "በመጫን ላይ",
    "no_tides": "የማዕበል ትንበያ የለም: {name}።",
    "load_failed": "ማዕበሉን መጫን አልተቻለም: {name}። እባክዎ እንደገና ይሞክሩ።",
    "high": "ከፍተኛ",
    "low": "ዝቅተኛ",
    "no_data": "የማዕበል መረጃ የለም",
    "flood_stage": "የጎርፍ ደረጃ",
    "highest_on": "ከፍተኛው {h} ({date})",
    "predicted": "የተተነበየ",
    "measured": "የተለካ",
    "modeled": "በሞዴል የተሰላ",
    "makeup_headline": "እዚህ ማዕበሉን የሚያንቀሳቅሰው",
    "makeup_twice": "በቀን ሁለት ጊዜ",
    "makeup_once": "በቀን አንድ ጊዜ",
    "makeup_moon": "ጨረቃ",
    "makeup_sun": "ፀሐይ",
    "makeup_distance": "የጨረቃ ርቀት",
    # Declination said plainly: how far from the equator, የምድር ወገብ
    "makeup_moon_tilt": "የጨረቃ ከምድር ወገብ መራቅ",
    "makeup_sun_tilt": "የፀሐይ ከምድር ወገብ መራቅ",
    "makeup_key_size": "እያንዳንዱ ከፍታ ከዚያ ምክንያት የሚመጣው የዝቅተኛ-ከፍተኛ ልዩነት ግማሽ ነው።",
    "makeup_key_gain": "× በንድፈ ሃሳባዊ ውቅያኖስ ውስጥ ካለው ተመሳሳይ ድርሻ ጋር ያነፃፅረዋል።",
    "makeup_key_sea": "የባህሩ ቅርጽና ጥልቀት እዚህ ምን ያህል እንደሚያድግ ይቀይራሉ።",
    "makeup_key_phases": "አዲስ፣ ሙሉ ጨረቃ",
    # ቅ for ቅርብ, near
    "makeup_mark_near": "ቅ",
    "makeup_key_near": "ጨረቃ በቅርብ",
    "makeup_key_far": "በጣም ሰሜን፣ ደቡብ",
    "makeup_key_equator": "በምድር ወገብ ላይ",
}


SUNSHINE = {
    "today": "ዛሬ",
    "in_day": "ከ{n} ቀን በኋላ",
    "in_days": "ከ{n} ቀን በኋላ",
    "day_ago": "ከ{n} ቀን በፊት",
    "days_ago": "ከ{n} ቀን በፊት",
    "sky_night": "ሌሊት",
    # ድንግዝግዝ, twilight
    "sky_astronomical": "የሥነ ፈለክ ድንግዝግዝ",
    "sky_nautical": "የባህር ድንግዝግዝ",
    "sky_civil": "የሲቪል ድንግዝግዝ",
    "sky_day": "የቀን ብርሃን",
    "midnight_sun": "የእኩለ ሌሊት ፀሐይ",
    "polar_night": "የዋልታ ሌሊት",
    "solar_noon": "የፀሐይ እኩለ ቀን",
    "sunrise": "የፀሐይ መውጫ",
    "sunset": "የፀሐይ መግቢያ",
}


HOURS = {"night": "ሌሊት", "in_time": "ከ{dur} በኋላ", "koku": "1 koku", "fast": "ጾም",
         "midnight": "እኩለ ሌሊት", "iftar": "ኢፍጣር",
         "candles": "ሻማዎች", "candle_lighting": "ሻማ ማብራት"}


# The koku by the strokes of their bell, "የንጋት ስድስት ደወል": a number
# after the time of day alone ("የጠዋቱ አምስት") would read as an hour of
# Ethiopian time.  In full with the hour of the animal, as ZODIAC names
# them.
EDO_HOURS = {
    # 明六つ
    "ake_mutsu": "የንጋት ስድስት ደወል",
    "ake_mutsu_full": "የንጋት ስድስት ደወል፣ የጥንቸል ሰዓት",
    # 朝五つ
    "asa_itsutsu": "የጠዋት አምስት ደወል",
    "asa_itsutsu_full": "የጠዋት አምስት ደወል፣ የዘንዶ ሰዓት",
    # 朝四つ
    "asa_yotsu": "የጠዋት አራት ደወል",
    "asa_yotsu_full": "የጠዋት አራት ደወል፣ የእባብ ሰዓት",
    # 昼九つ
    "hiru_kokonotsu": "የቀትር ዘጠኝ ደወል",
    "hiru_kokonotsu_full": "የቀትር ዘጠኝ ደወል፣ የፈረስ ሰዓት",
    # 昼八つ
    "hiru_yatsu": "የቀን ስምንት ደወል",
    "hiru_yatsu_full": "የቀን ስምንት ደወል፣ የፍየል ሰዓት",
    # 夕七つ
    "yuu_nanatsu": "የአመሻሽ ሰባት ደወል",
    "yuu_nanatsu_full": "የአመሻሽ ሰባት ደወል፣ የዝንጀሮ ሰዓት",
    # 暮六つ
    "kure_mutsu": "የምሽት ስድስት ደወል",
    "kure_mutsu_full": "የምሽት ስድስት ደወል፣ የዶሮ ሰዓት",
    # 夜五つ
    "yoru_itsutsu": "የሌሊት አምስት ደወል",
    "yoru_itsutsu_full": "የሌሊት አምስት ደወል፣ የውሻ ሰዓት",
    # 夜四つ
    "yoru_yotsu": "የሌሊት አራት ደወል",
    "yoru_yotsu_full": "የሌሊት አራት ደወል፣ የአሳማ ሰዓት",
    # 夜九つ
    "yoru_kokonotsu": "የእኩለ ሌሊት ዘጠኝ ደወል",
    "yoru_kokonotsu_full": "የእኩለ ሌሊት ዘጠኝ ደወል፣ የአይጥ ሰዓት",
    # 夜八つ
    "yoru_yatsu": "የሌሊት ስምንት ደወል",
    "yoru_yatsu_full": "የሌሊት ስምንት ደወል፣ የበሬ ሰዓት",
    # 暁七つ
    "akatsuki_nanatsu": "የወገግታ ሰባት ደወል",
    "akatsuki_nanatsu_full": "የወገግታ ሰባት ደወል፣ የነብር ሰዓት",
}


MOON = {
    "illuminated": "{pct}% የበራ",
    "age": "ቀን {age} / {total}",
    "lunar_age": "የጨረቃ እድሜ {age} ቀን",
    "up_now": "አሁን ከአድማስ በላይ",
    "above_horizon": "ከአድማስ {alt}° በላይ",
    "below_horizon": "ከአድማስ በታች",
    "moonrise": "የጨረቃ መውጫ",
    "moonset": "የጨረቃ መግቢያ",
    "in_days": "ከ{days} ቀን በኋላ",
    "begins_at_sunset": "ፀሐይ ስትጠልቅ ይጀምራል",
    "in_time": "ከ{dur} በኋላ",
    "year_day": "ቀን {n} / {total}",
    "week_of_summer": "የበጋ {n}ኛ ሳምንት",
    "week_of_winter": "የክረምት {n}ኛ ሳምንት",
    # The almanac's halves of the month, worded apart from the phases
    # (እያደገች, እየቀነሰች), so the panel does not say a phase twice
    "light_of_moon": "የጨረቃ ብርሃን ወቅት",
    "dark_of_moon": "የጨረቃ ጨለማ ወቅት",
    "good_for": "ተስማሚ: {things}",
    "hold_off": "አይመከርም: {things}",
    "light_good": "ከመሬት በላይ የሚያፈሩ ሰብሎችን መዝራት፣ ማዳቀል፣ ችግኝ መትከል",
    "light_hold": "ሥራ ሥሮች",
    "dark_good": "ሥራ ሥሮች፣ መግረዝ፣ አረም ማረም",
    "dark_hold": "ከመሬት በላይ የሚያፈሩ ሰብሎችን መዝራት",
    "solunar_major": "ዋና የሶሉናር ጊዜ",
    "solunar_minor": "ንዑስ",
    # No Amharic source names the equinoxes and solstices, so these say
    # what they are: equal day and night, the longest day, the shortest.
    # No season names: Ethiopia's ፀደይ is September to November, so
    # "spring" would point to the wrong equinox.  The solstices follow
    # the hemisphere, as the keys do there
    "spring_equinox": "እኩል ቀንና ሌሊት",
    "summer_solstice": "ረጅሙ ቀን",
    "autumn_equinox": "እኩል ቀንና ሌሊት",
    "winter_solstice": "አጭሩ ቀን",
    "lunar_date": "ወር {month} ቀን {day}",
    "lunar_date_leap": "ተጨማሪ ወር {month} ቀን {day}",
    "lunar_month_start": "ወ{month}",
    "thai_month": "ወር {month}",
    "thai_waxing": "{month} · እያደገ {day}",
    "thai_waning": "{month} · እየቀነሰ {day}",
    "animal_year": "የ{animal} ዓመት",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra ዛሬ",
    # am.wikipedia writes a Hijri date "1 ረመዳን 470 ዓመተ ሂጅራ" and "61
    # ሂጅራ"; the era is the short one
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "ሂጅራ",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Rosh Chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "የቻይና",
    "japanese": "የጃፓን",
    "korean": "የኮሪያ",
    "vietnamese": "የቬትናም",
    "thai": "የታይላንድ",
    "hawaiian": "የሃዋይ",
    "samoan": "የሳሞአ",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "የሂጅራ",
    "hebrew": "የዕብራይስጥ",
    "icelandic": "የአይስላንድ",
    "almanac": "Old Farmer's Almanac",
    "none": "ምንም",
}


# No Amharic source writes the solar terms, so the twenty that are not
# equinoxes or solstices keep their pinyin; those four say what they
# are, as MOON's seasons do
SOLAR_TERMS = {
    "spring_equinox": "እኩል ቀንና ሌሊት",          # 春分
    "clear_and_bright": "Qingming",             # 清明
    "grain_rain": "Guyu",                       # 谷雨
    "start_of_summer": "Lixia",                 # 立夏
    "grain_buds": "Xiaoman",                    # 小满
    "grain_in_ear": "Mangzhong",                # 芒种
    "summer_solstice": "ረጅሙ ቀን",                # 夏至
    "minor_heat": "Xiaoshu",                    # 小暑
    "major_heat": "Dashu",                      # 大暑
    "start_of_autumn": "Liqiu",                 # 立秋
    "end_of_heat": "Chushu",                    # 处暑
    "white_dew": "Bailu",                       # 白露
    "autumn_equinox": "እኩል ቀንና ሌሊት",          # 秋分
    "cold_dew": "Hanlu",                        # 寒露
    "frosts_descent": "Shuangjiang",            # 霜降
    "start_of_winter": "Lidong",                # 立冬
    "minor_snow": "Xiaoxue",                    # 小雪
    "major_snow": "Daxue",                      # 大雪
    "winter_solstice": "አጭሩ ቀን",               # 冬至
    "minor_cold": "Xiaohan",                    # 小寒
    "major_cold": "Dahan",                      # 大寒
    "start_of_spring": "Lichun",                # 立春
    "rain_water": "Yushui",                     # 雨水
    "awakening_of_insects": "Jingzhe",          # 惊蛰
}


# No Amharic source names these festivals, so they keep the names they
# are given
LUNAR_FESTIVALS = {
    # China
    "chinese_new_year": "Chinese New Year",    # 春节, 1/1
    "lantern_festival": "Lantern Festival",    # 元宵节, 1/15
    "dragon_boat": "Dragon Boat Festival",     # 端午节, 5/5
    "qixi": "Qixi",                            # 七夕, 7/7
    "mid_autumn": "Mid-Autumn Festival",       # 中秋节, 8/15
    "double_ninth": "Double Ninth",            # 重阳节, 9/9
    # Japan
    "tsukimi": "Tsukimi",                      # 十五夜, 8/15
    "jusanya": "Jūsan'ya",                     # 十三夜, 9/13
    # Korea
    "seollal": "Seollal",                      # 설날, 1/1
    "daeboreum": "Daeboreum",                  # 정월대보름, 1/15
    "dano": "Dano",                            # 단오, 5/5
    "chuseok": "Chuseok",                      # 추석, 8/15
    # Vietnam
    "tet": "Tết",                              # Tết Nguyên Đán, 1/1
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",      # Rằm tháng Giêng, 1/15
    "hung_kings": "Giỗ Tổ Hùng Vương",         # 3/10
    "tet_doan_ngo": "Tết Đoan Ngọ",            # 5/5
    "vu_lan": "Vu Lan",                        # Lễ Vu Lan, 7/15
    "tet_trung_thu": "Tết Trung Thu",          # 8/15
    "kitchen_gods": "Ông Táo",                 # Ông Táo về trời, 12/23
}


THAI_FESTIVALS = {
    "makha": "Makha Bucha",                    # มาฆบูชา
    "visakha": "Visakha Bucha",                # วิสาขบูชา
    "asalha": "Asalha Bucha",                  # อาสาฬหบูชา
    "khao_phansa": "Khao Phansa",              # เข้าพรรษา
    "ok_phansa": "Ok Phansa",                  # ออกพรรษา
    "loy_krathong": "Loy Krathong",            # ลอยกระทง
    "songkran": "Songkran",                    # สงกรานต์
}


PACIFIC_COUNSEL = {
    "source": "ምንጭ: {site}",
}


# The animals as the year's name takes them: "የፈረስ ዓመት"
ZODIAC = {
    "rat": "አይጥ",
    "ox": "በሬ",
    "tiger": "ነብር",
    "rabbit": "ጥንቸል",
    "dragon": "ዘንዶ",
    "snake": "እባብ",
    "horse": "ፈረስ",
    "goat": "ፍየል",
    "monkey": "ዝንጀሮ",
    "rooster": "ዶሮ",
    "dog": "ውሻ",
    "pig": "አሳማ",
}


# The months as am.wikipedia writes them where it has them (ሙሀረም,
# ረቢ አልታኒ, ጀማዱል ኡላ, ረጀብ, ረመዳን, ዙልሂጃ); the others follow the same
# transliteration
HIJRI_MONTHS = {
    "muharram": "ሙሀረም",
    "safar": "ሰፈር",
    "rabi_al_awwal": "ረቢ አልአወል",
    "rabi_al_thani": "ረቢ አልታኒ",
    "jumada_al_ula": "ጀማዱል ኡላ",
    "jumada_al_thani": "ጀማዱል አኺር",
    "rajab": "ረጀብ",
    "shaban": "ሻዕባን",
    "ramadan": "ረመዳን",
    "shawwal": "ሸዋል",
    "dhu_al_qadah": "ዙልቃዕዳ",
    "dhu_al_hijjah": "ዙልሂጃ",
}


# ኢድ አል ፈጥር is am.wikipedia's title, ኢድ አል አድሃ and አሹራ BBC
# Amharic's, መውሊድ am.wikipedia's list of Ethiopian holidays.  In
# Ethiopia Eid al-Adha is also called አረፋ, so the day before it is named
# for the mountain, አረፋት, not to be read as the festival
HIJRI_OBSERVANCES = {
    "new_year": "የሂጅራ አዲስ ዓመት",
    "ashura": "አሹራ",
    "mawlid": "መውሊድ",
    "ramadan": "የረመዳን ጾም መጀመሪያ",
    "qadr": "ለይለቱል ቀድር",
    "eid_fitr": "ኢድ አል ፈጥር",
    "arafah": "የአረፋት ቀን",
    "eid_adha": "ኢድ አል አድሃ",
}


# No Amharic source names these, so they keep their given names
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",                        # نوروز, 1 Farvardin
    "sizdah_bedar": "Sizdah Bedar",            # سیزده بدر, 13 Farvardin
    "tirgan": "Tirgan",                        # جشن تیرگان, 13 Tir
    "mehregan": "Mehregan",                    # جشن مهرگان, 10 Mehr
    "yalda": "Yalda",                          # شب یلدا, 30 Azar
    "sadeh": "Sadeh",                          # جشن سده, 10 Bahman
    "chaharshanbe_suri": "Chaharshanbe Suri",  # چهارشنبه سوری
}


# The planets as BBC Amharic writes them (ሜርኩሪ, ቬኑስ, ማርስ, ጁፒተር,
# ሳተርን; am.wikipedia titles three of them by their old Ge'ez names,
# ኣጣርድ, ዘሃራ and ማህፈድ), and Uranus and Neptune as am.wikipedia titles
# them
SKY = {
    "sun": "ፀሐይ", "moon": "ጨረቃ",
    "mercury": "ሜርኩሪ", "venus": "ቬኑስ", "mars": "ማርስ",
    "jupiter": "ጁፒተር", "saturn": "ሳተርን", "uranus": "ኡራኑስ",
    "neptune": "ነፕቲዩን",
    "facing": "ወደ {dir}",
    "field_of_view": "{deg}° ስፋት",
    "overhead": "በአናት ላይ",
    "planets_none": "ከአድማስ በላይ ፕላኔት የለም",
    "star": "ኮከብ",
    "magnitude": "ብሩህነት {mag}",
    "search_prompt": "ስም ወይም የካታሎግ መለያ",
    "search_none": "በዚህ ስም ምንም የለም",
    "rises_at": "{name} {time} ላይ በ{dir} ይወጣል",
    "never_rises": "{name} ከዚህ ፈጽሞ አይወጣም",
    "search_jump": "ወደዚያ ጊዜ ለመሄድ እንደገና enter ይጫኑ",
    "tradition": "ባህል",
}


SKY_CULTURES = {
    "anutan": "አኑታ",
    "belarusian": "የቤላሩስ",
    "blackfoot": "ብላክፉት",
    "boorong": "ቡሮንግ",
    "bugis": "ቡጊስ",
    "chinese": "የቻይና",
    "chinese-modern": "የቻይና ዘመናዊ",
    "hawaiian": "የሃዋይ",
    "indian": "የሕንድ ቬዲክ",
    "japanese": "የጃፓን የጨረቃ ማረፊያዎች",
    "mandar": "ማንዳር",
    "maori": "ማኦሪ",
    "mongolian": "የሞንጎሊያ",
    "norse": "የኖርስ",
    "romanian": "የሩማኒያ",
    "ruelle": "ሩዌል",
    "sami": "ሳሚ",
    "siberian": "የሳይቤሪያ",
    "tongan": "የቶንጋ",
    "tukano": "ቱካኖ",
    "snt": "ምዕራባዊ (Sky & Telescope)",
    "rey": "ምዕራባዊ (H.A.Rey)",
}


# No Amharic source names the Hebrew months, so they keep the customary
# transliteration
HEBREW_MONTHS = {
    "nisan": "Nisan",
    "iyar": "Iyar",
    "sivan": "Sivan",
    "tammuz": "Tammuz",
    "av": "Av",
    "elul": "Elul",
    "tishrei": "Tishrei",
    "cheshvan": "Cheshvan",
    "kislev": "Kislev",
    "tevet": "Tevet",
    "shevat": "Shevat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# ሃኑካ is am.wikipedia's title; the others have no Amharic source and
# keep their given names
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh Hashanah",
    "yom_kippur": "Yom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simchat Torah",
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simchat Torah",
    "hanukkah": "ሃኑካ",
    "tu_bishvat": "Tu BiShvat",
    "purim": "Purim",
    "pesach": "Pesach",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha B'Av",
}


CLI = {
    "or_two": "{first} ወይም {last}",
    "or_more": "{rest} ወይም {last}",

    "usage_description": ("linecast {version} — የአየር ሁኔታ፣ የፀሐይ ብርሃን፣ ጨረቃ፣ ሰማይ፣ ማዕበል፣ "
                          "ራዳርና ካርታዎች ለተርሚናል"),
    "section_commands": "ትዕዛዞች",
    "section_settings": "ቅንብሮች (ብቻውን ሲያሂዱት ያሳያል፣ እሴት ሲሰጡት ያስቀምጣል)",
    "section_housekeeping": "ጥገና",
    "usage_epilog": ("ለአንድ ጊዜ፣ አማራጭ ቅንብርን ይተካል: --location \"ጎንደር\" ወይም 41.88,-87.63፣ "
                     "--lang fr፣ --imperial፣ --24h። ስለ አማራጮቹ ለማወቅ ማንኛውንም ትዕዛዝ --help "
                     "ጨምረው ያሂዱ።"),
    "moon_tonight": "{icon} {name}፣ {percent} የበራ",
    "blurb_weather": "የአሁኑ ሁኔታ፣ የቀኑ የሙቀት ጥምዝ፣ ትንበያና ማስጠንቀቂያዎች",
    "blurb_sunshine": "የፀሐይ ጉዞ በሰማይ፣ ከንጋት እስከ ምሽት፣ ወይም ዓመቱን ሙሉ",
    "blurb_moon": "ጨረቃ ዛሬ ማታ፣ መውጫና መግቢያዋ፣ እና የወር ቀን መቁጠሪያ",
    "blurb_sky": "ከዋክብት፣ ፕላኔቶችና ሚልኪ ዌይ በላይዎ፣ እንደሚያዩዋቸው",
    "blurb_tides": "ከቅርብ ጣቢያ የማዕበል ገበታ፣ ጣቢያ ከሌለ ዓለም አቀፍ ሞዴል",
    "blurb_radar": "የአየር ሁኔታ ራዳር በካርታ ላይ፣ ያለፈውና የሚቀጥለው ሰዓት",
    "blurb_maps": "የመንገድ ካርታዎች፣ የመሬት ገጽታና መስመሮች",
    "blurb_link": "weather, moon, … አጭር ትዕዛዞችን linecast አጠገብ ፍጠር",
    "blurb_doctor": "ፋይሎች የት እንዳሉ፣ ተርሚናሉ የሚደግፈው፣ የሚመልሱ አቅራቢዎች",
    "blurb_completion": "የሼል መሙያ ስክሪፕት: bash, zsh, fish ወይም nushell",
    "blurb_location": "በIP አድራሻዎ ከሚገመተው ቦታ ይልቅ ቋሚ ቦታ",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: የንፋስ ፍጥነት አሃድ፣ ሌሎቹ አሃዶች ምንም ቢሆኑ",
    "blurb_clock": "12 ሰዓት ወይም 24 ሰዓት",
    "blurb_week": "{choices}: በጨረቃ ወር እይታ የሳምንቱ መጀመሪያ",
    "blurb_dewpoint": "{choices}: ከሰዓት በሰዓት የሙቀት መስመሩ ጀርባ ደብዛዛ የጤዛ ነጥብ መስመር",
    "blurb_dates": "{choices}፣ ቀኖች የሚጻፉበት (በፋርስኛ ነባሪው solar-hijri ነው)",
    "blurb_digits": "latin (0-9) ወይም native፣ ቁጥሮች የሚጻፉበት (በፋርስኛ ነባሪው native፣ ۰-۹ ነው)",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: የጨረቃ እይታ ባህላዊ የቀን መቁጠሪያ",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong እና ሌሎች አሥራ ሰባት፣ ወይም none: "
                      "ሰማዩ የማንን ህብረ ከዋክብት እንደሚስል"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili ወይም none: "
                    "sunshine ቀኑን የሚያነብበት የሰዓት ሥርዓት"),

    "argparse_usage": "አጠቃቀም: ",
    "argparse_options": "አማራጮች",
    "argparse_positionals": "ቦታዊ ነጋሪ እሴቶች",
    "argparse_error": "{prog}: ስህተት: {message}",

    "help_flag": "ይህን የእርዳታ መልዕክት አሳይና ውጣ",
    "version_flag": "የፕሮግራሙን ስሪት ቁጥር አሳይና ውጣ",
    "debug_flag": "የምርመራ መረጃ ወደ stderr ጻፍ",

    "view_epilog": "በቀጥታ እይታ ውስጥ ለመቆጣጠሪያዎቹ ? ይጫኑ፤ Esc እርዳታውን ይዘጋል።",
    "group_units_clock_language": "አሃዶች፣ ሰዓትና ቋንቋ",
    "group_units_language": "አሃዶችና ቋንቋ",
    "group_clock_language": "ሰዓትና ቋንቋ",
    "group_language": "ቋንቋ",
    "group_icons_colors": "አዶዎችና ቀለሞች",
    "group_output": "ውጤት",
    "group_other": "ሌሎች",

    "location_help": "ቦታ: 'lat,lng' ወይም የቦታ ስም",
    "celsius_help": "የሙቀት መጠን በሴልሺየስ፣ ሌሎቹ አሃዶች ምንም ቢሆኑ",
    "fahrenheit_help": "የሙቀት መጠን በፋራንሃይት፣ ሌሎቹ አሃዶች ምንም ቢሆኑ",
    "kn_knots": "kn (ኖት)",
    "wind_units_help": ("{choices}\nየንፋስ ፍጥነት በዚህ አሃድ፣ ሌሎቹ አሃዶች ምንም ቢሆኑ። ነባሪ: "
                        "በኢምፔሪያል አሃዶች mph፤ በሜትሪክ፣ ትንበያዎቻቸው m/s በሚጠቀሙ ቋንቋዎች m/s፣ "
                        "በሌሎቹ km/h፤ 'linecast wind' አንዱን ያስቀምጣል"),
    "clock_24_help": "የ24 ሰዓት አቆጣጠር",
    "clock_12_help": "የ12 ሰዓት አቆጣጠር",
    "lang_help": ("{codes}፤ ወይም ክልላዊ ልዩነት: {variants}\nlinecast የሚናገረው ቋንቋ። ነባሪ: "
                  "የተርሚናሉ ቋንቋ፤ 'linecast language' አንዱን ያስቀምጣል"),
    "icons_help": ("Nerd Font ምልክቶች፣ መደበኛ ኢሞጂ ወይም ቀላል Unicode። ነባሪ: ተርሚናሉ "
                   "ሊያሳየው የሚችለው፤ 'linecast icons' አንዱን ያስቀምጣል"),
    "classic_colors_help": "ከተርሚናሉ ቀለሞች ጋር ከሚስማማ ይልቅ ቋሚ የቀለም ስብስብ",
    "print_help": "ከቀጥታ እይታ ይልቅ አንድ ጊዜ አትም",
    "width_help": "የስፋት መጠን በሕዋስ ወይም በተርሚናል መቶኛ፣ ለምሳሌ 80 ወይም 50% (--print ማለት ነው)",
    "height_help": "የቁመት መጠን በሕዋስ ወይም በተርሚናል መቶኛ፣ ለምሳሌ 24 ወይም 50% (--print ማለት ነው)",
    "oneline_help": "ለሁኔታ አሞሌ ወይም ለትዕዛዝ መጠየቂያ አንድ መስመር ብቻ",
    "prose_help": "የትንበያውን ጽሑፍ አትም፤ --oneline ሲኖር ከእሱ በኋላ ይከተላል",
    "json_help": "በማሽን የሚነበብ JSON ውጤት (--print ማለት ነው)",
    "search_help": "ቦታ ፈልግና ውጣ",

    "zoom_invalid": "ከ0 በላይ ዲግሪ ይጠበቅ ነበር፣ የተሰጠው {value}",
    "dimension_invalid": "አዎንታዊ የሕዋስ ቁጥር ወይም መቶኛ ይጠበቅ ነበር (0 < % <= 100)",
    "wind_units_invalid": "{choices} ይጠበቅ ነበር፣ የተሰጠው {value}",
    "flags_together": "{first} እና {second} አብረው መጠቀም አይቻልም",
    "size_flags_together": "--width እና --height የእይታን መጠን ይወስናሉ፤ {flags} ሲኖር መጠቀም አይቻልም",
    "view_flag_refused_today": "{flag} እና {mode} አብረው አይሠሩም ({flag} እይታ ነው፤ {mode} ዛሬን ይገልጻል)",
    "view_flag_refused_now": ("{flag} እና {mode} አብረው አይሠሩም ({flag} እይታ ነው፤ {mode} የአሁኑን "
                              "ቅጽበት ይገልጻል)"),

    "weather_metric_help": "ሜትሪክ አሃዶች: ሴልሺየስ፣ ኪሜ/ሰ (በሚጠቀሙት ቋንቋዎች ሜ/ሴ)፣ ሚሜ",
    "weather_imperial_help": "ኢምፔሪያል አሃዶች: ፋራንሃይት፣ ማይል/ሰ፣ ኢንች",
    "weather_temp_range_help": ("የሙቀት ግራፉ መለኪያ: እዚህ የተለመደ ዓመት (climate)፣ ይህ ትንበያ ብቻ "
                                "(forecast)፣ ወይም ከ−40 እስከ 50°C (world)። ነባሪ: auto፣ መስኮቱ በቂ "
                                "ቁመት ሲኖረው climate ነው"),
    "weather_no_shading_help": "ከሰዓት በሰዓት ግራፉ ጀርባ የቀንና የሌሊት ጥላ የለም",
    "weather_dewpoint_help": "ከሰዓት በሰዓት የሙቀት መስመሩ ጀርባ ደብዛዛ የጤዛ ነጥብ መስመር",
    "weather_year_help": ("በዓመት እይታ ክፈት: ከፍተኛ፣ ዝቅተኛና ዝናብ ካለፉት 10 ዓመታት ጋር ሲነፃፀር "
                          "(v ትንበያ / ወር / ዓመትን ያፈራርቃል)"),
    "weather_month_help": ("በዚህ ወር የሰዓት በሰዓት የሙቀት መጠን ክፈት (ቀስቶች ወራትን ይቃኛሉ፤ m የሙቀት "
                           "መጠን / ልዩነትን ይቀያይራል)"),
    "weather_month_departure_help": "በዚህ ወር ከ10 ዓመት የሰዓት አማካይ ያለውን ልዩነት ክፈት",

    "tides_metric_help": "ከፍታ በሜትር",
    "tides_imperial_help": "ከፍታ በጫማ",
    "tides_location_help": "ከቦታዎ ይልቅ ለአንድ 'lat,lng' ወይም የቦታ ስም ቅርብ የሆነውን ጣቢያ ፈልግ",
    "tides_station_help": "የጣቢያ መለያ ወይም ስም (ከማንኛውም አቅራቢ)",
    "tides_search_help": "ጣቢያ ፈልግና ውጣ፤ ጥያቄ ካልተሰጠ እንደ --nearby ነው",
    "tides_nearby_help": "ቅርብ የሆኑ የማዕበል ጣቢያዎችን ዘርዝርና ውጣ",
    "tides_month_help": "በወር እይታ ክፈት: ለእያንዳንዱ ቀን ማዕበል አንድ ረድፍ (v እይታዎቹን ያፈራርቃል)",
    "tides_year_help": ("በዓመት እይታ ክፈት: የተተነበዩ የቀን ክልሎችና የተለኩ ጽንፎች፣ ባሉበት፤ ዓመቱን ሙሉ "
                        "ትንበያ ያለው ምንጭ ይፈልጋል"),
    "tides_makeup_help": ("ማዕበሉን የሚያንቀሳቅሰውን ክፈት: ምክንያቶቹ በወሩ፣ በዓመቱና በጨረቃ ረጅም ዑደት "
                          "ውስጥ፤ ዓመቱን ሙሉ ትንበያ ያለው ምንጭ ይፈልጋል"),

    "sunshine_no_text_help": "ቦታውንና ሰዓቱን ትቶ ተጨማሪ ጽሑፉን ደብቅ (t ይቀያይራል)",
    "sunshine_year_help": ("በዓመት እይታ ክፈት: እያንዳንዱ የዓመቱ ቀን እንደ የቀንና የሌሊት ሰማይ አምድ "
                           "(v እይታዎቹን ይቀያይራል)"),
    "sunshine_dst_help": ("በዓመት እይታ የሰዓት ለውጦችን እንደ ደረጃ አሳይ፣ እያንዳንዱ ቀን በራሱ UTC "
                          "ልዩነት (ነባሪ: የዛሬው ልዩነት ዓመቱን ሙሉ)"),
    "sunshine_hours_help": ("{choices}\nቀኑን በአንድ ባህል ሰዓቶች ያነባል። በተሰየመ ስምምነት ወይም "
                            "መዝሀብ የሚሰሉትን የሰላት ሰዓቶች (እንደ islamic-mwl ያሉ) 'linecast hours "
                            "--help' ይዘረዝራቸዋል። ነባሪ: የቋንቋዎ የራሱ፣ ካለ፤ 'linecast hours' "
                            "አንዱን ያስቀምጣል"),

    "moon_no_text_help": "የዲስክ እይታውን ጽሑፍ ደብቅ (t ይቀያይራል፤ የቀን መቁጠሪያው አይለወጥም)",
    "moon_month_help": "በወር እይታ ክፈት: የወሩ የጨረቃ ደረጃዎች የቀን መቁጠሪያ (v እይታዎቹን ይቀያይራል)",
    "moon_calendar_help": ("{choices}\nባህላዊ የቀን መቁጠሪያና በዓላቱን ይጨምራል፣ ወይም Old Farmer's "
                           "Almanac። ነባሪ: የቋንቋዎ የራሱ የቀን መቁጠሪያ፣ ካለ፤ 'linecast calendar' "
                           "አንዱን ያስቀምጣል"),
    "moon_week_start_help": ("የወር እይታው ሳምንት የሚጀምርበት ቀን። ነባሪ: የአገርዎ የቀን መቁጠሪያዎች "
                             "የሚጠቀሙበት፤ 'linecast week' አንዱን ያስቀምጣል"),

    "sky_facing_help": ("የሚመለከቱበት አቅጣጫ: የኮምፓስ ነጥብ (N, NE, E, …) ወይም በዲግሪ (ነባሪ: ጨረቃ "
                        "ከአድማስ በላይ ከሆነች እሷ፣ ካልሆነ ብሩህ ፕላኔት፣ ካልሆነ ደቡብ)"),
    "sky_at_help": "በሰማይ ያለ ነገር በስም ወይም በካታሎግ መለያ ክፈት (Vega, Jupiter, Orion, M31)፣ አጉልቶ",
    "sky_fov_help": "በማያ ገጹ ላይ ስንት ዲግሪ ሰማይ እንደሚታይ፣ ከ6 እስከ 236 (ነባሪ 110፤ በቀጥታ ለማጉላት + እና -)",
    "sky_culture_help": ("{choices}\nከIAU ይልቅ የሌላ ባህል ህብረ ከዋክብትንና የኮከብ ስሞችን ይስላል፤ c "
                         "በቀጥታ ያፈራርቃቸዋል። ነባሪ: የቋንቋዎ የራሱ ሰማይ፣ ካለ፤ 'linecast culture' "
                         "አንዱን ያስቀምጣል"),

    "radar_metric_help": "ሜትሪክ አሃዶች: ሴልሺየስ፣ ኪሜ/ሰ (በሚጠቀሙት ቋንቋዎች ሜ/ሴ)፣ ኪሎሜትር",
    "radar_imperial_help": "ኢምፔሪያል አሃዶች: ፋራንሃይት፣ ማይል/ሰ፣ ማይል",
    "radar_zoom_help": "ከላይ እስከ ታች የሚታየው የኬክሮስ ዲግሪ (ነባሪ 6)",
    "radar_theme_help": ("{choices}\nዝናብና በረዶ የሚሳሉበት የቀለም ደረጃ፤ t በቀጥታ ይመርጣል። ነባሪ: "
                         "terminal፣ ከተርሚናልዎ የራሱ ቀለሞች የተሠራ ደረጃ"),
    "radar_layer_help": ("{choices}\nካርታው የሚያሳየው: ከራዳር የተገኘ ዝናብና በረዶ፣ ወይም በየሰዓቱ "
                         "የሚወጣው የደመና የሳተላይት ምስል፤ S በቀጥታ ይቀያይራል። ነባሪ: radar"),
    "radar_layers_help": ("{choices}\nበላዩ የሚጨመረው: የሙቀት መጠን እንደ ቀለም፣ ንፋስ እንደ ቀስቶች፤ 1 እና "
                          "2 በቀጥታ ያበሯቸዋል ያጠፏቸዋል። ነባሪ: ምንም"),
    "radar_source_help": ("librewxr, rainviewer ወይም iem (NEXRAD፣ አሜሪካ ብቻ): ለቦታው ከተመረጠው "
                          "ይልቅ አንድ የምስል ምንጭ፣ እያንዳንዱ የሚያሳየውን ለማነፃፀር"),

    "maps_metric_help": "ሜትሪክ አሃዶች: ኪሎሜትርና ሜትር",
    "maps_imperial_help": "ኢምፔሪያል አሃዶች: ማይልና ጫማ",
    "maps_no_text_help": "ራስጌውንና ግርጌውን ደብቅ (t ይቀያይራል፤ f ስሞችን ይቆጣጠራል)",
    "maps_zoom_help": "ከላይ እስከ ታች የሚታየው የኬክሮስ ዲግሪ (ነባሪ በመንገድ እይታ 0.05፣ በመሬት ገጽታ 4)",
    "maps_view_help": ("street (የመንገድ ካርታ)፣ terrain (የመሬት ገጽታ)፣ ወይም now: የቀን ብርሃንና ደመና "
                       "ያለው የመሬት ገጽታ ሉል፣ ጽሑፍና ስሞች ተደብቀው ቀስ ብሎ የሚሽከረከር (t፣ f፣ space "
                       "ይቀያይራሉ)። ነባሪ: street"),
    "maps_to_help": "ከመነሻው ወደ አንድ ቦታ ወይም 'lat,lng' መንገድ",
    "maps_from_help": "ከአንድ ቦታ ወይም 'lat,lng' የሚነሳ መንገድ (ነባሪ: ቦታዎ)",
    "maps_profile_help": "{choices}: መንገዱን እንዴት እንደሚጓዙ (ነባሪ car)",

    "completion_description": "ለሼሉ ሁሉንም ትዕዛዞች፣ አማራጮችና አጫጭር ስሞች የሚሸፍን የመሙያ ስክሪፕት አትም",
    "completion_epilog": ("Bash እና zsh: source <(linecast completion bash)። Fish: linecast "
                          "completion fish | source። Nushell: ስክሪፕቱን ~/.config/nushell/completions "
                          "ውስጥ አስቀምጠው config.nu ውስጥ `use` ያድርጉት፤ `linecast link` እስከዚያ ድረስ "
                          "የሠራቸውን አጫጭር ስሞች ይሸፍናል።"),
    "completion_shell_help": "bash, zsh, fish ወይም nu (nushell)",
    "completion_unknown_shell": "linecast completion: ያልታወቀ ሼል '{shell}'",
    "completion_shells": "ከሚከተሉት አንዱ ይጠበቃል: {shells}",

    "link_description": "አጫጭሮቹን ትዕዛዞች እንደ linecast አገናኞች ፍጠር (ወይም አስወግድ)",
    "link_dir_help": "አገናኞቹ የሚቀመጡበት (ነባሪ: linecast አጠገብ)",
    "link_remove_help": "ይህ ትዕዛዝ የፈጠራቸውን አገናኞች አስወግድ",
    "link_in": "{directory} ውስጥ:",
    "link_linked": "{name}: ወደ linecast ተገናኝቷል",
    "link_copied": "{name}: እንደ linecast ቅጂ ተቀምጧል",
    "link_kept": "አስቀድመው ተገናኝተዋል: {names}",
    "link_refused": ("{name}: እዚህ ሌላ ነገር ተጭኗል፣ አልተነካም (በምትኩ alias "
                     "{name}='linecast {name}' ይጠቀሙ)"),
    "link_not_on_path": "{directory} በእርስዎ PATH ውስጥ የለም።",
    "link_removed": "ተወግደዋል: {names}",
    "link_none_removed": "የሚወገድ ነገር የለም",
    "link_not_ours": "{name}: ወደ linecast የሚያመለክት አገናኝ አይደለም፣ አልተነካም",
    "link_no_binary": ("linecast link የተጫነውን linecast ፕሮግራም ይፈልጋል፤ python -m ተጠቅመው ሳይሆን "
                       "`linecast link` ብለው ያሂዱት።"),
    "link_not_a_directory": "{directory} አቃፊ አይደለም።",
    "link_cannot_write": ("{directory} ውስጥ መጻፍ አይቻልም: {reason}። --dir አገናኞቹን በእርስዎ PATH "
                          "ላይ ባለ የራስዎ አቃፊ ያስቀምጣል፣ ለምሳሌ ~/.local/bin።"),

    "unknown_command": "linecast: ያልታወቀ ትዕዛዝ '{command}'",
    "did_you_mean": "'{command}' ማለትዎ ነው?",
    "run_help": "ለአጠቃቀም 'linecast --help' ያሂዱ።",
    "place_not_found": "\"{query}\" የሚል ቦታ አልተገኘም።",
    "place_off_planet": ("\"{query}\" በምድር ላይ የለም: ኬክሮስ ከ-90 እስከ 90፣ ኬንትሮስ ከ-180 እስከ 180 "
                         "ነው።"),
    "search_failed": "ፍለጋው አልተሳካም: {error}",
    "location_unknown": "ቦታውን ማወቅ አልተቻለም።",
    "weather_unavailable": "የአየር ሁኔታ መረጃ ማምጣት አልተቻለም።",
    # "ወይም:" padded to the width of "አጠቃቀም:", six cells
    "search_usage_flag": "አጠቃቀም: {prog} --location LAT,LNG",
    "search_usage_or": "  ወይም: linecast location set LAT,LNG",
    "search_usage": "አጠቃቀም: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: ልክ ያልሆነ የጉዞ ዘዴ '{profile}' — ይምረጡ: {choices}",
    "maps_geocoder_unreachable": "maps: ጂኦኮደር ማግኘት አልተቻለም ({flag})",
    "radar_unknown_theme": "ያልታወቀ የራዳር ገጽታ \"{theme}\"። ገጽታዎች: {themes}።",
    "radar_unknown_layers": "ያልታወቀ የራዳር ንብርብር: \"{layers}\"። ንብርብሮች: temp, wind።",
    "radar_unknown_layer": "ያልታወቀ የራዳር ንብርብር። ንብርብሮች: radar, satellite።",
    "radar_unknown_source": "ያልታወቀ የራዳር ምንጭ። ምንጮች: librewxr, rainviewer, iem።",
    "sky_not_a_direction": "አቅጣጫ አይደለም: {text}",
    "sky_not_found": "በሰማይ {name} የሚባል ነገር የለም",
    "sky_not_found_near": "በሰማይ {name} የሚባል ነገር የለም፤ {near} ማለትዎ ነው?",
    "tides_no_station_matching": ("\"{query}\" የሚል ጣቢያ የለም። ቅርብ ጣቢያዎችን ለመዘርዘር "
                                  "`linecast tides --nearby` ይሞክሩ።"),
    "tides_location_unknown": "የማዕበል ጣቢያ ለመፈለግ ቦታውን ማወቅ አልተቻለም።",
    "tides_no_station": ("በ100 የባህር ማይል ውስጥ የማዕበል ጣቢያ የለም፣ ዓለም አቀፉ የማዕበል ሞዴልም "
                         "እዚህ አይሸፍንም (ከባህር የራቀ ቦታ?)።"),
    "tides_no_station_try": ("ቅርብ ጣቢያዎችን ለመዘርዘር `linecast tides --nearby`፣ ወይም "
                             "`linecast tides --station <id or name>` ይሞክሩ።"),
    "tides_tidecheck_hint": "ለተጨማሪ የጣቢያ ሽፋን LINECAST_TIDECHECK_KEY ያዘጋጁ (tidecheck.com ላይ በነፃ)።",
    "tides_view_unavailable": "{flag} አይገኝም ({station}): ይህ ምንጭ ዓመቱን ሙሉ ትንበያ የለውም፤ --month ይሞክሩ",
    "tides_nearest": "ቅርብ የማዕበል ጣቢያዎች:",
    # The noun stays singular after a number, so the count needs no forms
    "tides_more_stations": "... እና ሌሎች {n}",
    "tides_station_hint": "አንዱን ለማየት `linecast tides --station <id or name>` ይጠቀሙ።",
    "unit_km": "ኪሜ",
    "unit_mi": "ማይል",
    "tidecheck_used": "TideCheck: ዛሬ (UTC) ከ{limit} ነፃ ጥያቄዎች {used} ጥቅም ላይ ውሏል",
    "tidecheck_spent": ("TideCheck: ዛሬ (UTC) ሁሉም {limit} ነፃ ጥያቄዎች ጥቅም ላይ ውለዋል፤ እስኪታደስ ድረስ "
                        "የተቀመጡ ውጤቶች ብቻ"),
    "tidecheck_sent": "TideCheck: ዛሬ (UTC) {used} ጥያቄ ተልኳል",

    "doctor_description": ("linecast ፋይሎቹን የት እንደሚያስቀምጥ፣ ስለ ተርሚናሉ ምን እንደሚያይ፣ የትኞቹ "
                           "አቅራቢዎች እንደሚመልሱ አሳይ"),
    "doctor_offline_help": "የአቅራቢዎቹን ፍተሻ ዝለል",
    "doctor_json_help": "ያው ሪፖርት እንደ አንድ JSON ነገር፣ ለስህተት ሪፖርቶች",

    "setting_fixed": "ቋሚ",
    "setting_overridden": "የተቀመጠው ቅንብር ({saved}) ተሽሯል: {source}።",
    "setting_run_to_fix": "ቋሚ ለማድረግ {commands} ያሂዱ።",
    "setting_run_to_fix_one": "አንዱን ቋሚ ለማድረግ {commands} ያሂዱ።",
    "setting_run_auto_default": "ወደ ነባሪው ለመመለስ '{command}' ያሂዱ።",
    "setting_run_auto_again": "እንደገና ቋንቋውን ለመከተል '{command}' ያሂዱ።",
    "setting_run_auto_instead": "በምትኩ ቋንቋውን ለመከተል '{command}' ያሂዱ።",
    "setting_help_show": "የአሁኑን ቅንብር አሳይ: {name} (ነባሪ)",
    "setting_help_auto_language": "የተቀመጠውን ቅንብር አጥፋና ቋንቋውን ተከተል",
    "config_unsaved": "ቅንብሮችን ማስቀመጥ አልተቻለም ({path}): {reason}",
    "config_unreadable": "ሊነበብ አልቻለም ({error})፤ ያስተካክሉት ወይም ያስወግዱት፣ ከዚያም እንደገና ይሞክሩ",
    "config_not_object": "JSON ነገር አልያዘም፤ ያስተካክሉት ወይም ያስወግዱት፣ ከዚያም እንደገና ይሞክሩ",

    "location_description": "በIP አድራሻ የሚገመተውን ቦታ የሚተካ ቋሚ ቦታ አሳይ ወይም አዘጋጅ",
    "location_help_set": "ቋሚ ቦታ አስቀምጥ",
    "location_help_place": "የቦታ ስም ወይም 'lat,lng'",
    "location_help_auto": "ቋሚውን ቦታ አጥፋና በIP አድራሻ የሚገመተውን ተጠቀም",
    "location_help_search": "ከጥያቄ ጋር የሚዛመዱ ቦታዎችን ዘርዝር",
    "location_help_query": "የቦታ ስም ከፊል",
    "location_auto_tag": "auto (በIP አድራሻ)",
    "location_run_auto": "በIP አድራሻ ወደሚገመተው ቦታ ለመመለስ 'linecast location auto' ያሂዱ።",
    "location_set": "ቦታው ተቀምጧል: {label} ({latlng})",
    "location_auto": "ቦታው auto ሆኗል (በIP አድራሻ)",

    "language_description": "linecast የሚናገረውን ቋንቋ አሳይ ወይም አዘጋጅ",
    "language_help_action": ("የአሁኑን ቋንቋ አሳይ (ነባሪ)፣ የቋንቋ ኮድ አስቀምጥ፣ ወይም የተርሚናሉን ቋንቋ "
                             "ለመከተል auto"),
    "language_epilog": ("ቋንቋዎች: {codes}፤ ክልላዊ ልዩነቶቹ {variants}። የሎኬል ስምም ይሠራል (zh-TW "
                        "zh-Hant ነው፣ pt_BR pt ነው)፣ ሌላ ባለ ሁለት ፊደል ኮድ ደግሞ በዚያ ቋንቋ "
                        "ለሚያትሙ አቅራቢዎች ይቀመጣል (ለምሳሌ የሕንድ ማስጠንቀቂያዎች)፣ የቀረው ግን "
                        "በእንግሊዝኛ ይቆያል።"),
    "language_invalid": "'{value}' የቋንቋ ኮድ አይደለም፤ ከእነዚህ ይምረጡ: {codes}",
    "language_unspoken": "linecast የሚናገረው አይደለም፣ ስለዚህ አቅራቢ ካለው በስተቀር በእንግሊዝኛ",
    "language_default": "ነባሪ",
    "language_pick": "ከሚከተሉት አንዱን ለመምረጥ 'linecast language <code>' ያሂዱ:",
    "language_variants": "ወይም ክልላዊ ልዩነት:",
    "language_run_auto": "የተርሚናሉን ቋንቋ ለመከተል 'linecast language auto' ያሂዱ።",
    "language_set": "ቋንቋው ወደ {code} ({name}) ተቀይሯል",
    "language_auto_locale": "ቋንቋው auto ሆኗል ({code} {name}፣ ምንጭ: {source})",
    "language_auto_english": "ቋንቋው auto ሆኗል (English)",

    "units_description": "የሚመረጡትን የመለኪያ አሃዶች አሳይ ወይም አዘጋጅ",
    "units_help_metric": "ሴልሺየስ፣ ኪሜ/ሰ (በአንዳንድ ቋንቋዎች ሜ/ሴ)፣ ሚሜና ሜትር በሁሉም ቦታ",
    "units_help_imperial": "ፋራንሃይት፣ ማይል/ሰ፣ ኢንችና ጫማ በሁሉም ቦታ",
    "units_help_auto": "የተቀመጡትን አሃዶች አጥፋና የአገርዎን ተጠቀም",
    "units_auto_unknown": "auto: አገሩ አልታወቀም፣ ስለዚህ metric",
    "units_set_metric": "አሃዶቹ metric ሆነዋል (ሴልሺየስ፣ ኪሜ/ሰ ወይም ሜ/ሴ፣ ሚሜ፣ ሜትር)",
    "units_set_imperial": "አሃዶቹ imperial ሆነዋል (ፋራንሃይት፣ ማይል/ሰ፣ ኢንች፣ ጫማ)",
    "units_auto": "አሃዶቹ auto ሆነዋል (metric፤ በአሜሪካ imperial)",

    "wind_description": "weather እና radar ውስጥ የንፋስ ፍጥነት አሃድን አሳይ ወይም አዘጋጅ",
    "wind_help_kmh": "ኪሎሜትር በሰዓት፣ ሌሎቹ አሃዶች ምንም ቢሆኑ",
    "wind_help_ms": "ሜትር በሰከንድ፣ ሌሎቹ አሃዶች ምንም ቢሆኑ",
    "wind_help_mph": "ማይል በሰዓት፣ ሌሎቹ አሃዶች ምንም ቢሆኑ",
    "wind_help_kn": "ኖት፣ ሌሎቹ አሃዶች ምንም ቢሆኑ",
    "wind_help_auto": "የተቀመጡትን የንፋስ አሃዶች አጥፋና አሃዶቹንና ቋንቋውን ተከተል",
    "wind_auto_tag": "auto: {units} አሃዶች፣ {code}",
    "wind_set": "የንፋስ ፍጥነት ወደ {unit} ተቀይሯል",
    "wind_auto": "የንፋስ ፍጥነት auto ሆኗል (አሃዶቹንና ቋንቋውን ይከተላል)",

    "clock_description": "የሚመረጠውን የሰዓት አጻጻፍ አሳይ ወይም አዘጋጅ (12 ወይም 24 ሰዓት)",
    "clock_help_12": "የ12 ሰዓት አቆጣጠር በሁሉም ቦታ",
    "clock_help_24": "የ24 ሰዓት አቆጣጠር በሁሉም ቦታ",
    "clock_help_auto": "የተቀመጠውን ሰዓት አጥፋና የአገርዎን ተጠቀም",
    "clock_value": "{n} ሰዓት",
    "clock_auto_unknown": "auto: አገሩ አልታወቀም፣ ስለዚህ 24 ሰዓት",
    "clock_set": "ሰዓቱ ወደ {n} ሰዓት አቆጣጠር ተቀይሯል",
    "clock_auto": "ሰዓቱ auto ሆኗል (አገሩን ይከተላል)",

    "week_description": "በጨረቃ የወር እይታ ሳምንቱ የሚጀምርበትን ቀን አሳይ ወይም አዘጋጅ",
    "week_help_monday": "ሳምንቱን በሁሉም ቦታ በሰኞ ጀምር",
    "week_help_sunday": "ሳምንቱን በሁሉም ቦታ በእሑድ ጀምር",
    "week_help_saturday": "ሳምንቱን በሁሉም ቦታ በቅዳሜ ጀምር",
    "week_help_auto": "የተቀመጠውን ሳምንት አጥፋና የአገርዎን ተጠቀም",
    "week_auto_unknown": "auto: አገሩ አልታወቀም፣ ስለዚህ monday",
    "week_set": "ሳምንቱ የሚጀምርበት ቀን: {week}",
    "week_auto": "ሳምንቱ auto ሆኗል (አገሩን ይከተላል)",

    "dewpoint_description": "በሰዓት በሰዓት ግራፉ ላይ ያለውን የጤዛ ነጥብ መስመር አሳይ ወይም አዘጋጅ",
    "dewpoint_help_off": "በሰዓት በሰዓት ግራፉ ላይ የጤዛ ነጥብ መስመር የለም",
    "dewpoint_help_on": "ከሰዓት በሰዓት የሙቀት መስመሩ ጀርባ ደብዛዛ የጤዛ ነጥብ መስመር",
    "dewpoint_help_auto": "የተቀመጠውን ቅንብር አጥፋ (ነባሪ: off)",
    "dewpoint_set": "የጤዛ ነጥብ መስመሩ {value} ሆኗል",
    "dewpoint_auto": "የጤዛ ነጥብ መስመሩ auto ሆኗል (ነባሪ: off)",

    "dates_description": "ቀኖች የሚጻፉበትን የቀን መቁጠሪያ አሳይ ወይም አዘጋጅ",
    "dates_help_gregorian": "በሁሉም ቋንቋዎች የጎርጎርያን ቀኖች",
    "dates_help_solar_hijri": "የፀሐይ ሂጅራ ቀኖች፣ የኢራን ይፋዊ የቀን መቁጠሪያ፣ በሁሉም ቋንቋዎች",
    "dates_auto_tag": "auto: --lang fa ሲሆን solar-hijri፣ አለበለዚያ gregorian",
    "dates_set": "የቀን መቁጠሪያው በሁሉም ቋንቋዎች {choice} ሆኗል",
    "dates_auto": "ቀኖች auto ሆነዋል (--lang fa ሲሆን solar-hijri፣ አለበለዚያ gregorian)",

    "digits_description": "ቁጥሮች የሚጻፉባቸውን አሃዞች አሳይ ወይም አዘጋጅ",
    "digits_help_latin": "በሁሉም ቋንቋዎች 0-9",
    "digits_help_native": "የቋንቋው የራሱ አሃዞች (በፋርስኛ ۰-۹)፤ የራሳቸው የሌላቸው ቋንቋዎች አይነኩም",
    "digits_auto_tag": "auto: ቋንቋው የራሱ አሃዞች ካሉት እነሱ፣ አለበለዚያ 0-9",
    "digits_set_latin": "አሃዞቹ በሁሉም ቋንቋዎች 0-9 ሆነዋል",
    "digits_set_native": "አሃዞቹ የእያንዳንዱ ቋንቋ የራሱ ሆነዋል፣ ባሉበት",
    "digits_auto": "አሃዞቹ auto ሆነዋል (ቋንቋው የራሱ አሃዞች ካሉት እነሱ፣ አለበለዚያ 0-9)",

    "icons_description": "የሚመረጠውን የአዶ ስብስብ አሳይ ወይም አዘጋጅ",
    "icons_help_nerd": "Nerd Font ምልክቶች በሁሉም ቦታ (ቅርጸ ቁምፊዎ Nerd Font መሆን አለበት)",
    "icons_help_emoji": "መደበኛ ኢሞጂ በሁሉም ቦታ",
    "icons_help_plain": "ቀላል Unicode በሁሉም ቦታ",
    "icons_help_auto": "የተቀመጡትን አዶዎች አጥፋና ከተርሚናሉ ለይ",
    "icons_detected": "ከተርሚናሉ ተለይቷል፤ ወደ pipe የሚላክ ውጤት ሁልጊዜ plain ነው።",
    "icons_set_nerd": "አዶዎቹ nerd ሆነዋል (Nerd Font ምልክቶች)",
    "icons_set_emoji": "አዶዎቹ emoji ሆነዋል (መደበኛ ኢሞጂ)",
    "icons_set_plain": "አዶዎቹ plain ሆነዋል (ቀላል Unicode)",
    "icons_auto": "አዶዎቹ auto ሆነዋል (ከተርሚናሉ የሚለዩ)",

    "calendar_description": "የጨረቃ እይታ የሚከተለውን ባህላዊ የቀን መቁጠሪያ አሳይ ወይም አዘጋጅ",
    "calendar_help_chinese": "农历 — ወራት ከአዲስ ጨረቃ፣ UTC+8 ላይ",
    "calendar_help_japanese": "旧暦 — ያው ሕግ፣ UTC+9 ላይ",
    "calendar_help_korean": "음력 — ያው ሕግ፣ UTC+9 ላይ",
    "calendar_help_vietnamese": "âm lịch — ያው ሕግ፣ UTC+7 ላይ",
    "calendar_help_thai": "จันทรคติไทย — Suriyayart ስሌት፣ วันพระ እና በዓላት",
    "calendar_help_hawaiian": "Kaulana Mahina — Hawaiʻi ላይ ከሚታየው የመጀመሪያ ቀጭን ጨረቃ ጀምሮ የሚቆጠሩ ሌሊቶች",
    "calendar_help_samoan": "American Samoa — Pago Pago ላይ ከሚታየው የመጀመሪያ ቀጭን ጨረቃ ጀምሮ የሚቆጠሩ ሌሊቶች",
    "calendar_help_chamorro": "Guam — Hagåtña ላይ ከሚታየው የመጀመሪያ ቀጭን ጨረቃ ጀምሮ የሚቆጠሩ ሌሊቶች",
    "calendar_help_refaluwasch": "CNMI — ያው ሌሊቶች፣ CHamoru እና Refaluwasch ስሞች አብረው",
    "calendar_help_islamic": ("Umm al-Qura — የሂጅራ ቀን በሳዑዲ ዓረቢያ ሲቪል ሕግ፣ ከረመዳን፣ ከኢዶቹና "
                              "ከሌሎች በዓላት ጋር"),
    "calendar_help_hebrew": "Hebrew — ቀኑ በቋሚው የቀን መቁጠሪያ፤ Rosh Hashanah፣ Pesach እና ሌሎች በዓላት",
    "calendar_help_icelandic": ("Misseristal — የጥንቱ የአይስላንድ የቀን መቁጠሪያ የበጋና የክረምት "
                                "ሳምንታት፣ ወራቱ (Harpa … Einmánuður)፣ የተሰየሙ ቀናቱና ጨረቃዎቹ"),
    "calendar_help_almanac": "Old Farmer's Almanac — በጨረቃ መሠረት የአትክልት ሥራና የሶሉናር ጊዜያት",
    "calendar_help_none": "ቋንቋው ምንም ቢሆን የቀን መቁጠሪያ መስመሮች የሉም",
    "calendar_help_auto": "የተቀመጠውን የቀን መቁጠሪያ አጥፋና ቋንቋውን ተከተል",
    "calendar_natural": ("chinese ከ--lang zh ጋር፣ japanese ከja ጋር፣ korean ከko ጋር፣ vietnamese "
                         "ከvi ጋር፣ thai ከth ጋር፣ islamic ከfa ወይም ar ጋር፣ hebrew ከhe ጋር፣ icelandic "
                         "ከis ጋር፤ አለበለዚያ none"),
    "calendar_set_none": "የቀን መቁጠሪያው ጠፍቷል፤ የጨረቃ ፓነሉ የደረጃ መስመሮችን ብቻ ይይዛል",
    "calendar_set_lunisolar": ("የቀን መቁጠሪያው {choice} ሆኗል: የጨረቃ እይታ በሁሉም ቋንቋዎች የጨረቃ "
                               "ቀኑን፣ የፀሐይ ወቅቱንና ቀጣዩን በዓል ያሳያል"),
    "calendar_set_hawaiian": ("የቀን መቁጠሪያው {choice} ሆኗል: የጨረቃ እይታ በሁሉም ቋንቋዎች እያንዳንዱን "
                              "ሌሊት ይሰይማል — pō mahina፣ anahulu እና ምክሩ"),
    "calendar_set_samoan": ("የቀን መቁጠሪያው {choice} ሆኗል: የጨረቃ እይታ በሁሉም ቋንቋዎች እያንዳንዱን "
                            "ሌሊት እንደ American Samoa የጨረቃ ቀን መቁጠሪያ ይሰይማል (Masina Fou … "
                            "Masina Maunā)"),
    "calendar_set_chamorro": ("የቀን መቁጠሪያው {choice} ሆኗል: የጨረቃ እይታ በሁሉም ቋንቋዎች እያንዳንዱን "
                              "ሌሊት እንደ Guam የጨረቃ ቀን መቁጠሪያ ይሰይማል (Sinahen Håcha … Sinahi)"),
    "calendar_set_refaluwasch": ("የቀን መቁጠሪያው {choice} ሆኗል: የጨረቃ እይታ በሁሉም ቋንቋዎች "
                                 "እያንዳንዱን ሌሊት እንደ CNMI የጨረቃ ቀን መቁጠሪያ ይሰይማል፣ CHamoru "
                                 "ስምና Refaluwasch ስም ጎን ለጎን"),
    "calendar_set_islamic": ("የቀን መቁጠሪያው {choice} ሆኗል: የጨረቃ እይታ በሁሉም ቋንቋዎች የሂጅራ ቀኑን "
                             "(Umm al-Qura)፣ ቀጣዩን ወርና ቀጣዩን በዓል ያሳያል"),
    "calendar_set_hebrew": ("የቀን መቁጠሪያው {choice} ሆኗል: የጨረቃ እይታ በሁሉም ቋንቋዎች የዕብራይስጥ "
                            "ቀኑን፣ ቀጣዩን ወርና ቀጣዩን በዓል ያሳያል"),
    "calendar_set_icelandic": ("የቀን መቁጠሪያው {choice} ሆኗል: የጨረቃ እይታ በሁሉም ቋንቋዎች የጥንቱን "
                               "የአይስላንድ የቀን መቁጠሪያ የበጋ ወይም የክረምት ሳምንት፣ ወሩን፣ የተሰየሙ "
                               "ቀናትንና ጨረቃዎችን ያሳያል"),
    "calendar_set_thai": ("የቀን መቁጠሪያው {choice} ሆኗል: የጨረቃ እይታ በሁሉም ቋንቋዎች የጨረቃ ቀኑን፣ "
                          "ቀጣዩን วันพระ እና ቀጣዩን በዓል ያሳያል"),
    "calendar_set_almanac": ("የቀን መቁጠሪያው {choice} ሆኗል: የጨረቃ እይታ በሁሉም ቋንቋዎች Old Farmer's "
                             "Almanac የሚለውን የአትክልት ሕግና የዕለቱን የሶሉናር ጊዜያት ያሳያል"),
    "calendar_auto": ("የቀን መቁጠሪያው auto ሆኗል (chinese ከ--lang zh ጋር፣ japanese ከja ጋር፣ korean "
                      "ከko ጋር፣ vietnamese ከvi ጋር፣ thai ከth ጋር፣ islamic ከfa ወይም ar ጋር፣ hebrew "
                      "ከhe ጋር፣ icelandic ከis ጋር፤ አለበለዚያ none)"),

    "hours_description": "sunshine ቀኑን የሚያነብበትን የሰዓት ሥርዓት አሳይ ወይም አዘጋጅ",
    "hours_help_halachic": "zmanim እንደ Gr\"a: ከፀሐይ መውጫ እስከ መግቢያ በአሥራ ሁለት፣ ከቀኑ ምልክቶች ጋር",
    "hours_help_halachic_mga": "zmanim እንደ Magen Avraham: alot እና tzeit መካከል፣ በሁለቱም በኩል 72 ደቂቃ",
    "hours_help_roman": "በቀን አሥራ ሁለት horae፣ በሌሊት አራት vigiliae",
    "hours_help_japanese": "不定時法 — ስድስት የቀን koku እና ስድስት የሌሊት፣ Edo ደወሎች እንደሚመቱት",
    "hours_help_islamic": "የሰላት ሰዓቶች (Fajr … Isha) በአገሪቱ ስምምነት፣ እና የረመዳን ጾም",
    "hours_help_islamic_hanafi": "ያው፣ Hanafi Asr",
    "hours_help_islamic_shafii": "ያው፣ Shafi'i Asr",
    "hours_help_method": "ስምምነት: {name}",
    # Swahili time counts the hours as Ethiopian time does
    "hours_help_swahili": ("የስዋሂሊ ሰዓት፣ እንደ ኢትዮጵያ ሰዓት አቆጣጠር: saa 1 asubuhi ከጠዋቱ 1 ሰዓት "
                           "ነው፣ saa 1 usiku ከምሽቱ 1 ሰዓት"),
    "hours_help_none": "ቋንቋው ምንም ቢሆን ሰዓት የለም",
    "hours_help_auto": "የተቀመጡትን ሰዓቶች አጥፋና ቋንቋውን ተከተል",
    "hours_natural": "swahili ከ--lang sw ጋር፣ አለበለዚያ none",
    "hours_run_to_choose": "ቀኑን በአንዱ ለማንበብ {commands} ያሂዱ።",
    "hours_run_auto": "ቅንብሩን ለማጥፋት '{command}' ያሂዱ።",
    "hours_set_none": "ሰዓቶቹ ጠፍተዋል፤ sunshine የሲቪል ሰዓቱን ይይዛል",
    "hours_set_halachic": ("ሰዓቶቹ {choice} ሆነዋል: sunshine ቀኑን እንደ Gr\"a zmanim ያነባል: ከፀሐይ "
                           "መውጫ እስከ መግቢያ አሥራ ሁለት ሰዓት፣ የቀኑ ምልክቶችም (alot … tzeit)"),
    "hours_set_halachic_mga": ("ሰዓቶቹ {choice} ሆነዋል: sunshine ቀኑን እንደ Magen Avraham zmanim "
                               "ያነባል: alot እና tzeit መካከል አሥራ ሁለት ሰዓት፣ ከፀሐይ በሁለቱም በኩል "
                               "72 ደቂቃ"),
    "hours_set_roman": ("ሰዓቶቹ {choice} ሆነዋል: sunshine ቀኑን በቀኑ አሥራ ሁለት horae እና በሌሊቱ አራት "
                        "vigiliae ያነባል"),
    "hours_set_japanese": ("ሰዓቶቹ {choice} ሆነዋል: sunshine ቀኑን በስድስቱ የቀንና የሌሊት koku ያነባል "
                           "(明六つ … 暮六つ)፣ Edo ደወሎች እንደመቱት"),
    "hours_set_islamic": ("ሰዓቶቹ {choice} ሆነዋል: sunshine ቀኑን በሰላት ሰዓቶች (Fajr … Isha) በአገሪቱ "
                          "ስምምነት ያነባል፣ የረመዳን ጾምንም"),
    "hours_set_swahili": ("ሰዓቶቹ {choice} ሆነዋል: sunshine ቀኑን በስዋሂሊ ሰዓት ያነባል: ከጠዋቱ 12 ሰዓት "
                          "ጀምሮ አሥራ ሁለት ሰዓት፣ ከምሽቱ 12 ሰዓት ጀምሮ አሥራ ሁለት፣ saa 1 asubuhi "
                          "ከጠዋቱ 1 ሰዓት ነው"),
    "hours_set_islamic_hanafi": ("ሰዓቶቹ {choice} ሆነዋል: sunshine ቀኑን በሰላት ሰዓቶች ያነባል፣ "
                                 "Hanafi መዝሀብ ዘግየት ያለው Asr"),
    "hours_set_islamic_shafii": ("ሰዓቶቹ {choice} ሆነዋል: sunshine ቀኑን በሰላት ሰዓቶች ያነባል፣ "
                                 "Shafi'i መዝሀብ Asr፣ አገሩ ምንም ቢሆን"),
    "hours_set_method": ("ሰዓቶቹ {choice} ሆነዋል: sunshine ቀኑን በሰላት ሰዓቶች ያነባል፣ ስምምነት: "
                         "{name}፣ አገሩ ምንም ቢሆን"),
    "hours_auto": "ሰዓቶቹ auto ሆነዋል (swahili ከ--lang sw ጋር፣ አለበለዚያ none)",

    "culture_description": ("sky የሚስለውን የሰማይ ባህል አሳይ ወይም አዘጋጅ: የማንን ህብረ ከዋክብትና "
                            "የኮከብ ስሞች እንደሚጠቀም"),
    "culture_help_none": "ቋንቋው ምንም ቢሆን IAU ሰማይ",
    "culture_help_auto": "የተቀመጠውን ባህል አጥፋና ቋንቋውን ተከተል",
    "culture_natural": "chinese ከ--lang zh ጋር፤ አለበለዚያ IAU ሰማይ",
    "culture_run_to_fix": "አንዱን ቋሚ ለማድረግ 'linecast culture NAME' ያሂዱ፤ 'linecast culture --help' ይዘረዝራቸዋል።",
    "culture_set_none": "ባህሉ ጠፍቷል፤ ሰማዩ IAU ህብረ ከዋክብትንና ስሞችን ይይዛል",
    "culture_set": "ባህሉ {choice} ሆኗል: ሰማዩ በሁሉም ቋንቋዎች ህብረ ከዋክብትንና የኮከብ ስሞችን ይስላል: {title}",
    "culture_auto": "ባህሉ auto ሆኗል (chinese ከ--lang zh ጋር፤ አለበለዚያ IAU ሰማይ)",
}


DOCTOR = {
    "paths": "ዱካዎች",
    "terminal": "ተርሚናል",
    "preferences": "ምርጫዎች",
    "environment": "አካባቢ",
    "providers": "አቅራቢዎች",
    "version": "ስሪት",
    "platform": "መድረክ",
    "install": "ጭነት",
    "settings": "ቅንብሮች",
    "cache": "መሸጎጫ",
    "map_tiles": "የካርታ ንጣፎች",
    "color": "ቀለም",
    "size": "መጠን",
    "icons": "አዶዎች",
    "glyph_check": "የምልክት ፍተሻ",
    "glyph_width": "የምልክት ስፋት",
    "theme": "ገጽታ",
    "right_to_left": "ከቀኝ ወደ ግራ",
    "script_check": "የፊደል ፍተሻ",
    "units": "አሃዶች",
    "wind": "ንፋስ",
    "clock": "ሰዓት",
    "dewpoint": "የጤዛ ነጥብ",
    "week": "ሳምንት",
    "dates": "ቀኖች",
    "digits": "አሃዞች",
    "location": "ቦታ",
    "language": "ቋንቋ",
    "calendar": "የቀን መቁጠሪያ",
    "culture": "ባህል",
    "hours": "ሰዓቶች",
    "install_temporary": "ጊዜያዊ (get.sh)፤ ለማቆየት `pip install linecast`",
    "settings_exists": "አለ፤ {keys}",
    "settings_ignored": "{name} (ችላ ተብሏል)",
    "settings_no_keys": "ቁልፎች የሉም",
    "not_created": "ገና አልተፈጠረም",
    "cache_exists": "አለ፤ {count} ፋይል፣ {size}",
    "more_than": "ከ{count} በላይ",
    "cache_writable": "ሊጻፍበት ይችላል",
    "cache_not_writable": "ሊጻፍበት አይችልም ({reason})",
    "map_tiles_size": "ከዚህ ውስጥ {size} (ገደብ {cap}፣ maps ሲጀምር ይጸዳል)",
    "cache_legacy": "የቀድሞው ቦታ፤ ይህ ሲወገድ ~/Library/Caches/linecast ይተካዋል",
    "size_unknown": "አይታወቅም (ተርሚናል አይደለም)",
    "unset": "አልተዘጋጀም",
    "set": "ተዘጋጅቷል",
    "not_tty": "stdout tty አይደለም",
    "theme_classic": "ቋሚ ቀለሞች (--classic-colors)",
    "theme_probed": "የተርሚናሉ ቀለሞች (ተጠይቋል)",
    "theme_not_tty": "ቋሚ ቀለሞች (አልተጠየቀም: stdout tty አይደለም)",
    "theme_no_answer": "ቋሚ ቀለሞች (ተርሚናሉ ለጥያቄው መልስ አልሰጠም)",
    "theme_tmux": "{name} ውስጥ፤ የተርሚናል ቀለሞችን ማስተላለፍ tmux 3.6 ወይም አዲስ ይፈልጋል",
    "icons_nerd": "nerd font (ይህ ተርሚናል ምልክቶቹን አብሮ ይዟል)",
    "icons_emoji": "emoji (በይነተገናኝ ተርሚናል፤ ቅርጸ ቁምፊዎ Nerd Font ከሆነ 'linecast icons nerd' ያሂዱ)",
    "icons_plain_not_tty": "plain (stdout tty አይደለም)",
    "icons_plain_console": "plain (ይህ ኮንሶል ኢሞጂ እንደሚስል አይታወቅም፤ 'linecast icons' ስብስብ ይመርጣል)",
    "glyphs_measured": "የዚህ ተርሚናል የራሱ መልሶች",
    "glyphs_assumed": "የተገመተ፤ ተርሚናሉ ለጥያቄው መልስ አልሰጠም",
    "bidi_off": "አልተደረደረም (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("ተርሚናሉ (LINECAST_BIDI=terminal) እያንዳንዱን ክፍል ይደረድራል፣ ፊደሎቹንም "
                          "ያያይዛል፤ linecast ቦታውን ያዘጋጃል"),
    "bidi_terminal_known": "{terminal} እያንዳንዱን ክፍል ይደረድራል፣ ፊደሎቹንም ያያይዛል፤ linecast ቦታውን ያዘጋጃል",
    "bidi_misplaces": ("{terminal} ከቀኝ ወደ ግራ ከሚጻፍ ጽሑፍ በኋላ ያለውን በጣም ወደ ቀኝ ያደርገዋል፣ "
                       "linecast ሊያስተካክለው አይችልም: ለፋርስኛ፣ ለዓረብኛ ወይም ለዕብራይስጥ ሌላ "
                       "ተርሚናል ይጠቀሙ"),
    "bidi_reads_backwards": ("ፋርስኛ፣ ዓረብኛ ወይም ዕብራይስጥ ወደ ኋላ ከተነበበ፣ የተርሚናሉ bidi አቀራረብ "
                             "ጠፍቷል: LINECAST_BIDI=linecast ያዘጋጁ"),
    "bidi_linecast": "linecast ፊደሎቹን ይደረድራል፣ ያያይዛል፣ ተርሚናሉም እንደተላኩ እንዲስላቸው ይጠይቃል",
    "bidi_tmux": "tmux ውስጥ ጥያቄው ውጫዊውን ተርሚናል የሚደርሰው 'set -g allow-passthrough on' ሲኖር ብቻ ነው",
    "tides_units": "ማዕበል {units} ({source})",
    # The Ethiopic semicolon, as BBC Amharic writes it
    "joiner": "፤ ",
    "location_auto": "auto (በIP አድራሻ)",
    "nothing_set": "ምንም አልተዘጋጀም",
    "providers_skipped": "ተዘሏል (--offline)",
}
