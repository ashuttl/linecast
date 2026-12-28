"""Filipino.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

The language is Filipino as the Komisyon sa Wikang Filipino writes it
(Ortograpiyang Pambansa) and as the interfaces of large software name it.
The weather's words are PAGASA's, as its forecasts and the press print
them: maaliwalas, bahagyang maulap, maulap, makulimlim, ambon, ulan,
pag-ulan, pagkidlat-pagkulog, hamog, bugso ng hangin, damang init.
English loans stay where Filipino uses them (temperatura, radar, file,
cache, default), and snow, ice and frost take the words tl.wikipedia
uses (niyebe, yelo, nagyeyelo).  The command line follows the Filipino
interfaces of large software: the infinitive for an option (ipakita,
i-save), and Subukang muli for what the program asks of a person.  The
hour in a sentence is the 12-hour clock with the part of the day,
"alas-3 ng hapon", built in _timefmt.  Plurals take "mga" and nothing
bends after a number, so no count needs a form of its own.
"""


# What the Komisyon sa Wikang Filipino and the Filipino interfaces of
# large software call the language; CLDR's name for fil in itself
LANGUAGE_NAME = "Filipino"


SETTINGS = {
    # PAGASA and the press write the hour on the 12-hour clock with the
    # part of the day, "alas-3 ng hapon", which _timefmt builds
    "sentence_12h": True,
    # The equinoxes and solstices by their months, the names that hold in
    # either hemisphere (tl.wikipedia, "Solstisyo")
    "absolute_seasons": True,
}


# CLDR's abbreviations
DAY_NAMES = ["Lun", "Mar", "Miy", "Huw", "Biy", "Sab", "Lin"]


FULL_DAY_NAMES = ["Lunes", "Martes", "Miyerkules", "Huwebes", "Biyernes", "Sabado", "Linggo"]


MONTHS = ["Ene", "Peb", "Mar", "Abr", "May", "Hun",
          "Hul", "Ago", "Set", "Okt", "Nob", "Dis"]
FULL_MONTHS = ["Enero", "Pebrero", "Marso", "Abril", "Mayo", "Hunyo",
               "Hulyo", "Agosto", "Setyembre", "Oktubre", "Nobyembre", "Disyembre"]


# No Filipino source lists the Persian months, so they keep the customary
# transliteration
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


# Month before day, as CLDR and the press write a date: "Nob 29",
# "Nobyembre 29, 2026"
MONTH_DAY = "{month} {day}"


# The phases as Filipino calendars print them: bagong buwan (tl.wikipedia),
# unang and huling kapat, kabilugan ng buwan; gasuklay is tl.wikipedia's
# crescent
MOON_PHASES = ["Bagong buwan", "Lumalaking gasuklay", "Unang kapat", "Lumalaking buwan",
               "Kabilugan ng buwan", "Lumiliit na buwan", "Huling kapat", "Lumiliit na gasuklay"]


HELP = {
    "settings": "mga setting",
    "save_settings": "I-save ang mga pagbabago",
    "unsaved": "hindi naka-save",
    "saved": "naka-save",
    "settings_saved": "Na-save bilang default.",
    "hint_colors": "kulay",
    "hint_mode": "mode",
    "hint_view": "palitan ang view",
    "weather_views": "view: taya / buwanan / taunan",
    "month_colors": "temperatura / layo sa karaniwan",
    "history_refresh": "i-refresh ang kasaysayan bawat oras",
    "hint_help": "tulong",
    "key_wheel": "wheel",
    "key_space": "space",
    "key_hover": "hover",
    "key_click": "click",
    "key_drag": "drag",
    "key_enter": "enter",
    "forecast": "tingnan ang taya",
    "now": "bumalik sa ngayon",
    "alert": "basahin ang babala",
    "radar_hover": "basahin ang babala, temperatura, at hangin",
    "browser": "buksan ang babala sa browser",
    "refresh": "i-refresh ang taya",
    "time30": "ilipat ang oras nang 30 minuto",
    "time15": "ilipat ang oras nang 15 minuto",
    "year": "view: isang araw / buong taon",
    "bar_colors": "kulay ng mga bar",
    "sun_times": "oras ng pagsikat at paglubog ng araw",
    "turn_moon": "paikutin ang Buwan",
    "hide_text": "itago / ipakita ang teksto",
    "calendar": "view: disc / kalendaryo",
    "months": "lumipat nang isang buwan",
    "years": "lumipat nang isang taon",
    "days": "lumipat nang isang araw",
    "ends": "simula / dulo",
    "tide_views": "view: isang araw / buwanan / taunan / sanhi",
    "tide_views_no_year": "view: isang araw / buwanan",
    "tide_times": "ang tubig sa oras na iyon",
    "moon_times": "yugto at oras ng pagsikat / paglubog",
    "day": "buksan ang araw sa disc view",
    "look": "tumingin sa paligid",
    "target": "pumunta sa bagay; ulitin para sa pagsikat",
    "figures": "hugis / pangalan ng konstelasyon",
    "cultures": "tradisyon ng langit",
    "calendars": "mga tradisyonal na kalendaryo",
    "play_time": "patakbuhin ang oras: oras / araw / linggo bawat segundo",
    "compass": "humarap sa N, NE, E, SE, S, SW, W, NW",
    "zenith": "tumingin nang diretso sa itaas",
    "moon": "humarap sa Buwan kapag nasa langit",
    "frames": "isa-isang frame at i-pause",
    "play": "i-play / i-pause (bumabalik sa ngayon ang pause)",
    "temperature": "layer ng temperatura",
    "wind": "layer ng hangin",
    "alerts": "layer ng babala",
    "theme": "pumili ng tema",
    "satellite": "radar / satellite",
    "help_title": "mga key",
    "help_close": "esc isara",
    "help_pan": "ilipat",
    "help_hover": "kilalanin",
    "help_zoom": "zoom",
    "help_search": "hanapin",
    "help_keys": "listahang ito",
    "help_quit": "umalis",
}


