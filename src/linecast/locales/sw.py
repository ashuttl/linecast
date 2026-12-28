"""Swahili.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Kiswahili"


SETTINGS = {
    "absolute_seasons": True,
    # Swahili time: the hours counted from dawn, saa moja at seven.
    "hours": "swahili",
}


# glibc sw_TZ (Kamusi): compact labels keep the Juma- days distinct.
DAY_NAMES = ["J3", "J4", "J5", "Alh", "Ij", "J1", "J2"]


FULL_DAY_NAMES = ["Jumatatu", "Jumanne", "Jumatano", "Alhamisi", "Ijumaa", "Jumamosi", "Jumapili"]


MONTHS = ["Jan", "Feb", "Mac", "Apr", "Mei", "Jun", "Jul", "Ago", "Sep", "Okt", "Nov", "Des"]
FULL_MONTHS = ["Januari", "Februari", "Machi", "Aprili", "Mei", "Juni",
               "Julai", "Agosti", "Septemba", "Oktoba", "Novemba", "Desemba"]


# Swahili has no names of its own for the Solar Hijri months, so they
# stay as English transliterates them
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


MOON_PHASES = ["Mwezi mpya", "Hilali inayoongezeka", "Robo ya kwanza", "Mwezi unaoongezeka", "Mwezi mpevu", "Mwezi unaopungua", "Robo ya mwisho", "Hilali inayopungua"]


HELP = {
    "settings": "mipangilio",
    "save_settings": "Hifadhi mabadiliko",
    "unsaved": "haijahifadhiwa",
    "saved": "imehifadhiwa",
    "settings_saved": "Imehifadhiwa kama chaguomsingi.",
    "hint_colors": "rangi",
    "hint_mode": "hali",
    "hint_view": "badili mwonekano",
    "weather_views": "utabiri / mwezi / mwaka",
    "month_colors": "halijoto / tofauti na wastani",
    "history_refresh": "sasisha historia ya kila saa",
    "hint_help": "msaada",
    "key_wheel": "gurudumu",
    "key_space": "space",
    "key_hover": "elekeza kishale",
    "key_click": "bofya",
    "key_drag": "buruta",
    "key_enter": "enter",
    "forecast": "pitia utabiri",
    "now": "rudi sasa",
    "alert": "soma onyo",
    "radar_hover": "soma maonyo, joto na upepo",
    "browser": "fungua onyo kwenye kivinjari",
    "refresh": "sasisha utabiri",
    "time30": "sogeza muda kwa dakika 30",
    "time15": "sogeza muda kwa dakika 15",
    "year": "mwonekano wa siku / mwaka",
    "bar_colors": "rangi za pau",
    "sun_times": "nyakati za jua kuchomoza na kutua",
    "turn_moon": "zungusha mwezi",
    "hide_text": "ficha / onyesha maandishi",
    "calendar": "mwonekano wa mwezi / kalenda",
    "months": "sogeza kwa mwezi mmoja",
    "years": "sogeza kwa mwaka mmoja",
    "days": "sogeza kwa siku moja",
    "ends": "mwanzo / mwisho",
    "tide_views": "mwonekano wa siku / mwezi / mwaka / muundo",
    "tide_views_no_year": "mwonekano wa siku / mwezi",
    "tide_times": "kimo cha maji saa hiyo",
    "moon_times": "awamu na nyakati za kuchomoza / kutua",
    "day": "fungua siku katika mwonekano wa mwezi",
    "look": "angalia pande zote",
    "target": "nenda kwenye lengo; tena kuchomoza",
    "figures": "maumbo / majina ya makundinyota",
    "cultures": "tamaduni za anga",
    "calendars": "kalenda za jadi",
    "play_time": "pitisha muda: saa / siku / wiki kwa sekunde",
    "compass": "elekea Kas, Kas-Mas, Mas, Kus-Mas, Kus, Kus-Magh, Magh, Kas-Magh",
    "zenith": "angalia juu kabisa",
    "moon": "elekea mwezi ukiwa juu ya upeo",
    "frames": "sogeza picha na usitishe",
    "play": "cheza / sitisha (kusitisha hurudi sasa)",
    "temperature": "tabaka la joto",
    "wind": "tabaka la upepo",
    "alerts": "tabaka la maonyo",
    "theme": "chagua mandhari",
    "satellite": "rada / setilaiti",
    "help_title": "vitufe",
    "help_close": "esc funga",
    "help_pan": "sogeza",
    "help_hover": "tambua",
    "help_zoom": "kuza",
    "help_search": "tafuta",
    "help_keys": "orodha hii",
    "help_quit": "toka",
}


WEATHER = {
    "month_temperature": "Halijoto ya kila saa",
    "month_departure": "Tofauti na wastani wa kila saa wa {span}",
    "month_from_average": "{value} tofauti na wastani",
    "month_at_average": "wastani",
    "month_estimate": "Makadirio ya hivi karibuni ya modeli",
    "month_repeat": "Saa iliyorudiwa: wastani wa vipimo viwili",
    "month_small": "Mwonekano huu unahitaji angalau safu wima {cols} na mistari {rows}.",
    "month_loading": "Inapakia historia ya kila saa…",
    "month_unavailable": "Historia ya kila saa haipatikani.",
    "month_partial": "Sehemu ya historia ya kila saa haipatikani.",
    "month_average": "Wastani: saa ileile, tarehe ndani ya siku saba, miaka kumi.",
    "month_rows": "Siku mbili kwa mstari katika madirisha mafupi; elekeza kishale kusoma zote.",
    "month_missing": "Saa zinazokosekana huachwa wazi; saa zilizorudiwa hutumia wastani.",
    "month_extremes": "Safu ya kulia: thamani ya chini na ya juu ya kila saa katika kila mstari.",
    "today": "Leo",
    "today_short": "Leo",
    "forecast_stale": "Utabiri huu ni wa {day}; mpya haukupatikana.",
    "forecast_stale_at": "Utabiri huu ni wa {day}; mpya haukupatikana saa {time}.",
    "forecast_fetching": "Inatafuta utabiri mpya…",
    "loading": "Inapakia",
    "alerts_unavailable": "Maonyo hayakuweza kuangaliwa.",
    "alerts_stale": "Maonyo ya {when}; mapya hayakupatikana.",
    "retry_run": "Endesha tena kujaribu upya.",
    "retry_key": "Bonyeza r kujaribu tena.",
    "credit_forecast": "Taarifa za hali ya hewa kutoka {source}",
    "credit_alerts": "Maonyo kutoka {source}",
    "credit_current": "Hali ya hewa ya sasa kutoka {source}",
    "credit_observed": "Imeonekana saa {time} katika {place}, umbali wa {distance}",
    "metric_unit_sep": "\u00a0",
    "feels": "ni kama",
    "wind": "Upepo",
    "gusts": "upepo mkali",
    "humidity": "Unyevunyevu",
    "chance": "uwezekano wa {p}",
    "chance_of": "uwezekano wa {p} wa {what}",
    "amount_between": "{amount} kati ya {a} na {b}",
    "amount_all_day": "{amount} kwa siku nzima",
    "cloud": "Mawingu {p}",
    "heaviest_around": "kali zaidi karibu saa {time}",
    "dew_pt": "Kiwango cha umande",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    "until": "hadi {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Unyevunyevu mwingi unaongeza hisia ya joto",
    "feels_sun": "Jua linaongeza hisia ya joto",
    "feels_wind": "Upepo unaongeza hisia ya baridi",
    "feels_dry": "Hewa kavu inaongeza hisia ya baridi",
    "same_temp": "karibu sawa na cha {ref_day}",
    "bit_warmer": "juu kidogo kuliko cha {ref_day}",
    "bit_cooler": "chini kidogo kuliko cha {ref_day}",
    "warmer": "juu kuliko cha {ref_day}",
    "cooler": "chini kuliko cha {ref_day}",
    "much_warmer": "juu sana kuliko cha {ref_day}",
    "much_cooler": "chini sana kuliko cha {ref_day}",
    "today_subj": "Kiwango cha juu cha joto leo",
    "tomorrow_subj": "Kiwango cha juu cha joto kesho",
    "yesterday": "jana",
    "today_ref": "leo",
    "will_be": "{subject} kitakuwa {comparison}",
    "ending": "{desc} itaisha {time}",
    "continuing": "{desc} itaendelea siku nzima",
    "ending_becoming": "{desc} itageuka kuwa {peak} {peak_time} na kuisha {time}",
    "continuing_becoming": "{desc} itageuka kuwa {peak} {peak_time} na itaendelea siku nzima",
    "starting": "{desc} inatarajiwa kuanza {time}",
    "starting_becoming": "{desc} inatarajiwa kuanza {time} na kugeuka kuwa {peak} {peak_time}",
    "ending_ma": "{desc} yataisha {time}",
    "continuing_ma": "{desc} yataendelea siku nzima",
    "starting_ma": "{desc} yanatarajiwa kuanza {time}",
    "starting_becoming_ma": "{desc} yanatarajiwa kuanza {time} na kugeuka kuwa {peak} {peak_time}",
    "ending_becoming_ma": "{desc} yatageuka kuwa {peak} {peak_time} na kuisha {time}",
    "continuing_becoming_ma": "{desc} yatageuka kuwa {peak} {peak_time} na yataendelea siku nzima",
    "shortly": "baada ya muda mfupi",
    "in_about_an_hour": "baada ya muda wa saa moja hivi",
    "in_a_couple_hours": "baada ya muda wa saa mbili au tatu",
    "around": "karibu saa {time}",
    # Tomorrow's hours and a span of hours, for rain and snow: "kesho
    # kuanzia saa moja asubuhi hadi saa nne asubuhi".  Noon and
    # midnight are hours like the rest, "saa sita mchana"
    "around_tomorrow": "kesho karibu saa {time}",
    "span_hours": "kuanzia saa {start} hadi saa {end}",
    "span_hours_tomorrow": "kesho kuanzia saa {start} hadi saa {end}",
    # From the small hours into the morning: the Swahili day turns at
    # dawn, so the night is the one that leads into tomorrow
    "span_hours_overnight": "usiku wa kuamkia kesho kuanzia saa {start} hadi saa {end}",
    "same_time": "wakati huo huo",
    "overnight": "usiku wa manane",
    "early_tomorrow_morning": "kesho asubuhi na mapema",
    "tomorrow_morning": "kesho asubuhi",
    "tomorrow_afternoon": "kesho mchana",
    "tomorrow_evening": "kesho jioni",
    "on_day": "{day}",
    "past_precip": "Katika saa 24\u00a0zilizopita kumenyesha {ptype} ya {amt}",
    "snow": "theluji",
    "rain": "mvua",
    "mixed_precip": "mvua na theluji",
    "Snow": "Theluji",
    "Rain": "Mvua",
    "Mix": "Mchanganyiko",
    "alert_unnamed": "Haijulikani",
    "q_to_close": "q kufunga",
    "o_to_open": "o kufungua kwenye kivinjari",
    "scroll": "sogeza",
    "space_to_now": "space kurudi sasa",
    "hist_near_avg": "karibu na wastani",
    "hist_above_avg": "{diff} juu ya wastani",
    "hist_below_avg": "{diff} chini ya wastani",
    "avg": "wastani",
    "of_water": "maji {amt}",
    "degrees": "nyuzi\u00a0{n}",
    "warmer_by": "juu kwa {diff} kuliko cha {ref_day}",
    "cooler_by": "chini kwa {diff} kuliko cha {ref_day}",
    "starting_chance": "Kuna uwezekano wa {desc} {time}",
    "starting_chance_ma": "Kuna uwezekano wa {desc} {time}",
    "starting_chance_becoming": "Kuna uwezekano wa {desc} {time}, itakayogeuka kuwa {peak} {peak_time}",
    "starting_chance_becoming_ma": "Kuna uwezekano wa {desc} {time}, yatakayogeuka kuwa {peak} {peak_time}",
    "starting_sure": "{desc} itaanza {time}",
    "starting_sure_ma": "{desc} yataanza {time}",
    "starting_sure_becoming": "{desc} itaanza {time} na kugeuka kuwa {peak} {peak_time}",
    "starting_sure_becoming_ma": "{desc} yataanza {time} na kugeuka kuwa {peak} {peak_time}",
    "continuing_night": "{desc} itaendelea usiku kucha",
    "continuing_night_ma": "{desc} yataendelea usiku kucha",
    "continuing_night_becoming": "{desc} itageuka kuwa {peak} {peak_time} na itaendelea usiku kucha",
    "continuing_night_becoming_ma": "{desc} yatageuka kuwa {peak} {peak_time} na yataendelea usiku kucha",
    "more_later": "{desc} itarudi {time}",
    # Over a span of hours, or likely in a part of the day, nothing
    # "starts": "Mvua inatarajiwa kuanzia saa kumi na moja jioni hadi
    # saa mbili usiku"
    "starting_span": "{desc} inatarajiwa {time}",
    "starting_span_ma": "{desc} yanatarajiwa {time}",
    "starting_span_vi": "{desc} vinatarajiwa {time}",
    "starting_span_becoming": "{desc} inatarajiwa {time} na kugeuka kuwa {peak} {peak_time}",
    "starting_span_becoming_ma": "{desc} yanatarajiwa {time} na kugeuka kuwa {peak} {peak_time}",
    "starting_span_becoming_vi": "{desc} vinatarajiwa {time} na kugeuka kuwa {peak} {peak_time}",
    "starting_sure_span": "Kutakuwa na {desc} {time}",
    # The infinitive agrees with any noun the sentence has come to
    "starting_ending": "{sentence}, kisha kuisha {time}",
    # "Kufikia wakati huo", for a deadline the sentence before has named
    "same_time_by": "wakati huo",
    "snow_about": "takriban {amt}",
    "snow_about_inch": "takriban 1″",
    "snow_under_inch": "chini ya 1″",
    "snow_by": "Kufikia {time}, theluji ya {amount} itakuwa imerundikana",
    "snow_first": "Kabla ya hapo, theluji ya {amount} itakuwa imerundikana",
    "snow_more_ending": "{sentence}, kukiwa na ongezeko la {amount}",
    "snow_more_by": "{sentence}, na kuongezeka kwa {amount} kufikia {time}",
    "snow_in_all": "{sentence}, jumla ya {amount}",
    # Ukungu is u-class whatever the weather does, so the fog
    # sentences take one form; the _ma variants are the rain's.
    "fog_ending": "Ukungu utatoweka {time}",
    "fog_continuing": "Ukungu utaendelea siku nzima",
    "fog_continuing_night": "Ukungu utaendelea usiku kucha",
    "fog_starting": "Kutakuwa na ukungu {time}",
    "fog_starting_ending": "Kutakuwa na ukungu {time}, utatoweka {end}",
    "then_early_morning": "asubuhi na mapema",
    "then_morning": "asubuhi",
    "then_later_morning": "baadaye asubuhi",
    "then_afternoon": "mchana",
    "then_later_afternoon": "baadaye mchana",
    "then_evening": "jioni",
    "then_later_evening": "baadaye jioni",
    "this_morning": "leo asubuhi",
    "this_afternoon": "leo mchana",
    "this_evening": "leo jioni",
    "tonight": "leo usiku",
    "sky_clearing": "Mawingu yatatawanyika {time}",
    "sky_clouding": "Mawingu yatatanda {time}",
    "on_full_day": "{day}",
    "rain_next_chance": "Kuna uwezekano wa {desc} {time}",
    "rain_next_likely": "Kuna uwezekano mkubwa wa {desc} {time}",
    "rain_next": "Kutakuwa na {desc} {time}",
    "on_two_days": "{first} na {second}",
    "from_day_to_day": "kuanzia {first} hadi {last}",
    "rain_run_heaviest": "{sentence}, hasa {day}",
    "tomorrow_and_day": "kesho na {second}",
    "from_tomorrow_to_day": "kuanzia kesho hadi {last}",
    "on_tomorrow": "kesho",
    "rain_run_with": "{sentence}, pamoja na {with} {day}",
    "rain_run_then": "{sentence}, kisha {with} {day}",
    "rain_run_heaviest_with": "{sentence}, hasa {day} pamoja na {with}",
    "gusts_to": "Upepo mkali wa hadi {speed} unatarajiwa {time}",
    "with_gusts": "{sentence}, pamoja na upepo mkali wa hadi {speed}",
    "freeze_tonight": "Joto litashuka chini ya kiwango cha kuganda {time}, hadi {temp}",
    "freeze_light": "Joto litashuka chini ya kiwango cha kuganda {time}",
    "feels_ahead_hot": "Joto litahisika kama {temp} {time}",
    "feels_ahead_hot_humid": "Unyevunyevu mwingi utafanya joto lihisike kama {temp} {time}",
    "feels_ahead_hot_sun": "Jua litafanya joto lihisike kama {temp} {time}",
    "feels_ahead_cold": "Baridi itahisika kama {temp} {time}",
    "feels_ahead_cold_wind": "Upepo utafanya baridi ihisike kama {temp} {time}",
    "will_be_then": "Kiwango cha juu cha joto kitakuwa {comparison}",
    "high_up_to": "Joto litapanda hadi {temp} {time}",
    "high_only_up_to": "Joto litafika {temp} tu {time}",
    "highs_warmer": "Joto litaongezeka {day}",
    "highs_cooler": "Joto litapungua {day}",
    "highs_much_warmer": "Joto litaongezeka sana {day}",
    "highs_much_cooler": "Joto litapungua sana {day}",
    "highs_then_cooler": "{change}, kisha litapungua tena {then}",
    "highs_then_warmer": "{change}, kisha litaongezeka tena {then}",
    "unit_kmh": "km/saa",
    "more_later_ma": "{desc} yatarudi {time}",
    # Vipindi vya mvua, the showers, are ki-vi: "vitaanza"
    "ending_vi": "{desc} vitaisha {time}",
    "continuing_vi": "{desc} vitaendelea siku nzima",
    "ending_becoming_vi": "{desc} vitageuka kuwa {peak} {peak_time} na kuisha {time}",
    "continuing_becoming_vi": "{desc} vitageuka kuwa {peak} {peak_time} na vitaendelea siku nzima",
    "starting_vi": "{desc} vinatarajiwa kuanza {time}",
    "starting_becoming_vi": "{desc} vinatarajiwa kuanza {time} na kugeuka kuwa {peak} {peak_time}",
    "starting_chance_becoming_vi": "Kuna uwezekano wa {desc} {time}, vitakavyogeuka kuwa {peak} {peak_time}",
    "starting_sure_vi": "{desc} vitaanza {time}",
    "starting_sure_becoming_vi": "{desc} vitaanza {time} na kugeuka kuwa {peak} {peak_time}",
    "continuing_night_vi": "{desc} vitaendelea usiku kucha",
    "continuing_night_becoming_vi": "{desc} vitageuka kuwa {peak} {peak_time} na vitaendelea usiku kucha",
    "more_later_vi": "{desc} vitarudi {time}",
}


CONDITIONS = {
    0: "Anga safi",
    1: "Mawingu machache",
    2: "Mawingu kiasi",
    3: "Mawingu yametanda",
    45: "Ukungu",
    48: "Ukungu unaoganda",
    51: "Manyunyu mepesi",
    53: "Manyunyu",
    55: "Manyunyu mazito",
    56: "Manyunyu yanayoganda",
    57: "Manyunyu yanayoganda",
    61: "Mvua nyepesi",
    63: "Mvua",
    65: "Mvua kubwa",
    66: "Mvua inayoganda",
    67: "Mvua inayoganda",
    71: "Theluji nyepesi",
    73: "Theluji",
    75: "Theluji nzito",
    77: "Chembe za theluji",
    80: "Mvua nyepesi za vipindi",
    81: "Mvua za vipindi",
    82: "Mvua kubwa za vipindi",
    85: "Theluji za vipindi",
    86: "Theluji nzito za vipindi",
    95: "Mvua ya radi",
    96: "Mvua ya radi",
    99: "Mvua ya radi",
    "mostly_cloudy": "Mawingu mengi",
}


PRECIP = {
    51: "manyunyu mepesi",
    53: "manyunyu",
    55: "manyunyu mazito",
    56: "manyunyu yanayoganda",
    57: "manyunyu yanayoganda",
    61: "mvua nyepesi",
    63: "mvua",
    65: "mvua kubwa",
    66: "mvua inayoganda",
    67: "mvua inayoganda",
    71: "theluji nyepesi",
    73: "theluji",
    75: "theluji nzito",
    77: "theluji ya chembechembe",
    # Showers are spells of rain, "vipindi vya mvua", as TMA and KMD
    # write them: a ki-vi noun, whose verbs take the "_vi" templates.
    80: "vipindi vya mvua nyepesi",
    81: "vipindi vya mvua",
    82: "vipindi vya mvua kubwa",
    85: "vipindi vya theluji",
    86: "vipindi vya theluji nzito",
    95: "mvua ya radi",
    96: "mvua ya radi",
    99: "mvua ya radi",
}


PRECIP_CLASSES = {"_ma": {51, 53, 55, 56, 57}, "_vi": {80, 81, 82, 85, 86}}


LOCATIONS = {
    "locations": "Maeneo",
    "add": "Ongeza eneo",
    "clear": "Futa maeneo ya hivi karibuni",
    "loading": "Inapakia {name}…",
    "failed": "Haikuweza kupakia hali ya hewa ya {name}. Tafadhali jaribu tena.",
    "save": "Hifadhi {name} kama chaguomsingi",
    "saved": "{name} imehifadhiwa kama eneo chaguomsingi kwa mionekano yote.",
    "save_failed": "Haikuweza kuhifadhi eneo chaguomsingi. Tafadhali jaribu tena.",
    "place_failed": "Haikuweza kupakia {name}. Tafadhali jaribu tena.",
}


RADAR = {
    "loading": "inapakia…",
    "hint": "space cheza/sitisha · ←→ hatua · +/- kuza · buruta / wasd · 1 joto · 2 upepo · c mandhari · v setilaiti · q toka",
    "theme": "mandhari",
    "now": "sasa",
    "near": "{dist} {unit} {dir} mwa {name}",
    # Tanzania Institute of Education, Jiografia na Mazingira, Std 4, p. 26:
    # https://ol.tie.go.tz/uploaded_files/books/primary/Eng/Std4/Jiogefia_Mazingira/files/basic-html/page33.html
    "compass": "Kas Kas-Mas Mas Kus-Mas Kus Kus-Magh Magh Kas-Magh",
    "forecast": "utabiri",
    "echo_pct": "{pct}% mwangwi",
    "cloud_pct": "{pct}% mawingu",
    "water": "maji",
    "radar_unavailable": "rada haipatikani ({err})",
    "credit_model": "Modeli ya mvua ya {source} (hakuna rada hapa)",
    "no_frames": "hakuna picha za rada",
}


MAPS = {
    "hint": "wasd · v mwonekano · / tafuta · ? msaada",
    "hint_route": "r maelekezo · n futa",
    "credit_terrain": "Mandhari: {source}",
    "credit_lights": "Taa: {source}",
    "credit_clouds": "Mawingu: {source}",
    "credit_lake_depths": "Kina: {source}",
    "credit_directions": "Maelekezo: {source}",
    "unavailable": "mandhari haipatikani ({err})",
    "streets_unavailable": "ramani za mitaa hazipatikani ({err})",
    "offline": "hakuna ramani",
    "mode_terrain": "mandhari",
    "mode_street": "mitaa",
    "sun_over": "jua juu ya {place}",
    "search_prompt": "tafuta maeneo",
    "search_dest_prompt": "tafuta unakoenda",
    "search_origin_prompt": "tafuta unakoanzia",
    "search_hint": "↑↓ chagua · enter nenda · esc funga",
    "search_none": "hakuna matokeo",
    "search_error": "utafutaji haupatikani",
    "dir_wait": "inatafuta njia…",
    "dir_none": "hakuna njia",
    "dir_unavailable": "maelekezo hayapatikani",
    "profile_car": "kuendesha gari",
    "profile_bike": "kuendesha baiskeli",
    "profile_foot": "kutembea",
    "dir_from": "kutoka",
    "dir_to": "kwenda",
    "dir_mode": "namna",
    "steps_hint": "↑↓ hatua · esc funga",
    "help_zoom_pointer": "kuza kwenye kishale",
    "help_reset": "rudi mwanzo",
    "help_view": "mitaa · mandhari",
    "help_labels": "majina na mistari",
    "help_sky": "mwanga wa mchana · mawingu",
    "sky_daylight": "mwanga wa mchana",
    "sky_clouds": "mawingu",
    "help_spin": "zungusha dunia",
    "help_directions": "maelekezo",
    "help_origin": "weka mwanzo",
    "help_profile": "namna ya kusafiri",
    "poi_airport": "uwanja wa ndege",
    "poi_peak": "kilele",
    "poi_station": "kituo",
    "poi_hospital": "hospitali",
    "poi_civic": "umma · shule",
    "poi_lodging": "malazi",
    "poi_notable": "makumbusho · kivutio",
    "poi_worship": "mahali pa ibada",
    "poi_ferry": "kivuko · bandari ya boti",
    "poi_other": "mahali",
    "poi_capital": "mji mkuu",
    "hov_motorway": "barabara ya mwendokasi",
    "hov_ramp": "kiunganishi cha barabara",
    "hov_trunk": "barabara kuu",
    "hov_primary": "barabara ya msingi",
    "hov_secondary": "barabara ya pili",
    "hov_minor": "mtaa",
    "hov_service": "barabara ya huduma",
    "hov_path": "njia",
    "hov_rail": "reli",
    "hov_transit": "njia ya usafiri",
    "hov_ferry": "kivuko",
    "hov_river": "mto",
    "hov_stream": "kijito",
    "hov_runway": "njia ya kurukia ndege",
    "hov_taxiway": "njia ya ndege ardhini",
    "hov_border": "mpaka",
    "hov_coast": "pwani",
    "hov_water": "maji",
    "hov_park": "bustani",
    "hov_building": "jengo",
    "hov_urban": "eneo lililojengwa",
}


TIDES = {
    "space_to_now": "space kurudi sasa",
    "waves": "Mawimbi",
    "swell": "Mawimbi ya mbali",
    "water": "Maji",
    "tide_model": "Modeli ya Open-Meteo ya kujaa na kupwa",
    # A point of the model, in the station's slot
    "model_point": "Sehemu ya modeli",
    "station_id": "Kituo {id}",
    "loading": "Inapakia",
    "no_tides": "Hakuna utabiri wa kujaa na kupwa kwa {name}.",
    "load_failed": "Haikuweza kupakia kujaa na kupwa kwa {name}. Tafadhali jaribu tena.",
    "high": "Maji kujaa",
    "low": "Maji kupwa",
    "no_data": "Hakuna taarifa za kujaa na kupwa",
    "flood_stage": "kiwango cha mafuriko",
    "highest_on": "juu zaidi {h} {date}",
    "predicted": "utabiri",
    "measured": "kipimo",
    "modeled": "modeli",
    "makeup_headline": "Kinachosababisha kujaa na kupwa hapa",
    "makeup_twice": "Mara mbili kwa siku",
    "makeup_once": "Mara moja kwa siku",
    "makeup_moon": "Mwezi",
    "makeup_sun": "Jua",
    "makeup_distance": "Umbali wa mwezi",
    # "Tilt" is standing north or south of the equator; mwinamo would be a tilted axis.
    "makeup_moon_tilt": "Mwezi mbali na ikweta",
    "makeup_sun_tilt": "Jua mbali na ikweta",
    "makeup_key_size": "Kila kimo ni nusu ya tofauti kati ya kupwa na kujaa kutokana na chanzo hicho.",
    # Bahari kuu is also the open sea, so the ideal ocean is bahari ya kinadharia.
    "makeup_key_gain": "× hukilinganisha na kimo cha chanzo kilekile katika bahari ya kinadharia.",
    "makeup_key_sea": "Umbo na kina cha bahari ya hapa hubadilisha ukubwa wa kimo hicho.",
    "makeup_key_phases": "mwezi mpya, mwezi mpevu",
    # k for karibu.
    "makeup_mark_near": "k",
    "makeup_key_near": "mwezi karibu zaidi",
    "makeup_key_far": "mbali zaidi kaskazini, kusini",
    "makeup_key_equator": "juu ya ikweta",
}


SUNSHINE = {
    "today": "leo",
    "in_day": "baada ya siku {n}",
    "in_days": "baada ya siku {n}",
    "day_ago": "siku {n} iliyopita",
    "days_ago": "siku {n} zilizopita",
    "sky_night": "usiku",
    # TUKI's English-Swahili dictionary gives twilight as
    # "utusitusi wa asubuhi au jioni", the half-dark, where
    # mwangaza is brightness; and astronomical as "-a kifalaki".
    "sky_astronomical": "utusitusi wa kifalaki",
    "sky_nautical": "utusitusi wa kibaharia",
    "sky_civil": "utusitusi wa kiraia",
    "sky_day": "mchana",
    "midnight_sun": "jua la usiku wa manane",
    "polar_night": "usiku wa ncha ya dunia",
    "solar_noon": "adhuhuri ya jua",
    "sunrise": "jua kuchomoza",
    "sunset": "jua kutua",
}


HOURS = {
    "night": "usiku",
    "in_time": "baada ya {dur}",
    "koku": "koku 1",
    "fast": "mfungo",
    "midnight": "usiku wa manane",
    "iftar": "futari",
    "candles": "mishumaa",
    "candle_lighting": "kuwasha mishumaa",
    "koku_half": "{name} ½",
}


# The koku by the strokes of their bell, "kengele sita za macheo": a
# number after the time of day alone ("macheo sita") would count six
# sunrises, and "saa sita" is an hour of Swahili time.  In full with
# the hour of the animal, as ZODIAC names them.
EDO_HOURS = {
    # 明六つ
    "ake_mutsu": "kengele sita za macheo",
    "ake_mutsu_full": "kengele sita za macheo, saa ya Sungura",
    # 朝五つ
    "asa_itsutsu": "kengele tano za asubuhi",
    "asa_itsutsu_full": "kengele tano za asubuhi, saa ya Joka",
    # 朝四つ
    "asa_yotsu": "kengele nne za asubuhi",
    "asa_yotsu_full": "kengele nne za asubuhi, saa ya Nyoka",
    # 昼九つ
    "hiru_kokonotsu": "kengele tisa za adhuhuri",
    "hiru_kokonotsu_full": "kengele tisa za adhuhuri, saa ya Farasi",
    # 昼八つ
    "hiru_yatsu": "kengele nane za mchana",
    "hiru_yatsu_full": "kengele nane za mchana, saa ya Mbuzi",
    # 夕七つ
    "yuu_nanatsu": "kengele saba za jioni",
    "yuu_nanatsu_full": "kengele saba za jioni, saa ya Tumbili",
    # 暮六つ
    "kure_mutsu": "kengele sita za machweo",
    "kure_mutsu_full": "kengele sita za machweo, saa ya Jogoo",
    # 夜五つ
    "yoru_itsutsu": "kengele tano za usiku",
    "yoru_itsutsu_full": "kengele tano za usiku, saa ya Mbwa",
    # 夜四つ
    "yoru_yotsu": "kengele nne za usiku",
    "yoru_yotsu_full": "kengele nne za usiku, saa ya Nguruwe",
    # 夜九つ
    "yoru_kokonotsu": "kengele tisa za usiku wa manane",
    "yoru_kokonotsu_full": "kengele tisa za usiku wa manane, saa ya Panya",
    # 夜八つ
    "yoru_yatsu": "kengele nane za usiku",
    "yoru_yatsu_full": "kengele nane za usiku, saa ya Ng'ombe",
    # 暁七つ
    "akatsuki_nanatsu": "kengele saba za alfajiri",
    "akatsuki_nanatsu_full": "kengele saba za alfajiri, saa ya Simbamarara",
}


# The prayers by the names Swahili gives them (sala ya alfajiri, ya
# adhuhuri, ya alasiri, ya magharibi, ya isha); Imsak keeps its Arabic
# name, as East African Ramadhani timetables print it
PRAYERS = {
    "imsak": "Imsak",
    "fajr": "Alfajiri",
    "dhuhr": "Adhuhuri",
    "asr": "Alasiri",
    "maghrib": "Magharibi",
    "isha": "Isha",
}


MOON = {
    "illuminated": "{pct}% imeangazwa",
    "age": "siku ya {age} kati ya {total}",
    "lunar_age": "umri wa mwezi siku {age}",
    "up_now": "Uko juu sasa",
    "above_horizon": "{alt}° juu ya upeo wa macho",
    "below_horizon": "Chini ya upeo wa macho",
    "moonrise": "Mwezi kuchomoza",
    "moonset": "Mwezi kutua",
    "in_days": "baada ya siku {days}",
    "begins_at_sunset": "huanza jua linapotua",
    "in_time": "baada ya {dur}",
    "year_day": "Siku ya {n} kati ya {total}",
    "week_of_summer": "wiki ya {n} ya majira ya joto",
    "week_of_winter": "wiki ya {n} ya majira ya baridi",
    "light_of_moon": "mwezi unaoongezeka",
    "dark_of_moon": "mwezi unaopungua",
    "good_for": "Wakati mzuri wa {things}",
    "hold_off": "Subiri kabla ya {things}",
    "light_good": "kupanda mazao ya juu ya ardhi, kuunganisha miche, kupandikiza",
    "light_hold": "kupanda mazao ya mizizi",
    "dark_good": "kupanda mazao ya mizizi, kupogoa, kupalilia",
    "dark_hold": "kupanda mazao ya juu ya ardhi",
    "solunar_major": "Kipindi kikuu cha jua na mwezi",
    "solunar_minor": "kipindi kidogo",
    "spring_equinox": "Ikwinoksi ya Machi",
    "summer_solstice": "Solstisi ya Juni",
    "autumn_equinox": "Ikwinoksi ya Septemba",
    "winter_solstice": "Solstisi ya Desemba",
    "lunar_date": "mwezi wa {month}, siku ya {day}",
    "lunar_date_leap": "mwezi wa {month} wa nyongeza, siku ya {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "mwezi wa {month}",
    "thai_waxing": "{month} · kuongezeka {day}",
    "thai_waning": "{month} · kupungua {day}",
    "animal_year": "Mwaka wa {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra leo",
    "hijri_date": "{day} {month} {year} {era}",
    # Baada ya Hijra, as Swahili writes BK, Baada ya Kristo, and as the
    # Swahili Wikipedia's Kalenda ya Kiislamu writes it
    "hijri_era": "BH",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day} {month} {year}",
    # Mwandamo wa mwezi is the new-moon day of the Swahili Bible
    # (Wakolosai 2:16), as Rosh Chodesh is
    "rosh_chodesh": "Mwandamo wa {month}",
}


MOON_CALENDARS = {
    "chinese": "Kichina",
    "japanese": "Kijapani",
    "korean": "Kikorea",
    "vietnamese": "Kivietinamu",
    "thai": "Kithai",
    "hawaiian": "Kihawaii",
    "samoan": "Kisamoa",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Kiislamu",
    "hebrew": "Kiebrania",
    "icelandic": "Kiaisilandi",
    "almanac": "Old Farmer's Almanac",
    "none": "hakuna",
}


# Swahili has no names of its own for the terms.  CRI Kiswahili, the one
# Swahili outlet found that names any, calls them by their pinyin
# ("Sikukuu ya Qingming", Chunfen), so they are in pinyin, spelled as the
# other pinyin tables spell it; the equinoxes and solstices are named for
# their months, as MOON names them.
SOLAR_TERMS = {
    "spring_equinox": "Ikwinoksi ya Machi",            # 春分
    "clear_and_bright": "Qingming",                    # 清明
    "grain_rain": "Guyu",                              # 谷雨
    "start_of_summer": "Lixia",                        # 立夏
    "grain_buds": "Xiaoman",                           # 小满
    "grain_in_ear": "Mangzhong",                       # 芒种
    "summer_solstice": "Solstisi ya Juni",             # 夏至
    "minor_heat": "Xiaoshu",                           # 小暑
    "major_heat": "Dashu",                             # 大暑
    "start_of_autumn": "Liqiu",                        # 立秋
    "end_of_heat": "Chushu",                           # 处暑
    "white_dew": "Bailu",                              # 白露
    "autumn_equinox": "Ikwinoksi ya Septemba",         # 秋分
    "cold_dew": "Hanlu",                               # 寒露
    "frosts_descent": "Shuangjiang",                   # 霜降
    "start_of_winter": "Lidong",                       # 立冬
    "minor_snow": "Xiaoxue",                           # 小雪
    "major_snow": "Daxue",                             # 大雪
    "winter_solstice": "Solstisi ya Desemba",          # 冬至
    "minor_cold": "Xiaohan",                           # 小寒
    "major_cold": "Dahan",                             # 大寒
    "start_of_spring": "Lichun",                       # 立春
    "rain_water": "Yushui",                            # 雨水
    "awakening_of_insects": "Jingzhe",                 # 惊蛰
}


# Mwaka Mpya wa Kichina, Siku ya Wafalme wa Hùng and Siku ya Miungu ya
# Jikoni say plainly what they are; the festivals that are names keep
# them, as English has them.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Mwaka Mpya wa Kichina",
    "lantern_festival": "Lantern Festival",
    "dragon_boat": "Dragon Boat Festival",
    "qixi": "Qixi",
    "mid_autumn": "Mid-Autumn Festival",
    "double_ninth": "Double Ninth",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Siku ya Wafalme wa Hùng",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Mid-Autumn Festival",
    "kitchen_gods": "Siku ya Miungu ya Jikoni",
}


THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Visakha Bucha",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loy Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Chanzo: {site}",
}


ZODIAC = {
    "rat": "Panya",
    "ox": "Ng'ombe",
    "tiger": "Simbamarara",
    "rabbit": "Sungura",
    "dragon": "Joka",
    "snake": "Nyoka",
    "horse": "Farasi",
    "goat": "Mbuzi",
    "monkey": "Tumbili",
    "rooster": "Jogoo",
    "dog": "Mbwa",
    "pig": "Nguruwe",
}


# The Arabic names, in the spellings East African Muslim calendars use,
# which the Swahili Wikipedia's Kalenda ya Kiislamu lists.  Swahili also
# has its own names, counted from the month after the fast (Mfunguo Mosi
# for Shawwal to Mfunguo Tisa for Jumada al-Thani, then Rajabu,
# Shaabani, Ramadhani); they are in the dictionaries and still said on
# the coast, but the Arabic names are the ones read across East Africa.
HIJRI_MONTHS = {
    "muharram": "Muharram",
    "safar": "Safar",
    "rabi_al_awwal": "Rabiul Awwal",
    "rabi_al_thani": "Rabiul Akhir",
    "jumada_al_ula": "Jamadul Awwal",
    "jumada_al_thani": "Jamadul Akhir",
    "rajab": "Rajab",
    "shaban": "Shaaban",
    "ramadan": "Ramadhani",
    "shawwal": "Shawwal",
    "dhu_al_qadah": "Dhul Qaada",
    "dhu_al_hijjah": "Dhul Hijja",
}


# The Swahili Wikipedia's titles (Idd el Fitr, Idd el Hajj, Siku ya
# Arafa, Ashura) and Maulidi, as Swahili says the Prophet's birthday
HIJRI_OBSERVANCES = {
    "new_year": "Mwaka Mpya wa Kiislamu",
    "ashura": "Ashura",
    "mawlid": "Maulidi",
    "ramadan": "Mwanzo wa Ramadhani",
    "qadr": "Lailatul Qadr",
    "eid_fitr": "Idd el Fitr",
    "arafah": "Siku ya Arafa",
    "eid_adha": "Idd el Hajj",
}


# Usiku wa Yalda is the Swahili Wikipedia's title; the rest have no
# Swahili name
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Usiku wa Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Jua",
    "moon": "Mwezi",
    "mercury": "Utaridi",
    "venus": "Zuhura",
    "mars": "Mirihi",
    "jupiter": "Mshtarii",
    "saturn": "Zohali",
    "uranus": "Uranusi",
    "neptune": "Neptuni",
    "facing": "kuelekea {dir}",
    "field_of_view": "upana wa {deg}°",
    "overhead": "juu ya kichwa",
    "planets_none": "hakuna sayari juu ya upeo",
    "star": "nyota",
    # mag, the unit's symbol, as Swahili writes km: the Swahili
    # Wikipedia's "mwangaza unaoonekana" has no short form, and the chip
    # has about six cells
    "magnitude": "mag {mag}",
    "search_prompt": "jina au namba ya katalogi",
    "search_none": "hakuna chenye jina hilo",
    "rises_at": "{name} huchomoza saa {time} upande wa {dir}",
    "never_rises": "{name} haichomozi hapa",
    "search_jump": "enter tena kwenda wakati huo",
    "tradition": "utamaduni",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "Kibelarusi",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Kichina",
    "chinese-modern": "Kichina cha kisasa",
    "hawaiian": "Kihawaii",
    "indian": "Kihindi cha Veda",
    "japanese": "Vituo vya mwezi vya Kijapani",
    "mandar": "Mandar",
    "maori": "Maori",
    "mongolian": "Kimongolia",
    "norse": "Kinorse",
    "romanian": "Kiromania",
    "ruelle": "Ruelle",
    "sami": "Sami",
    "siberian": "Kisiberia",
    "tongan": "Kitonga",
    "tukano": "Tukano",
    "snt": "Magharibi (Sky & Telescope)",
    "rey": "Magharibi (H.A.Rey)",
}


# Swahili has no set of names for the Hebrew months; the Swahili Bible
# names only some of them (Nisani, Siwani, Eluli, Kislevu, Tebethi,
# Shebati, Adari), so they stay as English transliterates them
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


# The Swahili Wikipedia's titles: Pasaka ya Kiyahudi, since Pasaka
# alone is Easter; it keeps the other names as they are
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh Hashanah",
    "yom_kippur": "Yom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simchat Torah",
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simchat Torah",
    "hanukkah": "Hanukkah",
    "tu_bishvat": "Tu BiShvat",
    "purim": "Purim",
    "pesach": "Pasaka ya Kiyahudi",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha B'Av",
}


# The words of Swahili software: amri (command), mipangilio (settings),
# chaguo (option), chaguomsingi (default), faili, saraka (directory),
# terminali.  A help line is an instruction in the singular, as HELP's
# are ("onyesha", "futa").  The 12- and 24-hour clocks are "mfumo wa saa
# 12": "saa 12" alone is six o'clock in Swahili time.  The commands,
# flags, choices and placeholders stay as they are typed; km/saa is what
# the views show for km/h.
CLI = {
    "or_two": "{first} au {last}",
    "or_more": "{rest} au {last}",

    "usage_description": ("linecast {version} — hali ya hewa, mwanga wa jua, mwezi, anga, kujaa na "
                          "kupwa, rada na ramani kwa terminali"),
    "section_commands": "amri",
    "section_settings": "mipangilio (iendeshe peke yake kuona, ipe thamani kuweka)",
    "section_housekeeping": "matengenezo",
    "usage_epilog": ("Kwa uendeshaji mmoja, chaguo husimama badala ya mpangilio: --location "
                     "\"Mombasa\" au 41.88,-87.63, --lang fr, --imperial, --24h. Endesha amri "
                     "yoyote na --help kuona chaguo zake."),
    # A noun, since a verb would have to agree with the phase's name,
    # which is u-class (Mwezi mpevu) or i-class (Hilali, Robo)
    "moon_tonight": "{icon} {name}, mwanga {percent}",
    "blurb_weather": "Hali ya hewa sasa, mkondo wa joto wa siku, utabiri na maonyo",
    "blurb_sunshine": "Tao la jua angani, kuanzia alfajiri hadi jioni, au mwaka mzima",
    "blurb_moon": "Mwezi unavyoonekana usiku huu, kuchomoza na kutua kwake, na kalenda ya mwezi",
    "blurb_sky": "Nyota, sayari na Njia Nyeupe juu yako, kama ungeziona",
    "blurb_tides": ("Chati ya kujaa na kupwa kutoka kituo kilicho karibu, au modeli ya dunia "
                    "pasipo kituo"),
    "blurb_radar": "Rada ya hali ya hewa ramanini, saa iliyopita na ijayo",
    "blurb_maps": "Ramani za mitaa, mandhari yenye vivuli, na njia",
    "blurb_link": "Tengeneza amri fupi weather, moon, … kando ya linecast",
    "blurb_doctor": "Mahali faili zilipo, kile terminali inachoweza, watoa huduma wanaojibu",
    "blurb_completion": "Hati ya ukamilishaji kwa bash, zsh, fish au nushell",
    "blurb_location": "Mahali pa kudumu, badala ya pale anwani yako ya IP inapoonyesha",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: kipimo cha kasi ya upepo, bila kujali vipimo vingine",
    "blurb_clock": "mfumo wa saa 12 au wa saa 24",
    "blurb_week": "{choices}: siku ambayo wiki huanza katika kalenda ya mwezi",
    "blurb_dewpoint": ("{choices}: mstari hafifu wa kiwango cha umande nyuma ya mchoro wa "
                       "halijoto ya kila saa"),
    "blurb_dates": "{choices}: kalenda ya kuandika tarehe (solar-hijri ni chaguomsingi kwa Kiajemi)",
    "blurb_digits": ("latin (0-9) au native: tarakimu za kuandika namba (native, ۰-۹, ni "
                     "chaguomsingi kwa Kiajemi)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: kalenda ya jadi ambayo mwezi hufuata",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong na nyingine kumi na saba, au none: "
                      "anga huchora makundinyota ya utamaduni upi"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili au none: mfumo wa "
                    "saa ambao sunshine husomea siku"),

    "argparse_usage": "matumizi: ",
    "argparse_options": "chaguo",
    "argparse_positionals": "hoja za nafasi",
    "argparse_error": "{prog}: hitilafu: {message}",

    "help_flag": "onyesha ujumbe huu wa msaada kisha toka",
    "version_flag": "onyesha toleo la programu kisha toka",
    "debug_flag": "onyesha taarifa za uchunguzi kwenye stderr",

    "view_epilog": "Katika mwonekano hai, bonyeza ? kuona vidhibiti; Esc hufunga msaada.",
    "group_units_clock_language": "vipimo, saa na lugha",
    "group_units_language": "vipimo na lugha",
    "group_clock_language": "saa na lugha",
    "group_language": "lugha",
    "group_icons_colors": "aikoni na rangi",
    "group_output": "matokeo",
    "group_other": "mengineyo",

    "location_help": "eneo kama 'lat,lng' au jina la mahali",
    "celsius_help": "halijoto kwa selsiasi, bila kujali vipimo vingine",
    "fahrenheit_help": "halijoto kwa farenhaiti, bila kujali vipimo vingine",
    "kn_knots": "kn (noti)",
    "wind_units_help": ("{choices}\nKasi ya upepo kwa kipimo hiki, bila kujali vipimo vingine. "
                        "Chaguomsingi: mph kwa vipimo vya kiingereza; kwa vipimo vya kimetriki, "
                        "m/s katika lugha ambazo utabiri wake huitumia, vinginevyo km/h; "
                        "'linecast wind' huhifadhi kimoja"),
    "clock_24_help": "mfumo wa saa 24",
    "clock_12_help": "mfumo wa saa 12",
    "lang_help": ("{codes}; au lahaja ya kieneo: {variants}\nLugha ambayo linecast huzungumza. "
                  "Chaguomsingi: lugha ya terminali; 'linecast language' huhifadhi moja"),
    "icons_help": ("Alama za Nerd Font, emoji za kawaida au Unicode tupu. Chaguomsingi: kile "
                   "terminali inachoweza kuonyesha; 'linecast icons' huhifadhi kimoja"),
    "classic_colors_help": "rangi zisizobadilika, badala ya zile zinazolingana na rangi za terminali",
    "print_help": "chapisha mara moja, badala ya mwonekano hai",
    "width_help": ("upana wa kuchora kwa visanduku au asilimia ya terminali, k.m. 80 au 50% "
                   "(humaanisha --print)"),
    "height_help": ("kimo cha kuchora kwa visanduku au asilimia ya terminali, k.m. 24 au 50% "
                    "(humaanisha --print)"),
    "oneline_help": "mstari mmoja tu, kwa upau wa hali au kidokezo cha amri",
    "prose_help": "chapisha utabiri kwa maneno; ukiwa pamoja na --oneline, huja baada yake",
    "json_help": "matokeo ya JSON yanayosomeka na mashine (humaanisha --print)",
    "search_help": "tafuta eneo kisha toka",

    "zoom_invalid": "ilitarajiwa nyuzi zaidi ya 0, imepewa {value}",
    "dimension_invalid": "ilitarajiwa idadi chanya ya visanduku au asilimia (0 < % <= 100)",
    "wind_units_invalid": "ilitarajiwa {choices}, imepewa {value}",
    "flags_together": "{first} haiwezi kutumika pamoja na {second}",
    "size_flags_together": ("--width na --height huweka ukubwa wa mwonekano; haziwezi kutumika "
                            "na {flags}"),
    "view_flag_refused_today": ("{flag} haina matokeo ya {mode} ({flag} ni mwonekano; {mode} "
                                "hueleza leo)"),
    "view_flag_refused_now": ("{flag} haina matokeo ya {mode} ({flag} ni mwonekano; {mode} "
                              "hueleza sasa hivi)"),

    "weather_metric_help": ("vipimo vya kimetriki: selsiasi, km/saa (m/s katika lugha "
                            "zinazoitumia), mm"),
    "weather_imperial_help": "vipimo vya kiingereza: farenhaiti, mph, inchi",
    "weather_temp_range_help": ("kipimo cha grafu ya joto: mwaka wa kawaida hapa (climate), utabiri "
                                "huu pekee (forecast), au -40 hadi 50°C (world). Chaguomsingi: "
                                "auto, yaani climate dirisha likiwa refu vya kutosha"),
    "weather_no_shading_help": "bila kivuli cha mchana na usiku nyuma ya grafu ya kila saa",
    "weather_dewpoint_help": ("mstari hafifu wa kiwango cha umande nyuma ya mchoro wa halijoto ya "
                              "kila saa"),
    "weather_year_help": ("fungua kwenye mwonekano wa mwaka: viwango vya juu, vya chini na mvua "
                          "ikilinganishwa na miaka kumi iliyopita (v hupitia utabiri / mwezi / "
                          "mwaka)"),
    "weather_month_help": ("fungua kwenye halijoto za kila saa za mwezi huu (mishale hupitia "
                           "miezi; m hubadili halijoto / tofauti)"),
    "weather_month_departure_help": ("fungua kwenye tofauti za mwezi huu na wastani wa kila saa wa "
                                     "miaka kumi"),

    "tides_metric_help": "vimo kwa mita",
    "tides_imperial_help": "vimo kwa futi",
    "tides_location_help": ("tafuta kituo kilicho karibu zaidi na 'lat,lng' au jina la mahali "
                            "badala ya eneo lako"),
    "tides_station_help": "kitambulisho au jina la kituo (mtoa huduma yeyote)",
    "tides_search_help": "tafuta kituo kisha toka; bila hoja, sawa na --nearby",
    "tides_nearby_help": "orodhesha vituo vya kujaa na kupwa vilivyo karibu kisha toka",
    "tides_month_help": ("fungua kwenye mwonekano wa mwezi: mstari mmoja kwa kujaa na kupwa kwa "
                         "kila siku (v hupitia mionekano)"),
    "tides_year_help": ("fungua kwenye mwonekano wa mwaka: masafa ya kila siku yaliyotabiriwa na "
                        "viwango vya juu na vya chini vilivyopimwa, pale vinapopatikana; inahitaji "
                        "chanzo chenye utabiri wa mwaka mzima"),
    "tides_makeup_help": ("fungua kwenye kinachosababisha kujaa na kupwa: visababishi vyake kwa "
                          "mwezi, mwaka na mzunguko mrefu wa mwezi; inahitaji chanzo chenye utabiri "
                          "wa mwaka mzima"),

    "sunshine_no_text_help": "ficha maandishi ya ziada, ukibakiza eneo na saa (t hubadili)",
    "sunshine_year_help": ("fungua kwenye mwonekano wa mwaka: kila siku ya mwaka kama safu wima ya "
                           "anga ya mchana na usiku (v hubadili mionekano)"),
    "sunshine_dst_help": ("katika mwonekano wa mwaka, onyesha mabadiliko ya saa kama ngazi, kila "
                          "siku kwa tofauti yake na UTC (chaguomsingi: tofauti ya leo mwaka mzima)"),
    "sunshine_hours_help": ("{choices}\nHusoma siku kwa saa za mapokeo fulani. Nyakati za sala "
                            "kwa kanuni au madhehebu mahususi, kama islamic-mwl, zimeorodheshwa "
                            "katika 'linecast hours --help'. Chaguomsingi: saa za lugha yako, "
                            "ikiwa zipo; 'linecast hours' huhifadhi moja"),

    "moon_no_text_help": "ficha maandishi ya mwonekano wa mwezi (t hubadili; kalenda haibadiliki)",
    "moon_month_help": ("fungua kwenye mwonekano wa kalenda: awamu za mwezi kwa kila siku ya mwezi "
                        "huu (v hubadili mionekano)"),
    "moon_calendar_help": ("{choices}\nHuongeza kalenda ya jadi na sikukuu zake, au Old Farmer's "
                           "Almanac. Chaguomsingi: kalenda ya lugha yako, ikiwa ipo; 'linecast "
                           "calendar' huhifadhi moja"),
    "moon_week_start_help": ("siku ambayo wiki huanza katika mwonekano wa kalenda. Chaguomsingi: "
                             "ile ambayo kalenda za nchi yako hutumia; 'linecast week' huhifadhi "
                             "moja"),

    "sky_facing_help": ("upande wa kuangalia: ncha ya dira (N, NE, E, …) au pembe kwa nyuzi "
                        "(chaguomsingi: mwezi ukiwa juu, vinginevyo sayari angavu, vinginevyo "
                        "kusini)"),
    "sky_at_help": ("fungua kwenye kitu cha angani kwa jina au namba ya katalogi (Vega, Mshtarii, "
                    "Orion, M31), kikiwa kimekuzwa ili kionekane chote"),
    "sky_fov_help": ("nyuzi ngapi za anga kwenye upana wa skrini, 6 hadi 236 (chaguomsingi 110; "
                     "kuza moja kwa moja kwa + na -)"),
    "sky_culture_help": ("{choices}\nHuchora makundinyota na majina ya nyota ya mapokeo mengine "
                         "badala ya yale ya IAU; c huyapitia moja kwa moja. Chaguomsingi: anga ya "
                         "lugha yako, ikiwa ipo; 'linecast culture' huhifadhi moja"),

    "radar_metric_help": ("vipimo vya kimetriki: selsiasi, km/saa (m/s katika lugha zinazoitumia), "
                          "kilomita"),
    "radar_imperial_help": "vipimo vya kiingereza: farenhaiti, mph, maili",
    "radar_zoom_help": "nyuzi za latitudo zinazoonyeshwa kutoka juu hadi chini (chaguomsingi 6)",
    "radar_theme_help": ("{choices}\nMfululizo wa rangi ambao mvua na theluji huchorwa kwao; t "
                         "huchagua moja kwa moja. Chaguomsingi: terminal, mfululizo uliotengenezwa "
                         "kwa rangi za terminali yako"),
    "radar_layer_help": ("{choices}\nKile ramani inachoonyesha: mvua na theluji kutoka rada, au "
                         "picha za setilaiti za mawingu za kila saa; S hubadili moja kwa moja. "
                         "Chaguomsingi: radar"),
    "radar_layers_help": ("{choices}\nVinavyoongezwa juu yake: halijoto kama rangi hafifu na "
                          "upepo kama mishale; 1 na 2 huviwasha na kuvizima moja kwa moja. "
                          "Chaguomsingi: hakuna"),
    "radar_source_help": ("librewxr, rainviewer au iem (NEXRAD, Marekani pekee): chanzo kimoja cha "
                          "picha, badala ya kile kilichochaguliwa kwa mahali hapo, ili kulinganisha "
                          "kile kila kimoja kinachoonyesha"),

    "maps_metric_help": "vipimo vya kimetriki: kilomita na mita",
    "maps_imperial_help": "vipimo vya kiingereza: maili na futi",
    "maps_no_text_help": "ficha sehemu ya juu na ya chini (t hubadili; f hudhibiti majina)",
    "maps_zoom_help": ("nyuzi za latitudo zinazoonyeshwa kutoka juu hadi chini (chaguomsingi 0.05 "
                       "kwa mitaa, 4 kwa mandhari)"),
    # The choices beside their sense, since street and terrain are
    # typed as they are
    "maps_view_help": ("street (ramani ya mitaa), terrain (mandhari ya ardhi) au now: dunia ya "
                       "mandhari yenye mwanga wa mchana na mawingu, ikizunguka polepole huku "
                       "maandishi na majina yamefichwa (t, f, space hubadili). Chaguomsingi: street"),
    "maps_to_help": "njia kwenda mahali au 'lat,lng' kutoka mwanzo",
    "maps_from_help": "njia kutoka mahali au 'lat,lng' (chaguomsingi: eneo lako)",
    "maps_profile_help": "{choices}: namna ya kusafiri njiani (chaguomsingi car)",

    "completion_description": ("Chapisha hati ya ukamilishaji wa amri kwa shell, inayoshughulikia "
                               "kila amri, chaguo na majina mafupi"),
    "completion_epilog": ("Bash na zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: hifadhi hati chini ya "
                          "~/.config/nushell/completions kisha uipakie kwa `use` kutoka config.nu; "
                          "inashughulikia majina mafupi ambayo `linecast link` itakuwa "
                          "imetengeneza hadi wakati huo."),
    "completion_shell_help": "bash, zsh, fish au nu (nushell)",
    "completion_unknown_shell": "linecast completion: shell isiyojulikana '{shell}'",
    "completion_shells": "Ilitarajiwa mojawapo ya: {shells}",

    "link_description": "Tengeneza (au ondoa) amri fupi kama viungo vya linecast",
    "link_dir_help": "mahali pa kuweka viungo (chaguomsingi: kando ya linecast)",
    "link_remove_help": "ondoa viungo vilivyotengenezwa na amri hii",
    "link_in": "katika {directory}:",
    "link_linked": "{name}: kimeunganishwa na linecast",
    "link_copied": "{name}: nakala ya linecast",
    "link_kept": "tayari vimeunganishwa: {names}",
    "link_refused": ("{name}: kuna kitu kingine kilichosakinishwa hapa, kimeachwa (badala yake: "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} haiko kwenye PATH yako.",
    "link_removed": "vimeondolewa: {names}",
    "link_none_removed": "hakuna cha kuondoa",
    "link_not_ours": "{name}: si kiungo cha linecast, kimeachwa",
    "link_no_binary": ("linecast link inahitaji programu ya linecast iliyosakinishwa; iendeshe "
                       "kama `linecast link`, si kupitia python -m."),
    "link_not_a_directory": "{directory} si saraka.",
    "link_cannot_write": ("Haiwezekani kuandika katika {directory}: {reason}. --dir huweka viungo "
                          "katika saraka yako mwenyewe iliyo kwenye PATH, kama ~/.local/bin."),

    "unknown_command": "linecast: amri isiyojulikana '{command}'",
    "did_you_mean": "Ulimaanisha '{command}'?",
    "run_help": "Endesha 'linecast --help' kuona matumizi.",
    "place_not_found": "Hakuna maeneo yanayolingana na \"{query}\".",
    "place_off_planet": ("\"{query}\" haiko kwenye sayari hii: latitudo ni kati ya -90 na 90, na "
                         "longitudo kati ya -180 na 180."),
    "search_failed": "Utafutaji umeshindikana: {error}",
    "location_unknown": "Haikuweza kubaini eneo.",
    "weather_unavailable": "Haikuweza kupata taarifa za hali ya hewa.",
    # "au:" padded to the width of "Matumizi:"
    "search_usage_flag": "Matumizi: {prog} --location LAT,LNG",
    "search_usage_or": "      au: linecast location set LAT,LNG",
    "search_usage": "Matumizi: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: wasifu batili '{profile}' — chagua {choices}",
    "maps_geocoder_unreachable": "maps: haikuweza kufikia huduma ya kutafuta maeneo kwa {flag}",
    "radar_unknown_theme": "Mandhari ya rada isiyojulikana \"{theme}\". Mandhari: {themes}.",
    "radar_unknown_layers": "Tabaka la rada lisilojulikana katika \"{layers}\". Matabaka: temp, wind.",
    "radar_unknown_layer": "Tabaka la rada lisilojulikana. Matabaka: radar, satellite.",
    "radar_unknown_source": "Chanzo cha rada kisichojulikana. Vyanzo: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "si upande: {text}",
    "sky_not_found": "hakuna kitu angani kinachoitwa {name}",
    "sky_not_found_near": "hakuna kitu angani kinachoitwa {name}; ulimaanisha {near}?",
    "tides_no_station_matching": ("Hakuna vituo vinavyolingana na \"{query}\". Jaribu `linecast "
                                  "tides --nearby` kuorodhesha vituo vilivyo karibu."),
    "tides_location_unknown": "Haikuweza kubaini eneo ili kutafuta kituo cha kujaa na kupwa.",
    "tides_no_station": ("Hakuna kituo cha kujaa na kupwa ndani ya maili 100 za baharini, na "
                         "modeli ya dunia ya kujaa na kupwa haifiki hapa (bara?)."),
    "tides_no_station_try": ("Jaribu `linecast tides --nearby` kuorodhesha vituo vilivyo karibu, "
                             "au `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Kwa vituo zaidi, weka LINECAST_TIDECHECK_KEY (bure katika "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} haipatikani kwa {station}: chanzo hiki hakina utabiri wa "
                               "mwaka mzima; jaribu --month"),
    "tides_nearest": "Vituo vya kujaa na kupwa vilivyo karibu:",
    "tides_more_stations": "... na vingine {n}",
    "tides_more_stations_one": "... na kingine {n}",
    "tides_station_hint": "Tumia `linecast tides --station <id or name>` kuona kimoja.",
    "unit_km": "km",
    "unit_mi": "mi",
    "tidecheck_used": "TideCheck: maombi {used} kati ya {limit} ya bure yametumika leo (UTC)",
    "tidecheck_used_one": "TideCheck: ombi {used} kati ya {limit} ya bure limetumika leo (UTC)",
    "tidecheck_spent": ("TideCheck: maombi yote {limit} ya bure yametumika leo (UTC); matokeo "
                        "yaliyohifadhiwa pekee hadi yatakapoanza upya"),
    "tidecheck_sent": "TideCheck: maombi {used} yametumwa leo (UTC)",
    "tidecheck_sent_one": "TideCheck: ombi {used} limetumwa leo (UTC)",

    "doctor_description": ("Onyesha mahali linecast inapoweka faili zake, inachokiona kuhusu "
                           "terminali, na watoa huduma wanaojibu"),
    "doctor_offline_help": "ruka kuwauliza watoa huduma",
    "doctor_json_help": "ripoti ileile kama kitu kimoja cha JSON, kwa ripoti za hitilafu",

    "setting_fixed": "imewekwa",
    "setting_overridden": "Mpangilio uliohifadhiwa ({saved}) umebatilishwa na {source}.",
    "setting_run_to_fix": "Endesha {commands} ili kuuweka kwa kudumu.",
    "setting_run_to_fix_one": "Endesha {commands} ili kuchagua kimoja kwa kudumu.",
    "setting_run_auto_default": "Endesha '{command}' ili kurudi kwenye chaguomsingi.",
    "setting_run_auto_again": "Endesha '{command}' ili kufuata lugha tena.",
    "setting_run_auto_instead": "Endesha '{command}' ili kufuata lugha badala yake.",
    "setting_help_show": "onyesha mpangilio wa sasa wa {name} (chaguomsingi)",
    "setting_help_auto_language": "futa mpangilio uliohifadhiwa na ufuate lugha",
    "config_unsaved": "Haikuweza kuhifadhi mipangilio katika {path}: {reason}",
    "config_unreadable": "haikuweza kusomwa ({error}); irekebishe au iondoe, kisha jaribu tena",
    "config_not_object": "haina kitu cha JSON; irekebishe au iondoe, kisha jaribu tena",

    "location_description": ("Onyesha au weka eneo la kudumu linalochukua nafasi ya utambuzi wa "
                             "eneo kwa IP"),
    "location_help_set": "hifadhi eneo la kudumu",
    "location_help_place": "jina la mahali au 'lat,lng'",
    "location_help_auto": "futa eneo la kudumu na utumie utambuzi wa eneo kwa IP",
    "location_help_search": "orodhesha maeneo yanayolingana na neno la utafutaji",
    "location_help_query": "sehemu ya jina la mahali",
    "location_auto_tag": "auto (utambuzi wa eneo kwa IP)",
    "location_run_auto": ("Endesha 'linecast location auto' ili kurudi kwenye utambuzi wa eneo kwa "
                          "IP."),
    "location_set": "Eneo limewekwa: {label} ({latlng})",
    "location_auto": "Eneo limewekwa kuwa auto (utambuzi wa eneo kwa IP)",

    "language_description": "Onyesha au weka lugha ambayo linecast huzungumza",
    "language_help_action": ("onyesha lugha ya sasa (chaguomsingi), hifadhi msimbo wa lugha, au "
                             "auto ili kufuata lugha ya terminali"),
    "language_epilog": ("Lugha: {codes}; lahaja za kieneo: {variants}. Jina la locale pia hufanya "
                        "kazi (zh-TW ni zh-Hant, pt_BR ni pt), na msimbo mwingine wa herufi mbili "
                        "huhifadhiwa kwa ajili ya watoa huduma wanaochapisha kwa lugha hiyo (kwa "
                        "mfano, maonyo ya India) huku mengine yakibaki kwa Kiingereza."),
    "language_invalid": "'{value}' si msimbo wa lugha; chagua kati ya {codes}",
    "language_unspoken": ("si lugha ambayo linecast huzungumza, kwa hiyo Kiingereza isipokuwa "
                          "pale mtoa huduma anapoitumia"),
    "language_default": "chaguomsingi",
    "language_pick": "Endesha 'linecast language <code>' kuchagua mojawapo ya:",
    "language_variants": "au lahaja ya kieneo:",
    "language_run_auto": "Endesha 'linecast language auto' ili kufuata lugha ya terminali.",
    "language_set": "Lugha imewekwa: {code} ({name})",
    "language_auto_locale": "Lugha imewekwa kuwa auto ({code} {name}, kutoka {source})",
    "language_auto_english": "Lugha imewekwa kuwa auto (Kiingereza)",

    "units_description": "Onyesha au weka vipimo unavyopendelea",
    "units_help_metric": "selsiasi, km/saa (m/s katika baadhi ya lugha), mm na mita kila mahali",
    "units_help_imperial": "farenhaiti, mph, inchi na futi kila mahali",
    "units_help_auto": "futa vipimo vilivyohifadhiwa na utumie vya nchi yako",
    "units_auto_unknown": "auto: nchi haijulikani, kwa hiyo metric",
    "units_set_metric": "Vipimo vimewekwa kuwa metric (selsiasi, km/saa au m/s, mm, mita)",
    "units_set_imperial": "Vipimo vimewekwa kuwa imperial (farenhaiti, mph, inchi, futi)",
    "units_auto": "Vipimo vimewekwa kuwa auto (metric; imperial nchini Marekani)",

    "wind_description": "Onyesha au weka kipimo cha kasi ya upepo katika weather na radar",
    "wind_help_kmh": "kilomita kwa saa, bila kujali vipimo vingine",
    "wind_help_ms": "mita kwa sekunde, bila kujali vipimo vingine",
    "wind_help_mph": "maili kwa saa, bila kujali vipimo vingine",
    "wind_help_kn": "noti, bila kujali vipimo vingine",
    "wind_help_auto": "futa kipimo cha upepo kilichohifadhiwa na ufuate vipimo na lugha",
    # "lugha" added before the code, which reads bare otherwise
    "wind_auto_tag": "auto: vipimo {units}, lugha {code}",
    "wind_set": "Kasi ya upepo imewekwa kuwa {unit}",
    "wind_auto": "Kasi ya upepo imewekwa kuwa auto (hufuata vipimo na lugha)",

    "clock_description": "Onyesha au weka mfumo wa saa unaoupendelea (saa 12 au saa 24)",
    "clock_help_12": "mfumo wa saa 12 kila mahali",
    "clock_help_24": "mfumo wa saa 24 kila mahali",
    "clock_help_auto": "futa mfumo wa saa uliohifadhiwa na utumie wa nchi yako",
    "clock_value": "mfumo wa saa {n}",
    "clock_auto_unknown": "auto: nchi haijulikani, kwa hiyo mfumo wa saa 24",
    "clock_set": "Saa imewekwa kuwa mfumo wa saa {n}",
    "clock_auto": "Saa imewekwa kuwa auto (hufuata nchi)",

    "week_description": "Onyesha au weka siku ambayo wiki huanza katika kalenda ya mwezi",
    "week_help_monday": "anza wiki Jumatatu kila mahali",
    "week_help_sunday": "anza wiki Jumapili kila mahali",
    "week_help_saturday": "anza wiki Jumamosi kila mahali",
    "week_help_auto": "futa wiki iliyohifadhiwa na utumie ya nchi yako",
    "week_auto_unknown": "auto: nchi haijulikani, kwa hiyo monday",
    "week_set": "Siku ya kwanza ya wiki imewekwa: {week}",
    "week_auto": "Wiki imewekwa kuwa auto (hufuata nchi)",

    "dewpoint_description": "Onyesha au weka mstari wa kiwango cha umande kwenye grafu ya kila saa",
    "dewpoint_help_off": "bila mstari wa kiwango cha umande kwenye grafu ya kila saa",
    "dewpoint_help_on": ("mstari hafifu wa kiwango cha umande nyuma ya mchoro wa halijoto ya kila "
                         "saa"),
    "dewpoint_help_auto": "futa mpangilio uliohifadhiwa (chaguomsingi ni off)",
    "dewpoint_set": "Mstari wa kiwango cha umande umewekwa kuwa {value}",
    "dewpoint_auto": "Mstari wa kiwango cha umande umewekwa kuwa auto (chaguomsingi ni off)",

    "dates_description": "Onyesha au weka kalenda inayotumika kuandika tarehe",
    "dates_help_gregorian": "tarehe za Gregori katika kila lugha",
    "dates_help_solar_hijri": "tarehe za Hijria ya jua, kalenda rasmi ya Iran, katika kila lugha",
    "dates_auto_tag": "auto: solar-hijri kwa --lang fa, vinginevyo gregorian",
    "dates_set": "Tarehe zimewekwa kwa kalenda ya {choice} katika kila lugha",
    "dates_auto": "Tarehe zimewekwa kuwa auto (solar-hijri kwa --lang fa, vinginevyo gregorian)",

    "digits_description": "Onyesha au weka tarakimu zinazotumika kuandika namba",
    "digits_help_latin": "0-9 katika kila lugha",
    "digits_help_native": ("tarakimu za lugha yenyewe (za Kiajemi ۰-۹ kwa Kiajemi); lugha zisizo "
                           "na tarakimu zake haziathiriwi"),
    "digits_auto_tag": "auto: tarakimu za lugha pale zilipo, vinginevyo 0-9",
    "digits_set_latin": "Tarakimu zimewekwa kuwa 0-9 katika kila lugha",
    "digits_set_native": "Tarakimu zimewekwa kuwa za kila lugha, pale zilipo",
    "digits_auto": "Tarakimu zimewekwa kuwa auto (tarakimu za lugha pale zilipo, vinginevyo 0-9)",

    "icons_description": "Onyesha au weka seti ya aikoni unayoipendelea",
    "icons_help_nerd": "alama za Nerd Font kila mahali (fonti yako lazima iwe Nerd Font)",
    "icons_help_emoji": "emoji za kawaida kila mahali",
    "icons_help_plain": "Unicode tupu kila mahali",
    "icons_help_auto": "futa aikoni zilizohifadhiwa na uzitambue kutoka kwa terminali",
    "icons_detected": ("Imetambuliwa kutoka kwa terminali; matokeo yanayopitishwa kwa pipe huwa "
                       "plain kila mara."),
    "icons_set_nerd": "Aikoni zimewekwa kuwa nerd (alama za Nerd Font)",
    "icons_set_emoji": "Aikoni zimewekwa kuwa emoji (emoji za kawaida)",
    "icons_set_plain": "Aikoni zimewekwa kuwa plain (Unicode tupu)",
    "icons_auto": "Aikoni zimewekwa kuwa auto (hutambuliwa kutoka kwa terminali)",

    "calendar_description": "Onyesha au weka kalenda ya jadi ambayo mwezi hufuata",
    "calendar_help_chinese": "农历 — miezi kuanzia mwezi mpya kwa UTC+8",
    "calendar_help_japanese": "旧暦 — kanuni zilezile kwa UTC+9",
    "calendar_help_korean": "음력 — kanuni zilezile kwa UTC+9",
    "calendar_help_vietnamese": "âm lịch — kanuni zilezile kwa UTC+7",
    "calendar_help_thai": "จันทรคติไทย — hesabu ya Suriyayart, pamoja na วันพระ na sikukuu",
    "calendar_help_hawaiian": ("Kaulana Mahina — usiku huhesabiwa kuanzia hilali ya kwanza "
                               "inayoonekana juu ya Hawaiʻi"),
    # Samoa ya Marekani, the Swahili Wikipedia's title; Guam and Hawaii
    # are its titles too
    "calendar_help_samoan": ("Samoa ya Marekani — usiku huhesabiwa kuanzia hilali ya kwanza "
                             "inayoonekana juu ya Pago Pago"),
    "calendar_help_chamorro": ("Guam — usiku huhesabiwa kuanzia hilali ya kwanza inayoonekana juu "
                               "ya Hagåtña"),
    "calendar_help_refaluwasch": "CNMI — usiku uleule, majina ya CHamoru na Refaluwasch pamoja",
    # The festivals by the names the moon panel gives them
    "calendar_help_islamic": ("Umm al-Qura — tarehe ya Hijria kwa kanuni rasmi ya Saudi Arabia, "
                              "pamoja na Ramadhani, Idd mbili na sikukuu nyingine"),
    "calendar_help_hebrew": ("Kiebrania — tarehe kwa kalenda isiyobadilika, pamoja na Rosh "
                             "Hashanah, Pasaka ya Kiyahudi na sikukuu nyingine"),
    "calendar_help_icelandic": ("Misseristal — wiki za majira ya joto na ya baridi za kalenda ya "
                                "kale ya Kiaisilandi, miezi yake kuanzia Harpa hadi Einmánuður, na "
                                "siku na miezi yake yenye majina"),
    "calendar_help_almanac": ("Old Farmer's Almanac — kilimo kwa kufuata mwezi, na vipindi vya jua "
                              "na mwezi"),
    "calendar_help_none": "hakuna mistari ya kalenda, bila kujali lugha",
    "calendar_help_auto": "futa kalenda iliyohifadhiwa na ufuate lugha",
    "calendar_natural": ("chinese kwa --lang zh, japanese kwa ja, korean kwa ko, vietnamese kwa vi, "
                         "thai kwa th, islamic kwa fa, ar au ur, hebrew kwa he, icelandic kwa is; "
                         "vinginevyo none"),
    "calendar_set_none": "Kalenda imezimwa; paneli ya mwezi inabaki na mistari ya awamu pekee",
    "calendar_set_lunisolar": ("Kalenda imewekwa kuwa {choice}: mwezi huonyesha tarehe yake ya "
                               "kimwezi, kipindi cha jua, na sikukuu ijayo katika kila lugha"),
    "calendar_set_hawaiian": ("Kalenda imewekwa kuwa {choice}: mwezi hutaja kila usiku — pō "
                              "mahina, anahulu yake na ushauri wake — katika kila lugha"),
    "calendar_set_samoan": ("Kalenda imewekwa kuwa {choice}: mwezi hutaja kila usiku kwa kalenda ya "
                            "mwezi ya Samoa ya Marekani — Masina Fou hadi Masina Maunā — katika kila "
                            "lugha"),
    "calendar_set_chamorro": ("Kalenda imewekwa kuwa {choice}: mwezi hutaja kila usiku kwa kalenda "
                              "ya mwezi ya Guam — Sinahen Håcha hadi Sinahi — katika kila lugha"),
    "calendar_set_refaluwasch": ("Kalenda imewekwa kuwa {choice}: mwezi hutaja kila usiku kwa "
                                 "kalenda ya mwezi ya CNMI, jina la CHamoru pamoja na la "
                                 "Refaluwasch kando yake, katika kila lugha"),
    "calendar_set_islamic": ("Kalenda imewekwa kuwa {choice}: mwezi huonyesha tarehe ya Hijria kwa "
                             "kalenda ya Umm al-Qura, mwezi unaokuja, na sikukuu ijayo katika kila "
                             "lugha"),
    "calendar_set_hebrew": ("Kalenda imewekwa kuwa {choice}: mwezi huonyesha tarehe ya Kiebrania, "
                            "mwezi unaokuja, na sikukuu ijayo katika kila lugha"),
    "calendar_set_icelandic": ("Kalenda imewekwa kuwa {choice}: mwezi huonyesha wiki ya majira ya "
                               "joto au ya baridi, mwezi, na siku na miezi yenye majina ya kalenda "
                               "ya kale ya Kiaisilandi katika kila lugha"),
    "calendar_set_thai": ("Kalenda imewekwa kuwa {choice}: mwezi huonyesha tarehe yake ya kimwezi, "
                          "วันพระ ijayo, na sikukuu ijayo katika kila lugha"),
    "calendar_set_almanac": ("Kalenda imewekwa kuwa {choice}: mwezi huonyesha kanuni ya kilimo ya "
                             "Old Farmer's Almanac na vipindi vya jua na mwezi vya siku katika kila "
                             "lugha"),
    "calendar_auto": ("Kalenda imewekwa kuwa auto (chinese kwa --lang zh, japanese kwa ja, korean "
                      "kwa ko, vietnamese kwa vi, thai kwa th, islamic kwa fa, ar au ur, hebrew kwa "
                      "he, icelandic kwa is; vinginevyo none)"),

    # The prayers as PRAYERS names them.  The halachic hours are
    # "vipindi", periods: "saa kumi na mbili" would also be six o'clock,
    # and Swahili time is told against 07:00 and 19:00.
    "hours_description": "Onyesha au weka mfumo wa saa ambao sunshine husomea siku",
    "hours_help_halachic": ("zmanim kwa mujibu wa Gr\"a: kutoka jua kuchomoza hadi kutua kwa "
                            "vipindi kumi na viwili, pamoja na alama za siku"),
    "hours_help_halachic_mga": ("zmanim kwa mujibu wa Magen Avraham: kutoka alot hadi tzeit, dakika "
                                "sabini na mbili kila upande"),
    "hours_help_roman": "horae kumi na mbili mchana, vigiliae nne usiku",
    "hours_help_japanese": "不定時法 — koku sita za mchana na sita za usiku, kwa kengele za Edo",
    "hours_help_islamic": ("nyakati za sala, kuanzia Alfajiri hadi Isha, kwa kanuni ya nchi, na "
                           "mfungo wa Ramadhani"),
    "hours_help_islamic_hanafi": "vilevile, kwa Alasiri ya Hanafi",
    "hours_help_islamic_shafii": "vilevile, kwa Alasiri ya Shafii",
    "hours_help_method": "kanuni ya {name}",
    "hours_help_swahili": "saa za Kiswahili: saa 1 asubuhi ni 07:00, saa 1 usiku ni 19:00",
    "hours_help_none": "hakuna mfumo wa saa, bila kujali lugha",
    "hours_help_auto": "futa mfumo wa saa uliohifadhiwa na ufuate lugha",
    "hours_natural": "swahili kwa --lang sw, vinginevyo none",
    "hours_run_to_choose": "Endesha {commands} ili kusoma siku kwa mmojawapo.",
    "hours_run_auto": "Endesha '{command}' ili kufuta mpangilio.",
    "hours_set_none": "Mfumo wa saa umezimwa; sunshine inabaki na saa ya kawaida",
    "hours_set_halachic": ("Saa zimewekwa kuwa {choice}: sunshine husoma siku kwa zmanim kwa "
                           "mujibu wa Gr\"a: vipindi kumi na viwili kutoka jua kuchomoza hadi kutua, "
                           "na alama za siku kuanzia alot hadi tzeit"),
    "hours_set_halachic_mga": ("Saa zimewekwa kuwa {choice}: sunshine husoma siku kwa zmanim kwa "
                               "mujibu wa Magen Avraham: vipindi kumi na viwili kutoka alot hadi "
                               "tzeit, dakika sabini na mbili kabla ya jua kuchomoza na baada ya "
                               "kutua"),
    "hours_set_roman": ("Saa zimewekwa kuwa {choice}: sunshine husoma siku kwa horae kumi na mbili "
                        "za mchana na vigiliae nne za usiku"),
    "hours_set_japanese": ("Saa zimewekwa kuwa {choice}: sunshine husoma siku kwa koku sita za "
                           "mchana na sita za usiku, 明六つ hadi 暮六つ, kama kengele za Edo "
                           "zilivyozipiga"),
    "hours_set_islamic": ("Saa zimewekwa kuwa {choice}: sunshine husoma siku kwa nyakati za sala, "
                          "Alfajiri hadi Isha, kwa kanuni ya nchi, na mfungo wa Ramadhani"),
    "hours_set_swahili": ("Saa zimewekwa kuwa {choice}: sunshine husoma siku kwa saa za Kiswahili: "
                          "saa za mchana huhesabiwa kuanzia 06:00 na za usiku kuanzia 18:00, saa 1 "
                          "asubuhi ikiwa 07:00"),
    "hours_set_islamic_hanafi": ("Saa zimewekwa kuwa {choice}: sunshine husoma siku kwa nyakati za "
                                 "sala pamoja na Alasiri ya baadaye ya madhehebu ya Hanafi"),
    "hours_set_islamic_shafii": ("Saa zimewekwa kuwa {choice}: sunshine husoma siku kwa nyakati za "
                                 "sala pamoja na Alasiri ya madhehebu ya Shafii, bila kujali nchi"),
    "hours_set_method": ("Saa zimewekwa kuwa {choice}: sunshine husoma siku kwa nyakati za sala "
                         "kwa kanuni ya {name}, bila kujali nchi"),
    "hours_auto": "Saa zimewekwa kuwa auto (swahili kwa --lang sw, vinginevyo none)",

    "culture_description": ("Onyesha au weka utamaduni wa anga ambao amri ya sky huchora: "
                            "makundinyota na majina ya nyota ya utamaduni upi inayotumia"),
    "culture_help_none": "anga ya IAU, bila kujali lugha",
    "culture_help_auto": "futa utamaduni uliohifadhiwa na ufuate lugha",
    "culture_natural": "chinese kwa --lang zh; vinginevyo anga ya IAU",
    "culture_run_to_fix": ("Endesha 'linecast culture NAME' ili kuchagua mmoja kwa kudumu; "
                           "'linecast culture --help' huiorodhesha."),
    "culture_set_none": "Utamaduni umezimwa; anga inabaki na makundinyota na majina ya IAU",
    # The culture's name in brackets, where no agreement reaches it
    "culture_set": ("Utamaduni umewekwa kuwa {choice} ({title}): anga huchora makundinyota yake na "
                    "majina yake ya nyota katika kila lugha"),
    "culture_auto": "Utamaduni umewekwa kuwa auto (chinese kwa --lang zh; vinginevyo anga ya IAU)",
}


DOCTOR = {
    "paths": "njia za faili",
    "terminal": "terminali",
    "preferences": "mapendeleo",
    "environment": "mazingira",
    "providers": "watoa huduma",
    "version": "toleo",
    "platform": "jukwaa",
    "install": "usakinishaji",
    "settings": "mipangilio",
    "cache": "akiba",
    "map_tiles": "vigae vya ramani",
    "color": "rangi",
    "size": "ukubwa",
    "icons": "aikoni",
    "glyph_check": "jaribio la alama",
    "glyph_width": "upana wa alama",
    "theme": "mandhari",
    "right_to_left": "kulia kwenda kushoto",
    "script_check": "jaribio la hati",
    "units": "vipimo",
    "wind": "upepo",
    "clock": "saa",
    "dewpoint": "kiwango cha umande",
    "week": "wiki",
    "dates": "tarehe",
    "digits": "tarakimu",
    "location": "eneo",
    "language": "lugha",
    "calendar": "kalenda",
    "culture": "utamaduni",
    # The traditional hours, apart from the clock's row
    "hours": "saa za jadi",
    "install_temporary": "ya muda (get.sh); `pip install linecast` ili kuibakiza",
    "settings_exists": "ipo; {keys}",
    "settings_ignored": "{name} (imepuuzwa)",
    "settings_no_keys": "hakuna funguo",
    "not_created": "bado haijaundwa",
    "cache_exists": "ipo; faili {count}, {size}",
    "more_than": "zaidi ya {count}",
    "cache_writable": "inaandikika",
    "cache_not_writable": "HAIANDIKIKI ({reason})",
    "map_tiles_size": "{size} kati ya hizo (kikomo {cap}, husafishwa maps inapoanza)",
    "cache_legacy": ("mahali pa zamani; ~/Library/Caches/linecast huchukua nafasi mara hapa "
                     "panapoondolewa"),
    "size_unknown": "haijulikani (si terminali)",
    "unset": "haijawekwa",
    # Agrees with the row's "eneo" (li-)
    "set": "limewekwa",
    "not_tty": "stdout si tty",
    "theme_classic": "rangi zisizobadilika (--classic-colors)",
    "theme_probed": "rangi za terminali (zimeulizwa)",
    "theme_not_tty": "rangi zisizobadilika (hazikuulizwa: stdout si tty)",
    "theme_no_answer": "rangi zisizobadilika (terminali haikujibu ombi)",
    "theme_tmux": "ndani ya {name}; kupitisha rangi za terminali kunahitaji tmux 3.6 au mpya zaidi",
    "icons_nerd": "nerd font (terminali hii ina alama hizo ndani yake)",
    "icons_emoji": ("emoji (terminali shirikishi; endesha 'linecast icons nerd' ikiwa fonti yako "
                    "ni Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout si tty)",
    "icons_plain_console": ("plain (konsoli hii haijulikani kuchora emoji; 'linecast icons' "
                            "huchagua seti)"),
    "glyphs_measured": "majibu ya terminali hii yenyewe",
    "glyphs_assumed": "imekisiwa; terminali haikujibu ombi",
    "bidi_off": "haipangwi (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminali (LINECAST_BIDI=terminal) hupanga kila kipande na kuunganisha "
                          "herufi, pale linecast inapokiweka"),
    "bidi_terminal_known": ("{terminal} hupanga kila kipande na kuunganisha herufi, pale linecast "
                            "inapokiweka"),
    "bidi_misplaces": ("{terminal} huchora kinachofuata maandishi ya kulia-kwenda-kushoto mbali "
                       "sana kulia, jambo ambalo linecast haiwezi kurekebisha: kwa Kiajemi, "
                       "Kiarabu au Kiebrania, tumia terminali nyingine"),
    "bidi_reads_backwards": ("ikiwa Kiajemi, Kiarabu au Kiebrania kinasomeka kinyumenyume, uchoraji "
                             "wa bidi wa terminali yenyewe umezimwa: weka LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast hupanga na kuunganisha herufi, na huiomba terminali izichore kama "
                      "zilivyotumwa"),
    "bidi_tmux": ("ndani ya tmux ombi hufika kwenye terminali ya nje tu ikiwa na 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "kujaa na kupwa {units} ({source})",
    "location_auto": "auto (utambuzi wa eneo kwa IP)",
    "nothing_set": "hakuna kilichowekwa",
    "providers_skipped": "imerukwa (--offline)",
}
