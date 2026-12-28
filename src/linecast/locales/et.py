"""Estonian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

The weather's words are the Estonian Environment Agency's
(ilmateenistus.ee): its list of phenomena (selge, vähene pilvisus,
vahelduv pilvisus, pilves selgimistega, pilves; nõrk, mõõdukas, tugev;
hoogvihm, hooglumi, äikesevihm) and the wording of its forecasts ("sajab
vihma", "sadu lakkab", "pilvisus tiheneb", "puhanguti kuni 16 m/s").
Terms it does not list come from the Institute of the Estonian
Language's term base for meteorology and climatology (uduvihm, jäätuv
uduvihm, jäätuv vihm, jäätuv udu, lumeterad, tõeline keskpäev,
tsiviilhämarik).

A slot takes no case ending here.  What falls is named in the
nominative as a subject ("Vihm lakkab") or in the partitive, from
PRECIP_PARTITIVES, after sadama, which every kind can take ("hakkab
sadama lund", "võib sadada äikesevihma").  A place stands first or after
a colon; a name that would be an object is quoted.  Numbers above one
take the partitive singular, as Estonian counts ("5 kraadi", "1 kraad").
"""


LANGUAGE_NAME = "Eesti"


# The decimal comma; the percent sign written close, "40%", as the
# Institute of the Estonian Language's "Arvukirjutus" (2024) sets it for
# general text; wind in metres per second, as ilmateenistus.ee gives it.
SETTINGS = {
    "decimal": ",",
    "metric_wind": "m/s",
}


# The one-letter abbreviations Estonian calendars use (glibc et_EE, CLDR)
DAY_NAMES = ["E", "T", "K", "N", "R", "L", "P"]


FULL_DAY_NAMES = ["esmaspäev", "teisipäev", "kolmapäev", "neljapäev", "reede", "laupäev",
                  "pühapäev"]


# CLDR's and glibc's abbreviations, without the full stop, as "sept
# 2016" is written in "Arvukirjutus"
MONTHS = ["jaan", "veebr", "märts", "apr", "mai", "juuni",
          "juuli", "aug", "sept", "okt", "nov", "dets"]
FULL_MONTHS = ["jaanuar", "veebruar", "märts", "aprill", "mai", "juuni",
               "juuli", "august", "september", "oktoober", "november", "detsember"]


# The axis takes three letters, and juuni and juuli share theirs
CHART_MONTHS = ["jaa", "vee", "mär", "apr", "mai", "jun",
                "jul", "aug", "sep", "okt", "nov", "det"]


# No Estonian source lists the Iranian months; they keep the customary
# transliteration, in lower case as Estonian writes every month
SOLAR_HIJRI_MONTHS = {
    "farvardin": "farvardin",
    "ordibehesht": "ordibehešt",
    "khordad": "khordad",
    "tir": "tir",
    "mordad": "mordad",
    "shahrivar": "šahrivar",
    "mehr": "mehr",
    "aban": "aban",
    "azar": "azar",
    "dey": "dey",
    "bahman": "bahman",
    "esfand": "esfand",
}


# "29.11": a day and month in figures take no stop after the month
# ("Arvukirjutus")
MONTH_DAY = "{day}.{mnum}"


# The four principal phases as Tartu Observatory's "Tähetorni kalender"
# prints them ("noorkuu 18-ndal kell 21.52", the conjunction); the EKI
# explanatory dictionary gives noorkuu the same astronomical sense and
# marks "Kuu loomine" as dated.  The crescents are the sirp, as the
# calendar's "noorkuu sirp", growing and shrinking like the gibbous moons
MOON_PHASES = ["Noorkuu", "Kasvav sirp", "Esimene veerand", "Kasvav kuu",
               "Täiskuu", "Kahanev kuu", "Viimane veerand", "Kahanev sirp"]


# The keys' hints, in the singular imperative of the GNU tools' Estonian
HELP = {
    "settings": "seaded",
    "save_settings": "Salvesta muudatused",
    "unsaved": "salvestamata",
    "saved": "salvestatud",
    "settings_saved": "Salvestatud vaikeväärtuseks.",
    "hint_colors": "värvid",
    "hint_mode": "režiim",
    "hint_view": "vaheta vaadet",
    "weather_views": "prognoosi / kuu / aasta vaade",
    "month_colors": "temperatuur / kõrvalekalle keskmisest",
    "history_refresh": "värskenda tunniandmeid",
    "hint_help": "abi",
    "key_wheel": "ratas",
    "key_space": "tühik",
    "key_hover": "osuta",
    "key_click": "klõps",
    "key_drag": "lohista",
    "key_enter": "enter",
    "forecast": "sirvi prognoosi",
    "now": "naase praegusse hetke",
    "alert": "loe hoiatust",
    "radar_hover": "loe hoiatusi, temperatuuri ja tuult",
    "browser": "ava hoiatus brauseris",
    "refresh": "värskenda prognoosi",
    "time30": "nihuta aega 30 minuti kaupa",
    "time15": "nihuta aega 15 minuti kaupa",
    "year": "päeva / aasta vaade",
    "bar_colors": "tulpade värvid",
    "sun_times": "päikesetõusu ja -loojangu ajad",
    "turn_moon": "pööra Kuud",
    "hide_text": "peida / näita teksti",
    "calendar": "ketta / kalendri vaade",
    "months": "liigu kuu kaupa",
    "years": "liigu aasta kaupa",
    "days": "liigu päeva kaupa",
    "ends": "algus / lõpp",
    "tide_views": "päeva / kuu / aasta / koostise vaade",
    "tide_views_no_year": "päeva / kuu vaade",
    "tide_times": "veetase sel tunnil",
    "moon_times": "faas ning tõusu- ja loojanguajad",
    "day": "ava päev kettavaates",
    "look": "vaata ringi",
    "target": "mine objekti juurde; uuesti tõusuajale",
    "figures": "tähtkujude kujutised / nimed",
    "cultures": "taevakultuurid",
    "calendars": "traditsioonilised kalendrid",
    "play_time": "kiirenda aega: tund / päev / nädal sekundis",
    "compass": "vaata suunda N, NE, E, SE, S, SW, W, NW",
    "zenith": "vaata otse üles",
    "moon": "vaata Kuud, kui see on taevas",
    "frames": "liigu kaadri kaupa ja peata",
    "play": "esita / peata (peatamine viib praegusse hetke)",
    "temperature": "temperatuurikiht",
    "wind": "tuulekiht",
    "alerts": "hoiatuste kiht",
    "theme": "vali teema",
    "satellite": "radar / satelliit",
    "help_title": "klahvid",
    "help_close": "esc sulge",
    "help_pan": "nihuta",
    "help_hover": "tuvasta",
    "help_zoom": "suumi",
    "help_search": "otsi",
    "help_keys": "see loend",
    "help_quit": "välju",
}