WEATHER = {
    "month_temperature": "Temperatura bawat oras",
    "month_departure": "Layo sa karaniwang temperatura bawat oras ng {span}",
    "month_from_average": "{value} mula sa karaniwan",
    "month_at_average": "karaniwan",
    "month_estimate": "Kamakailang tantiya ng modelo",
    "month_repeat": "Umulit na oras sa orasan: katamtaman ng dalawang sukat",
    "month_small": "Kailangan ng view na ito ng hindi bababa sa {cols} kolum at {rows} hilera.",
    "month_loading": "Naglo-load ng kasaysayan bawat oras…",
    "month_unavailable": "Hindi available ang kasaysayan bawat oras.",
    "month_partial": "Hindi available ang ilang bahagi ng kasaysayan bawat oras.",
    "month_average": ("Karaniwan: parehong oras, mga petsang hindi lalayo nang pitong araw, sa "
                      "loob ng sampung taon."),
    "month_rows": ("Sa maiikling terminal, magkasama sa isang hilera ang dalawang araw; "
                   "binabasa ng hover ang dalawa."),
    "month_missing": ("Blangko ang mga nawawalang oras; kinukuha ang katamtaman ng mga oras na "
                      "umulit."),
    "month_extremes": ("Kanang kolum: pinakamababa at pinakamataas na sukat bawat oras sa bawat "
                       "hilera."),
    "today": "Ngayon",
    "today_short": "Ngayon",
    # {day} is a weekday or a date, and "noong" takes either
    "forecast_stale": "Galing noong {day} ang taya na ito; hindi makakuha ng mas bago.",
    "forecast_stale_at": ("Galing noong {day} ang taya na ito; hindi makakuha ng mas bago nang "
                          "{time}."),
    "forecast_fetching": "Kumukuha ng mas bagong taya…",
    "loading": "Naglo-load",
    "alerts_unavailable": "Hindi masuri ang mga babala.",
    "alerts_stale": "Mga babala hanggang {when}; hindi masuri kung may mas bago.",
    "retry_run": "Patakbuhin muli para subukang muli.",
    "retry_key": "Pindutin ang r para subukang muli.",
    "credit_forecast": "Datos ng panahon mula sa {source}",
    "credit_alerts": "Mga babala mula sa {source}",
    "credit_current": "Kasalukuyang lagay mula sa {source}",
    "credit_observed": "Naitala nang {time} sa {place}, {distance} ang layo",
    "metric_unit_sep": "",
    "precip_inch": "″",
    "feels": "dama",
    "wind": "Hangin",
    # PAGASA's bugso ng hangin
    "gusts": "bugso",
    # The Komisyon and PAGASA's word, tl.wikipedia's title
    "humidity": "Halumigmig",
    "chance": "{p} na tsansa",
    "chance_of": "{p} na tsansa ng {what}",
    "amount_between": "{amount} mula {a} hanggang {b}",
    "amount_all_day": "{amount} sa buong araw",
    "cloud": "Ulap {p}",
    "heaviest_around": "pinakamalakas bandang {time}",
    "dew_pt": "Punto ng hamog",
    "uv": "UV",
    "aqi": "AQI",
    "metric_unit_sep_prose": "\u00a0",
    "precip_inch_prose": "{n}\u00a0pulgada",
    "until": "hanggang {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line: "dahil sa", because of, and the feeling it makes
    "feels_humid": "Dahil sa alinsangan, mas mainit ang pakiramdam",
    "feels_sun": "Dahil sa sikat ng araw, mas mainit ang pakiramdam",
    "feels_wind": "Dahil sa hangin, mas presko ang pakiramdam",
    "feels_dry": "Dahil sa tuyong hangin, mas presko ang pakiramdam",
    "feels_wind_cold": "Dahil sa hangin, mas malamig ang pakiramdam",
    "feels_dry_cold": "Dahil sa tuyong hangin, mas malamig ang pakiramdam",
    # Comparative line.  The subject is the day's highest temperature,
    # PAGASA's "pinakamataas na temperatura", joined to the comparison by
    # "ay"; {ref_day} is kahapon or ngayong araw.  "Kapareho ng sa
    # kahapon" is "the same as yesterday's".
    "degrees": "{n}°",
    "same_temp": "halos kapareho ng sa {ref_day}",
    "bit_warmer": "bahagyang mas mataas kaysa {ref_day}",
    "bit_cooler": "bahagyang mas mababa kaysa {ref_day}",
    "warmer": "mas mataas kaysa {ref_day}",
    "cooler": "mas mababa kaysa {ref_day}",
    "much_warmer": "mas mataas nang malaki kaysa {ref_day}",
    "much_cooler": "mas mababa nang malaki kaysa {ref_day}",
    "warmer_by": "mas mataas nang {diff} kaysa {ref_day}",
    "cooler_by": "mas mababa nang {diff} kaysa {ref_day}",
    "today_subj": "Ang pinakamataas na temperatura ngayong araw",
    "tomorrow_subj": "Ang pinakamataas na temperatura bukas",
    "yesterday": "kahapon",
    "today_ref": "ngayong araw",
    "will_be": "{subject} ay {comparison}",
    "will_be_then": "Ang pinakamataas na temperatura ay {comparison}",
    "high_up_to": "Aabot sa {temp} ang temperatura {time}",
    "high_only_up_to": "Aabot lang sa {temp} ang temperatura {time}",
    "highs_warmer": "Mas iinit {day}",
    "highs_cooler": "Mas lalamig {day}",
    # A sharp change is the temperature's, rising or falling a lot, so that
    # Fairbanks warming from −25° is not "iinit nang husto", turning hot
    "highs_much_warmer": "Tataas nang malaki ang temperatura {day}",
    "highs_much_cooler": "Bababa nang malaki ang temperatura {day}",
    "highs_then_cooler": "{change}, at pagkatapos ay muling lalamig {then}",
    "highs_then_warmer": "{change}, at pagkatapos ay muling iinit {then}",
    # Precipitation line.  Nothing agrees with what falls: the noun takes
    # "ang" as the subject of the verb ("Titigil ang ulan"), "ng" after
    # "magkaroon" (to have), and stands bare after "may" (there is) and
    # "magiging" (will become).  What may fall is PAGASA's "posibleng" and
    # "malamang na"; a turn is "magiging", one that is only heavier is
    # "lalakas", the same rain harder.
    "ending": "Titigil ang {desc} {time}",
    "continuing": "Magpapatuloy ang {desc} sa buong araw",
    "ending_becoming": "May {desc} ngayon, na magiging {peak} {peak_time} bago tumigil {time}",
    "continuing_becoming": ("May {desc} ngayon, na magiging {peak} {peak_time} at magpapatuloy sa "
                            "buong araw"),
    "starting": "Malamang na magsisimula ang {desc} {time}",
    "starting_becoming": ("Malamang na magsisimula ang {desc} {time}, at magiging {peak} "
                          "{peak_time}"),
    "starting_span": "Malamang na magkakaroon ng {desc} {time}",
    "starting_span_becoming": "Malamang na magkakaroon ng {desc} {time}, na magiging {peak} {peak_time}",
    "starting_span_heavier": "Malamang na magkakaroon ng {desc} {time}, na lalakas {peak_time}",
    "starting_chance": "Posibleng magkaroon ng {desc} {time}",
    "starting_chance_becoming": "Posibleng magkaroon ng {desc} {time}, na magiging {peak} {peak_time}",
    "starting_sure": "Magsisimula ang {desc} {time}",
    "starting_sure_becoming": "Magsisimula ang {desc} {time}, at magiging {peak} {peak_time}",
    "continuing_night": "Magpapatuloy ang {desc} sa buong gabi",
    "continuing_night_becoming": ("May {desc} ngayon, na magiging {peak} {peak_time} at "
                                  "magpapatuloy sa buong gabi"),
    # Rain that only turns heavy is the same rain, harder
    "ending_heavier": "May {desc} ngayon, na lalakas {peak_time} bago tumigil {time}",
    "continuing_heavier": ("May {desc} ngayon, na lalakas {peak_time} at magpapatuloy sa buong "
                           "araw"),
    "continuing_night_heavier": ("May {desc} ngayon, na lalakas {peak_time} at magpapatuloy sa "
                                 "buong gabi"),
    "starting_heavier": "Malamang na magsisimula ang {desc} {time}, at lalakas {peak_time}",
    "starting_chance_heavier": ("Posibleng magkaroon ng {desc} {time}, na maaaring lumakas "
                                "{peak_time}"),
    "starting_sure_heavier": "Magsisimula ang {desc} {time}, at lalakas {peak_time}",
    # More of whatever falls, which need not be what fell before it
    "more_later": "Muling magkakaroon ng {desc} {time}",
    # Sure rain over a span of hours does not "start" across it
    "starting_sure_span": "Magkakaroon ng {desc} {time}",
    "starting_ending": "{sentence}, bago tumigil {time}",
    # "Mga" before a number is "about"; "ng" after the amount, not the
    # linker, so that "cm" and "pulgada" both read
    "snow_about": "mga {amt}",
    "snow_about_inch": "mga isang pulgada",
    "snow_under_inch": "kulang sa isang pulgada",
    # "Hanggang sa oras na iyon", for a deadline the sentence before has
    # named
    "same_time_by": "sa oras na iyon",
    "snow_by": "{amount} ng niyebe ang maiipon hanggang {time}",
    "snow_first": "{amount} ng niyebe muna ang maiipon",
    "snow_more_ending": "{sentence}, matapos maipon ang {amount} pa",
    "snow_more_by": "{sentence}, at {amount} pa ang maiipon hanggang {time}",
    "snow_in_all": "{sentence}, {amount} sa kabuuan",
    # Fog: hamog, as the press writes Baguio's
    "fog_ending": "Mawawala ang hamog {time}",
    "fog_continuing": "Mahamog sa buong araw",
    "fog_continuing_night": "Mahamog sa buong gabi",
    "fog_starting": "Magkakaroon ng hamog {time}",
    "fog_starting_ending": "Magkakaroon ng hamog {time}, na mawawala {end}",
    "shortly": "maya-maya",
    "in_about_an_hour": "sa loob ng mga isang oras",
    "in_a_couple_hours": "sa loob ng ilang oras",
    # {time} is the hour with its part of the day: "bandang alas-3 ng
    # hapon"
    "around": "bandang {time}",
    "around_noon": "bandang tanghali",
    # Tomorrow's hours and a span of hours, for rain and snow: "bukas
    # mula alas-7 hanggang alas-10 ng umaga", the part of the day said
    # once where both hours share it
    "around_tomorrow": "bandang {time} bukas",
    "span_hours": "mula {from} hanggang {end}",
    "span_hours_tomorrow": "bukas mula {from} hanggang {end}",
    "noon": "tanghali",
    "midnight": "hatinggabi",
    "same_time": "sa oras na iyon",
    "same_part_later": "mamaya",
    # The small hours ahead, and the evening ahead, as "mamaya" says them
    # from any hour of the day before
    "overnight": "mamayang madaling-araw",
    "early_tomorrow_morning": "nang maaga bukas ng umaga",
    "tomorrow_morning": "bukas ng umaga",
    "tomorrow_afternoon": "bukas ng hapon",
    "tomorrow_evening": "bukas ng gabi",
    # The weekday in full from ON_DAY; this is the fallback
    "on_day": "sa {day}",
    "then_early_morning": "sa maagang umaga",
    "then_morning": "sa umaga",
    "then_later_morning": "sa huling bahagi ng umaga",
    "then_afternoon": "sa hapon",
    "then_later_afternoon": "sa huling bahagi ng hapon",
    "then_evening": "sa gabi",
    "then_later_evening": "sa huling bahagi ng gabi",
    "this_morning": "ngayong umaga",
    "this_afternoon": "ngayong hapon",
    "this_evening": "ngayong gabi",
    "tonight": "mamayang gabi",
    # The sky, the week, the wind, the cold, the heat
    "sky_clearing": "Aaliwalas ang langit {time}",
    "sky_clouding": "Kukulimlim ang langit {time}",
    "on_full_day": "sa {day}",
    "rain_next_chance": "Posibleng magkaroon ng {desc} {time}",
    "rain_next_likely": "Malamang na magkakaroon ng {desc} {time}",
    "rain_next": "Magkakaroon ng {desc} {time}",
    "on_two_days": "sa {first} at {second}",
    "from_day_to_day": "mula {first} hanggang {last}",
    "rain_run_heaviest": "{sentence}, pinakamalakas {day}",
    "tomorrow_and_day": "bukas at sa {second}",
    "from_tomorrow_to_day": "mula bukas hanggang {last}",
    "on_tomorrow": "bukas",
    "rain_run_with": "{sentence}, na may {with} {day}",
    # "Followed by": "na susundan ng pag-ulan ng niyebe sa Sabado"
    "rain_run_then": "{sentence}, na susundan ng {with} {day}",
    "rain_run_heaviest_with": "{sentence}, pinakamalakas {day}, na may {with}",
    "gusts_to": "Aabot sa {speed} ang bugso ng hangin {time}",
    "with_gusts": "{sentence}, na may bugso ng hangin na aabot sa {speed}",
    "freeze_tonight": "Magyeyelo {time}, at bababa ang temperatura hanggang {temp}",
    "freeze_light": "Magyeyelo {time}",
    # PAGASA's heat index is "damang init" in the Filipino press; the
    # cold is the felt temperature, "damang temperatura"
    "feels_ahead_hot": "Aabot sa {temp} ang damang init {time}",
    "feels_ahead_hot_humid": "Dahil sa alinsangan, aabot sa {temp} ang damang init {time}",
    "feels_ahead_hot_sun": "Dahil sa sikat ng araw, aabot sa {temp} ang damang init {time}",
    "feels_ahead_cold": "Bababa sa {temp} ang damang temperatura {time}",
    "feels_ahead_cold_wind": "Dahil sa hangin, bababa sa {temp} ang damang temperatura {time}",
    # Past precip
    "past_precip": "{amt} ng {ptype} ang bumagsak sa nakalipas na 24 oras",
    "snow": "niyebe",
    "rain": "ulan",
    "mixed_precip": "halong ulan at niyebe",
    # Daily precip types
    "Snow": "Niyebe",
    "Rain": "Ulan",
    "Mix": "Halo",
    "alert_unnamed": "Hindi kilala",
    # Alert modal hints
    "q_to_close": "q para isara",
    "o_to_open": "o para buksan sa browser",
    "scroll": "mag-scroll",
    "space_to_now": "space para bumalik sa ngayon",
    # Historical comparison
    "hist_near_avg": "malapit sa karaniwan",
    "hist_above_avg": "{diff} lampas sa karaniwan",
    "hist_below_avg": "{diff} kulang sa karaniwan",
    "avg": "karaniwan",
    "of_water": "{amt} ng tubig",
}


# PAGASA's sky, from maaliwalas to makulimlim; its "pag-ulan" for the
# showers it forecasts, plural with "mga" and the adjectives doubled
# (mahihina, malalakas) as PAGASA's "mahihinang pag-ulan" is; ambon for
# drizzle, hamog for fog, pagkidlat-pagkulog for a thunderstorm.  Snow is
# tl.wikipedia's niyebe, and freezing is "nagyeyelo".
CONDITIONS = {
    0: "Maaliwalas", 1: "Halos maaliwalas", 2: "Bahagyang maulap", 3: "Makulimlim",
    45: "Hamog", 48: "Nagyeyelong hamog",
    51: "Mahinang ambon", 53: "Ambon", 55: "Malakas na ambon",
    56: "Nagyeyelong ambon", 57: "Nagyeyelong ambon",
    61: "Mahinang ulan", 63: "Ulan", 65: "Malakas na ulan",
    66: "Nagyeyelong ulan", 67: "Nagyeyelong ulan",
    71: "Mahinang niyebe", 73: "Niyebe", 75: "Malakas na niyebe", 77: "Butil ng niyebe",
    80: "Mahihinang pag-ulan", 81: "Mga pag-ulan", 82: "Malalakas na pag-ulan",
    85: "Mga pag-ulan ng niyebe", 86: "Malalakas na pag-ulan ng niyebe",
    95: "Pagkidlat-pagkulog", 96: "Pagkidlat-pagkulog", 99: "Pagkidlat-pagkulog",
    "mostly_cloudy": "Maulap",
}


