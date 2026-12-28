"""Icelandic.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Íslenska"


SETTINGS = {
    "calendar": "icelandic",
    "decimal": ",",
    "metric_wind": "m/s",
    "plural": "icelandic",
}


DAY_NAMES = ["mán", "þri", "mið", "fim", "fös", "lau", "sun"]


FULL_DAY_NAMES = ["mánudagur", "þriðjudagur", "miðvikudagur", "fimmtudagur", "föstudagur", "laugardagur", "sunnudagur"]


MONTHS = ["jan", "feb", "mar", "apr", "maí", "jún",
          "júl", "ágú", "sep", "okt", "nóv", "des"]
FULL_MONTHS = ["janúar", "febrúar", "mars", "apríl", "maí", "júní",
               "júlí", "ágúst", "september", "október", "nóvember", "desember"]


# No Icelandic source names the Iranian months; they keep the customary
# romanisation, as Icelandic writes the Hijri months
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


MOON_PHASES = ["Nýtt tungl", "Vaxandi hálfmáni", "Fyrsti fjórðungur", "Vaxandi tungl",
               "Fullt tungl", "Þverrandi tungl", "Síðasti fjórðungur", "Þverrandi hálfmáni"]


HELP = {
    "settings": "stillingar",
    "save_settings": "Vista breytingar",
    "unsaved": "óvistað",
    "saved": "vistað",
    "settings_saved": "Vistað sem sjálfgefið.",
    "hint_colors": "litir",
    "hint_mode": "hamur",
    "hint_view": "skipta um sýn",
    "weather_views": "spá / mánuður / ár",
    "month_colors": "hitastig / frávik frá meðaltali",
    "history_refresh": "uppfæra tímagögn",
    "hint_help": "hjálp",
    "key_wheel": "hjól",
    "key_space": "bilslá",
    "key_hover": "benda",
    "key_click": "smella",
    "key_drag": "draga",
    "key_enter": "enter",
    "forecast": "fletta í spá",
    "now": "aftur til nútímans",
    "alert": "lesa viðvörun",
    "radar_hover": "lesa viðvaranir, hita og vind",
    "browser": "opna viðvörun í vafra",
    "refresh": "uppfæra spá",
    "time30": "færa tímann um 30 mínútur",
    "time15": "færa tímann um 15 mínútur",
    "year": "dags- / árssýn",
    "bar_colors": "litir súlna",
    "sun_times": "sólarupprás og sólsetur",
    "turn_moon": "snúa tunglinu",
    "hide_text": "fela / sýna textann",
    "calendar": "skífa / dagatal",
    "months": "skipta um mánuð",
    "years": "skipta um ár",
    "days": "skipta um dag",
    "ends": "byrjun / endir",
    "tide_views": "dags- / mánaðar- / árssýn / samsetning",
    "tide_views_no_year": "dags- / mánaðarsýn",
    "tide_times": "sjávarhæð á þeirri klukkustund",
    "moon_times": "kvartil og ris / set",
    "day": "opna dag í tunglsýn",
    "look": "líta í kringum sig",
    "target": "fara að fyrirbæri; aftur að risi",
    "figures": "stjörnumerki / nöfn",
    "cultures": "hefðir himinsins",
    "calendars": "hefðbundin tímatöl",
    "play_time": "tími: klukkustund / dagur / vika á sekúndu",
    "compass": "horfa N, NA, A, SA, S, SV, V, NV",
    "zenith": "horfa beint upp",
    "moon": "horfa á tunglið þegar það er á lofti",
    "frames": "stíga milli mynda og stöðva",
    "play": "spila / hlé (aftur til nútímans)",
    "temperature": "hitalag",
    "wind": "vindlag",
    "alerts": "viðvörunarlag",
    "theme": "velja þema",
    "satellite": "ratsjá / gervitungl",
    "help_title": "lyklar",
    "help_close": "esc loka",
    "help_pan": "færa",
    "help_hover": "auðkenna",
    "help_zoom": "aðdráttur",
    "help_search": "leita",
    "help_keys": "þessi listi",
    "help_quit": "hætta",
}


WEATHER = {
    "month_temperature": "Hitastig á klukkustund",
    "month_departure": "Frávik frá klukkustundarmeðaltali {span}",
    "month_from_average": "{value} frá meðaltali",
    "month_at_average": "meðaltal",
    "month_estimate": "Nýlegt líkanmat",
    "month_repeat": "Endurtekin klukkustund: meðaltal beggja gilda",
    "month_small": "Þessi sýn þarf að minnsta kosti {cols} dálka og {rows} raðir.",
    "month_loading": "Hleð tímagögnum…",
    "month_unavailable": "Tímagögn eru ekki tiltæk.",
    "month_partial": "Hluti tímagagnanna er ekki tiltækur.",
    "month_average": "Meðaltal: sama klukkustund, dagsetningar innan sjö daga, tíu ár.",
    "month_rows": "Tveir dagar í röð í lágum gluggum; bendill sýnir báða.",
    "month_missing": "Klukkustundir sem vantar eru auðar; endurteknar eru meðaltalaðar.",
    "month_extremes": "Hægri dálkur: lægsta og hæsta klukkustundargildi hverrar raðar.",
    "today": "í dag",
    "today_short": "Í d",
    "forecast_stale": "Þessi spá er gömul ({day}); ekki tókst að sækja nýrri.",
    "forecast_stale_at": "Þessi spá er gömul ({day}); ekki tókst að sækja nýrri kl. {time}.",
    "forecast_fetching": "Sæki nýrri spá…",
    "loading": "Hleð",
    "alerts_unavailable": "Ekki tókst að sækja viðvaranir.",
    "alerts_stale": "Viðvaranir síðast uppfærðar {when}; ekki tókst að sækja nýrri.",
    "retry_run": "Keyrðu aftur til að reyna á ný.",
    "retry_key": "Ýttu á r til að reyna á ný.",
    "credit_forecast": "Veðurgögn frá {source}",
    "credit_alerts": "Viðvaranir frá {source}",
    "credit_current": "Veðrið núna frá {source}",
    "credit_observed": "Athugað kl. {time} á {place}, í {distance} fjarlægð",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "unit_kmh": "km/klst.",
    "feels": "finnst",
    "wind": "Vindur",
    "gusts": "kast",
    "humidity": "Raki",
    "chance": "{p} líkur",
    "chance_of": "{p} líkur á {what}",
    "cloud": "Ský {p}",
    "heaviest_around": "mest um {time}",
    "amount_between": "{amount} milli {a} og {b}",
    "amount_all_day": "{amount} yfir daginn",
    "dew_pt": "Daggarpt",
    "uv": "UV",
    "aqi": "AQI",
    "until": "til {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "Vegna mikils raka finnst manni hlýrra",
    "feels_sun": "Í sólinni finnst manni hlýrra",
    "feels_wind": "Vegna vinds finnst manni kaldara",
    "feels_dry": "Vegna þurrs lofts finnst manni kaldara",
    # Comparative line
    "same_temp": "svipaður og {ref_day}",
    "bit_warmer": "aðeins hærri en {ref_day}",
    "bit_cooler": "aðeins lægri en {ref_day}",
    "warmer": "hærri en {ref_day}",
    "cooler": "lægri en {ref_day}",
    "much_warmer": "mun hærri en {ref_day}",
    "much_cooler": "mun lægri en {ref_day}",
    "today_subj": "Í dag",
    "tomorrow_subj": "Á morgun",
    "yesterday": "í gær",
    "today_ref": "í dag",
    "will_be": "{subject} verður hámarkshitinn {comparison}",
    # Precipitation line
    "ending": "{desc}, en styttir upp {time}",
    "continuing": "{desc} allan daginn",
    "ending_becoming": "{desc}, {peak} {peak_time}, en styttir upp {time}",
    "continuing_becoming": "{desc}, {peak} {peak_time} og út daginn",
    "starting": "Líklega {desc} {time}",
    "starting_becoming": "Líklega {desc} {time}, {peak} {peak_time}",
    "shortly": "innan skamms",
    "in_about_an_hour": "eftir um klukkustund",
    "in_a_couple_hours": "eftir nokkrar klukkustundir",
    "around": "um {time}",
    "around_noon": "um hádegi",
    # Tomorrow's hours by the clock, and a span of hours in one day,
    # its "kl." said once: "frá kl. 7 til 10".  Noon and midnight are
    # as "um" and "frá" take them; "til" wants the genitive
    "around_tomorrow": "um {time} á morgun",
    "around_noon_tomorrow": "um hádegi á morgun",
    "around_midnight": "um miðnætti",
    "span_hours": "frá {start} til {to}",
    "span_hours_tomorrow": "á morgun frá {start} til {to}",
    "noon_from": "hádegi",
    "noon_to": "hádegis",
    "midnight_from": "miðnætti",
    "midnight_to": "miðnættis",
    "same_time": "um sama leyti",
    # After the word for "by": the snow that is down by then
    "same_time_by": "þá",
    "overnight": "í nótt",
    "early_tomorrow_morning": "snemma í fyrramálið",
    "tomorrow_morning": "á morgun fyrir hádegi",
    "tomorrow_afternoon": "á morgun eftir hádegi",
    "tomorrow_evening": "annað kvöld",
    "on_day": "á {day}",
    # Past precip
    "past_precip": "{amt} af {ptype} síðasta sólarhring",
    "snow": "snjó",
    "rain": "rigningu",
    "mixed_precip": "úrkomu",
    # Daily precip types
    "Snow": "Snjór",
    "Rain": "Rigning",
    "Mix": "Bland.",
    "alert_unnamed": "Óþekkt",
    # Alert modal hints
    "q_to_close": "q til að loka",
    "o_to_open": "o til að opna í vafra",
    "scroll": "skruna",
    "space_to_now": "bil til að fara til baka",
    # Historical comparison
    "hist_near_avg": "nálægt meðalt.",
    "hist_above_avg": "{diff} yfir meðalt.",
    "hist_below_avg": "{diff} undir meðalt.",
    "avg": "meðalt.",
    "of_water": "{amt} af vatni",
    "degrees": "{n}\u00a0stig",
    "warmer_by": "{diff} hærri en {ref_day}",
    "cooler_by": "{diff} lægri en {ref_day}",
    "starting_chance": "Hugsanlega {desc} {time}",
    "starting_chance_becoming": "Hugsanlega {desc} {time}, {peak} {peak_time}",
    "starting_sure": "{desc} {time}",
    "starting_sure_becoming": "{desc} {time}, {peak} {peak_time}",
    "continuing_night": "{desc} alla nóttina",
    "continuing_night_becoming": "{desc}, {peak} {peak_time} og út nóttina",
    "more_later": "{desc} aftur {time}",
    # The end of rain still to come, said after its start
    "starting_ending": "{sentence}, en styttir upp {time}",
    # The snowfall on the sentence about the snow; the inch keeps its mark
    "snow_about": "um það bil {amt}",
    "snow_about_inch": "um það bil 1″",
    "snow_under_inch": "innan við 1″",
    "snow_by": "{time} verður kominn {amount} jafnfallinn snjór",
    "snow_first": "Fyrst fellur {amount} snjór",
    "snow_more_ending": "{sentence}, {amount} til viðbótar fram að því",
    "snow_more_by": "{sentence}, og {time} verður kominn {amount} snjór til viðbótar",
    "snow_in_all": "{sentence}, alls {amount}",
    # "Þokunni léttir" takes the dative, so the clause after the
    # comma, with nothing to carry it, uses the impersonal "léttir
    # til" the sky sentence uses.
    "fog_ending": "Þokunni léttir {time}",
    "fog_continuing": "Þoka allan daginn",
    "fog_continuing_night": "Þoka alla nóttina",
    "fog_starting": "Þoka {time}",
    "fog_starting_ending": "Þoka {time}, léttir til {end}",
    "then_early_morning": "snemma morguns",
    "then_morning": "fyrir hádegi",
    "then_later_morning": "síðar um morguninn",
    "then_afternoon": "eftir hádegi",
    "then_later_afternoon": "síðar um daginn",
    "then_evening": "um kvöldið",
    "then_later_evening": "síðar um kvöldið",
    "this_morning": "í dag fyrir hádegi",
    "this_afternoon": "í dag eftir hádegi",
    "this_evening": "í kvöld",
    "tonight": "í nótt",
    "sky_clearing": "Léttir til {time}",
    "sky_clouding": "Þykknar upp {time}",
    "on_full_day": "á {day}",
    "rain_next_chance": "Hugsanlega {desc} {time}",
    "rain_next_likely": "Líklega {desc} {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "á {first} og {second}",
    "from_day_to_day": "frá {first} til {last}",
    "rain_run_heaviest": "{sentence}, mest {day}",
    "tomorrow_and_day": "á morgun og á {second}",
    "from_tomorrow_to_day": "frá morgundeginum til {last}",
    "on_tomorrow": "á morgun",
    "rain_run_with": "{sentence}, og {with} {day}",
    "rain_run_then": "{sentence}, síðan {with} {day}",
    "rain_run_heaviest_with": "{sentence}, mest {day}, og þá {with}",
    "gusts_to": "Vindhviður allt að {speed} {time}",
    "with_gusts": "{sentence}, með vindhviðum allt að {speed}",
    "freeze_tonight": "Frost {time}, niður í {temp}",
    "freeze_light": "Frost {time}",
    "feels_ahead_hot": "{time} finnst manni eins og hitinn sé allt að {temp}",
    "feels_ahead_hot_humid": "Vegna mikils raka finnst manni {time} eins og hitinn sé allt að {temp}",
    "feels_ahead_hot_sun": "Í sólinni finnst manni {time} eins og hitinn sé allt að {temp}",
    "feels_ahead_cold": "{time} finnst manni eins og hitinn fari niður í {temp}",
    "feels_ahead_cold_wind": "Vegna vinds finnst manni {time} eins og hitinn fari niður í {temp}",
    "degrees_diff": "{n}\u00a0stigum",
    "degrees_diff_one": "{n}\u00a0stigi",
    "will_be_then": "Hámarkshitinn verður þá {comparison}",
    "high_up_to": "Hitinn fer upp í {temp} {time}",
    "high_only_up_to": "Hitinn fer aðeins upp í {temp} {time}",
    "highs_warmer": "Hlýnar {day}",
    "highs_cooler": "Kólnar {day}",
    "highs_much_warmer": "Hlýnar talsvert {day}",
    "highs_much_cooler": "Kólnar talsvert {day}",
    "highs_then_cooler": "{change}, síðan kólnar aftur {then}",
    "highs_then_warmer": "{change}, síðan hlýnar aftur {then}",
}


CONDITIONS = {
    0: "Heiðskírt", 1: "Léttskýjað", 2: "Hálfskýjað", 3: "Alskýjað",
    45: "Þoka", 48: "Hrímþoka",
    51: "Lítils háttar súld", 53: "Súld", 55: "Þétt súld",
    56: "Frostsúld", 57: "Frostsúld",
    61: "Lítils háttar rigning", 63: "Rigning", 65: "Mikil rigning",
    66: "Frostrigning", 67: "Frostrigning",
    71: "Lítils háttar snjókoma", 73: "Snjókoma", 75: "Mikil snjókoma", 77: "Snjókorn",
    80: "Léttar skúrir", 81: "Skúrir", 82: "Miklar skúrir",
    85: "Snjóél", 86: "Dimm él",
    95: "Þrumuveður", 96: "Þrumuveður", 99: "Þrumuveður",
    "mostly_cloudy": "Skýjað",
}


PRECIP = {
    51: "lítils háttar súld", 53: "súld", 55: "þétt súld",
    56: "frostsúld", 57: "frostsúld",
    61: "lítils háttar rigning", 63: "rigning", 65: "mikil rigning",
    66: "frostrigning", 67: "frostrigning",
    71: "lítils háttar snjókoma", 73: "snjókoma", 75: "mikil snjókoma", 77: "snjókorn",
    80: "dálitlar skúrir", 81: "skúrir", 82: "miklar skúrir",
    85: "él", 86: "dimm él",
    95: "þrumuveður", 96: "þrumuveður", 99: "þrumuveður",
}


ON_FULL_DAY = {0: "á mánudag", 1: "á þriðjudag", 2: "á miðvikudag", 3: "á fimmtudag", 4: "á föstudag", 5: "á laugardag", 6: "á sunnudag"}


DAY_SPANS = {
    "and_first": {0: "mánudag", 1: "þriðjudag", 2: "miðvikudag", 3: "fimmtudag", 4: "föstudag", 5: "laugardag", 6: "sunnudag"},
    "and_second": {0: "mánudag", 1: "þriðjudag", 2: "miðvikudag", 3: "fimmtudag", 4: "föstudag", 5: "laugardag", 6: "sunnudag"},
    "from": {0: "mánudegi", 1: "þriðjudegi", 2: "miðvikudegi", 3: "fimmtudegi", 4: "föstudegi", 5: "laugardegi", 6: "sunnudegi"},
    "to": {0: "mánudags", 1: "þriðjudags", 2: "miðvikudags", 3: "fimmtudags", 4: "föstudags", 5: "laugardags", 6: "sunnudags"},
}


LOCATIONS = {
    "locations": "Staðir",
    "add": "Bæta við stað",
    "clear": "Hreinsa nýlega staði",
    "loading": "Hleð {name}…",
    "failed": "Ekki tókst að hlaða veðri fyrir {name}. Reyndu aftur.",
    "save": "Vista {name} sem sjálfgefinn stað",
    "saved": "{name} er sjálfgefinn staður í öllum sýnum.",
    "save_failed": "Ekki tókst að vista sjálfgefna staðinn. Reyndu aftur.",
    "place_failed": "Ekki tókst að hlaða: {name}. Reyndu aftur.",
}


RADAR = {
    "loading": "hleð…",
    "hint": "bil spila/hlé · skruna/←→ skref · +/- aðdráttur · draga til að færa / wasd · 1 hiti · 2 vindur · c þema · v gervitungl · q hætta",
    "theme": "þema",
    "now": "núna",
    "near": "{dist} {unit} {dir} af {name}",
    "compass": "N NA A SA S SV V NV",
    "forecast": "spá",
    "echo_pct": "{pct}% endurvarp",
    "cloud_pct": "{pct}% ský",
    "water": "vatn",
    "radar_unavailable": "ratsjá ótiltæk ({err})",
    "credit_model": "Úrkomulíkan: {source} (engin ratsjá hér)",
    "no_frames": "engar ratsjármyndir tiltækar",
}


MAPS = {
    "hint": "wasd · v sýn · / leit · ? hjálp",
    "hint_route": "r leið · n hreinsa",
    "credit_terrain": "Landslag: {source}",
    "credit_lights": "Ljós: {source}",
    "credit_clouds": "Ský: {source}",
    "credit_lake_depths": "Vatnadýpi: {source}",
    "credit_directions": "Leiðir: {source}",
    "unavailable": "landslag ótiltækt ({err})",
    "streets_unavailable": "flísar ótiltækar ({err})",
    "offline": "engar flísar",
    "mode_terrain": "landslag",
    "mode_street": "götukort",
    # "yfir" would want the place in the dative (yfir Ísafirði); after the
    # colon it stands as it comes
    "sun_over": "sólin í hvirfilpunkti: {place}",
    "search_prompt": "leita að stöðum",
    "search_dest_prompt": "leita að áfangastað",
    "search_origin_prompt": "leita að upphafsstað",
    "search_hint": "↑↓ velja · enter fara · esc loka",
    "search_none": "engar niðurstöður",
    "search_error": "leit ótiltæk",
    "dir_wait": "reikna…",
    "dir_none": "engin leið",
    "dir_unavailable": "leiðir ótiltækar",
    "profile_car": "á bíl",
    "profile_bike": "á hjóli",
    "profile_foot": "fótgangandi",
    "dir_from": "frá",
    "dir_to": "til",
    "dir_mode": "máti",
    "steps_hint": "↑↓ skref · esc loka",
    "help_zoom_pointer": "aðdráttur við bendil",
    "help_reset": "aftur á byrjun",
    "help_view": "götukort · landslag",
    "help_labels": "merkingar & línur",
    "help_sky": "dagsbirta · ský",
    "sky_daylight": "dagsbirta",
    "sky_clouds": "ský",
    "help_spin": "snúa hnettinum",
    "help_directions": "leið",
    "help_origin": "velja upphafsstað",
    "help_profile": "ferðamáti",
    "poi_airport": "flugvöllur",
    "poi_peak": "tindur",
    "poi_station": "stöð",
    "poi_hospital": "sjúkrahús",
    "poi_civic": "opinbert · skóli",
    "poi_lodging": "gisting",
    "poi_notable": "safn · staður",
    "poi_worship": "guðshús",
    "poi_ferry": "ferja · höfn",
    "poi_other": "staður",
    "poi_capital": "höfuðborg",
    "hov_motorway": "hraðbraut",
    "hov_ramp": "aðrein",
    "hov_trunk": "stofnbraut",
    "hov_primary": "aðalvegur",
    "hov_secondary": "tengivegur",
    "hov_minor": "gata",
    "hov_service": "þjónustuvegur",
    "hov_path": "stígur",
    "hov_rail": "járnbraut",
    "hov_transit": "samgöngulína",
    "hov_ferry": "ferja",
    "hov_river": "á",
    "hov_stream": "lækur",
    "hov_runway": "flugbraut",
    "hov_taxiway": "akbraut",
    "hov_border": "landamæri",
    "hov_coast": "strandlína",
    "hov_water": "vatn",
    "hov_park": "garður",
    "hov_building": "bygging",
    "hov_urban": "byggð",
}


TIDES = {
    "space_to_now": "bil til að fara til baka",
    "waves": "Bylgjur",
    "swell": "Boði",
    "water": "Vatn",
    "tide_model": "Sjávarfallalíkan Open-Meteo",
    "model_point": "Sjávarfallalíkan",
    "station_id": "Stöð {id}",
    "loading": "Hleð",
    "no_tides": "Engin sjávarfallaspá fyrir {name}.",
    "load_failed": "Ekki tókst að hlaða sjávarföllum fyrir {name}. Reyndu aftur.",
    "high": "Flóð",
    "low": "Fjara",
    "no_data": "Engin sjávarfallagögn",
    # sjávarflóð is the sea flooding the land; flóðmörk alone would be the high-water line
    "flood_stage": "sjávarflóðamörk",
    "highest_on": "hæst {h} {date}",
    "predicted": "spáð",
    "measured": "mælt",
    "modeled": "úr líkani",
    "makeup_headline": "Það sem knýr sjávarföllin hér",
    "makeup_twice": "Tvisvar á sólarhring",
    "makeup_once": "Einu sinni á sólarhring",
    "makeup_moon": "Tunglið",
    "makeup_sun": "Sólin",
    "makeup_distance": "Fjarlægð tunglsins",
    # The tilt of the path, not of the body, which would read as an axis or a tipped crescent
    "makeup_moon_tilt": "Halli tunglbrautar",
    "makeup_sun_tilt": "Halli sólbrautar",
    "makeup_key_size": "Hver hæð er helmingur þess munar á flóði og fjöru sem sú orsök ein veldur.",
    "makeup_key_gain": "× ber hæðina saman við sama framlag í fræðilegu heimshafi.",
    "makeup_key_sea": "Lögun og dýpi hafsins breyta því hve stórt framlagið verður hér.",
    "makeup_key_phases": "nýtt, fullt tungl",
    # j for jarðnánd, the Moon nearest the Earth (jörðu in the legend)
    "makeup_mark_near": "j",
    "makeup_key_near": "tungl næst jörðu",
    "makeup_key_far": "lengst í norðri, suðri",
    "makeup_key_equator": "yfir miðbaug",
}


SUNSHINE = {
    "today": "í dag",
    "in_day": "eftir {n} dag",
    "in_days": "eftir {n} daga",
    "day_ago": "fyrir {n} degi",
    "days_ago": "fyrir {n} dögum",
    "sky_night": "nótt",
    "sky_astronomical": "stjörnufræðileg ljósaskipti",
    "sky_nautical": "siglingaljósaskipti",
    "sky_civil": "borgaraleg ljósaskipti",
    "sky_day": "dagur",
    "midnight_sun": "miðnætursól",
    "polar_night": "heimskautanótt",
    "solar_noon": "sólarhádegi",
    "sunrise": "sólarupprás",
    "sunset": "sólsetur",
}


HOURS = {"night": "nótt", "in_time": "eftir {dur}", "koku": "1 koku", "fast": "fasta",
         "midnight": "miðnætti", "iftar": "iftar",
         "candles": "kerti", "candle_lighting": "kertatendrun"}


# The Edo hours: the bell's count, then the time of day it struck in, as
# the kanji have it; the full name adds the animal's hour, by the names
# of Vísindavefurinn's table of the Chinese cycle
EDO_HOURS = {
    "ake_mutsu": "sex í dögun",
    "ake_mutsu_full": "sex í dögun, stund hérans",
    "asa_itsutsu": "fimm að morgni",
    "asa_itsutsu_full": "fimm að morgni, stund drekans",
    "asa_yotsu": "fjögur að morgni",
    "asa_yotsu_full": "fjögur að morgni, stund snáksins",
    "hiru_kokonotsu": "níu um hádegi",
    "hiru_kokonotsu_full": "níu um hádegi, stund hestsins",
    "hiru_yatsu": "átta að degi",
    "hiru_yatsu_full": "átta að degi, stund geitarinnar",
    "yuu_nanatsu": "sjö að kvöldi",
    "yuu_nanatsu_full": "sjö að kvöldi, stund apans",
    "kure_mutsu": "sex í rökkri",
    "kure_mutsu_full": "sex í rökkri, stund hanans",
    "yoru_itsutsu": "fimm að nóttu",
    "yoru_itsutsu_full": "fimm að nóttu, stund hundsins",
    "yoru_yotsu": "fjögur að nóttu",
    "yoru_yotsu_full": "fjögur að nóttu, stund galtarins",
    "yoru_kokonotsu": "níu um miðnætti",
    "yoru_kokonotsu_full": "níu um miðnætti, stund rottunnar",
    "yoru_yatsu": "átta að nóttu",
    "yoru_yatsu_full": "átta að nóttu, stund uxans",
    "akatsuki_nanatsu": "sjö í dagrenningu",
    "akatsuki_nanatsu_full": "sjö í dagrenningu, stund tígursins",
}


MOON = {
    "illuminated": "{pct}% upplýst",
    "age": "dagur {age} af {total}",
    "lunar_age": "tunglaldur {age} d",
    "up_now": "Á lofti núna",
    "above_horizon": "{alt}° yfir sjóndeildarhring",
    "below_horizon": "Undir sjóndeildarhring",
    "moonrise": "Tunglris",
    "moonset": "Tunglsetur",
    "in_days": "eftir {days} d",
    "begins_at_sunset": "hefst við sólsetur",
    "in_time": "eftir {dur}",
    "year_day": "Dagur {n} af {total}",
    "week_of_summer": "{n}. vika sumars",
    "week_of_winter": "{n}. vika vetrar",
    "light_of_moon": "vaxandi tungl",
    "dark_of_moon": "minnkandi tungl",
    "good_for": "Gott fyrir {things}",
    "hold_off": "Bíddu með {things}",
    "light_good": "sáningu ofanjarðarplantna, ágræðslu, umplöntun",
    "light_hold": "rótargrænmeti",
    "dark_good": "rótargrænmeti, klippingu, illgresishreinsun",
    "dark_hold": "sáningu ofanjarðarplantna",
    "solunar_major": "Solunar aðaltími",
    "solunar_minor": "aukatími",
    "spring_equinox": "Vorjafndægur",
    "summer_solstice": "Sumarsólstöður",
    "autumn_equinox": "Haustjafndægur",
    "winter_solstice": "Vetrarsólstöður",
    # "15. dagur 8. mánaðar"; the leap month takes the number of the month
    # before it
    "lunar_date": "{day}. dagur {month}. mánaðar",
    "lunar_date_leap": "{day}. dagur {month}. hlaupmánaðar",
    "lunar_month_start": "{month}. m.",
    # {month} may be "8/8", which takes no ordinal stop, so the number
    # follows the noun
    "thai_month": "mánuður {month}",
    "thai_waxing": "{month} · {day}. dagur vaxandi tungls",
    "thai_waning": "{month} · {day}. dagur minnkandi tungls",
    # ZODIAC holds the animals in the genitive with the article: "Ár
    # hestsins", as RÚV and Vísindavefurinn write it
    "animal_year": "Ár {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra í dag",
    # Icelandic sources write AH after the year (Vísindavefurinn,
    # is.wikipedia)
    "hijri_date": "{day}. {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day}. {month} {year}",
    "rosh_chodesh": "Rosh Chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "Kínverskt",
    "japanese": "Japanskt",
    "korean": "Kóreskt",
    "vietnamese": "Víetnamskt",
    "thai": "Taílenskt",
    "hawaiian": "Havaískt",
    "samoan": "Samóskt",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Íslamskt",
    "hebrew": "Hebreskt",
    "icelandic": "Íslenskt",
    "almanac": "Old Farmer's Almanac",
    "none": "ekkert",
}


# No Icelandic source names the terms; they keep the pinyin, as Icelandic
# writes Qingming, but for the equinoxes and solstices, which have their
# Icelandic names, as the panel names them beside
SOLAR_TERMS = {
    "spring_equinox": "Vorjafndægur",
    "clear_and_bright": "Qingming",
    "grain_rain": "Guyu",
    "start_of_summer": "Lixia",
    "grain_buds": "Xiaoman",
    "grain_in_ear": "Mangzhong",
    "summer_solstice": "Sumarsólstöður",
    "minor_heat": "Xiaoshu",
    "major_heat": "Dashu",
    "start_of_autumn": "Liqiu",
    "end_of_heat": "Chushu",
    "white_dew": "Bailu",
    "autumn_equinox": "Haustjafndægur",
    "cold_dew": "Hanlu",
    "frosts_descent": "Shuangjiang",
    "start_of_winter": "Lidong",
    "minor_snow": "Xiaoxue",
    "major_snow": "Daxue",
    "winter_solstice": "Vetrarsólstöður",
    "minor_cold": "Xiaohan",
    "major_cold": "Dahan",
    "start_of_spring": "Lichun",
    "rain_water": "Yushui",
    "awakening_of_insects": "Jingzhe",
}


# Kínverska nýárið as RÚV and mbl write it; the others as is.wikipedia
# names them (Drekabátahátíðin, Miðhausthátíðin, luktahátíðin).  The
# rest have no Icelandic names and keep their own, Chongyang in pinyin.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Kínverska nýárið",
    "lantern_festival": "Luktahátíðin",
    "dragon_boat": "Drekabátahátíðin",
    "qixi": "Qixi",
    "mid_autumn": "Miðhausthátíðin",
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
    "tet_trung_thu": "Miðhausthátíðin",
    "kitchen_gods": "Ông Táo về trời",
}


# Vesak as is.wikipedia names it; the others have no Icelandic names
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
    "source": "Heimild: {site}",
}


# In the genitive with the article, for animal_year: "Ár hestsins".
# Vísindavefurinn's table of the cycle, by a sinologist (is.wikipedia's
# Kínverska tímatalið has naut, kanína, slanga and svín instead).
ZODIAC = {
    "rat": "rottunnar",
    "ox": "uxans",
    "tiger": "tígursins",
    "rabbit": "hérans",
    "dragon": "drekans",
    "snake": "snáksins",
    "horse": "hestsins",
    "goat": "geitarinnar",
    "monkey": "apans",
    "rooster": "hanans",
    "dog": "hundsins",
    "pig": "galtarins",
}


# Icelandic sources keep the romanisation (Vísindavefurinn's
# Hijri-tímatalið)
HIJRI_MONTHS = {
    "muharram": "Muharram",
    "safar": "Safar",
    "rabi_al_awwal": "Rabiʻ al-Awwal",
    "rabi_al_thani": "Rabiʻ al-Thani",
    "jumada_al_ula": "Jumada al-Ula",
    "jumada_al_thani": "Jumada al-Thani",
    "rajab": "Rajab",
    "shaban": "Shaʻban",
    "ramadan": "Ramadan",
    "shawwal": "Shawwal",
    "dhu_al_qadah": "Dhu al-Qaʻdah",
    "dhu_al_hijjah": "Dhu al-Hijjah",
}


# Nýár múslima as is.wikipedia has it, Ramadan hefst and Arafah-dagurinn
# as islam.is writes them; the rest as is.wikipedia and Vísindavefurinn
# write them
HIJRI_OBSERVANCES = {
    "new_year": "Nýár múslima",
    "ashura": "Ashura",
    "mawlid": "Mawlid",
    "ramadan": "Ramadan hefst",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Eid al-Fitr",
    "arafah": "Arafah-dagurinn",
    "eid_adha": "Eid al-Adha",
}


# Nowruz as is.wikipedia writes it; the others have no Icelandic names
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
    "sun": "Sólin", "moon": "Tunglið",
    "mercury": "Merkúríus", "venus": "Venus", "mars": "Mars",
    "jupiter": "Júpíter", "saturn": "Satúrnus", "uranus": "Úranus",
    "neptune": "Neptúnus",
    "facing": "í {dir}",
    "field_of_view": "{deg}° breitt",
    "overhead": "í hvirfilpunkti",
    "planets_none": "engar reikistjörnur á lofti",
    "star": "stjarna",
    # The number leads, with the international unit after it: "4,3 mag"
    "magnitude": "{mag} mag",
    "search_prompt": "heiti eða skrárnúmer",
    "search_none": "ekkert með þessu nafni",
    "rises_at": "{name} rís kl. {time} í {dir}",
    "never_rises": "{name} rís aldrei héðan",
    "search_jump": "enter aftur til að fara á þá stund",
    "tradition": "hefð",
}


SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "Hvítrússnesk",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Kínversk",
    "chinese-modern": "Nútímakínversk",
    "hawaiian": "Havaísk",
    "indian": "Indversk vedísk",
    "japanese": "Japönsk tunglhús",
    "mandar": "Mandar",
    "maori": "Maórí",
    "mongolian": "Mongólsk",
    "norse": "Norræn",
    "romanian": "Rúmensk",
    "ruelle": "Ruelle",
    "sami": "Samísk",
    "siberian": "Síberísk",
    "tongan": "Tongversk",
    "tukano": "Tukano",
    "snt": "Vestræn (Sky & Telescope)",
    "rey": "Vestræn (H.A.Rey)",
}


# is.wikipedia's Hebreska almanakið, lower case as Icelandic writes the
# months and as the Bible (2007) writes these
HEBREW_MONTHS = {
    "nisan": "nisán",
    "iyar": "ijár",
    "sivan": "siván",
    "tammuz": "tammúz",
    "av": "ab",
    "elul": "elúl",
    "tishrei": "tisjré",
    "cheshvan": "hesjván",
    "kislev": "kislév",
    "tevet": "tebét",
    "shevat": "sjebát",
    "adar": "adár",
    "adar_2": "adár II",
    "adar_1": "adár I",
}


# The Bible's names where it has them (friðþægingardagurinn,
# laufskálahátíðin, púrím, viknahátíðin); the new year, Hanukkah and
# Pesach as RÚV and is.wikipedia write them, with "gyðinga" as they do,
# so that none reads as the Christian Easter or another festival of
# light.  The rest have no Icelandic names.
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Nýárshátíð gyðinga",
    "yom_kippur": "Friðþægingardagurinn",
    "sukkot": "Laufskálahátíðin",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simchat Torah",
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simchat Torah",
    "hanukkah": "Ljósahátíð gyðinga",
    "tu_bishvat": "Tu BiShvat",
    "purim": "Púrím",
    "pesach": "Páskahátíð gyðinga",
    "shavuot": "Viknahátíðin",
    "tisha_bav": "Tisha B'Av",
}


# The command line, in the computing words of the Icelandic Language
# Institute's Tölvuorðasafn (Íðorðabankinn): skipun, valkostur, útstöð,
# skel, skyndiminni, umhverfisbreyta, sjálfgefið, leturgerð, and the
# GNU translations' "Notkun".  A slot stands where it keeps its case:
# after a colon ("Tungumál stillt: {code}"), as the subject, in quotes,
# or after the noun that names it ("í möppunni {directory}").
CLI = {
    "or_two": "{first} eða {last}",
    "or_more": "{rest} eða {last}",

    "usage_description": ("linecast {version} — veður, sólarljós, tunglið, himinninn, sjávarföll, "
                          "ratsjá og kort í útstöðinni"),
    "section_commands": "skipanir",
    "section_settings": "stillingar (án gildis sýnir skipunin stillinguna, með gildi vistar hún það)",
    "section_housekeeping": "viðhald",
    "usage_epilog": ("Valkostur getur komið í stað stillingar í eina keyrslu: --location "
                     "\"Akureyri\" eða 41.88,-87.63, --lang is, --imperial, --24h. Keyrðu hvaða "
                     "skipun sem er með --help til að sjá valkosti hennar."),
    "moon_tonight": "{icon} {name}, {percent} upplýst",
    "blurb_weather": "Veðrið núna, hitaferill dagsins, spáin og viðvaranir",
    "blurb_sunshine": "Ferill sólar yfir himininn frá dögun til rökkurs, eða allt árið",
    "blurb_moon": "Tunglið eins og það lítur út í kvöld, ris þess og setur, og mánaðardagatal",
    "blurb_sky": "Stjörnur, reikistjörnur og Vetrarbrautin yfir þér, eins og þú myndir sjá þær",
    "blurb_tides": "Sjávarfallarit frá næstu stöð, eða úr hnattrænu líkani þar sem engin stöð er",
    "blurb_radar": "Veðurratsjá á korti, síðasta klukkustund og sú næsta",
    "blurb_maps": "Götukort, skyggt landslag og leiðir",
    "blurb_link": "Stuttar skipanir (weather, moon, …) við hlið linecast",
    "blurb_doctor": "Hvar skrár eru geymdar, hvað útstöðin styður, hvaða gagnaveitur svara",
    "blurb_completion": "Skrifta fyrir útfyllingu í bash, zsh, fish eða nushell",
    "blurb_location": "Fastur staður í stað þess sem IP-talan bendir til",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: eining vindhraða, óháð öðrum einingum",
    "blurb_clock": "12 eða 24 stunda klukka",
    "blurb_week": "{choices}: fyrsti dagur vikunnar í mánaðarsýn tunglsins",
    "blurb_dewpoint": ("{choices}: daggarmarkið sem dauf lína á bak við hitaferil "
                       "klukkustundaritsins"),
    "blurb_dates": "{choices}: tímatal dagsetninga (solar-hijri er sjálfgefið á persnesku)",
    "blurb_digits": ("latin (0-9) eða native: tölustafir talna (native, ۰-۹, er sjálfgefið á "
                     "persnesku)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: hefðbundna tímatalið sem tunglið fylgir",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong og sautján í viðbót, eða none: "
                      "hvers stjörnumerki himinninn sýnir"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili eða none: "
                    "stundirnar sem sunshine les daginn í"),

    # GNU's Icelandic words for its own help: "Notkun", "birta þessa
    # hjálp og hætta"
    "argparse_usage": "notkun: ",
    "argparse_options": "valkostir",
    "argparse_positionals": "stöðubundin viðföng",
    "argparse_error": "{prog}: villa: {message}",

    "help_flag": "birta þessa hjálp og hætta",
    "version_flag": "birta útgáfunúmer forritsins og hætta",
    "debug_flag": "birta greiningarupplýsingar á stderr",

    "view_epilog": "Í lifandi sýn birtir ? stýringarnar; Esc lokar hjálpinni.",
    "group_units_clock_language": "einingar, klukka og tungumál",
    "group_units_language": "einingar og tungumál",
    "group_clock_language": "klukka og tungumál",
    "group_language": "tungumál",
    "group_icons_colors": "táknmyndir og litir",
    "group_output": "úttak",
    "group_other": "annað",

    # Imperial units are the engilsaxneskar einingar: fahrenheit, mph and
    # inches are the United States', not Britain's alone
    "location_help": "staðsetning sem 'lat,lng' eða staðarheiti",
    "celsius_help": "hitastig í selsíusgráðum, óháð öðrum einingum",
    "fahrenheit_help": "hitastig í fahrenheitgráðum, óháð öðrum einingum",
    "kn_knots": "kn (hnútar)",
    "wind_units_help": ("{choices}\nVindhraði í þessari einingu, óháð öðrum einingum. "
                        "Sjálfgefið: mph með engilsaxneskum einingum; með metrakerfi m/s á þeim "
                        "tungumálum sem nota það í spám, annars km/h; 'linecast wind' vistar val"),
    "clock_24_help": "24 stunda klukka",
    "clock_12_help": "12 stunda klukka",
    "lang_help": ("{codes}; eða svæðisbundið afbrigði: {variants}\nTungumálið sem linecast "
                  "talar. Sjálfgefið: tungumál útstöðvarinnar; 'linecast language' vistar val"),
    "icons_help": ("Nerd Font-tákn, venjuleg emoji eða einfalt Unicode. Sjálfgefið: það sem "
                   "útstöðin getur birt; 'linecast icons' vistar val"),
    "classic_colors_help": "fast litaspjald í stað þess sem lagað er að litum útstöðvarinnar",
    "print_help": "prenta einu sinni, í stað lifandi sýnar",
    "width_help": "breidd í reitum eða hlutfalli af útstöðinni, t.d. 80 eða 50% (felur í sér --print)",
    "height_help": "hæð í reitum eða hlutfalli af útstöðinni, t.d. 24 eða 50% (felur í sér --print)",
    "oneline_help": "ein lína, fyrir stöðustiku eða kvaðningu",
    "prose_help": "prenta spána sem texta; kemur á eftir --oneline ef báðir eru notaðir",
    "json_help": "JSON-úttak fyrir forrit (felur í sér --print)",
    "search_help": "leita að staðsetningu og hætta",

    "zoom_invalid": "bjóst við gráðum yfir 0, fékk {value}",
    "dimension_invalid": "bjóst við jákvæðum fjölda reita eða hlutfalli (0 < % <= 100)",
    "wind_units_invalid": "bjóst við einu af: {choices}; fékk {value}",
    "flags_together": "{first} og {second} fara ekki saman",
    "size_flags_together": ("--width og --height ákvarða stærð sýnar; ekki er hægt að nota þá "
                            "með: {flags}"),
    "view_flag_refused_today": ("{flag} virkar ekki með {mode} ({flag} er sýn; {mode} lýsir "
                                "deginum í dag)"),
    "view_flag_refused_now": ("{flag} virkar ekki með {mode} ({flag} er sýn; {mode} lýsir "
                              "líðandi stund)"),

    "weather_metric_help": "metrakerfi: selsíus, km/h (m/s á þeim tungumálum sem nota það), mm",
    "weather_imperial_help": "engilsaxneskar einingar: fahrenheit, mph, tommur",
    "weather_temp_range_help": ("kvarði hitaritsins: dæmigert ár hér (climate), þessi spá ein "
                                "(forecast) eða -40 til 50°C (world). Sjálfgefið: auto, sem er "
                                "climate þegar glugginn er nógu hár fyrir það"),
    "weather_no_shading_help": "engin dags- og næturskygging á bak við klukkustundaritið",
    "weather_dewpoint_help": "daggarmarkið sem dauf lína á bak við hitaferil klukkustundaritsins",
    "weather_year_help": ("opna í árssýn: hámarkshiti, lágmarkshiti og úrkoma borin saman við "
                          "síðustu tíu ár (v flettir milli spár / mánaðar / árs)"),
    "weather_month_help": ("opna á klukkustundarhita þessa mánaðar (örvar fletta milli mánaða; m "
                           "skiptir milli hita / fráviks)"),
    "weather_month_departure_help": "opna á frávikum þessa mánaðar frá tíu ára klukkustundarmeðaltali",

    "tides_metric_help": "hæðir í metrum",
    "tides_imperial_help": "hæðir í fetum",
    "tides_location_help": ("finna næstu stöð við 'lat,lng' eða staðarheiti í stað staðsetningar "
                            "þinnar"),
    "tides_station_help": "auðkenni eða heiti stöðvar (hvaða gagnaveita sem er)",
    "tides_search_help": "leita að stöð og hætta; án leitarorðs það sama og --nearby",
    "tides_nearby_help": "lista næstu sjávarfallastöðvar og hætta",
    "tides_month_help": ("opna í mánaðarsýn: ein röð fyrir sjávarföll hvers dags (v flettir milli "
                         "sýna)"),
    "tides_year_help": ("opna í árssýn: spáð dagleg spönn og mæld útgildi, þar sem þau eru til; "
                        "krefst gagnaveitu sem spáir allt árið"),
    "tides_makeup_help": ("opna á því sem knýr sjávarföllin: orsakir þeirra yfir mánuðinn, árið og "
                          "langa hringrás tunglsins; krefst gagnaveitu sem spáir allt árið"),

    "sunshine_no_text_help": "fela aukatexta en halda staðsetningu og klukku (t víxlar)",
    "sunshine_year_help": ("opna í árssýn: hver dagur ársins sem súla af dags- og næturhimni (v "
                           "skiptir milli sýna)"),
    "sunshine_dst_help": ("sýna klukkubreytingar sem þrep í árssýn, hvern dag í eigin UTC-hliðrun "
                          "(sjálfgefið: hliðrun dagsins í dag allt árið)"),
    "sunshine_hours_help": ("{choices}\nLes daginn í stundum tiltekinnar hefðar. Bænatímar eftir "
                            "nafngreindri reikniaðferð eða skóla, t.d. islamic-mwl, eru taldir upp "
                            "í 'linecast hours --help'. Sjálfgefið: stundir tungumálsins, ef "
                            "einhverjar; 'linecast hours' vistar val"),

    "moon_no_text_help": "fela texta skífusýnar (t víxlar; dagatal óbreytt)",
    "moon_month_help": ("opna í mánaðarsýn: dagatal með kvartilaskiptum mánaðarins (v skiptir "
                        "milli sýna)"),
    "moon_calendar_help": ("{choices}\nBætir við hefðbundnu tímatali og hátíðum þess, eða Old "
                           "Farmer's Almanac. Sjálfgefið: tímatal tungumálsins, ef eitthvert; "
                           "'linecast calendar' vistar val"),
    "moon_week_start_help": ("dagurinn sem vikan hefst á í mánaðarsýn. Sjálfgefið: það sem dagatöl "
                             "lands þíns nota; 'linecast week' vistar val"),

    "sky_facing_help": ("í hvaða átt á að horfa: höfuðátt (N, NE, E, …) eða stefna í gráðum "
                        "(sjálfgefið: tunglið ef það er á lofti, annars björt reikistjarna, annars "
                        "suður)"),
    "sky_at_help": ("opna á fyrirbæri á himni eftir heiti eða skrárnúmeri (Vega, Júpíter, Óríon, "
                    "M31), með aðdrætti sem rammar það inn"),
    "sky_fov_help": ("hve margar gráður af himninum ná yfir skjáinn, 6 til 236 (sjálfgefið 110; "
                     "aðdráttur með + og - í lifandi sýn)"),
    "sky_culture_help": ("{choices}\nSýnir stjörnumerki og stjörnuheiti annarrar hefðar í stað "
                         "IAU; c flettir milli þeirra. Sjálfgefið: himinn tungumálsins, ef "
                         "einhver; 'linecast culture' vistar val"),

    "radar_metric_help": "metrakerfi: selsíus, km/h (m/s á þeim tungumálum sem nota það), kílómetrar",
    "radar_imperial_help": "engilsaxneskar einingar: fahrenheit, mph, mílur",
    "radar_zoom_help": "breiddargráður sem sjást frá efri til neðri brúnar (sjálfgefið 6)",
    "radar_theme_help": ("{choices}\nLitakvarðinn sem regn og snjór eru teiknuð í; t velur í "
                         "lifandi sýn. Sjálfgefið: terminal, kvarði gerður úr litaspjaldi "
                         "útstöðvarinnar"),
    "radar_layer_help": ("{choices}\nHvað kortið sýnir: regn og snjó úr ratsjá, eða skýjamynd úr "
                         "gervitunglum á klukkustundar fresti; S skiptir á milli. Sjálfgefið: "
                         "radar"),
    "radar_layers_help": ("{choices}\nTil viðbótar: hitinn sem litblær og vindurinn sem örvar; 1 "
                          "og 2 kveikja og slökkva á þeim. Sjálfgefið: hvorugt"),
    "radar_source_help": ("librewxr, rainviewer eða iem (NEXRAD, aðeins Bandaríkin): ein "
                          "uppspretta myndanna, í stað þeirrar sem valin er fyrir staðinn, til að "
                          "bera saman það sem hver sýnir"),

    "maps_metric_help": "metrakerfi: kílómetrar og metrar",
    "maps_imperial_help": "engilsaxneskar einingar: mílur og fet",
    "maps_no_text_help": "fela haus og fót (t víxlar; f stýrir merkingum)",
    "maps_zoom_help": ("breiddargráður sem sjást frá efri til neðri brúnar (sjálfgefið 0.05 í "
                       "götukorti, 4 í landslagi)"),
    "maps_view_help": ("götukort, landslag eða now: landslagshnöttur með dagsbirtu og skýjum sem "
                       "snýst hægt, án texta og merkinga (t, f, bilslá víxla). Sjálfgefið: street"),
    "maps_to_help": "leið frá upphafsstað til staðar eða 'lat,lng'",
    "maps_from_help": "leið frá stað eða 'lat,lng' (sjálfgefið: staðsetning þín)",
    "maps_profile_help": "{choices}: ferðamáti á leiðinni (sjálfgefið car)",

    "completion_description": ("Prenta skriftu fyrir sjálfvirka útfyllingu í skelinni, sem nær yfir "
                               "allar skipanir, valkosti og stuttu nöfnin"),
    "completion_epilog": ("Bash og zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: vistaðu skriftuna í "
                          "~/.config/nushell/completions og sæktu hana með `use` í config.nu; "
                          "hún nær yfir þau stuttu nöfn sem `linecast link` hefur búið til fram að "
                          "því."),
    "completion_shell_help": "bash, zsh, fish eða nu (nushell)",
    "completion_unknown_shell": "linecast completion: óþekkt skel '{shell}'",
    "completion_shells": "Bjóst við einu af: {shells}",

    "link_description": "Búa til (eða fjarlægja) stuttu skipanirnar sem tengla í linecast",
    "link_dir_help": "hvar tenglarnir eiga að vera (sjálfgefið: við hlið linecast)",
    "link_remove_help": "fjarlægja tenglana sem þessi skipun bjó til",
    "link_in": "í möppunni {directory}:",
    "link_linked": "{name}: tengt við linecast",
    "link_copied": "{name}: afrit af linecast",
    "link_kept": "þegar tengt: {names}",
    "link_refused": ("{name}: eitthvað annað er sett upp hér, látið óhreyft (notaðu frekar alias "
                     "{name}='linecast {name}')"),
    "link_not_on_path": "Mappan {directory} er ekki í PATH hjá þér.",
    "link_removed": "fjarlægt: {names}",
    "link_none_removed": "ekkert að fjarlægja",
    "link_not_ours": "{name}: ekki tengill í linecast, látið óhreyft",
    "link_no_binary": ("linecast link þarf uppsett linecast-forritið; keyrðu það sem `linecast "
                       "link`, ekki í gegnum python -m."),
    "link_not_a_directory": "{directory} er ekki mappa.",
    "link_cannot_write": ("Ekki er hægt að skrifa í möppuna {directory}: {reason}. --dir setur "
                          "tenglana í eigin möppu sem er í PATH, t.d. ~/.local/bin."),

    "unknown_command": "linecast: óþekkt skipun '{command}'",
    "did_you_mean": "Áttirðu við '{command}'?",
    "run_help": "Keyrðu 'linecast --help' til að sjá notkun.",
    "place_not_found": "Engir staðir fundust fyrir „{query}“.",
    "place_off_planet": ("„{query}“ er ekki á jörðinni: breiddargráða er frá -90 til 90 og "
                         "lengdargráða frá -180 til 180."),
    "search_failed": "Leit mistókst: {error}",
    "location_unknown": "Ekki tókst að ákvarða staðsetningu.",
    "weather_unavailable": "Ekki tókst að sækja veðurgögn.",
    "search_usage_flag": "Notkun: {prog} --location LAT,LNG",
    "search_usage_or": "   eða: linecast location set LAT,LNG",
    "search_usage": "Notkun: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: ógildur ferðamáti '{profile}' — veldu eitt af: {choices}",
    "maps_geocoder_unreachable": "maps: náði ekki sambandi við staðarleit fyrir {flag}",
    "radar_unknown_theme": "Óþekkt ratsjárþema „{theme}“. Þemu: {themes}.",
    "radar_unknown_layers": "Óþekkt ratsjárlag í „{layers}“. Lög: temp, wind.",
    "radar_unknown_layer": "Óþekkt ratsjárlag. Lög: radar, satellite.",
    "radar_unknown_source": "Óþekkt uppspretta ratsjár. Uppsprettur: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "ekki átt: {text}",
    "sky_not_found": "ekkert á himninum heitir {name}",
    # "eiga við" wants the accusative (Sólina), so the name is quoted
    "sky_not_found_near": "ekkert á himninum heitir {name}; áttirðu við '{near}'?",
    "tides_no_station_matching": ("Engar stöðvar fundust fyrir „{query}“. Prófaðu `linecast tides "
                                  "--nearby` til að lista næstu stöðvar."),
    "tides_location_unknown": "Ekki tókst að ákvarða staðsetningu til að finna sjávarfallastöð.",
    "tides_no_station": ("Engin sjávarfallastöð innan 100 sjómílna, og hnattræna "
                         "sjávarfallalíkanið nær ekki hingað (inni í landi?)."),
    "tides_no_station_try": ("Prófaðu `linecast tides --nearby` til að lista næstu stöðvar, eða "
                             "`linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Fyrir fleiri stöðvar: stilltu LINECAST_TIDECHECK_KEY (ókeypis á "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} er ekki í boði á stöðinni {station}: þessi gagnaveita spáir "
                               "ekki allt árið; prófaðu --month"),
    "tides_nearest": "Næstu sjávarfallastöðvar:",
    "tides_more_stations": "... og {n} í viðbót",
    "tides_station_hint": "Notaðu `linecast tides --station <id or name>` til að skoða eina.",
    # The participle agrees with the count: "21 af 50 beiðnum notuð"
    "tidecheck_used": "TideCheck: {used} af {limit} ókeypis beiðnum notaðar í dag (UTC)",
    "tidecheck_used_one": "TideCheck: {used} af {limit} ókeypis beiðnum notuð í dag (UTC)",
    "tidecheck_spent": ("TideCheck: allar {limit} ókeypis beiðnir dagsins notaðar (UTC); aðeins "
                        "niðurstöður úr skyndiminni þar til kvótinn endurnýjast"),
    "tidecheck_sent": "TideCheck: {used} beiðnir sendar í dag (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} beiðni send í dag (UTC)",

    "doctor_description": ("Sýna hvar linecast geymir skrár sínar, hvað það sér af útstöðinni og "
                           "hvaða gagnaveitur svara"),
    "doctor_offline_help": "sleppa því að prófa gagnaveitur",
    "doctor_json_help": "sama skýrsla sem einn JSON-hlutur, fyrir villuskýrslur",

    "setting_fixed": "vistað",
    "setting_overridden": "{source} hnekkir vistuðu stillingunni ({saved}).",
    "setting_run_to_fix": "Keyrðu {commands} til að festa stillinguna.",
    "setting_run_to_fix_one": "Keyrðu {commands} til að festa eitt þeirra.",
    "setting_run_auto_default": "Keyrðu '{command}' til að fara aftur í sjálfgefið.",
    "setting_run_auto_again": "Keyrðu '{command}' til að fylgja tungumálinu aftur.",
    "setting_run_auto_instead": "Keyrðu '{command}' til að fylgja tungumálinu í staðinn.",
    "setting_help_show": "sýna núverandi {name}-stillingu (sjálfgefið)",
    "setting_help_auto_language": "hreinsa vistuðu stillinguna og fylgja tungumálinu",
    "config_unsaved": "Ekki tókst að vista stillingar í {path}: {reason}",
    "config_unreadable": ("ekki tókst að lesa skrána ({error}); lagaðu hana eða fjarlægðu og "
                          "reyndu svo aftur"),
    "config_not_object": ("skráin inniheldur ekki JSON-hlut; lagaðu hana eða fjarlægðu og reyndu "
                          "svo aftur"),

    "location_description": "Sýna eða stilla fasta staðsetningu sem gengur framar IP-staðsetningu",
    "location_help_set": "vista fasta staðsetningu",
    "location_help_place": "staðarheiti eða 'lat,lng'",
    "location_help_auto": "hreinsa fasta staðsetningu og nota IP-staðsetningu",
    "location_help_search": "lista staði sem passa við leit",
    "location_help_query": "hluti af staðarheiti",
    "location_auto_tag": "auto (IP-staðsetning)",
    "location_run_auto": "Keyrðu 'linecast location auto' til að fara aftur í IP-staðsetningu.",
    "location_set": "Staðsetning stillt: {label} ({latlng})",
    "location_auto": "Staðsetning stillt: auto (IP-staðsetning)",

    "language_description": "Sýna eða stilla tungumálið sem linecast talar",
    "language_help_action": ("sýna núverandi tungumál (sjálfgefið), vista tungumálskóða eða auto "
                             "til að fylgja tungumáli útstöðvarinnar"),
    "language_epilog": ("Tungumál: {codes}; svæðisbundin afbrigði: {variants}. Heiti staðfærslu "
                        "(locale) virkar líka (zh-TW er zh-Hant, pt_BR er pt), og öðrum tveggja "
                        "stafa kóða er haldið fyrir þær gagnaveitur sem birta efni á því máli (til "
                        "dæmis viðvaranir á Indlandi), en annað er á ensku."),
    "language_invalid": "'{value}' er ekki tungumálskóði; veldu eitt af: {codes}",
    "language_unspoken": "ekki mál sem linecast talar, svo enska nema þar sem gagnaveita býður það",
    "language_default": "sjálfgefið",
    "language_pick": "Keyrðu 'linecast language <code>' til að velja eitt af:",
    "language_variants": "eða svæðisbundið afbrigði:",
    "language_run_auto": "Keyrðu 'linecast language auto' til að fylgja tungumáli útstöðvarinnar.",
    "language_set": "Tungumál stillt: {code} ({name})",
    "language_auto_locale": "Tungumál stillt: auto ({code} {name}, úr {source})",
    "language_auto_english": "Tungumál stillt: auto (enska)",

    "units_description": "Sýna eða stilla mælieiningar",
    "units_help_metric": "selsíus, km/h (m/s á sumum tungumálum), mm og metrar alls staðar",
    "units_help_imperial": "fahrenheit, mph, tommur og fet alls staðar",
    "units_help_auto": "hreinsa vistaðar einingar og nota einingar lands þíns",
    "units_auto_unknown": "auto: land óþekkt, svo metric",
    "units_set_metric": "Einingar stilltar: metric (selsíus, km/h eða m/s, mm, metrar)",
    "units_set_imperial": "Einingar stilltar: imperial (fahrenheit, mph, tommur, fet)",
    "units_auto": "Einingar stilltar: auto (metrakerfi; engilsaxneskar í Bandaríkjunum)",

    "wind_description": "Sýna eða stilla einingu vindhraða í veðri og ratsjá",
    "wind_help_kmh": "kílómetrar á klukkustund, óháð öðrum einingum",
    "wind_help_ms": "metrar á sekúndu, óháð öðrum einingum",
    "wind_help_mph": "mílur á klukkustund, óháð öðrum einingum",
    "wind_help_kn": "hnútar, óháð öðrum einingum",
    "wind_help_auto": "hreinsa vistaða vindeiningu og fylgja einingum og tungumáli",
    "wind_auto_tag": "auto: einingar {units}, tungumál {code}",
    "wind_set": "Eining vindhraða stillt: {unit}",
    "wind_auto": "Eining vindhraða stillt: auto (fylgir einingum og tungumáli)",

    "clock_description": "Sýna eða stilla klukkusnið (12 eða 24 stunda)",
    "clock_help_12": "12 stunda klukka alls staðar",
    "clock_help_24": "24 stunda klukka alls staðar",
    "clock_help_auto": "hreinsa vistaða klukku og nota snið lands þíns",
    "clock_value": "{n} stunda",
    "clock_auto_unknown": "auto: land óþekkt, svo 24 stunda",
    "clock_set": "Klukka stillt: {n} stunda",
    "clock_auto": "Klukka stillt: auto (fylgir landinu)",

    "week_description": "Sýna eða stilla fyrsta dag vikunnar í mánaðarsýn tunglsins",
    "week_help_monday": "vikan hefst á mánudegi alls staðar",
    "week_help_sunday": "vikan hefst á sunnudegi alls staðar",
    "week_help_saturday": "vikan hefst á laugardegi alls staðar",
    "week_help_auto": "hreinsa vistaða viku og nota venju lands þíns",
    "week_auto_unknown": "auto: land óþekkt, svo monday",
    "week_set": "Fyrsti dagur vikunnar stilltur: {week}",
    "week_auto": "Fyrsti dagur vikunnar stilltur: auto (fylgir landinu)",

    "dewpoint_description": "Sýna eða stilla hvort daggarmarkslína er á klukkustundaritinu",
    "dewpoint_help_off": "engin daggarmarkslína á klukkustundaritinu",
    "dewpoint_help_on": "daggarmarkið sem dauf lína á bak við hitaferil klukkustundaritsins",
    "dewpoint_help_auto": "hreinsa vistaða stillingu (sjálfgefið off)",
    "dewpoint_set": "Daggarmarkslína stillt: {value}",
    "dewpoint_auto": "Daggarmarkslína stillt: auto (sjálfgefið off)",

    "dates_description": "Sýna eða stilla tímatalið sem dagsetningar eru ritaðar í",
    "dates_help_gregorian": "gregorískar dagsetningar á öllum tungumálum",
    "dates_help_solar_hijri": ("dagsetningar íranska sólartímatalsins, opinbers tímatals Írans, á "
                               "öllum tungumálum"),
    "dates_auto_tag": "auto: solar-hijri með --lang fa, annars gregorian",
    "dates_set": "Tímatal dagsetninga stillt: {choice}, á öllum tungumálum",
    "dates_auto": "Tímatal dagsetninga stillt: auto (solar-hijri með --lang fa, annars gregorian)",

    "digits_description": "Sýna eða stilla tölustafina sem tölur eru ritaðar með",
    "digits_help_latin": "0-9 á öllum tungumálum",
    "digits_help_native": ("eigin tölustafir tungumálsins (persneskir ۰-۹ á persnesku); tungumál "
                           "án eigin tölustafa breytast ekki"),
    "digits_auto_tag": "auto: eigin tölustafir tungumálsins þar sem þeir eru til, annars 0-9",
    "digits_set_latin": "Tölustafir stilltir: 0-9 á öllum tungumálum",
    "digits_set_native": "Tölustafir stilltir: eigin tölustafir hvers tungumáls, þar sem þeir eru til",
    "digits_auto": ("Tölustafir stilltir: auto (eigin tölustafir tungumálsins þar sem þeir eru til, "
                    "annars 0-9)"),

    "icons_description": "Sýna eða stilla táknmyndasett",
    "icons_help_nerd": "Nerd Font-tákn alls staðar (leturgerðin þín þarf að vera Nerd Font)",
    "icons_help_emoji": "venjuleg emoji alls staðar",
    "icons_help_plain": "einfalt Unicode alls staðar",
    "icons_help_auto": "hreinsa vistaðar táknmyndir og greina þær af útstöðinni",
    "icons_detected": "Greint af útstöðinni; úttak í pípu er alltaf plain.",
    "icons_set_nerd": "Táknmyndir stilltar: nerd (Nerd Font-tákn)",
    "icons_set_emoji": "Táknmyndir stilltar: emoji (venjuleg emoji)",
    "icons_set_plain": "Táknmyndir stilltar: plain (einfalt Unicode)",
    "icons_auto": "Táknmyndir stilltar: auto (greint af útstöðinni)",

    # The calendars' own names open their lines and stay as they are;
    # the American territories go by is.wikipedia's names (Bandaríska
    # Samóa, Gvam, Norður-Maríanaeyjar), and the old Icelandic months
    # take their cases as Icelandic words
    "calendar_description": "Sýna eða stilla hefðbundna tímatalið sem tunglið fylgir",
    "calendar_help_chinese": "农历 — mánuðir frá nýju tungli á UTC+8",
    "calendar_help_japanese": "旧暦 — sömu reglur á UTC+9",
    "calendar_help_korean": "음력 — sömu reglur á UTC+9",
    "calendar_help_vietnamese": "âm lịch — sömu reglur á UTC+7",
    "calendar_help_thai": "จันทรคติไทย — Suriyayart-reikningurinn, með วันพระ og hátíðum",
    "calendar_help_hawaiian": "Kaulana Mahina — nætur taldar frá fyrstu sýnilegu sigð yfir Hawaiʻi",
    "calendar_help_samoan": ("Bandaríska Samóa — nætur taldar frá fyrstu sýnilegu sigð yfir Pago "
                             "Pago"),
    "calendar_help_chamorro": "Gvam — nætur taldar frá fyrstu sýnilegu sigð yfir Hagåtña",
    "calendar_help_refaluwasch": "Norður-Maríanaeyjar — sömu nætur, nöfn á CHamoru og Refaluwasch saman",
    "calendar_help_islamic": ("Umm al-Qura — Hijri-dagsetningin eftir opinberri reglu Sádi-Arabíu, "
                              "með Ramadan, Eid-hátíðunum og öðrum hátíðisdögum"),
    "calendar_help_hebrew": ("hebreskt tímatal — dagsetningin eftir föstu tímatali, með nýárshátíð "
                             "og páskahátíð gyðinga og öðrum hátíðum"),
    "calendar_help_icelandic": ("Misseristal — vikur sumars og vetrar í gamla íslenska tímatalinu, "
                                "mánuðirnir frá Hörpu til Einmánaðar, og nafngreindir dagar og "
                                "tungl"),
    "calendar_help_almanac": "Old Farmer's Almanac — garðyrkja eftir tunglinu og solunar-tímabil",
    "calendar_help_none": "engar tímatalslínur, óháð tungumáli",
    "calendar_help_auto": "hreinsa vistaða tímatalið og fylgja tungumálinu",
    "calendar_natural": ("--lang zh: chinese, ja: japanese, ko: korean, vi: vietnamese, th: thai, "
                         "fa, ar eða ur: islamic, he: hebrew, is: icelandic; annars none"),
    "calendar_set_none": "Slökkt á tímatali; tunglspjaldið sýnir aðeins kvartilalínurnar",
    "calendar_set_lunisolar": ("Tímatal stillt: {choice}; tunglið sýnir tungldagsetningu, "
                               "sólartímabil og næstu hátíð á öllum tungumálum"),
    "calendar_set_hawaiian": ("Tímatal stillt: {choice}; tunglið nefnir hverja nótt (pō mahina, "
                              "anahulu hennar og ráð) á öllum tungumálum"),
    "calendar_set_samoan": ("Tímatal stillt: {choice}; tunglið nefnir hverja nótt eftir "
                            "tungldagatali Bandarísku Samóa (Masina Fou … Masina Maunā) á öllum "
                            "tungumálum"),
    "calendar_set_chamorro": ("Tímatal stillt: {choice}; tunglið nefnir hverja nótt eftir "
                              "tungldagatali Gvam (Sinahen Håcha … Sinahi) á öllum tungumálum"),
    "calendar_set_refaluwasch": ("Tímatal stillt: {choice}; tunglið nefnir hverja nótt eftir "
                                 "tungldagatali Norður-Maríanaeyja, CHamoru-nafnið með "
                                 "Refaluwasch-nafninu við hlið, á öllum tungumálum"),
    "calendar_set_islamic": ("Tímatal stillt: {choice}; tunglið sýnir Hijri-dagsetninguna eftir "
                             "Umm al-Qura-tímatalinu, næsta mánuð og næsta hátíðisdag á öllum "
                             "tungumálum"),
    "calendar_set_hebrew": ("Tímatal stillt: {choice}; tunglið sýnir hebresku dagsetninguna, næsta "
                            "mánuð og næstu hátíð á öllum tungumálum"),
    "calendar_set_icelandic": ("Tímatal stillt: {choice}; tunglið sýnir viku sumars eða vetrar, "
                               "mánuðinn og nafngreinda daga og tungl gamla íslenska tímatalsins á "
                               "öllum tungumálum"),
    "calendar_set_thai": ("Tímatal stillt: {choice}; tunglið sýnir tungldagsetninguna, næsta "
                          "วันพระ og næstu hátíð á öllum tungumálum"),
    "calendar_set_almanac": ("Tímatal stillt: {choice}; tunglið sýnir garðyrkjureglu Old Farmer's "
                             "Almanac og solunar-tímabil dagsins á öllum tungumálum"),
    "calendar_auto": ("Tímatal stillt: auto (--lang zh: chinese, ja: japanese, ko: korean, vi: "
                      "vietnamese, th: thai, fa, ar eða ur: islamic, he: hebrew, is: icelandic; annars "
                      "none)"),

    # The zmanim's and the prayers' names stay as the English has them
    "hours_description": "Sýna eða stilla stundakerfið sem sunshine les daginn í",
    "hours_help_halachic": ("zmanim samkvæmt Gr\"a: frá sólarupprás til sólarlags í tólf hlutum, "
                            "með merkistundum dagsins"),
    "hours_help_halachic_mga": ("zmanim samkvæmt Magen Avraham: frá alot til tzeit, sjötíu og tvær "
                                "mínútur hvoru megin"),
    "hours_help_roman": "tólf horae að degi, fjórar vigiliae að nóttu",
    "hours_help_japanese": "不定時法 — sex koku að degi og sex að nóttu, eftir klukkum Edo-tímans",
    "hours_help_islamic": ("bænatímarnir, frá Fajr til Isha, eftir reikniaðferð landsins, og fastan "
                           "í Ramadan"),
    "hours_help_islamic_hanafi": "það sama, með Asr samkvæmt hanafí-skólanum",
    "hours_help_islamic_shafii": "það sama, með Asr samkvæmt shafi'í-skólanum",
    "hours_help_method": "reikniaðferð: {name}",
    "hours_help_swahili": ("svahílítími: saa 1 asubuhi klukkan sjö, saa 1 usiku klukkan sjö að "
                           "kvöldi"),
    "hours_help_none": "engar stundir, óháð tungumáli",
    "hours_help_auto": "hreinsa vistaðar stundir og fylgja tungumálinu",
    "hours_natural": "--lang sw: swahili, annars none",
    "hours_run_to_choose": "Keyrðu {commands} til að lesa daginn eftir einu þeirra.",
    "hours_run_auto": "Keyrðu '{command}' til að hreinsa stillinguna.",
    "hours_set_none": "Slökkt á stundum; sunshine heldur sig við borgaralegu klukkuna",
    "hours_set_halachic": ("Stundir stilltar: {choice}; sunshine les daginn í zmanim samkvæmt "
                           "Gr\"a: tólf stundir frá sólarupprás til sólarlags, og merkistundir "
                           "dagsins frá alot til tzeit"),
    "hours_set_halachic_mga": ("Stundir stilltar: {choice}; sunshine les daginn í zmanim samkvæmt "
                               "Magen Avraham: tólf stundir frá alot til tzeit, sjötíu og tvær "
                               "mínútur hvoru megin við sólina"),
    "hours_set_roman": ("Stundir stilltar: {choice}; sunshine les daginn í tólf horae dagsins og "
                        "fjórum vigiliae næturinnar"),
    "hours_set_japanese": ("Stundir stilltar: {choice}; sunshine les daginn í sex koku dags og "
                           "nætur, 明六つ til 暮六つ, eins og klukkur Edo-tímans slógu þær"),
    "hours_set_islamic": ("Stundir stilltar: {choice}; sunshine les daginn í bænatímum, frá Fajr "
                          "til Isha, eftir reikniaðferð landsins, og föstuna í Ramadan"),
    "hours_set_swahili": ("Stundir stilltar: {choice}; sunshine les daginn í svahílítíma: tólf "
                          "stundir frá sex að morgni og tólf frá sex að kvöldi, saa 1 asubuhi "
                          "klukkan sjö"),
    "hours_set_islamic_hanafi": ("Stundir stilltar: {choice}; sunshine les daginn í bænatímum, með "
                                 "seinni Asr-tíma hanafí-skólans"),
    "hours_set_islamic_shafii": ("Stundir stilltar: {choice}; sunshine les daginn í bænatímum, með "
                                 "Asr-tíma shafi'í-skólans, óháð landi"),
    "hours_set_method": ("Stundir stilltar: {choice}; sunshine les daginn í bænatímum, "
                         "reikniaðferð: {name}, óháð landi"),
    "hours_auto": "Stundir stilltar: auto (--lang sw: swahili, annars none)",

    "culture_description": ("Sýna eða stilla himinhefðina sem sky-skipunin teiknar: hvers "
                            "stjörnumerki og stjörnuheiti hún notar"),
    "culture_help_none": "himinn IAU, óháð tungumáli",
    "culture_help_auto": "hreinsa vistaða hefð og fylgja tungumálinu",
    "culture_natural": "--lang zh: chinese; annars himinn IAU",
    "culture_run_to_fix": ("Keyrðu 'linecast culture NAME' til að festa eina; 'linecast culture "
                           "--help' telur þær upp."),
    "culture_set_none": "Slökkt á hefð; himinninn heldur stjörnumerkjum og heitum IAU",
    # {title} is the culture's adjective ("Norræn"), set apart in
    # brackets so it agrees with nothing
    "culture_set": ("Hefð stillt: {choice} ({title}); himinninn teiknar stjörnumerki hennar og "
                    "stjörnuheiti á öllum tungumálum"),
    "culture_auto": "Hefð stillt: auto (--lang zh: chinese; annars himinn IAU)",
}


DOCTOR = {
    "paths": "slóðir",
    "terminal": "útstöð",
    "preferences": "stillingar",
    "environment": "umhverfi",
    "providers": "gagnaveitur",
    "version": "útgáfa",
    "platform": "kerfi",
    "install": "uppsetning",
    # The file, so it does not read as the stillingar section below
    "settings": "stillingaskrá",
    "cache": "skyndiminni",
    "map_tiles": "kortaflísar",
    "color": "litir",
    "size": "stærð",
    "icons": "tákn",
    # Tölvuorðasafn's word for a glyph
    "glyph_check": "stafbrigðapróf",
    "glyph_width": "stafbrigðabreidd",
    "theme": "þema",
    "right_to_left": "hægri til vinstri",
    "script_check": "leturpróf",
    "units": "einingar",
    "wind": "vindur",
    "clock": "klukka",
    "dewpoint": "daggarmark",
    "week": "vika",
    "dates": "dagsetningar",
    "digits": "tölustafir",
    "location": "staðsetning",
    "language": "tungumál",
    "calendar": "tímatal",
    "culture": "himinhefð",
    "hours": "stundir",
    "install_temporary": "tímabundin (get.sh); `pip install linecast` til að halda henni",
    "settings_exists": "til; {keys}",
    "settings_ignored": "{name} (hunsað)",
    "settings_no_keys": "engir lyklar",
    # "til" agrees with nothing, so it fits the stillingaskrá row and the
    # neuter skyndiminni row alike, as cache_exists does
    "not_created": "ekki til enn",
    "cache_exists": "til; {count} skrár, {size}",
    "cache_exists_one": "til; {count} skrá, {size}",
    "more_than": "yfir {count}",
    "cache_writable": "skrifanlegt",
    "cache_not_writable": "EKKI skrifanlegt ({reason})",
    "map_tiles_size": "{size} af því (hámark {cap}, hreinsað þegar maps ræsist)",
    "cache_legacy": "eldri staðsetningin; ~/Library/Caches/linecast tekur við þegar þessi er fjarlægð",
    "size_unknown": "óþekkt (ekki útstöð)",
    "unset": "ekki stillt",
    # Agrees with the row's "staðsetning"
    "set": "stillt",
    "not_tty": "stdout er ekki tty",
    "theme_classic": "fast litaspjald (--classic-colors)",
    "theme_probed": "litaspjald útstöðvarinnar (spurt)",
    "theme_not_tty": "fast litaspjald (ekki spurt: stdout er ekki tty)",
    "theme_no_answer": "fast litaspjald (útstöðin svaraði ekki fyrirspurninni)",
    "theme_tmux": "innan {name}; áframsending litaspjalds útstöðvar krefst tmux 3.6 eða nýrra",
    "icons_nerd": "nerd font (táknin fylgja þessari útstöð)",
    "icons_emoji": ("emoji (gagnvirk útstöð; keyrðu 'linecast icons nerd' ef leturgerðin þín er "
                    "Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout er ekki tty)",
    "icons_plain_console": ("plain (ekki er vitað hvort þessi útstöð teiknar emoji; 'linecast "
                            "icons' velur sett)"),
    "glyphs_measured": "svör þessarar útstöðvar sjálfrar",
    "glyphs_assumed": "áætlað; útstöðin svaraði ekki fyrirspurninni",
    "bidi_off": "ekki raðað (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("útstöðin (LINECAST_BIDI=terminal) raðar hverjum bút og tengir stafina, "
                          "þar sem linecast staðsetur þá"),
    "bidi_terminal_known": ("{terminal} raðar hverjum bút og tengir stafina, þar sem linecast "
                            "staðsetur þá"),
    "bidi_misplaces": ("{terminal} teiknar það sem fylgir texta frá hægri til vinstri of langt til "
                       "hægri, sem linecast getur ekki leiðrétt: notaðu aðra útstöð fyrir "
                       "persnesku, arabísku eða hebresku"),
    "bidi_reads_backwards": ("ef persneska, arabíska eða hebreska birtist öfug er tvíátta birting "
                             "útstöðvarinnar óvirk: stilltu LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast raðar og tengir stafina og biður útstöðina að teikna þá eins og "
                      "þeir eru sendir"),
    "bidi_tmux": ("innan tmux nær beiðnin aðeins til ytri útstöðvarinnar með 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "sjávarföll {units} ({source})",
    "location_auto": "auto (IP-staðsetning)",
    "nothing_set": "ekkert stillt",
    "providers_skipped": "sleppt (--offline)",
}