WEATHER = {
    "month_temperature": "Tunnitemperatuur",
    "month_departure": "Kõrvalekalle aastate {span} tunnikeskmisest",
    "month_from_average": "{value} keskmisest",
    "month_at_average": "keskmine",
    "month_estimate": "Värske mudelihinnang",
    "month_repeat": "Korduv kellatund: mõlema näidu keskmine",
    "month_small": "See vaade vajab vähemalt {cols} veergu ja {rows} rida.",
    "month_loading": "Tunniandmete laadimine…",
    "month_unavailable": "Tunniandmed pole saadaval.",
    "month_partial": "Osa tunniandmeid pole saadaval.",
    "month_average": "Keskmine: sama kellatund, kuupäevad seitsme päeva piires, kümme aastat.",
    "month_rows": "Madalas terminalis on kaks päeva ühel real; osutades näeb mõlemat.",
    "month_missing": "Puuduvad tunnid jäävad tühjaks; korduvatest kellatundidest võetakse keskmine.",
    "month_extremes": "Parem veerg: iga rea madalaim ja kõrgeim tunninäit.",
    # "E 30.": a date in figures is an ordinal and takes its stop
    "day_of_month": "{d}.",
    "today": "Täna",
    "today_short": "Täna",
    # {day} is a weekday's name or an ISO date, so it stands apart in
    # brackets, where neither needs a case
    "forecast_stale": "See prognoos on vana ({day}); uuemat ei õnnestunud laadida.",
    "forecast_stale_at": ("See prognoos on vana ({day}); uuemat ei õnnestunud laadida "
                          "kell {time}."),
    "forecast_fetching": "Uuema prognoosi laadimine…",
    "loading": "Laadimine",
    "alerts_unavailable": "Hoiatusi ei õnnestunud kontrollida.",
    "alerts_stale": "Hoiatused seisuga {when}; uuemaid ei õnnestunud kontrollida.",
    "retry_run": "Uuesti proovimiseks käivitage käsk veel kord.",
    "retry_key": "Uuesti proovimiseks vajutage r.",
    "credit_forecast": "Ilmaandmed: {source}",
    "credit_alerts": "Hoiatused: {source}",
    "credit_current": "Praegune ilm: {source}",
    "credit_observed": "Vaatlus kell {time}: {place}, {distance} kaugusel",
    # A unit stands apart from its number ("Arvukirjutus": 4 m, 8 °C)
    "metric_unit_sep": " ",
    "feels": "tajutav",
    "wind": "Tuul",
    "gusts": "puhangud",
    "humidity": "Õhuniiskus",
    "chance": "{p} tõenäosus",
    # The kind in the partitive, as the past day's total has it
    "chance_of": "{p} tõenäosusega {what}",
    "amount_between": "{amount} {a}–{b}",
    "amount_all_day": "{amount} päeva jooksul",
    "cloud": "Pilvisus {p}",
    "heaviest_around": "kõige tugevam umbes {time}",
    "dew_pt": "Kastepunkt",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    "metric_unit_sep_prose": " ",
    "precip_inch_prose": "{n} tolli",
    "until": "kuni {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Õhuniiskuse tõttu tundub soojem",
    "feels_sun": "Päikese tõttu tundub soojem",
    "feels_wind": "Tuule tõttu tundub jahedam",
    "feels_dry": "Kuiva õhu tõttu tundub jahedam",
    "feels_wind_cold": "Tuule tõttu tundub külmem",
    "feels_dry_cold": "Kuiva õhu tõttu tundub külmem",
    # "Homne kõrgeim temperatuur on 4 kraadi kõrgem kui tänane": the
    # reference day stands in the nominative after kui
    "degrees": "{n} kraadi",
    "degrees_one": "{n} kraad",
    # Bare sama takes mis, as ÕS has it ("sama mis õel"); kui follows a
    # comparative, or sama before an adjective
    "same_temp": "umbes sama mis {ref_day}",
    "bit_warmer": "veidi kõrgem kui {ref_day}",
    "bit_cooler": "veidi madalam kui {ref_day}",
    "warmer": "kõrgem kui {ref_day}",
    "cooler": "madalam kui {ref_day}",
    "much_warmer": "palju kõrgem kui {ref_day}",
    "much_cooler": "palju madalam kui {ref_day}",
    "warmer_by": "{diff} kõrgem kui {ref_day}",
    "cooler_by": "{diff} madalam kui {ref_day}",
    "today_subj": "Tänane kõrgeim temperatuur",
    "tomorrow_subj": "Homne kõrgeim temperatuur",
    "yesterday": "eilne",
    "today_ref": "tänane",
    "will_be": "{subject} on {comparison}",
    "will_be_then": "Kõrgeim temperatuur on {comparison}",
    "high_up_to": "{time} tõuseb temperatuur kuni {temp}",
    "high_only_up_to": "{time} tõuseb temperatuur ainult kuni {temp}",
    "highs_warmer": "{day} läheb soojemaks",
    "highs_cooler": "{day} läheb jahedamaks",
    "highs_much_warmer": "{day} läheb palju soojemaks",
    "highs_much_cooler": "{day} läheb palju jahedamaks",
    "highs_then_cooler": "{change}, {then} aga jälle jahedamaks",
    "highs_then_warmer": "{change}, {then} aga jälle soojemaks",
    # The precipitation.  What is falling stops as the subject ("vihm
    # lakkab"); what falls is in the partitive after sadama ("sajab
    # vihma", "hakkab sadama lund"), and a turn names the new kind after
    # the hour with sadama understood ("…, õhtul lund").  Once two kinds
    # have been named, "sadu", the precipitation, stops or turns heavy,
    # as the forecasts say "sadu lakkab".
    "ending": "{desc} lakkab {time}",
    "ending_pl": "{desc} lakkavad {time}",
    "continuing": "Kogu päeva sajab {desc_art}",
    "ending_becoming": ("Praegu sajab {desc_art}, {peak_time} hakkab sadama {peak_art} "
                        "ja sadu lakkab {time}"),
    "continuing_becoming": ("Praegu sajab {desc_art}, {peak_time} hakkab sadama {peak_art} "
                            "ja sadu jätkub kogu päeva"),
    "starting": "{time} hakkab tõenäoliselt sadama {desc_art}",
    "starting_becoming": "{time} hakkab tõenäoliselt sadama {desc_art}, {peak_time} {peak_art}",
    "starting_span": "{time} sajab tõenäoliselt {desc_art}",
    "starting_span_becoming": "{time} sajab tõenäoliselt {desc_art}, {peak_time} {peak_art}",
    "starting_span_heavier": "{time} sajab tõenäoliselt {desc_art}, {peak_time} sadu tugevneb",
    "starting_chance": "{time} võib sadada {desc_art}",
    "starting_chance_becoming": "{time} võib sadada {desc_art}, {peak_time} {peak_art}",
    "starting_sure": "{time} hakkab sadama {desc_art}",
    "starting_sure_becoming": "{time} hakkab sadama {desc_art}, {peak_time} {peak_art}",
    "continuing_night": "Kogu öö sajab {desc_art}",
    "continuing_night_becoming": ("Praegu sajab {desc_art}, {peak_time} hakkab sadama "
                                  "{peak_art} ja sadu jätkub kogu öö"),
    "ending_heavier": "Praegu sajab {desc_art}, {peak_time} sadu tugevneb ja lakkab {time}",
    "continuing_heavier": ("Praegu sajab {desc_art}, {peak_time} sadu tugevneb ja jätkub "
                           "kogu päeva"),
    "continuing_night_heavier": ("Praegu sajab {desc_art}, {peak_time} sadu tugevneb ja "
                                 "jätkub kogu öö"),
    "starting_heavier": "{time} hakkab tõenäoliselt sadama {desc_art}, {peak_time} sadu tugevneb",
    "starting_chance_heavier": "{time} võib sadada {desc_art}, {peak_time} sadu tugevneb",
    "starting_sure_heavier": "{time} hakkab sadama {desc_art}, {peak_time} sadu tugevneb",
    # Over a span of hours it falls, with no beginning to name.  The
    # end after a start said apart is the forecasts' "sadu lakkab"
    "starting_sure_span": "{time} sajab {desc_art}",
    "starting_ending": "{sentence}, sadu lakkab {time}",
    # After a break the next run may be another kind, so it is not
    # "again" of what fell before
    "more_later": "Pärast vaheaega hakkab {time} sadama {desc_art}",
    # The amount a sentence gives, {amount} below.  "Ligikaudu", as the
    # hour beside it has taken "umbes"
    "snow_about": "ligikaudu {amt}",
    "snow_about_inch": "ligikaudu toll",
    "snow_under_inch": "alla tolli",
    # "Õhtuks sajab ligikaudu 5 cm lund": by a time is its translative,
    # the "_by" parts of the day below
    "snow_by": "{time} sajab {amount} lund",
    "snow_first": "esmalt sajab {amount} lund",
    "snow_more_ending": "{sentence}, enne seda lisandub {amount} lund",
    "snow_more_by": "{sentence}, {time} lisandub {amount}",
    "snow_in_all": "{sentence}, kokku {amount}",
    "fog_ending": "Udu hajub {time}",
    "fog_continuing": "Udu püsib kogu päeva",
    "fog_continuing_night": "Udu püsib kogu öö",
    "fog_starting": "{time} tekib udu",
    "fog_starting_ending": "{time} tekib udu, mis hajub {end}",
    "shortly": "varsti",
    "in_about_an_hour": "umbes tunni pärast",
    "in_a_couple_hours": "paari tunni pärast",
    "around": "umbes {time}",
    "around_noon": "keskpäeva paiku",
    # Tomorrow's hours and a span of them, the dash of "kell 15–18" read
    # out: "kell 15 kuni 18".  Noon and midnight by their names, as
    # "keskpäeva paiku" has it, from them in the elative and until them
    # in the terminative "kuni" takes
    "around_tomorrow": "homme umbes {time}",
    "around_noon_tomorrow": "homme keskpäeva paiku",
    "around_midnight": "kesköö paiku",
    "span_hours": "{start} kuni {to}",
    "span_hours_tomorrow": "homme {start} kuni {to}",
    "noon_from": "keskpäevast",
    "noon_to": "keskpäevani",
    "midnight_from": "keskööst",
    "midnight_to": "keskööni",
    "same_time": "siis",
    "same_time_by": "selleks ajaks",
    "same_part_later": "hiljem",
    "overnight": "öösel",
    "early_tomorrow_morning": "homme varahommikul",
    "tomorrow_morning": "homme hommikul",
    "tomorrow_afternoon": "homme pärastlõunal",
    "tomorrow_evening": "homme õhtul",
    # The weekday in full in the adessive, from ON_DAY: "kolmapäeval"
    "on_day": "{day}",
    "then_early_morning": "varahommikul",
    "then_morning": "hommikul",
    "then_later_morning": "ennelõunal",
    "then_afternoon": "pärastlõunal",
    "then_later_afternoon": "hiljem pärastlõunal",
    "then_evening": "õhtul",
    "then_later_evening": "hiljem õhtul",
    "this_morning": "täna hommikul",
    "this_afternoon": "täna pärastlõunal",
    "this_evening": "täna õhtul",
    "tonight": "täna öösel",
    "this_morning_by": "keskpäevaks",
    "this_afternoon_by": "õhtuks",
    "this_evening_by": "ööks",
    "tonight_by": "keskööks",
    "tomorrow_morning_by": "homseks hommikuks",
    "tomorrow_afternoon_by": "homseks pärastlõunaks",
    "tomorrow_evening_by": "homseks õhtuks",
    "sky_clearing": "{time} taevas selgineb",
    "sky_clouding": "{time} pilvisus tiheneb",
    "on_full_day": "{day}",
    "rain_next_chance": "{time} võib sadada {desc_art}",
    "rain_next_likely": "{time} sajab tõenäoliselt {desc_art}",
    "rain_next": "{time} sajab {desc_art}",
    # "neljapäeval ja reedel", "neljapäevast laupäevani": the days' forms
    # are in DAY_SPANS
    "on_two_days": "{first} ja {second}",
    "from_day_to_day": "{first} {last}",
    "rain_run_heaviest": "{sentence}, kõige rohkem {day}",
    "tomorrow_and_day": "homme ja {second}",
    "from_tomorrow_to_day": "homsest {last}",
    "on_tomorrow": "homme",
    # The clause after the run takes sadama from it: "…, reedel ka
    # äikesevihma", "…, laupäeval aga lund"
    "rain_run_with": "{sentence}, {day} ka {with_art}",
    "rain_run_then": "{sentence}, {day} aga {with_art}",
    "rain_run_heaviest_with": "{sentence}, kõige rohkem {day}, mil sajab ka {with_art}",
    "gusts_to": "{time} on tuulepuhanguid kuni {speed}",
    # Puhanguti belongs to the wind: the forecasts set it after the
    # wind's own clause ("…, rannikul puhanguti 15 m/s"), so after a rain
    # sentence the wind is named
    "with_gusts": "{sentence}, tuul puhanguti kuni {speed}",
    # The freezing point, not zero, which is wrong in Fahrenheit
    "freeze_tonight": "{time} langeb temperatuur alla külmumispunkti, kuni {temp}",
    "freeze_light": "{time} langeb temperatuur alla külmumispunkti",
    "feels_ahead_hot": "{time} on tajutav temperatuur kuni {temp}",
    "feels_ahead_hot_humid": "Õhuniiskuse tõttu on tajutav temperatuur {time} kuni {temp}",
    "feels_ahead_hot_sun": "Päikese tõttu on tajutav temperatuur {time} kuni {temp}",
    "feels_ahead_cold": "{time} on tajutav temperatuur kuni {temp}",
    "feels_ahead_cold_wind": "Tuule tõttu on tajutav temperatuur {time} kuni {temp}",
    "past_precip": "Viimase 24 tunni jooksul on sadanud {amt} {ptype}",
    "snow": "lund",
    "rain": "vihma",
    # The freezing rain and drizzle the "Mix" days hold, as the term base
    # names them (jäätuvad sademed)
    "mixed_precip": "jäätuvaid sademeid",
    "Snow": "Lumi",
    "Rain": "Vihm",
    "Mix": "Jäätuv",
    "alert_unnamed": "Teadmata",
    "q_to_close": "q sulgeb",
    "o_to_open": "o avab brauseris",
    "scroll": "keri",
    "space_to_now": "tühik viib praegusse hetke",
    "hist_near_avg": "keskmise lähedal",
    "hist_above_avg": "{diff} üle keskmise",
    "hist_below_avg": "{diff} alla keskmise",
    "avg": "keskm.",
    "of_water": "{amt} vett",
}