# In a sentence, snow falls as tl.wikipedia's "pag-ulan ng niyebe"
PRECIP = {
    51: "mahinang ambon", 53: "ambon", 55: "malakas na ambon",
    56: "nagyeyelong ambon", 57: "nagyeyelong ambon",
    61: "mahinang ulan", 63: "ulan", 65: "malakas na ulan",
    66: "nagyeyelong ulan", 67: "nagyeyelong ulan",
    71: "mahinang pag-ulan ng niyebe", 73: "pag-ulan ng niyebe",
    75: "malakas na pag-ulan ng niyebe", 77: "butil ng niyebe",
    80: "mahihinang pag-ulan", 81: "mga pag-ulan", 82: "malalakas na pag-ulan",
    85: "mga pag-ulan ng niyebe", 86: "malalakas na pag-ulan ng niyebe",
    95: "pagkidlat-pagkulog", 96: "pagkidlat-pagkulog", 99: "pagkidlat-pagkulog",
}


# The weekday in full in the prose, with its "sa", where the
# abbreviation would not read: "sa Sabado"
ON_DAY = {0: "sa Lunes", 1: "sa Martes", 2: "sa Miyerkules", 3: "sa Huwebes",
          4: "sa Biyernes", 5: "sa Sabado", 6: "sa Linggo"}


LOCATIONS = {
    "locations": "Mga lokasyon",
    "add": "Magdagdag ng lokasyon",
    "clear": "Burahin ang mga kamakailang lokasyon",
    "loading": "Naglo-load ng {name}…",
    "failed": "Hindi ma-load ang panahon para sa {name}. Pakisubukang muli.",
    "save": "I-save ang {name} bilang default",
    "saved": "Na-save ang {name} bilang default ng lahat ng view.",
    "save_failed": "Hindi ma-save ang default na lokasyon. Pakisubukang muli.",
    "place_failed": "Hindi ma-load ang {name}. Pakisubukang muli.",
}


RADAR = {
    "loading": "naglo-load…",
    "hint": ("space i-play/i-pause · scroll/←→ hakbang · +/- zoom · drag ilipat / wasd · "
             "1 temp · 2 hangin · c tema · v satellite · q umalis"),
    "theme": "tema",
    "now": "ngayon",
    # "ng" takes a place's name as it stands: "15 km sa NE ng Maynila"
    "near": "{dist} {unit} sa {dir} ng {name}",
    # The international letters, as PAGASA's English bulletins, Filipino
    # maps and the bilingual guides print them; S is timog, as `sky
    # --facing S` reads it
    "compass": "N NE E SE S SW W NW",
    "forecast": "taya",
    "echo_pct": "{pct}% echo",
    "cloud_pct": "{pct}% ulap",
    "water": "tubig",
    "radar_unavailable": "hindi available ang radar ({err})",
    "credit_model": "Modelo ng ulan: {source} (walang radar dito)",
    "no_frames": "walang available na frame ng radar",
}


MAPS = {
    "hint": "wasd · v view · / hanapin · ? tulong",
    "hint_route": "r direksiyon · n burahin",
    "credit_terrain": "Anyong-lupa: {source}",
    "credit_lights": "Ilaw: {source}",
    "credit_clouds": "Ulap: {source}",
    "credit_lake_depths": "Lalim: {source}",
    "credit_directions": "Direksiyon {source}",
    "unavailable": "hindi available ang anyong-lupa ({err})",
    "streets_unavailable": "hindi available ang mga tile ng kalye ({err})",
    "offline": "walang tile",
    "mode_terrain": "anyong-lupa",
    "mode_street": "kalye",
    # The colon lets a sea's or a place's name stand as it is
    "sun_over": "tapat ng araw: {place}",
    "search_prompt": "maghanap ng lugar",
    "search_dest_prompt": "hanapin ang pupuntahan",
    "search_origin_prompt": "hanapin ang pagmumulan",
    "search_hint": "↑↓ pumili · enter pumunta · esc isara",
    "search_none": "walang tugma",
    "search_error": "hindi available ang paghahanap",
    "dir_wait": "kinukuwenta ang ruta…",
    "dir_none": "walang ruta",
    "dir_unavailable": "hindi available ang direksiyon",
    "profile_car": "kotse",
    "profile_bike": "bisikleta",
    "profile_foot": "paglalakad",
    # Labels before a place's name, which stands as it is
    "dir_from": "mula",
    "dir_to": "papunta",
    "dir_mode": "paraan",
    "steps_hint": "↑↓ hakbang · esc isara",
    "help_zoom_pointer": "zoom sa pointer",
    "help_reset": "bumalik sa simula",
    "help_view": "kalye · anyong-lupa",
    "help_labels": "label at linya",
    "help_sky": "liwanag ng araw · ulap",
    "sky_daylight": "liwanag ng araw",
    "sky_clouds": "ulap",
    "help_spin": "paikutin ang globo",
    "help_directions": "direksiyon",
    "help_origin": "itakda ang pinagmulan",
    "help_profile": "paraan ng paglalakbay",
    "poi_airport": "paliparan",
    "poi_peak": "tuktok",
    "poi_station": "istasyon",
    "poi_hospital": "ospital",
    "poi_civic": "pampubliko · paaralan",
    "poi_lodging": "matutuluyan",
    "poi_notable": "museo · pasyalan",
    "poi_worship": "bahay-dalanginan",
    "poi_ferry": "ferry · marina",
    "poi_other": "lugar",
    "poi_capital": "kabisera",
    "hov_motorway": "expressway",
    "hov_ramp": "rampa",
    "hov_trunk": "pangunahing lansangan",
    "hov_primary": "pangunahing kalsada",
    "hov_secondary": "pangalawang kalsada",
    "hov_minor": "kalye",
    "hov_service": "kalsadang pangserbisyo",
    "hov_path": "landas",
    "hov_rail": "riles",
    "hov_transit": "linya ng transit",
    "hov_ferry": "ferry",
    "hov_river": "ilog",
    "hov_stream": "sapa",
    "hov_runway": "runway",
    "hov_taxiway": "taxiway",
    "hov_border": "hangganan",
    "hov_coast": "baybayin",
    "hov_water": "tubig",
    "hov_park": "parke",
    "hov_building": "gusali",
    "hov_urban": "urbanong lugar",
}


# High water is the Komisyon and PAGASA's "taog" (Patnubay sa Weder
# Forkasting), low water "kati"; the tides together, "taog at kati"
TIDES = {
    "space_to_now": "space para bumalik sa ngayon",
    "waves": "Alon",
    "swell": "Swell",
    "water": "Tubig",
    "tide_model": "Modelo ng taog at kati ng Open-Meteo",
    # Taog alone is the high water, as "high" below says it
    "model_point": "Modelo ng taog at kati",
    "station_id": "Istasyon {id}",
    "loading": "Naglo-load",
    "no_tides": "Walang prediksiyon ng taog at kati para sa {name}.",
    "load_failed": "Hindi ma-load ang taog at kati para sa {name}. Pakisubukang muli.",
    "high": "Taog",
    "low": "Kati",
    "no_data": "Walang datos ng taog at kati",
    "flood_stage": "antas ng pagbaha",
    "highest_on": "pinakamataas {h} ({date})",
    "predicted": "tinaya",
    "measured": "nasukat",
    "modeled": "ayon sa modelo",
    "makeup_headline": "Ano ang nagpapagalaw sa taog at kati rito",
    "makeup_twice": "Dalawang beses sa isang araw",
    "makeup_once": "Isang beses sa isang araw",
    "makeup_moon": "Ang Buwan",
    "makeup_sun": "Ang Araw",
    "makeup_distance": "Layo ng Buwan",
    "makeup_moon_tilt": "Deklinasyon ng Buwan",
    "makeup_sun_tilt": "Deklinasyon ng Araw",
    "makeup_key_size": "Bawat taas ay kalahati ng agwat ng kati at taog na dulot ng sanhing iyon.",
    "makeup_key_gain": "Inihahambing ito ng × sa parehong ambag sa isang huwarang karagatan.",
    "makeup_key_sea": "Binabago ng hugis at lalim ng dagat kung gaano ito kalaki rito.",
    "makeup_key_phases": "bagong buwan, kabilugan",
    # p for perigeo
    "makeup_mark_near": "p",
    "makeup_key_near": "Pinakamalapit ang Buwan",
    "makeup_key_far": "pinakahilaga, pinakatimog",
    "makeup_key_equator": "sa ibabaw ng ekwador",
}


SUNSHINE = {
    "today": "ngayon",
    "in_day": "sa loob ng {n} araw",
    "in_days": "sa loob ng {n} araw",
    "day_ago": "{n} araw na ang nakalipas",
    "days_ago": "{n} araw na ang nakalipas",
    "sky_night": "gabi",
    "sky_astronomical": "astronomikal na takipsilim",
    "sky_nautical": "nautikal na takipsilim",
    "sky_civil": "sibil na takipsilim",
    # Takipsilim is the evening's; the morning's is the bukang-liwayway
    "sky_astronomical_dawn": "astronomikal na bukang-liwayway",
    "sky_nautical_dawn": "nautikal na bukang-liwayway",
    "sky_civil_dawn": "sibil na bukang-liwayway",
    "sky_day": "liwanag ng araw",
    "midnight_sun": "araw sa hatinggabi",
    "polar_night": "gabing polar",
    "solar_noon": "tanghaling-tapat",
    # tl.wikipedia's titles
    "sunrise": "pagsikat ng araw",
    "sunset": "paglubog ng araw",
}


HOURS = {"night": "gabi", "in_time": "sa loob ng {dur}", "koku": "1 koku", "fast": "pag-aayuno",
         "midnight": "hatinggabi", "iftar": "iftar",
         "candles": "kandila", "candle_lighting": "pagsisindi ng kandila"}


# The time of day before the count, as in the Japanese, so that "umaga
# lima" is not read as the clock's "alas-5 ng umaga"; the animals are
# tl.wikipedia's, as ZODIAC's
EDO_HOURS = {
    "ake_mutsu": "liwayway anim",
    "ake_mutsu_full": "liwayway anim, ang oras ng Kuneho",
    "asa_itsutsu": "umaga lima",
    "asa_itsutsu_full": "umaga lima, ang oras ng Dragon",
    "asa_yotsu": "umaga apat",
    "asa_yotsu_full": "umaga apat, ang oras ng Ahas",
    "hiru_kokonotsu": "tanghali siyam",
    "hiru_kokonotsu_full": "tanghali siyam, ang oras ng Kabayo",
    "hiru_yatsu": "araw walo",
    "hiru_yatsu_full": "araw walo, ang oras ng Kambing",
    "yuu_nanatsu": "hapon pito",
    "yuu_nanatsu_full": "hapon pito, ang oras ng Unggoy",
    "kure_mutsu": "takipsilim anim",
    "kure_mutsu_full": "takipsilim anim, ang oras ng Tandang",
    "yoru_itsutsu": "gabi lima",
    "yoru_itsutsu_full": "gabi lima, ang oras ng Aso",
    "yoru_yotsu": "gabi apat",
    "yoru_yotsu_full": "gabi apat, ang oras ng Baboy",
    "yoru_kokonotsu": "hatinggabi siyam",
    "yoru_kokonotsu_full": "hatinggabi siyam, ang oras ng Daga",
    "yoru_yatsu": "gabi walo",
    "yoru_yatsu_full": "gabi walo, ang oras ng Baka",
    "akatsuki_nanatsu": "madaling-araw pito",
    "akatsuki_nanatsu_full": "madaling-araw pito, ang oras ng Tigre",
}


