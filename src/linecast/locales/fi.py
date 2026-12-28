"""Finnish.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Suomi"


SETTINGS = {
    "decimal": ",",
    # Finnish sets the percent sign off with a space, "40 %", as
    # MOON.illuminated below does (Kielitoimiston ohjepankki).
    "percent": "{n} %",
    "metric_wind": "m/s",
}


DAY_NAMES = ["ma", "ti", "ke", "to", "pe", "la", "su"]


FULL_DAY_NAMES = ["maanantai", "tiistai", "keskiviikko", "torstai", "perjantai", "lauantai", "sunnuntai"]


FULL_MONTHS = ["tammikuu", "helmikuu", "maaliskuu", "huhtikuu", "toukokuu", "kesäkuu",
               "heinäkuu", "elokuu", "syyskuu", "lokakuu", "marraskuu", "joulukuu"]


# The Iranian months as CLDR's Finnish calendar data writes them, lower
# case as Finnish writes every month (Kotus)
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


MONTH_DAY = "{day}.{mnum}."


MOON_PHASES = ["Uusikuu", "Kasvava sirppi", "Ensimmäinen neljännes", "Kasvava kuu",
               "Täysikuu", "Vähenevä kuu", "Viimeinen neljännes", "Vähenevä sirppi"]


HELP = {
    "settings": "asetukset",
    "save_settings": "Tallenna muutokset",
    "unsaved": "ei tallennettu",
    "saved": "tallennettu",
    "settings_saved": "Tallennettu oletukseksi.",
    "hint_colors": "värit",
    "hint_mode": "tila",
    "hint_view": "vaihda näkymää",
    "weather_views": "ennuste / kuukausi / vuosi",
    "month_colors": "lämpötila / poikkeama keskiarvosta",
    "history_refresh": "päivitä tuntihistoria",
    "hint_help": "ohje",
    "key_wheel": "rulla",
    "key_space": "välilyönti",
    "key_hover": "osoita",
    "key_click": "napsautus",
    "key_drag": "vedä",
    "key_enter": "enter",
    "forecast": "selaa ennustetta",
    "now": "palaa nykyhetkeen",
    "alert": "lue varoitus",
    "radar_hover": "lue varoitukset, lämpötila ja tuuli",
    "browser": "avaa varoitus selaimessa",
    "refresh": "päivitä ennuste",
    "time30": "siirrä aikaa 30 minuuttia",
    "time15": "siirrä aikaa 15 minuuttia",
    "year": "päivä- / vuosinäkymä",
    "bar_colors": "palkkien värit",
    "sun_times": "auringonnousu ja -lasku",
    "turn_moon": "käännä Kuuta",
    "hide_text": "piilota / näytä teksti",
    "calendar": "kiekko / kalenteri",
    "months": "vaihda kuukautta",
    "years": "vaihda vuotta",
    "days": "vaihda päivää",
    "ends": "alku / loppu",
    "tide_views": "päivä- / kuukausi- / vuosi- / koostumusnäkymä",
    "tide_views_no_year": "päivä- / kuukausinäkymä",
    "tide_times": "vedenkorkeus sinä tuntina",
    "moon_times": "vaihe ja nousu- / laskuajat",
    "day": "avaa päivä kuunäkymässä",
    "look": "katsele ympärillesi",
    "target": "kohteeseen; uudelleen nousuaikaan",
    "figures": "tähdistökuviot / nimet",
    "cultures": "taivasperinteet",
    "calendars": "perinteiset kalenterit",
    "play_time": "aika: tunti / päivä / viikko sekunnissa",
    "compass": "suunta N, NE, E, SE, S, SW, W, NW",
    "zenith": "katso suoraan ylös",
    "moon": "katso Kuuta sen ollessa näkyvissä",
    "frames": "selaa ruutuja ja pysäytä",
    "play": "toista / tauko (palaa nykyhetkeen)",
    "temperature": "lämpötilataso",
    "wind": "tuulitaso",
    "alerts": "varoitustaso",
    "theme": "valitse teema",
    "satellite": "tutka / satelliitti",
    "help_title": "näppäimet",
    "help_close": "esc sulje",
    "help_pan": "siirrä",
    "help_hover": "tunnista",
    "help_zoom": "zoomaus",
    "help_search": "hae",
    "help_keys": "tämä lista",
    "help_quit": "lopeta",
}


WEATHER = {
    "month_temperature": "Tuntilämpötila",
    "month_departure": "Poikkeama vuosien {span} tuntikeskiarvosta",
    "month_from_average": "{value} keskiarvosta",
    "month_at_average": "keskiarvo",
    "month_estimate": "Tuore malliarvio",
    "month_repeat": "Toistuva kellonaika: molempien lukemien keskiarvo",
    "month_small": "Tämä näkymä tarvitsee vähintään {cols} saraketta ja {rows} riviä.",
    "month_loading": "Ladataan tuntihistoriaa…",
    "month_unavailable": "Tuntihistoria ei ole saatavilla.",
    "month_partial": "Osa tuntihistoriasta ei ole saatavilla.",
    "month_average": "Keskiarvo: sama kellonaika, päivämäärät seitsemän päivän sisällä, kymmenen vuotta.",
    "month_rows": "Matalissa päätteissä kaksi päivää rivillä; osoita nähdäksesi molemmat.",
    "month_missing": "Puuttuvat tunnit ovat tyhjiä; toistuvista tunneista lasketaan keskiarvo.",
    "month_extremes": "Oikea sarake: kunkin rivin pienin ja suurin tuntilukema.",
    "today": "tänään",
    "today_short": "tän",
    "forecast_stale": "Tämä ennuste on vanha ({day}); uudempaa ei saatu haettua.",
    "forecast_stale_at": "Tämä ennuste on vanha ({day}); uudempaa ei saatu haettua klo {time}.",
    "forecast_fetching": "Haetaan uudempaa ennustetta…",
    "loading": "Ladataan",
    "alerts_unavailable": "Varoituksia ei saatu haettua.",
    "alerts_stale": "Varoitukset päivitetty viimeksi {when}; uudempia ei saatu haettua.",
    "retry_run": "Suorita uudelleen yrittääksesi uudestaan.",
    "retry_key": "Paina r yrittääksesi uudelleen.",
    "credit_forecast": "Säätiedot: {source}",
    "credit_alerts": "Varoitukset: {source}",
    "credit_current": "Sää nyt: {source}",
    "credit_observed": "Havainto klo {time}: {place}, {distance} päässä",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "feels": "tunt.",
    "wind": "Tuuli",
    "gusts": "puuskat",
    "humidity": "Kosteus",
    "chance": "{p} todennäköisyys",
    "chance_of": "{what} {p} todennäköisyydellä",
    "cloud": "Pilvet {p}",
    "heaviest_around": "voimakkainta noin {time}",
    "amount_between": "{amount} klo {a}–{b}",
    "amount_all_day": "{amount} päivän mittaan",
    "dew_pt": "Kastept",
    "uv": "UV",
    "aqi": "AQI",
    "until": "{time} asti",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "Korkea ilmankosteus saa sään tuntumaan lämpimämmältä",
    "feels_sun": "Aurinko saa sään tuntumaan lämpimämmältä",
    "feels_wind": "Tuuli saa sään tuntumaan kylmemmältä",
    "feels_dry": "Kuiva ilma saa sään tuntumaan kylmemmältä",
    # Comparative line
    "same_temp": "suunnilleen sama kuin {ref_day}",
    "bit_warmer": "hieman korkeampi kuin {ref_day}",
    "bit_cooler": "hieman alempi kuin {ref_day}",
    "warmer": "korkeampi kuin {ref_day}",
    "cooler": "alempi kuin {ref_day}",
    "much_warmer": "paljon korkeampi kuin {ref_day}",
    "much_cooler": "paljon alempi kuin {ref_day}",
    "today_subj": "Tänään",
    "tomorrow_subj": "Huomenna",
    "yesterday": "eilen",
    "today_ref": "tänään",
    "will_be": "{subject} ylin lämpötila on {comparison}",
    # Precipitation line
    "ending": "{desc} loppuu {time}",
    "continuing": "{desc} jatkuu koko päivän",
    "ending_becoming": "{desc} jatkuu, {peak_time} tulee {peak_art}, ja sade loppuu {time}",
    "continuing_becoming": "{desc}, {peak_time} {peak_art} loppupäivän ajan",
    "starting": "{desc} alkaa todennäköisesti {time}",
    "starting_becoming": "{desc} alkaa todennäköisesti {time}, {peak_time} {peak_art}",
    "shortly": "pian",
    "in_about_an_hour": "noin tunnin kuluttua",
    "in_a_couple_hours": "parin tunnin kuluttua",
    "around": "noin {time}",
    "around_noon": "puolenpäivän aikaan",
    # Tomorrow's hours and a span of them, "klo" said once: "klo 15 ja
    # 18 välillä".  Noon and midnight by their names, as "puolenpäivän
    # aikaan" has it, and in the genitive "välillä" takes
    "around_tomorrow": "huomenna noin {time}",
    "around_noon_tomorrow": "huomenna puolenpäivän aikaan",
    "around_midnight": "keskiyön aikaan",
    "span_hours": "{start} ja {to} välillä",
    "span_hours_tomorrow": "huomenna {start} ja {to} välillä",
    "noon_from": "puolenpäivän",
    "noon_to": "puolenpäivän",
    "midnight_from": "keskiyön",
    "midnight_to": "keskiyön",
    "same_time": "samaan aikaan",
    "same_time_by": "siihen mennessä",
    "overnight": "yöllä",
    "early_tomorrow_morning": "huomenna varhain aamulla",
    "tomorrow_morning": "huomenna aamulla",
    "tomorrow_afternoon": "huomenna iltapäivällä",
    "tomorrow_evening": "huomenna illalla",
    "on_day": "{day}",
    # Past precip
    "past_precip": "Viimeisen 24\u00a0tunnin aikana on tullut {amt} {ptype}",
    "snow": "lunta",
    "rain": "sadetta",
    "mixed_precip": "sekasadetta",
    # Daily precip types
    "Snow": "Lumi",
    "Rain": "Sade",
    "Mix": "Seka",
    "alert_unnamed": "Tuntematon",
    # Alert modal hints
    "q_to_close": "q sulkeaksesi",
    "o_to_open": "o avataksesi selaimessa",
    "scroll": "vieritä",
    "space_to_now": "välilyönti palataksesi",
    # Historical comparison
    "hist_near_avg": "lähellä keskiarvoa",
    "hist_above_avg": "{diff} keskimääräistä korkeampi",
    "hist_below_avg": "{diff} keskimääräistä alempi",
    "avg": "keskiarvo",
    "of_water": "{amt} vetenä",
    "degrees": "{n}\u00a0astetta",
    "warmer_by": "{diff} korkeampi kuin {ref_day}",
    "cooler_by": "{diff} alempi kuin {ref_day}",
    "starting_chance": "{time} mahdollisesti {desc_art}",
    "starting_chance_becoming": "{time} mahdollisesti {desc_art}, {peak_time} {peak_art}",
    "starting_sure": "{desc} alkaa {time}",
    "starting_sure_becoming": "{desc} alkaa {time}, {peak_time} {peak_art}",
    "continuing_night": "{desc} jatkuu koko yön",
    "continuing_night_becoming": "{desc}, {peak_time} {peak_art} loppuyön ajan",
    # Likely over a span of hours, or in a part of the day: nothing
    # "alkaa" between seven and ten, so the rain is there in the
    # partitive as a chance of it is, and agrees with nothing
    "starting_span": "{time} todennäköisesti {desc_art}",
    "starting_span_becoming": "{time} todennäköisesti {desc_art}, {peak_time} {peak_art}",
    "starting_span_heavier": "{time} todennäköisesti {desc_art}, {peak_time} sade voimistuu",
    "starting_sure_span": "{time} {desc_art}",
    # The end after a start said apart: the weather turns dry, whatever
    # was falling by then
    "starting_ending": "{sentence}, ja sää poutaantuu {time}",
    "more_later": "{time} taas {desc_art}",
    # The amount a sentence gives, {amount} below.  "Arviolta", as the
    # hour beside it has taken "noin"; the inch is the total object of
    # sataa, "tuuman"
    "snow_about": "arviolta {amt}",
    "snow_about_inch": "arviolta tuuman",
    "snow_under_inch": "alle tuuman",
    "snow_by": "{time} lunta sataa {amount}",
    "snow_first": "ensin lunta sataa {amount}",
    "snow_more_ending": "{sentence}, sitä ennen lunta sataa vielä {amount}",
    "snow_more_by": "{sentence}, {time} lunta sataa vielä {amount}",
    "snow_in_all": "{sentence}, yhteensä {amount}",
    # Fog there will be is partitive, "sumua"; the fog that lifts is
    # the subject of hälvenee and nominative.
    "fog_ending": "Sumu hälvenee {time}",
    "fog_continuing": "Sumua koko päivän",
    "fog_continuing_night": "Sumua koko yön",
    "fog_starting": "{time} sumua",
    "fog_starting_ending": "{time} sumua, joka hälvenee {end}",
    "then_early_morning": "varhain aamulla",
    "then_morning": "aamulla",
    "then_later_morning": "myöhemmin aamupäivällä",
    "then_afternoon": "iltapäivällä",
    "then_later_afternoon": "myöhemmin iltapäivällä",
    "then_evening": "illalla",
    "then_later_evening": "myöhemmin illalla",
    "this_morning": "tänä aamuna",
    "this_afternoon": "tänä iltapäivänä",
    "this_evening": "tänä iltana",
    "tonight": "tänä yönä",
    "sky_clearing": "{time} selkenee",
    "sky_clouding": "{time} pilvistyy",
    "on_full_day": "{day}na",
    "rain_next_chance": "{time} mahdollisesti {desc_art}",
    "rain_next_likely": "{time} todennäköisesti {desc_art}",
    "rain_next": "{time} {desc_art}",
    "on_two_days": "{first}na ja {second}na",
    "from_day_to_day": "{first} {last}",
    "rain_run_heaviest": "{sentence}, eniten {day}",
    "tomorrow_and_day": "huomenna ja {second}na",
    "from_tomorrow_to_day": "huomisesta {last}",
    "on_tomorrow": "huomenna",
    "rain_run_with": "{sentence}, {day} myös {with_art}",
    "rain_run_then": "{sentence}, {day} sitten {with_art}",
    "rain_run_heaviest_with": "{sentence}, eniten {day}, jolloin myös {with_art}",
    "gusts_to": "{time} puuskia jopa {speed}",
    "with_gusts": "{sentence}, puuskissa jopa {speed}",
    # After a freeze, which is not a wind to have gusts in
    "with_gusts_freeze": "{sentence} ja puuskia jopa {speed}",
    "freeze_tonight": "{time} pakkasta, alimmillaan {temp}",
    "freeze_light": "{time} heikkoa pakkasta",
    "feels_ahead_hot": "Tuntuva lämpötila on {time} jopa {temp}",
    "feels_ahead_hot_humid": "Korkean ilmankosteuden vuoksi tuntuva lämpötila on {time} jopa {temp}",
    "feels_ahead_hot_sun": "Auringonpaisteessa tuntuva lämpötila on {time} jopa {temp}",
    "feels_ahead_cold": "Tuntuva lämpötila on {time} alimmillaan {temp}",
    "feels_ahead_cold_wind": "Tuulen vuoksi tuntuva lämpötila on {time} alimmillaan {temp}",
    "ending_pl": "{desc} loppuvat {time}",
    "ending_becoming_pl": "{desc} jatkuvat, {peak_time} tulee {peak_art}, ja sade loppuu {time}",
    "degrees_one": "{n}\u00a0aste",
    "will_be_then": "Ylin lämpötila on {comparison}",
    "high_up_to": "Ylin lämpötila on {time} jopa {temp}",
    "high_only_up_to": "Ylin lämpötila on {time} vain {temp}",
    "highs_warmer": "{day} sää lämpenee",
    "highs_cooler": "{day} sää viilenee",
    "highs_much_warmer": "{day} sää lämpenee selvästi",
    "highs_much_cooler": "{day} sää viilenee selvästi",
    "highs_then_cooler": "{change}, {then} taas viilenee",
    "highs_then_warmer": "{change}, {then} taas lämpenee",
    "ending_heavier": "{desc} voimistuu {peak_time} ja loppuu {time}",
    "ending_heavier_pl": "{desc} voimistuvat {peak_time} ja loppuvat {time}",
    "continuing_pl": "{desc} jatkuvat koko päivän",
    "continuing_becoming_pl": "{desc}, {peak_time} {peak_art} loppupäivän ajan",
    "continuing_heavier": "{desc} jatkuu koko päivän ja voimistuu {peak_time}",
    "continuing_heavier_pl": "{desc} jatkuvat koko päivän ja voimistuvat {peak_time}",
    "continuing_night_pl": "{desc} jatkuvat koko yön",
    "continuing_night_becoming_pl": "{desc}, {peak_time} {peak_art} loppuyön ajan",
    "continuing_night_heavier": "{desc} jatkuu koko yön ja voimistuu {peak_time}",
    "continuing_night_heavier_pl": "{desc} jatkuvat koko yön ja voimistuvat {peak_time}",
    "starting_pl": "{desc} alkavat todennäköisesti {time}",
    "starting_becoming_pl": "{desc} alkavat todennäköisesti {time}, {peak_time} {peak_art}",
    "starting_heavier": "{desc} alkaa todennäköisesti {time} ja voimistuu {peak_time}",
    "starting_heavier_pl": "{desc} alkavat todennäköisesti {time} ja voimistuvat {peak_time}",
    "starting_sure_pl": "{desc} alkavat {time}",
    "starting_sure_becoming_pl": "{desc} alkavat {time}, {peak_time} {peak_art}",
    "starting_sure_heavier": "{desc} alkaa {time} ja voimistuu {peak_time}",
    "starting_sure_heavier_pl": "{desc} alkavat {time} ja voimistuvat {peak_time}",
    "this_morning_by": "puoleenpäivään mennessä",
    "this_afternoon_by": "iltaan mennessä",
    "this_evening_by": "yöhön mennessä",
    "tonight_by": "puoleenyöhön mennessä",
    "tomorrow_morning_by": "huomisaamuun mennessä",
    "tomorrow_afternoon_by": "huomisiltapäivään mennessä",
    "tomorrow_evening_by": "huomisiltaan mennessä",
}


CONDITIONS = {
    0: "Selkeää", 1: "Melko selkeää", 2: "Puolipilvistä", 3: "Pilvistä",
    45: "Sumu", 48: "Härmäsumu",
    51: "Kevyt tihku", 53: "Tihku", 55: "Voimakas tihku",
    56: "Jäätävä tihku", 57: "Jäätävä tihku",
    61: "Kevyt sade", 63: "Sade", 65: "Voimakas sade",
    66: "Jäätävä sade", 67: "Jäätävä sade",
    71: "Kevyt lumisade", 73: "Lumisade", 75: "Voimakas lumisade", 77: "Lumijyväset",
    80: "Kevyet kuurot", 81: "Kuurot", 82: "Voimakkaat kuurot",
    85: "Lumikuurot", 86: "Voimakkaat lumikuurot",
    95: "Ukkonen", 96: "Ukkonen", 99: "Ukkonen",
    "mostly_cloudy": "Melko pilvistä",
}


# Heikko, not kevyt, for light: the Finnish Meteorological Institute's
# word for how hard it falls
PRECIP = {
    51: "heikko tihkusade", 53: "tihkusade", 55: "voimakas tihkusade",
    56: "jäätävä tihkusade", 57: "jäätävä tihkusade",
    61: "heikko sade", 63: "sade", 65: "voimakas sade",
    66: "jäätävä sade", 67: "jäätävä sade",
    71: "heikko lumisade", 73: "lumisade", 75: "voimakas lumisade", 77: "lumijyväset",
    80: "heikot sadekuurot", 81: "sadekuurot", 82: "voimakkaat sadekuurot",
    85: "lumikuurot", 86: "voimakkaat lumikuurot",
    95: "ukkonen", 96: "ukkonen", 99: "ukkonen",
}


PRECIP_CLASSES = {"_pl": {77, 80, 81, 82, 85, 86}}


PRECIP_PARTITIVES = {
    51: "heikkoa tihkusadetta", 53: "tihkusadetta", 55: "voimakasta tihkusadetta",
    56: "jäätävää tihkusadetta", 57: "jäätävää tihkusadetta",
    61: "heikkoa sadetta", 63: "sadetta", 65: "voimakasta sadetta",
    66: "jäätävää sadetta", 67: "jäätävää sadetta",
    71: "heikkoa lumisadetta", 73: "lumisadetta", 75: "voimakasta lumisadetta",
    77: "lumijyväsiä",
    80: "heikkoja sadekuuroja", 81: "sadekuuroja", 82: "voimakkaita sadekuuroja",
    85: "lumikuuroja", 86: "voimakkaita lumikuuroja",
    95: "ukkosta", 96: "ukkosta", 99: "ukkosta",
}


DAY_SPANS = {
    "from": {0: "maanantaista", 1: "tiistaista", 2: "keskiviikosta", 3: "torstaista", 4: "perjantaista", 5: "lauantaista", 6: "sunnuntaista"},
    "to": {0: "maanantaihin", 1: "tiistaihin", 2: "keskiviikkoon", 3: "torstaihin", 4: "perjantaihin", 5: "lauantaihin", 6: "sunnuntaihin"},
}


LOCATIONS = {
    "locations": "Paikat",
    "add": "Lisää paikka",
    "clear": "Tyhjennä viimeisimmät paikat",
    "loading": "Ladataan {name}…",
    "failed": "Paikan {name} säätä ei voitu ladata. Yritä uudelleen.",
    "save": "Tallenna {name} oletukseksi",
    "saved": "{name} on tallennettu kaikkien näkymien oletuspaikaksi.",
    "save_failed": "Oletuspaikkaa ei voitu tallentaa. Yritä uudelleen.",
    "place_failed": "Paikkaa {name} ei voitu ladata. Yritä uudelleen.",
}


RADAR = {
    "loading": "ladataan…",
    "hint": "välilyönti toista/tauko · vieritä/←→ askel · +/- zoomaus · vedä siirtääksesi / wasd · 1 lämpö · 2 tuuli · c teema · v satelliitti · q lopeta",
    "theme": "teema",
    "now": "nyt",
    "near": "{dist} {unit} {dir} kohteesta {name}",
    "compass": "P KO I KA E LO L LU",
    "forecast": "ennuste",
    "echo_pct": "{pct}% kaiku",
    "cloud_pct": "{pct}% pilviä",
    "water": "vesi",
    "radar_unavailable": "tutka ei saatavilla ({err})",
    "credit_model": "Sademalli: {source} (täällä ei tutkaa)",
    "no_frames": "ei tutkakuvia saatavilla",
}


MAPS = {
    "hint": "wasd · v näkymä · / haku · ? ohje",
    "hint_route": "r reitti · n tyhjennä",
    "credit_terrain": "Maasto: {source}",
    "credit_lights": "Valot: {source}",
    "credit_clouds": "Pilvet: {source}",
    "credit_lake_depths": "Järvisyvyys: {source}",
    "credit_directions": "Reitit: {source}",
    "unavailable": "maasto ei saatavilla ({err})",
    "streets_unavailable": "ruudut eivät saatavilla ({err})",
    "offline": "ei ruutuja",
    "mode_terrain": "maasto",
    "mode_street": "katukartta",
    # The place stands free after the colon, so a sea's name needs no
    # case: "aurinko zeniitissä: Tyynimeri"
    "sun_over": "aurinko zeniitissä: {place}",
    "search_prompt": "hae paikkoja",
    "search_dest_prompt": "hae määränpäätä",
    "search_origin_prompt": "hae lähtöpaikkaa",
    "search_hint": "↑↓ valitse · enter mene · esc sulje",
    "search_none": "ei osumia",
    "search_error": "haku ei saatavilla",
    "dir_wait": "lasketaan…",
    "dir_none": "ei reittiä",
    "dir_unavailable": "reitit eivät saatavilla",
    "profile_car": "autolla",
    "profile_bike": "pyörällä",
    "profile_foot": "kävellen",
    "dir_from": "mistä",
    "dir_to": "minne",
    "dir_mode": "tapa",
    "steps_hint": "↑↓ vaihe · esc sulje",
    "help_zoom_pointer": "zoomaa osoittimeen",
    "help_reset": "takaisin alkuun",
    "help_view": "katukartta · maasto",
    "help_labels": "nimiöt & viivat",
    "help_sky": "päivänvalo · pilvet",
    "sky_daylight": "päivänvalo",
    "sky_clouds": "pilvet",
    "help_spin": "pyöritä maapalloa",
    "help_directions": "reitti",
    "help_origin": "valitse lähtöpaikka",
    "help_profile": "kulkutapa",
    "poi_airport": "lentoasema",
    "poi_peak": "huippu",
    "poi_station": "asema",
    "poi_hospital": "sairaala",
    "poi_civic": "virasto · koulu",
    "poi_lodging": "majoitus",
    "poi_notable": "museo · nähtävyys",
    "poi_worship": "kirkko",
    "poi_ferry": "lautta · satama",
    "poi_other": "paikka",
    "poi_capital": "pääkaupunki",
    "hov_motorway": "moottoritie",
    "hov_ramp": "ramppi",
    "hov_trunk": "valtatie",
    "hov_primary": "pääväylä",
    "hov_secondary": "sivutie",
    "hov_minor": "katu",
    "hov_service": "huoltotie",
    "hov_path": "polku",
    "hov_rail": "rautatie",
    "hov_transit": "joukkoliikennelinja",
    "hov_ferry": "lautta",
    "hov_river": "joki",
    "hov_stream": "puro",
    "hov_runway": "kiitotie",
    "hov_taxiway": "rullaustie",
    "hov_border": "raja",
    "hov_coast": "rantaviiva",
    "hov_water": "vesi",
    "hov_park": "puisto",
    "hov_building": "rakennus",
    "hov_urban": "taajama",
}


TIDES = {
    "space_to_now": "välilyönti palataksesi",
    "waves": "Aallot",
    "swell": "Maininki",
    "water": "Vesi",
    "tide_model": "Open-Meteon vuorovesimalli",
    "model_point": "Vuorovesimalli",
    "station_id": "Asema {id}",
    "loading": "Ladataan",
    "no_tides": "Paikalle {name} ei ole vuorovesiennustetta.",
    "load_failed": "Paikan {name} vuorovesiä ei voitu ladata. Yritä uudelleen.",
    "high": "Nousuvesi",
    "low": "Laskuvesi",
    "no_data": "Ei vuorovesitietoja",
    "flood_stage": "tulvaraja",
    "highest_on": "korkein {h} {date}",
    "predicted": "ennuste",
    "measured": "havainto",
    "modeled": "malli",
    "makeup_headline": "Mikä vuorovettä täällä liikuttaa",
    "makeup_twice": "Kahdesti päivässä",
    "makeup_once": "Kerran päivässä",
    "makeup_moon": "Kuu",
    "makeup_sun": "Aurinko",
    "makeup_distance": "Kuun etäisyys",
    # "Kuun kallistuma" would read as the Moon's axis; the tilt is
    # given to its path, and to the Sun's
    "makeup_moon_tilt": "Kuun radan kaltevuus",
    "makeup_sun_tilt": "Auringon radan kaltevuus",
    "makeup_key_size": "Kukin korkeus on puolet tekijänsä aiheuttamasta lasku- ja nousuveden erosta.",
    "makeup_key_gain": "× vertaa sitä saman tekijän osuuteen ideaalisessa valtameressä.",
    "makeup_key_sea": "Meren muoto ja syvyys muuttavat sitä, kuinka suureksi se täällä tulee.",
    "makeup_key_phases": "uusikuu, täysikuu",
    # Not p (perigeum): P is north here. Not l (lähinnä): it reads as
    # a 1 or a bar under the axis. m for Maa, the Earth it is nearest
    "makeup_mark_near": "m",
    "makeup_key_near": "Kuu lähinnä Maata",
    "makeup_key_far": "kauimpana pohjoisessa, etelässä",
    "makeup_key_equator": "päiväntasaajan kohdalla",
}


SUNSHINE = {
    "today": "tänään",
    "in_day": "{n} päivän kuluttua",
    "in_days": "{n} päivän kuluttua",
    "day_ago": "{n} päivä sitten",
    "days_ago": "{n} päivää sitten",
    "sky_night": "yö",
    "sky_astronomical": "astronominen hämärä",
    "sky_nautical": "nauttinen hämärä",
    "sky_civil": "porvarillinen hämärä",
    "sky_day": "päivä",
    "midnight_sun": "yötön yö",
    "polar_night": "kaamos",
    "solar_noon": "aurinkokeskipäivä",
    "sunrise": "auringonnousu",
    "sunset": "auringonlasku",
}


CHART_MONTHS = ["tam", "hel", "maa", "huh", "tou", "kes",
                "hei", "elo", "syy", "lok", "mar", "jou"]


HOURS = {"night": "yö", "in_time": "{dur} kuluttua", "koku": "1 koku", "fast": "paasto",
         "midnight": "keskiyö", "iftar": "iftar",
         "candles": "kynttilät", "candle_lighting": "kynttilöiden sytytys"}


# The Edo hours: the time of day, then the bell's count, as the kanji
# have it; the full name adds the animal's hour, lower case as Finnish
# writes the animals of the Chinese cycle
EDO_HOURS = {
    "ake_mutsu": "aamunkoiton kuusi",
    "ake_mutsu_full": "aamunkoiton kuusi, jäniksen tunti",
    "asa_itsutsu": "aamun viisi",
    "asa_itsutsu_full": "aamun viisi, lohikäärmeen tunti",
    "asa_yotsu": "aamun neljä",
    "asa_yotsu_full": "aamun neljä, käärmeen tunti",
    "hiru_kokonotsu": "keskipäivän yhdeksän",
    "hiru_kokonotsu_full": "keskipäivän yhdeksän, hevosen tunti",
    "hiru_yatsu": "päivän kahdeksan",
    "hiru_yatsu_full": "päivän kahdeksan, vuohen tunti",
    "yuu_nanatsu": "illan seitsemän",
    "yuu_nanatsu_full": "illan seitsemän, apinan tunti",
    "kure_mutsu": "hämärän kuusi",
    "kure_mutsu_full": "hämärän kuusi, kukon tunti",
    "yoru_itsutsu": "yön viisi",
    "yoru_itsutsu_full": "yön viisi, koiran tunti",
    "yoru_yotsu": "yön neljä",
    "yoru_yotsu_full": "yön neljä, sian tunti",
    "yoru_kokonotsu": "keskiyön yhdeksän",
    "yoru_kokonotsu_full": "keskiyön yhdeksän, rotan tunti",
    "yoru_yatsu": "yön kahdeksan",
    "yoru_yatsu_full": "yön kahdeksan, härän tunti",
    "akatsuki_nanatsu": "sarastuksen seitsemän",
    "akatsuki_nanatsu_full": "sarastuksen seitsemän, tiikerin tunti",
}


MOON = {
    "illuminated": "{pct} % valaistunut",
    "age": "päivä {age} / {total}",
    "lunar_age": "kuun ikä {age} pv",
    "up_now": "Näkyvissä nyt",
    "above_horizon": "{alt}° horisontin yläpuolella",
    "below_horizon": "Horisontin alapuolella",
    "moonrise": "Kuunnousu",
    "moonset": "Kuunlasku",
    "in_days": "{days} pv kuluttua",
    "begins_at_sunset": "alkaa auringonlaskusta",
    "in_time": "{dur} kuluttua",
    "year_day": "Päivä {n} / {total}",
    "week_of_summer": "kesän {n}. viikko",
    "week_of_winter": "talven {n}. viikko",
    "light_of_moon": "kasvava kuu",
    "dark_of_moon": "vähenevä kuu",
    "good_for": "Hyvä aika: {things}",
    "hold_off": "Odota vielä: {things}",
    "light_good": "maanpäällisten kasvien kylvö, varttaminen, koulinta",
    "light_hold": "juurikasvit",
    "dark_good": "juurikasvit, leikkaus, kitkeminen",
    "dark_hold": "maanpäällisten kasvien kylvö",
    "solunar_major": "Solunar pääjakso",
    "solunar_minor": "sivujakso",
    "spring_equinox": "Kevätpäiväntasaus",
    "summer_solstice": "Kesäpäivänseisaus",
    "autumn_equinox": "Syyspäiväntasaus",
    "winter_solstice": "Talvipäivänseisaus",
    # "8. kuukauden 15. päivä", as fi.wikipedia dates the festivals; the
    # leap month is numbered as the month before it
    "lunar_date": "{month}. kuukauden {day}. päivä",
    "lunar_date_leap": "{month}. karkauskuukauden {day}. päivä",
    "lunar_month_start": "{month}. kk",
    # {month} may be "8/8", which takes no ordinal stop, so the number
    # follows the noun
    "thai_month": "kuukausi {month}",
    "thai_waxing": "{month} · kasvavan kuun {day}. päivä",
    "thai_waning": "{month} · vähenevän kuun {day}. päivä",
    # ZODIAC holds the animals in the genitive: "Hevosen vuosi"
    "animal_year": "{animal} vuosi",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra tänään",
    # AH is CLDR's Finnish abbreviation too (hidžran jälkeen)
    "hijri_date": "{day}. {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nawroz {year}",
    "hebrew_date": "{day}. {month} {year}",
    "rosh_chodesh": "Roš hodeš {month}",
}


MOON_CALENDARS = {
    "chinese": "Kiinalainen",
    "japanese": "Japanilainen",
    "korean": "Korealainen",
    "vietnamese": "Vietnamilainen",
    "thai": "Thaimaalainen",
    "hawaiian": "Havaijilainen",
    "samoan": "Samoalainen",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islamilainen",
    "hebrew": "Juutalainen",
    "icelandic": "Islantilainen",
    "almanac": "Old Farmer's Almanac",
    "none": "ei mitään",
}


# The aurinkojaksot (jieqi) as fi.wikipedia's Kiinalainen kalenteri
# names them, the one Finnish set; fengshuimestari.fi's calendar uses
# the same names.  Helteen loppu for 处暑 is linecast's correction of a
# misreading in that table: its Helteen varasto reads 處 as chù (a
# store), where the term means the heat's end (chǔ).
SOLAR_TERMS = {
    "spring_equinox": "Kevätpäiväntasaus",
    "clear_and_bright": "Kirkas-kuulas",
    "grain_rain": "Viljasateet",
    "start_of_summer": "Kesän alku",
    "grain_buds": "Pieni täyttyminen",
    "grain_in_ear": "Vihneiden kasvu",
    "summer_solstice": "Kesäpäivänseisaus",
    "minor_heat": "Pieni helle",
    "major_heat": "Kova helle",
    "start_of_autumn": "Syksyn alku",
    "end_of_heat": "Helteen loppu",
    "white_dew": "Valkoinen kaste",
    "autumn_equinox": "Syyspäiväntasaus",
    "cold_dew": "Kylmä kaste",
    "frosts_descent": "Kuura laskeutuu",
    "start_of_winter": "Talven alku",
    "minor_snow": "Vähän lunta",
    "major_snow": "Paljon lunta",
    "winter_solstice": "Talvipäivänseisaus",
    "minor_cold": "Pikkupakkanen",
    "major_cold": "Kova pakkanen",
    "start_of_spring": "Kevään alku",
    "rain_water": "Sadevesi",
    "awakening_of_insects": "Hyönteiset heräävät",
}


# The Chinese festivals as fi.wikipedia and the Helsinki University
# Almanac Office name them; Kotus writes them lower case in running
# text, and they open a label here.  Japan's and Korea's have no Finnish
# names and keep their own; Vietnam's keep theirs, and Tết Trung Thu is
# the same keskisyksyn juhla.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Kiinalainen uusivuosi",
    "lantern_festival": "Lyhtyjuhla",
    "dragon_boat": "Lohikäärmeveneiden juhla",
    "qixi": "Qixi",
    "mid_autumn": "Keskisyksyn juhla",
    "double_ninth": "Tuplayhdeksän juhla",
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
    "tet_trung_thu": "Keskisyksyn juhla",
    "kitchen_gods": "Ông Táo về trời",
}


# Vesak is fi.wikipedia's name for Visakha Bucha; the rest have no
# Finnish names and keep the Thai
THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Vesak",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loy Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Lähde: {site}",
}


# In the genitive, for animal_year: "Hevosen vuosi".  fi.wikipedia's
# Kiinalainen horoskooppi names them, jänis and vuohi among them.
ZODIAC = {
    "rat": "Rotan",
    "ox": "Härän",
    "tiger": "Tiikerin",
    "rabbit": "Jäniksen",
    "dragon": "Lohikäärmeen",
    "snake": "Käärmeen",
    "horse": "Hevosen",
    "goat": "Vuohen",
    "monkey": "Apinan",
    "rooster": "Kukon",
    "dog": "Koiran",
    "pig": "Sian",
}


# CLDR's Finnish names for the Hijri months, lower case (Kotus)
HIJRI_MONTHS = {
    "muharram": "muharram",
    "safar": "safar",
    "rabi_al_awwal": "rabi’ al-awwal",
    "rabi_al_thani": "rabi’ al-akhir",
    "jumada_al_ula": "džumada-l-ula",
    "jumada_al_thani": "džumada-l-akhira",
    "rajab": "radžab",
    "shaban": "ša’ban",
    "ramadan": "ramadan",
    "shawwal": "šawwal",
    "dhu_al_qadah": "dhu-l-qa’da",
    "dhu_al_hijjah": "dhu-l-hiddža",
}


# fi.wikipedia's names (Ašura, Mawlid, Id al-fitr, Arafat-vuori), and
# Voiman yö as the National Agency for Education's Salam material has it
HIJRI_OBSERVANCES = {
    "new_year": "Islamilainen uusivuosi",
    "ashura": "Ašura",
    "mawlid": "Mawlid",
    "ramadan": "Ramadan alkaa",
    "qadr": "Voiman yö",
    "eid_fitr": "Id al-fitr",
    "arafah": "Arafatin päivä",
    "eid_adha": "Id al-adha",
}


# Nawroz and Yalda as fi.wikipedia and Yle write them; the others have
# no Finnish names and keep the Persian
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nawroz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Aurinko", "moon": "Kuu",
    "mercury": "Merkurius", "venus": "Venus", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturnus", "uranus": "Uranus",
    "neptune": "Neptunus",
    "facing": "suunta {dir}",
    "field_of_view": "{deg}° leveä",
    "overhead": "zeniitissä",
    "planets_none": "ei planeettoja näkyvissä",
    "star": "tähti",
    # The number leads, as Finnish star charts write it: "4,3 mag"
    "magnitude": "{mag} mag",
    "search_prompt": "nimi tai luettelotunnus",
    "search_none": "ei mitään sillä nimellä",
    "rises_at": "{name} nousee {time} suunnassa {dir}",
    "never_rises": "{name} ei nouse täältä koskaan",
    "search_jump": "enter uudelleen siirtyäksesi siihen hetkeen",
    "tradition": "perinne",
}


SKY_CULTURES = {
    "anutan": "Anutalainen",
    "belarusian": "Valkovenäläinen",
    "blackfoot": "Mustajalat",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Kiinalainen",
    "chinese-modern": "Moderni kiinalainen",
    "hawaiian": "Havaijilainen",
    "indian": "Intian vedalainen",
    "japanese": "Japanilaiset kuuasemat",
    "mandar": "Mandar",
    "maori": "Maori",
    "mongolian": "Mongolialainen",
    "norse": "Muinaisskandinaavinen",
    "romanian": "Romanialainen",
    "ruelle": "Ruelle",
    "sami": "Saamelainen",
    "siberian": "Siperialainen",
    "tongan": "Tongalainen",
    "tukano": "Tukano",
    "snt": "Länsimainen (Sky & Telescope)",
    "rey": "Länsimainen (H.A.Rey)",
}


# The months as Kotus (nisankuu, ijjarkuu, adarkuu) and fi.wikipedia's
# holiday articles write them, without the -kuu, which a date and a
# title do not need
HEBREW_MONTHS = {
    "nisan": "nisan",
    "iyar": "ijjar",
    "sivan": "sivan",
    "tammuz": "tammuz",
    "av": "av",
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


# fi.wikipedia's Juutalaiset juhlapäivät
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roš hašana",
    "yom_kippur": "Jom kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Šemini atseret",
    "simchat_torah": "Simhat Tora",
    "shemini_atzeret_simchat_torah": "Šemini atseret / simhat Tora",
    "hanukkah": "Hanukka",
    "tu_bishvat": "Tu bišvat",
    "purim": "Purim",
    "pesach": "Pesah",
    "shavuot": "Šavuot",
    "tisha_bav": "Tiša be'av",
}


# The command line.  A slot stands where its value can stay in the
# nominative: as the subject, after a colon, in quotes, after a noun that
# names it ("hakemistoon {directory}"), or with the space-hyphen Finnish
# uses to compound a name of several words ("{name} -laskutapa").  The
# settings commands say what they set as "X:ksi asetettu {choice}", the
# choice the subject.
CLI = {
    "or_two": "{first} tai {last}",
    "or_more": "{rest} tai {last}",

    "usage_description": ("linecast {version} – sää, auringonvalo, Kuu, tähtitaivas, vuorovedet, "
                          "tutka ja kartat päätteessä"),
    "section_commands": "komennot",
    "section_settings": "asetukset (ilman arvoa näyttää asetuksen, arvon kanssa tallentaa sen)",
    "section_housekeeping": "ylläpito",
    "usage_epilog": ("Valitsin korvaa asetuksen yhden ajokerran ajaksi: --location \"Tampere\" "
                     "tai 41.88,-87.63, --lang fi, --imperial, --24h. Komennon valitsimet näet "
                     "ajamalla sen valitsimella --help."),
    "moon_tonight": "{icon} {name}, {percent} valaistunut",
    "blurb_weather": "Sää nyt, päivän lämpötilakäyrä, ennuste ja varoitukset",
    "blurb_sunshine": "Auringon kaari taivaalla aamusta iltaan tai koko vuoden ajalta",
    "blurb_moon": "Kuu sellaisena kuin se tänä yönä näkyy, sen nousu ja lasku sekä kuukauden kalenteri",
    "blurb_sky": "Tähdet, planeetat ja Linnunrata yläpuolellasi niin kuin ne näkisit",
    "blurb_tides": "Vuorovesikäyrä lähimmältä asemalta tai maailmanlaajuisesta mallista, jos asemaa ei ole",
    "blurb_radar": "Säätutka kartalla, kulunut tunti ja seuraava",
    "blurb_maps": "Katukartat, varjostettu maasto ja reitit",
    "blurb_link": "Lyhyet komennot weather, moon, … linecastin rinnalle",
    "blurb_doctor": "Missä tiedostot ovat, mitä pääte tukee, mitkä palvelut vastaavat",
    "blurb_completion": "Täydennysskripti: bash, zsh, fish tai nushell",
    "blurb_location": "Kiinteä sijainti IP-osoitteesta arvatun sijaan",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: tuulen nopeuden yksikkö muista yksiköistä riippumatta",
    "blurb_clock": "12- tai 24-tuntinen kello",
    "blurb_week": "{choices}: viikon ensimmäinen päivä kuun kuukausinäkymässä",
    "blurb_dewpoint": "{choices}: kastepiste himmeänä viivana tuntikuvaajan lämpötilakäyrän takana",
    "blurb_dates": "{choices}: päivämäärien kalenteri (persiaksi oletus on solar-hijri)",
    "blurb_digits": ("latin (0-9) tai native: numeroiden kirjoitustapa (persiaksi oletus on "
                     "native, ۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: perinteinen kalenteri, jota kuu seuraa",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong ja seitsemäntoista muuta tai "
                      "none: kenen tähdistöt taivaalle piirretään"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili tai none: "
                    "tunnit, joina sunshine lukee päivän"),

    # GNU's Finnish words for its own help: "käyttö", "näytä tämä ohje
    # ja poistu"
    "argparse_usage": "käyttö: ",
    "argparse_options": "valitsimet",
    "argparse_positionals": "sijaintiargumentit",
    "argparse_error": "{prog}: virhe: {message}",

    "help_flag": "näytä tämä ohje ja poistu",
    "version_flag": "näytä ohjelman versio ja poistu",
    "debug_flag": "tulosta vianmääritystiedot virhevirtaan (stderr)",

    "view_epilog": "Interaktiivisessa näkymässä ? näyttää näppäimet; Esc sulkee ohjeen.",
    "group_units_clock_language": "yksiköt, kello ja kieli",
    "group_units_language": "yksiköt ja kieli",
    "group_clock_language": "kello ja kieli",
    "group_language": "kieli",
    "group_icons_colors": "kuvakkeet ja värit",
    "group_output": "tuloste",
    "group_other": "muut",

    # Imperial units are the angloamerikkalaiset: fahrenheit, mph and
    # inches are the United States', not Britain's
    "location_help": "sijainti muodossa 'lat,lng' tai paikan nimi",
    "celsius_help": "lämpötilat celsiusasteina muista yksiköistä riippumatta",
    "fahrenheit_help": "lämpötilat fahrenheitasteina muista yksiköistä riippumatta",
    "kn_knots": "kn (solmut)",
    "wind_units_help": ("{choices}\nTuulen nopeudet tässä yksikössä muista yksiköistä riippumatta. "
                        "Oletus: angloamerikkalaisilla yksiköillä mph; metrisillä m/s niillä "
                        "kielillä, joiden ennusteet käyttävät sitä, muuten km/h; 'linecast wind' "
                        "tallentaa valinnan"),
    "clock_24_help": "24-tuntinen kello",
    "clock_12_help": "12-tuntinen kello",
    "lang_help": ("{codes}; tai alueellinen muunnelma: {variants}\nKieli, jota linecast puhuu. "
                  "Oletus: päätteen kieli; 'linecast language' tallentaa valinnan"),
    "icons_help": ("Nerd Font -kuvakkeet, tavalliset emojit tai pelkkä Unicode. Oletus: mitä "
                   "pääte pystyy näyttämään; 'linecast icons' tallentaa valinnan"),
    "classic_colors_help": "kiinteä väripaletti päätteen väreihin sovitetun sijaan",
    "print_help": "tulosta kerran interaktiivisen näkymän sijaan",
    "width_help": ("piirtoleveys merkkisoluina tai prosentteina päätteestä, esim. 80 tai 50% "
                   "(tarkoittaa myös --print)"),
    "height_help": ("piirtokorkeus merkkisoluina tai prosentteina päätteestä, esim. 24 tai 50% "
                    "(tarkoittaa myös --print)"),
    "oneline_help": "yksi rivi tilariville tai kehotteeseen",
    "prose_help": "tulosta sanallinen ennuste; valitsimen --oneline kanssa sen perään",
    "json_help": "koneluettava JSON-tuloste (tarkoittaa myös --print)",
    "search_help": "etsi sijainti ja poistu",

    "zoom_invalid": "odotettiin nollaa suurempaa astelukua, saatiin {value}",
    "dimension_invalid": "odotettiin positiivista solumäärää tai prosenttia (0 < % <= 100)",
    "wind_units_invalid": "odotettiin jotakin näistä: {choices}; saatiin {value}",
    "flags_together": "{first} ja {second} eivät toimi yhdessä",
    "size_flags_together": ("--width ja --height määräävät näkymän koon; niitä ei voi käyttää "
                            "näiden kanssa: {flags}"),
    "view_flag_refused_today": ("{flag} ei toimi valitsimen {mode} kanssa ({flag} on näkymä; "
                                "{mode} kuvaa tätä päivää)"),
    "view_flag_refused_now": ("{flag} ei toimi valitsimen {mode} kanssa ({flag} on näkymä; "
                              "{mode} kuvaa nykyhetkeä)"),

    "weather_metric_help": "metriset yksiköt: celsius, km/h (m/s niillä kielillä, jotka käyttävät sitä), mm",
    "weather_imperial_help": "angloamerikkalaiset yksiköt: fahrenheit, mph, tuumat",
    "weather_temp_range_help": ("lämpötilakuvaajan asteikko: tyypillinen vuosi täällä (climate), "
                                "pelkkä tämä ennuste (forecast) tai -40…50°C (world). Oletus: "
                                "auto, eli climate, kun ikkuna on siihen tarpeeksi korkea"),
    "weather_no_shading_help": "ei päivän ja yön varjostusta tuntikuvaajan taustalla",
    "weather_dewpoint_help": "kastepiste himmeänä viivana tuntikuvaajan lämpötilakäyrän takana",
    "weather_year_help": ("avaa vuosinäkymä: ylimmät ja alimmat lämpötilat sekä sademäärät "
                          "verrattuna kymmeneen edelliseen vuoteen (v vaihtaa ennuste / kuukausi / "
                          "vuosi)"),
    "weather_month_help": ("avaa tämän kuukauden tuntilämpötilat (nuolet selaavat kuukausia; m "
                           "vaihtaa lämpötila / poikkeama)"),
    "weather_month_departure_help": "avaa tämän kuukauden poikkeamat kymmenen vuoden tuntikeskiarvosta",

    "tides_metric_help": "korkeudet metreinä",
    "tides_imperial_help": "korkeudet jalkoina",
    "tides_location_help": ("etsi lähin asema annetulle sijainnille ('lat,lng' tai paikan nimi) "
                            "oman sijaintisi sijaan"),
    "tides_station_help": "aseman tunnus tai nimi (mikä tahansa palveluntarjoaja)",
    "tides_search_help": "hae asemaa ja poistu; ilman hakusanaa sama kuin --nearby",
    "tides_nearby_help": "luettele lähimmät vuorovesiasemat ja poistu",
    "tides_month_help": "avaa kuukausinäkymä: rivi kunkin päivän vuorovesille (v vaihtaa näkymää)",
    "tides_year_help": ("avaa vuosinäkymä: ennustetut päivittäiset vaihteluvälit ja mitatut "
                        "ääriarvot, missä saatavilla; vaatii lähteen, jolla on ympärivuotiset "
                        "ennusteet"),
    "tides_makeup_help": ("avaa näkymä siitä, mikä vuorovettä liikuttaa: sen tekijät kuukauden, "
                          "vuoden ja Kuun pitkän jakson aikana; vaatii lähteen, jolla on "
                          "ympärivuotiset ennusteet"),

    "sunshine_no_text_help": "piilota lisätekstit, sijainti ja kello jäävät (t vaihtaa)",
    "sunshine_year_help": ("avaa vuosinäkymä: vuoden jokainen päivä päivä- ja yötaivaan sarakkeena "
                           "(v vaihtaa näkymää)"),
    "sunshine_dst_help": ("näytä vuosinäkymässä kellonsiirrot portaina, jokainen päivä omassa "
                          "UTC-poikkeamassaan (oletus: tämän päivän poikkeama koko vuoden)"),
    "sunshine_hours_help": ("{choices}\nLukee päivän jonkin perinteen tunteina. Nimetyn laskutavan "
                            "tai koulukunnan rukousajat, kuten islamic-mwl, luettelee 'linecast "
                            "hours --help'. Oletus: kielesi oma, jos sellainen on; 'linecast "
                            "hours' tallentaa valinnan"),

    "moon_no_text_help": "piilota kiekkonäkymän teksti (t vaihtaa; kalenteri ennallaan)",
    "moon_month_help": "avaa kuukausinäkymä: kalenteri kuukauden kuunvaiheista (v vaihtaa näkymää)",
    "moon_calendar_help": ("{choices}\nLisää perinteisen kalenterin juhlineen tai Old Farmer's "
                           "Almanac -almanakan. Oletus: kielesi oma kalenteri, jos sellainen on; "
                           "'linecast calendar' tallentaa valinnan"),
    "moon_week_start_help": ("päivä, jolla kuukausinäkymän viikko alkaa. Oletus: maasi "
                             "kalenterien käytäntö; 'linecast week' tallentaa valinnan"),

    "sky_facing_help": ("katsesuunta: ilmansuunta (N, NE, E, …) tai suuntakulma asteina (oletus: "
                        "Kuu, jos se on taivaalla, muuten kirkas planeetta, muuten etelä)"),
    "sky_at_help": ("avaa taivaan kohde nimen tai luettelotunnuksen perusteella (Vega, Jupiter, "
                    "Orion, M31) niin rajattuna, että se mahtuu näkyviin"),
    "sky_fov_help": ("kuinka monta astetta taivasta ruudun poikki näkyy, 6–236 (oletus 110; "
                     "zoomaa näkymässä näppäimillä + ja -)"),
    "sky_culture_help": ("{choices}\nPiirtää toisen perinteen tähdistöt ja tähtien nimet IAU:n "
                         "tähdistöjen sijaan; c selaa niitä näkymässä. Oletus: kielesi oma "
                         "taivas, jos sellainen on; 'linecast culture' tallentaa valinnan"),

    "radar_metric_help": ("metriset yksiköt: celsius, km/h (m/s niillä kielillä, jotka käyttävät "
                          "sitä), kilometrit"),
    "radar_imperial_help": "angloamerikkalaiset yksiköt: fahrenheit, mph, mailit",
    "radar_zoom_help": "näytettävien leveysasteiden määrä ylhäältä alas (oletus 6)",
    "radar_theme_help": ("{choices}\nVäriasteikko, jolla sade ja lumi piirretään; t valitsee sen "
                         "näkymässä. Oletus: terminal, päätteen omasta paletista tehty asteikko"),
    "radar_layer_help": ("{choices}\nMitä kartta näyttää: tutkan havaitseman sateen ja lumen tai "
                         "tunnittaisen satelliittikuvan pilvistä; S vaihtaa niiden välillä. "
                         "Oletus: radar"),
    "radar_layers_help": ("{choices}\nLisäksi lämpötila sävynä ja tuuli nuolina; 1 ja 2 kytkevät "
                          "ne päälle ja pois. Oletus: ei kumpaakaan"),
    "radar_source_help": ("librewxr, rainviewer tai iem (NEXRAD, vain Yhdysvallat): yksi kuvien "
                          "lähde paikan mukaan valitun sijaan, jotta lähteitä voi verrata"),

    "maps_metric_help": "metriset yksiköt: kilometrit ja metrit",
    "maps_imperial_help": "angloamerikkalaiset yksiköt: mailit ja jalat",
    "maps_no_text_help": "piilota ylä- ja alatunniste (t vaihtaa; f ohjaa nimiöitä)",
    "maps_zoom_help": ("näytettävien leveysasteiden määrä ylhäältä alas (oletus katukartassa "
                       "0.05, maastossa 4)"),
    "maps_view_help": ("katukartta, maaston korkokuva tai now: hitaasti pyörivä maapallo "
                       "päivänvalon ja pilvien kera, tekstit ja nimiöt piilotettuina (t, f, välilyönti "
                       "vaihtavat). Oletus: street"),
    "maps_to_help": "reitti lähtöpaikasta paikkaan tai pisteeseen 'lat,lng'",
    "maps_from_help": "reitti paikasta tai pisteestä 'lat,lng' (oletus: oma sijaintisi)",
    "maps_profile_help": "{choices}: kulkutapa (oletus car)",

    "completion_description": ("Tulosta komentotulkin täydennysskripti, joka kattaa kaikki "
                               "komennot, valitsimet ja lyhyet nimet"),
    "completion_epilog": ("Bash ja zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: tallenna skripti hakemistoon "
                          "~/.config/nushell/completions ja ota se käyttöön `use`-komennolla "
                          "tiedostossa config.nu; se kattaa ne lyhyet nimet, jotka `linecast "
                          "link` on siihen mennessä tehnyt."),
    "completion_shell_help": "bash, zsh, fish tai nu (nushell)",
    "completion_unknown_shell": "linecast completion: tuntematon komentotulkki '{shell}'",
    "completion_shells": "Odotettiin jotakin näistä: {shells}",

    "link_description": "Tee (tai poista) lyhyet komennot linkkeinä linecastiin",
    "link_dir_help": "minne linkit tehdään (oletus: linecastin rinnalle)",
    "link_remove_help": "poista tämän komennon tekemät linkit",
    "link_in": "hakemistossa {directory}:",
    "link_linked": "{name}: linkitetty linecastiin",
    "link_copied": "{name}: kopioitu linecastista",
    "link_kept": "jo linkitetty: {names}",
    "link_refused": ("{name}: tässä on jo jokin muu asennettuna, jätetty ennalleen (käytä sen "
                     "sijaan alias {name}='linecast {name}')"),
    "link_not_on_path": "Hakemisto {directory} ei ole PATH-muuttujassasi.",
    "link_removed": "poistettu: {names}",
    "link_none_removed": "ei poistettavaa",
    "link_not_ours": "{name}: ei linkki linecastiin, jätetty ennalleen",
    "link_no_binary": ("linecast link tarvitsee asennetun linecast-ohjelman; aja se komennolla "
                       "`linecast link`, ei python -m:n kautta."),
    "link_not_a_directory": "{directory} ei ole hakemisto.",
    "link_cannot_write": ("Hakemistoon {directory} ei voi kirjoittaa: {reason}. --dir tekee "
                          "linkit omaan hakemistoosi, joka on PATH-muuttujassa, kuten "
                          "~/.local/bin."),

    "unknown_command": "linecast: tuntematon komento '{command}'",
    "did_you_mean": "Tarkoititko '{command}'?",
    "run_help": "Käyttöohje: 'linecast --help'.",
    "place_not_found": "Haulla ”{query}” ei löytynyt paikkoja.",
    "place_off_planet": ("”{query}” ei ole maapallolla: leveysaste on välillä -90…90 ja "
                         "pituusaste välillä -180…180."),
    "search_failed": "Haku epäonnistui: {error}",
    "location_unknown": "Sijaintia ei voitu määrittää.",
    "weather_unavailable": "Säätietoja ei voitu hakea.",
    "search_usage_flag": "Käyttö: {prog} --location LAT,LNG",
    "search_usage_or": "   tai: linecast location set LAT,LNG",
    "search_usage": "Käyttö: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: virheellinen kulkutapa '{profile}' – vaihtoehdot: {choices}",
    "maps_geocoder_unreachable": "maps: paikkahakuun ei saatu yhteyttä ({flag})",
    "radar_unknown_theme": "Tuntematon tutkan teema ”{theme}”. Teemat: {themes}.",
    "radar_unknown_layers": "Tuntematon tutkataso kohdassa ”{layers}”. Tasot: temp, wind.",
    "radar_unknown_layer": "Tuntematon tutkataso. Tasot: radar, satellite.",
    "radar_unknown_source": "Tuntematon tutkalähde. Lähteet: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "ei suunta: {text}",
    "sky_not_found": "taivaalla ei ole mitään nimeltä {name}",
    # "tarkoittaa" wants a partitive object (Jupiteria), so the name is
    # quoted, as did_you_mean quotes its command
    "sky_not_found_near": "taivaalla ei ole mitään nimeltä {name}; tarkoititko '{near}'?",
    "tides_no_station_matching": ("Haulla ”{query}” ei löytynyt asemia. Lähimmät asemat "
                                  "luettelee `linecast tides --nearby`."),
    "tides_location_unknown": "Sijaintia ei voitu määrittää vuorovesiaseman hakua varten.",
    "tides_no_station": ("Vuorovesiasemaa ei ole 100 meripeninkulman säteellä, eikä "
                         "maailmanlaajuinen vuorovesimalli kata tätä paikkaa (sisämaassa?)."),
    "tides_no_station_try": ("Kokeile komentoa `linecast tides --nearby`, joka luettelee "
                             "lähimmät asemat, tai `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Lisää asemia: aseta LINECAST_TIDECHECK_KEY (ilmainen, "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} ei ole käytettävissä asemalla {station}: tällä lähteellä "
                               "ei ole ympärivuotisia ennusteita; kokeile --month"),
    "tides_nearest": "Lähimmät vuorovesiasemat:",
    "tides_more_stations": "... ja {n} muuta",
    "tides_more_stations_one": "... ja {n} muu",
    "tides_station_hint": "Avaa asema komennolla `linecast tides --station <id or name>`.",
    # "3/50 pyynnöstä": out of a number, whatever the count
    "tidecheck_used": "TideCheck: tänään käytetty {used}/{limit} ilmaisen tason pyynnöstä (UTC)",
    "tidecheck_spent": ("TideCheck: kaikki {limit} ilmaisen tason pyyntöä käytetty tänään (UTC); "
                        "vain välimuistin tulokset, kunnes kiintiö nollautuu"),
    "tidecheck_sent": "TideCheck: tänään lähetetty {used} pyyntöä (UTC)",
    "tidecheck_sent_one": "TideCheck: tänään lähetetty {used} pyyntö (UTC)",

    "doctor_description": ("Näytä, missä linecast pitää tiedostojaan, mitä se näkee päätteestä ja "
                           "mitkä palvelut vastaavat"),
    "doctor_offline_help": "ohita palveluiden tarkistus",
    "doctor_json_help": "sama raportti yhtenä JSON-objektina vikailmoituksia varten",

    "setting_fixed": "tallennettu",
    "setting_overridden": "Tallennetun asetuksen ({saved}) ohittaa {source}.",
    "setting_run_to_fix": "Tallenna valinta komennolla {commands}.",
    "setting_run_to_fix_one": "Tallenna jokin niistä komennolla {commands}.",
    "setting_run_auto_default": "Palaa oletukseen komennolla '{command}'.",
    "setting_run_auto_again": "Seuraa taas kieltä komennolla '{command}'.",
    "setting_run_auto_instead": "Seuraa sen sijaan kieltä komennolla '{command}'.",
    "setting_help_show": "näytä nykyinen {name}-asetus (oletus)",
    "setting_help_auto_language": "tyhjennä tallennettu asetus ja seuraa kieltä",
    "config_unsaved": "Asetuksia ei voitu tallentaa tiedostoon {path}: {reason}",
    "config_unreadable": "sitä ei voitu lukea ({error}); korjaa tai poista se ja yritä uudelleen",
    "config_not_object": "se ei sisällä JSON-objektia; korjaa tai poista se ja yritä uudelleen",

    "location_description": "Näytä tai aseta kiinteä sijainti, joka ohittaa IP-paikannuksen",
    "location_help_set": "tallenna kiinteä sijainti",
    "location_help_place": "paikan nimi tai 'lat,lng'",
    "location_help_auto": "tyhjennä kiinteä sijainti ja käytä IP-paikannusta",
    "location_help_search": "luettele hakua vastaavat paikat",
    "location_help_query": "osa paikan nimestä",
    "location_auto_tag": "auto (IP-paikannus)",
    "location_run_auto": "Palaa IP-paikannukseen komennolla 'linecast location auto'.",
    "location_set": "Sijainniksi asetettu {label} ({latlng})",
    "location_auto": "Sijainniksi asetettu auto (IP-paikannus)",

    "language_description": "Näytä tai aseta kieli, jota linecast puhuu",
    "language_help_action": ("näytä nykyinen kieli (oletus), tallenna kielikoodi tai auto, joka "
                             "seuraa päätteen kieltä"),
    "language_epilog": ("Kielet: {codes}; alueelliset muunnelmat {variants}. Myös "
                        "kieliasetuksen (locale) nimi käy (zh-TW on zh-Hant, pt_BR on pt), ja "
                        "muu kaksikirjaiminen koodi säilytetään niitä palveluita varten, jotka "
                        "julkaisevat sillä kielellä (esimerkiksi Intian varoitukset), muun "
                        "pysyessä englanninkielisenä."),
    "language_invalid": "'{value}' ei ole kielikoodi; vaihtoehdot: {codes}",
    "language_unspoken": "linecast ei puhu tätä kieltä, joten englanti, paitsi missä palvelu tarjoaa sitä",
    "language_default": "oletus",
    "language_pick": "Valitse jokin näistä komennolla 'linecast language <code>':",
    "language_variants": "tai alueellinen muunnelma:",
    "language_run_auto": "Seuraa päätteen kieltä komennolla 'linecast language auto'.",
    "language_set": "Kieleksi asetettu {code} ({name})",
    "language_auto_locale": "Kieleksi asetettu auto ({code} {name}, lähde {source})",
    "language_auto_english": "Kieleksi asetettu auto (englanti)",

    "units_description": "Näytä tai aseta ensisijaiset mittayksiköt",
    "units_help_metric": "celsius, km/h (joillakin kielillä m/s), mm ja metrit kaikkialla",
    "units_help_imperial": "fahrenheit, mph, tuumat ja jalat kaikkialla",
    "units_help_auto": "tyhjennä tallennetut yksiköt ja käytä maasi yksiköitä",
    "units_auto_unknown": "auto: maa tuntematon, joten metric",
    "units_set_metric": "Yksiköiksi asetettu metric (celsius, km/h tai m/s, mm, metrit)",
    "units_set_imperial": "Yksiköiksi asetettu imperial (fahrenheit, mph, tuumat, jalat)",
    "units_auto": "Yksiköiksi asetettu auto (metriset; Yhdysvalloissa angloamerikkalaiset)",

    "wind_description": "Näytä tai aseta tuulen nopeuden yksikkö sää- ja tutkanäkymissä",
    "wind_help_kmh": "kilometriä tunnissa muista yksiköistä riippumatta",
    "wind_help_ms": "metriä sekunnissa muista yksiköistä riippumatta",
    "wind_help_mph": "mailia tunnissa muista yksiköistä riippumatta",
    "wind_help_kn": "solmut muista yksiköistä riippumatta",
    "wind_help_auto": "tyhjennä tallennettu tuuliyksikkö ja seuraa yksiköitä ja kieltä",
    "wind_auto_tag": "auto: yksiköt {units}, kieli {code}",
    "wind_set": "Tuulen nopeuden yksiköksi asetettu {unit}",
    "wind_auto": "Tuulen nopeuden yksiköksi asetettu auto (seuraa yksiköitä ja kieltä)",

    "clock_description": "Näytä tai aseta ensisijainen kellonaikojen muoto (12- tai 24-tuntinen)",
    "clock_help_12": "12-tuntinen kello kaikkialla",
    "clock_help_24": "24-tuntinen kello kaikkialla",
    "clock_help_auto": "tyhjennä tallennettu kellomuoto ja käytä maasi muotoa",
    "clock_value": "{n}-tuntinen",
    "clock_auto_unknown": "auto: maa tuntematon, joten 24-tuntinen",
    "clock_set": "Kellomuodoksi asetettu {n}-tuntinen",
    "clock_auto": "Kellomuodoksi asetettu auto (seuraa maata)",

    "week_description": "Näytä tai aseta päivä, jolla viikko alkaa kuun kuukausinäkymässä",
    "week_help_monday": "viikko alkaa maanantaina kaikkialla",
    "week_help_sunday": "viikko alkaa sunnuntaina kaikkialla",
    "week_help_saturday": "viikko alkaa lauantaina kaikkialla",
    "week_help_auto": "tyhjennä tallennettu viikko ja käytä maasi käytäntöä",
    "week_auto_unknown": "auto: maa tuntematon, joten monday",
    "week_set": "Viikon alkupäiväksi asetettu {week}",
    "week_auto": "Viikon alkupäiväksi asetettu auto (seuraa maata)",

    "dewpoint_description": "Näytä tai aseta, onko tuntikuvaajassa kastepisteviiva",
    "dewpoint_help_off": "ei kastepisteviivaa tuntikuvaajassa",
    "dewpoint_help_on": "kastepiste himmeänä viivana tuntikuvaajan lämpötilakäyrän takana",
    "dewpoint_help_auto": "tyhjennä tallennettu asetus (oletus off)",
    "dewpoint_set": "Kastepisteviivaksi asetettu {value}",
    "dewpoint_auto": "Kastepisteviivaksi asetettu auto (oletus off)",

    "dates_description": "Näytä tai aseta kalenteri, jolla päivämäärät kirjoitetaan",
    "dates_help_gregorian": "gregoriaaniset päivämäärät kaikilla kielillä",
    "dates_help_solar_hijri": "Iranin virallisen kalenterin päivämäärät kaikilla kielillä",
    "dates_auto_tag": "auto: --lang fa: solar-hijri, muuten gregorian",
    "dates_set": "Päivämäärien kalenteriksi asetettu {choice} kaikilla kielillä",
    "dates_auto": "Päivämäärien kalenteriksi asetettu auto (--lang fa: solar-hijri, muuten gregorian)",

    "digits_description": "Näytä tai aseta numeromerkit, joilla luvut kirjoitetaan",
    "digits_help_latin": "0-9 kaikilla kielillä",
    "digits_help_native": ("kielen omat numeromerkit (persiaksi ۰-۹); kielet, joilla ei ole omia, "
                           "pysyvät ennallaan"),
    "digits_auto_tag": "auto: kielen omat numeromerkit, jos niitä on, muuten 0-9",
    "digits_set_latin": "Numeromerkeiksi asetettu 0-9 kaikilla kielillä",
    "digits_set_native": "Numeromerkeiksi asetettu kunkin kielen omat, jos niitä on",
    "digits_auto": "Numeromerkeiksi asetettu auto (kielen omat, jos niitä on, muuten 0-9)",

    "icons_description": "Näytä tai aseta ensisijainen kuvakesarja",
    "icons_help_nerd": "Nerd Font -kuvakkeet kaikkialla (fontin on oltava Nerd Font)",
    "icons_help_emoji": "tavalliset emojit kaikkialla",
    "icons_help_plain": "pelkkä Unicode kaikkialla",
    "icons_help_auto": "tyhjennä tallennetut kuvakkeet ja tunnista ne päätteestä",
    "icons_detected": "Tunnistettu päätteestä; putkitettu tuloste on aina plain.",
    "icons_set_nerd": "Kuvakkeiksi asetettu nerd (Nerd Font -kuvakkeet)",
    "icons_set_emoji": "Kuvakkeiksi asetettu emoji (tavalliset emojit)",
    "icons_set_plain": "Kuvakkeiksi asetettu plain (pelkkä Unicode)",
    "icons_auto": "Kuvakkeiksi asetettu auto (tunnistetaan päätteestä)",

    # The calendars' own names open their lines and stay as they are;
    # a place in them takes its case as any Finnish name does
    # ("Hawaiʻin", "Pago Pagon"), and the American territories go by the
    # names fi.wikipedia gives them
    "calendar_description": "Näytä tai aseta perinteinen kalenteri, jota kuu seuraa",
    "calendar_help_chinese": "农历 – kuukaudet uusistakuista UTC+8-ajassa",
    "calendar_help_japanese": "旧暦 – samat säännöt UTC+9-ajassa",
    "calendar_help_korean": "음력 – samat säännöt UTC+9-ajassa",
    "calendar_help_vietnamese": "âm lịch – samat säännöt UTC+7-ajassa",
    "calendar_help_thai": "จันทรคติไทย – Suriyayart-laskenta, วันพระ-päivät ja juhlat",
    "calendar_help_hawaiian": ("Kaulana Mahina – yöt laskettuna ensimmäisestä näkyvästä "
                               "sirpistä Hawaiʻin yllä"),
    "calendar_help_samoan": ("Amerikan Samoa – yöt laskettuna ensimmäisestä näkyvästä sirpistä "
                             "Pago Pagon yllä"),
    "calendar_help_chamorro": "Guam – yöt laskettuna ensimmäisestä näkyvästä sirpistä Hagåtñan yllä",
    "calendar_help_refaluwasch": "Pohjois-Mariaanit – samat yöt, CHamoru- ja Refaluwasch-nimet rinnakkain",
    "calendar_help_islamic": ("Umm al-Qura – islamilaisen kalenterin päivämäärä Saudi-Arabian "
                              "virallisen säännön mukaan, mukana ramadan, id-juhlat ja muut "
                              "juhlapäivät"),
    "calendar_help_hebrew": ("juutalainen kalenteri – päivämäärä kiinteän kalenterin mukaan, "
                             "mukana roš hašana, pesah ja muut juhlat"),
    "calendar_help_icelandic": ("Misseristal – vanhan islantilaisen kalenterin kesä- ja "
                                "talviviikot, kuukaudet Harpa–Einmánuður sekä nimetyt päivät ja "
                                "kuut"),
    "calendar_help_almanac": "Old Farmer's Almanac – puutarhanhoito kuun mukaan ja solunaarijaksot",
    "calendar_help_none": "ei kalenteririvejä kielestä riippumatta",
    "calendar_help_auto": "tyhjennä tallennettu kalenteri ja seuraa kieltä",
    "calendar_natural": ("--lang zh: chinese, ja: japanese, ko: korean, vi: vietnamese, th: thai, "
                         "fa, ar tai ur: islamic, he: hebrew, is: icelandic; muuten none"),
    "calendar_set_none": "Kalenteri poistettu käytöstä; kuun paneelissa on vain vaiherivit",
    "calendar_set_lunisolar": ("Kalenteriksi asetettu {choice}: kuu näyttää kuukalenterin "
                               "päivämäärän, aurinkojakson ja seuraavan juhlan kaikilla kielillä"),
    "calendar_set_hawaiian": ("Kalenteriksi asetettu {choice}: kuu nimeää jokaisen yön (pō "
                              "mahina, sen anahulu ja sen neuvo) kaikilla kielillä"),
    "calendar_set_samoan": ("Kalenteriksi asetettu {choice}: kuu nimeää jokaisen yön Amerikan "
                            "Samoan kuukalenterin mukaan (Masina Fou … Masina Maunā) kaikilla "
                            "kielillä"),
    "calendar_set_chamorro": ("Kalenteriksi asetettu {choice}: kuu nimeää jokaisen yön Guamin "
                              "kuukalenterin mukaan (Sinahen Håcha … Sinahi) kaikilla kielillä"),
    "calendar_set_refaluwasch": ("Kalenteriksi asetettu {choice}: kuu nimeää jokaisen yön "
                                 "Pohjois-Mariaanien kuukalenterin mukaan, CHamoru-nimi ja "
                                 "Refaluwasch-nimi rinnakkain, kaikilla kielillä"),
    "calendar_set_islamic": ("Kalenteriksi asetettu {choice}: kuu näyttää islamilaisen "
                             "kalenterin päivämäärän Umm al-Qura -kalenterin mukaan, tulevan "
                             "kuukauden ja seuraavan juhlapäivän kaikilla kielillä"),
    "calendar_set_hebrew": ("Kalenteriksi asetettu {choice}: kuu näyttää juutalaisen kalenterin "
                            "päivämäärän, tulevan kuukauden ja seuraavan juhlan kaikilla "
                            "kielillä"),
    "calendar_set_icelandic": ("Kalenteriksi asetettu {choice}: kuu näyttää vanhan "
                               "islantilaisen kalenterin kesä- tai talviviikon, kuukauden sekä "
                               "nimetyt päivät ja kuut kaikilla kielillä"),
    "calendar_set_thai": ("Kalenteriksi asetettu {choice}: kuu näyttää kuukalenterin "
                          "päivämäärän, seuraavan วันพระ-päivän ja seuraavan juhlan kaikilla "
                          "kielillä"),
    "calendar_set_almanac": ("Kalenteriksi asetettu {choice}: kuu näyttää Old Farmer's Almanac "
                             "-almanakan puutarhasäännön ja päivän solunaarijaksot kaikilla "
                             "kielillä"),
    "calendar_auto": ("Kalenteriksi asetettu auto (--lang zh: chinese, ja: japanese, ko: korean, "
                      "vi: vietnamese, th: thai, fa, ar tai ur: islamic, he: hebrew, is: icelandic; "
                      "muuten none)"),

    # The zmanim's and the prayers' names stay as the English has them;
    # a span between two of them is a dash, so neither takes a case
    "hours_description": "Näytä tai aseta tuntijärjestelmä, jolla sunshine lukee päivän",
    "hours_help_halachic": ("zmanim Gr\"an mukaan: auringonnoususta auringonlaskuun kahteentoista "
                            "osaan, päivän merkkihetkineen"),
    "hours_help_halachic_mga": ("zmanim Magen Avrahamin mukaan: alot–tzeit, 72 minuuttia "
                                "kummallakin puolella"),
    "hours_help_roman": "päivällä kaksitoista horae-tuntia, yöllä neljä vigiliae-vartiota",
    "hours_help_japanese": "不定時法 – kuusi koku-tuntia päivällä ja kuusi yöllä, Edo-kauden kellojen mukaan",
    "hours_help_islamic": ("rukousajat Fajr–Isha maan laskutavan mukaan sekä paasto ramadanin "
                           "aikana"),
    "hours_help_islamic_hanafi": "sama, Asr hanafilaisen koulukunnan mukaan",
    "hours_help_islamic_shafii": "sama, Asr šafiilaisen koulukunnan mukaan",
    "hours_help_method": "{name} -laskutapa",
    "hours_help_swahili": ("swahilin aika: saa 1 asubuhi kello seitsemän, saa 1 usiku kello "
                           "seitsemän illalla"),
    "hours_help_none": "ei tunteja kielestä riippumatta",
    "hours_help_auto": "tyhjennä tallennetut tunnit ja seuraa kieltä",
    "hours_natural": "--lang sw: swahili, muuten none",
    "hours_run_to_choose": "Lue päivä jonkin perinteen tunteina komennolla {commands}.",
    "hours_run_auto": "Tyhjennä asetus komennolla '{command}'.",
    "hours_set_none": "Tunnit poistettu käytöstä; sunshine käyttää tavallista kelloa",
    "hours_set_halachic": ("Tuntijärjestelmäksi asetettu {choice}: sunshine lukee päivän "
                           "zmanim-aikoina Gr\"an mukaan: kaksitoista tuntia auringonnoususta "
                           "auringonlaskuun ja päivän merkkihetket alot–tzeit"),
    "hours_set_halachic_mga": ("Tuntijärjestelmäksi asetettu {choice}: sunshine lukee päivän "
                               "zmanim-aikoina Magen Avrahamin mukaan: kaksitoista tuntia "
                               "alot–tzeit, 72 minuuttia Auringon kummallakin puolella"),
    "hours_set_roman": ("Tuntijärjestelmäksi asetettu {choice}: sunshine lukee päivän päivän "
                        "kahtenatoista horae-tuntina ja yön neljänä vigiliae-vartiona"),
    "hours_set_japanese": ("Tuntijärjestelmäksi asetettu {choice}: sunshine lukee päivän päivän "
                           "ja yön kuutena koku-tuntina, 明六つ–暮六つ, niin kuin Edo-kauden "
                           "kellot ne löivät"),
    "hours_set_islamic": ("Tuntijärjestelmäksi asetettu {choice}: sunshine lukee päivän "
                          "rukousaikoina Fajr–Isha maan laskutavan mukaan sekä ramadanin paaston"),
    "hours_set_swahili": ("Tuntijärjestelmäksi asetettu {choice}: sunshine lukee päivän swahilin "
                          "ajassa: kaksitoista tuntia kello kuudesta aamulla ja kaksitoista kello "
                          "kuudesta illalla, saa 1 asubuhi kello seitsemän"),
    "hours_set_islamic_hanafi": ("Tuntijärjestelmäksi asetettu {choice}: sunshine lukee päivän "
                                 "rukousaikoina, Asr hanafilaisen koulukunnan myöhäisemmän ajan "
                                 "mukaan"),
    "hours_set_islamic_shafii": ("Tuntijärjestelmäksi asetettu {choice}: sunshine lukee päivän "
                                 "rukousaikoina, Asr šafiilaisen koulukunnan mukaan maasta "
                                 "riippumatta"),
    "hours_set_method": ("Tuntijärjestelmäksi asetettu {choice}: sunshine lukee päivän "
                         "rukousaikoina {name} -laskutavan mukaan maasta riippumatta"),
    "hours_auto": "Tuntijärjestelmäksi asetettu auto (--lang sw: swahili, muuten none)",

    "culture_description": ("Näytä tai aseta tähtitaivaan perinne, jonka sky-komento piirtää: "
                            "kenen tähdistöjä ja tähtien nimiä se käyttää"),
    "culture_help_none": "IAU:n taivas kielestä riippumatta",
    "culture_help_auto": "tyhjennä tallennettu perinne ja seuraa kieltä",
    "culture_natural": "--lang zh: chinese; muuten IAU:n taivas",
    "culture_run_to_fix": ("Tallenna jokin komennolla 'linecast culture NAME'; 'linecast culture "
                           "--help' luettelee ne."),
    "culture_set_none": "Perinne poistettu käytöstä; taivas käyttää IAU:n tähdistöjä ja nimiä",
    # {title} is an adjective ("Muinaisskandinaavinen"), set apart in
    # brackets so it agrees with nothing
    "culture_set": ("Tähtitaivaan perinteeksi asetettu {choice} ({title}): taivas piirtää sen "
                    "tähdistöt ja tähtien nimet kaikilla kielillä"),
    "culture_auto": "Tähtitaivaan perinteeksi asetettu auto (--lang zh: chinese; muuten IAU:n taivas)",
}


DOCTOR = {
    "paths": "polut",
    "terminal": "pääte",
    "preferences": "asetukset",
    "environment": "ympäristö",
    "providers": "palvelut",
    "version": "versio",
    "platform": "alusta",
    "install": "asennus",
    # The file, so it does not read as the asetukset section below
    "settings": "asetustiedosto",
    "cache": "välimuisti",
    "map_tiles": "karttaruudut",
    "color": "värit",
    "size": "koko",
    "icons": "kuvakkeet",
    "glyph_check": "merkkitesti",
    "glyph_width": "merkkileveys",
    "theme": "teema",
    "right_to_left": "oikealta vasemmalle",
    "script_check": "kirjoitustesti",
    "units": "yksiköt",
    "wind": "tuuli",
    "clock": "kello",
    "dewpoint": "kastepiste",
    "week": "viikko",
    "dates": "päivämäärät",
    "digits": "numerot",
    "location": "sijainti",
    "language": "kieli",
    "calendar": "kalenteri",
    "culture": "taivas",
    "hours": "tunnit",
    "install_temporary": "väliaikainen (get.sh); `pip install linecast` säilyttää sen",
    "settings_exists": "olemassa; {keys}",
    "settings_ignored": "{name} (ohitettu)",
    "settings_no_keys": "ei avaimia",
    "not_created": "ei vielä luotu",
    "cache_exists": "olemassa; {count} tiedostoa, {size}",
    "cache_exists_one": "olemassa; {count} tiedosto, {size}",
    "more_than": "yli {count}",
    "cache_writable": "kirjoitettavissa",
    "cache_not_writable": "EI kirjoitettavissa ({reason})",
    "map_tiles_size": "{size} siitä (enintään {cap}, siivotaan, kun maps käynnistyy)",
    "cache_legacy": "vanha sijainti; ~/Library/Caches/linecast otetaan käyttöön, kun tämä poistetaan",
    "size_unknown": "tuntematon (ei pääte)",
    "unset": "ei asetettu",
    "set": "asetettu",
    "not_tty": "stdout ei ole tty",
    "theme_classic": "kiinteä paletti (--classic-colors)",
    "theme_probed": "päätteen paletti (kysytty päätteeltä)",
    "theme_not_tty": "kiinteä paletti (ei kysytty: stdout ei ole tty)",
    "theme_no_answer": "kiinteä paletti (pääte ei vastannut kyselyyn)",
    "theme_tmux": "istunto: {name}; päätteen paletin välitys vaatii tmux 3.6:n tai uudemman",
    "icons_nerd": "nerd font (tämän päätteen mukana tulevat kuvakkeet)",
    "icons_emoji": ("emoji (interaktiivinen pääte; aja 'linecast icons nerd', jos fonttisi on "
                    "Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout ei ole tty)",
    "icons_plain_console": ("plain (tämän konsolin ei tiedetä piirtävän emojeja; 'linecast icons' "
                            "valitsee sarjan)"),
    "glyphs_measured": "tämän päätteen omat vastaukset",
    "glyphs_assumed": "oletettu; pääte ei vastannut kyselyyn",
    "bidi_off": "ei järjestetä (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("pääte (LINECAST_BIDI=terminal) järjestää kunkin osan ja yhdistää "
                          "kirjaimet, linecast sijoittelee ne"),
    "bidi_terminal_known": ("{terminal} järjestää kunkin osan ja yhdistää kirjaimet, linecast "
                            "sijoittelee ne"),
    "bidi_misplaces": ("{terminal} piirtää oikealta vasemmalle kirjoitettua tekstiä seuraavan "
                       "sisällön liian oikealle, eikä linecast voi korjata sitä: käytä persialle, "
                       "arabialle tai heprealle toista päätettä"),
    "bidi_reads_backwards": ("jos persia, arabia tai heprea näkyy takaperin, päätteen oma "
                             "kaksisuuntainen piirto on pois päältä: aseta LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast järjestää ja yhdistää kirjaimet ja pyytää päätettä piirtämään ne "
                      "sellaisinaan"),
    "bidi_tmux": ("tmuxin sisällä pyyntö välittyy ulommalle päätteelle vain asetuksella 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "vuorovedet {units} ({source})",
    "location_auto": "auto (IP-paikannus)",
    "nothing_set": "ei mitään asetettu",
    "providers_skipped": "ohitettu (--offline)",
}