# ilmateenistus.ee's phenomena, with its three grades (nõrk, mõõdukas,
# tugev).  Drizzle, freezing drizzle and rain, rime fog and snow grains,
# which it does not list, are the term base's.
CONDITIONS = {
    0: "Selge", 1: "Vähene pilvisus", 2: "Vahelduv pilvisus", 3: "Pilves",
    45: "Udu", 48: "Jäätuv udu",
    51: "Nõrk uduvihm", 53: "Mõõdukas uduvihm", 55: "Tugev uduvihm",
    56: "Jäätuv uduvihm", 57: "Jäätuv uduvihm",
    61: "Nõrk vihm", 63: "Mõõdukas vihm", 65: "Tugev vihm",
    66: "Jäätuv vihm", 67: "Jäätuv vihm",
    71: "Nõrk lumesadu", 73: "Mõõdukas lumesadu", 75: "Tugev lumesadu", 77: "Lumeterad",
    80: "Nõrk hoogvihm", 81: "Mõõdukas hoogvihm", 82: "Tugev hoogvihm",
    85: "Hooglumi", 86: "Tugev hooglumi",
    95: "Äikesevihm", 96: "Äikesevihm", 99: "Äikesevihm",
    "mostly_cloudy": "Pilves selgimistega",
}


# The nominative, for what stops ("Vihm lakkab"); the plain noun for
# the middle grade, as the forecasts write it in a sentence
PRECIP = {
    51: "nõrk uduvihm", 53: "uduvihm", 55: "tugev uduvihm",
    56: "jäätuv uduvihm", 57: "jäätuv uduvihm",
    61: "nõrk vihm", 63: "vihm", 65: "tugev vihm",
    66: "jäätuv vihm", 67: "jäätuv vihm",
    71: "nõrk lumesadu", 73: "lumesadu", 75: "tugev lumesadu", 77: "lumeterad",
    80: "nõrk hoogvihm", 81: "hoogvihm", 82: "tugev hoogvihm",
    85: "hooglumi", 86: "tugev hooglumi",
    95: "äikesevihm", 96: "äikesevihm", 99: "äikesevihm",
}


# Snow grains are plural, and stop as lakkavad
PRECIP_CLASSES = {"_pl": {77}}


# The partitive, after sadama: "sajab nõrka vihma", "hakkab sadama lund"
PRECIP_PARTITIVES = {
    51: "nõrka uduvihma", 53: "uduvihma", 55: "tugevat uduvihma",
    56: "jäätuvat uduvihma", 57: "jäätuvat uduvihma",
    61: "nõrka vihma", 63: "vihma", 65: "tugevat vihma",
    66: "jäätuvat vihma", 67: "jäätuvat vihma",
    71: "nõrka lund", 73: "lund", 75: "tugevat lund", 77: "lumeteri",
    80: "nõrka hoogvihma", 81: "hoogvihma", 82: "tugevat hoogvihma",
    85: "hooglund", 86: "tugevat hooglund",
    95: "äikesevihma", 96: "äikesevihma", 99: "äikesevihma",
}


# "On" a day is its adessive: esmaspäeval, reedel.  The one-letter
# abbreviations take no ending, so the full forms stand in.
ON_DAY = {0: "esmaspäeval", 1: "teisipäeval", 2: "kolmapäeval", 3: "neljapäeval",
          4: "reedel", 5: "laupäeval", 6: "pühapäeval"}


ON_FULL_DAY = {0: "esmaspäeval", 1: "teisipäeval", 2: "kolmapäeval", 3: "neljapäeval",
               4: "reedel", 5: "laupäeval", 6: "pühapäeval"}


# "neljapäeval ja reedel", "neljapäevast laupäevani"
DAY_SPANS = {
    "and_first": {0: "esmaspäeval", 1: "teisipäeval", 2: "kolmapäeval", 3: "neljapäeval",
                  4: "reedel", 5: "laupäeval", 6: "pühapäeval"},
    "and_second": {0: "esmaspäeval", 1: "teisipäeval", 2: "kolmapäeval", 3: "neljapäeval",
                   4: "reedel", 5: "laupäeval", 6: "pühapäeval"},
    "from": {0: "esmaspäevast", 1: "teisipäevast", 2: "kolmapäevast", 3: "neljapäevast",
             4: "reedest", 5: "laupäevast", 6: "pühapäevast"},
    "to": {0: "esmaspäevani", 1: "teisipäevani", 2: "kolmapäevani", 3: "neljapäevani",
           4: "reedeni", 5: "laupäevani", 6: "pühapäevani"},
}


# A place stands after a colon or as the object of salvesta, where it
# needs no ending
LOCATIONS = {
    "locations": "Asukohad",
    "add": "Lisa asukoht",
    "clear": "Tühjenda hiljutised asukohad",
    "loading": "Laadimine: {name}…",
    "failed": "Ilma laadimine ebaõnnestus: {name}. Proovige uuesti.",
    "save": "Salvesta {name} vaikimisi asukohaks",
    "saved": "{name} on nüüd kõigi vaadete vaikimisi asukoht.",
    "save_failed": "Vaikimisi asukohta ei õnnestunud salvestada. Proovige uuesti.",
    "place_failed": "Laadimine ebaõnnestus: {name}. Proovige uuesti.",
}


RADAR = {
    "loading": "laadimine…",
    "hint": ("tühik esita/peata · keri/←→ samm · +/- suum · lohista nihutamiseks / wasd · "
             "1 temp · 2 tuul · c teema · v satelliit · q välju"),
    "theme": "teema",
    "now": "praegu",
    # The place first, as it would need an ending after the distance
    "near": "{name}, {dist} {unit} {dir}",
    # The compass points by the symbols the EKI dictionary gives them
    # (lääs: W, edel: SW)
    "compass": "N NE E SE S SW W NW",
    "forecast": "prognoos",
    "echo_pct": "kaja {pct}%",
    "cloud_pct": "pilvisus {pct}%",
    "water": "vesi",
    "radar_unavailable": "radar pole saadaval ({err})",
    "credit_model": "Sademete mudel: {source} (siin radarit pole)",
    "no_frames": "radarikaadreid pole saadaval",
}


MAPS = {
    "hint": "wasd · v vaade · / otsi · ? abi",
    "hint_route": "r teekond · n tühjenda",
    "credit_terrain": "Maastik: {source}",
    "credit_lights": "Tuled: {source}",
    "credit_clouds": "Pilved: {source}",
    "credit_lake_depths": "Järvesügavus: {source}",
    "credit_directions": "Teekonnad: {source}",
    "unavailable": "maastik pole saadaval ({err})",
    "streets_unavailable": "tänavakaardi paanid pole saadaval ({err})",
    "offline": "paane pole",
    "mode_terrain": "maastik",
    "mode_street": "tänavad",
    "sun_over": "päike seniidis: {place}",
    "search_prompt": "otsi kohti",
    "search_dest_prompt": "otsi sihtkohta",
    "search_origin_prompt": "otsi lähtekohta",
    "search_hint": "↑↓ vali · enter mine · esc sulge",
    "search_none": "vasteid pole",
    "search_error": "otsing pole saadaval",
    "dir_wait": "teekonna arvutamine…",
    "dir_none": "teekonda pole",
    "dir_unavailable": "teekonnad pole saadaval",
    "profile_car": "autoga",
    "profile_bike": "rattaga",
    "profile_foot": "jalgsi",
    "dir_from": "kust",
    "dir_to": "kuhu",
    # The third of the panel's question words: "viis autoga" read as
    # "took it by car"
    "dir_mode": "kuidas",
    "steps_hint": "↑↓ samm · esc sulge",
    "help_zoom_pointer": "suumi kursori juurde",
    "help_reset": "tagasi algusesse",
    "help_view": "tänavad · maastik",
    "help_labels": "sildid ja jooned",
    "help_sky": "päevavalgus · pilved",
    "sky_daylight": "päevavalgus",
    "sky_clouds": "pilved",
    "help_spin": "pööra maakera",
    "help_directions": "teekond",
    "help_origin": "määra lähtekoht",
    "help_profile": "liikumisviis",
    "poi_airport": "lennujaam",
    "poi_peak": "tipp",
    "poi_station": "jaam",
    "poi_hospital": "haigla",
    "poi_civic": "asutus · kool",
    "poi_lodging": "majutus",
    "poi_notable": "muuseum · vaatamisväärsus",
    "poi_worship": "pühakoda",
    "poi_ferry": "praam · sadam",
    "poi_other": "koht",
    "poi_capital": "pealinn",
    # The road classes as Estonia's road register names them: põhi-,
    # tugi- and kõrvalmaantee
    "hov_motorway": "kiirtee",
    "hov_ramp": "ühendustee",
    "hov_trunk": "põhimaantee",
    "hov_primary": "tugimaantee",
    "hov_secondary": "kõrvalmaantee",
    "hov_minor": "tänav",
    "hov_service": "juurdesõidutee",
    "hov_path": "rada",
    "hov_rail": "raudtee",
    "hov_transit": "ühistranspordiliin",
    "hov_ferry": "praamiliin",
    "hov_river": "jõgi",
    "hov_stream": "oja",
    "hov_runway": "lennurada",
    "hov_taxiway": "ruleerimisrada",
    "hov_border": "piir",
    "hov_coast": "rannajoon",
    "hov_water": "vesi",
    "hov_park": "park",
    "hov_building": "hoone",
    "hov_urban": "hoonestatud ala",
}


# The tides are looded, always in the plural here: the singular loode
# is also the north-west.  High and low water are tõus and mõõn; the
# swell is ummiklainetus (EKI dictionary).
TIDES = {
    "space_to_now": "tühik viib praegusse hetke",
    "waves": "Lained",
    "swell": "Ummiklainetus",
    "water": "Vesi",
    "tide_model": "Open-Meteo loodete mudel",
    "model_point": "Loodete mudel",
    "station_id": "Jaam {id}",
    "loading": "Laadimine",
    "no_tides": "Loodete prognoosi pole: {name}.",
    "load_failed": "Loodete laadimine ebaõnnestus: {name}. Proovige uuesti.",
    "high": "Tõus",
    "low": "Mõõn",
    "no_data": "Loodete andmed puuduvad",
    "flood_stage": "üleujutuse tase",
    # {date} in figures, "16.6", set apart from the height in brackets
    "highest_on": "kõrgeim {h} ({date})",
    "predicted": "prognoos",
    "measured": "mõõdetud",
    "modeled": "mudel",
    "makeup_headline": "Mis siin loodeid liigutab",
    "makeup_twice": "Kaks korda ööpäevas",
    "makeup_once": "Kord ööpäevas",
    "makeup_moon": "Kuu",
    "makeup_sun": "Päike",
    "makeup_distance": "Kuu kaugus",
    "makeup_moon_tilt": "Kuu deklinatsioon",
    "makeup_sun_tilt": "Päikese deklinatsioon",
    "makeup_key_size": "Iga kõrgus on pool selle põhjuse tekitatud madal- ja kõrgvee vahest.",
    "makeup_key_gain": "× võrdleb seda sama panusega ideaalses ookeanis.",
    "makeup_key_sea": "Mere kuju ja sügavus muudavad, kui suureks see siin kasvab.",
    "makeup_key_phases": "noorkuu, täiskuu",
    # p for perigee, as English has it; the compass's north is N here
    "makeup_mark_near": "p",
    "makeup_key_near": "Kuu lähimas punktis",
    "makeup_key_far": "kõige kaugemal põhjas, lõunas",
    "makeup_key_equator": "ekvaatori kohal",
}