MOON = {
    "illuminated": "{pct}% naiilawan",
    "age": "araw {age} ng {total}",
    "lunar_age": "edad ng Buwan {age} araw",
    # Above the horizon, as HELP's "kapag nasa langit", seen or not
    "up_now": "Nasa langit ngayon",
    # Abot-tanaw, tl.wikipedia's horizon
    "above_horizon": "{alt}° sa itaas ng abot-tanaw",
    "below_horizon": "Nasa ilalim ng abot-tanaw",
    "moonrise": "Pagsikat ng Buwan",
    "moonset": "Paglubog ng Buwan",
    "in_days": "sa loob ng {days} araw",
    "begins_at_sunset": "magsisimula sa paglubog ng araw",
    "in_time": "sa loob ng {dur}",
    "year_day": "Araw {n} ng {total}",
    "week_of_summer": "linggo {n} ng tag-init",
    "week_of_winter": "linggo {n} ng taglamig",
    # The Almanac's own light and dark of the moon, set beside the phase:
    # "lumalaking buwan" would print a gibbous phase's name twice
    "light_of_moon": "liwanag ng buwan",
    "dark_of_moon": "dilim ng buwan",
    "good_for": "Mabuti para sa {things}",
    "hold_off": "Ipagpaliban ang {things}",
    "light_good": ("pagtatanim ng mga pananim na tumutubo sa ibabaw ng lupa, paghugpong, "
                   "paglilipat-tanim"),
    "light_hold": "mga halamang-ugat",
    "dark_good": "mga halamang-ugat, pagpupungos, pagdadamo",
    "dark_hold": "pagtatanim ng mga pananim na tumutubo sa ibabaw ng lupa",
    "solunar_major": "Pangunahing solunar",
    "solunar_minor": "pangalawa",
    # By their months, as tl.wikipedia's "Solstisyo" names them for either
    # hemisphere ("solstisyo sa Hunyo"); "Ekinoksiyo" is its equinox
    "spring_equinox": "Ekinoksiyo sa Marso",
    "summer_solstice": "Solstisyo sa Hunyo",
    "autumn_equinox": "Ekinoksiyo sa Setyembre",
    "winter_solstice": "Solstisyo sa Disyembre",
    # A leap month is "bisyesto", as tl.wikipedia's leap year is "taong
    # bisyesto"
    "lunar_date": "buwan {month}, araw {day}",
    "lunar_date_leap": "bisyestong buwan {month}, araw {day}",
    "lunar_month_start": "b{month}",
    "thai_month": "buwan {month}",
    "thai_waxing": "{month} · lumalaki {day}",
    "thai_waning": "{month} · lumiliit {day}",
    "animal_year": "Taon ng {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra ngayon",
    # Month before day, as a Filipino date is written
    "hijri_date": "{month} {day}, {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{month} {day}, {year}",
    # tl.wikipedia's "Rosh Ḥodesh"
    "rosh_chodesh": "Rosh Ḥodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "Tsino",
    "japanese": "Hapones",
    "korean": "Koreano",
    "vietnamese": "Vietnamese",
    "thai": "Thai",
    "hawaiian": "Hawayano",
    "samoan": "Samoano",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islamiko",
    "hebrew": "Ebreo",
    "icelandic": "Icelandic",
    "almanac": "Old Farmer's Almanac",
    "none": "wala",
}


# No Filipino source lists the solar terms: tl.wikipedia's "Bagong Taon ng
# mga Tsino" counts "dalawampu't apat na panahong solar" and names lichun
# alone, and its "Pista ng Chingming" is the festival, not the term.  So
# the twenty that are not equinoxes or solstices keep their pinyin, and
# those four take MOON's names.
SOLAR_TERMS = {
    "spring_equinox": "Ekinoksiyo sa Marso",
    "clear_and_bright": "Qingming",
    "grain_rain": "Guyu",
    "start_of_summer": "Lixia",
    "grain_buds": "Xiaoman",
    "grain_in_ear": "Mangzhong",
    "summer_solstice": "Solstisyo sa Hunyo",
    "minor_heat": "Xiaoshu",
    "major_heat": "Dashu",
    "start_of_autumn": "Liqiu",
    "end_of_heat": "Chushu",
    "white_dew": "Bailu",
    "autumn_equinox": "Ekinoksiyo sa Setyembre",
    "cold_dew": "Hanlu",
    "frosts_descent": "Shuangjiang",
    "start_of_winter": "Lidong",
    "minor_snow": "Xiaoxue",
    "major_snow": "Daxue",
    "winter_solstice": "Solstisyo sa Disyembre",
    "minor_cold": "Xiaohan",
    "major_cold": "Dahan",
    "start_of_spring": "Lichun",
    "rain_water": "Yushui",
    "awakening_of_insects": "Jingzhe",
}


# tl.wikipedia: "Bagong Taon ng mga Tsino" (its title), and the English
# names it and the Filipino-Chinese community use for the Lantern
# Festival (its "Bagong Taon ng mga Tsino" and "Kalendaryong Tsino"),
# the Mooncake Festival (its "Kultura ng Malaysia") and the Dragon Boat
# Festival; "Pistang Dobleng Ikasiyam" is its "Buwan ng Multo".  Qixi and
# the Japanese, Korean and Vietnamese festivals have no Filipino names and
# keep their own; Hùng Kings' Day and the Kitchen Gods' day take their
# Vietnamese names.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Bagong Taon ng mga Tsino",
    "lantern_festival": "Lantern Festival",
    "dragon_boat": "Dragon Boat Festival",
    "qixi": "Qixi",
    "mid_autumn": "Mooncake Festival",
    "double_ninth": "Pistang Dobleng Ikasiyam",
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
    "kitchen_gods": "Ông Táo",
}


# The Thai names, which no Filipino source gives otherwise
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
    "source": "Pinagmulan: {site}",
}


# tl.wikipedia's twelve, from its articles "Daga (sodyak)" to "Baboy
# (sodyak)": "Taon ng Kabayo"
ZODIAC = {
    "rat": "Daga",
    "ox": "Baka",
    "tiger": "Tigre",
    "rabbit": "Kuneho",
    "dragon": "Dragon",
    "snake": "Ahas",
    "horse": "Kabayo",
    "goat": "Kambing",
    "monkey": "Unggoy",
    "rooster": "Tandang",
    "dog": "Aso",
    "pig": "Baboy",
}


# No Filipino source lists the Hijri months apart from Ramadan, so they
# keep the customary transliteration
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


# tl.wikipedia's titles "Ramadan", "Eid al-Fitr" and "Eid al-Adha"; the
# rest translate the English descriptions or keep the transliteration
HIJRI_OBSERVANCES = {
    "new_year": "Bagong Taong Islamiko",
    "ashura": "Ashura",
    "mawlid": "Mawlid",
    "ramadan": "Simula ng Ramadan",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Eid al-Fitr",
    "arafah": "Araw ng Arafah",
    "eid_adha": "Eid al-Adha",
}


# No Filipino source names these; Yalda's night is "gabi"
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Gabi ng Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


# The planets are tl.wikipedia's titles, apart from Venus and Jupiter,
# which the press writes so where tl.wikipedia has Benus and Hupiter
SKY = {
    "sun": "Araw", "moon": "Buwan",
    "mercury": "Merkuryo", "venus": "Venus", "mars": "Marte",
    "jupiter": "Jupiter", "saturn": "Saturno", "uranus": "Urano",
    "neptune": "Neptuno",
    "facing": "nakaharap sa {dir}",
    "field_of_view": "{deg}° ang lapad",
    "overhead": "sa tugatog",
    "planets_none": "walang planetang nakikita",
    "star": "bituin",
    "magnitude": "mag {mag}",
    "search_prompt": "pangalan o ID sa katalogo",
    "search_none": "walang ganoong pangalan",
    "rises_at": "Sisikat ang {name} nang {time} sa {dir}",
    "never_rises": "Hindi kailanman sumisikat ang {name} mula rito",
    "search_jump": "enter ulit para pumunta sa sandaling iyon",
    "tradition": "tradisyon",
}


# The adjectives as Filipino writes a people or a country's; proper
# names stay as they are
SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "Belaruso",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Tsino",
    "chinese-modern": "Tsinong kontemporaryo",
    "hawaiian": "Hawayano",
    "indian": "Vedic ng India",
    "japanese": "Mga lunar station ng Hapon",
    "mandar": "Mandar",
    "maori": "Maori",
    "mongolian": "Mongol",
    "norse": "Norse",
    "romanian": "Rumano",
    "ruelle": "Ruelle",
    "sami": "Sami",
    "siberian": "Siberyano",
    "tongan": "Tongano",
    "tukano": "Tukano",
    "snt": "Kanluranin (Sky & Telescope)",
    "rey": "Kanluranin (H.A.Rey)",
}


# As tl.wikipedia's "Kalendaryong Ebreo" lists them
HEBREW_MONTHS = {
    "nisan": "Nisan",
    "iyar": "Iyyar",
    "sivan": "Sivan",
    "tammuz": "Tammuz",
    "av": "Av",
    "elul": "Elul",
    "tishrei": "Tishre",
    "cheshvan": "Ḥeshvan",
    "kislev": "Kislev",
    "tevet": "Tevet",
    "shevat": "Shevat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# tl.wikipedia's, from its navigation box of the Jewish holidays: "Araw ng
# Pagbabayad-sala" is the title its "Yom Kipur" leads to, and "Pesaḥ" its
# article on the Jewish festival ("Paskuwa" is the Christian one);
# "Ikasiyam ng Av" is its title for Tisha B'Av
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh haShana",
    "yom_kippur": "Araw ng Pagbabayad-sala",
    "sukkot": "Sukot",
    "shemini_atzeret": "Shemini Atseret",
    "simchat_torah": "Simḥat Tora",
    "shemini_atzeret_simchat_torah": "Shemini Atseret / Simḥat Tora",
    "hanukkah": "Ḥanuka",
    "tu_bishvat": "Tu biShvat",
    "purim": "Purim",
    "pesach": "Pesaḥ",
    "shavuot": "Shavu’ot",
    "tisha_bav": "Ikasiyam ng Av",
}


