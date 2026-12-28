"""Swedish.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Svenska"


SETTINGS = {
    "decimal": ",",
    "metric_wind": "m/s",
}


DAY_NAMES = ["mån", "tis", "ons", "tor", "fre", "lör", "sön"]


FULL_DAY_NAMES = ["måndag", "tisdag", "onsdag", "torsdag", "fredag", "lördag", "söndag"]


MONTHS = ["jan", "feb", "mar", "apr", "maj", "jun",
          "jul", "aug", "sep", "okt", "nov", "dec"]
FULL_MONTHS = ["januari", "februari", "mars", "april", "maj", "juni",
               "juli", "augusti", "september", "oktober", "november", "december"]


# sv.wikipedia, "Iranska kalendern", in lower case as its running text
# has them ("första farvardin", "månaden esfand")
SOLAR_HIJRI_MONTHS = {
    "farvardin": "farvardin",
    "ordibehesht": "ordibehesht",
    "khordad": "khordad",
    "tir": "tir",
    "mordad": "mordad",
    "shahrivar": "shahrivar",
    "mehr": "mehr",
    "aban": "aban",
    "azar": "azar",
    "dey": "dey",
    "bahman": "bahman",
    "esfand": "esfand",
}


MOON_PHASES = ["Nymåne", "Tilltagande skära", "Första kvarteret", "Tilltagande måne",
               "Fullmåne", "Avtagande måne", "Sista kvarteret", "Avtagande skära"]


HELP = {
    "settings": "inställningar",
    "save_settings": "Spara ändringar",
    "unsaved": "inte sparat",
    "saved": "sparat",
    "settings_saved": "Sparat som standard.",
    "hint_colors": "färger",
    "hint_mode": "läge",
    "hint_view": "byt vy",
    "weather_views": "prognos / månad / år",
    "month_colors": "temperatur / avvikelse från medelvärde",
    "history_refresh": "uppdatera timhistorik",
    "hint_help": "hjälp",
    "key_wheel": "hjul",
    "key_space": "mellanslag",
    "key_hover": "peka",
    "key_click": "klick",
    "key_drag": "dra",
    "key_enter": "retur",
    "forecast": "bläddra i prognosen",
    "now": "tillbaka till nu",
    "alert": "läs en varning",
    "radar_hover": "läs varningar, temperatur och vind",
    "browser": "öppna varning i webbläsare",
    "refresh": "uppdatera prognosen",
    "time30": "flytta tiden 30 minuter",
    "time15": "flytta tiden 15 minuter",
    "year": "dags- / årsvy",
    "bar_colors": "stapelfärger",
    "sun_times": "soluppgång och solnedgång",
    "turn_moon": "vrid månen",
    "hide_text": "dölj / visa texten",
    "calendar": "skiva / kalender",
    "months": "byt månad",
    "years": "byt år",
    "days": "byt dag",
    "ends": "början / slut",
    "tide_views": "dags- / månads- / årsvy / sammansättning",
    "tide_views_no_year": "dags- / månadsvy",
    "tide_times": "vattenståndet den timmen",
    "moon_times": "fas och uppgång / nedgång",
    "day": "öppna dagen i månvyn",
    "look": "se dig omkring",
    "target": "gå till objekt; igen till uppgång",
    "figures": "stjärnbilder / namn",
    "cultures": "himmelstraditioner",
    "calendars": "traditionella kalendrar",
    "play_time": "tid: timme / dag / vecka per sekund",
    "compass": "se N, NO, O, SO, S, SV, V, NV",
    "zenith": "se rakt upp",
    "moon": "se mot månen när den är uppe",
    "frames": "stega bilder och pausa",
    "play": "spela / paus (tillbaka till nu)",
    "temperature": "temperaturlager",
    "wind": "vindlager",
    "alerts": "varningslager",
    "theme": "välj tema",
    "satellite": "radar / satellit",
    "help_title": "tangenter",
    "help_close": "esc stäng",
    "help_pan": "flytta",
    "help_hover": "identifiera",
    "help_zoom": "zoom",
    "help_search": "sök",
    "help_keys": "denna lista",
    "help_quit": "avsluta",
}


WEATHER = {
    "month_temperature": "Temperatur timme för timme",
    "month_departure": "Avvikelse från timmedelvärdet {span}",
    "month_from_average": "{value} från medelvärdet",
    "month_at_average": "medelvärde",
    "month_estimate": "Nylig modelluppskattning",
    "month_repeat": "Upprepat klockslag: medelvärde av båda mätningarna",
    "month_small": "Den här vyn kräver minst {cols} kolumner och {rows} rader.",
    "month_loading": "Läser in timhistorik…",
    "month_unavailable": "Timhistorik är inte tillgänglig.",
    "month_partial": "En del av timhistoriken är inte tillgänglig.",
    "month_average": "Medelvärde: samma klockslag, datum inom sju dagar, tio år.",
    "month_rows": "Två dagar per rad i låga terminaler; peka för att läsa båda.",
    "month_missing": "Saknade timmar lämnas tomma; upprepade timmar räknas som medelvärden.",
    "month_extremes": "Höger kolumn: lägsta och högsta timvärde på varje rad.",
    "today": "i dag",
    "today_short": "I d",
    "forecast_stale": "Den här prognosen är från {day}; en nyare kunde inte hämtas.",
    "forecast_stale_at": "Den här prognosen är från {day}; en nyare kunde inte hämtas kl. {time}.",
    "forecast_fetching": "Hämtar en nyare prognos…",
    "loading": "Läser in",
    "alerts_unavailable": "Varningar kunde inte hämtas.",
    "alerts_stale": "Varningar senast uppdaterade {when}; nyare kunde inte hämtas.",
    "retry_run": "Kör igen för att försöka på nytt.",
    "retry_key": "Tryck r för att försöka igen.",
    "credit_forecast": "Väderdata från {source}",
    "credit_alerts": "Varningar från {source}",
    "credit_current": "Vädret just nu från {source}",
    "credit_observed": "Observerat kl. {time} på {place}, {distance} bort",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "feels": "känns",
    "wind": "Vind",
    "gusts": "byar",
    "humidity": "Fuktighet",
    "chance": "{p} sannolikhet",
    "chance_of": "{p} sannolikhet för {what}",
    "cloud": "Moln {p}",
    "heaviest_around": "kraftigast runt {time}",
    "amount_between": "{amount} mellan {a} och {b}",
    "amount_all_day": "{amount} under dagen",
    "dew_pt": "Daggpkt",
    "uv": "UV",
    "aqi": "AQI",
    "until": "till {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "Den höga luftfuktigheten får det att kännas varmare",
    "feels_sun": "Solen får det att kännas varmare",
    "feels_wind": "Vinden får det att kännas kallare",
    "feels_dry": "Den torra luften får det att kännas kallare",
    # Comparative line
    "same_temp": "ungefär som {ref_day}",
    "bit_warmer": "lite högre än {ref_day}",
    "bit_cooler": "lite lägre än {ref_day}",
    "warmer": "högre än {ref_day}",
    "cooler": "lägre än {ref_day}",
    "much_warmer": "mycket högre än {ref_day}",
    "much_cooler": "mycket lägre än {ref_day}",
    "today_subj": "I dag",
    "tomorrow_subj": "I morgon",
    "yesterday": "i går",
    "today_ref": "i dag",
    "will_be": "{subject} blir maxtemperaturen {comparison}",
    # Precipitation line
    "ending": "{desc} som upphör {time}",
    "continuing": "{desc} hela dagen",
    "ending_becoming": "{desc}, sedan {peak} {peak_time}, som upphör {time}",
    "continuing_becoming": "{desc}, {peak_time} övergående i {peak} som håller i sig resten av dagen",
    "starting": "Troligen {desc} {time}",
    "starting_becoming": "Troligen {desc} {time}, sedan {peak} {peak_time}",
    "shortly": "snart",
    "in_about_an_hour": "om ungefär en timme",
    "in_a_couple_hours": "om ett par timmar",
    "around": "runt {time}",
    "around_noon": "vid lunchtid",
    # Tomorrow's hours by the clock, and a span of hours in one day,
    # its "kl." said once: "från kl. 7 till 10".  Noon is "vid
    # lunchtid", never "runt" it
    "around_tomorrow": "i morgon runt {time}",
    "span_hours": "från {start} till {to}",
    "span_hours_tomorrow": "i morgon från {start} till {to}",
    "around_noon_tomorrow": "i morgon vid lunchtid",
    "noon_from": "lunchtid",
    "noon_to": "lunchtid",
    "midnight": "midnatt",
    "same_time": "samtidigt",
    "overnight": "i natt",
    "early_tomorrow_morning": "i morgon bitti",
    "tomorrow_morning": "i morgon förmiddag",
    "tomorrow_afternoon": "i morgon eftermiddag",
    "tomorrow_evening": "i morgon kväll",
    "on_day": "på {day}",
    # Past precip
    "past_precip": "{amt} {ptype} det senaste dygnet",
    "snow": "snö",
    "rain": "regn",
    "mixed_precip": "blandad nederbörd",
    # Daily precip types
    "Snow": "Snö",
    "Rain": "Regn",
    "Mix": "Bland.",
    "alert_unnamed": "Okänd",
    # Alert modal hints
    "q_to_close": "q för att stänga",
    "o_to_open": "o för att öppna i webbläsare",
    "scroll": "rulla",
    "space_to_now": "mellanslag för att återgå",
    # Historical comparison
    "hist_near_avg": "nära medel",
    "hist_above_avg": "{diff} över medel",
    "hist_below_avg": "{diff} under medel",
    "avg": "medel",
    "of_water": "{amt} vatten",
    "degrees": "{n}\u00a0grader",
    "warmer_by": "{diff} högre än {ref_day}",
    "cooler_by": "{diff} lägre än {ref_day}",
    "starting_chance": "Risk för {desc} {time}",
    "starting_chance_becoming": "Risk för {desc} {time}, sedan {peak} {peak_time}",
    "starting_sure": "{desc} {time}",
    "starting_sure_becoming": "{desc} {time}, sedan {peak} {peak_time}",
    "continuing_night": "{desc} hela natten",
    "continuing_night_becoming": "{desc}, {peak_time} övergående i {peak} som håller i sig resten av natten",
    "more_later": "{desc} igen {time}",
    # The end of rain still to come, said after its start
    "starting_ending": "{sentence}, uppehåll igen {time}",
    # The snowfall on the sentence about the snow: "cirka", which no
    # time phrase beside it uses.  The inch keeps its mark
    "snow_about": "cirka {amt}",
    "snow_about_inch": "cirka 1″",
    "snow_under_inch": "under 1″",
    "snow_by": "{time} ligger det {amount} snö",
    "snow_first": "Först faller {amount} snö",
    "snow_more_ending": "{sentence} efter ytterligare {amount}",
    "snow_more_by": "{sentence}, ytterligare {amount} till {time}",
    "snow_in_all": "{sentence}, totalt {amount}",
    "fog_ending": "Dimman lättar {time}",
    "fog_continuing": "Dimma hela dagen",
    "fog_continuing_night": "Dimma hela natten",
    "fog_starting": "Dimma {time}",
    "fog_starting_ending": "Dimma {time}, som lättar {end}",
    "then_early_morning": "tidigt på morgonen",
    "then_morning": "på förmiddagen",
    "then_later_morning": "senare på förmiddagen",
    "then_afternoon": "på eftermiddagen",
    "then_later_afternoon": "senare på eftermiddagen",
    "then_evening": "på kvällen",
    "then_later_evening": "senare på kvällen",
    "this_morning": "i förmiddag",
    "this_afternoon": "i eftermiddag",
    "this_evening": "i kväll",
    "tonight": "i natt",
    "sky_clearing": "Det klarnar upp {time}",
    "sky_clouding": "Det mulnar på {time}",
    "on_full_day": "på {day}",
    "rain_next_chance": "Risk för {desc} {time}",
    "rain_next_likely": "Troligen {desc} {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "på {first} och {second}",
    "from_day_to_day": "från {first} till {last}",
    "rain_run_heaviest": "{sentence}, kraftigast {day}",
    "tomorrow_and_day": "i morgon och på {second}",
    "from_tomorrow_to_day": "från i morgon till {last}",
    "on_tomorrow": "i morgon",
    "rain_run_with": "{sentence}, med {with} {day}",
    "rain_run_then": "{sentence}, sedan {with} {day}",
    "rain_run_heaviest_with": "{sentence}, kraftigast {day} med {with}",
    "gusts_to": "Vindbyar upp till {speed} {time}",
    "with_gusts": "{sentence}, med vindbyar upp till {speed}",
    "freeze_tonight": "Frost {time}, ner till {temp}",
    "freeze_light": "Frost {time}",
    "feels_ahead_hot": "{time} känns det som {temp}",
    "feels_ahead_hot_humid": "{time} får den höga luftfuktigheten det att kännas som {temp}",
    "feels_ahead_hot_sun": "{time} får solen det att kännas som {temp}",
    "feels_ahead_cold": "{time} känns det som {temp}",
    "feels_ahead_cold_wind": "{time} får vinden det att kännas som {temp}",
    "degrees_one": "{n}\u00a0grad",
    "will_be_then": "Maxtemperaturen blir då {comparison}",
    "high_up_to": "Temperaturen stiger till {temp} {time}",
    "high_only_up_to": "Temperaturen når bara {temp} {time}",
    "highs_warmer": "Varmare {day}",
    "highs_cooler": "Svalare {day}",
    "highs_much_warmer": "Mycket varmare {day}",
    "highs_much_cooler": "Mycket svalare {day}",
    "highs_then_cooler": "{change}, sedan svalare igen {then}",
    "highs_then_warmer": "{change}, sedan varmare igen {then}",
    "ending_heavier": "{desc} som tilltar {peak_time} och upphör {time}",
    "continuing_heavier": "{desc} hela dagen, tilltagande {peak_time}",
    "continuing_night_heavier": "{desc} hela natten, tilltagande {peak_time}",
    "starting_heavier": "Troligen {desc} {time}, tilltagande {peak_time}",
    "starting_chance_heavier": "Risk för {desc} {time}, tilltagande {peak_time}",
    "starting_sure_heavier": "{desc} {time}, tilltagande {peak_time}",
}


CONDITIONS = {
    0: "Klart", 1: "Lätt molnighet", 2: "Halvklart", 3: "Mulet",
    45: "Dimma", 48: "Rimfrost",
    51: "Lätt duggregn", 53: "Duggregn", 55: "Kraftigt duggregn",
    56: "Underkylt duggregn", 57: "Underkylt duggregn",
    61: "Lätt regn", 63: "Regn", 65: "Kraftigt regn",
    66: "Underkylt regn", 67: "Underkylt regn",
    71: "Lätt snö", 73: "Snö", 75: "Kraftigt snöfall", 77: "Snökorn",
    80: "Lätta skurar", 81: "Skurar", 82: "Kraftiga skurar",
    85: "Snöbyar", 86: "Kraftiga snöbyar",
    95: "Åskväder", 96: "Åskväder", 99: "Åskväder",
    "mostly_cloudy": "Molnigt",
}


PRECIP = {
    51: "lätt duggregn", 53: "duggregn", 55: "kraftigt duggregn",
    56: "underkylt duggregn", 57: "underkylt duggregn",
    61: "lätt regn", 63: "regn", 65: "kraftigt regn",
    66: "underkylt regn", 67: "underkylt regn",
    71: "lätt snö", 73: "snö", 75: "kraftigt snöfall", 77: "snökorn",
    80: "lätta skurar", 81: "skurar", 82: "kraftiga skurar",
    85: "snöbyar", 86: "kraftiga snöbyar",
    95: "åskväder", 96: "åskväder", 99: "åskväder",
}


LOCATIONS = {
    "locations": "Platser",
    "add": "Lägg till plats",
    "clear": "Rensa senaste platser",
    "loading": "Läser in {name}…",
    "failed": "Kunde inte läsa in vädret för {name}. Försök igen.",
    "save": "Spara {name} som standard",
    "saved": "{name} är sparad som standardplats för alla vyer.",
    "save_failed": "Kunde inte spara standardplatsen. Försök igen.",
    "place_failed": "Kunde inte läsa in {name}. Försök igen.",
}


RADAR = {
    "loading": "laddar…",
    "hint": "mellanslag spela/paus · rulla/←→ steg · +/- zoom · dra för att flytta / wasd · 1 temp · 2 vind · c tema · v satellit · q avsluta",
    "theme": "tema",
    "now": "nu",
    "near": "{dist} {unit} {dir} om {name}",
    "compass": "N NO O SO S SV V NV",
    "forecast": "prognos",
    "echo_pct": "{pct}% eko",
    "cloud_pct": "{pct}% moln",
    "water": "vatten",
    "radar_unavailable": "radar otillgänglig ({err})",
    "credit_model": "Nederbördsmodell från {source} (ingen radar här)",
    "no_frames": "inga radarbilder tillgängliga",
}


MAPS = {
    "hint": "wasd · v vy · / sök · ? hjälp",
    "hint_route": "r rutt · n rensa",
    "credit_terrain": "Terräng: {source}",
    "credit_lights": "Ljus: {source}",
    "credit_clouds": "Moln: {source}",
    "credit_lake_depths": "Sjödjup: {source}",
    "credit_directions": "Rutter: {source}",
    "unavailable": "terräng otillgänglig ({err})",
    "streets_unavailable": "rutor otillgängliga ({err})",
    "offline": "inga rutor",
    "mode_terrain": "terräng",
    "mode_street": "gatukarta",
    "sun_over": "solen över {place}",
    "search_prompt": "sök platser",
    "search_dest_prompt": "sök destination",
    "search_origin_prompt": "sök startpunkt",
    "search_hint": "↑↓ välj · enter kör · esc stäng",
    "search_none": "inga träffar",
    "search_error": "sökning otillgänglig",
    "dir_wait": "beräknar…",
    "dir_none": "ingen rutt",
    "dir_unavailable": "rutter otillgängliga",
    "profile_car": "med bil",
    "profile_bike": "med cykel",
    "profile_foot": "till fots",
    "dir_from": "från",
    "dir_to": "till",
    "dir_mode": "läge",
    "steps_hint": "↑↓ steg · esc stäng",
    "help_zoom_pointer": "zooma vid pekaren",
    "help_reset": "tillbaka till start",
    "help_view": "gatukarta · terräng",
    "help_labels": "etiketter & linjer",
    "help_sky": "dagsljus · moln",
    "sky_daylight": "dagsljus",
    "sky_clouds": "moln",
    "help_spin": "snurra jordgloben",
    "help_directions": "rutt",
    "help_origin": "välj startpunkt",
    "help_profile": "färdsätt",
    "poi_airport": "flygplats",
    "poi_peak": "topp",
    "poi_station": "station",
    "poi_hospital": "sjukhus",
    "poi_civic": "myndighet · skola",
    "poi_lodging": "boende",
    "poi_notable": "museum · sevärdhet",
    "poi_worship": "gudstjänstlokal",
    "poi_ferry": "färja · hamn",
    "poi_other": "plats",
    "poi_capital": "huvudstad",
    "hov_motorway": "motorväg",
    "hov_ramp": "avfart",
    "hov_trunk": "motortrafikled",
    "hov_primary": "huvudväg",
    "hov_secondary": "sekundärväg",
    "hov_minor": "gata",
    "hov_service": "serviceväg",
    "hov_path": "stig",
    "hov_rail": "järnväg",
    "hov_transit": "kollektivlinje",
    "hov_ferry": "färja",
    "hov_river": "flod",
    "hov_stream": "bäck",
    "hov_runway": "landningsbana",
    "hov_taxiway": "taxibana",
    "hov_border": "gräns",
    "hov_coast": "kustlinje",
    "hov_water": "vatten",
    "hov_park": "park",
    "hov_building": "byggnad",
    "hov_urban": "bebyggelse",
}


TIDES = {
    "space_to_now": "mellanslag för att återgå",
    "waves": "Vågor",
    "swell": "Dyning",
    "water": "Vatten",
    "tide_model": "Open-Meteos tidvattenmodell",
    "model_point": "Tidvattenmodell",
    "station_id": "Station {id}",
    "loading": "Läser in",
    "no_tides": "Ingen tidvattenprognos för {name}.",
    "load_failed": "Kunde inte läsa in tidvattnet för {name}. Försök igen.",
    "high": "Högvatten",
    "low": "Lågvatten",
    "no_data": "Inga tidvattendata",
    "flood_stage": "översvämningsgräns",
    "highest_on": "högsta nivå {h} {date}",
    "predicted": "förutsagt",
    "measured": "uppmätt",
    "modeled": "modellerat",
    "makeup_headline": "Vad som driver tidvattnet här",
    "makeup_twice": "Två gånger per dygn",
    "makeup_once": "En gång per dygn",
    "makeup_moon": "Månen",
    "makeup_sun": "Solen",
    "makeup_distance": "Månens avstånd",
    # The tilt of the path, not of the body, which would read as an axis or a tipped crescent
    "makeup_moon_tilt": "Månbanans lutning",
    "makeup_sun_tilt": "Solbanans lutning",
    "makeup_key_size": "Varje höjd är halva skillnaden mellan låg- och högvatten som den orsaken ger.",
    "makeup_key_gain": "× jämför höjden med samma bidrag i en idealiserad ocean.",
    "makeup_key_sea": "Havets form och djup ändrar hur stort bidraget blir här.",
    "makeup_key_phases": "nymåne, fullmåne",
    "makeup_mark_near": "p",
    "makeup_key_near": "månen närmast",
    "makeup_key_far": "längst norrut, söderut",
    "makeup_key_equator": "över ekvatorn",
}


SUNSHINE = {
    "today": "i dag",
    "in_day": "om {n} dag",
    "in_days": "om {n} dagar",
    "day_ago": "för {n} dag sedan",
    "days_ago": "för {n} dagar sedan",
    "sky_night": "natt",
    "sky_astronomical": "astronomisk skymning",
    "sky_nautical": "nautisk skymning",
    "sky_civil": "borgerlig skymning",
    "sky_astronomical_dawn": "astronomisk gryning",
    "sky_nautical_dawn": "nautisk gryning",
    "sky_civil_dawn": "borgerlig gryning",
    "sky_day": "dag",
    "midnight_sun": "midnattssol",
    "polar_night": "polarnatt",
    "solar_noon": "solmiddag",
    "sunrise": "soluppgång",
    "sunset": "solnedgång",
}


HOURS = {"night": "natt", "in_time": "om {dur}", "koku": "1 koku", "fast": "fasta",
         "midnight": "midnatt", "iftar": "iftar",
         "candles": "ljus", "candle_lighting": "ljuständning",
         "koku_half": "{name} ½"}


# The animals as sv.wikipedia's "Kinesisk astrologi" names them; otta, the
# small hours before dawn, for the daybreak bell
EDO_HOURS = {
    "ake_mutsu": "gryning sex",
    "ake_mutsu_full": "gryning sex, kaninens timme",
    "asa_itsutsu": "morgon fem",
    "asa_itsutsu_full": "morgon fem, drakens timme",
    "asa_yotsu": "morgon fyra",
    "asa_yotsu_full": "morgon fyra, ormens timme",
    "hiru_kokonotsu": "middag nio",
    "hiru_kokonotsu_full": "middag nio, hästens timme",
    "hiru_yatsu": "dag åtta",
    "hiru_yatsu_full": "dag åtta, getens timme",
    "yuu_nanatsu": "kväll sju",
    "yuu_nanatsu_full": "kväll sju, apans timme",
    "kure_mutsu": "skymning sex",
    "kure_mutsu_full": "skymning sex, tuppens timme",
    "yoru_itsutsu": "natt fem",
    "yoru_itsutsu_full": "natt fem, hundens timme",
    "yoru_yotsu": "natt fyra",
    "yoru_yotsu_full": "natt fyra, grisens timme",
    "yoru_kokonotsu": "midnatt nio",
    "yoru_kokonotsu_full": "midnatt nio, råttans timme",
    "yoru_yatsu": "natt åtta",
    "yoru_yatsu_full": "natt åtta, oxens timme",
    "akatsuki_nanatsu": "otta sju",
    "akatsuki_nanatsu_full": "otta sju, tigerns timme",
}


MOON = {
    "illuminated": "{pct} % belyst",
    "age": "dag {age} av {total}",
    "lunar_age": "månens ålder {age} d",
    "up_now": "Uppe nu",
    "above_horizon": "{alt}° över horisonten",
    "below_horizon": "Under horisonten",
    "moonrise": "Månuppgång",
    "moonset": "Månnedgång",
    "in_days": "om {days} d",
    "begins_at_sunset": "börjar vid solnedgången",
    "in_time": "om {dur}",
    "year_day": "Dag {n} av {total}",
    "week_of_summer": "vecka {n} av sommaren",
    "week_of_winter": "vecka {n} av vintern",
    "light_of_moon": "växande måne",
    "dark_of_moon": "avtagande måne",
    "good_for": "Bra för {things}",
    "hold_off": "Vänta med {things}",
    "light_good": "sådd av ovanjordiska grödor, ympning, omplantering",
    "light_hold": "rotfrukter",
    "dark_good": "rotfrukter, beskärning, rensning",
    "dark_hold": "sådd av ovanjordiska grödor",
    "solunar_major": "Solunar huvudperiod",
    "solunar_minor": "biperiod",
    "spring_equinox": "Vårdagjämning",
    "summer_solstice": "Sommarsolstånd",
    "autumn_equinox": "Höstdagjämning",
    "winter_solstice": "Vintersolstånd",
    "lunar_date": "månad {month}, dag {day}",
    "lunar_date_leap": "skottmånad {month}, dag {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "månad {month}",
    "thai_waxing": "{month} · tilltagande {day}",
    "thai_waning": "{month} · avtagande {day}",
    # ZODIAC holds the genitive: "Hästens år"
    "animal_year": "{animal} år",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra i dag",
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nouruz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Rosh chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "Kinesisk",
    "japanese": "Japansk",
    "korean": "Koreansk",
    "vietnamese": "Vietnamesisk",
    "thai": "Thailändsk",
    "hawaiian": "Hawaiiansk",
    "samoan": "Samoansk",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islamisk",
    "hebrew": "Judisk",
    "icelandic": "Isländsk",
    "almanac": "Old Farmer's Almanac",
    "none": "ingen",
}


# sv.wikipedia's table in Kinesiska kalendern, whose names its articles
# on each term (Lichun, Jingzhe, …) give as the literal sense of the
# Chinese; Kall dagg as the table has it, where the Hanlu article has
# "kallt dagg".  The equinoxes and solstices as MOON names them.
SOLAR_TERMS = {
    "spring_equinox": "Vårdagjämning",
    "clear_and_bright": "Rent ljus",
    "grain_rain": "Säd och regn",
    "start_of_summer": "Sommaren infaller",
    "grain_buds": "Kornen matas",
    "grain_in_ear": "Säden går i ax",
    "summer_solstice": "Sommarsolstånd",
    "minor_heat": "Lilla värmen",
    "major_heat": "Stora värmen",
    "start_of_autumn": "Hösten infaller",
    "end_of_heat": "Värmen avtar",
    "white_dew": "Vit dagg",
    "autumn_equinox": "Höstdagjämning",
    "cold_dew": "Kall dagg",
    "frosts_descent": "Frosten faller",
    "start_of_winter": "Vintern infaller",
    "minor_snow": "Lilla snön",
    "major_snow": "Stora snön",
    "winter_solstice": "Vintersolstånd",
    "minor_cold": "Lilla kölden",
    "major_cold": "Stora kölden",
    "start_of_spring": "Våren infaller",
    "rain_water": "Regn och vatten",
    "awakening_of_insects": "Insekterna vaknar till liv",
}


# sv.wikipedia, "Traditionella kinesiska högtider" and the festivals'
# articles (Kinesiskt nyår, Drakbåtsfesten, Qixifesten, Månfesten).  The
# Korean, Japanese, and Vietnamese names stay as they are; the two
# Vietnamese days English glosses have no Swedish name and read in
# Vietnamese, as the other Vietnamese days do.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Kinesiskt nyår",
    "lantern_festival": "Lyktfesten",
    "dragon_boat": "Drakbåtsfesten",
    "qixi": "Qixifesten",
    "mid_autumn": "Månfesten",
    "double_ninth": "Dubbelniofesten",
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
    "tet_trung_thu": "Månfesten",
    "kitchen_gods": "Ông Táo về trời",
}


# The Thai names, as Swedish writes them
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
    "source": "Källa: {site}",
}


# The genitive animal_year takes, the animals as sv.wikipedia's "Kinesisk
# astrologi" lists them
ZODIAC = {
    "rat": "Råttans",
    "ox": "Oxens",
    "tiger": "Tigerns",
    "rabbit": "Kaninens",
    "dragon": "Drakens",
    "snake": "Ormens",
    "horse": "Hästens",
    "goat": "Getens",
    "monkey": "Apans",
    "rooster": "Tuppens",
    "dog": "Hundens",
    "pig": "Grisens",
}


# sv.wikipedia, "Muslimska kalendern" (its months' article titles: Rabi'
# al-akhir, Jumada al-awwal, Jumada al-akhira), in lower case as its
# running text has them
HIJRI_MONTHS = {
    "muharram": "muharram",
    "safar": "safar",
    "rabi_al_awwal": "rabiʻ al-awwal",
    "rabi_al_thani": "rabiʻ al-akhir",
    "jumada_al_ula": "jumada al-awwal",
    "jumada_al_thani": "jumada al-akhira",
    "rajab": "rajab",
    "shaban": "shaʻban",
    "ramadan": "ramadan",
    "shawwal": "shawwal",
    "dhu_al_qadah": "dhu al-qaʻda",
    "dhu_al_hijjah": "dhu al-hijja",
}


# sv.wikipedia: Ashura, Mawlid, Laylat al-qadr, Id al-fitr, Arafadagen,
# Id al-adha
HIJRI_OBSERVANCES = {
    "new_year": "Islamiskt nyår",
    "ashura": "Ashura",
    "mawlid": "Mawlid",
    "ramadan": "Ramadan börjar",
    "qadr": "Laylat al-qadr",
    "eid_fitr": "Id al-fitr",
    "arafah": "Arafadagen",
    "eid_adha": "Id al-adha",
}


# sv.wikipedia: Nouruz, Mehregan, Tirgan, Shab-e Yalda, Chaharshanbe Suri
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nouruz",
    "sizdah_bedar": "Sizdah bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Shab-e yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe suri",
}


SKY = {
    "sun": "Solen", "moon": "Månen",
    "mercury": "Merkurius", "venus": "Venus", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturnus", "uranus": "Uranus",
    "neptune": "Neptunus",
    "facing": "mot {dir}",
    "field_of_view": "{deg}° brett",
    "overhead": "i zenit",
    "planets_none": "inga planeter uppe",
    "star": "stjärna",
    "magnitude": "mag {mag}",
    "search_prompt": "namn eller katalognummer",
    "search_none": "inget med det namnet",
    "rises_at": "{name} går upp {time} i {dir}",
    "never_rises": "{name} går aldrig upp härifrån",
    "search_jump": "enter igen för att gå till den stunden",
    "tradition": "tradition",
}


SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "Belarusisk",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Kinesisk",
    "chinese-modern": "Modern kinesisk",
    "hawaiian": "Hawaiiansk",
    "indian": "Indisk vedisk",
    "japanese": "Japanska månstationer",
    "mandar": "Mandar",
    "maori": "Maori",
    "mongolian": "Mongolisk",
    "norse": "Fornnordisk",
    "romanian": "Rumänsk",
    "ruelle": "Ruelle",
    "sami": "Samisk",
    "siberian": "Sibirisk",
    "tongan": "Tongansk",
    "tukano": "Tukano",
    "snt": "Västerländsk (Sky & Telescope)",
    "rey": "Västerländsk (H.A.Rey)",
}


# sv.wikipedia's holiday articles ("den 15 tishri", "månaden av", "Shvat",
# "Ijar"), in lower case as Swedish writes month names
HEBREW_MONTHS = {
    "nisan": "nisan",
    "iyar": "ijar",
    "sivan": "sivan",
    "tammuz": "tammuz",
    "av": "av",
    "elul": "elul",
    "tishrei": "tishri",
    "cheshvan": "cheshvan",
    "kislev": "kislev",
    "tevet": "tevet",
    "shevat": "shvat",
    "adar": "adar",
    "adar_2": "adar II",
    "adar_1": "adar I",
}


# sv.wikipedia's titles: Rosh hashana, Jom kippur, Sukkot, Shemini atzeret,
# Simchat Torah, Chanukka, Tu Bishvat, Purim, Pesach, Shavuot, Tisha beav
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh hashana",
    "yom_kippur": "Jom kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shemini atzeret",
    "simchat_torah": "Simchat Torah",
    "shemini_atzeret_simchat_torah": "Shemini atzeret / simchat Torah",
    "hanukkah": "Chanukka",
    "tu_bishvat": "Tu bishvat",
    "purim": "Purim",
    "pesach": "Pesach",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha beav",
}


CLI = {
    "or_two": "{first} eller {last}",
    "or_more": "{rest} eller {last}",

    "usage_description": ("linecast {version} — väder, solljus, månen, himlen, tidvatten, "
                          "radar och kartor för terminalen"),
    "section_commands": "kommandon",
    "section_settings": "inställningar (kör utan värde för att visa, ange ett värde för att spara)",
    "section_housekeeping": "underhåll",
    "usage_epilog": ("För en enstaka körning kan en flagga ersätta en inställning: --location "
                     "\"Umeå\" eller 41.88,-87.63, --lang fr, --imperial, --24h. Kör valfritt "
                     "kommando med --help för att se dess flaggor."),
    "moon_tonight": "{icon} {name}, {percent} belyst",
    "blurb_weather": "Vädret nu, dagens temperaturkurva, prognos och varningar",
    "blurb_sunshine": "Solens båge över himlen från gryning till skymning, eller hela året",
    "blurb_moon": "Månen som den ser ut i kväll, upp- och nedgång och en månadskalender",
    "blurb_sky": "Stjärnorna, planeterna och Vintergatan ovanför dig, som du skulle se dem",
    "blurb_tides": ("Tidvattendiagram från närmaste station, eller en global modell där ingen "
                    "finns"),
    "blurb_radar": "Väderradar över en karta, den senaste timmen och nästa",
    "blurb_maps": "Gatukartor, terräng med relief och rutter",
    "blurb_link": "Skapa weather, moon, … som kommandon bredvid linecast",
    "blurb_doctor": "Var filerna ligger, vad terminalen klarar och vilka leverantörer som svarar",
    "blurb_completion": "Kompletteringsskript för bash, zsh, fish eller nushell",
    "blurb_location": "En fast plats i stället för den din IP-adress antyder",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: enheten för vindhastighet, oavsett övriga enheter",
    "blurb_clock": "12-timmarsklocka eller 24-timmarsklocka",
    "blurb_week": "{choices}: dagen veckan börjar på i månens månadsvy",
    "blurb_dewpoint": "{choices}: daggpunkten som en svag linje bakom timkurvan för temperatur",
    "blurb_dates": "{choices}, för datum (solar-hijri är standard på persiska)",
    "blurb_digits": ("latin (0-9) eller native, för tal (native, ۰-۹, är standard på "
                     "persiska)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: den traditionella kalendern som månen följer",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong och sjutton till, eller none: "
                      "vems stjärnbilder himlen visar"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili eller none: "
                    "timsystemet som sunshine delar in dagen efter"),

    "argparse_usage": "användning: ",
    "argparse_options": "flaggor",
    "argparse_positionals": "positionsargument",
    "argparse_error": "{prog}: fel: {message}",

    "help_flag": "visa det här hjälpmeddelandet och avsluta",
    "version_flag": "visa programmets versionsnummer och avsluta",
    "debug_flag": "visa diagnostik på stderr",

    "view_epilog": "I den interaktiva vyn visar ? tangenterna; Esc stänger hjälpen.",
    "group_units_clock_language": "enheter, klocka och språk",
    "group_units_language": "enheter och språk",
    "group_clock_language": "klocka och språk",
    "group_language": "språk",
    "group_icons_colors": "ikoner och färger",
    "group_output": "utdata",
    "group_other": "övrigt",

    "location_help": "plats som 'lat,lng' eller ortnamn",
    "celsius_help": "temperaturer i celsius, oavsett övriga enheter",
    "fahrenheit_help": "temperaturer i fahrenheit, oavsett övriga enheter",
    "kn_knots": "kn (knop)",
    "wind_units_help": ("{choices}\nVindhastigheter i den här enheten, oavsett övriga enheter. "
                        "Standard: mph med imperiska enheter; med metriska m/s på de språk "
                        "vars prognoser använder det, annars km/h; 'linecast wind' sparar "
                        "ett val"),
    "clock_24_help": "24-timmarsklocka",
    "clock_12_help": "12-timmarsklocka",
    "lang_help": ("{codes}; eller en regional variant: {variants}\nSpråket som linecast "
                  "talar. Standard: terminalens; 'linecast language' sparar ett val"),
    "icons_help": ("Nerd Font-glyfer, standardemoji eller ren Unicode. Standard: det "
                   "terminalen kan visa; 'linecast icons' sparar ett val"),
    "classic_colors_help": "en fast palett i stället för en som matchar terminalens färger",
    "print_help": "skriv ut en gång i stället för den interaktiva vyn",
    "width_help": ("bredd i teckenceller eller procent av terminalen, t.ex. 80 eller 50% "
                   "(innebär --print)"),
    "height_help": ("höjd i teckenceller eller procent av terminalen, t.ex. 24 eller 50% "
                    "(innebär --print)"),
    "oneline_help": "en enda rad, för en statusrad eller prompt",
    "prose_help": "skriv ut prognosen som text; kommer efter --oneline när de kombineras",
    "json_help": "maskinläsbar JSON-utdata (innebär --print)",
    "search_help": "sök efter en plats och avsluta",

    "zoom_invalid": "väntade grader över 0, fick {value}",
    "dimension_invalid": "väntade ett positivt antal celler eller en procentandel (0 < % <= 100)",
    "wind_units_invalid": "väntade {choices}, fick {value}",
    "flags_together": "{first} kan inte kombineras med {second}",
    "size_flags_together": ("--width och --height anger en vys storlek; kan inte användas med "
                            "{flags}"),
    "view_flag_refused_today": ("{flag} ger ingen utdata med {mode} ({flag} är en vy; {mode} "
                                "beskriver i dag)"),
    "view_flag_refused_now": ("{flag} ger ingen utdata med {mode} ({flag} är en vy; {mode} "
                              "beskriver nuet)"),

    "weather_metric_help": "metriska enheter: celsius, km/h (m/s på de språk som använder det), mm",
    "weather_imperial_help": "imperiska enheter: fahrenheit, mph, tum",
    "weather_temp_range_help": ("temperaturdiagrammets skala: ett typiskt år här (climate), "
                                "bara den här prognosen (forecast) eller -40 till 50 °C "
                                "(world). Standard: auto, som är climate när fönstret är "
                                "tillräckligt högt"),
    "weather_no_shading_help": "ingen skuggning för dag och natt bakom timdiagrammet",
    "weather_dewpoint_help": "daggpunkten som en svag linje bakom timkurvan för temperatur",
    "weather_year_help": ("öppna årsvyn: högsta och lägsta temperaturer och nederbörd jämfört "
                          "med de senaste tio åren (v växlar mellan prognos / månad / år)"),
    "weather_month_help": ("öppna med månadens timtemperaturer (piltangenterna bläddrar mellan "
                           "månader; m växlar mellan temperatur / avvikelse)"),
    "weather_month_departure_help": ("öppna med månadens avvikelser från timmedelvärdet över "
                                     "tio år"),

    "tides_metric_help": "höjder i meter",
    "tides_imperial_help": "höjder i fot",
    "tides_location_help": ("hitta närmaste station till 'lat,lng' eller ett ortnamn i stället "
                            "för din position"),
    "tides_station_help": "stations-id eller -namn (vilken leverantör som helst)",
    "tides_search_help": "sök efter en station och avsluta; utan sökord samma som --nearby",
    "tides_nearby_help": "lista de närmaste tidvattenstationerna och avsluta",
    "tides_month_help": ("öppna månadsvyn: en rad för varje dags tidvatten (v växlar mellan "
                         "vyerna)"),
    "tides_year_help": ("öppna årsvyn: förutsagda dagliga tidvattenskillnader och uppmätta "
                        "extremvärden där de finns; kräver en källa med förutsägelser för hela "
                        "året"),
    "tides_makeup_help": ("öppna med vad som driver tidvattnet: orsakerna genom månaden, året "
                          "och Månens långa cykel; kräver en källa med förutsägelser för hela "
                          "året"),

    "sunshine_no_text_help": "dölj den kompletterande texten men behåll plats och klocka (t växlar)",
    "sunshine_year_help": ("öppna årsvyn: årets alla dagar som kolumner av dag- och natthimmel "
                           "(v växlar mellan vyerna)"),
    "sunshine_dst_help": ("visa i årsvyn omställningen mellan sommartid och normaltid som "
                          "trappsteg, varje dag med sin egen UTC-förskjutning (standard: dagens "
                          "förskjutning hela året)"),
    "sunshine_hours_help": ("{choices}\nDelar in dagen efter en traditions timmar. Bönetiderna "
                            "enligt en namngiven konvention eller rättsskola, som islamic-mwl, "
                            "finns i 'linecast hours --help'. Standard: språkets egna, om det "
                            "har några; 'linecast hours' sparar ett val"),

    "moon_no_text_help": "dölj skivvyns text (t växlar; kalendern oförändrad)",
    "moon_month_help": ("öppna månadsvyn: en kalender över månadens faser (v växlar mellan "
                        "vyerna)"),
    "moon_calendar_help": ("{choices}\nLägger till en traditionell kalender och dess högtider, "
                           "eller Old Farmer's Almanac. Standard: språkets egen kalender, om "
                           "det har en; 'linecast calendar' sparar ett val"),
    "moon_week_start_help": ("dagen månadsvyns vecka börjar på. Standard: den som ditt lands "
                             "kalendrar använder; 'linecast week' sparar ett val"),

    "sky_facing_help": ("åt vilket håll du tittar: ett väderstreck (N, NE, E, …) eller en "
                        "riktning i grader (standard: Månen om den är uppe, annars en "
                        "ljusstark planet, annars söder)"),
    "sky_at_help": ("öppna vid ett himmelsobjekt efter namn eller katalognummer (Vega, "
                    "Jupiter, Orion, M31), inzoomat så att det fyller bilden"),
    "sky_fov_help": ("hur många grader av himlen skärmen spänner över, 6 till 236 (standard "
                     "110; zooma direkt med + och -)"),
    "sky_culture_help": ("{choices}\nRitar en annan traditions stjärnbilder och stjärnnamn i "
                         "stället för IAU:s; c bläddrar mellan dem direkt. Standard: språkets "
                         "egen himmel, om det har en; 'linecast culture' sparar ett val"),

    "radar_metric_help": ("metriska enheter: celsius, km/h (m/s på de språk som använder det), "
                          "kilometer"),
    # Swedish mil is ten kilometres, so miles are engelska mil
    "radar_imperial_help": "imperiska enheter: fahrenheit, mph, engelska mil",
    "radar_zoom_help": "breddgrader som visas uppifrån och ned (standard 6)",
    "radar_theme_help": ("{choices}\nFärgskalan som regn och snö ritas i; t väljer en direkt. "
                         "Standard: terminal, en skala gjord av terminalens egen palett"),
    "radar_layer_help": ("{choices}\nVad kartan visar: regn och snö från radar, eller "
                         "satellitmosaiken av moln timme för timme; S växlar mellan dem direkt. "
                         "Standard: radar"),
    "radar_layers_help": ("{choices}\nOvanpå: temperaturen som färgton och vinden som pilar; 1 "
                          "och 2 slår på och av dem direkt. Standard: ingen av dem"),
    "radar_source_help": ("librewxr, rainviewer eller iem (NEXRAD, bara USA): en källa för "
                          "bilderna i stället för den som valts för platsen, för att jämföra "
                          "vad var och en visar"),

    "maps_metric_help": "metriska enheter: kilometer och meter",
    "maps_imperial_help": "imperiska enheter: engelska mil och fot",
    "maps_no_text_help": "dölj sidhuvud och sidfot (t växlar; f styr etiketter)",
    "maps_zoom_help": ("breddgrader som visas uppifrån och ned (standard 0.05 i gatuvy, 4 i "
                       "terräng)"),
    "maps_view_help": ("en gatukarta, terrängrelief eller now: terränggloben med dagsljus och "
                       "moln, som långsamt roterar med text och etiketter dolda (t, f, mellanslag "
                       "växlar). Standard: street"),
    "maps_to_help": "rutt till en plats eller 'lat,lng' från startpunkten",
    "maps_from_help": "rutt från en plats eller 'lat,lng' (standard: din position)",
    "maps_profile_help": "{choices}: färdsätt för rutten (standard car)",

    "completion_description": ("Skriv ut ett kompletteringsskript för skalet, som täcker alla "
                               "kommandon, flaggor och de korta namnen"),
    "completion_epilog": ("Bash och zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: spara skriptet under "
                          "~/.config/nushell/completions och `use` det från config.nu; det "
                          "täcker de korta namn som `linecast link` har skapat till dess."),
    "completion_shell_help": "bash, zsh, fish eller nu (nushell)",
    "completion_unknown_shell": "linecast completion: okänt skal '{shell}'",
    "completion_shells": "Väntade ett av: {shells}",

    "link_description": "Skapa (eller ta bort) de korta kommandona som länkar till linecast",
    "link_dir_help": "var länkarna ska läggas (standard: bredvid linecast)",
    "link_remove_help": "ta bort länkarna som det här kommandot har skapat",
    "link_in": "i {directory}:",
    "link_linked": "{name}: länkad till linecast",
    "link_copied": "{name}: kopia av linecast",
    "link_kept": "redan länkade: {names}",
    "link_refused": ("{name}: något annat är installerat här och lämnas orört (använd i stället "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} finns inte i din PATH.",
    "link_removed": "borttagna: {names}",
    "link_none_removed": "inget att ta bort",
    "link_not_ours": "{name}: inte en länk till linecast, lämnas orörd",
    "link_no_binary": ("linecast link behöver det installerade linecast-programmet; kör det som "
                       "`linecast link`, inte via python -m."),
    "link_not_a_directory": "{directory} är inte en katalog.",
    "link_cannot_write": ("Kan inte skriva i {directory}: {reason}. --dir lägger länkarna i en "
                          "egen katalog i din PATH, till exempel ~/.local/bin."),

    "unknown_command": "linecast: okänt kommando '{command}'",
    "did_you_mean": "Menade du '{command}'?",
    "run_help": "Kör 'linecast --help' för hjälp.",
    "place_not_found": "Inga platser matchar \"{query}\".",
    "place_off_planet": ("\"{query}\" finns inte på planeten: latitud går från -90 till 90 och "
                         "longitud från -180 till 180."),
    "search_failed": "Sökningen misslyckades: {error}",
    "location_unknown": "Kunde inte avgöra platsen.",
    "weather_unavailable": "Kunde inte hämta väderdata.",
    "search_usage_flag": "Användning: {prog} --location LAT,LNG",
    "search_usage_or": "     eller: linecast location set LAT,LNG",
    "search_usage": "Användning: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: ogiltig profil '{profile}' — välj {choices}",
    "maps_geocoder_unreachable": "maps: kunde inte nå någon geokodare för {flag}",
    "radar_unknown_theme": "Okänt radartema \"{theme}\". Teman: {themes}.",
    "radar_unknown_layers": "Okänt radarlager i \"{layers}\". Lager: temp, wind.",
    "radar_unknown_layer": "Okänt radarlager. Lager: radar, satellite.",
    "radar_unknown_source": "Okänd radarkälla. Källor: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "ingen riktning: {text}",
    "sky_not_found": "inget på himlen heter {name}",
    "sky_not_found_near": "inget på himlen heter {name}; menade du {near}?",
    "tides_no_station_matching": ("Inga stationer matchar \"{query}\". Prova `linecast tides "
                                  "--nearby` för att lista de närmaste stationerna."),
    "tides_location_unknown": "Kunde inte avgöra platsen för att hitta en tidvattenstation.",
    "tides_no_station": ("Ingen tidvattenstation inom 100 nautiska mil, och den globala "
                         "tidvattenmodellen täcker inte den här platsen (inne i landet?)."),
    "tides_no_station_try": ("Prova `linecast tides --nearby` för att lista de närmaste "
                             "stationerna, eller `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Ange LINECAST_TIDECHECK_KEY (gratis på tidecheck.com) för att "
                             "täcka fler stationer."),
    "tides_view_unavailable": ("{flag} är inte tillgänglig för {station}: den här källan har "
                               "inga förutsägelser för hela året; prova --month"),
    "tides_nearest": "Närmaste tidvattenstationer:",
    "tides_more_stations": "... och {n} till",
    "tides_station_hint": "Använd `linecast tides --station <id or name>` för att visa en.",
    "tidecheck_used": ("TideCheck: {used} av {limit} kostnadsfria förfrågningar använda i dag "
                       "(UTC)"),
    "tidecheck_spent": ("TideCheck: alla {limit} kostnadsfria förfrågningar använda i dag "
                        "(UTC); bara cachade resultat tills kvoten nollställs"),
    "tidecheck_sent": "TideCheck: {used} förfrågningar skickade i dag (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} förfrågan skickad i dag (UTC)",

    "doctor_description": ("Visa var linecast sparar sina filer, vad den ser av terminalen och "
                           "vilka leverantörer som svarar"),
    "doctor_offline_help": "hoppa över kontrollen av leverantörerna",
    "doctor_json_help": "samma rapport som ett JSON-objekt, för felrapporter",

    "setting_fixed": "låst",
    "setting_overridden": "Den sparade inställningen ({saved}) åsidosätts av {source}.",
    "setting_run_to_fix": "Kör {commands} för att låsa den.",
    "setting_run_to_fix_one": "Kör {commands} för att låsa en.",
    "setting_run_auto_default": "Kör '{command}' för att återgå till standard.",
    "setting_run_auto_again": "Kör '{command}' för att följa språket igen.",
    "setting_run_auto_instead": "Kör '{command}' för att följa språket i stället.",
    "setting_help_show": "visa den aktuella inställningen för {name} (standard)",
    "setting_help_auto_language": "rensa den sparade inställningen och följ språket",
    "config_unsaved": "Kunde inte spara inställningarna i {path}: {reason}",
    "config_unreadable": ("den kunde inte läsas ({error}); rätta till eller ta bort den och "
                          "försök igen"),
    "config_not_object": ("den innehåller inget JSON-objekt; rätta till eller ta bort den och "
                          "försök igen"),

    "location_description": "Visa eller ange en fast plats som åsidosätter IP-geolokalisering",
    "location_help_set": "spara en fast plats",
    "location_help_place": "ortnamn eller 'lat,lng'",
    "location_help_auto": "rensa den fasta platsen och använd IP-geolokalisering",
    "location_help_search": "lista platser som matchar en sökning",
    "location_help_query": "en del av ett ortnamn",
    "location_auto_tag": "auto (IP-geolokalisering)",
    "location_run_auto": "Kör 'linecast location auto' för att återgå till IP-geolokalisering.",
    "location_set": "Plats inställd på {label} ({latlng})",
    "location_auto": "Plats inställd på auto (IP-geolokalisering)",

    "language_description": "Visa eller ange språket som linecast talar",
    "language_help_action": ("visa det aktuella språket (standard), spara en språkkod, eller "
                             "auto för att följa terminalens språk"),
    "language_epilog": ("Språk: {codes}; de regionala varianterna {variants}. Ett locale-namn "
                        "fungerar också (zh-TW är zh-Hant, pt_BR är pt), och en annan kod på två "
                        "bokstäver sparas för de leverantörer som publicerar på det språket "
                        "(till exempel Indiens varningar), medan resten förblir på engelska."),
    "language_invalid": "'{value}' är ingen språkkod; välj bland {codes}",
    "language_unspoken": "inget språk som linecast talar, så engelska utom där en leverantör har det",
    "language_default": "standard",
    "language_pick": "Kör 'linecast language <code>' för att välja ett av:",
    "language_variants": "eller en regional variant:",
    "language_run_auto": "Kör 'linecast language auto' för att följa terminalens språk.",
    "language_set": "Språk inställt på {code} ({name})",
    "language_auto_locale": "Språk inställt på auto ({code} {name}, från {source})",
    "language_auto_english": "Språk inställt på auto (engelska)",

    "units_description": "Visa eller ange föredragna måttenheter",
    "units_help_metric": "celsius, km/h (m/s på vissa språk), mm och meter överallt",
    "units_help_imperial": "fahrenheit, mph, tum och fot överallt",
    "units_help_auto": "rensa de sparade enheterna och använd ditt lands",
    "units_auto_unknown": "auto: okänt land, alltså metric",
    "units_set_metric": "Enheter inställda på metric (celsius, km/h eller m/s, mm, meter)",
    "units_set_imperial": "Enheter inställda på imperial (fahrenheit, mph, tum, fot)",
    "units_auto": "Enheter inställda på auto (metric; imperial i USA)",

    "wind_description": "Visa eller ange enheten för vindhastighet i weather och radar",
    "wind_help_kmh": "kilometer i timmen, oavsett övriga enheter",
    "wind_help_ms": "meter per sekund, oavsett övriga enheter",
    "wind_help_mph": "engelska mil i timmen, oavsett övriga enheter",
    "wind_help_kn": "knop, oavsett övriga enheter",
    "wind_help_auto": "rensa den sparade vindenheten och följ enheterna och språket",
    "wind_auto_tag": "auto: enheter {units}, {code}",
    "wind_set": "Vindhastighet inställd på {unit}",
    "wind_auto": "Vindhastighet inställd på auto (följer enheterna och språket)",

    "clock_description": "Visa eller ange föredraget klockformat (12 eller 24 timmar)",
    "clock_help_12": "12-timmarsklocka överallt",
    "clock_help_24": "24-timmarsklocka överallt",
    "clock_help_auto": "rensa den sparade klockan och använd ditt lands",
    "clock_value": "{n}-timmars",
    "clock_auto_unknown": "auto: okänt land, alltså 24-timmars",
    "clock_set": "Klocka inställd på {n}-timmarsformat",
    "clock_auto": "Klocka inställd på auto (följer landet)",

    "week_description": "Visa eller ange dagen veckan börjar på i månens månadsvy",
    "week_help_monday": "börja veckan på måndag överallt",
    "week_help_sunday": "börja veckan på söndag överallt",
    "week_help_saturday": "börja veckan på lördag överallt",
    "week_help_auto": "rensa den sparade veckostarten och använd ditt lands",
    "week_auto_unknown": "auto: okänt land, alltså monday",
    "week_set": "Veckostart inställd på {week}",
    "week_auto": "Veckostart inställd på auto (följer landet)",

    "dewpoint_description": "Visa eller ange om timdiagrammet har en daggpunktslinje",
    "dewpoint_help_off": "ingen daggpunktslinje i timdiagrammet",
    "dewpoint_help_on": "daggpunkten som en svag linje bakom timkurvan för temperatur",
    "dewpoint_help_auto": "rensa den sparade inställningen (off som standard)",
    "dewpoint_set": "Daggpunktslinje inställd på {value}",
    "dewpoint_auto": "Daggpunktslinje inställd på auto (off som standard)",

    "dates_description": "Visa eller ange kalendern som datum skrivs i",
    "dates_help_gregorian": "gregorianska datum på alla språk",
    "dates_help_solar_hijri": "datum i solar hijri, Irans civila kalender, på alla språk",
    "dates_auto_tag": "auto: solar-hijri med --lang fa, annars gregorian",
    "dates_set": "Kalender för datum inställd på {choice} på alla språk",
    "dates_auto": "Datum inställda på auto (solar-hijri med --lang fa, annars gregorian)",

    "digits_description": "Visa eller ange siffrorna som tal skrivs med",
    "digits_help_latin": "0-9 på alla språk",
    "digits_help_native": ("språkets egna siffror (persiska ۰-۹ på persiska); språk utan egna "
                           "siffror påverkas inte"),
    "digits_auto_tag": "auto: språkets egna siffror där det har sådana, annars 0-9",
    "digits_set_latin": "Siffror inställda på 0-9 på alla språk",
    "digits_set_native": "Siffror inställda på varje språks egna, där det har sådana",
    "digits_auto": "Siffror inställda på auto (språkets egna siffror där det har sådana, annars 0-9)",

    "icons_description": "Visa eller ange föredragen ikonuppsättning",
    "icons_help_nerd": "Nerd Font-glyfer överallt (ditt typsnitt måste vara ett Nerd Font)",
    "icons_help_emoji": "standardemoji överallt",
    "icons_help_plain": "ren Unicode överallt",
    "icons_help_auto": "rensa den sparade ikonuppsättningen och välj utifrån terminalen",
    "icons_detected": "Valt utifrån terminalen; utdata till en pipe är alltid plain.",
    "icons_set_nerd": "Ikoner inställda på nerd (Nerd Font-glyfer)",
    "icons_set_emoji": "Ikoner inställda på emoji (standardemoji)",
    "icons_set_plain": "Ikoner inställda på plain (ren Unicode)",
    "icons_auto": "Ikoner inställda på auto (valt utifrån terminalen)",

    "calendar_description": "Visa eller ange den traditionella kalendern som månen följer",
    "calendar_help_chinese": "农历 — månader från nymånar vid UTC+8",
    "calendar_help_japanese": "旧暦 — samma regler vid UTC+9",
    "calendar_help_korean": "음력 — samma regler vid UTC+9",
    "calendar_help_vietnamese": "âm lịch — samma regler vid UTC+7",
    "calendar_help_thai": "จันทรคติไทย — Suriyayart-beräkningen, med วันพระ och högtider",
    "calendar_help_hawaiian": ("Kaulana Mahina — nätter räknade från den första synliga "
                               "månskäran över Hawaiʻi"),
    "calendar_help_samoan": ("Amerikanska Samoa — nätter räknade från den första synliga "
                             "månskäran över Pago Pago"),
    "calendar_help_chamorro": ("Guam — nätter räknade från den första synliga månskäran över "
                               "Hagåtña"),
    "calendar_help_refaluwasch": ("CNMI — samma nätter, med CHamoru- och Refaluwasch-namnen "
                                  "tillsammans"),
    "calendar_help_islamic": ("Umm al-Qura — hijri-datumet enligt Saudiarabiens civila regel, "
                              "med ramadan, de båda id-högtiderna och de övriga högtiderna"),
    "calendar_help_hebrew": ("Judisk kalender — datumet enligt den fasta kalendern, med rosh "
                             "hashana, pesach och de övriga högtiderna"),
    "calendar_help_icelandic": ("Misseristal — den gamla isländska kalenderns sommar- och "
                                "vinterveckor, dess månader från Harpa till Einmánuður och dess "
                                "namngivna dagar och månar"),
    "calendar_help_almanac": ("Old Farmer's Almanac — trädgårdsarbete efter månen och "
                              "solunarperioder"),
    "calendar_help_none": "inga kalenderrader, oavsett språk",
    "calendar_help_auto": "rensa den sparade kalendern och följ språket",
    "calendar_natural": ("chinese med --lang zh, japanese med ja, korean med ko, vietnamese "
                         "med vi, thai med th, islamic med fa, ar eller ur, hebrew med he, "
                         "icelandic med is; annars none"),
    "calendar_set_none": "Kalender avstängd; månpanelen visar bara fasen",
    "calendar_set_lunisolar": ("Kalender inställd på {choice}: månen visar månkalenderns datum, "
                               "solarperiod och nästa högtid på alla språk"),
    "calendar_set_hawaiian": ("Kalender inställd på {choice}: månen namnger varje natt — pō "
                              "mahina, dess anahulu och dess råd — på alla språk"),
    "calendar_set_samoan": ("Kalender inställd på {choice}: månen namnger varje natt enligt "
                            "Amerikanska Samoas månkalender — Masina Fou till Masina Maunā — på "
                            "alla språk"),
    "calendar_set_chamorro": ("Kalender inställd på {choice}: månen namnger varje natt enligt "
                              "Guams månkalender — Sinahen Håcha till Sinahi — på alla språk"),
    "calendar_set_refaluwasch": ("Kalender inställd på {choice}: månen namnger varje natt "
                                 "enligt CNMI:s månkalender, med CHamoru-namnet och "
                                 "Refaluwasch-namnet bredvid, på alla språk"),
    "calendar_set_islamic": ("Kalender inställd på {choice}: månen visar hijri-datumet enligt "
                             "Umm al-Qura-kalendern, den kommande månaden och nästa högtid på "
                             "alla språk"),
    "calendar_set_hebrew": ("Kalender inställd på {choice}: månen visar det judiska datumet, "
                            "den kommande månaden och nästa högtid på alla språk"),
    "calendar_set_icelandic": ("Kalender inställd på {choice}: månen visar sommar- eller "
                               "vinterveckan, månaden och den gamla isländska kalenderns "
                               "namngivna dagar och månar på alla språk"),
    "calendar_set_thai": ("Kalender inställd på {choice}: månen visar månkalenderns datum, "
                          "nästa วันพระ och nästa högtid på alla språk"),
    "calendar_set_almanac": ("Kalender inställd på {choice}: månen visar Old Farmer's regel för "
                             "trädgårdsarbete och dagens solunarperioder på alla språk"),
    "calendar_auto": ("Kalender inställd på auto (chinese med --lang zh, japanese med ja, "
                      "korean med ko, vietnamese med vi, thai med th, islamic med fa, ar eller ur, "
                      "hebrew med he, icelandic med is; annars none)"),

    "hours_description": "Visa eller ange timsystemet som sunshine delar in dagen efter",
    "hours_help_halachic": ("zmanim enligt Gr\"a: från soluppgång till solnedgång delat i tolv, "
                            "med dagens hållpunkter"),
    "hours_help_halachic_mga": ("zmanim enligt Magen Avraham: alot till tzeit, sjuttiotvå "
                                "minuter på var sida"),
    "hours_help_roman": "tolv horae om dagen, fyra vigiliae om natten",
    "hours_help_japanese": "不定時法 — sex koku om dagen och sex om natten, efter Edo-klockorna",
    "hours_help_islamic": ("bönetiderna från Fajr till Isha enligt landets konvention, och "
                           "fastan under ramadan"),
    "hours_help_islamic_hanafi": "detsamma, med Asr enligt hanafi-skolan",
    "hours_help_islamic_shafii": "detsamma, med Asr enligt shafi'i-skolan",
    "hours_help_method": "konventionen från {name}",
    "hours_help_swahili": ("swahilitid: saa 1 asubuhi klockan sju, saa 1 usiku klockan sju på "
                           "kvällen"),
    "hours_help_none": "inga timmar, oavsett språk",
    "hours_help_auto": "rensa de sparade timmarna och följ språket",
    "hours_natural": "swahili med --lang sw, annars none",
    "hours_run_to_choose": "Kör {commands} för att dela in dagen efter ett av dem.",
    "hours_run_auto": "Kör '{command}' för att rensa inställningen.",
    "hours_set_none": "Timmar avstängda; sunshine behåller vanlig klocktid",
    "hours_set_halachic": ("Timmar inställda på {choice}: sunshine delar in dagen i zmanim "
                           "enligt Gr\"a: tolv timmar från soluppgång till solnedgång, och "
                           "dagens hållpunkter från alot till tzeit"),
    "hours_set_halachic_mga": ("Timmar inställda på {choice}: sunshine delar in dagen i zmanim "
                               "enligt Magen Avraham: tolv timmar från alot till tzeit, "
                               "sjuttiotvå minuter före soluppgången och efter solnedgången"),
    "hours_set_roman": ("Timmar inställda på {choice}: sunshine delar in dagen i dagens tolv "
                        "horae och nattens fyra vigiliae"),
    "hours_set_japanese": ("Timmar inställda på {choice}: sunshine delar in dagen i dagens och "
                           "nattens sex koku, 明六つ till 暮六つ, som Edo-klockorna slog dem"),
    "hours_set_islamic": ("Timmar inställda på {choice}: sunshine delar in dagen efter "
                          "bönetiderna från Fajr till Isha enligt landets konvention, och "
                          "fastan under ramadan"),
    "hours_set_swahili": ("Timmar inställda på {choice}: sunshine delar in dagen i swahilitid: "
                          "tolv timmar från klockan sex på morgonen och tolv från klockan sex "
                          "på kvällen, saa 1 asubuhi klockan sju"),
    "hours_set_islamic_hanafi": ("Timmar inställda på {choice}: sunshine delar in dagen efter "
                                 "bönetiderna med hanafi-skolans senare Asr"),
    "hours_set_islamic_shafii": ("Timmar inställda på {choice}: sunshine delar in dagen efter "
                                 "bönetiderna med shafi'i-skolans Asr, oavsett land"),
    "hours_set_method": ("Timmar inställda på {choice}: sunshine delar in dagen efter "
                         "bönetiderna enligt konventionen från {name}, oavsett land"),
    "hours_auto": "Timmar inställda på auto (swahili med --lang sw, annars none)",

    "culture_description": ("Visa eller ange himmelstraditionen som sky ritar: vems "
                            "stjärnbilder och stjärnnamn den använder"),
    "culture_help_none": "IAU:s himmel, oavsett språk",
    "culture_help_auto": "rensa den sparade himmelstraditionen och följ språket",
    "culture_natural": "chinese med --lang zh; annars IAU:s himmel",
    "culture_run_to_fix": ("Kör 'linecast culture NAME' för att låsa en; 'linecast culture "
                           "--help' listar dem."),
    "culture_set_none": "Himmelstradition avstängd; himlen behåller IAU:s stjärnbilder och namn",
    "culture_set": ("Himmelstradition inställd på {choice} ({title}): himlen ritar dess "
                    "stjärnbilder och stjärnnamn på alla språk"),
    "culture_auto": "Himmelstradition inställd på auto (chinese med --lang zh; annars IAU:s himmel)",
}


DOCTOR = {
    "paths": "sökvägar",
    "terminal": "terminal",
    "preferences": "preferenser",
    "environment": "miljö",
    "providers": "leverantörer",
    "version": "version",
    "platform": "plattform",
    "install": "installation",
    "settings": "inställningar",
    "cache": "cache",
    "map_tiles": "kartrutor",
    "color": "färger",
    "size": "storlek",
    "icons": "ikoner",
    "glyph_check": "glyftest",
    "glyph_width": "glyfbredd",
    "theme": "tema",
    "right_to_left": "höger till vänster",
    "script_check": "skrifttest",
    "units": "enheter",
    "wind": "vind",
    "clock": "klocka",
    "dewpoint": "daggpunkt",
    "week": "vecka",
    "dates": "datum",
    "digits": "siffror",
    "location": "plats",
    "language": "språk",
    "calendar": "kalender",
    "culture": "himmelstradition",
    "hours": "timmar",
    "install_temporary": "tillfällig (get.sh); `pip install linecast` för att behålla den",
    "settings_exists": "finns; {keys}",
    "settings_ignored": "{name} (ignoreras)",
    "settings_no_keys": "inga nycklar",
    "not_created": "inte skapad än",
    "cache_exists": "finns; {count} filer, {size}",
    "cache_exists_one": "finns; {count} fil, {size}",
    "more_than": "mer än {count}",
    "cache_writable": "skrivbar",
    "cache_not_writable": "INTE skrivbar ({reason})",
    "map_tiles_size": "{size} av det (tak {cap}, rensas när maps startar)",
    "cache_legacy": ("den äldre platsen; ~/Library/Caches/linecast tar över när den här har "
                     "tagits bort"),
    "size_unknown": "okänd (inte en terminal)",
    "unset": "inte satt",
    "set": "satt",
    "not_tty": "stdout är inte en tty",
    "theme_classic": "fast palett (--classic-colors)",
    "theme_probed": "terminalens palett (avläst)",
    "theme_not_tty": "fast palett (inte avläst: stdout är inte en tty)",
    "theme_no_answer": "fast palett (terminalen svarade inte på förfrågan)",
    "theme_tmux": ("inuti {name}; vidarebefordran av terminalens palett kräver tmux 3.6 eller "
                   "senare"),
    "icons_nerd": "nerd font (den här terminalen har glyferna inbyggda)",
    "icons_emoji": ("emoji (interaktiv terminal; kör 'linecast icons nerd' om ditt typsnitt är "
                    "ett Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout är inte en tty)",
    "icons_plain_console": ("plain (den här konsolen är inte känd för att kunna rita emoji; "
                            "'linecast icons' väljer en uppsättning)"),
    "glyphs_measured": "terminalens egna svar",
    "glyphs_assumed": "antaget; terminalen svarade inte på förfrågan",
    "bidi_off": "inte ordnad (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminalen (LINECAST_BIDI=terminal) ordnar varje del och binder ihop "
                          "bokstäverna där linecast placerar texten"),
    "bidi_terminal_known": ("{terminal} ordnar varje del och binder ihop bokstäverna där "
                            "linecast placerar texten"),
    "bidi_misplaces": ("{terminal} ritar det som följer efter höger-till-vänster-text för långt "
                       "till höger, vilket linecast inte kan rätta: använd en annan terminal "
                       "för persiska, arabiska eller hebreiska"),
    "bidi_reads_backwards": ("om persiska, arabiska eller hebreiska läses baklänges är "
                             "terminalens egen bidi-återgivning avstängd: ange "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast ordnar och binder ihop bokstäverna och ber terminalen rita dem "
                      "som de skickas"),
    "bidi_tmux": ("inuti tmux når förfrågan bara den yttre terminalen med 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "tidvatten {units} ({source})",
    "location_auto": "auto (IP-geolokalisering)",
    "nothing_set": "inget satt",
    "providers_skipped": "hoppades över (--offline)",
}