SUNSHINE = {
    "today": "täna",
    # "päeva" after pärast is the genitive, the same form after any
    # count
    "in_day": "{n} päeva pärast",
    "in_days": "{n} päeva pärast",
    "day_ago": "{n} päev tagasi",
    "days_ago": "{n} päeva tagasi",
    "sky_night": "öö",
    "sky_astronomical": "astronoomiline hämarik",
    "sky_nautical": "nautiline hämarik",
    "sky_civil": "tsiviilhämarik",
    "sky_day": "päev",
    "midnight_sun": "keskööpäike",
    "polar_night": "polaaröö",
    "solar_noon": "tõeline keskpäev",
    "sunrise": "päikesetõus",
    "sunset": "päikeseloojang",
}


HOURS = {"night": "öö", "in_time": "{dur} pärast", "koku": "1 koku", "fast": "paast",
         "midnight": "kesköö", "iftar": "iftar",
         "candles": "küünlad", "candle_lighting": "küünalde süütamine"}


# The time of day, then the bell's count, as the kanji have it; the
# full name adds the animal's hour, with the animals of ZODIAC
EDO_HOURS = {
    "ake_mutsu": "koidu kuus",
    "ake_mutsu_full": "koidu kuus, jänese tund",
    "asa_itsutsu": "hommiku viis",
    "asa_itsutsu_full": "hommiku viis, draakoni tund",
    "asa_yotsu": "hommiku neli",
    "asa_yotsu_full": "hommiku neli, mao tund",
    "hiru_kokonotsu": "keskpäeva üheksa",
    "hiru_kokonotsu_full": "keskpäeva üheksa, hobuse tund",
    "hiru_yatsu": "päeva kaheksa",
    "hiru_yatsu_full": "päeva kaheksa, lamba tund",
    "yuu_nanatsu": "õhtu seitse",
    "yuu_nanatsu_full": "õhtu seitse, ahvi tund",
    "kure_mutsu": "hämariku kuus",
    "kure_mutsu_full": "hämariku kuus, kuke tund",
    "yoru_itsutsu": "öö viis",
    "yoru_itsutsu_full": "öö viis, koera tund",
    "yoru_yotsu": "öö neli",
    "yoru_yotsu_full": "öö neli, sea tund",
    "yoru_kokonotsu": "kesköö üheksa",
    "yoru_kokonotsu_full": "kesköö üheksa, roti tund",
    "yoru_yatsu": "öö kaheksa",
    "yoru_yatsu_full": "öö kaheksa, härja tund",
    "akatsuki_nanatsu": "koidiku seitse",
    "akatsuki_nanatsu_full": "koidiku seitse, tiigri tund",
}


MOON = {
    "illuminated": "{pct}% valgustatud",
    "age": "päev {age} / {total}",
    "lunar_age": "Kuu vanus {age} p",
    "up_now": "Praegu taevas",
    "above_horizon": "{alt}° horisondi kohal",
    "below_horizon": "Horisondi all",
    "moonrise": "Kuutõus",
    "moonset": "Kuuloojang",
    "in_days": "{days} p pärast",
    "begins_at_sunset": "algab päikeseloojangul",
    "in_time": "{dur} pärast",
    "year_day": "Päev {n} / {total}",
    "week_of_summer": "suve {n}. nädal",
    "week_of_winter": "talve {n}. nädal",
    # The almanac's light and dark of the moon are the folk calendar's
    # noore kuu and vana kuu aeg (ÕS: "noore kuu v noorkuu, vana kuu
    # ajal"), the times for sowing and for root crops; "kahanev kuu" here
    # repeated the phase beside it
    "light_of_moon": "noore kuu aeg",
    "dark_of_moon": "vana kuu aeg",
    "good_for": "Soodne: {things}",
    "hold_off": "Ebasoodne: {things}",
    "light_good": "maapealsete kultuuride külv, pookimine, ümberistutamine",
    "light_hold": "juurviljad",
    "dark_good": "juurviljad, pügamine, rohimine",
    "dark_hold": "maapealsete kultuuride külv",
    "solunar_major": "Solunaarne põhiperiood",
    "solunar_minor": "kõrvalperiood",
    # et.wikipedia's "Pööripäev": Estonian names all four pööripäev
    "spring_equinox": "Kevadine pööripäev",
    "summer_solstice": "Suvine pööripäev",
    "autumn_equinox": "Sügisene pööripäev",
    "winter_solstice": "Talvine pööripäev",
    "lunar_date": "{month}. kuu {day}. päev",
    "lunar_date_leap": "{month}. lisakuu {day}. päev",
    "lunar_month_start": "k{month}",
    # {month} may be "8/8", which takes no ordinal stop, so the number
    # follows the noun
    "thai_month": "kuu {month}",
    "thai_waxing": "{month} · kasvava kuu {day}. päev",
    "thai_waning": "{month} · kahaneva kuu {day}. päev",
    # ZODIAC holds each animal's stem, so the year is one word, as
    # et.wikipedia titles them: "Hobuseaasta", "Koera-aasta"
    "animal_year": "{animal}aasta",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Täna on Wan Phra",
    # A date is an ordinal with its stop, then the month: "23. ramadaan
    # 1447 AH".  AH is et.wikipedia's "Hidžra" (Anno Hegirae).
    "hijri_date": "{day}. {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day}. {month} {year}",
    "rosh_chodesh": "Roš hodeš {month}",
}


MOON_CALENDARS = {
    "chinese": "Hiina",
    "japanese": "Jaapani",
    "korean": "Korea",
    "vietnamese": "Vietnami",
    "thai": "Tai",
    "hawaiian": "Havai",
    "samoan": "Samoa",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwaschi",
    "islamic": "Islami",
    "hebrew": "Juudi",
    "icelandic": "Islandi",
    "almanac": "Old Farmer's Almanac",
    "none": "puudub",
}


# No Estonian source lists the solar terms, so the twenty that are not
# equinoxes or solstices keep their pinyin; those four take Estonian's
# pööripäev, as MOON's seasons do.
SOLAR_TERMS = {
    "spring_equinox": "Kevadine pööripäev",
    "clear_and_bright": "Qingming",
    "grain_rain": "Guyu",
    "start_of_summer": "Lixia",
    "grain_buds": "Xiaoman",
    "grain_in_ear": "Mangzhong",
    "summer_solstice": "Suvine pööripäev",
    "minor_heat": "Xiaoshu",
    "major_heat": "Dashu",
    "start_of_autumn": "Liqiu",
    "end_of_heat": "Chushu",
    "white_dew": "Bailu",
    "autumn_equinox": "Sügisene pööripäev",
    "cold_dew": "Hanlu",
    "frosts_descent": "Shuangjiang",
    "start_of_winter": "Lidong",
    "minor_snow": "Xiaoxue",
    "major_snow": "Daxue",
    "winter_solstice": "Talvine pööripäev",
    "minor_cold": "Xiaohan",
    "major_cold": "Dahan",
    "start_of_spring": "Lichun",
    "rain_water": "Yushui",
    "awakening_of_insects": "Jingzhe",
}


# et.wikipedia's "Hiina uusaasta" names the new year and the
# laternafestival that ends it, and its "Tết" the Vietnamese new year.
# The other Chinese festivals have no Estonian name and keep their
# pinyin; Japan's, Korea's and Vietnam's keep their own, Hùng Kings' Day
# and the Kitchen Gods' day theirs in Vietnamese.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Hiina uusaasta",
    "lantern_festival": "Laternafestival",
    "dragon_boat": "Duanwu",
    "qixi": "Qixi",
    "mid_autumn": "Zhongqiu",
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
    "tet_trung_thu": "Tết Trung Thu",
    "kitchen_gods": "Ông Táo về trời",
}


# The Thai festivals have no Estonian names and keep the Thai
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
    "source": "Allikas: {site}",
}


# The stem animal_year joins to aasta, with the hyphen et.wikipedia's
# titles take where three a's would meet: Rotiaasta, Härja-aasta,
# Tiigriaasta, Jäneseaasta, Draakoniaasta, Maoaasta, Hobuseaasta,
# Lamba-aasta, Ahviaasta, Kukeaasta, Koera-aasta, Sea-aasta
ZODIAC = {
    "rat": "Roti",
    "ox": "Härja-",
    "tiger": "Tiigri",
    "rabbit": "Jänese",
    "dragon": "Draakoni",
    "snake": "Mao",
    "horse": "Hobuse",
    "goat": "Lamba-",
    "monkey": "Ahvi",
    "rooster": "Kuke",
    "dog": "Koera-",
    "pig": "Sea-",
}


# et.wikipedia's "Islami kalender", in lower case as Estonian writes
# every month, with ramadaan as the ÕS and its own article spell it
HIJRI_MONTHS = {
    "muharram": "muharram",
    "safar": "safar",
    "rabi_al_awwal": "rabi' al-awwal",
    "rabi_al_thani": "rabi' al-thani",
    "jumada_al_ula": "jumada al-awwal",
    "jumada_al_thani": "jumada al-thani",
    "rajab": "rajab",
    "shaban": "sha'ban",
    "ramadan": "ramadaan",
    "shawwal": "shawwal",
    "dhu_al_qadah": "dhu al-qi'dah",
    "dhu_al_hijjah": "dhu al-hijjah",
}


# Paastulõpupüha is the Estonian name et.wikipedia's "‘Īd al-Fiţr"
# gives; ohvripüha is ERR's for Eid al-Adha.  The rest have no Estonian
# name and keep the transliteration, with š as et.wikipedia writes it.
HIJRI_OBSERVANCES = {
    "new_year": "Islami uusaasta",
    "ashura": "Ašura",
    "mawlid": "Mawlid",
    "ramadan": "Ramadaan algab",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Paastulõpupüha",
    "arafah": "Arafati päev",
    "eid_adha": "Ohvripüha",
}


# Nowruz is et.wikipedia's title; the others have no Estonian names and
# keep the Persian
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Päike", "moon": "Kuu",
    "mercury": "Merkuur", "venus": "Veenus", "mars": "Marss",
    "jupiter": "Jupiter", "saturn": "Saturn", "uranus": "Uraan",
    "neptune": "Neptuun",
    "facing": "suund {dir}",
    "field_of_view": "laius {deg}°",
    "overhead": "seniidis",
    "planets_none": "planeete pole taevas",
    "star": "täht",
    "magnitude": "{mag} mag",
    "search_prompt": "nimi või kataloogitähis",
    "search_none": "sellenimelist ei leitud",
    "rises_at": "{name} tõuseb kell {time}, suund {dir}",
    "never_rises": "{name} ei tõuse siin kunagi",
    "search_jump": "enter uuesti viib sellele hetkele",
    "tradition": "traditsioon",
}