CLI = {
    "or_two": "{first} o {last}",
    "or_more": "{rest}, o {last}",

    # The usage screen
    "usage_description": ("linecast {version} — panahon, sikat ng araw, ang Buwan, ang langit, "
                          "taog at kati, radar, at mapa para sa terminal"),
    "section_commands": "mga utos",
    # One line at 80 columns, its colon included
    "section_settings": "mga setting (patakbuhin nang mag-isa para ipakita, may halaga para itakda)",
    "section_housekeeping": "pagpapanatili",
    # Cebu stands in for Québec
    "usage_epilog": ("Para sa isang takbo, puwedeng humalili ang isang flag sa isang setting: "
                     "--location \"Cebu\" o 41.88,-87.63, --lang fr, --imperial, --24h. "
                     "Patakbuhin ang anumang utos na may --help para sa mga opsiyon."),
    "moon_tonight": "{icon} {name}, {percent} naiilawan",
    "blurb_weather": "Lagay ngayon, kurba ng temperatura, taya, at mga babala",
    "blurb_sunshine": "Arko ng araw, liwayway hanggang dilim, o ang buong taon",
    "blurb_moon": "Ang Buwan ngayong gabi, pagsikat, paglubog, kalendaryo",
    "blurb_sky": "Mga bituin, planeta, at Milky Way, gaya ng makikita mo",
    "blurb_tides": "Taog at kati sa malapit na istasyon, o modelo kung wala",
    "blurb_radar": "Radar ng panahon sa mapa, ang nakaraang oras at susunod",
    "blurb_maps": "Mapa ng kalye, anyong-lupang may lilim, at mga ruta",
    "blurb_link": "Maiikling utos na weather, moon, … katabi ng linecast",
    "blurb_doctor": "Mga file, ang terminal, at mga provider na sumasagot",
    "blurb_completion": "Completion script para sa bash, zsh, fish, o nushell",
    "blurb_location": "Nakapirming lugar, sa halip na hula mula sa IP address",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: yunit ng bilis ng hangin, anuman ang ibang yunit",
    "blurb_clock": "12-oras o 24-oras",
    "blurb_week": "{choices}: simula ng linggo sa buwanang view ng moon",
    "blurb_dewpoint": ("{choices}: malabong linya ng punto ng hamog sa likod ng kurba ng "
                       "temperatura bawat oras"),
    "blurb_dates": "{choices}, sa pagsulat ng petsa (default ang solar-hijri sa Persa)",
    "blurb_digits": ("latin (0-9) o native, sa pagsulat ng numero (default ang native, ۰-۹, "
                     "sa Persa)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: ang tradisyonal na kalendaryong sinusunod ng moon",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong, at labimpito pa, o none: "
                      "kaninong mga konstelasyon ang iginuguhit ng sky"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili, o none: ang mga "
                    "oras na binabasa ng sunshine sa araw"),

    # argparse's own words
    "argparse_usage": "paggamit: ",
    "argparse_options": "mga opsiyon",
    "argparse_positionals": "mga positional na argumento",
    "argparse_error": "{prog}: error: {message}",

    # The flags every command shares
    "help_flag": "ipakita ang mensaheng ito ng tulong at lumabas",
    "version_flag": "ipakita ang bersiyon ng programa at lumabas",
    "debug_flag": "ipakita ang diagnostic na impormasyon sa stderr",

    "view_epilog": "Sa live view, pindutin ang ? para sa mga kontrol; isinasara ng Esc ang tulong.",
    "group_units_clock_language": "yunit, orasan, at wika",
    "group_units_language": "yunit at wika",
    "group_clock_language": "orasan at wika",
    "group_language": "wika",
    "group_icons_colors": "icon at kulay",
    "group_output": "output",
    "group_other": "iba pa",

    # The flags most views share
    "location_help": "lokasyon bilang 'lat,lng' o pangalan ng lugar",
    "celsius_help": "temperatura sa celsius, anuman ang ibang yunit",
    "fahrenheit_help": "temperatura sa fahrenheit, anuman ang ibang yunit",
    "kn_knots": "kn (knot)",
    "wind_units_help": ("{choices}\nBilis ng hangin sa yunit na ito, anuman ang ibang yunit. "
                        "Default: mph sa imperial; sa metric, m/s sa mga wikang gumagamit nito "
                        "sa taya ng panahon, kung hindi ay km/h; nagse-save ng isa ang "
                        "'linecast wind'"),
    "clock_24_help": "24-oras na orasan",
    "clock_12_help": "12-oras na orasan",
    "lang_help": ("{codes}; o isang rehiyonal na bersiyon: {variants}\nAng wikang gamit ng "
                  "linecast. Default: ang sa terminal; nagse-save ng isa ang 'linecast language'"),
    "icons_help": ("mga glyph ng Nerd Font, karaniwang emoji, o payak na Unicode. Default: ang "
                   "kayang ipakita ng terminal; nagse-save ng isa ang 'linecast icons'"),
    "classic_colors_help": "isang nakapirming palette, sa halip na itugma sa mga kulay ng terminal",
    "print_help": "mag-print nang isang beses, sa halip na live view",
    "width_help": ("lapad ng render sa cell o porsiyento ng terminal, hal. 80 o 50% "
                   "(kasama na ang --print)"),
    "height_help": ("taas ng render sa cell o porsiyento ng terminal, hal. 24 o 50% "
                    "(kasama na ang --print)"),
    "oneline_help": "isang linya, para sa status bar o prompt",
    "prose_help": "i-print ang taya bilang prosa; sumusunod sa --oneline kapag pinagsama",
    "json_help": "JSON output na mababasa ng makina (kasama na ang --print)",
    "search_help": "maghanap ng lokasyon at lumabas",

    # Errors in the flags
    "zoom_invalid": "inaasahan ang digri na higit sa 0, nakuha ang {value}",
    "dimension_invalid": "inaasahan ang positibong bilang ng cell o porsiyento (0 < % <= 100)",
    "wind_units_invalid": "inaasahan ang {choices}, nakuha ang {value}",
    "flags_together": "hindi maaaring pagsamahin ang {first} at {second}",
    "size_flags_together": ("para sa laki ng view ang --width at --height; hindi magagamit "
                            "kasama ng {flags}"),
    "view_flag_refused_today": ("walang {mode} output ang {flag} (view ang {flag}; ang araw "
                                "na ito ang inilalarawan ng {mode})"),
    "view_flag_refused_now": ("walang {mode} output ang {flag} (view ang {flag}; ang ngayon "
                              "ang inilalarawan ng {mode})"),

    # weather --help
    "weather_metric_help": "metric na yunit: celsius, km/h (m/s sa mga wikang gumagamit nito), mm",
    "weather_imperial_help": "imperial na yunit: fahrenheit, mph, pulgada",
    "weather_temp_range_help": ("sukat ng graph ng temperatura: karaniwang taon dito (climate), "
                                "ang taya lamang (forecast), o -40 hanggang 50°C (world). "
                                "Default: auto, na climate kapag sapat ang taas ng window"),
    "weather_no_shading_help": "walang lilim ng araw at gabi sa likod ng graph bawat oras",
    "weather_dewpoint_help": ("malabong linya ng punto ng hamog sa likod ng kurba ng temperatura "
                              "bawat oras"),
    "weather_year_help": ("magbukas sa taunang view: pinakamataas, pinakamababa, at ulan kumpara "
                          "sa nakaraang sampung taon (pinapaikot ng v ang taya / buwanan / taunan)"),
    "weather_month_help": ("magbukas sa temperatura bawat oras ngayong buwan (lumilipat ng buwan "
                           "ang mga arrow; pinapalitan ng m ang temperatura / layo)"),
    "weather_month_departure_help": ("magbukas sa layo ng bawat oras ngayong buwan sa "
                                     "sampung-taong karaniwan"),

    # tides --help
    "tides_metric_help": "taas sa metro",
    "tides_imperial_help": "taas sa talampakan",
    "tides_location_help": ("hanapin ang pinakamalapit na istasyon sa 'lat,lng' o pangalan ng "
                            "lugar sa halip na sa lokasyon mo"),
    "tides_station_help": "ID o pangalan ng istasyon (anumang provider)",
    "tides_search_help": "maghanap ng istasyon at lumabas; kung walang query, kapareho ng --nearby",
    "tides_nearby_help": "ilista ang pinakamalapit na istasyon ng taog at kati at lumabas",
    "tides_month_help": ("magbukas sa buwanang view: isang hilera para sa taog at kati ng bawat "
                         "araw (pinapaikot ng v ang mga view)"),
    "tides_year_help": ("magbukas sa taunang view: tinayang saklaw bawat araw at nasukat na "
                        "sukdulan, kung mayroon; nangangailangan ng source na may prediksiyon sa "
                        "buong taon"),
    "tides_makeup_help": ("magbukas sa mga sanhi ng taog at kati: sa buong buwan, taon, at "
                          "mahabang siklo ng Buwan; nangangailangan ng source na may prediksiyon "
                          "sa buong taon"),

    # sunshine --help
    "sunshine_no_text_help": ("itago ang kasamang teksto, maliban sa lokasyon at orasan "
                              "(pinapalitan ng t)"),
    "sunshine_year_help": ("magbukas sa taunang view: bawat araw ng taon bilang kolum ng langit "
                           "sa araw at gabi (lumilipat ng view ang v)"),
    "sunshine_dst_help": ("sa taunang view, ipakita ang pagbabago ng orasan bilang baitang, bawat "
                          "araw sa sarili nitong UTC offset (default: ang offset ngayon sa buong "
                          "taon)"),
    "sunshine_hours_help": ("{choices}\nBinabasa ang araw sa mga oras ng isang tradisyon. "
                            "Nakalista sa 'linecast hours --help' ang mga oras ng pagdarasal "
                            "ayon sa isang kumbensiyon o paaralan, gaya ng islamic-mwl. Default: "
                            "ang sa wika mo, kung mayroon; nagse-save ng isa ang 'linecast hours'"),

    # moon --help
    "moon_no_text_help": ("itago ang teksto ng disc view (pinapalitan ng t; hindi nagbabago ang "
                          "kalendaryo)"),
    "moon_month_help": ("magbukas sa buwanang view: kalendaryo ng mga yugto ng Buwan ngayong "
                        "buwan (lumilipat ng view ang v)"),
    "moon_calendar_help": ("{choices}\nNagdaragdag ng tradisyonal na kalendaryo at mga pista "
                           "nito, o ng Old Farmer's Almanac. Default: ang kalendaryo ng wika mo, "
                           "kung mayroon; nagse-save ng isa ang 'linecast calendar'"),
    "moon_week_start_help": ("ang araw na sinisimulan ng linggo sa buwanang view. Default: ang "
                             "ginagamit ng mga kalendaryo sa bansa mo; nagse-save ng isa ang "
                             "'linecast week'"),

    # sky --help
    "sky_facing_help": ("saan titingin: isang punto ng kompas (N, NE, E, …) o bearing sa digri "
                        "(default: ang Buwan kung nasa langit, kung hindi ay isang maliwanag na "
                        "planeta, kung hindi ay timog)"),
    "sky_at_help": ("magbukas sa isang bagay sa langit ayon sa pangalan o ID sa katalogo (Vega, "
                    "Jupiter, Orion, M31), naka-zoom para makita ito"),
    "sky_fov_help": ("ilang digri ng langit ang sakop ng screen, 6 hanggang 236 (default 110; "
                     "i-zoom nang live gamit ang + at -)"),
    "sky_culture_help": ("{choices}\nIginuguhit ang mga konstelasyon at pangalan ng bituin ng "
                         "ibang tradisyon sa halip na sa IAU; isa-isang dinadaanan ng c nang live. "
                         "Default: ang langit ng wika mo, kung mayroon; nagse-save ng isa ang "
                         "'linecast culture'"),

    # radar --help
    "radar_metric_help": ("metric na yunit: celsius, km/h (m/s sa mga wikang gumagamit nito), "
                          "kilometro"),
    "radar_imperial_help": "imperial na yunit: fahrenheit, mph, milya",
    "radar_zoom_help": "digri ng latitud mula itaas hanggang ibaba (default 6)",
    "radar_theme_help": ("{choices}\nAng hanay ng kulay ng ulan at niyebe; pumipili nang live "
                         "ang t. Default: terminal, isang hanay mula sa sariling palette ng "
                         "terminal mo"),
    "radar_layer_help": ("{choices}\nAng ipinapakita ng mapa: ulan at niyebe mula sa radar, o "
                         "ang mosaic ng ulap mula sa satellite bawat oras; pinapalitan nang live "
                         "ng S. Default: radar"),
    "radar_layers_help": ("{choices}\nIdinaragdag dito: ang temperatura bilang kulay at ang "
                          "hangin bilang mga arrow; binubuksan at isinasara nang live ng 1 at 2. "
                          "Default: wala"),
    "radar_source_help": ("librewxr, rainviewer, o iem (NEXRAD, US lamang): isang source para sa "
                          "mga frame, sa halip na ang pinili para sa lugar, para maihambing ang "
                          "ipinapakita ng bawat isa"),

    # maps --help
    "maps_metric_help": "metric na yunit: kilometro at metro",
    "maps_imperial_help": "imperial na yunit: milya at talampakan",
    "maps_no_text_help": "itago ang header at footer (pinapalitan ng t; kinokontrol ng f ang mga label)",
    "maps_zoom_help": ("digri ng latitud mula itaas hanggang ibaba (default 0.05 sa street view, "
                       "4 sa terrain)"),
    "maps_view_help": ("mapa ng kalye (street), relief ng anyong-lupa (terrain), o now: ang globo "
                       "ng anyong-lupa na may liwanag ng araw at ulap, dahan-dahang umiikot nang "
                       "nakatago ang teksto at label (pinapalitan ng t, f, space). Default: street"),
    "maps_to_help": "ruta papunta sa isang lugar o 'lat,lng' mula sa pinagmulan",
    "maps_from_help": "ruta mula sa isang lugar o 'lat,lng' (default: ang lokasyon mo)",
    "maps_profile_help": "{choices}: paano babagtasin ang ruta (default car)",

    # linecast completion --help
    "completion_description": ("Mag-print ng completion script para sa shell, sakop ang bawat "
                               "utos, flag, at maikling pangalan"),
    "completion_epilog": ("Bash at zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: i-save ang script sa "
                          "~/.config/nushell/completions at `use` ito mula sa config.nu; sakop "
                          "nito ang mga maikling pangalang nagawa na ng `linecast link` noon."),
    "completion_shell_help": "bash, zsh, fish, o nu (nushell)",
    "completion_unknown_shell": "linecast completion: hindi kilalang shell '{shell}'",
    "completion_shells": "Inaasahan ang isa sa: {shells}",

    # linecast link
    "link_description": "Gawin (o alisin) ang maiikling utos bilang link sa linecast",
    "link_dir_help": "kung saan ilalagay ang mga link (default: katabi ng linecast)",
    "link_remove_help": "alisin ang mga link na ginawa ng utos na ito",
    "link_in": "sa {directory}:",
    "link_linked": "{name}: naka-link sa linecast",
    "link_copied": "{name}: kinopya sa linecast",
    "link_kept": "naka-link na: {names}",
    "link_refused": ("{name}: may ibang naka-install dito, hindi ginalaw (gamitin na lang ang "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "Wala sa PATH mo ang {directory}.",
    "link_removed": "inalis: {names}",
    "link_none_removed": "walang aalisin",
    "link_not_ours": "{name}: hindi link sa linecast, hindi ginalaw",
    "link_no_binary": ("Kailangan ng linecast link ang naka-install na binary ng linecast; "
                       "patakbuhin ito bilang `linecast link`, hindi sa pamamagitan ng python -m."),
    "link_not_a_directory": "Hindi direktoryo ang {directory}.",
    "link_cannot_write": ("Hindi makasulat sa {directory}: {reason}. Inilalagay ng --dir ang mga "
                          "link sa sarili mong direktoryo na nasa PATH mo, gaya ng ~/.local/bin."),

    # Errors a command ends with
    "unknown_command": "linecast: hindi kilalang utos '{command}'",
    "did_you_mean": "Ang ibig mo bang sabihin ay '{command}'?",
    "run_help": "Patakbuhin ang 'linecast --help' para sa paggamit.",
    "place_not_found": "Walang lokasyong tumutugma sa \"{query}\".",
    "place_off_planet": ("Wala sa planeta ang \"{query}\": mula -90 hanggang 90 ang latitud, at "
                         "mula -180 hanggang 180 ang longhitud."),
    "search_failed": "Nabigo ang paghahanap: {error}",
    "location_unknown": "Hindi matukoy ang lokasyon.",
    "weather_unavailable": "Hindi makuha ang datos ng panahon.",
    # "o:" padded to the width of "Paggamit:"
    "search_usage_flag": "Paggamit: {prog} --location LAT,LNG",
    "search_usage_or": "       o: linecast location set LAT,LNG",
    "search_usage": "Paggamit: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: hindi wastong profile '{profile}' — pumili ng {choices}",
    "maps_geocoder_unreachable": "maps: hindi maabot ang geocoder para sa {flag}",
    "radar_unknown_theme": "Hindi kilalang tema ng radar \"{theme}\". Mga tema: {themes}.",
    "radar_unknown_layers": "Hindi kilalang layer ng radar sa \"{layers}\". Mga layer: temp, wind.",
    "radar_unknown_layer": "Hindi kilalang layer ng radar. Mga layer: radar, satellite.",
    "radar_unknown_source": "Hindi kilalang source ng radar. Mga source: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "hindi direksiyon: {text}",
    "sky_not_found": "walang bagay sa langit na tinatawag na {name}",
    "sky_not_found_near": ("walang bagay sa langit na tinatawag na {name}; ito ba ang ibig mong "
                           "sabihin: {near}?"),
    "tides_no_station_matching": ("Walang istasyong tumutugma sa \"{query}\". Subukan ang "
                                  "`linecast tides --nearby` para ilista ang pinakamalapit na "
                                  "istasyon."),
    "tides_location_unknown": "Hindi matukoy ang lokasyon para hanapin ang istasyon ng taog at kati.",
    "tides_no_station": ("Walang istasyon ng taog at kati sa loob ng 100nm, at walang sakop dito "
                         "ang pandaigdigang modelo ng taog at kati (nasa loob ng lupain?)."),
    "tides_no_station_try": ("Subukan ang `linecast tides --nearby` para ilista ang "
                             "pinakamalapit na istasyon, o ang `linecast tides --station <id or "
                             "name>`."),
    "tides_tidecheck_hint": ("Para sa mas maraming istasyon, itakda ang LINECAST_TIDECHECK_KEY "
                             "(libre sa tidecheck.com)."),
    "tides_view_unavailable": ("Hindi available ang {flag} para sa {station}: walang prediksiyon "
                               "sa buong taon ang source na ito; subukan ang --month"),
    "tides_nearest": "Pinakamalapit na istasyon ng taog at kati:",
    "tides_more_stations": "... at {n} pa",
    "tides_station_hint": "Gamitin ang `linecast tides --station <id or name>` para tingnan ang isa.",
    "tidecheck_used": "TideCheck: {used} sa {limit} libreng request ang nagamit ngayong araw (UTC)",
    "tidecheck_spent": ("TideCheck: nagamit na ang lahat ng {limit} libreng request ngayong araw "
                        "(UTC); naka-cache na resulta lamang hanggang ma-reset ito"),
    "tidecheck_sent": "TideCheck: {used} request ang naipadala ngayong araw (UTC)",

    # doctor --help
    "doctor_description": ("Ipakita kung saan itinatago ng linecast ang mga file nito, ang "
                           "nakikita nito sa terminal, at kung aling provider ang sumasagot"),
    "doctor_offline_help": "laktawan ang pagsubok sa mga provider",
    "doctor_json_help": "ang parehong ulat bilang isang JSON object, para sa bug report",

    # The settings commands
    "setting_fixed": "nakapirmi",
    "setting_overridden": "Napapalitan ng {source} ang naka-save na setting ({saved}).",
    "setting_run_to_fix": "Patakbuhin ang {commands} para ipirmi ito.",
    "setting_run_to_fix_one": "Patakbuhin ang {commands} para ipirmi ang isa.",
    "setting_run_auto_default": "Patakbuhin ang '{command}' para bumalik sa default.",
    "setting_run_auto_again": "Patakbuhin ang '{command}' para muling sundin ang wika.",
    "setting_run_auto_instead": "Patakbuhin ang '{command}' para sundin na lang ang wika.",
    "setting_help_show": "ipakita ang kasalukuyang setting ng {name} (default)",
    "setting_help_auto_language": "burahin ang naka-save na setting at sundin ang wika",
    "config_unsaved": "Hindi ma-save ang mga setting sa {path}: {reason}",
    "config_unreadable": "hindi ito mabasa ({error}); ayusin o alisin ito, saka subukang muli",
    "config_not_object": "walang JSON object sa loob nito; ayusin o alisin ito, saka subukang muli",

    # linecast location
    "location_description": "Ipakita o itakda ang nakapirming lokasyon na papalit sa IP geolocation",
    "location_help_set": "i-save ang nakapirming lokasyon",
    "location_help_place": "pangalan ng lugar o 'lat,lng'",
    "location_help_auto": "burahin ang nakapirming lokasyon at gamitin ang IP geolocation",
    "location_help_search": "ilista ang mga lugar na tumutugma sa query",
    "location_help_query": "bahagi ng pangalan ng lugar",
    "location_auto_tag": "auto (IP geolocation)",
    "location_run_auto": "Patakbuhin ang 'linecast location auto' para bumalik sa IP geolocation.",
    "location_set": "Itinakda ang lokasyon sa {label} ({latlng})",
    "location_auto": "Itinakda ang lokasyon sa auto (IP geolocation)",

    # linecast language
    "language_description": "Ipakita o itakda ang wikang gamit ng linecast",
    "language_help_action": ("ipakita ang kasalukuyang wika (default), mag-save ng code ng wika, "
                             "o auto para sundin ang wika ng terminal"),
    "language_epilog": ("Mga wika: {codes}; ang mga rehiyonal na bersiyon {variants}. Gumagana "
                        "rin ang pangalan ng isang locale (ang zh-TW ay zh-Hant, ang pt_BR ay pt), "
                        "at ang ibang code na may dalawang titik ay itinatabi para sa mga "
                        "provider na naglalathala sa wikang iyon (ang mga babala sa India, "
                        "halimbawa) habang nananatiling Ingles ang iba."),
    "language_invalid": "Hindi code ng wika ang '{value}'; pumili mula sa {codes}",
    "language_unspoken": "hindi ito sinasalita ng linecast, kaya Ingles maliban kung mayroon nito ang isang provider",
    "language_default": "default",
    "language_pick": "Patakbuhin ang 'linecast language <code>' para pumili ng isa sa:",
    "language_variants": "o isang rehiyonal na bersiyon:",
    "language_run_auto": "Patakbuhin ang 'linecast language auto' para sundin ang wika ng terminal.",
    "language_set": "Itinakda ang wika sa {code} ({name})",
    "language_auto_locale": "Itinakda ang wika sa auto ({code} {name}, mula sa {source})",
    "language_auto_english": "Itinakda ang wika sa auto (Ingles)",

    # linecast units
    "units_description": "Ipakita o itakda ang gustong yunit ng sukat",
    "units_help_metric": "celsius, km/h (m/s sa ilang wika), mm, at metro saanman",
    "units_help_imperial": "fahrenheit, mph, pulgada, at talampakan saanman",
    "units_help_auto": "burahin ang naka-save na yunit at gamitin ang sa bansa mo",
    "units_auto_unknown": "auto: hindi alam ang bansa, kaya metric",
    "units_set_metric": "Itinakda ang yunit sa metric (celsius, km/h o m/s, mm, metro)",
    "units_set_imperial": "Itinakda ang yunit sa imperial (fahrenheit, mph, pulgada, talampakan)",
    "units_auto": "Itinakda ang yunit sa auto (metric; imperial sa US)",

    # linecast wind
    "wind_description": "Ipakita o itakda ang yunit ng bilis ng hangin sa weather at radar",
    "wind_help_kmh": "kilometro bawat oras, anuman ang ibang yunit",
    "wind_help_ms": "metro bawat segundo, anuman ang ibang yunit",
    "wind_help_mph": "milya bawat oras, anuman ang ibang yunit",
    "wind_help_kn": "knot, anuman ang ibang yunit",
    "wind_help_auto": "burahin ang naka-save na yunit ng hangin at sundin ang yunit at wika",
    "wind_auto_tag": "auto: {units} na yunit, {code}",
    "wind_set": "Itinakda ang bilis ng hangin sa {unit}",
    "wind_auto": "Itinakda ang bilis ng hangin sa auto (sumusunod sa yunit at wika)",

    # linecast clock
    "clock_description": "Ipakita o itakda ang gustong istilo ng orasan (12-oras o 24-oras)",
    "clock_help_12": "12-oras na orasan saanman",
    "clock_help_24": "24-oras na orasan saanman",
    "clock_help_auto": "burahin ang naka-save na orasan at gamitin ang sa bansa mo",
    "clock_value": "{n}-oras",
    "clock_auto_unknown": "auto: hindi alam ang bansa, kaya 24-oras",
    "clock_set": "Itinakda ang orasan sa {n}-oras",
    "clock_auto": "Itinakda ang orasan sa auto (sumusunod sa bansa)",

    # linecast week
    "week_description": "Ipakita o itakda ang araw na sinisimulan ng linggo sa buwanang view ng moon",
    "week_help_monday": "simulan ang linggo sa Lunes saanman",
    "week_help_sunday": "simulan ang linggo sa Linggo saanman",
    "week_help_saturday": "simulan ang linggo sa Sabado saanman",
    "week_help_auto": "burahin ang naka-save na linggo at gamitin ang sa bansa mo",
    "week_auto_unknown": "auto: hindi alam ang bansa, kaya monday",
    "week_set": "Itinakdang magsimula ang linggo sa {week}",
    "week_auto": "Itinakda ang linggo sa auto (sumusunod sa bansa)",

    "dewpoint_description": "Ipakita o itakda ang linya ng punto ng hamog sa graph bawat oras",
    "dewpoint_help_off": "walang linya ng punto ng hamog sa graph bawat oras",
    "dewpoint_help_on": ("malabong linya ng punto ng hamog sa likod ng kurba ng temperatura bawat "
                         "oras"),
    "dewpoint_help_auto": "burahin ang naka-save na setting (off ang default)",
    "dewpoint_set": "Itinakda ang linya ng punto ng hamog sa {value}",
    "dewpoint_auto": "Itinakda ang linya ng punto ng hamog sa auto (off ang default)",

    # linecast dates
    "dates_description": "Ipakita o itakda ang kalendaryong gamit sa pagsulat ng petsa",
    "dates_help_gregorian": "petsang Gregoryano sa bawat wika",
    "dates_help_solar_hijri": "petsang Solar Hijri, ang sibil na kalendaryo ng Iran, sa bawat wika",
    "dates_auto_tag": "auto: solar-hijri sa --lang fa, gregorian kung hindi",
    "dates_set": "Itinakda ang petsa sa kalendaryong {choice} sa bawat wika",
    "dates_auto": "Itinakda ang petsa sa auto (solar-hijri sa --lang fa, gregorian kung hindi)",

    # linecast digits
    "digits_description": "Ipakita o itakda ang mga digit na gamit sa pagsulat ng numero",
    "digits_help_latin": "0-9 sa bawat wika",
    "digits_help_native": ("ang sariling digit ng wika (۰-۹ sa Persa); hindi apektado ang mga "
                           "wikang walang sarili"),
    "digits_auto_tag": "auto: ang sariling digit ng wika kung mayroon, 0-9 kung wala",
    "digits_set_latin": "Itinakda ang digit sa 0-9 sa bawat wika",
    "digits_set_native": "Itinakda ang digit sa sarili ng bawat wika, kung mayroon",
    "digits_auto": "Itinakda ang digit sa auto (ang sariling digit ng wika kung mayroon, 0-9 kung wala)",

    # linecast icons
    "icons_description": "Ipakita o itakda ang gustong set ng icon",
    "icons_help_nerd": "mga glyph ng Nerd Font saanman (dapat Nerd Font ang font mo)",
    "icons_help_emoji": "karaniwang emoji saanman",
    "icons_help_plain": "payak na Unicode saanman",
    "icons_help_auto": "burahin ang naka-save na icon at alamin mula sa terminal",
    "icons_detected": "Natukoy mula sa terminal; laging plain ang output na naka-pipe.",
    "icons_set_nerd": "Itinakda ang icon sa nerd (mga glyph ng Nerd Font)",
    "icons_set_emoji": "Itinakda ang icon sa emoji (karaniwang emoji)",
    "icons_set_plain": "Itinakda ang icon sa plain (payak na Unicode)",
    "icons_auto": "Itinakda ang icon sa auto (natukoy mula sa terminal)",

    # linecast calendar
    "calendar_description": "Ipakita o itakda ang tradisyonal na kalendaryong sinusunod ng moon",
    "calendar_help_chinese": "农历 — mga buwan mula sa bagong buwan sa UTC+8",
    "calendar_help_japanese": "旧暦 — parehong patakaran sa UTC+9",
    "calendar_help_korean": "음력 — parehong patakaran sa UTC+9",
    "calendar_help_vietnamese": "âm lịch — parehong patakaran sa UTC+7",
    "calendar_help_thai": "จันทรคติไทย — ang aritmetika ng Suriyayart, kasama ang วันพระ at mga pista",
    "calendar_help_hawaiian": ("Kaulana Mahina — mga gabing binibilang mula sa unang nakikitang "
                               "gasuklay sa ibabaw ng Hawaiʻi"),
    "calendar_help_samoan": ("American Samoa — mga gabing binibilang mula sa unang nakikitang "
                             "gasuklay sa ibabaw ng Pago Pago"),
    "calendar_help_chamorro": ("Guam — mga gabing binibilang mula sa unang nakikitang gasuklay sa "
                               "ibabaw ng Hagåtña"),
    "calendar_help_refaluwasch": ("CNMI — parehong mga gabi, magkasama ang mga pangalang CHamoru at "
                                  "Refaluwasch"),
    "calendar_help_islamic": ("Umm al-Qura — ang petsang Hijri ayon sa sibil na patakaran ng "
                              "Saudi Arabia, kasama ang Ramadan, ang mga Eid, at ang iba pang "
                              "pagdiriwang"),
    "calendar_help_hebrew": ("Ebreo — ang petsa ayon sa nakapirming kalendaryo, kasama ang Rosh "
                             "haShana, Pesaḥ, at ang iba pang pista"),
    "calendar_help_icelandic": ("Misseristal — ang mga linggo ng tag-init at taglamig ng lumang "
                                "kalendaryong Islandes, ang mga buwan nito mula Harpa hanggang "
                                "Einmánuður, at ang mga may-pangalang araw at buwan nito"),
    "calendar_help_almanac": ("Old Farmer's Almanac — paghahalaman ayon sa Buwan at mga solunar "
                              "na panahon"),
    "calendar_help_none": "walang linya ng kalendaryo, anuman ang wika",
    "calendar_help_auto": "burahin ang naka-save na kalendaryo at sundin ang wika",
    "calendar_natural": ("chinese sa --lang zh, japanese sa ja, korean sa ko, vietnamese sa vi, "
                         "thai sa th, islamic sa fa o ar, hebrew sa he, icelandic sa is; none "
                         "kung hindi"),
    "calendar_set_none": "Pinatay ang kalendaryo; mga linya ng yugto lamang ang natitira sa moon panel",
    "calendar_set_lunisolar": ("Itinakda ang kalendaryo sa {choice}: ipinapakita ng moon ang "
                               "petsang lunar nito, ang panahong solar, at ang susunod na pista sa "
                               "bawat wika"),
    "calendar_set_hawaiian": ("Itinakda ang kalendaryo sa {choice}: pinapangalanan ng moon ang "
                              "bawat gabi — ang pō mahina, ang anahulu nito, at ang payo nito — sa "
                              "bawat wika"),
    "calendar_set_samoan": ("Itinakda ang kalendaryo sa {choice}: pinapangalanan ng moon ang "
                            "bawat gabi ayon sa lunar na kalendaryo ng American Samoa — Masina Fou "
                            "hanggang Masina Maunā — sa bawat wika"),
    "calendar_set_chamorro": ("Itinakda ang kalendaryo sa {choice}: pinapangalanan ng moon ang "
                              "bawat gabi ayon sa lunar na kalendaryo ng Guam — Sinahen Håcha "
                              "hanggang Sinahi — sa bawat wika"),
    "calendar_set_refaluwasch": ("Itinakda ang kalendaryo sa {choice}: pinapangalanan ng moon ang "
                                 "bawat gabi ayon sa lunar na kalendaryo ng CNMI, ang pangalang "
                                 "CHamoru katabi ng Refaluwasch, sa bawat wika"),
    "calendar_set_islamic": ("Itinakda ang kalendaryo sa {choice}: ipinapakita ng moon ang "
                             "petsang Hijri ayon sa kalendaryong Umm al-Qura, ang darating na "
                             "buwan, at ang susunod na pagdiriwang sa bawat wika"),
    "calendar_set_hebrew": ("Itinakda ang kalendaryo sa {choice}: ipinapakita ng moon ang petsang "
                            "Ebreo, ang darating na buwan, at ang susunod na pista sa bawat wika"),
    "calendar_set_icelandic": ("Itinakda ang kalendaryo sa {choice}: ipinapakita ng moon ang "
                               "linggo ng tag-init o taglamig, ang buwan, at ang mga "
                               "may-pangalang araw at buwan ng lumang kalendaryong Islandes sa "
                               "bawat wika"),
    "calendar_set_thai": ("Itinakda ang kalendaryo sa {choice}: ipinapakita ng moon ang petsang "
                          "lunar nito, ang darating na วันพระ, at ang susunod na pista sa bawat "
                          "wika"),
    "calendar_set_almanac": ("Itinakda ang kalendaryo sa {choice}: ipinapakita ng moon ang "
                             "patakaran sa paghahalaman ng Old Farmer's at ang mga solunar na "
                             "panahon ng araw sa bawat wika"),
    "calendar_auto": ("Itinakda ang kalendaryo sa auto (chinese sa --lang zh, japanese sa ja, "
                      "korean sa ko, vietnamese sa vi, thai sa th, islamic sa fa o ar, hebrew sa "
                      "he, icelandic sa is; none kung hindi)"),

    # linecast hours
    "hours_description": "Ipakita o itakda ang sistema ng oras na binabasa ng sunshine sa araw",
    "hours_help_halachic": ("ang zmanim ayon sa Gr\"a: pagsikat hanggang paglubog ng araw na "
                            "hinati sa labindalawa, kasama ang mga tanda ng araw"),
    "hours_help_halachic_mga": ("ang zmanim ayon sa Magen Avraham: alot hanggang tzeit, pitumpu't "
                                "dalawang minuto sa magkabilang panig"),
    "hours_help_roman": "labindalawang horae sa araw, apat na vigiliae sa gabi",
    "hours_help_japanese": "不定時法 — anim na koku ng araw at anim ng gabi, ayon sa mga kampana ng Edo",
    "hours_help_islamic": ("ang mga oras ng pagdarasal, Fajr hanggang Isha, ayon sa kumbensiyon ng "
                           "bansa, at ang pag-aayuno sa Ramadan"),
    "hours_help_islamic_hanafi": "pareho, kasama ang Asr ng Hanafi",
    "hours_help_islamic_shafii": "pareho, kasama ang Asr ng Shafi'i",
    "hours_help_method": "ang kumbensiyon ng {name}",
    "hours_help_swahili": ("oras na Swahili: saa 1 asubuhi sa alas-7 ng umaga, saa 1 usiku sa "
                           "alas-7 ng gabi"),
    "hours_help_none": "walang oras, anuman ang wika",
    "hours_help_auto": "burahin ang naka-save na oras at sundin ang wika",
    "hours_natural": "swahili sa --lang sw, kung hindi ay none",
    "hours_run_to_choose": "Patakbuhin ang {commands} para basahin ang araw sa isa sa mga ito.",
    "hours_run_auto": "Patakbuhin ang '{command}' para burahin ang setting.",
    "hours_set_none": "Pinatay ang oras; ang sibil na orasan ang natitira sa sunshine",
    "hours_set_halachic": ("Itinakda ang oras sa {choice}: binabasa ng sunshine ang araw sa "
                           "zmanim ayon sa Gr\"a: labindalawang oras mula pagsikat hanggang "
                           "paglubog ng araw, at ang mga tanda ng araw mula alot hanggang tzeit"),
    "hours_set_halachic_mga": ("Itinakda ang oras sa {choice}: binabasa ng sunshine ang araw sa "
                               "zmanim ayon sa Magen Avraham: labindalawang oras mula alot "
                               "hanggang tzeit, pitumpu't dalawang minuto sa magkabilang panig ng "
                               "Araw"),
    "hours_set_roman": ("Itinakda ang oras sa {choice}: binabasa ng sunshine ang araw sa "
                        "labindalawang horae ng araw at apat na vigiliae ng gabi"),
    "hours_set_japanese": ("Itinakda ang oras sa {choice}: binabasa ng sunshine ang araw sa anim "
                           "na koku ng araw at ng gabi, 明六つ hanggang 暮六つ, gaya ng pagtugtog "
                           "ng mga kampana ng Edo"),
    "hours_set_islamic": ("Itinakda ang oras sa {choice}: binabasa ng sunshine ang araw sa mga "
                          "oras ng pagdarasal, Fajr hanggang Isha, ayon sa kumbensiyon ng bansa, at "
                          "ang pag-aayuno sa Ramadan"),
    "hours_set_swahili": ("Itinakda ang oras sa {choice}: binabasa ng sunshine ang araw sa oras "
                          "na Swahili: labindalawang oras mula alas-6 ng umaga at labindalawa mula "
                          "alas-6 ng gabi, saa 1 asubuhi sa alas-7"),
    "hours_set_islamic_hanafi": ("Itinakda ang oras sa {choice}: binabasa ng sunshine ang araw sa "
                                 "mga oras ng pagdarasal na may mas huling Asr ng paaralang "
                                 "Hanafi"),
    "hours_set_islamic_shafii": ("Itinakda ang oras sa {choice}: binabasa ng sunshine ang araw sa "
                                 "mga oras ng pagdarasal na may Asr ng paaralang Shafi'i, anuman "
                                 "ang bansa"),
    "hours_set_method": ("Itinakda ang oras sa {choice}: binabasa ng sunshine ang araw sa mga oras "
                         "ng pagdarasal ayon sa kumbensiyon ng {name}, anuman ang bansa"),
    "hours_auto": "Itinakda ang oras sa auto (swahili sa --lang sw, kung hindi ay none)",

    # linecast culture
    "culture_description": ("Ipakita o itakda ang kultura ng langit na iginuguhit ng sky: "
                            "kaninong mga konstelasyon at pangalan ng bituin ang ginagamit nito"),
    "culture_help_none": "ang langit ng IAU, anuman ang wika",
    "culture_help_auto": "burahin ang naka-save na kultura at sundin ang wika",
    "culture_natural": "chinese sa --lang zh; ang langit ng IAU kung hindi",
    "culture_run_to_fix": ("Patakbuhin ang 'linecast culture NAME' para ipirmi ang isa; "
                           "inililista ang mga ito ng 'linecast culture --help'."),
    "culture_set_none": "Pinatay ang kultura; ang mga konstelasyon at pangalan ng IAU ang natitira sa sky",
    # {title} in brackets, where it stands as it is
    "culture_set": ("Itinakda ang kultura sa {choice} ({title}): iginuguhit ng sky ang mga "
                    "konstelasyon at pangalan ng bituin nito sa bawat wika"),
    "culture_auto": "Itinakda ang kultura sa auto (chinese sa --lang zh; ang langit ng IAU kung hindi)",
}


DOCTOR = {
    "paths": "mga path",
    "terminal": "terminal",
    "preferences": "mga kagustuhan",
    "environment": "environment",
    "providers": "mga provider",
    "version": "bersiyon",
    "platform": "plataporma",
    "install": "pag-install",
    "settings": "setting",
    "cache": "cache",
    "map_tiles": "tile ng mapa",
    "color": "kulay",
    "size": "laki",
    "icons": "icon",
    "glyph_check": "suri ng glyph",
    "glyph_width": "lapad ng glyph",
    "theme": "tema",
    "right_to_left": "kanan-pakaliwa",
    "script_check": "suri ng titik",
    "units": "yunit",
    "wind": "hangin",
    "clock": "orasan",
    "dewpoint": "punto ng hamog",
    "week": "linggo",
    "dates": "petsa",
    "digits": "digit",
    "location": "lokasyon",
    "language": "wika",
    "calendar": "kalendaryo",
    "culture": "kultura",
    "hours": "oras",
    "install_temporary": "pansamantala (get.sh); `pip install linecast` para mapanatili ito",
    "settings_exists": "umiiral; {keys}",
    "settings_ignored": "{name} (hindi pinansin)",
    "settings_no_keys": "walang key",
    "not_created": "hindi pa nagagawa",
    "cache_exists": "umiiral; {count} file, {size}",
    "more_than": "higit sa {count}",
    "cache_writable": "nasusulatan",
    "cache_not_writable": "HINDI nasusulatan ({reason})",
    "map_tiles_size": "{size} doon (hangganan {cap}, nililinis kapag nagsimula ang maps)",
    "cache_legacy": ("ang mas lumang lokasyon; ang ~/Library/Caches/linecast ang papalit kapag "
                     "naalis na ito"),
    "size_unknown": "hindi alam (hindi terminal)",
    "unset": "hindi nakatakda",
    "set": "nakatakda",
    "not_tty": "hindi tty ang stdout",
    "theme_classic": "nakapirming palette (--classic-colors)",
    "theme_probed": "palette ng terminal (sinuri)",
    "theme_not_tty": "nakapirming palette (hindi sinuri: hindi tty ang stdout)",
    "theme_no_answer": "nakapirming palette (hindi sumagot ang terminal sa pagsusuri)",
    "theme_tmux": ("nasa loob ng {name}; kailangan ng tmux 3.6 o mas bago para maipasa ang palette "
                   "ng terminal"),
    "icons_nerd": "nerd font (kasama na ang mga glyph sa terminal na ito)",
    "icons_emoji": ("emoji (interactive na terminal; patakbuhin ang 'linecast icons nerd' kung "
                    "Nerd Font ang font mo)"),
    "icons_plain_not_tty": "plain (hindi tty ang stdout)",
    "icons_plain_console": ("plain (hindi alam kung kayang gumuhit ng emoji ang console na ito; "
                            "pumipili ng set ang 'linecast icons')"),
    "glyphs_measured": "sariling sagot ng terminal na ito",
    "glyphs_assumed": "ipinagpalagay; hindi sumagot ang terminal sa pagsusuri",
    "bidi_off": "hindi inaayos (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("ang terminal (LINECAST_BIDI=terminal) ang nag-aayos ng bawat piraso at "
                          "nagdudugtong ng mga titik, kung saan inilalatag ito ng linecast"),
    "bidi_terminal_known": ("ang {terminal} ang nag-aayos ng bawat piraso at nagdudugtong ng mga "
                            "titik, kung saan inilalatag ito ng linecast"),
    "bidi_misplaces": ("masyadong pakanan iginuguhit ng {terminal} ang kasunod ng tekstong "
                       "kanan-pakaliwa, na hindi maitatama ng linecast: para sa Persa, Arabe, o "
                       "Ebreo, gumamit ng ibang terminal"),
    "bidi_reads_backwards": ("kung pabaligtad ang basa ng Persa, Arabe, o Ebreo, patay ang "
                             "sariling bidi rendering ng terminal: itakda ang "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("ang linecast ang nag-aayos at nagdudugtong ng mga titik, at hinihiling sa "
                      "terminal na iguhit ang mga ito gaya ng pagkakapadala"),
    "bidi_tmux": ("sa loob ng tmux, umaabot lang ang hiling sa panlabas na terminal kapag may "
                  "'set -g allow-passthrough on'"),
    "tides_units": "taog at kati {units} ({source})",
    "location_auto": "auto (IP geolocation)",
    "nothing_set": "walang nakatakda",
    "providers_skipped": "nilaktawan (--offline)",
}
