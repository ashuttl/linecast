"""Romanian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Română"


SETTINGS = {
    "decimal": ",",
    "plural": "romanian",
}


DAY_NAMES = ["lun", "mar", "mie", "joi", "vin", "sâm", "dum"]


FULL_DAY_NAMES = ["luni", "marți", "miercuri", "joi", "vineri", "sâmbătă", "duminică"]


MONTHS = ["ian", "feb", "mar", "apr", "mai", "iun",
          "iul", "aug", "sep", "oct", "noi", "dec"]
FULL_MONTHS = ["ianuarie", "februarie", "martie", "aprilie", "mai", "iunie",
               "iulie", "august", "septembrie", "octombrie", "noiembrie", "decembrie"]


# The Romanian Wikipedia's Calendarul iranian writes the months as
# English does.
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


MOON_PHASES = ["Lună nouă", "Semilună crescătoare", "Primul pătrar", "Lună gibboasă crescătoare",
               "Lună plină", "Lună gibboasă descrescătoare", "Ultimul pătrar", "Semilună descrescătoare"]


HELP = {
    "settings": "setări",
    "save_settings": "Salvează modificările",
    "unsaved": "nesalvat",
    "saved": "salvat",
    "settings_saved": "Salvat ca implicit.",
    "hint_colors": "culori",
    "hint_mode": "mod",
    "hint_view": "schimbă vederea",
    "weather_views": "vedere prognoză / lună / an",
    "month_colors": "temperatură / abatere de la medie",
    "history_refresh": "actualizează istoricul orar",
    "hint_help": "ajutor",
    "key_wheel": "rotiță",
    "key_space": "spațiu",
    "key_hover": "cursor",
    "key_click": "clic",
    "key_drag": "tragere",
    "key_enter": "enter",
    "forecast": "răsfoiește prognoza",
    "now": "înapoi la prezent",
    "alert": "citește o avertizare",
    "radar_hover": "citește avertizările, temperatura și vântul",
    "browser": "deschide avertizarea în browser",
    "refresh": "reîmprospătează prognoza",
    "time30": "mută timpul cu 30 de minute",
    "time15": "mută timpul cu 15 minute",
    "year": "vedere zi / an",
    "bar_colors": "culorile barelor",
    "sun_times": "orele răsăritului și apusului",
    "turn_moon": "rotește Luna",
    "hide_text": "ascunde / arată textul",
    "calendar": "vedere disc / calendar",
    "months": "o lună înainte sau înapoi",
    "years": "un an înainte sau înapoi",
    "days": "o zi înainte sau înapoi",
    "ends": "început / sfârșit",
    "tide_views": "vedere zi / lună / an / alcătuire",
    "tide_views_no_year": "vedere zi / lună",
    "tide_times": "nivelul apei la acea oră",
    "moon_times": "faza și orele de răsărit / apus",
    "day": "deschide ziua în vederea disc",
    "look": "privește în jur",
    "target": "la țintă; din nou, la ora răsăritului",
    "figures": "figurile / numele constelațiilor",
    "cultures": "tradiții ale cerului",
    "calendars": "calendare tradiționale",
    "play_time": "derulează timpul: oră / zi / săptămână pe secundă",
    "compass": "privește spre N, NE, E, SE, S, SV, V, NV",
    "zenith": "privește drept în sus",
    "moon": "privește spre Lună când e pe cer",
    "frames": "cadru cu cadru și pauză",
    "play": "redare / pauză (pauza revine la prezent)",
    "temperature": "stratul de temperatură",
    "wind": "stratul de vânt",
    "alerts": "stratul de avertizări",
    "theme": "alege tema",
    "satellite": "radar / satelit",
    "help_title": "taste",
    "help_close": "esc închide",
    "help_pan": "deplasează",
    "help_hover": "identifică",
    "help_zoom": "zoom",
    "help_search": "caută",
    "help_keys": "această listă",
    "help_quit": "ieși",
}


WEATHER = {
    "month_temperature": "Temperatură orară",
    "month_departure": "Abatere de la media orară din {span}",
    "month_from_average": "{value} față de medie",
    "month_at_average": "medie",
    "month_estimate": "Estimare recentă a modelului",
    "month_repeat": "Oră repetată: media celor două valori",
    "month_small": "Această vedere necesită cel puțin {cols} de coloane și {rows} de rânduri.",
    "month_loading": "Se încarcă istoricul orar…",
    "month_unavailable": "Istoricul orar nu este disponibil.",
    "month_partial": "O parte din istoricul orar nu este disponibilă.",
    "month_average": "Medie: aceeași oră, date la cel mult șapte zile distanță, zece ani.",
    "month_rows": "Două zile pe rând în terminale scunde; treceți cursorul pentru ambele.",
    "month_missing": "Orele lipsă rămân goale; pentru cele repetate se calculează media.",
    "month_extremes": "Coloana din dreapta: valorile orare minimă și maximă din fiecare rând.",
    "today": "Azi",
    "today_short": "azi",
    "forecast_stale": "Această prognoză e veche ({day}); una mai nouă nu a putut fi obținută.",
    "forecast_stale_at": "Această prognoză e veche ({day}); una mai nouă nu a putut fi obținută la {time}.",
    "forecast_fetching": "Se obține o prognoză mai nouă…",
    "loading": "Se încarcă",
    "alerts_unavailable": "Avertizările nu au putut fi verificate.",
    "alerts_stale": "Avertizări actualizate la {when}; altele mai noi nu au putut fi obținute.",
    "retry_run": "Rulați din nou pentru a reîncerca.",
    "retry_key": "Apăsați r pentru a reîncerca.",
    "credit_forecast": "Date meteo: {source}",
    "credit_alerts": "Avertizări: {source}",
    "credit_current": "Starea vremii: {source}",
    "credit_observed": "Observat la {time} la {place}, la {distance}",
    "precip_inch": "″",
    "metric_unit_sep": "\u00a0",
    "feels": "resimțit",
    "wind": "Vânt",
    "gusts": "rafale",
    "humidity": "Umiditate",
    "chance": "{p} șanse",
    "chance_of": "{p} șanse de {what}",
    "amount_between": "{amount} între {a} și {b}",
    "amount_all_day": "{amount} pe parcursul zilei",
    "cloud": "Nebulozitate {p}",
    "heaviest_around": "cel mai intens în jur de {time}",
    "dew_pt": "P. rouă",
    "uv": "UV",
    "aqi": "AQI",
    "until": "până la {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Umiditatea ridicată face să pară mai cald",
    "feels_sun": "Soarele face să pară mai cald",
    "feels_wind": "Vântul face să pară mai rece",
    "feels_dry": "Aerul uscat face să pară mai rece",
    "same_temp": "apropiată de cea de {ref_day}",
    "bit_warmer": "puțin mai ridicată decât cea de {ref_day}",
    "bit_cooler": "puțin mai scăzută decât cea de {ref_day}",
    "warmer": "mai ridicată decât cea de {ref_day}",
    "cooler": "mai scăzută decât cea de {ref_day}",
    "much_warmer": "mult mai ridicată decât cea de {ref_day}",
    "much_cooler": "mult mai scăzută decât cea de {ref_day}",
    "today_subj": "Maxima de azi",
    "tomorrow_subj": "Maxima de mâine",
    "yesterday": "ieri",
    "today_ref": "azi",
    "will_be": "{subject} va fi {comparison}",
    # The kind of precipitation is an indefinite noun ("ploaie"), so a
    # sentence with a verb takes the noun with its article, {desc_def}:
    # "Ploaia încetează în jurul orei 17:00"; the rest are notes.
    "ending": "{desc_def} încetează {time}",
    "continuing": "{desc} toată ziua",
    "ending_becoming": "{desc}, apoi {peak} {peak_time}, iar precipitațiile încetează {time}",
    "continuing_becoming": "{desc}, apoi {peak} {peak_time}, tot restul zilei",
    "starting": "probabil {desc} {time}",
    "starting_becoming": "probabil {desc} {time}, apoi {peak} {peak_time}",
    "shortly": "în curând",
    "in_about_an_hour": "peste aproximativ o oră",
    "in_a_couple_hours": "peste câteva ore",
    "around": "în jurul orei {time}",
    "around_noon": "în jurul prânzului",
    # Tomorrow's hours, and noon and midnight by name
    "around_tomorrow": "mâine în jurul orei {time}",
    "around_midnight": "în jurul miezului nopții",
    "around_noon_tomorrow": "mâine în jurul prânzului",
    # A span of hours in one day.  "Ora" goes with a figure and not
    # with a name, so each hour carries its own words: "de la ora 7:00
    # până la ora 10:00", "de la ora 21:00 până la miezul nopții", "de
    # la prânz până la ora 14:00"
    "span_hours": "{start} {end}",
    "span_hours_tomorrow": "mâine {start} {end}",
    "hour_from": "de la ora {time}",
    "hour_to": "până la ora {time}",
    "noon_from": "de la prânz",
    "noon_to": "până la prânz",
    "midnight_from": "de la miezul nopții",
    "midnight_to": "până la miezul nopții",
    "same_time": "tot atunci",
    # After "până", a deadline the sentence before has named
    "same_time_by": "atunci",
    "overnight": "peste noapte",
    "early_tomorrow_morning": "mâine dimineață devreme",
    "tomorrow_morning": "mâine dimineață",
    "tomorrow_afternoon": "mâine după-amiază",
    "tomorrow_evening": "mâine seară",
    "on_day": "{day}",
    "past_precip": "{amt} de {ptype} în ultimele 24\u00a0h",
    "snow": "zăpadă",
    "rain": "ploaie",
    "mixed_precip": "precipitații mixte",
    "Snow": "Zăpadă",
    "Rain": "Ploaie",
    "Mix": "Mixte",
    # The badge of a warning (avertizare) the feed gave no name
    "alert_unnamed": "Necunoscută",
    "q_to_close": "q pentru a închide",
    "o_to_open": "o pentru a deschide în browser",
    "scroll": "derulare",
    "space_to_now": "spațiu pentru a reveni la prezent",
    "hist_near_avg": "aproape de medie",
    "hist_above_avg": "cu {diff} peste medie",
    "hist_below_avg": "cu {diff} sub medie",
    "avg": "medie",
    "of_water": "{amt} de apă",
    "degrees": "{n}\u00a0grade",
    "warmer_by": "cu {diff} mai ridicată decât cea de {ref_day}",
    "cooler_by": "cu {diff} mai scăzută decât cea de {ref_day}",
    "starting_chance": "posibil {desc} {time}",
    "starting_chance_becoming": "posibil {desc} {time}, apoi {peak} {peak_time}",
    "starting_sure": "{desc} {time}",
    "starting_sure_becoming": "{desc} {time}, apoi {peak} {peak_time}",
    # The end of a run still to come, after its start
    "starting_ending": "{sentence}, până {time}",
    "continuing_night": "{desc} toată noaptea",
    "continuing_night_becoming": "{desc}, apoi {peak} {peak_time}, tot restul nopții",
    "more_later": "{desc_def} revine {time}",
    # The snowfall as a sentence gives it, {amount} below; under an
    # inch with the mark the other inches take
    "snow_about": "circa {amt}",
    "snow_about_inch": "circa 1″",
    "snow_under_inch": "mai puțin de 1″",
    "snow_by": "{amount} de zăpadă până {time}",
    "snow_first": "mai întâi {amount} de zăpadă",
    "snow_more_ending": "{sentence}, după încă {amount}",
    "snow_more_by": "{sentence}, încă {amount} până {time}",
    "snow_in_all": "{sentence}, {amount} în total",
    "fog_ending": "ceața se risipește {time}",
    "fog_continuing": "ceață toată ziua",
    "fog_continuing_night": "ceață toată noaptea",
    "fog_starting": "ceață {time}",
    "fog_starting_ending": "ceață {time}, care se va risipi {end}",
    "then_early_morning": "dimineața devreme",
    "then_morning": "dimineața",
    "then_later_morning": "mai târziu în cursul dimineții",
    "then_afternoon": "după-amiaza",
    "then_later_afternoon": "mai târziu în cursul după-amiezii",
    "then_evening": "seara",
    "then_later_evening": "mai târziu în cursul serii",
    "this_morning": "azi-dimineață",
    "this_afternoon": "azi după-amiază",
    "this_evening": "diseară",
    "tonight": "la noapte",
    "sky_clearing": "cerul se înseninează {time}",
    "sky_clouding": "cerul se înnorează {time}",
    "on_full_day": "{day}",
    "rain_next_chance": "posibil {desc} {time}",
    "rain_next_likely": "probabil {desc} {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "{first} și {second}",
    "from_day_to_day": "de {first} până {last}",
    "rain_run_heaviest": "{sentence}, mai ales {day}",
    "tomorrow_and_day": "mâine și {second}",
    "from_tomorrow_to_day": "de mâine până {last}",
    "on_tomorrow": "mâine",
    "rain_run_with": "{sentence}, cu {with} {day}",
    "rain_run_then": "{sentence}, apoi {with} {day}",
    "rain_run_heaviest_with": "{sentence}, mai ales {day}, cu {with}",
    "gusts_to": "rafale de până la {speed} {time}",
    "with_gusts": "{sentence}, cu rafale de până la {speed}",
    "freeze_tonight": "îngheț {time}, până la {temp}",
    "freeze_light": "îngheț {time}",
    "feels_ahead_hot": "temperatura resimțită va urca până la {temp} {time}",
    "feels_ahead_hot_humid": "din cauza umidității ridicate, temperatura resimțită va urca până la {temp} {time}",
    "feels_ahead_hot_sun": "din cauza soarelui, temperatura resimțită va urca până la {temp} {time}",
    "feels_ahead_cold": "temperatura resimțită va coborî până la {temp} {time}",
    "feels_ahead_cold_wind": "din cauza vântului, temperatura resimțită va coborî până la {temp} {time}",
    "degrees_one": "{n}\u00a0grad",
    "degrees_many": "{n}\u00a0de grade",
    "will_be_then": "Maxima va fi {comparison}",
    "high_up_to": "temperatura va urca până la {temp} {time}",
    "high_only_up_to": "temperatura nu va trece de {temp} {time}",
    "highs_warmer": "vremea se încălzește {day}",
    "highs_cooler": "vremea se răcește {day}",
    "highs_much_warmer": "vremea se încălzește mult {day}",
    "highs_much_cooler": "vremea se răcește mult {day}",
    "highs_then_cooler": "{change}, apoi se răcește din nou {then}",
    "highs_then_warmer": "{change}, apoi se încălzește din nou {then}",
    "more_later_pl": "{desc_def} revin {time}",
}


CONDITIONS = {
    0: "Senin", 1: "Mai mult senin", 2: "Cer variabil", 3: "Cer acoperit",
    45: "Ceață", 48: "Ceață cu chiciură",
    51: "Burniță slabă", 53: "Burniță", 55: "Burniță puternică",
    56: "Burniță înghețată", 57: "Burniță înghețată",
    61: "Ploaie slabă", 63: "Ploaie", 65: "Ploaie puternică",
    66: "Ploaie înghețată", 67: "Ploaie înghețată",
    71: "Ninsoare slabă", 73: "Ninsoare", 75: "Ninsoare puternică", 77: "Măzăriche",
    80: "Averse slabe", 81: "Averse", 82: "Averse puternice",
    85: "Averse de ninsoare", 86: "Averse puternice de ninsoare",
    95: "Furtună", 96: "Furtună", 99: "Furtună",
    "mostly_cloudy": "Mai mult noros",
}


PRECIP = {
    51: "burniță slabă", 53: "burniță", 55: "burniță puternică",
    56: "burniță înghețată", 57: "burniță înghețată",
    61: "ploaie slabă", 63: "ploaie", 65: "ploaie puternică",
    66: "ploaie înghețată", 67: "ploaie înghețată",
    71: "ninsoare slabă", 73: "ninsoare", 75: "ninsoare puternică", 77: "măzăriche",
    80: "averse slabe", 81: "averse", 82: "averse puternice",
    85: "averse de ninsoare", 86: "averse puternice de ninsoare",
    95: "furtună", 96: "furtună", 99: "furtună",
}


PRECIP_CLASSES = {"_pl": {80, 81, 82, 85, 86}}


PRECIP_DEFINITES = {
    51: "burnița slabă", 53: "burnița", 55: "burnița puternică",
    56: "burnița înghețată", 57: "burnița înghețată",
    61: "ploaia slabă", 63: "ploaia", 65: "ploaia puternică",
    66: "ploaia înghețată", 67: "ploaia înghețată",
    71: "ninsoarea slabă", 73: "ninsoarea", 75: "ninsoarea puternică",
    77: "măzărichea",
    80: "aversele slabe", 81: "aversele", 82: "aversele puternice",
    85: "aversele de ninsoare", 86: "aversele puternice de ninsoare",
    95: "furtuna", 96: "furtuna", 99: "furtuna",
}


PRECIP_RUNS = {95: "furtuni", 96: "furtuni", 99: "furtuni"}


LOCATIONS = {
    "locations": "Locuri",
    "add": "Adaugă un loc",
    "clear": "Șterge locurile recente",
    "loading": "Se încarcă {name}…",
    "failed": "Nu s-a putut încărca vremea pentru {name}. Încercați din nou.",
    "save": "Setează {name} ca implicit",
    "saved": "{name} este locul implicit pentru toate vizualizările.",
    "save_failed": "Nu s-a putut salva locul implicit. Încercați din nou.",
    "place_failed": "Nu s-a putut încărca {name}. Încercați din nou.",
}


RADAR = {
    "loading": "se încarcă…",
    "hint": "spațiu redare/pauză · scroll/←→ pas · +/- zoom · trage / wasd · 1 temp · 2 vânt · c temă · v satelit · q ieși",
    "theme": "temă",
    "now": "acum",
    "near": "{dist} {unit} {dir} de {name}",
    "compass": "N NE E SE S SV V NV",
    "forecast": "prognoză",
    "echo_pct": "{pct}% ecou",
    "cloud_pct": "{pct}% nori",
    "water": "apă",
    "radar_unavailable": "radar indisponibil ({err})",
    "credit_model": "Model de precipitații: {source} (fără radar aici)",
    "no_frames": "niciun cadru radar",
}


MAPS = {
    "hint": "wasd · v vedere · / caută · ? ajutor",
    "hint_route": "r traseu · n șterge",
    "credit_terrain": "Teren: {source}",
    "credit_lights": "Lumini: {source}",
    "credit_clouds": "Nori: {source}",
    # Bathymetry, the word for the measured depths of seas and lakes
    "credit_lake_depths": "Batimetrie: {source}",
    "credit_directions": "Trasee: {source}",
    "unavailable": "terenul nu este disponibil ({err})",
    "streets_unavailable": "dalele străzilor nu sunt disponibile ({err})",
    "offline": "fără dale",
    "mode_terrain": "teren",
    "mode_street": "străzi",
    # The place can be "23 km NE de Boston", so it stands after a colon
    "sun_over": "soarele la zenit: {place}",
    "search_prompt": "caută un loc",
    "search_dest_prompt": "caută destinația",
    "search_origin_prompt": "caută punctul de plecare",
    "search_hint": "↑↓ alege · enter mergi · esc închide",
    "search_none": "niciun rezultat",
    "search_error": "căutarea nu este disponibilă",
    "dir_wait": "se calculează traseul…",
    "dir_none": "niciun traseu",
    "dir_unavailable": "traseele nu sunt disponibile",
    "profile_car": "cu mașina",
    "profile_bike": "cu bicicleta",
    "profile_foot": "pe jos",
    "dir_from": "de la",
    "dir_to": "până la",
    "dir_mode": "mod",
    "steps_hint": "↑↓ pas · esc închide",
    "help_zoom_pointer": "zoom la cursor",
    "help_reset": "înapoi la început",
    "help_view": "străzi · teren",
    "help_labels": "etichete și linii",
    "help_sky": "lumina zilei · nori",
    "sky_daylight": "lumina zilei",
    "sky_clouds": "nori",
    "help_spin": "rotește globul",
    "help_directions": "traseu",
    "help_origin": "setează punctul de plecare",
    "help_profile": "mod de deplasare",
    "poi_airport": "aeroport",
    "poi_peak": "vârf",
    "poi_station": "gară",
    "poi_hospital": "spital",
    "poi_civic": "instituție · școală",
    "poi_lodging": "cazare",
    "poi_notable": "muzeu · obiectiv turistic",
    "poi_worship": "lăcaș de cult",
    "poi_ferry": "feribot · port",
    "poi_other": "loc",
    "poi_capital": "capitală",
    "hov_motorway": "autostradă",
    "hov_ramp": "bretea",
    "hov_trunk": "drum expres",
    "hov_primary": "drum principal",
    "hov_secondary": "drum secundar",
    "hov_minor": "stradă",
    "hov_service": "drum de serviciu",
    "hov_path": "potecă",
    "hov_rail": "cale ferată",
    "hov_transit": "linie de transport public",
    "hov_ferry": "feribot",
    "hov_river": "râu",
    "hov_stream": "pârâu",
    "hov_runway": "pistă",
    "hov_taxiway": "cale de rulare",
    "hov_border": "graniță",
    "hov_coast": "țărm",
    "hov_water": "apă",
    "hov_park": "parc",
    "hov_building": "clădire",
    "hov_urban": "zonă construită",
}


TIDES = {
    "space_to_now": "spațiu pentru a reveni la prezent",
    "waves": "Valuri",
    "swell": "Hulă",
    "water": "Apă",
    "tide_model": "Model de maree Open-Meteo",
    "model_point": "Model de maree",
    "station_id": "Stația {id}",
    "loading": "Se încarcă",
    "no_tides": "Nu există prognoză de maree pentru {name}.",
    "load_failed": "Nu s-au putut încărca mareele pentru {name}. Încercați din nou.",
    "high": "Flux",
    "low": "Reflux",
    "no_data": "Fără date de maree",
    "flood_stage": "cota de inundație",
    "highest_on": "maxima {h} pe {date}",
    "predicted": "prognozat",
    "measured": "măsurat",
    "modeled": "modelat",
    "makeup_headline": "Ce pune mareea în mișcare aici",
    "makeup_twice": "De două ori pe zi",
    "makeup_once": "O dată pe zi",
    "makeup_moon": "Luna",
    "makeup_sun": "Soarele",
    "makeup_distance": "Distanța până la Lună",
    "makeup_moon_tilt": "Declinația Lunii",
    "makeup_sun_tilt": "Declinația Soarelui",
    "makeup_key_size": "Fiecare înălțime e jumătate din diferența flux–reflux dată de acea cauză.",
    "makeup_key_gain": "× o compară cu cea dată de aceeași cauză într-un ocean idealizat.",
    "makeup_key_sea": "Forma și adâncimea mării schimbă înălțimea atinsă aici.",
    "makeup_key_phases": "lună nouă, plină",
    "makeup_mark_near": "p",
    "makeup_key_near": "Luna cel mai aproape",
    "makeup_key_far": "cel mai la nord, la sud",
    "makeup_key_equator": "deasupra ecuatorului",
}


SUNSHINE = {
    "today": "azi",
    # Romanian puts "de" between a count of twenty or more and its
    # noun: "peste 3 zile", "peste 21 de zile".
    "in_day": "peste {n} zi",
    "in_days_few": "peste {n} zile",
    "in_days": "peste {n} de zile",
    "day_ago": "acum {n} zi",
    "days_ago_few": "acum {n} zile",
    "days_ago": "acum {n} de zile",
    "sky_night": "noapte",
    "sky_astronomical": "crepuscul astronomic",
    "sky_nautical": "crepuscul nautic",
    "sky_civil": "crepuscul civil",
    "sky_day": "zi",
    "midnight_sun": "soare de miezul nopții",
    "polar_night": "noapte polară",
    "solar_noon": "amiază solară",
    "sunrise": "răsărit",
    "sunset": "apus",
}


HOURS = {"night": "noapte", "in_time": "peste {dur}", "koku": "1 koku", "fast": "post",
         "midnight": "miezul nopții", "iftar": "iftar",
         "candles": "lumânări", "candle_lighting": "aprinderea lumânărilor"}


# The animals of the hours have their names in ZODIAC, in the genitive
EDO_HOURS = {
    "ake_mutsu": "șase la zori",
    "ake_mutsu_full": "șase la zori, ora Iepurelui",
    "asa_itsutsu": "cinci dimineața",
    "asa_itsutsu_full": "cinci dimineața, ora Dragonului",
    "asa_yotsu": "patru dimineața",
    "asa_yotsu_full": "patru dimineața, ora Șarpelui",
    "hiru_kokonotsu": "nouă la amiază",
    "hiru_kokonotsu_full": "nouă la amiază, ora Calului",
    "hiru_yatsu": "opt ziua",
    "hiru_yatsu_full": "opt ziua, ora Caprei",
    "yuu_nanatsu": "șapte seara",
    "yuu_nanatsu_full": "șapte seara, ora Maimuței",
    "kure_mutsu": "șase la amurg",
    "kure_mutsu_full": "șase la amurg, ora Cocoșului",
    "yoru_itsutsu": "cinci noaptea",
    "yoru_itsutsu_full": "cinci noaptea, ora Câinelui",
    "yoru_yotsu": "patru noaptea",
    "yoru_yotsu_full": "patru noaptea, ora Porcului",
    "yoru_kokonotsu": "nouă la miezul nopții",
    "yoru_kokonotsu_full": "nouă la miezul nopții, ora Șobolanului",
    "yoru_yatsu": "opt noaptea",
    "yoru_yatsu_full": "opt noaptea, ora Boului",
    "akatsuki_nanatsu": "șapte înainte de zori",
    "akatsuki_nanatsu_full": "șapte înainte de zori, ora Tigrului",
}


MOON = {
    "illuminated": "{pct}% iluminată",
    "age": "ziua {age} din {total}",
    "lunar_age": "vârsta Lunii {age} zile",
    "up_now": "Pe cer acum",
    "above_horizon": "{alt}° deasupra orizontului",
    "below_horizon": "Sub orizont",
    "moonrise": "Răsăritul Lunii",
    "moonset": "Apusul Lunii",
    # A count of twenty or more takes "de" before its noun: "peste
    # 3 zile", "peste 21 de zile"; one is "peste 1 zi".
    "in_days": "peste {days} zile",
    "in_days_one": "peste {days} zi",
    "in_days_many": "peste {days} de zile",
    "begins_at_sunset": "începe la apus",
    "in_time": "peste {dur}",
    "year_day": "Ziua {n} din {total}",
    "week_of_summer": "săptămâna {n} a verii",
    "week_of_winter": "săptămâna {n} a iernii",
    "light_of_moon": "Lună în creștere",
    "dark_of_moon": "Lună în descreștere",
    "good_for": "Prielnic: {things}",
    "hold_off": "Amână: {things}",
    "light_good": "semănatul culturilor de suprafață, altoit, transplantat",
    "light_hold": "rădăcinoase",
    "dark_good": "rădăcinoase, tăieri, plivit",
    "dark_hold": "semănatul culturilor de suprafață",
    "solunar_major": "Solunar major",
    "solunar_minor": "minor",
    "spring_equinox": "Echinocțiul de primăvară",
    "summer_solstice": "Solstițiul de vară",
    "autumn_equinox": "Echinocțiul de toamnă",
    "winter_solstice": "Solstițiul de iarnă",
    "lunar_date": "luna {month}, ziua {day}",
    "lunar_date_leap": "luna intercalară {month}, ziua {day}",
    "lunar_month_start": "L{month}",
    "thai_month": "luna {month}",
    "thai_waxing": "{month} · în creștere, ziua {day}",
    "thai_waning": "{month} · în descreștere, ziua {day}",
    # ZODIAC holds each animal with its genitive article: "Anul Calului"
    "animal_year": "Anul {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra azi",
    # Romanian Wikipedia writes the era AH, anno Hegirae
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Roș Hodeș {month}",
}


MOON_CALENDARS = {
    "chinese": "chinezesc",
    "japanese": "japonez",
    "korean": "coreean",
    "vietnamese": "vietnamez",
    "thai": "thailandez",
    "hawaiian": "hawaiian",
    "samoan": "samoan",
    "chamorro": "CHamoru",
    "refaluwasch": "refaluwasch",
    "islamic": "islamic",
    "hebrew": "ebraic",
    "icelandic": "islandez",
    "almanac": "Old Farmer's Almanac",
    "none": "niciunul",
}


# Romanian has no settled names.  ro.wikipedia's "Calendarul
# chinezesc" and CRI's Romanian service both list the terms in pinyin
# with a Romanian gloss, and most of these take the gloss from one or
# the other; 清明 is Qingming, as both call it.  Apa ploii, Trezirea
# insectelor, Ninsoarea mică and mare, and Frigul mic are linecast's own
# glosses, with no published Romanian source.
SOLAR_TERMS = {
    "spring_equinox": "Echinocțiul de primăvară",
    "clear_and_bright": "Qingming",
    "grain_rain": "Ploile cerealelor",
    "start_of_summer": "Începutul verii",
    "grain_buds": "Debutul coacerii grânelor",
    "grain_in_ear": "Coacerea cerealelor",
    "summer_solstice": "Solstițiul de vară",
    "minor_heat": "Căldura mică",
    "major_heat": "Căldura mare",
    "start_of_autumn": "Începutul toamnei",
    "end_of_heat": "Sfârșitul căldurii",
    "white_dew": "Roua albă",
    "autumn_equinox": "Echinocțiul de toamnă",
    "cold_dew": "Roua rece",
    "frosts_descent": "Căderea brumei",
    "start_of_winter": "Începutul iernii",
    "minor_snow": "Ninsoarea mică",
    "major_snow": "Ninsoarea mare",
    "winter_solstice": "Solstițiul de iarnă",
    "minor_cold": "Frigul mic",
    "major_cold": "Frigul mare",
    "start_of_spring": "Începutul primăverii",
    "rain_water": "Apa ploii",
    "awakening_of_insects": "Trezirea insectelor",
}


# The Romanian Wikipedia's titles where it has them (Anul Nou Chinezesc,
# Festivalul Qixi); the names the Romanian press gives the Chinese
# festivals; and the countries' own names elsewhere, as English has.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Anul Nou Chinezesc",
    "lantern_festival": "Festivalul Lampioanelor",
    "dragon_boat": "Festivalul Bărcilor-Dragon",
    "qixi": "Festivalul Qixi",
    "mid_autumn": "Festivalul de Mijloc al Toamnei",
    "double_ninth": "Festivalul Chongyang",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Ziua Regilor Hùng",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Festivalul de Mijloc al Toamnei",
    "kitchen_gods": "Ziua Zeilor Bucătăriei",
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


# The counsel itself stays in the Council's English words
PACIFIC_COUNSEL = {
    "source": "Sursa: {site}",
}


# Only in animal_year, so each is the genitive with its article
ZODIAC = {
    "rat": "Șobolanului",
    "ox": "Boului",
    "tiger": "Tigrului",
    "rabbit": "Iepurelui",
    "dragon": "Dragonului",
    "snake": "Șarpelui",
    "horse": "Calului",
    "goat": "Caprei",
    "monkey": "Maimuței",
    "rooster": "Cocoșului",
    "dog": "Câinelui",
    "pig": "Porcului",
}


# The Romanian Wikipedia's Calendarul islamic, without its scholarly
# diacritics (Muḥarram, Rabīʿ I, Șaʿban)
HIJRI_MONTHS = {
    "muharram": "Muharram",
    "safar": "Safar",
    "rabi_al_awwal": "Rabi I",
    "rabi_al_thani": "Rabi II",
    "jumada_al_ula": "Jumada I",
    "jumada_al_thani": "Jumada II",
    "rajab": "Rajab",
    "shaban": "Șaban",
    "ramadan": "Ramadan",
    "shawwal": "Șawwal",
    "dhu_al_qadah": "Dhu al-Qada",
    "dhu_al_hijjah": "Dhu al-Hijja",
}


HIJRI_OBSERVANCES = {
    "new_year": "Anul Nou islamic",
    "ashura": "Așura",
    "mawlid": "Mawlid",
    "ramadan": "Începutul Ramadanului",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Eid al-Fitr",
    "arafah": "Ziua Arafat",
    "eid_adha": "Eid al-Adha",
}


SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Noaptea Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Soarele", "moon": "Luna",
    "mercury": "Mercur", "venus": "Venus", "mars": "Marte",
    "jupiter": "Jupiter", "saturn": "Saturn", "uranus": "Uranus",
    "neptune": "Neptun",
    "facing": "privind spre {dir}",
    "field_of_view": "{deg}° lățime",
    "overhead": "la zenit",
    "planets_none": "nicio planetă pe cer",
    "star": "stea",
    "magnitude": "mag. {mag}",
    "search_prompt": "nume sau număr de catalog",
    "search_none": "nimic cu acest nume",
    "rises_at": "{name} răsare la {time} spre {dir}",
    "never_rises": "{name} nu răsare niciodată de aici",
    "search_jump": "enter din nou pentru a merge la acel moment",
    "tradition": "tradiție",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "belarusă",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "chineză",
    "chinese-modern": "chineză contemporană",
    "hawaiian": "hawaiiană",
    "indian": "vedică (India)",
    "japanese": "stațiile lunare japoneze",
    "mandar": "Mandar",
    "maori": "maori",
    "mongolian": "mongolă",
    "norse": "nordică",
    "romanian": "românească",
    "ruelle": "Ruelle",
    "sami": "sami",
    "siberian": "siberiană",
    "tongan": "tongană",
    "tukano": "Tukano",
    "snt": "occidentală (Sky & Telescope)",
    "rey": "occidentală (H.A.Rey)",
}


# The Romanian Wikipedia's Calendarul ebraic
HEBREW_MONTHS = {
    "nisan": "Nisan",
    "iyar": "Iyar",
    "sivan": "Sivan",
    "tammuz": "Tammuz",
    "av": "Av",
    "elul": "Elul",
    "tishrei": "Tișrei",
    "cheshvan": "Heșvan",
    "kislev": "Kislev",
    "tevet": "Tevet",
    "shevat": "Șvat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roș Hașana",
    "yom_kippur": "Iom Kipur",
    "sukkot": "Sucot",
    "shemini_atzeret": "Șmini Ațeret",
    "simchat_torah": "Simhat Tora",
    "shemini_atzeret_simchat_torah": "Șmini Ațeret / Simhat Tora",
    "hanukkah": "Hanuka",
    "tu_bishvat": "Tu Bișvat",
    "purim": "Purim",
    "pesach": "Pesah",
    "shavuot": "Șavuot",
    "tisha_bav": "Tișa beAv",
}


# The command line.  Help lines describe in the third person, as the
# Romanian GNU tools do ("afișează acest mesaj de ajutor și iese");
# what the reader is asked to do is in the polite plural, as the rest
# of this file has it ("Rulați").  A count of twenty or more takes
# "de" before its noun, so a counted key's own text is that form, with
# _one and _few beside it.
CLI = {
    "or_two": "{first} sau {last}",
    "or_more": "{rest} sau {last}",

    "usage_description": ("linecast {version} — vremea, lumina soarelui, Luna, cerul, mareele, "
                          "radarul și hărțile în terminal"),
    "section_commands": "comenzi",
    "section_settings": "setări (fără valoare afișează setarea, cu o valoare o salvează)",
    "section_housekeeping": "întreținere",
    "usage_epilog": ("Pentru o singură rulare, o opțiune ține locul unei setări: --location "
                     "\"Cluj-Napoca\" sau 41.88,-87.63, --lang fr, --imperial, --24h. Rulați "
                     "orice comandă cu --help pentru opțiunile ei."),
    "moon_tonight": "{icon} {name}, {percent} iluminată",
    "blurb_weather": "Vremea acum, curba temperaturii pe zi, prognoza și avertizările",
    "blurb_sunshine": "Arcul soarelui pe cer, de la zori la amurg, sau pe tot anul",
    "blurb_moon": "Luna cum arată la noapte, răsăritul și apusul ei și un calendar pe o lună",
    "blurb_sky": "Stelele, planetele și Calea Lactee de deasupra, așa cum se văd",
    "blurb_tides": "Graficul mareelor de la cea mai apropiată stație sau, unde nu există, dintr-un model global",
    "blurb_radar": "Radarul meteo pe hartă: ultima oră și următoarea",
    "blurb_maps": "Hărți stradale, relief umbrit și trasee",
    "blurb_link": "Comenzile scurte weather, moon, … alături de linecast",
    "blurb_doctor": "Unde stau fișierele, ce suportă terminalul, ce furnizori răspund",
    "blurb_completion": "Script de completare pentru bash, zsh, fish sau nushell",
    "blurb_location": "Un loc fix, în locul celui sugerat de adresa IP",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: unitatea pentru viteza vântului, indiferent de celelalte unități",
    "blurb_clock": "ceas de 12 sau de 24 de ore",
    "blurb_week": "{choices}: ziua cu care începe săptămâna în calendarul din moon",
    "blurb_dewpoint": ("{choices}: punctul de rouă ca linie estompată în spatele curbei orare a "
                       "temperaturii"),
    "blurb_dates": "{choices}, pentru scrierea datelor (solar-hijri e implicit în persană)",
    "blurb_digits": ("latin (0-9) sau native, pentru scrierea numerelor (native, ۰-۹, e "
                     "implicit în persană)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: calendarul tradițional pe care îl urmează Luna",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong și alte șaptesprezece, sau none: "
                      "tradiția ale cărei constelații le desenează cerul"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili sau none: "
                    "sistemul de ore după care sunshine împarte ziua"),

    "argparse_usage": "utilizare: ",
    "argparse_options": "opțiuni",
    "argparse_positionals": "argumente poziționale",
    "argparse_error": "{prog}: eroare: {message}",

    "help_flag": "afișează acest mesaj de ajutor și iese",
    "version_flag": "afișează versiunea programului și iese",
    "debug_flag": "afișează informații de diagnosticare pe stderr",

    "view_epilog": "Într-o vedere interactivă, apăsați ? pentru taste; Esc închide ajutorul.",
    "group_units_clock_language": "unități, ceas și limbă",
    "group_units_language": "unități și limbă",
    "group_clock_language": "ceas și limbă",
    "group_language": "limbă",
    "group_icons_colors": "pictograme și culori",
    "group_output": "ieșire",
    "group_other": "altele",

    "location_help": "locul, ca 'lat,lng' sau nume de loc",
    "celsius_help": "temperaturi în grade Celsius, indiferent de celelalte unități",
    "fahrenheit_help": "temperaturi în grade Fahrenheit, indiferent de celelalte unități",
    "kn_knots": "kn (noduri)",
    "wind_units_help": ("{choices}\nViteza vântului în această unitate, indiferent de celelalte "
                        "unități. Implicit: mph cu unitățile imperiale; cu cele metrice, m/s în "
                        "limbile ale căror prognoze o folosesc, altfel km/h; 'linecast wind' "
                        "salvează una"),
    "clock_24_help": "ceas de 24 de ore",
    "clock_12_help": "ceas de 12 ore",
    "lang_help": ("{codes}; sau o variantă regională: {variants}\nLimba în care vorbește "
                  "linecast. Implicit: cea a terminalului; 'linecast language' salvează una"),
    "icons_help": ("glife Nerd Font, emoji standard sau Unicode simplu. Implicit: ce poate afișa "
                   "terminalul; 'linecast icons' salvează un set"),
    "classic_colors_help": "o paletă fixă, în locul uneia potrivite culorilor terminalului",
    "print_help": "afișează o singură dată, în locul vederii interactive",
    "width_help": ("lățimea în celule sau în procente din terminal, de ex. 80 sau 50% "
                   "(implică --print)"),
    "height_help": ("înălțimea în celule sau în procente din terminal, de ex. 24 sau 50% "
                    "(implică --print)"),
    "oneline_help": "un singur rând, pentru o bară de stare sau un prompt",
    "prose_help": "afișează prognoza ca text; vine după --oneline când sunt combinate",
    "json_help": "ieșire JSON, pentru programe (implică --print)",
    "search_help": "caută un loc și iese",

    "zoom_invalid": "se așteptau grade peste 0, s-a primit {value}",
    "dimension_invalid": "se aștepta un număr pozitiv de celule sau un procent (0 < % <= 100)",
    "wind_units_invalid": "se aștepta {choices}, s-a primit {value}",
    "flags_together": "{first} nu poate fi combinat cu {second}",
    "size_flags_together": ("--width și --height dau dimensiunea unei vederi; nu pot fi folosite "
                            "cu {flags}"),
    "view_flag_refused_today": ("{flag} nu are ieșire {mode} ({flag} este o vedere; {mode} "
                                "descrie ziua de azi)"),
    "view_flag_refused_now": ("{flag} nu are ieșire {mode} ({flag} este o vedere; {mode} "
                              "descrie momentul de acum)"),

    "weather_metric_help": "unități metrice: grade Celsius, km/h (m/s în limbile care o folosesc), mm",
    "weather_imperial_help": "unități imperiale: grade Fahrenheit, mph, inci",
    "weather_temp_range_help": ("scara graficului de temperatură: un an obișnuit aici (climate), "
                                "doar această prognoză (forecast) sau de la -40 la 50°C (world). "
                                "Implicit: auto, adică climate când fereastra e destul de înaltă"),
    "weather_no_shading_help": "fără umbrirea de zi și de noapte din spatele graficului orar",
    "weather_dewpoint_help": ("punctul de rouă ca linie estompată în spatele curbei orare a "
                              "temperaturii"),
    "weather_year_help": ("deschide vederea anuală: maximele, minimele și precipitațiile față de "
                          "ultimii zece ani (v trece prin prognoză / lună / an)"),
    "weather_month_help": ("deschide temperaturile orare ale lunii curente (săgețile răsfoiesc "
                           "lunile; m comută între temperatură și abatere)"),
    "weather_month_departure_help": ("deschide abaterile lunii curente de la media orară pe "
                                     "zece ani"),

    "tides_metric_help": "înălțimi în metri",
    "tides_imperial_help": "înălțimi în picioare",
    "tides_location_help": ("găsește cea mai apropiată stație de 'lat,lng' sau de un loc, în locul "
                            "locației curente"),
    "tides_station_help": "ID-ul sau numele stației (orice furnizor)",
    "tides_search_help": "caută o stație și iese; fără termen de căutare, la fel ca --nearby",
    "tides_nearby_help": "listează cele mai apropiate stații de maree și iese",
    "tides_month_help": ("deschide vederea lunară: câte un rând cu mareele fiecărei zile (v trece "
                         "prin vederi)"),
    "tides_year_help": ("deschide vederea anuală: amplitudinile zilnice prognozate și extremele "
                        "măsurate, unde există; necesită o sursă cu prognoze pe tot anul"),
    "tides_makeup_help": ("deschide vederea cu ce pune mareea în mișcare: cauzele ei de-a lungul "
                          "lunii, al anului și al ciclului lung al Lunii; necesită o sursă cu "
                          "prognoze pe tot anul"),

    "sunshine_no_text_help": "ascunde textul auxiliar, păstrând locul și ceasul (t comută)",
    "sunshine_year_help": ("deschide vederea anuală: fiecare zi a anului ca o coloană de cer de zi "
                           "și de noapte (v comută între vederi)"),
    "sunshine_dst_help": ("în vederea anuală, arată schimbările de oră ca trepte, fiecare zi cu "
                          "propriul decalaj UTC (implicit: decalajul de azi tot anul)"),
    "sunshine_hours_help": ("{choices}\nÎmparte ziua după orele unei tradiții. Orele de rugăciune "
                            "după o anumită convenție sau școală, cum ar fi islamic-mwl, sunt "
                            "listate în 'linecast hours --help'. Implicit: cele ale limbii, dacă "
                            "are; 'linecast hours' salvează un sistem"),

    "moon_no_text_help": "ascunde textul vederii disc (t comută; calendarul rămâne neschimbat)",
    "moon_month_help": ("deschide vederea lunară: un calendar al fazelor din luna respectivă "
                        "(v comută între vederi)"),
    "moon_calendar_help": ("{choices}\nAdaugă un calendar tradițional și sărbătorile lui sau Old "
                           "Farmer's Almanac. Implicit: calendarul limbii, dacă are; 'linecast "
                           "calendar' salvează unul"),
    "moon_week_start_help": ("ziua cu care începe săptămâna în vederea lunară. Implicit: cea "
                             "folosită de calendarele țării; 'linecast week' salvează una"),

    "sky_facing_help": ("direcția privirii: un punct cardinal (N, NE, E, …) sau un azimut în grade "
                        "(implicit: Luna, dacă e pe cer, altfel o planetă strălucitoare, altfel "
                        "sudul)"),
    "sky_at_help": ("deschide pe un obiect ceresc, după nume sau număr de catalog (Vega, Jupiter, "
                    "Orion, M31), mărit cât să-l încadreze"),
    "sky_fov_help": ("câte grade de cer încap pe lățimea ecranului, de la 6 la 236 (implicit 110; "
                     "zoom în timp real cu + și -)"),
    # UAI is the IAU's Romanian name
    "sky_culture_help": ("{choices}\nDesenează constelațiile și numele de stele ale altei tradiții "
                         "în locul celor ale UAI; c le parcurge în timp real. Implicit: cerul "
                         "limbii, dacă are; 'linecast culture' salvează o tradiție"),

    "radar_metric_help": ("unități metrice: grade Celsius, km/h (m/s în limbile care o folosesc), "
                          "kilometri"),
    "radar_imperial_help": "unități imperiale: grade Fahrenheit, mph, mile",
    "radar_zoom_help": "grade de latitudine afișate de sus până jos (implicit 6)",
    "radar_theme_help": ("{choices}\nScara de culori în care se desenează ploaia și zăpada; t alege "
                         "una în timp real. Implicit: terminal, o scară făcută din paleta "
                         "terminalului"),
    "radar_layer_help": ("{choices}\nCe arată harta: ploaia și zăpada de pe radar sau mozaicul orar "
                         "de nori din satelit; S comută între ele în timp real. Implicit: radar"),
    "radar_layers_help": ("{choices}\nAdăugate peste: temperatura ca nuanță și vântul ca săgeți; "
                          "1 și 2 le comută în timp real. Implicit: niciunul"),
    "radar_source_help": ("librewxr, rainviewer sau iem (NEXRAD, doar SUA): o singură sursă pentru "
                          "cadre, în locul celei alese pentru loc, pentru a compara ce arată "
                          "fiecare"),

    "maps_metric_help": "unități metrice: kilometri și metri",
    "maps_imperial_help": "unități imperiale: mile și picioare",
    "maps_no_text_help": "ascunde antetul și subsolul (t comută; f controlează etichetele)",
    "maps_zoom_help": ("grade de latitudine afișate de sus până jos (implicit 0.05 în vederea "
                       "stradală, 4 pentru relief)"),
    "maps_view_help": ("o hartă stradală (street), relieful (terrain) sau now: globul cu relief, "
                       "lumina zilei și norii, rotindu-se încet, cu textul și etichetele ascunse "
                       "(t, f, spațiu comută). Implicit: street"),
    "maps_to_help": "traseu până la un loc sau 'lat,lng', de la punctul de plecare",
    "maps_from_help": "traseu de la un loc sau 'lat,lng' (implicit: locația curentă)",
    "maps_profile_help": "{choices}: modul de deplasare pe traseu (implicit car)",

    "completion_description": ("Afișează un script de completare pentru shell, care acoperă "
                               "fiecare comandă, opțiune și nume scurt"),
    "completion_epilog": ("Bash și zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: salvați scriptul în "
                          "~/.config/nushell/completions și încărcați-l cu `use` din config.nu; "
                          "acoperă numele scurte create până atunci de `linecast link`."),
    "completion_shell_help": "bash, zsh, fish sau nu (nushell)",
    "completion_unknown_shell": "linecast completion: shell necunoscut '{shell}'",
    "completion_shells": "Se aștepta unul dintre: {shells}",

    "link_description": "Creează (sau șterge) comenzile scurte, ca legături către linecast",
    "link_dir_help": "unde se pun legăturile (implicit: lângă linecast)",
    "link_remove_help": "șterge legăturile create de această comandă",
    "link_in": "în {directory}:",
    "link_linked": "{name}: legătură către linecast",
    "link_copied": "{name}: copie a lui linecast",
    "link_kept": "legate deja: {names}",
    "link_refused": ("{name}: aici e instalat altceva, care rămâne neatins (folosiți în schimb "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} nu se află în PATH.",
    "link_removed": "șterse: {names}",
    "link_none_removed": "nimic de șters",
    "link_not_ours": "{name}: nu este o legătură către linecast, rămâne neatins",
    "link_no_binary": ("linecast link are nevoie de executabilul linecast instalat; rulați-l ca "
                       "`linecast link`, nu prin python -m."),
    "link_not_a_directory": "{directory} nu este un director.",
    "link_cannot_write": ("Nu se poate scrie în {directory}: {reason}. --dir pune legăturile "
                          "într-un director propriu din PATH, de exemplu ~/.local/bin."),

    "unknown_command": "linecast: comandă necunoscută '{command}'",
    "did_you_mean": "Ați vrut să scrieți '{command}'?",
    "run_help": "Rulați 'linecast --help' pentru utilizare.",
    "place_not_found": "Niciun loc nu corespunde căutării „{query}”.",
    "place_off_planet": ("„{query}” nu se află pe planetă: latitudinea merge de la -90 la 90, iar "
                         "longitudinea de la -180 la 180."),
    "search_failed": "Căutarea a eșuat: {error}",
    "location_unknown": "Locația nu a putut fi determinată.",
    "weather_unavailable": "Datele meteo nu au putut fi obținute.",
    # "sau:" padded to the width of "Utilizare:"
    "search_usage_flag": "Utilizare: {prog} --location LAT,LNG",
    "search_usage_or": "      sau: linecast location set LAT,LNG",
    "search_usage": "Utilizare: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: profil invalid '{profile}' — alegeți {choices}",
    "maps_geocoder_unreachable": "maps: niciun serviciu de geocodare nu a putut fi contactat pentru {flag}",
    "radar_unknown_theme": "Temă radar necunoscută: „{theme}”. Teme: {themes}.",
    "radar_unknown_layers": "Strat radar necunoscut în „{layers}”. Straturi: temp, wind.",
    "radar_unknown_layer": "Strat radar necunoscut. Straturi: radar, satellite.",
    "radar_unknown_source": "Sursă radar necunoscută. Surse: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "nu este o direcție: {text}",
    "sky_not_found": "nimic pe cer cu numele {name}",
    "sky_not_found_near": "nimic pe cer cu numele {name}; ați vrut să scrieți {near}?",
    "tides_no_station_matching": ("Nicio stație nu corespunde căutării „{query}”. Încercați "
                                  "`linecast tides --nearby` pentru a lista cele mai apropiate "
                                  "stații."),
    "tides_location_unknown": "Locația pentru căutarea stației de maree nu a putut fi determinată.",
    "tides_no_station": ("Nicio stație de maree pe o rază de 100nm, iar modelul global de maree nu "
                         "acoperă acest loc (în interiorul uscatului?)."),
    "tides_no_station_try": ("Încercați `linecast tides --nearby` pentru a lista cele mai apropiate "
                             "stații sau `linecast tides --station <id sau nume>`."),
    "tides_tidecheck_hint": ("Pentru mai multe stații, setați LINECAST_TIDECHECK_KEY (gratuit la "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} nu este disponibil pentru {station}: această sursă nu are "
                               "prognoze pe tot anul; încercați --month"),
    "tides_nearest": "Cele mai apropiate stații de maree:",
    "tides_more_stations": "... și încă {n}",
    "tides_station_hint": "Folosiți `linecast tides --station <id sau nume>` pentru a deschide una.",
    "tidecheck_used": "TideCheck: cereri gratuite folosite azi (UTC): {used} din {limit}",
    "tidecheck_spent": ("TideCheck: toate cele {limit} de cereri gratuite de azi (UTC) au fost "
                        "folosite; până la resetare, doar rezultate din cache"),
    "tidecheck_spent_few": ("TideCheck: toate cele {limit} cereri gratuite de azi (UTC) au fost "
                            "folosite; până la resetare, doar rezultate din cache"),
    "tidecheck_sent": "TideCheck: {used} de cereri trimise azi (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} cerere trimisă azi (UTC)",
    "tidecheck_sent_few": "TideCheck: {used} cereri trimise azi (UTC)",

    "doctor_description": ("Arată unde își ține linecast fișierele, ce vede din terminal și ce "
                           "furnizori răspund"),
    "doctor_offline_help": "sare peste verificarea furnizorilor",
    "doctor_json_help": "același raport ca un singur obiect JSON, pentru rapoartele de erori",

    # A saved setting is fixed, "fixat", as in "pentru a o fixa"
    "setting_fixed": "fixat",
    "setting_overridden": "Setarea salvată ({saved}) este înlocuită de {source}.",
    "setting_run_to_fix": "Rulați {commands} pentru a o fixa.",
    "setting_run_to_fix_one": "Rulați {commands} pentru a fixa unul.",
    "setting_run_auto_default": "Rulați '{command}' pentru a reveni la valoarea implicită.",
    "setting_run_auto_again": "Rulați '{command}' pentru a urma din nou limba.",
    "setting_run_auto_instead": "Rulați '{command}' pentru a urma în schimb limba.",
    "setting_help_show": "afișează valoarea curentă a setării {name} (implicit)",
    "setting_help_auto_language": "șterge setarea salvată și urmează limba",
    "config_unsaved": "Setările nu au putut fi salvate în {path}: {reason}",
    "config_unreadable": ("fișierul nu a putut fi citit ({error}); corectați-l sau ștergeți-l, apoi "
                          "încercați din nou"),
    "config_not_object": ("fișierul nu conține un obiect JSON; corectați-l sau ștergeți-l, apoi "
                          "încercați din nou"),

    "location_description": "Arată sau setează un loc fix, care înlocuiește geolocalizarea după IP",
    "location_help_set": "salvează un loc fix",
    "location_help_place": "nume de loc sau 'lat,lng'",
    "location_help_auto": "șterge locul fix și folosește geolocalizarea după IP",
    "location_help_search": "listează locurile care corespund unei căutări",
    "location_help_query": "o parte dintr-un nume de loc",
    "location_auto_tag": "auto (geolocalizare după IP)",
    "location_run_auto": "Rulați 'linecast location auto' pentru a reveni la geolocalizarea după IP.",
    "location_set": "Locul a fost setat la {label} ({latlng})",
    "location_auto": "Locul a fost setat la auto (geolocalizare după IP)",

    "language_description": "Arată sau setează limba în care vorbește linecast",
    "language_help_action": ("afișează limba curentă (implicit), salvează un cod de limbă sau auto "
                             "pentru a urma limba terminalului"),
    "language_epilog": ("Limbi: {codes}; variantele regionale {variants}. Funcționează și numele "
                        "unui locale (zh-TW înseamnă zh-Hant, pt_BR înseamnă pt), iar un alt cod "
                        "de două litere se păstrează pentru furnizorii care publică în acea limbă "
                        "(de exemplu avertizările din India), restul rămânând în engleză."),
    "language_invalid": "'{value}' nu este un cod de limbă; alegeți dintre {codes}",
    "language_unspoken": ("nu este una dintre limbile linecast, deci engleză, în afară de ce "
                          "publică un furnizor în ea"),
    "language_default": "implicit",
    "language_pick": "Rulați 'linecast language <code>' pentru a alege una dintre:",
    "language_variants": "sau o variantă regională:",
    "language_run_auto": "Rulați 'linecast language auto' pentru a urma limba terminalului.",
    "language_set": "Limba a fost setată la {code} ({name})",
    "language_auto_locale": "Limba a fost setată la auto ({code} {name}, din {source})",
    "language_auto_english": "Limba a fost setată la auto (engleză)",

    "units_description": "Arată sau setează unitățile de măsură preferate",
    "units_help_metric": "grade Celsius, km/h (m/s în unele limbi), mm și metri peste tot",
    "units_help_imperial": "grade Fahrenheit, mph, inci și picioare peste tot",
    "units_help_auto": "șterge unitățile salvate și le folosește pe cele ale țării",
    "units_auto_unknown": "auto: țară necunoscută, deci metric",
    "units_set_metric": "Unitățile au fost setate la metric (grade Celsius, km/h sau m/s, mm, metri)",
    "units_set_imperial": ("Unitățile au fost setate la imperial (grade Fahrenheit, mph, inci, "
                           "picioare)"),
    "units_auto": "Unitățile au fost setate la auto (metric; imperial în SUA)",

    "wind_description": "Arată sau setează unitatea pentru viteza vântului în weather și radar",
    "wind_help_kmh": "kilometri pe oră, indiferent de celelalte unități",
    "wind_help_ms": "metri pe secundă, indiferent de celelalte unități",
    "wind_help_mph": "mile pe oră, indiferent de celelalte unități",
    "wind_help_kn": "noduri, indiferent de celelalte unități",
    "wind_help_auto": "șterge unitatea salvată pentru vânt și urmează unitățile și limba",
    "wind_auto_tag": "auto: unități {units}, {code}",
    "wind_set": "Viteza vântului a fost setată la {unit}",
    "wind_auto": "Viteza vântului a fost setată la auto (urmează unitățile și limba)",

    # {n} is 12 or 24, and "de" goes before 24 but not 12, so the value
    # is written "format 24 h", as phone settings have it
    "clock_description": "Arată sau setează formatul preferat al ceasului (12 sau 24 de ore)",
    "clock_help_12": "ceas de 12 ore peste tot",
    "clock_help_24": "ceas de 24 de ore peste tot",
    "clock_help_auto": "șterge ceasul salvat și îl folosește pe cel al țării",
    "clock_value": "format {n} h",
    "clock_auto_unknown": "auto: țară necunoscută, deci 24 de ore",
    "clock_set": "Ceasul a fost setat la formatul {n} h",
    "clock_auto": "Ceasul a fost setat la auto (urmează țara)",

    "week_description": "Arată sau setează ziua cu care începe săptămâna în calendarul din moon",
    "week_help_monday": "săptămâna începe lunea, peste tot",
    "week_help_sunday": "săptămâna începe duminica, peste tot",
    "week_help_saturday": "săptămâna începe sâmbăta, peste tot",
    "week_help_auto": "șterge setarea salvată și o folosește pe cea a țării",
    "week_auto_unknown": "auto: țară necunoscută, deci monday",
    "week_set": "Săptămâna a fost setată să înceapă cu {week}",
    "week_auto": "Săptămâna a fost setată la auto (urmează țara)",

    "dewpoint_description": "Arată sau setează dacă graficul orar are linia punctului de rouă",
    "dewpoint_help_off": "fără linia punctului de rouă pe graficul orar",
    "dewpoint_help_on": "punctul de rouă ca linie estompată în spatele curbei orare a temperaturii",
    "dewpoint_help_auto": "șterge valoarea salvată (implicit off)",
    "dewpoint_set": "Linia punctului de rouă a fost setată la {value}",
    "dewpoint_auto": "Linia punctului de rouă a fost setată la auto (implicit off)",

    "dates_description": "Arată sau setează calendarul în care se scriu datele",
    "dates_help_gregorian": "date gregoriene în toate limbile",
    "dates_help_solar_hijri": ("date în calendarul hegirian solar, calendarul civil al Iranului, în "
                               "toate limbile"),
    "dates_auto_tag": "auto: solar-hijri cu --lang fa, altfel gregorian",
    "dates_set": "Datele au fost setate la calendarul {choice} în toate limbile",
    "dates_auto": "Datele au fost setate la auto (solar-hijri cu --lang fa, altfel gregorian)",

    "digits_description": "Arată sau setează cifrele în care se scriu numerele",
    "digits_help_latin": "0-9 în toate limbile",
    "digits_help_native": ("cifrele proprii ale limbii (۰-۹ în persană); limbile fără cifre proprii "
                           "nu sunt afectate"),
    "digits_auto_tag": "auto: cifrele proprii ale limbii, unde există, altfel 0-9",
    "digits_set_latin": "Cifrele au fost setate la 0-9 în toate limbile",
    "digits_set_native": "Cifrele au fost setate la cele proprii fiecărei limbi, unde există",
    "digits_auto": ("Cifrele au fost setate la auto (cifrele proprii ale limbii, unde există, altfel "
                    "0-9)"),

    "icons_description": "Arată sau setează setul de pictograme preferat",
    "icons_help_nerd": "glife Nerd Font peste tot (fontul trebuie să fie un Nerd Font)",
    "icons_help_emoji": "emoji standard peste tot",
    "icons_help_plain": "Unicode simplu peste tot",
    "icons_help_auto": "șterge pictogramele salvate și le alege după terminal",
    "icons_detected": "Alese după terminal; ieșirea printr-un pipe este întotdeauna plain.",
    "icons_set_nerd": "Pictogramele au fost setate la nerd (glife Nerd Font)",
    "icons_set_emoji": "Pictogramele au fost setate la emoji (emoji standard)",
    "icons_set_plain": "Pictogramele au fost setate la plain (Unicode simplu)",
    "icons_auto": "Pictogramele au fost setate la auto (alese după terminal)",

    "calendar_description": "Arată sau setează calendarul tradițional pe care îl urmează Luna",
    "calendar_help_chinese": "农历 — lunile încep la lună nouă, după ora UTC+8",
    "calendar_help_japanese": "旧暦 — aceleași reguli, după ora UTC+9",
    "calendar_help_korean": "음력 — aceleași reguli, după ora UTC+9",
    "calendar_help_vietnamese": "âm lịch — aceleași reguli, după ora UTC+7",
    "calendar_help_thai": "จันทรคติไทย — aritmetica Suriyayart, cu วันพระ și sărbătorile",
    "calendar_help_hawaiian": ("Kaulana Mahina — nopțile numărate de la prima semilună vizibilă "
                               "deasupra Hawaiʻi"),
    "calendar_help_samoan": ("Samoa Americană — nopțile numărate de la prima semilună vizibilă "
                             "deasupra Pago Pago"),
    "calendar_help_chamorro": ("Guam — nopțile numărate de la prima semilună vizibilă deasupra "
                               "Hagåtña"),
    "calendar_help_refaluwasch": "CNMI — aceleași nopți, cu numele în CHamoru și în refaluwasch",
    "calendar_help_islamic": ("Umm al-Qura — data hegiriană după regula civilă a Arabiei Saudite, "
                              "cu Ramadanul, cele două Eid și celelalte sărbători"),
    "calendar_help_hebrew": ("Ebraic — data după calendarul fix, cu Roș Hașana, Pesah și celelalte "
                             "sărbători"),
    "calendar_help_icelandic": ("Misseristal — săptămânile de vară și de iarnă ale vechiului "
                                "calendar islandez, lunile lui de la Harpa la Einmánuður, zilele "
                                "și lunațiile cu nume"),
    "calendar_help_almanac": "Old Farmer's Almanac — grădinăritul după Lună și perioadele solunare",
    "calendar_help_none": "fără rânduri de calendar, indiferent de limbă",
    "calendar_help_auto": "șterge calendarul salvat și urmează limba",
    "calendar_natural": ("chinese cu --lang zh, japanese cu ja, korean cu ko, vietnamese cu vi, "
                         "thai cu th, islamic cu fa, ar sau ur, hebrew cu he, icelandic cu is; altfel "
                         "none"),
    "calendar_set_none": "Calendarul a fost dezactivat; panoul Lunii păstrează doar rândurile fazei",
    "calendar_set_lunisolar": ("Calendarul a fost setat la {choice}: Luna arată data lunară, "
                               "termenul solar și următoarea sărbătoare, în toate limbile"),
    "calendar_set_hawaiian": ("Calendarul a fost setat la {choice}: Luna numește fiecare noapte — "
                              "pō mahina, anahulu ei și sfatul ei — în toate limbile"),
    "calendar_set_samoan": ("Calendarul a fost setat la {choice}: Luna numește fiecare noapte după "
                            "calendarul lunar din Samoa Americană — de la Masina Fou la Masina "
                            "Maunā — în toate limbile"),
    "calendar_set_chamorro": ("Calendarul a fost setat la {choice}: Luna numește fiecare noapte după "
                              "calendarul lunar din Guam — de la Sinahen Håcha la Sinahi — în "
                              "toate limbile"),
    "calendar_set_refaluwasch": ("Calendarul a fost setat la {choice}: Luna numește fiecare noapte "
                                 "după calendarul lunar din CNMI, numele în CHamoru cu cel în "
                                 "refaluwasch alături, în toate limbile"),
    "calendar_set_islamic": ("Calendarul a fost setat la {choice}: Luna arată data hegiriană după "
                             "calendarul Umm al-Qura, luna care urmează și următoarea sărbătoare, "
                             "în toate limbile"),
    "calendar_set_hebrew": ("Calendarul a fost setat la {choice}: Luna arată data ebraică, luna "
                            "care urmează și următoarea sărbătoare, în toate limbile"),
    "calendar_set_icelandic": ("Calendarul a fost setat la {choice}: Luna arată săptămâna de vară "
                               "sau de iarnă, luna, zilele și lunațiile cu nume ale vechiului "
                               "calendar islandez, în toate limbile"),
    "calendar_set_thai": ("Calendarul a fost setat la {choice}: Luna arată data lunară, următoarea "
                          "วันพระ și următoarea sărbătoare, în toate limbile"),
    "calendar_set_almanac": ("Calendarul a fost setat la {choice}: Luna arată regula de grădinărit "
                             "din Old Farmer's Almanac și perioadele solunare ale zilei, în toate "
                             "limbile"),
    "calendar_auto": ("Calendarul a fost setat la auto (chinese cu --lang zh, japanese cu ja, "
                      "korean cu ko, vietnamese cu vi, thai cu th, islamic cu fa, ar sau ur, hebrew "
                      "cu he, icelandic cu is; altfel none)"),

    "hours_description": "Arată sau setează sistemul de ore după care sunshine împarte ziua",
    "hours_help_halachic": ("zmanim după Gr\"a: de la răsărit la apus în douăsprezece, cu momentele "
                            "zilei"),
    "hours_help_halachic_mga": ("zmanim după Magen Avraham: de la alot la tzeit, cu șaptezeci și "
                                "două de minute de o parte și de alta"),
    "hours_help_roman": "douăsprezece horae ziua, patru vigiliae noaptea",
    "hours_help_japanese": "不定時法 — șase koku de zi și șase de noapte, după clopotele din Edo",
    "hours_help_islamic": ("orele de rugăciune, de la Fajr la Isha, după convenția țării, și postul "
                           "din Ramadan"),
    "hours_help_islamic_hanafi": "la fel, cu Asr după școala Hanafi",
    "hours_help_islamic_shafii": "la fel, cu Asr după școala Shafi'i",
    "hours_help_method": "convenția {name}",
    "hours_help_swahili": ("ora swahili: saa 1 asubuhi la șapte dimineața, saa 1 usiku la șapte "
                           "seara"),
    "hours_help_none": "fără ore, indiferent de limbă",
    "hours_help_auto": "șterge orele salvate și urmează limba",
    "hours_natural": "swahili cu --lang sw, altfel none",
    "hours_run_to_choose": "Rulați {commands} pentru a împărți ziua după unul dintre ele.",
    "hours_run_auto": "Rulați '{command}' pentru a șterge setarea.",
    "hours_set_none": "Orele au fost dezactivate; sunshine păstrează ora civilă",
    "hours_set_halachic": ("Orele au fost setate la {choice}: sunshine împarte ziua în zmanim după "
                           "Gr\"a: douăsprezece ore de la răsărit la apus și momentele zilei de la "
                           "alot la tzeit"),
    "hours_set_halachic_mga": ("Orele au fost setate la {choice}: sunshine împarte ziua în zmanim "
                               "după Magen Avraham: douăsprezece ore de la alot la tzeit, la "
                               "șaptezeci și două de minute înainte de răsărit și după apus"),
    "hours_set_roman": ("Orele au fost setate la {choice}: sunshine împarte ziua în cele "
                        "douăsprezece horae ale zilei și cele patru vigiliae ale nopții"),
    "hours_set_japanese": ("Orele au fost setate la {choice}: sunshine împarte ziua în cele șase "
                           "koku de zi și de noapte, de la 明六つ la 暮六つ, cum le băteau "
                           "clopotele din Edo"),
    "hours_set_islamic": ("Orele au fost setate la {choice}: sunshine împarte ziua după orele de "
                          "rugăciune, de la Fajr la Isha, după convenția țării, și arată postul "
                          "din Ramadan"),
    "hours_set_swahili": ("Orele au fost setate la {choice}: sunshine împarte ziua după ora "
                          "swahili: douăsprezece ore de la șase dimineața și douăsprezece de la "
                          "șase seara, saa 1 asubuhi fiind ora șapte"),
    "hours_set_islamic_hanafi": ("Orele au fost setate la {choice}: sunshine împarte ziua după "
                                 "orele de rugăciune, cu Asr-ul mai târziu al școlii Hanafi"),
    "hours_set_islamic_shafii": ("Orele au fost setate la {choice}: sunshine împarte ziua după "
                                 "orele de rugăciune, cu Asr-ul școlii Shafi'i, indiferent de "
                                 "țară"),
    "hours_set_method": ("Orele au fost setate la {choice}: sunshine împarte ziua după orele de "
                         "rugăciune conform convenției {name}, indiferent de țară"),
    "hours_auto": "Orele au fost setate la auto (swahili cu --lang sw, altfel none)",

    "culture_description": ("Arată sau setează tradiția cerului pe care o desenează comanda sky: "
                            "ale cui constelații și nume de stele folosește"),
    "culture_help_none": "cerul UAI, indiferent de limbă",
    "culture_help_auto": "șterge tradiția salvată și urmează limba",
    "culture_natural": "chinese cu --lang zh; altfel cerul UAI",
    "culture_run_to_fix": ("Rulați 'linecast culture NAME' pentru a fixa una; 'linecast culture "
                           "--help' le listează."),
    "culture_set_none": "Tradiția a fost dezactivată; cerul păstrează constelațiile și numele UAI",
    # {title} is an adjective ("nordică") or a name ("Boorong"), so it
    # stands in brackets
    "culture_set": ("Tradiția cerului a fost setată la {choice} ({title}): cerul desenează "
                    "constelațiile și numele de stele ale acestei tradiții, în toate limbile"),
    "culture_auto": "Tradiția a fost setată la auto (chinese cu --lang zh; altfel cerul UAI)",
}


DOCTOR = {
    "paths": "căi",
    "terminal": "terminal",
    "preferences": "preferințe",
    "environment": "mediu",
    "providers": "furnizori",
    "version": "versiune",
    "platform": "platformă",
    "install": "instalare",
    "settings": "setări",
    "cache": "cache",
    "map_tiles": "dale de hartă",
    "color": "culoare",
    "size": "dimensiune",
    "icons": "pictograme",
    "glyph_check": "test glife",
    "glyph_width": "lățime glife",
    "theme": "temă",
    "right_to_left": "dreapta-stânga",
    "script_check": "test scrieri",
    "units": "unități",
    "wind": "vânt",
    "clock": "ceas",
    "dewpoint": "punct de rouă",
    "week": "săptămână",
    "dates": "date",
    "digits": "cifre",
    "location": "loc",
    "language": "limbă",
    "calendar": "calendar",
    "culture": "tradiție",
    "hours": "ore",
    "install_temporary": "temporară (get.sh); `pip install linecast` pentru a o păstra",
    "settings_exists": "există; {keys}",
    "settings_ignored": "{name} (ignorat)",
    "settings_no_keys": "nicio cheie",
    "not_created": "încă necreat",
    "cache_exists": "există; {count} de fișiere, {size}",
    "cache_exists_one": "există; {count} fișier, {size}",
    "cache_exists_few": "există; {count} fișiere, {size}",
    "more_than": "peste {count}",
    "cache_writable": "se poate scrie",
    "cache_not_writable": "NU se poate scrie ({reason})",
    "map_tiles_size": "{size} din acesta (limită {cap}, curățat când pornește maps)",
    "cache_legacy": ("locația veche; ~/Library/Caches/linecast îi ia locul după ce aceasta este "
                     "ștearsă"),
    "size_unknown": "necunoscută (nu este un terminal)",
    "unset": "nesetat",
    # Agrees with the row's "loc"
    "set": "setat",
    "not_tty": "stdout nu este un tty",
    "theme_classic": "paletă fixă (--classic-colors)",
    "theme_probed": "paleta terminalului (interogat)",
    "theme_not_tty": "paletă fixă (neinterogat: stdout nu este un tty)",
    "theme_no_answer": "paletă fixă (terminalul nu a răspuns la interogare)",
    "theme_tmux": "în {name}; transmiterea paletei terminalului necesită tmux 3.6 sau mai nou",
    "icons_nerd": "nerd font (acest terminal include glifele)",
    "icons_emoji": ("emoji (terminal interactiv; rulați 'linecast icons nerd' dacă fontul este un "
                    "Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout nu este un tty)",
    "icons_plain_console": ("plain (nu se știe dacă această consolă afișează emoji; 'linecast "
                            "icons' alege un set)"),
    "glyphs_measured": "răspunsurile acestui terminal",
    "glyphs_assumed": "presupuse; terminalul nu a răspuns la interogare",
    "bidi_off": "neordonat (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminalul (LINECAST_BIDI=terminal) ordonează fiecare fragment și "
                          "unește literele, iar linecast așază textul"),
    "bidi_terminal_known": ("{terminal} ordonează fiecare fragment și unește literele, iar linecast "
                            "așază textul"),
    "bidi_misplaces": ("{terminal} desenează prea la dreapta ce urmează după textul de la dreapta "
                       "la stânga, iar linecast nu poate corecta asta: pentru persană, arabă sau "
                       "ebraică, folosiți alt terminal"),
    "bidi_reads_backwards": ("dacă persana, araba sau ebraica se citesc invers, redarea bidi a "
                             "terminalului este oprită: setați LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast ordonează și unește literele și cere terminalului să le deseneze "
                      "așa cum le primește"),
    "bidi_tmux": ("în tmux, cererea ajunge la terminalul exterior doar cu 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "maree {units} ({source})",
    "location_auto": "auto (geolocalizare după IP)",
    "nothing_set": "nimic setat",
    "providers_skipped": "omis (--offline)",
}