# A people or a country's name in the genitive stands for its sky
# ("Hiina"); a proper name stays as it is
SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "Valgevene",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Hiina",
    "chinese-modern": "Tänapäeva Hiina",
    "hawaiian": "Havai",
    "indian": "Veeda-aegne India",
    "japanese": "Jaapani kuujaamad",
    "mandar": "Mandar",
    "maori": "Maoori",
    "mongolian": "Mongoli",
    "norse": "Muinasskandinaavia",
    "romanian": "Rumeenia",
    "ruelle": "Ruelle",
    "sami": "Saami",
    "siberian": "Siberi",
    "tongan": "Tonga",
    "tukano": "Tukano",
    "snt": "Lääne (Sky & Telescope)",
    "rey": "Lääne (H.A.Rey)",
}


# et.wikipedia's "Juudi kalender", in lower case as its running text
# writes them ("15. kuni 21. tišrini")
HEBREW_MONTHS = {
    "nisan": "nisan",
    "iyar": "ijar",
    "sivan": "sivan",
    "tammuz": "tamuz",
    "av": "aav",
    "elul": "elul",
    "tishrei": "tišri",
    "cheshvan": "hešvan",
    "kislev": "kislev",
    "tevet": "tevet",
    "shevat": "ševat",
    "adar": "adar",
    "adar_2": "adar II",
    "adar_1": "adar I",
}


# et.wikipedia's articles name Jom Kippur, Sukkot, Hanuka, Paasapühad
# and Šavuot.  The rest have no Estonian article, and take the
# transliteration those articles and "Juudi kalender" use (š, h).
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roš hašana",
    "yom_kippur": "Jom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Šemini atseret",
    "simchat_torah": "Simhat Tora",
    "shemini_atzeret_simchat_torah": "Šemini atseret / Simhat Tora",
    "hanukkah": "Hanuka",
    "tu_bishvat": "Tu bišvat",
    "purim": "Purim",
    "pesach": "Paasapühad",
    "shavuot": "Šavuot",
    "tisha_bav": "Tiša beav",
}


# The command line, after the GNU tools' Estonian: "Kasutamine:",
# "võti" for an option, the singular imperative for what an option does
# ("väljasta see abiinfo ja lõpeta töö") and the plural for what the
# program asks of the reader ("proovige").  A slot stands where it needs
# no case: as the subject, after a colon, in quotes, or after a noun that
# names it ("kataloogis {directory}").  Quotation marks in prose are
# ÕS's „…“, the closing one high and turned.
CLI = {
    "or_two": "{first} või {last}",
    "or_more": "{rest} või {last}",

    "usage_description": ("linecast {version} – ilm, päikesevalgus, Kuu, tähistaevas, looded, "
                          "radar ja kaardid terminalis"),
    "section_commands": "käsud",
    "section_settings": "seaded (ilma väärtuseta näitab seadet, väärtusega salvestab selle)",
    "section_housekeeping": "hooldus",
    "usage_epilog": ("Ühe käivituse jaoks asendab seadet võti: --location \"Pärnu\" või "
                     "41.88,-87.63, --lang et, --imperial, --24h. Iga käsu võtmed näitab "
                     "--help."),
    "moon_tonight": "{icon} {name}, {percent} valgustatud",
    "blurb_weather": "Praegune ilm, temperatuurikõver, prognoos ja hoiatused",
    "blurb_sunshine": "Päikese kaar taevas koidust ehani või kogu aasta",
    "blurb_moon": "Kuu täna öösel, selle tõus ja loojang ning kuukalender",
    "blurb_sky": "Tähed, planeedid ja Linnutee, nagu neid taevas näete",
    "blurb_tides": "Lähima jaama looded, jaama puudumisel ülemaailmne mudel",
    "blurb_radar": "Ilmaradar kaardil, möödunud ja järgmine tund",
    "blurb_maps": "Tänavakaardid, varjutatud maastik ja teekonnad",
    "blurb_link": "Lühikäsud weather, moon, … linecasti kõrvale",
    "blurb_doctor": "Failide asukohad, terminali võimed, teenuste vastused",
    "blurb_completion": "Automaattäienduse skript: bash, zsh, fish või nushell",
    "blurb_location": "Kindel koht IP-aadressi järgi oletatu asemel",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: tuulekiiruse ühik muudest ühikutest olenemata",
    "blurb_clock": "12- või 24-tunnine kell",
    "blurb_week": "{choices}: nädala esimene päev Kuu kalendrivaates",
    "blurb_dewpoint": "{choices}: kastepunkt tuhmi joonena tunnigraafiku temperatuurikõvera taga",
    "blurb_dates": "{choices}: kuupäevade kalender (pärsia keeles vaikimisi solar-hijri)",
    "blurb_digits": ("latin (0-9) või native: millega arve kirjutatakse (pärsia keeles "
                     "vaikimisi native, ۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: traditsiooniline kalender, mida Kuu järgib",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong ja veel seitseteist või "
                      "none: kelle tähtkujusid taevas näitab"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili või none: "
                    "tunnid, milles sunshine päeva loeb"),

    "argparse_usage": "kasutamine: ",
    "argparse_options": "võtmed",
    "argparse_positionals": "argumendid",
    "argparse_error": "{prog}: viga: {message}",

    "help_flag": "väljasta see abiinfo ja lõpeta töö",
    "version_flag": "väljasta versiooniinfo ja lõpeta töö",
    "debug_flag": "väljasta diagnostikateave veavoogu (stderr)",

    "view_epilog": "Interaktiivses vaates näitab ? juhtklahve; Esc sulgeb abi.",
    "group_units_clock_language": "ühikud, kell ja keel",
    "group_units_language": "ühikud ja keel",
    "group_clock_language": "kell ja keel",
    "group_language": "keel",
    "group_icons_colors": "ikoonid ja värvid",
    "group_output": "väljund",
    "group_other": "muu",

    # Imperial units are the angloameerika ühikud: fahrenheit, mph and
    # inches
    "location_help": "asukoht kujul 'lat,lng' või kohanimi",
    "celsius_help": "temperatuurid Celsiuse kraadides, muudest ühikutest olenemata",
    "fahrenheit_help": "temperatuurid Fahrenheiti kraadides, muudest ühikutest olenemata",
    "kn_knots": "kn (sõlmed)",
    "wind_units_help": ("{choices}\nTuulekiirused selles ühikus, muudest ühikutest olenemata. "
                        "Vaikimisi: angloameerika ühikutega mph; meetermõõdustikus m/s neis "
                        "keeltes, mille prognoosid seda kasutavad, muidu km/h; 'linecast wind' "
                        "salvestab valiku"),
    "clock_24_help": "24-tunnine kell",
    "clock_12_help": "12-tunnine kell",
    "lang_help": ("{codes}; või piirkondlik variant: {variants}\nKeel, mida linecast räägib. "
                  "Vaikimisi: terminali keel; 'linecast language' salvestab valiku"),
    "icons_help": ("Nerd Fondi glüüfid, tavalised emojid või lihtne Unicode. Vaikimisi: mida "
                   "terminal näidata suudab; 'linecast icons' salvestab valiku"),
    "classic_colors_help": "fikseeritud palett terminali värvidele sobitatud paleti asemel",
    "print_help": "prindi üks kord interaktiivse vaate asemel",
    "width_help": ("joonistuslaius lahtrites või protsendina terminali laiusest, nt 80 või 50% "
                   "(tähendab ka --print)"),
    "height_help": ("joonistuskõrgus lahtrites või protsendina terminali kõrgusest, nt 24 või 50% "
                    "(tähendab ka --print)"),
    "oneline_help": "üks rida olekuriba või käsuviiba jaoks",
    "prose_help": "prindi prognoos sõnadena; koos võtmega --oneline selle järel",
    "json_help": "masinloetav JSON-väljund (tähendab ka --print)",
    "search_help": "otsi asukohta ja lõpeta töö",

    "zoom_invalid": "oodati nullist suuremat kraadide arvu, saadi {value}",
    "dimension_invalid": "oodati positiivset lahtrite arvu või protsenti (0 < % <= 100)",
    "wind_units_invalid": "oodati üht neist: {choices}; saadi {value}",
    "flags_together": "{first} ja {second} ei sobi kokku",
    "size_flags_together": ("--width ja --height määravad vaate suuruse; neid ei saa kasutada "
                            "koos võtmega {flags}"),
    "view_flag_refused_today": ("{flag} ei anna väljundit koos võtmega {mode} ({flag} on vaade; "
                                "{mode} kirjeldab tänast päeva)"),
    "view_flag_refused_now": ("{flag} ei anna väljundit koos võtmega {mode} ({flag} on vaade; "
                              "{mode} kirjeldab praegust hetke)"),

    "weather_metric_help": "meetermõõdustik: °C, km/h (m/s neis keeltes, mis seda kasutavad), mm",
    "weather_imperial_help": "angloameerika ühikud: °F, mph, tollid",
    "weather_temp_range_help": ("temperatuurigraafiku skaala: tüüpiline aasta siin (climate), "
                                "ainult see prognoos (forecast) või -40 kuni 50 °C (world). "
                                "Vaikimisi: auto, mis on climate, kui aken on selleks piisavalt "
                                "kõrge"),
    "weather_no_shading_help": "ilma päeva ja öö varjutuseta tunnigraafiku taustal",
    "weather_dewpoint_help": "kastepunkt tuhmi joonena tunnigraafiku temperatuurikõvera taga",
    "weather_year_help": ("ava aastavaade: kõrgeimad ja madalaimad temperatuurid ning sademed "
                          "võrreldes viimase kümne aastaga (v vahetab vaadet: prognoos / kuu / aasta)"),
    "weather_month_help": ("ava selle kuu tunnitemperatuurid (nooled sirvivad kuid; m vahetab: "
                           "temperatuur / kõrvalekalle)"),
    "weather_month_departure_help": "ava selle kuu kõrvalekalded kümne aasta tunnikeskmisest",

    "tides_metric_help": "kõrgused meetrites",
    "tides_imperial_help": "kõrgused jalgades",
    "tides_location_help": ("leia oma asukoha asemel punktile 'lat,lng' või kohanimele "
                            "lähim jaam"),
    "tides_station_help": "jaama tunnus või nimi (mis tahes teenusepakkujalt)",
    "tides_search_help": "otsi jaama ja lõpeta töö; ilma päringuta sama mis --nearby",
    "tides_nearby_help": "loetle lähimad loodete jaamad ja lõpeta töö",
    "tides_month_help": "ava kuuvaade: iga päeva looded oma real (v vahetab vaateid)",
    "tides_year_help": ("ava aastavaade: prognoositud päevased ulatused ja mõõdetud äärmused, kus "
                        "need on olemas; vajab allikat, millel on aastaringsed prognoosid"),
    "tides_makeup_help": ("ava koostise vaade: mis loodeid kuu, aasta ja Kuu pika tsükli jooksul "
                          "liigutab; vajab allikat, millel on aastaringsed prognoosid"),

    "sunshine_no_text_help": "peida lisatekst, asukoht ja kell jäävad (t lülitab)",
    "sunshine_year_help": ("ava aastavaade: aasta iga päev päeva- ja öötaeva veeruna (v vahetab "
                           "vaateid)"),
    "sunshine_dst_help": ("näita aastavaates kellakeeramist astmetena, iga päev oma UTC nihkega "
                          "(vaikimisi: tänane nihe kogu aasta)"),
    "sunshine_hours_help": ("{choices}\nLoeb päeva mõne traditsiooni tundides. Palveajad "
                            "nimelise arvestusviisi või koolkonna järgi, nagu islamic-mwl, "
                            "loetleb 'linecast hours --help'. Vaikimisi: teie keele oma, kui see "
                            "on olemas; 'linecast hours' salvestab valiku"),

    "moon_no_text_help": "peida kettavaate tekst (t lülitab; kalender ei muutu)",
    "moon_month_help": ("ava kalendrivaade: kuu kalender Kuu faasidega (v vahetab vaateid)"),
    "moon_calendar_help": ("{choices}\nLisab traditsioonilise kalendri koos pühadega või Old "
                           "Farmer's Almanaci. Vaikimisi: teie keele oma kalender, kui see on "
                           "olemas; 'linecast calendar' salvestab valiku"),
    "moon_week_start_help": ("päev, millega kalendrivaate nädal algab. Vaikimisi: teie riigi "
                             "kalendrite tava; 'linecast week' salvestab valiku"),

    "sky_facing_help": ("vaatesuund: ilmakaar (N, NE, E, …) või suund kraadides (vaikimisi: Kuu, "
                        "kui see on taevas, muidu hele planeet, muidu lõuna)"),
    "sky_at_help": ("ava taevaobjekt nime või kataloogitähise järgi (Veega, Jupiter, Orion, M31), "
                    "suumituna nii, et see mahub vaatesse"),
    "sky_fov_help": ("mitu kraadi taevast on ekraani laiuses, 6 kuni 236 (vaikimisi 110; suumi "
                     "vaates klahvidega + ja -)"),
    "sky_culture_help": ("{choices}\nJoonistab IAU omade asemel teise traditsiooni tähtkujud ja "
                         "tähtede nimed; c sirvib neid vaates. Vaikimisi: teie keele oma taevas, "
                         "kui see on olemas; 'linecast culture' salvestab valiku"),

    "radar_metric_help": ("meetermõõdustik: °C, km/h (m/s neis keeltes, mis seda kasutavad), "
                          "kilomeetrid"),
    "radar_imperial_help": "angloameerika ühikud: °F, mph, miilid",
    "radar_zoom_help": "ülevalt alla näidatavate laiuskraadide arv (vaikimisi 6)",
    "radar_theme_help": ("{choices}\nVärviskaala, milles vihma ja lund joonistatakse; t valib "
                         "selle vaates. Vaikimisi: terminal, teie terminali paletist tehtud "
                         "skaala"),
    "radar_layer_help": ("{choices}\nMida kaart näitab: radari vihm ja lumi või tunnine "
                         "satelliidi pilvemosaiik; S vahetab neid vaates. Vaikimisi: radar"),
    "radar_layers_help": ("{choices}\nLisaks temperatuur toonina ja tuul nooltena; 1 ja 2 "
                          "lülitavad neid vaates. Vaikimisi: mitte kumbki"),
    "radar_source_help": ("librewxr, rainviewer või iem (NEXRAD, ainult USA): üks kaadrite "
                          "allikas koha järgi valitu asemel, et võrrelda, mida igaüks näitab"),

    "maps_metric_help": "meetermõõdustik: kilomeetrid ja meetrid",
    "maps_imperial_help": "angloameerika ühikud: miilid ja jalad",
    "maps_no_text_help": "peida päis ja jalus (t lülitab; f juhib silte)",
    "maps_zoom_help": ("ülevalt alla näidatavate laiuskraadide arv (vaikimisi tänavavaates "
                       "0.05, maastikul 4)"),
    "maps_view_help": ("tänavakaart, maastiku reljeef või now: aeglaselt pöörlev maakera "
                       "päevavalguse ja pilvedega, tekst ja sildid peidetud (t, f, tühik lülitavad). "
                       "Vaikimisi: street"),
    "maps_to_help": "teekond lähtekohast kohani või punktini 'lat,lng'",
    "maps_from_help": "teekond kohast või punktist 'lat,lng' (vaikimisi: teie asukoht)",
    "maps_profile_help": "{choices}: liikumisviis (vaikimisi car)",

    "completion_description": ("Prindi kesta automaattäienduse skript, mis hõlmab kõiki käske, "
                               "võtmeid ja lühinimesid"),
    "completion_epilog": ("Bash ja zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: salvestage skript kataloogi "
                          "~/.config/nushell/completions ja võtke see failis config.nu "
                          "kasutusele käsuga `use`; see hõlmab neid lühinimesid, mille "
                          "`linecast link` on selleks ajaks loonud."),
    "completion_shell_help": "bash, zsh, fish või nu (nushell)",
    "completion_unknown_shell": "linecast completion: tundmatu kest '{shell}'",
    "completion_shells": "Oodati üht neist: {shells}",

    "link_description": "Loo (või eemalda) lühikäsud linkidena linecastile",
    "link_dir_help": "kuhu lingid luuakse (vaikimisi: linecasti kõrvale)",
    "link_remove_help": "eemalda selle käsu loodud lingid",
    "link_in": "kataloogis {directory}:",
    "link_linked": "{name}: lingitud linecastiga",
    "link_copied": "{name}: kopeeritud linecastist",
    "link_kept": "juba lingitud: {names}",
    "link_refused": ("{name}: siia on paigaldatud midagi muud, jäeti puutumata (kasutage selle "
                     "asemel alias {name}='linecast {name}')"),
    "link_not_on_path": "Kataloog {directory} pole teie muutujas PATH.",
    "link_removed": "eemaldatud: {names}",
    "link_none_removed": "pole midagi eemaldada",
    "link_not_ours": "{name}: pole link linecastile, jäeti puutumata",
    "link_no_binary": ("linecast link vajab paigaldatud linecasti programmi; käivitage see "
                       "käsuga `linecast link`, mitte python -m kaudu."),
    "link_not_a_directory": "{directory} ei ole kataloog.",
    "link_cannot_write": ("Kataloogi {directory} ei saa kirjutada: {reason}. --dir loob lingid "
                          "teie enda kataloogi, mis on muutujas PATH, näiteks ~/.local/bin."),

    "unknown_command": "linecast: tundmatu käsk '{command}'",
    "did_you_mean": "Kas mõtlesite '{command}'?",
    "run_help": "Kasutusjuhend: 'linecast --help'.",
    "place_not_found": "Päringule „{query}“ ei leitud ühtegi kohta.",
    "place_off_planet": ("„{query}“ ei ole Maal: laiuskraad on vahemikus -90 kuni 90 ja "
                         "pikkuskraad -180 kuni 180."),
    "search_failed": "Otsing ebaõnnestus: {error}",
    "location_unknown": "Asukohta ei õnnestunud määrata.",
    "weather_unavailable": "Ilmaandmeid ei õnnestunud laadida.",
    "search_usage_flag": "Kasutamine: {prog} --location LAT,LNG",
    "search_usage_or": "       või: linecast location set LAT,LNG",
    "search_usage": "Kasutamine: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: vigane liikumisviis '{profile}' – valige {choices}",
    "maps_geocoder_unreachable": "maps: kohaotsinguga ei saadud ühendust ({flag})",
    "radar_unknown_theme": "Tundmatu radari teema „{theme}“. Teemad: {themes}.",
    "radar_unknown_layers": "Tundmatu radari kiht väärtuses „{layers}“. Kihid: temp, wind.",
    "radar_unknown_layer": "Tundmatu radari kiht. Kihid: radar, satellite.",
    "radar_unknown_source": "Tundmatu radari allikas. Allikad: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "pole suund: {text}",
    "sky_not_found": "taevas pole midagi nimega {name}",
    # The nearest name is quoted, as did_you_mean quotes its command:
    # mõtlema would want it in the elative
    "sky_not_found_near": "taevas pole midagi nimega {name}; kas mõtlesite '{near}'?",
    "tides_no_station_matching": ("Päringule „{query}“ ei leitud ühtegi jaama. Lähimad jaamad "
                                  "loetleb `linecast tides --nearby`."),
    "tides_location_unknown": "Loodete jaama otsimiseks ei õnnestunud asukohta määrata.",
    "tides_no_station": ("100 meremiili raadiuses pole loodete jaama ja ülemaailmne loodete mudel "
                         "siia ei ulatu (sisemaa?)."),
    "tides_no_station_try": ("Proovige käsku `linecast tides --nearby`, mis loetleb lähimad "
                             "jaamad, või `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Rohkemate jaamade jaoks määrake LINECAST_TIDECHECK_KEY (tasuta, "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} pole jaama {station} puhul saadaval: sellel allikal pole "
                               "aastaringseid prognoose; proovige --month"),
    "tides_nearest": "Lähimad loodete jaamad:",
    "tides_more_stations": "... ja veel {n}",
    "tides_station_hint": "Ühe avamiseks kasutage `linecast tides --station <id or name>`.",
    # "3/50 päringut": a fraction takes the partitive whatever the count
    "tidecheck_used": "TideCheck: täna on kasutatud {used}/{limit} tasuta päringut (UTC)",
    "tidecheck_spent": ("TideCheck: kõik {limit} tasuta päringut on täna kasutatud (UTC); kuni "
                        "lähtestamiseni ainult vahemälust"),
    "tidecheck_sent": "TideCheck: täna on saadetud {used} päringut (UTC)",
    "tidecheck_sent_one": "TideCheck: täna on saadetud {used} päring (UTC)",

    "doctor_description": ("Näita, kus linecast oma faile hoiab, mida see terminalist näeb ja "
                           "millised teenused vastavad"),
    "doctor_offline_help": "jäta teenuste kontroll vahele",
    "doctor_json_help": "sama aruanne ühe JSON-objektina veateadete jaoks",

    "setting_fixed": "salvestatud",
    "setting_overridden": "Salvestatud seadet ({saved}) alistab {source}.",
    "setting_run_to_fix": "Selle salvestamiseks käivitage {commands}.",
    "setting_run_to_fix_one": "Ühe neist salvestamiseks käivitage {commands}.",
    "setting_run_auto_default": "Vaikeväärtuse taastamiseks käivitage '{command}'.",
    "setting_run_auto_again": "Et taas keelt järgida, käivitage '{command}'.",
    "setting_run_auto_instead": "Et selle asemel keelt järgida, käivitage '{command}'.",
    "setting_help_show": "näita praegust seadet {name} (vaikimisi)",
    "setting_help_auto_language": "kustuta salvestatud seade ja järgi keelt",
    "config_unsaved": "Seadeid ei õnnestunud salvestada faili {path}: {reason}",
    "config_unreadable": ("seda ei saanud lugeda ({error}); parandage või eemaldage see ja "
                          "proovige uuesti"),
    "config_not_object": ("see ei sisalda JSON-objekti; parandage või eemaldage see ja proovige "
                          "uuesti"),

    "location_description": ("Näita või määra kindel asukoht, mida kasutatakse IP-aadressi "
                             "järgi leitud asukoha asemel"),
    "location_help_set": "salvesta kindel asukoht",
    "location_help_place": "kohanimi või 'lat,lng'",
    "location_help_auto": "kustuta kindel asukoht ja kasuta IP-aadressi järgi leitud asukohta",
    "location_help_search": "loetle päringule vastavad kohad",
    "location_help_query": "osa kohanimest",
    "location_auto_tag": "auto (IP-aadressi järgi)",
    "location_run_auto": ("IP-aadressi järgi leitud asukoha juurde naasmiseks käivitage "
                          "'linecast location auto'."),
    "location_set": "Asukohaks on määratud {label} ({latlng})",
    "location_auto": "Asukohaks on määratud auto (IP-aadressi järgi)",

    "language_description": "Näita või määra keel, mida linecast räägib",
    "language_help_action": ("näita praegust keelt (vaikimisi), salvesta keelekood või auto, mis "
                             "järgib terminali keelt"),
    "language_epilog": ("Keeled: {codes}; piirkondlikud variandid {variants}. Sobib ka lokaadi "
                        "nimi (zh-TW on zh-Hant, pt_BR on pt) ning muu kahetäheline kood jäetakse "
                        "alles teenustele, mis selles keeles avaldavad (näiteks India "
                        "hoiatused), ülejäänu jääb aga ingliskeelseks."),
    "language_invalid": "'{value}' ei ole keelekood; valige: {codes}",
    "language_unspoken": "linecast seda keelt ei räägi, seega inglise keel, välja arvatud seal, kus teenus seda pakub",
    "language_default": "vaikimisi",
    "language_pick": "Valimiseks käivitage 'linecast language <code>', kus kood on üks järgmistest:",
    "language_variants": "või piirkondlik variant:",
    "language_run_auto": "Terminali keele järgimiseks käivitage 'linecast language auto'.",
    "language_set": "Keeleks on määratud {code} ({name})",
    "language_auto_locale": "Keeleks on määratud auto ({code} {name}, allikas {source})",
    "language_auto_english": "Keeleks on määratud auto (inglise)",

    "units_description": "Näita või määra eelistatud mõõtühikud",
    "units_help_metric": "°C, km/h (mõnes keeles m/s), mm ja meetrid kõikjal",
    "units_help_imperial": "°F, mph, tollid ja jalad kõikjal",
    "units_help_auto": "kustuta salvestatud ühikud ja kasuta riigi ühikuid",
    "units_auto_unknown": "auto: riik teadmata, seega metric",
    "units_set_metric": "Ühikuteks on määratud metric (°C, km/h või m/s, mm, meetrid)",
    "units_set_imperial": "Ühikuteks on määratud imperial (°F, mph, tollid, jalad)",
    "units_auto": "Ühikuteks on määratud auto (meetermõõdustik; USA-s angloameerika ühikud)",

    "wind_description": "Näita või määra tuulekiiruse ühik ilma- ja radarivaates",
    "wind_help_kmh": "kilomeetrit tunnis, muudest ühikutest olenemata",
    "wind_help_ms": "meetrit sekundis, muudest ühikutest olenemata",
    "wind_help_mph": "miili tunnis, muudest ühikutest olenemata",
    "wind_help_kn": "sõlmed, muudest ühikutest olenemata",
    "wind_help_auto": "kustuta salvestatud tuuleühik ning järgi ühikuid ja keelt",
    "wind_auto_tag": "auto: ühikud {units}, keel {code}",
    "wind_set": "Tuulekiiruse ühikuks on määratud {unit}",
    "wind_auto": "Tuulekiiruse ühikuks on määratud auto (järgib ühikuid ja keelt)",

    "clock_description": "Näita või määra eelistatud kellaaja vorming (12- või 24-tunnine)",
    "clock_help_12": "12-tunnine kell kõikjal",
    "clock_help_24": "24-tunnine kell kõikjal",
    "clock_help_auto": "kustuta salvestatud kellavorming ja kasuta riigi tava",
    "clock_value": "{n}-tunnine",
    "clock_auto_unknown": "auto: riik teadmata, seega 24-tunnine",
    "clock_set": "Kellavorminguks on määratud {n}-tunnine",
    "clock_auto": "Kellavorminguks on määratud auto (järgib riiki)",

    "week_description": "Näita või määra nädala esimene päev Kuu kalendrivaates",
    "week_help_monday": "nädal algab kõikjal esmaspäeval",
    "week_help_sunday": "nädal algab kõikjal pühapäeval",
    "week_help_saturday": "nädal algab kõikjal laupäeval",
    "week_help_auto": "kustuta salvestatud nädal ja kasuta riigi tava",
    "week_auto_unknown": "auto: riik teadmata, seega monday",
    "week_set": "Nädala alguseks on määratud {week}",
    "week_auto": "Nädala alguseks on määratud auto (järgib riiki)",

    "dewpoint_description": "Näita või määra, kas tunnigraafikul on kastepunkti joon",
    "dewpoint_help_off": "tunnigraafikul pole kastepunkti joont",
    "dewpoint_help_on": "kastepunkt tuhmi joonena tunnigraafiku temperatuurikõvera taga",
    "dewpoint_help_auto": "kustuta salvestatud seade (vaikimisi off)",
    "dewpoint_set": "Kastepunkti jooneks on määratud {value}",
    "dewpoint_auto": "Kastepunkti jooneks on määratud auto (vaikimisi off)",

    # The Solar Hijri calendar is et.wikipedia's "Iraani kalender"
    "dates_description": "Näita või määra kalender, milles kuupäevi kirjutatakse",
    "dates_help_gregorian": "Gregoriuse kalendri kuupäevad igas keeles",
    "dates_help_solar_hijri": "Iraani kalendri kuupäevad igas keeles",
    "dates_auto_tag": "auto: --lang fa korral solar-hijri, muidu gregorian",
    "dates_set": "Kuupäevade kalendriks on määratud {choice} igas keeles",
    "dates_auto": "Kuupäevade kalendriks on määratud auto (--lang fa korral solar-hijri, muidu gregorian)",

    "digits_description": "Näita või määra numbrimärgid, millega arve kirjutatakse",
    "digits_help_latin": "0-9 igas keeles",
    "digits_help_native": ("keele enda numbrimärgid (pärsia keeles ۰-۹); keeled, millel omi pole, "
                           "jäävad samaks"),
    "digits_auto_tag": "auto: keele enda numbrimärgid, kus need on, muidu 0-9",
    "digits_set_latin": "Numbrimärkideks on määratud 0-9 igas keeles",
    "digits_set_native": "Numbrimärkideks on määratud iga keele omad, kus need on",
    "digits_auto": "Numbrimärkideks on määratud auto (keele omad, kus need on, muidu 0-9)",

    "icons_description": "Näita või määra eelistatud ikoonikomplekt",
    "icons_help_nerd": "Nerd Fondi glüüfid kõikjal (font peab olema Nerd Font)",
    "icons_help_emoji": "tavalised emojid kõikjal",
    "icons_help_plain": "lihtne Unicode kõikjal",
    "icons_help_auto": "kustuta salvestatud ikoonid ja tuvasta need terminali järgi",
    "icons_detected": "Tuvastatud terminali järgi; torusse suunatud väljund on alati plain.",
    "icons_set_nerd": "Ikoonideks on määratud nerd (Nerd Fondi glüüfid)",
    "icons_set_emoji": "Ikoonideks on määratud emoji (tavalised emojid)",
    "icons_set_plain": "Ikoonideks on määratud plain (lihtne Unicode)",
    "icons_auto": "Ikoonideks on määratud auto (tuvastatakse terminali järgi)",

    # The calendars' own names open their lines and stay as they are; the
    # Northern Mariana Islands are et.wikipedia's Põhja-Mariaanid
    "calendar_description": "Näita või määra traditsiooniline kalender, mida Kuu järgib",
    "calendar_help_chinese": "农历 – kuud algavad noorkuuga, UTC+8",
    "calendar_help_japanese": "旧暦 – samad reeglid, UTC+9",
    "calendar_help_korean": "음력 – samad reeglid, UTC+9",
    "calendar_help_vietnamese": "âm lịch – samad reeglid, UTC+7",
    "calendar_help_thai": "จันทรคติไทย – Suriyayarti arvestus, วันพระ-päevad ja pühad",
    "calendar_help_hawaiian": ("Kaulana Mahina – ööd loetakse esimesest nähtavast kuusirbist "
                               "Hawaiʻi kohal"),
    "calendar_help_samoan": ("Ameerika Samoa – ööd loetakse esimesest nähtavast kuusirbist Pago "
                             "Pago kohal"),
    "calendar_help_chamorro": "Guam – ööd loetakse esimesest nähtavast kuusirbist Hagåtña kohal",
    "calendar_help_refaluwasch": "Põhja-Mariaanid – samad ööd, CHamoru ja refaluwaschi nimed koos",
    "calendar_help_islamic": ("Umm al-Qura – hidžra kalendri kuupäev Saudi Araabia ametliku "
                              "reegli järgi, koos ramadaani, id-pühade ja muude tähtpäevadega"),
    "calendar_help_hebrew": ("juudi kalender – kuupäev fikseeritud kalendri järgi, koos Roš "
                             "hašana, paasapühade ja muude pühadega"),
    "calendar_help_icelandic": ("Misseristal – vana Islandi kalendri suve- ja talvenädalad, kuud "
                                "Harpa–Einmánuður ning nimelised päevad ja kuud"),
    "calendar_help_almanac": "Old Farmer's Almanac – aiandus Kuu järgi ja solunaarsed perioodid",
    "calendar_help_none": "kalendriridu pole, keelest olenemata",
    "calendar_help_auto": "kustuta salvestatud kalender ja järgi keelt",
    "calendar_natural": ("--lang zh: chinese, ja: japanese, ko: korean, vi: vietnamese, th: thai, "
                         "fa või ar: islamic, he: hebrew, is: icelandic; muidu none"),
    "calendar_set_none": "Kalender on välja lülitatud; Kuu paneelil on ainult faasiread",
    "calendar_set_lunisolar": ("Kalendriks on määratud {choice}: Kuu näitab igas keeles "
                               "kuukalendri kuupäeva, päikeseperioodi ja järgmist püha"),
    "calendar_set_hawaiian": ("Kalendriks on määratud {choice}: Kuu nimetab igas keeles iga öö – "
                              "pō mahina, selle anahulu ja nõuande"),
    "calendar_set_samoan": ("Kalendriks on määratud {choice}: Kuu nimetab igas keeles iga öö "
                            "Ameerika Samoa kuukalendri järgi – Masina Fou kuni Masina Maunā"),
    "calendar_set_chamorro": ("Kalendriks on määratud {choice}: Kuu nimetab igas keeles iga öö "
                              "Guami kuukalendri järgi – Sinahen Håcha kuni Sinahi"),
    "calendar_set_refaluwasch": ("Kalendriks on määratud {choice}: Kuu nimetab igas keeles iga öö "
                                 "Põhja-Mariaanide kuukalendri järgi, CHamoru nimi ja "
                                 "refaluwaschi nimi kõrvuti"),
    "calendar_set_islamic": ("Kalendriks on määratud {choice}: Kuu näitab igas keeles hidžra "
                             "kuupäeva Umm al-Qura kalendri järgi, tulevat kuud ja järgmist "
                             "tähtpäeva"),
    "calendar_set_hebrew": ("Kalendriks on määratud {choice}: Kuu näitab igas keeles juudi "
                            "kalendri kuupäeva, tulevat kuud ja järgmist püha"),
    "calendar_set_icelandic": ("Kalendriks on määratud {choice}: Kuu näitab igas keeles vana "
                               "Islandi kalendri suve- või talvenädalat, kuud ning nimelisi päevi "
                               "ja kuid"),
    "calendar_set_thai": ("Kalendriks on määratud {choice}: Kuu näitab igas keeles kuukalendri "
                          "kuupäeva, järgmist วันพระ-päeva ja järgmist püha"),
    "calendar_set_almanac": ("Kalendriks on määratud {choice}: Kuu näitab igas keeles Old "
                             "Farmer's Almanaci aiandusreeglit ja päeva solunaarseid perioode"),
    "calendar_auto": ("Kalendriks on määratud auto (--lang zh: chinese, ja: japanese, ko: korean, "
                      "vi: vietnamese, th: thai, fa või ar: islamic, he: hebrew, is: icelandic; "
                      "muidu none)"),

    # The zmanim's and the prayers' names stay as the English has them;
    # a span between two of them is a dash, so neither takes a case
    "hours_description": "Näita või määra tunnisüsteem, milles sunshine päeva loeb",
    "hours_help_halachic": ("zmanim Gr\"a järgi: päikesetõusust loojanguni kaheteistkümnes osas, "
                            "koos päeva märkidega"),
    "hours_help_halachic_mga": ("zmanim Magen Avrahami järgi: alot–tzeit, seitsekümmend kaks "
                                "minutit kummalgi pool"),
    "hours_help_roman": "päeval kaksteist horae-tundi, öösel neli vigiliae-valvet",
    "hours_help_japanese": "不定時法 – kuus koku-tundi päeval ja kuus öösel, Edo kellade järgi",
    "hours_help_islamic": ("palveajad Fajr–Isha riigi arvestusviisi järgi ning paast "
                           "ramadaanil"),
    "hours_help_islamic_hanafi": "sama, Asr hanafi koolkonna järgi",
    "hours_help_islamic_shafii": "sama, Asr šafii koolkonna järgi",
    "hours_help_method": "arvestusviis „{name}“",
    "hours_help_swahili": ("suahiili aeg: saa 1 asubuhi kell seitse, saa 1 usiku kell seitse "
                           "õhtul"),
    "hours_help_none": "tunde pole, keelest olenemata",
    "hours_help_auto": "kustuta salvestatud tunnid ja järgi keelt",
    "hours_natural": "--lang sw: swahili, muidu none",
    "hours_run_to_choose": "Päeva lugemiseks mõne traditsiooni tundides käivitage {commands}.",
    "hours_run_auto": "Seade kustutamiseks käivitage '{command}'.",
    "hours_set_none": "Tunnid on välja lülitatud; sunshine kasutab tavalist kella",
    "hours_set_halachic": ("Tundideks on määratud {choice}: sunshine loeb päeva zmanim-aegades "
                           "Gr\"a järgi: kaksteist tundi päikesetõusust loojanguni ja päeva "
                           "märgid alot–tzeit"),
    "hours_set_halachic_mga": ("Tundideks on määratud {choice}: sunshine loeb päeva zmanim-aegades "
                               "Magen Avrahami järgi: kaksteist tundi alot–tzeit, seitsekümmend "
                               "kaks minutit kummalgi pool Päikest"),
    "hours_set_roman": ("Tundideks on määratud {choice}: sunshine loeb päeva päeva kaheteistkümne "
                        "horae-tunni ja öö nelja vigiliae-valve järgi"),
    "hours_set_japanese": ("Tundideks on määratud {choice}: sunshine loeb päeva päeva ja öö kuue "
                           "koku-tunni järgi, 明六つ–暮六つ, nii nagu Edo kellad neid lõid"),
    "hours_set_islamic": ("Tundideks on määratud {choice}: sunshine loeb päeva palveaegade "
                          "Fajr–Isha järgi riigi arvestusviisi alusel, koos ramadaani paastuga"),
    "hours_set_swahili": ("Tundideks on määratud {choice}: sunshine loeb päeva suahiili aja järgi: "
                          "kaksteist tundi kella kuuest hommikul ja kaksteist kella kuuest õhtul, "
                          "saa 1 asubuhi kell seitse"),
    "hours_set_islamic_hanafi": ("Tundideks on määratud {choice}: sunshine loeb päeva palveaegade "
                                 "järgi, Asr hanafi koolkonna hilisema aja järgi"),
    "hours_set_islamic_shafii": ("Tundideks on määratud {choice}: sunshine loeb päeva palveaegade "
                                 "järgi, Asr šafii koolkonna järgi, riigist olenemata"),
    "hours_set_method": ("Tundideks on määratud {choice}: sunshine loeb päeva palveaegade järgi "
                         "arvestusviisi „{name}“ alusel, riigist olenemata"),
    "hours_auto": "Tundideks on määratud auto (--lang sw: swahili, muidu none)",

    "culture_description": ("Näita või määra taevakultuur, mida käsk sky joonistab: kelle "
                            "tähtkujusid ja tähtede nimesid see kasutab"),
    "culture_help_none": "IAU taevas, keelest olenemata",
    "culture_help_auto": "kustuta salvestatud kultuur ja järgi keelt",
    "culture_natural": "--lang zh: chinese; muidu IAU taevas",
    "culture_run_to_fix": ("Ühe salvestamiseks käivitage 'linecast culture NAME'; 'linecast "
                           "culture --help' loetleb need."),
    "culture_set_none": "Kultuur on välja lülitatud; taevas kasutab IAU tähtkujusid ja nimesid",
    # {title} stands apart in brackets, so it agrees with nothing
    "culture_set": ("Kultuuriks on määratud {choice} ({title}): taevas joonistab selle tähtkujud "
                    "ja tähtede nimed igas keeles"),
    "culture_auto": "Kultuuriks on määratud auto (--lang zh: chinese; muidu IAU taevas)",
}


DOCTOR = {
    "paths": "teed",
    "terminal": "terminal",
    "preferences": "eelistused",
    "environment": "keskkond",
    "providers": "teenused",
    "version": "versioon",
    "platform": "platvorm",
    "install": "paigaldus",
    # The file, so it does not read as the eelistused section below
    "settings": "seadete fail",
    "cache": "vahemälu",
    "map_tiles": "kaardipaanid",
    "color": "värvid",
    "size": "suurus",
    "icons": "ikoonid",
    "glyph_check": "glüüfide test",
    "glyph_width": "glüüfide laius",
    "theme": "teema",
    "right_to_left": "paremalt vasakule",
    "script_check": "kirjade test",
    "units": "ühikud",
    "wind": "tuul",
    "clock": "kell",
    "dewpoint": "kastepunkt",
    "week": "nädal",
    "dates": "kuupäevad",
    "digits": "numbrid",
    "location": "asukoht",
    "language": "keel",
    "calendar": "kalender",
    "culture": "taevas",
    "hours": "tunnid",
    "install_temporary": "ajutine (get.sh); `pip install linecast` jätab selle alles",
    "settings_exists": "olemas; {keys}",
    "settings_ignored": "{name} (eiratud)",
    "settings_no_keys": "võtmeid pole",
    "not_created": "pole veel loodud",
    "cache_exists": "olemas; {count} faili, {size}",
    "cache_exists_one": "olemas; {count} fail, {size}",
    "more_than": "üle {count}",
    "cache_writable": "kirjutatav",
    "cache_not_writable": "EI OLE kirjutatav ({reason})",
    "map_tiles_size": "sellest {size} (piir {cap}, puhastatakse, kui maps käivitub)",
    "cache_legacy": "vana asukoht; ~/Library/Caches/linecast võetakse kasutusele, kui see on eemaldatud",
    "size_unknown": "teadmata (pole terminal)",
    "unset": "määramata",
    "set": "määratud",
    "not_tty": "stdout ei ole tty",
    "theme_classic": "fikseeritud palett (--classic-colors)",
    "theme_probed": "terminali palett (päritud terminalilt)",
    "theme_not_tty": "fikseeritud palett (pärimata: stdout ei ole tty)",
    "theme_no_answer": "fikseeritud palett (terminal ei vastanud päringule)",
    "theme_tmux": "keskkonnas {name}; terminali paleti edastamiseks on vaja tmux 3.6 või uuemat",
    "icons_nerd": "nerd font (see terminal sisaldab glüüfe)",
    "icons_emoji": ("emoji (interaktiivne terminal; kui teie font on Nerd Font, käivitage "
                    "'linecast icons nerd')"),
    "icons_plain_not_tty": "plain (stdout ei ole tty)",
    "icons_plain_console": ("plain (pole teada, et see konsool emojisid joonistab; 'linecast "
                            "icons' valib komplekti)"),
    "glyphs_measured": "selle terminali enda vastused",
    "glyphs_assumed": "oletatud; terminal ei vastanud päringule",
    "bidi_off": "ei järjestata (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminal (LINECAST_BIDI=terminal) järjestab iga osa ja ühendab tähed, "
                          "linecast paigutab need"),
    "bidi_terminal_known": ("{terminal} järjestab iga osa ja ühendab tähed, linecast paigutab "
                            "need"),
    "bidi_misplaces": ("{terminal} joonistab paremalt vasakule kirjutatud tekstile järgneva liiga "
                       "paremale ja linecast ei saa seda parandada: pärsia, araabia või heebrea "
                       "jaoks kasutage muud terminali"),
    "bidi_reads_backwards": ("kui pärsia, araabia või heebrea tekst on tagurpidi, on terminali "
                             "enda kahesuunaline kuvamine välja lülitatud: määrake "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast järjestab ja ühendab tähed ning palub terminalil need saadetud "
                      "kujul joonistada"),
    "bidi_tmux": ("tmuxi sees jõuab päring välise terminalini ainult seadega 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "looded {units} ({source})",
    "location_auto": "auto (IP-aadressi järgi)",
    "nothing_set": "midagi pole määratud",
    "providers_skipped": "vahele jäetud (--offline)",
}
