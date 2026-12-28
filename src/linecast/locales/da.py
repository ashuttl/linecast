"""Danish.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Dansk"


SETTINGS = {
    "decimal": ",",
    "metric_wind": "m/s",
}


DAY_NAMES = ["man", "tir", "ons", "tor", "fre", "lør", "søn"]


FULL_DAY_NAMES = ["mandag", "tirsdag", "onsdag", "torsdag", "fredag", "lørdag", "søndag"]


MONTHS = ["jan", "feb", "mar", "apr", "maj", "jun",
          "jul", "aug", "sep", "okt", "nov", "dec"]
FULL_MONTHS = ["januar", "februar", "marts", "april", "maj", "juni",
               "juli", "august", "september", "oktober", "november", "december"]


# Lower case, as Danish writes month names; da.wikipedia "Iranske kalender"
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


MOON_PHASES = ["Nymåne", "Tiltagende månesigd", "Første kvarter", "Tiltagende måne",
               "Fuldmåne", "Aftagende måne", "Sidste kvarter", "Aftagende månesigd"]


HELP = {
    "settings": "indstillinger",
    "save_settings": "Gem ændringer",
    "unsaved": "ikke gemt",
    "saved": "gemt",
    "settings_saved": "Gemt som standard.",
    "hint_colors": "farver",
    "hint_mode": "tilstand",
    "hint_view": "skift visning",
    "weather_views": "udsigt / måned / år",
    "month_colors": "temperatur / afvigelse fra gennemsnit",
    "history_refresh": "opdater timehistorik",
    "hint_help": "hjælp",
    "key_wheel": "hjul",
    "key_space": "mellemrum",
    "key_hover": "peg",
    "key_click": "klik",
    "key_drag": "træk",
    "key_enter": "enter",
    "forecast": "bladre i prognosen",
    "now": "tilbage til nu",
    "alert": "læs et varsel",
    "radar_hover": "læs varsler, temperatur og vind",
    "browser": "åbn varsel i browser",
    "refresh": "opdater prognosen",
    "time30": "flyt tiden 30 minutter",
    "time15": "flyt tiden 15 minutter",
    "year": "dags- / årsvisning",
    "bar_colors": "søjlefarver",
    "sun_times": "solopgang og solnedgang",
    "turn_moon": "drej månen",
    "hide_text": "skjul / vis teksten",
    "calendar": "skive / kalender",
    "months": "skift måned",
    "years": "skift år",
    "days": "skift dag",
    "ends": "start / slut",
    "tide_views": "dags- / måneds- / årsvisning / sammensætning",
    "tide_views_no_year": "dags- / månedsvisning",
    "tide_times": "vandstanden i den time",
    "moon_times": "fase og opgang / nedgang",
    "day": "åbn dagen i månevisning",
    "look": "se dig omkring",
    "target": "gå til objekt; igen til opgang",
    "figures": "stjernebilleder / navne",
    "cultures": "himmeltraditioner",
    "calendars": "traditionelle kalendere",
    "play_time": "tid: time / dag / uge pr. sekund",
    "compass": "se N, NØ, Ø, SØ, S, SV, V, NV",
    "zenith": "se lige op",
    "moon": "se mod månen når den er oppe",
    "frames": "skift billeder og sæt på pause",
    "play": "afspil / pause (tilbage til nu)",
    "temperature": "temperaturlag",
    "wind": "vindlag",
    "alerts": "varselslag",
    "theme": "vælg tema",
    "satellite": "radar / satellit",
    "help_title": "taster",
    "help_close": "esc luk",
    "help_pan": "flyt",
    "help_hover": "identificér",
    "help_zoom": "zoom",
    "help_search": "søg",
    "help_keys": "denne liste",
    "help_quit": "afslut",
}


WEATHER = {
    "month_temperature": "Temperatur time for time",
    "month_departure": "Afvigelse fra timegennemsnittet {span}",
    "month_from_average": "{value} fra gennemsnittet",
    "month_at_average": "gennemsnit",
    "month_estimate": "Nyligt modelestimat",
    "month_repeat": "Gentaget klokkeslæt: gennemsnit af begge målinger",
    "month_small": "Denne visning kræver mindst {cols} kolonner og {rows} rækker.",
    "month_loading": "Indlæser timehistorik…",
    "month_unavailable": "Timehistorik er ikke tilgængelig.",
    "month_partial": "Noget af timehistorikken er ikke tilgængelig.",
    "month_average": "Gennemsnit: samme klokkeslæt, datoer inden for syv dage, ti år.",
    "month_rows": "To dage pr. række i lave terminaler; peg for at læse begge.",
    "month_missing": "Manglende timer er tomme; gentagne timer vises som gennemsnit.",
    "month_extremes": "Højre kolonne: laveste og højeste timeværdi i hver række.",
    "today": "i dag",
    "today_short": "I d",
    "forecast_stale": "Denne prognose er fra {day}; en nyere kunne ikke hentes.",
    "forecast_stale_at": "Denne prognose er fra {day}; en nyere kunne ikke hentes kl. {time}.",
    "forecast_fetching": "Henter en nyere prognose…",
    "loading": "Indlæser",
    "alerts_unavailable": "Varsler kunne ikke hentes.",
    "alerts_stale": "Varsler sidst opdateret {when}; nyere kunne ikke hentes.",
    "retry_run": "Kør programmet igen for at prøve på ny.",
    "retry_key": "Tryk r for at prøve igen.",
    "credit_forecast": "Vejrdata fra {source}",
    "credit_alerts": "Varsler fra {source}",
    "credit_current": "Vejret lige nu fra {source}",
    "credit_observed": "Observeret kl. {time} i {place}, {distance} væk",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "unit_kmh": "km/t",
    "feels": "føles",
    "wind": "Vind",
    "gusts": "kast",
    "humidity": "Fugtighed",
    "chance": "{p} sandsynlighed",
    "chance_of": "{p} sandsynlighed for {what}",
    "cloud": "Skyer {p}",
    "heaviest_around": "kraftigst omkring {time}",
    "amount_between": "{amount} mellem {a} og {b}",
    "amount_all_day": "{amount} hele dagen",
    "dew_pt": "Dugpkt",
    "uv": "UV",
    "aqi": "AQI",
    "until": "til {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "Den høje luftfugtighed får det til at føles varmere",
    "feels_sun": "Solen får det til at føles varmere",
    "feels_wind": "Vinden får det til at føles koldere",
    "feels_dry": "Den tørre luft får det til at føles koldere",
    # Comparative line
    "same_temp": "omtrent som {ref_day}",
    "bit_warmer": "lidt højere end {ref_day}",
    "bit_cooler": "lidt lavere end {ref_day}",
    "warmer": "højere end {ref_day}",
    "cooler": "lavere end {ref_day}",
    "much_warmer": "meget højere end {ref_day}",
    "much_cooler": "meget lavere end {ref_day}",
    "today_subj": "I dag",
    "tomorrow_subj": "I morgen",
    "yesterday": "i går",
    "today_ref": "i dag",
    "will_be": "{subject} bliver den højeste temperatur {comparison}",
    # Precipitation line
    "ending": "{desc}, der ophører {time}",
    "continuing": "{desc} hele dagen",
    "ending_becoming": "{desc}, derefter {peak} {peak_time}, der ophører {time}",
    "continuing_becoming": "{desc}, {peak_time} overgående til {peak}, der varer resten af dagen",
    "starting": "Sandsynligvis {desc} {time}",
    "starting_becoming": "Sandsynligvis {desc} {time}, derefter {peak} {peak_time}",
    "shortly": "snart",
    "in_about_an_hour": "om cirka en time",
    "in_a_couple_hours": "om et par timer",
    "around": "omkring {time}",
    "around_noon": "omkring middag",
    # Tomorrow's hours by the clock, and a span of hours in one day,
    # its "kl." said once: "fra kl. 7 til 10"
    "around_tomorrow": "i morgen omkring {time}",
    "span_hours": "fra {start} til {to}",
    "span_hours_tomorrow": "i morgen fra {start} til {to}",
    "noon": "middag",
    "midnight": "midnat",
    "same_time": "samtidig",
    # After the word for "by": the snow that is down by then
    "same_time_by": "da",
    "overnight": "i nat",
    "early_tomorrow_morning": "i morgen tidlig",
    "tomorrow_morning": "i morgen formiddag",
    "tomorrow_afternoon": "i morgen eftermiddag",
    "tomorrow_evening": "i morgen aften",
    "on_day": "på {day}",
    # Past precip
    "past_precip": "{amt} {ptype} det seneste døgn",
    "snow": "sne",
    "rain": "regn",
    "mixed_precip": "blandet nedbør",
    # Daily precip types
    "Snow": "Sne",
    "Rain": "Regn",
    "Mix": "Bland.",
    "alert_unnamed": "Ukendt",
    # Alert modal hints
    "q_to_close": "q for at lukke",
    "o_to_open": "o for at åbne i browser",
    "scroll": "rul",
    "space_to_now": "mellemrum for at vende tilbage",
    # Historical comparison
    "hist_near_avg": "nær gns.",
    "hist_above_avg": "{diff} over gns.",
    "hist_below_avg": "{diff} under gns.",
    "avg": "gns.",
    "of_water": "{amt} vand",
    "degrees": "{n}\u00a0grader",
    "warmer_by": "{diff} højere end {ref_day}",
    "cooler_by": "{diff} lavere end {ref_day}",
    "starting_chance": "Mulighed for {desc} {time}",
    "starting_chance_becoming": "Mulighed for {desc} {time}, derefter {peak} {peak_time}",
    "starting_sure": "{desc} {time}",
    "starting_sure_becoming": "{desc} {time}, derefter {peak} {peak_time}",
    "continuing_night": "{desc} hele natten",
    "continuing_night_becoming": "{desc}, {peak_time} overgående til {peak}, der varer resten af natten",
    "more_later": "{desc} igen {time}",
    # The end of rain still to come, said after its start
    "starting_ending": "{sentence}, tørt igen {time}",
    # The snowfall on the sentence about the snow: "omtrent", so that
    # "omkring" is left to the hour.  The inch keeps its mark
    "snow_about": "omtrent {amt}",
    "snow_about_inch": "omtrent 1″",
    "snow_under_inch": "under 1″",
    "snow_by": "{time} ligger der {amount} sne",
    "snow_first": "Først falder der {amount} sne",
    "snow_more_ending": "{sentence} efter yderligere {amount}",
    "snow_more_by": "{sentence}, yderligere {amount} inden {time}",
    "snow_in_all": "{sentence}, i alt {amount}",
    "fog_ending": "Tågen letter {time}",
    "fog_continuing": "Tåge hele dagen",
    "fog_continuing_night": "Tåge hele natten",
    "fog_starting": "Tåge {time}",
    "fog_starting_ending": "Tåge {time}, der letter {end}",
    "then_early_morning": "tidligt om morgenen",
    "then_morning": "om formiddagen",
    "then_later_morning": "senere på formiddagen",
    "then_afternoon": "om eftermiddagen",
    "then_later_afternoon": "senere på eftermiddagen",
    "then_evening": "om aftenen",
    "then_later_evening": "senere på aftenen",
    "this_morning": "i formiddag",
    "this_afternoon": "i eftermiddag",
    "this_evening": "i aften",
    "tonight": "i nat",
    "sky_clearing": "Det klarer op {time}",
    "sky_clouding": "Det skyer til {time}",
    "on_full_day": "på {day}",
    "rain_next_chance": "Mulighed for {desc} {time}",
    "rain_next_likely": "Sandsynligvis {desc} {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "på {first} og {second}",
    "from_day_to_day": "fra {first} til {last}",
    "rain_run_heaviest": "{sentence}, kraftigst {day}",
    "tomorrow_and_day": "i morgen og på {second}",
    "from_tomorrow_to_day": "fra i morgen til {last}",
    "on_tomorrow": "i morgen",
    "rain_run_with": "{sentence}, med {with} {day}",
    "rain_run_then": "{sentence}, derefter {with} {day}",
    "rain_run_heaviest_with": "{sentence}, kraftigst {day} med {with}",
    "gusts_to": "Vindstød op til {speed} {time}",
    "with_gusts": "{sentence}, med vindstød op til {speed}",
    "freeze_tonight": "Frost {time}, ned til {temp}",
    "freeze_light": "Let frost {time}",
    "feels_ahead_hot": "{time} føles det som {temp}",
    "feels_ahead_hot_humid": "{time} får den høje luftfugtighed det til at føles som {temp}",
    "feels_ahead_hot_sun": "{time} får solen det til at føles som {temp}",
    "feels_ahead_cold": "{time} føles det som {temp}",
    "feels_ahead_cold_wind": "{time} får vinden det til at føles som {temp}",
    "degrees_one": "{n}\u00a0grad",
    "will_be_then": "Den højeste temperatur bliver {comparison}",
    "high_up_to": "Temperaturen når op på {temp} {time}",
    "high_only_up_to": "Temperaturen når kun op på {temp} {time}",
    "highs_warmer": "Varmere {day}",
    "highs_cooler": "Køligere {day}",
    "highs_much_warmer": "Meget varmere {day}",
    "highs_much_cooler": "Meget køligere {day}",
    "highs_then_cooler": "{change}, derefter køligere igen {then}",
    "highs_then_warmer": "{change}, derefter varmere igen {then}",
    "ending_heavier": "{desc}, der tager til {peak_time} og ophører {time}",
    "continuing_heavier": "{desc} hele dagen, tiltagende {peak_time}",
    "continuing_night_heavier": "{desc} hele natten, tiltagende {peak_time}",
    "starting_heavier": "Sandsynligvis {desc} {time}, tiltagende {peak_time}",
    "starting_chance_heavier": "Mulighed for {desc} {time}, tiltagende {peak_time}",
    "starting_sure_heavier": "{desc} {time}, tiltagende {peak_time}",
}


CONDITIONS = {
    0: "Klart", 1: "Let skyet", 2: "Halvskyet", 3: "Overskyet",
    45: "Tåge", 48: "Rimtåge",
    51: "Let støvregn", 53: "Støvregn", 55: "Kraftig støvregn",
    56: "Underkølet støvregn", 57: "Underkølet støvregn",
    61: "Let regn", 63: "Regn", 65: "Kraftig regn",
    66: "Underkølet regn", 67: "Underkølet regn",
    71: "Let sne", 73: "Sne", 75: "Kraftig sne", 77: "Snekorn",
    80: "Lette byger", 81: "Byger", 82: "Kraftige byger",
    85: "Snebyger", 86: "Kraftige snebyger",
    95: "Tordenvejr", 96: "Tordenvejr", 99: "Tordenvejr",
    "mostly_cloudy": "Skyet",
}


PRECIP = {
    51: "let støvregn", 53: "støvregn", 55: "kraftig støvregn",
    56: "underkølet støvregn", 57: "underkølet støvregn",
    61: "let regn", 63: "regn", 65: "kraftig regn",
    66: "underkølet regn", 67: "underkølet regn",
    71: "let sne", 73: "sne", 75: "kraftig sne", 77: "snekorn",
    80: "lette byger", 81: "byger", 82: "kraftige byger",
    85: "snebyger", 86: "kraftige snebyger",
    95: "tordenvejr", 96: "tordenvejr", 99: "tordenvejr",
}


LOCATIONS = {
    "locations": "Steder",
    "add": "Tilføj sted",
    "clear": "Ryd seneste steder",
    "loading": "Indlæser {name}…",
    "failed": "Kunne ikke indlæse vejret for {name}. Prøv igen.",
    "save": "Gem {name} som standard",
    "saved": "{name} er gemt som standardsted for alle visninger.",
    "save_failed": "Kunne ikke gemme standardstedet. Prøv igen.",
    "place_failed": "Kunne ikke indlæse {name}. Prøv igen.",
}


RADAR = {
    "loading": "indlæser…",
    "hint": "mellemrum afspil/pause · rul/←→ trin · +/- zoom · træk for at flytte / wasd · 1 temp · 2 vind · c tema · v satellit · q afslut",
    "theme": "tema",
    "now": "nu",
    "near": "{dist} {unit} {dir} for {name}",
    "compass": "N NØ Ø SØ S SV V NV",
    "forecast": "prognose",
    "echo_pct": "{pct}% ekko",
    "cloud_pct": "{pct}% skyer",
    "water": "vand",
    "radar_unavailable": "radar utilgængelig ({err})",
    "credit_model": "Nedbørsmodel fra {source} (ingen radar her)",
    "no_frames": "ingen radarbilleder tilgængelige",
}


MAPS = {
    "hint": "wasd · v visning · / søg · ? hjælp",
    "hint_route": "r rute · n ryd",
    "credit_terrain": "Terræn: {source}",
    "credit_lights": "Lys: {source}",
    "credit_clouds": "Skyer: {source}",
    "credit_lake_depths": "Sødybder: {source}",
    "credit_directions": "Ruter: {source}",
    "unavailable": "terræn utilgængelig ({err})",
    "streets_unavailable": "fliser utilgængelige ({err})",
    "offline": "ingen fliser",
    "mode_terrain": "terræn",
    "mode_street": "gadekort",
    "sun_over": "solen over {place}",
    "search_prompt": "søg efter steder",
    "search_dest_prompt": "søg efter mål",
    "search_origin_prompt": "søg efter start",
    "search_hint": "↑↓ vælg · enter kør · esc luk",
    "search_none": "ingen resultater",
    "search_error": "søgning utilgængelig",
    "dir_wait": "beregner…",
    "dir_none": "ingen rute",
    "dir_unavailable": "ruter utilgængelige",
    "profile_car": "i bil",
    "profile_bike": "på cykel",
    "profile_foot": "til fods",
    "dir_from": "fra",
    "dir_to": "til",
    "dir_mode": "måde",
    "steps_hint": "↑↓ trin · esc luk",
    "help_zoom_pointer": "zoom ved markøren",
    "help_reset": "tilbage til start",
    "help_view": "gadekort · terræn",
    "help_labels": "etiketter & linjer",
    "help_sky": "dagslys · skyer",
    "sky_daylight": "dagslys",
    "sky_clouds": "skyer",
    "help_spin": "drej globussen",
    "help_directions": "rute",
    "help_origin": "vælg start",
    "help_profile": "rejseform",
    "poi_airport": "lufthavn",
    "poi_peak": "top",
    "poi_station": "station",
    "poi_hospital": "hospital",
    "poi_civic": "offentlig · skole",
    "poi_lodging": "overnatning",
    "poi_notable": "museum · seværdighed",
    "poi_worship": "gudshus",
    "poi_ferry": "færge · havn",
    "poi_other": "sted",
    "poi_capital": "hovedstad",
    "hov_motorway": "motorvej",
    "hov_ramp": "frakørsel",
    "hov_trunk": "motortrafikvej",
    "hov_primary": "hovedvej",
    "hov_secondary": "sekundærvej",
    "hov_minor": "gade",
    "hov_service": "servicevej",
    "hov_path": "sti",
    "hov_rail": "jernbane",
    "hov_transit": "transportlinje",
    "hov_ferry": "færge",
    "hov_river": "flod",
    "hov_stream": "bæk",
    "hov_runway": "landingsbane",
    "hov_taxiway": "rullevej",
    "hov_border": "grænse",
    "hov_coast": "kystlinje",
    "hov_water": "vand",
    "hov_park": "park",
    "hov_building": "bygning",
    "hov_urban": "bebyggelse",
}


TIDES = {
    "space_to_now": "mellemrum for at vende tilbage",
    "waves": "Bølger",
    "swell": "Dønning",
    "water": "Vand",
    "tide_model": "Open-Meteos tidevandsmodel",
    "model_point": "Tidevandsmodel",
    "station_id": "Station {id}",
    "loading": "Indlæser",
    "no_tides": "Ingen tidevandsprognose for {name}.",
    "load_failed": "Kunne ikke indlæse tidevandet for {name}. Prøv igen.",
    "high": "Højvande",
    "low": "Lavvande",
    "no_data": "Ingen tidevandsdata",
    "flood_stage": "oversvømmelsesgrænse",
    "highest_on": "højest {h} {date}",
    "predicted": "forudsagt",
    "measured": "målt",
    "modeled": "modelleret",
    "makeup_headline": "Hvad der bevæger tidevandet her",
    "makeup_twice": "To gange i døgnet",
    "makeup_once": "Én gang i døgnet",
    "makeup_moon": "Månen",
    "makeup_sun": "Solen",
    "makeup_distance": "Månens afstand",
    # The tilt of the path, not of the body, which would read as an axis or a tipped crescent
    "makeup_moon_tilt": "Månebanens hældning",
    "makeup_sun_tilt": "Solbanens hældning",
    "makeup_key_size": "Hver højde er halvdelen af tidevandsforskellen fra den årsag alene.",
    "makeup_key_gain": "× sammenligner højden med det samme bidrag i et idealiseret ocean.",
    "makeup_key_sea": "Havets form og dybde ændrer hvor stort bidraget bliver her.",
    "makeup_key_phases": "nymåne, fuldmåne",
    "makeup_mark_near": "p",
    "makeup_key_near": "månen nærmest",
    "makeup_key_far": "længst mod nord, syd",
    "makeup_key_equator": "over ækvator",
}


SUNSHINE = {
    "today": "i dag",
    "in_day": "om {n} dag",
    "in_days": "om {n} dage",
    "day_ago": "for {n} dag siden",
    "days_ago": "for {n} dage siden",
    "sky_night": "nat",
    "sky_astronomical": "astronomisk tusmørke",
    "sky_nautical": "nautisk tusmørke",
    "sky_civil": "borgerligt tusmørke",
    "sky_day": "dag",
    "midnight_sun": "midnatssol",
    "polar_night": "polarnat",
    "solar_noon": "solmiddag",
    "sunrise": "solopgang",
    "sunset": "solnedgang",
}


HOURS = {"night": "nat", "in_time": "om {dur}", "koku": "1 koku", "fast": "faste",
         "midnight": "midnat", "iftar": "iftar",
         "candles": "lys", "candle_lighting": "lystænding",
         "koku_half": "{name} ½"}


# The animals as in "kaninens år" (lex.dk, "kinesisk nytår"; da.wikipedia
# "Kinesisk astrologi")
EDO_HOURS = {
    "ake_mutsu": "daggry seks",
    "ake_mutsu_full": "daggry seks, kaninens time",
    "asa_itsutsu": "morgen fem",
    "asa_itsutsu_full": "morgen fem, dragens time",
    "asa_yotsu": "morgen fire",
    "asa_yotsu_full": "morgen fire, slangens time",
    "hiru_kokonotsu": "middag ni",
    "hiru_kokonotsu_full": "middag ni, hestens time",
    "hiru_yatsu": "dag otte",
    "hiru_yatsu_full": "dag otte, gedens time",
    "yuu_nanatsu": "aften syv",
    "yuu_nanatsu_full": "aften syv, abens time",
    "kure_mutsu": "skumring seks",
    "kure_mutsu_full": "skumring seks, hanens time",
    "yoru_itsutsu": "nat fem",
    "yoru_itsutsu_full": "nat fem, hundens time",
    "yoru_yotsu": "nat fire",
    "yoru_yotsu_full": "nat fire, grisens time",
    "yoru_kokonotsu": "midnat ni",
    "yoru_kokonotsu_full": "midnat ni, rottens time",
    "yoru_yatsu": "nat otte",
    "yoru_yatsu_full": "nat otte, oksens time",
    "akatsuki_nanatsu": "morgengry syv",
    "akatsuki_nanatsu_full": "morgengry syv, tigerens time",
}


MOON = {
    "illuminated": "{pct} % belyst",
    "age": "dag {age} af {total}",
    "lunar_age": "månens alder {age} d",
    "up_now": "Oppe nu",
    "above_horizon": "{alt}° over horisonten",
    "below_horizon": "Under horisonten",
    "moonrise": "Måneopgang",
    "moonset": "Månenedgang",
    "in_days": "om {days} d",
    "begins_at_sunset": "begynder ved solnedgang",
    "in_time": "om {dur}",
    "year_day": "Dag {n} af {total}",
    "week_of_summer": "uge {n} af sommeren",
    "week_of_winter": "uge {n} af vinteren",
    "light_of_moon": "tiltagende måne",
    "dark_of_moon": "aftagende måne",
    "good_for": "Godt for {things}",
    "hold_off": "Vent med {things}",
    "light_good": "såning af afgrøder over jorden, podning, omplantning",
    "light_hold": "rodfrugter",
    "dark_good": "rodfrugter, beskæring, lugning",
    "dark_hold": "såning af afgrøder over jorden",
    "solunar_major": "Solunar hovedperiode",
    "solunar_minor": "biperiode",
    "spring_equinox": "Forårsjævndøgn",
    "summer_solstice": "Sommersolhverv",
    "autumn_equinox": "Efterårsjævndøgn",
    "winter_solstice": "Vintersolhverv",
    "lunar_date": "måned {month}, dag {day}",
    "lunar_date_leap": "skudmåned {month}, dag {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "måned {month}",
    "thai_waxing": "{month} · tiltagende {day}",
    "thai_waning": "{month} · aftagende {day}",
    # ZODIAC holds the genitive: "Hestens år" (lex.dk)
    "animal_year": "{animal} år",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra i dag",
    "hijri_date": "{day}. {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day}. {month} {year}",
    "rosh_chodesh": "Rosh chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "Kinesisk",
    "japanese": "Japansk",
    "korean": "Koreansk",
    "vietnamese": "Vietnamesisk",
    "thai": "Thailandsk",
    "hawaiian": "Hawaiiansk",
    "samoan": "Samoansk",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islamisk",
    "hebrew": "Jødisk",
    "icelandic": "Islandsk",
    "almanac": "Old Farmer's Almanac",
    "none": "ingen",
}


# These are linecast's own glosses of the Chinese; no published Danish
# list was found that could be read (Leif Littrup's Copenhagen teaching
# handout, Kinesisk kalender, glosses all 24, but its host was down).
# The equinoxes and solstices as MOON names them.
SOLAR_TERMS = {
    "spring_equinox": "Forårsjævndøgn",
    "clear_and_bright": "Klart og lyst",
    "grain_rain": "Kornregn",
    "start_of_summer": "Sommerens begyndelse",
    "grain_buds": "Lille fylde",
    "grain_in_ear": "Korn i aks",
    "summer_solstice": "Sommersolhverv",
    "minor_heat": "Lille hede",
    "major_heat": "Stor hede",
    "start_of_autumn": "Efterårets begyndelse",
    "end_of_heat": "Hedens afslutning",
    "white_dew": "Hvid dug",
    "autumn_equinox": "Efterårsjævndøgn",
    "cold_dew": "Kold dug",
    "frosts_descent": "Frosten falder",
    "start_of_winter": "Vinterens begyndelse",
    "minor_snow": "Lille sne",
    "major_snow": "Stor sne",
    "winter_solstice": "Vintersolhverv",
    "minor_cold": "Lille kulde",
    "major_cold": "Stor kulde",
    "start_of_spring": "Forårets begyndelse",
    "rain_water": "Regnvand",
    "awakening_of_insects": "Insekternes opvågnen",
}


# Kinesisk nytår and Lanternefestival: lex.dk, da.wikipedia; Månefestival
# and Duanwu: da.wikipedia "Kinesiske kalender", "Efterårsfestival".  The
# Korean, Japanese, and Vietnamese names stay as they are; the two
# Vietnamese days English glosses have no Danish name and read in
# Vietnamese, as the other Vietnamese days do.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Kinesisk nytår",
    "lantern_festival": "Lanternefestival",
    "dragon_boat": "Dragebådsfestival",
    "qixi": "Qixi",
    "mid_autumn": "Månefestival",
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
    "tet_trung_thu": "Månefestival",
    "kitchen_gods": "Ông Táo về trời",
}


# The Thai names, as Danish writes them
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
    "source": "Kilde: {site}",
}


# The genitive animal_year takes: "Hestens år", "Gedens år" (lex.dk)
ZODIAC = {
    "rat": "Rottens",
    "ox": "Oksens",
    "tiger": "Tigerens",
    "rabbit": "Kaninens",
    "dragon": "Dragens",
    "snake": "Slangens",
    "horse": "Hestens",
    "goat": "Gedens",
    "monkey": "Abens",
    "rooster": "Hanens",
    "dog": "Hundens",
    "pig": "Grisens",
}


# lex.dk, "den islamiske kalender", in lower case as there
HIJRI_MONTHS = {
    "muharram": "muharram",
    "safar": "safar",
    "rabi_al_awwal": "rabiʻ al-awwal",
    "rabi_al_thani": "rabiʻ al-thani",
    "jumada_al_ula": "jumada al-ula",
    "jumada_al_thani": "jumada al-thaniya",
    "rajab": "rajab",
    "shaban": "shaʻban",
    "ramadan": "ramadan",
    "shawwal": "shawwal",
    "dhu_al_qadah": "dhu al-qaʻda",
    "dhu_al_hijjah": "dhu al-hijja",
}


# lex.dk ("eid al-fitr", "eid al-adha") and da.wikipedia; Arafat-dagen on
# the mountain's Danish name (da.wikipedia "Hajj": "ved Arafat"), as no
# Danish reference names the day
HIJRI_OBSERVANCES = {
    "new_year": "Islamisk nytår",
    "ashura": "Ashura",
    "mawlid": "Mawlid",
    "ramadan": "Ramadanen begynder",
    "qadr": "Laylat al-qadr",
    "eid_fitr": "Eid al-fitr",
    "arafah": "Arafat-dagen",
    "eid_adha": "Eid al-adha",
}


# da.wikipedia: Nowruz, Sizdah Bedar, Chaharshanbe Suri; Shab-e yalda as
# sv.wikipedia names the night
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Shab-e yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe suri",
}


SKY = {
    "sun": "Solen", "moon": "Månen",
    "mercury": "Merkur", "venus": "Venus", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturn", "uranus": "Uranus",
    "neptune": "Neptun",
    "facing": "mod {dir}",
    "field_of_view": "{deg}° bredt",
    "overhead": "i zenit",
    "planets_none": "ingen planeter oppe",
    "star": "stjerne",
    "magnitude": "mag {mag}",
    "search_prompt": "navn eller katalognummer",
    "search_none": "intet med det navn",
    "rises_at": "{name} står op {time} i {dir}",
    "never_rises": "{name} står aldrig op herfra",
    "search_jump": "enter igen for at gå til det øjeblik",
    "tradition": "tradition",
}


SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "Belarusisk",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Kinesisk",
    "chinese-modern": "Moderne kinesisk",
    "hawaiian": "Hawaiiansk",
    "indian": "Indisk vedisk",
    "japanese": "Japanske månestationer",
    "mandar": "Mandar",
    "maori": "Maori",
    "mongolian": "Mongolsk",
    "norse": "Norrøn",
    "romanian": "Rumænsk",
    "ruelle": "Ruelle",
    "sami": "Samisk",
    "siberian": "Sibirisk",
    "tongan": "Tongansk",
    "tukano": "Tukano",
    "snt": "Vestlig (Sky & Telescope)",
    "rey": "Vestlig (H.A.Rey)",
}


# da.wikipedia "Jødiske kalender" and its holiday articles, in lower case
# as Danish writes month names
HEBREW_MONTHS = {
    "nisan": "nisan",
    "iyar": "iyar",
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


# da.wikipedia's titles, as Danish writes holidays (lex.dk: "rosh
# ha-shanah", "yom kippur", "pesach")
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh hashanah",
    "yom_kippur": "Yom kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shemini atzeret",
    "simchat_torah": "Simchat Tora",
    "shemini_atzeret_simchat_torah": "Shemini atzeret / simchat Tora",
    "hanukkah": "Chanukka",
    "tu_bishvat": "Tu bishvat",
    "purim": "Purim",
    "pesach": "Pesach",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha b'av",
}


CLI = {
    "or_two": "{first} eller {last}",
    "or_more": "{rest} eller {last}",

    "usage_description": ("linecast {version} — vejr, sollys, månen, himlen, tidevand, radar "
                          "og kort til terminalen"),
    "section_commands": "kommandoer",
    "section_settings": "indstillinger (kør alene for at vise, angiv en værdi for at gemme)",
    "section_housekeeping": "vedligeholdelse",
    "usage_epilog": ("Ved en enkelt kørsel træder et flag i stedet for en indstilling: "
                     "--location \"Aarhus\" eller 41.88,-87.63, --lang fr, --imperial, --24h. "
                     "Kør en hvilken som helst kommando med --help for at se dens tilvalg."),
    "moon_tonight": "{icon} {name}, {percent} belyst",
    "blurb_weather": "Vejret nu, dagens temperaturkurve, prognosen og varsler",
    "blurb_sunshine": "Solens bue over himlen fra daggry til skumring, eller hele året",
    "blurb_moon": "Månen som den ser ud i aften, dens op- og nedgang og en månedskalender",
    "blurb_sky": "Stjernerne, planeterne og Mælkevejen over dig, som du ville se dem",
    "blurb_tides": "Tidevandsdiagram fra nærmeste station, eller en global model hvor der ingen er",
    "blurb_radar": "Vejrradar over et kort, den seneste time og den næste",
    "blurb_maps": "Gadekort, terræn med relief og ruter",
    "blurb_link": "Opret weather, moon, … som links ved siden af linecast",
    "blurb_doctor": "Hvor filerne ligger, hvad terminalen kan, og hvilke udbydere der svarer",
    "blurb_completion": "Fuldførelsesscript til bash, zsh, fish eller nushell",
    "blurb_location": "Et fast sted frem for det din IP-adresse peger på",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: enheden for vindhastighed, uanset de øvrige enheder",
    "blurb_clock": "12-timersur eller 24-timersur",
    "blurb_week": "{choices}: dagen ugen begynder med i månens månedsvisning",
    "blurb_dewpoint": "{choices}: dugpunktet som en svag linje bag timekurven for temperatur",
    "blurb_dates": "{choices}, til datoer (solar-hijri er standard på persisk)",
    "blurb_digits": ("latin (0-9) eller native, til tal (native, ۰-۹, er standard på "
                     "persisk)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: den traditionelle kalender månen følger",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong og sytten andre, eller none: "
                      "hvis stjernebilleder himlen viser"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili eller none: "
                    "timesystemet sunshine inddeler dagen efter"),

    "argparse_usage": "brug: ",
    "argparse_options": "tilvalg",
    "argparse_positionals": "positionelle argumenter",
    "argparse_error": "{prog}: fejl: {message}",

    "help_flag": "vis denne hjælpetekst og afslut",
    "version_flag": "vis programmets versionsnummer og afslut",
    "debug_flag": "vis diagnostiske oplysninger på stderr",

    "view_epilog": "I den interaktive visning viser ? tasterne; Esc lukker hjælpen.",
    "group_units_clock_language": "enheder, ur og sprog",
    "group_units_language": "enheder og sprog",
    "group_clock_language": "ur og sprog",
    "group_language": "sprog",
    "group_icons_colors": "ikoner og farver",
    "group_output": "output",
    "group_other": "andet",

    "location_help": "sted som 'lat,lng' eller stednavn",
    "celsius_help": "temperaturer i celsius, uanset de øvrige enheder",
    "fahrenheit_help": "temperaturer i fahrenheit, uanset de øvrige enheder",
    "kn_knots": "kn (knob)",
    "wind_units_help": ("{choices}\nVindhastigheder i denne enhed, uanset de øvrige enheder. "
                        "Standard: mph med imperiske enheder; med metriske m/s på de sprog "
                        "hvis vejrudsigter bruger det, ellers km/h; 'linecast wind' gemmer "
                        "et valg"),
    "clock_24_help": "24-timersur",
    "clock_12_help": "12-timersur",
    "lang_help": ("{codes}; eller en regional variant: {variants}\nSproget linecast taler. "
                  "Standard: terminalens; 'linecast language' gemmer et valg"),
    "icons_help": ("Nerd Font-glyffer, standard-emoji eller ren Unicode. Standard: det "
                   "terminalen kan vise; 'linecast icons' gemmer et valg"),
    "classic_colors_help": "en fast palet i stedet for en der matcher terminalens farver",
    "print_help": "udskriv én gang i stedet for den interaktive visning",
    "width_help": ("bredde i tegnceller eller procent af terminalen, f.eks. 80 eller 50% "
                   "(medfører --print)"),
    "height_help": ("højde i tegnceller eller procent af terminalen, f.eks. 24 eller 50% "
                    "(medfører --print)"),
    "oneline_help": "en enkelt linje til en statuslinje eller prompt",
    "prose_help": "udskriv prognosen som tekst; kommer efter --oneline, når de kombineres",
    "json_help": "maskinlæsbart JSON-output (medfører --print)",
    "search_help": "søg efter et sted og afslut",

    "zoom_invalid": "forventede grader over 0, fik {value}",
    "dimension_invalid": "forventede et positivt antal celler eller en procentdel (0 < % <= 100)",
    "wind_units_invalid": "forventede {choices}, fik {value}",
    "flags_together": "{first} kan ikke kombineres med {second}",
    "size_flags_together": ("--width og --height bestemmer en visnings størrelse; kan ikke "
                            "bruges med {flags}"),
    "view_flag_refused_today": ("{flag} giver intet output med {mode} ({flag} er en visning; "
                                "{mode} beskriver i dag)"),
    "view_flag_refused_now": ("{flag} giver intet output med {mode} ({flag} er en visning; "
                              "{mode} beskriver nuet)"),

    "weather_metric_help": "metriske enheder: celsius, km/t (m/s på de sprog der bruger det), mm",
    "weather_imperial_help": "imperiske enheder: fahrenheit, mph, tommer",
    "weather_temp_range_help": ("temperaturgrafens skala: et typisk år her (climate), kun "
                                "denne prognose (forecast) eller -40 til 50 °C (world). "
                                "Standard: auto, som er climate, når vinduet er højt nok "
                                "til det"),
    "weather_no_shading_help": "ingen skygge for dag og nat bag timegrafen",
    "weather_dewpoint_help": "dugpunktet som en svag linje bag timekurven for temperatur",
    "weather_year_help": ("åbn i årsvisningen: højeste og laveste temperaturer og nedbør "
                          "sammenlignet med de seneste ti år (v skifter mellem udsigt / "
                          "måned / år)"),
    "weather_month_help": ("åbn med månedens timetemperaturer (piletasterne bladrer i "
                           "månederne; m skifter mellem temperatur / afvigelse)"),
    "weather_month_departure_help": ("åbn med månedens afvigelser fra timegennemsnittet over "
                                     "ti år"),

    "tides_metric_help": "højder i meter",
    "tides_imperial_help": "højder i fod",
    "tides_location_help": ("find den nærmeste station til 'lat,lng' eller et stednavn i "
                            "stedet for din position"),
    "tides_station_help": "stations-id eller -navn (enhver udbyder)",
    "tides_search_help": "søg efter en station og afslut; uden søgeord det samme som --nearby",
    "tides_nearby_help": "vis de nærmeste tidevandsstationer og afslut",
    "tides_month_help": ("åbn i månedsvisningen: en række for hver dags tidevand (v skifter "
                         "mellem visningerne)"),
    "tides_year_help": ("åbn i årsvisningen: forudsagte daglige tidevandsforskelle og målte "
                        "yderværdier, hvor de findes; kræver en kilde med forudsigelser for "
                        "hele året"),
    "tides_makeup_help": ("åbn med det der bevæger tidevandet: årsagerne gennem måneden, året "
                          "og Månens lange cyklus; kræver en kilde med forudsigelser for hele "
                          "året"),

    "sunshine_no_text_help": "skjul den ledsagende tekst, men behold sted og ur (t slår til/fra)",
    "sunshine_year_help": ("åbn i årsvisningen: hver af årets dage som en søjle af dag- og "
                           "nattehimmel (v skifter mellem visningerne)"),
    "sunshine_dst_help": ("vis i årsvisningen skift mellem sommer- og vintertid som trin, hver "
                          "dag med sin egen UTC-forskel (standard: dagens forskel hele året)"),
    "sunshine_hours_help": ("{choices}\nInddeler dagen efter en traditions timer. Bedetiderne "
                            "efter en navngiven konvention eller retsskole, f.eks. "
                            "islamic-mwl, står i 'linecast hours --help'. Standard: dit sprogs "
                            "egne, hvis det har nogen; 'linecast hours' gemmer et valg"),

    "moon_no_text_help": "skjul skivevisningens tekst (t slår til/fra; kalenderen uændret)",
    "moon_month_help": ("åbn i månedsvisningen: en kalender over månedens faser (v skifter "
                        "mellem visningerne)"),
    "moon_calendar_help": ("{choices}\nTilføjer en traditionel kalender og dens højtider, "
                           "eller Old Farmer's Almanac. Standard: dit sprogs egen kalender, "
                           "hvis det har en; 'linecast calendar' gemmer et valg"),
    "moon_week_start_help": ("dagen månedsvisningens uge begynder med. Standard: den dit "
                             "lands kalendere bruger; 'linecast week' gemmer et valg"),

    "sky_facing_help": ("hvilken vej du ser: et kompaspunkt (N, NE, E, …) eller en retning i "
                        "grader (standard: Månen, hvis den er oppe, ellers en klar planet, "
                        "ellers syd)"),
    "sky_at_help": ("åbn ved et himmelobjekt efter navn eller katalognummer (Vega, Jupiter, "
                    "Orion, M31), zoomet så det fylder billedet"),
    "sky_fov_help": ("hvor mange grader af himlen skærmen spænder over, 6 til 236 (standard "
                     "110; zoom direkte med + og -)"),
    "sky_culture_help": ("{choices}\nTegner en anden traditions stjernebilleder og "
                         "stjernenavne i stedet for IAU's; c bladrer i dem direkte. Standard: "
                         "dit sprogs egen himmel, hvis det har en; 'linecast culture' gemmer "
                         "et valg"),

    "radar_metric_help": ("metriske enheder: celsius, km/t (m/s på de sprog der bruger det), "
                          "kilometer"),
    "radar_imperial_help": "imperiske enheder: fahrenheit, mph, miles",
    "radar_zoom_help": "breddegrader vist fra top til bund (standard 6)",
    "radar_theme_help": ("{choices}\nFarveskalaen regn og sne tegnes i; t vælger en direkte. "
                         "Standard: terminal, en skala lavet af terminalens egen palet"),
    "radar_layer_help": ("{choices}\nHvad kortet viser: regn og sne fra radar eller den "
                         "timevise satellitmosaik af skyer; S skifter mellem dem direkte. "
                         "Standard: radar"),
    "radar_layers_help": ("{choices}\nLagt ovenpå: temperaturen som farvetone og vinden som "
                          "pile; 1 og 2 slår dem til og fra direkte. Standard: ingen af dem"),
    "radar_source_help": ("librewxr, rainviewer eller iem (NEXRAD, kun USA): én kilde til "
                          "billederne i stedet for den der er valgt til stedet, for at "
                          "sammenligne hvad hver af dem viser"),

    "maps_metric_help": "metriske enheder: kilometer og meter",
    "maps_imperial_help": "imperiske enheder: miles og fod",
    "maps_no_text_help": "skjul top- og bundlinjen (t slår til/fra; f styrer etiketter)",
    "maps_zoom_help": ("breddegrader vist fra top til bund (standard 0.05 i gadevisning, 4 i "
                       "terræn)"),
    "maps_view_help": ("et gadekort, terrænrelief eller now: terrænglobussen med dagslys og "
                       "skyer, der langsomt drejer, med tekst og etiketter skjult (t, f, mellemrum "
                       "slår til/fra). Standard: street"),
    "maps_to_help": "rute til et sted eller 'lat,lng' fra startpunktet",
    "maps_from_help": "rute fra et sted eller 'lat,lng' (standard: din position)",
    "maps_profile_help": "{choices}: hvordan ruten tilbagelægges (standard car)",

    "completion_description": ("Udskriv et fuldførelsesscript til shellen, der dækker alle "
                               "kommandoer, flag og de korte navne"),
    "completion_epilog": ("Bash og zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: gem scriptet under "
                          "~/.config/nushell/completions og `use` det fra config.nu; det "
                          "dækker de korte navne `linecast link` har oprettet til den tid."),
    "completion_shell_help": "bash, zsh, fish eller nu (nushell)",
    "completion_unknown_shell": "linecast completion: ukendt shell '{shell}'",
    "completion_shells": "Forventede en af: {shells}",

    "link_description": "Opret (eller fjern) de korte kommandoer som links til linecast",
    "link_dir_help": "hvor linkene skal ligge (standard: ved siden af linecast)",
    "link_remove_help": "fjern de links denne kommando har oprettet",
    "link_in": "i {directory}:",
    "link_linked": "{name}: linket til linecast",
    "link_copied": "{name}: kopi af linecast",
    "link_kept": "allerede linket: {names}",
    "link_refused": ("{name}: noget andet er installeret her og røres ikke (brug i stedet "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} er ikke i din PATH.",
    "link_removed": "fjernet: {names}",
    "link_none_removed": "intet at fjerne",
    "link_not_ours": "{name}: ikke et link til linecast, røres ikke",
    "link_no_binary": ("linecast link kræver det installerede linecast-program; kør det som "
                       "`linecast link`, ikke via python -m."),
    "link_not_a_directory": "{directory} er ikke en mappe.",
    "link_cannot_write": ("Kan ikke skrive i {directory}: {reason}. --dir lægger linkene i en "
                          "mappe i din PATH som du selv ejer, f.eks. ~/.local/bin."),

    "unknown_command": "linecast: ukendt kommando '{command}'",
    "did_you_mean": "Mente du '{command}'?",
    "run_help": "Kør 'linecast --help' for at se brugen.",
    "place_not_found": "Ingen steder matcher \"{query}\".",
    "place_off_planet": ("\"{query}\" ligger ikke på planeten: breddegraden går fra -90 til 90 "
                         "og længdegraden fra -180 til 180."),
    "search_failed": "Søgningen mislykkedes: {error}",
    "location_unknown": "Kunne ikke bestemme stedet.",
    "weather_unavailable": "Kunne ikke hente vejrdata.",
    # "eller:" is a letter wider than "Brug:", so "Brug:" takes the pad
    "search_usage_flag": "Brug:  {prog} --location LAT,LNG",
    "search_usage_or": "eller: linecast location set LAT,LNG",
    "search_usage": "Brug: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: ugyldig profil '{profile}' — vælg {choices}",
    "maps_geocoder_unreachable": "maps: kunne ikke nå en geokoder for {flag}",
    "radar_unknown_theme": "Ukendt radartema \"{theme}\". Temaer: {themes}.",
    "radar_unknown_layers": "Ukendt radarlag i \"{layers}\". Lag: temp, wind.",
    "radar_unknown_layer": "Ukendt radarlag. Lag: radar, satellite.",
    "radar_unknown_source": "Ukendt radarkilde. Kilder: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "ikke en retning: {text}",
    "sky_not_found": "intet på himlen hedder {name}",
    "sky_not_found_near": "intet på himlen hedder {name}; mente du {near}?",
    "tides_no_station_matching": ("Ingen stationer matcher \"{query}\". Prøv `linecast tides "
                                  "--nearby` for at se de nærmeste stationer."),
    "tides_location_unknown": "Kunne ikke bestemme stedet til at finde en tidevandsstation.",
    "tides_no_station": ("Ingen tidevandsstation inden for 100 sømil, og den globale "
                         "tidevandsmodel dækker ikke her (inde i landet?)."),
    "tides_no_station_try": ("Prøv `linecast tides --nearby` for at se de nærmeste stationer, "
                             "eller `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Sæt LINECAST_TIDECHECK_KEY (gratis på tidecheck.com) for at få "
                             "flere stationer med."),
    "tides_view_unavailable": ("{flag} er ikke tilgængelig for {station}: denne kilde har "
                               "ingen forudsigelser for hele året; prøv --month"),
    "tides_nearest": "Nærmeste tidevandsstationer:",
    "tides_more_stations": "... og {n} til",
    "tides_station_hint": "Brug `linecast tides --station <id or name>` for at se en af dem.",
    "tidecheck_used": "TideCheck: {used} af {limit} gratis forespørgsler brugt i dag (UTC)",
    "tidecheck_spent": ("TideCheck: alle {limit} gratis forespørgsler er brugt i dag (UTC); "
                        "kun gemte resultater, indtil kvoten nulstilles"),
    "tidecheck_sent": "TideCheck: {used} forespørgsler sendt i dag (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} forespørgsel sendt i dag (UTC)",

    "doctor_description": ("Vis hvor linecast gemmer sine filer, hvad den ser af terminalen, "
                           "og hvilke udbydere der svarer"),
    "doctor_offline_help": "spring forespørgslerne til udbyderne over",
    "doctor_json_help": "samme rapport som ét JSON-objekt, til fejlrapporter",

    "setting_fixed": "fast",
    "setting_overridden": "Den gemte indstilling ({saved}) tilsidesættes af {source}.",
    "setting_run_to_fix": "Kør {commands} for at låse den fast.",
    "setting_run_to_fix_one": "Kør {commands} for at låse én fast.",
    "setting_run_auto_default": "Kør '{command}' for at vende tilbage til standarden.",
    "setting_run_auto_again": "Kør '{command}' for at følge sproget igen.",
    "setting_run_auto_instead": "Kør '{command}' for at følge sproget i stedet.",
    "setting_help_show": "vis den nuværende indstilling for {name} (standard)",
    "setting_help_auto_language": "ryd den gemte indstilling og følg sproget",
    "config_unsaved": "Kunne ikke gemme indstillingerne i {path}: {reason}",
    "config_unreadable": "den kunne ikke læses ({error}); ret eller fjern den, og prøv igen",
    "config_not_object": "den indeholder ikke et JSON-objekt; ret eller fjern den, og prøv igen",

    "location_description": "Vis eller angiv et fast sted, der tilsidesætter IP-geolokalisering",
    "location_help_set": "gem et fast sted",
    "location_help_place": "stednavn eller 'lat,lng'",
    "location_help_auto": "ryd det faste sted og brug IP-geolokalisering",
    "location_help_search": "vis steder der matcher en søgning",
    "location_help_query": "en del af et stednavn",
    "location_auto_tag": "auto (IP-geolokalisering)",
    "location_run_auto": "Kør 'linecast location auto' for at vende tilbage til IP-geolokalisering.",
    "location_set": "Sted sat til {label} ({latlng})",
    "location_auto": "Sted sat til auto (IP-geolokalisering)",

    "language_description": "Vis eller angiv det sprog linecast taler",
    "language_help_action": ("vis det nuværende sprog (standard), gem en sprogkode, eller auto "
                             "for at følge terminalens sprog"),
    "language_epilog": ("Sprog: {codes}; de regionale varianter {variants}. Et locale-navn "
                        "virker også (zh-TW er zh-Hant, pt_BR er pt), og en anden kode på to "
                        "bogstaver gemmes til de udbydere der udgiver på det sprog (f.eks. "
                        "Indiens varsler), mens resten forbliver på engelsk."),
    "language_invalid": "'{value}' er ikke en sprogkode; vælg mellem {codes}",
    "language_unspoken": "ikke et sprog linecast taler, så engelsk undtagen hvor en udbyder har det",
    "language_default": "standard",
    "language_pick": "Kør 'linecast language <code>' for at vælge et af:",
    "language_variants": "eller en regional variant:",
    "language_run_auto": "Kør 'linecast language auto' for at følge terminalens sprog.",
    "language_set": "Sprog sat til {code} ({name})",
    "language_auto_locale": "Sprog sat til auto ({code} {name}, fra {source})",
    "language_auto_english": "Sprog sat til auto (engelsk)",

    "units_description": "Vis eller angiv de foretrukne måleenheder",
    "units_help_metric": "celsius, km/t (m/s på nogle sprog), mm og meter overalt",
    "units_help_imperial": "fahrenheit, mph, tommer og fod overalt",
    "units_help_auto": "ryd de gemte enheder og brug dit lands",
    "units_auto_unknown": "auto: land ukendt, derfor metric",
    "units_set_metric": "Enheder sat til metric (celsius, km/t eller m/s, mm, meter)",
    "units_set_imperial": "Enheder sat til imperial (fahrenheit, mph, tommer, fod)",
    "units_auto": "Enheder sat til auto (metric; imperial i USA)",

    "wind_description": "Vis eller angiv enheden for vindhastighed i weather og radar",
    "wind_help_kmh": "kilometer i timen, uanset de øvrige enheder",
    "wind_help_ms": "meter i sekundet, uanset de øvrige enheder",
    "wind_help_mph": "miles i timen, uanset de øvrige enheder",
    "wind_help_kn": "knob, uanset de øvrige enheder",
    "wind_help_auto": "ryd de gemte vindenheder og følg enhederne og sproget",
    "wind_auto_tag": "auto: enheder {units}, {code}",
    "wind_set": "Vindhastigheder sat til {unit}",
    "wind_auto": "Vindhastigheder sat til auto (følger enhederne og sproget)",

    "clock_description": "Vis eller angiv det foretrukne urformat (12-timers eller 24-timers)",
    "clock_help_12": "12-timersur overalt",
    "clock_help_24": "24-timersur overalt",
    "clock_help_auto": "ryd det gemte ur og brug dit lands",
    "clock_value": "{n}-timers",
    "clock_auto_unknown": "auto: land ukendt, derfor 24-timers",
    "clock_set": "Ur sat til {n}-timersformat",
    "clock_auto": "Ur sat til auto (følger landet)",

    "week_description": "Vis eller angiv dagen ugen begynder med i månens månedsvisning",
    "week_help_monday": "begynd ugen mandag overalt",
    "week_help_sunday": "begynd ugen søndag overalt",
    "week_help_saturday": "begynd ugen lørdag overalt",
    "week_help_auto": "ryd den gemte ugestart og brug dit lands",
    "week_auto_unknown": "auto: land ukendt, derfor monday",
    "week_set": "Ugestart sat til {week}",
    "week_auto": "Ugestart sat til auto (følger landet)",

    "dewpoint_description": "Vis eller angiv, om timegrafen har en dugpunktslinje",
    "dewpoint_help_off": "ingen dugpunktslinje på timegrafen",
    "dewpoint_help_on": "dugpunktet som en svag linje bag timekurven for temperatur",
    "dewpoint_help_auto": "ryd den gemte indstilling (off som standard)",
    "dewpoint_set": "Dugpunktslinje sat til {value}",
    "dewpoint_auto": "Dugpunktslinje sat til auto (off som standard)",

    "dates_description": "Vis eller angiv kalenderen datoer skrives i",
    "dates_help_gregorian": "gregorianske datoer på alle sprog",
    "dates_help_solar_hijri": "datoer i solar hijri, Irans borgerlige kalender, på alle sprog",
    "dates_auto_tag": "auto: solar-hijri med --lang fa, ellers gregorian",
    "dates_set": "Kalender for datoer sat til {choice} på alle sprog",
    "dates_auto": "Datoer sat til auto (solar-hijri med --lang fa, ellers gregorian)",

    "digits_description": "Vis eller angiv cifrene tal skrives med",
    "digits_help_latin": "0-9 på alle sprog",
    "digits_help_native": ("sprogets egne cifre (persisk ۰-۹ på persisk); sprog uden egne "
                           "cifre påvirkes ikke"),
    "digits_auto_tag": "auto: sprogets egne cifre, hvor det har dem, ellers 0-9",
    "digits_set_latin": "Cifre sat til 0-9 på alle sprog",
    "digits_set_native": "Cifre sat til hvert sprogs egne, hvor det har dem",
    "digits_auto": "Cifre sat til auto (sprogets egne cifre, hvor det har dem, ellers 0-9)",

    "icons_description": "Vis eller angiv det foretrukne ikonsæt",
    "icons_help_nerd": "Nerd Font-glyffer overalt (din skrifttype skal være en Nerd Font)",
    "icons_help_emoji": "standard-emoji overalt",
    "icons_help_plain": "ren Unicode overalt",
    "icons_help_auto": "ryd det gemte ikonsæt og vælg ud fra terminalen",
    "icons_detected": "Valgt ud fra terminalen; output til en pipe er altid plain.",
    "icons_set_nerd": "Ikoner sat til nerd (Nerd Font-glyffer)",
    "icons_set_emoji": "Ikoner sat til emoji (standard-emoji)",
    "icons_set_plain": "Ikoner sat til plain (ren Unicode)",
    "icons_auto": "Ikoner sat til auto (valgt ud fra terminalen)",

    "calendar_description": "Vis eller angiv den traditionelle kalender månen følger",
    "calendar_help_chinese": "农历 — måneder fra nymåner ved UTC+8",
    "calendar_help_japanese": "旧暦 — samme regler ved UTC+9",
    "calendar_help_korean": "음력 — samme regler ved UTC+9",
    "calendar_help_vietnamese": "âm lịch — samme regler ved UTC+7",
    "calendar_help_thai": "จันทรคติไทย — Suriyayart-beregningen med วันพระ og højtider",
    "calendar_help_hawaiian": ("Kaulana Mahina — nætter talt fra den første synlige månesigd "
                               "over Hawaiʻi"),
    "calendar_help_samoan": ("Amerikansk Samoa — nætter talt fra den første synlige månesigd "
                             "over Pago Pago"),
    "calendar_help_chamorro": ("Guam — nætter talt fra den første synlige månesigd over "
                               "Hagåtña"),
    "calendar_help_refaluwasch": "CNMI — de samme nætter med CHamoru- og Refaluwasch-navne sammen",
    "calendar_help_islamic": ("Umm al-Qura — hijri-datoen efter Saudi-Arabiens borgerlige regel "
                              "med ramadan, de to eid-fester og de øvrige helligdage"),
    "calendar_help_hebrew": ("Jødisk kalender — datoen efter den faste kalender med rosh "
                             "hashanah, pesach og de øvrige helligdage"),
    "calendar_help_icelandic": ("Misseristal — den gamle islandske kalenders sommer- og "
                                "vinteruger, dens måneder fra Harpa til Einmánuður og dens "
                                "navngivne dage og måner"),
    "calendar_help_almanac": "Old Farmer's Almanac — havearbejde efter månen og solunarperioder",
    "calendar_help_none": "ingen kalenderlinjer, uanset sprog",
    "calendar_help_auto": "ryd den gemte kalender og følg sproget",
    "calendar_natural": ("chinese med --lang zh, japanese med ja, korean med ko, vietnamese "
                         "med vi, thai med th, islamic med fa, ar eller ur, hebrew med he, "
                         "icelandic med is; ellers none"),
    "calendar_set_none": "Kalender slået fra; månepanelet viser kun fasen",
    "calendar_set_lunisolar": ("Kalender sat til {choice}: månen viser månekalenderens dato, "
                               "solperiode og næste højtid på alle sprog"),
    "calendar_set_hawaiian": ("Kalender sat til {choice}: månen navngiver hver nat — pō "
                              "mahina, dens anahulu og dens råd — på alle sprog"),
    "calendar_set_samoan": ("Kalender sat til {choice}: månen navngiver hver nat efter "
                            "Amerikansk Samoas månekalender — Masina Fou til Masina Maunā — "
                            "på alle sprog"),
    "calendar_set_chamorro": ("Kalender sat til {choice}: månen navngiver hver nat efter Guams "
                              "månekalender — Sinahen Håcha til Sinahi — på alle sprog"),
    "calendar_set_refaluwasch": ("Kalender sat til {choice}: månen navngiver hver nat efter "
                                 "CNMI's månekalender, CHamoru-navnet med Refaluwasch-navnet "
                                 "ved siden af, på alle sprog"),
    "calendar_set_islamic": ("Kalender sat til {choice}: månen viser hijri-datoen efter Umm "
                             "al-Qura-kalenderen, den kommende måned og den næste helligdag på "
                             "alle sprog"),
    "calendar_set_hebrew": ("Kalender sat til {choice}: månen viser den jødiske dato, den "
                            "kommende måned og den næste helligdag på alle sprog"),
    "calendar_set_icelandic": ("Kalender sat til {choice}: månen viser sommer- eller "
                               "vinterugen, måneden og den gamle islandske kalenders navngivne "
                               "dage og måner på alle sprog"),
    "calendar_set_thai": ("Kalender sat til {choice}: månen viser månekalenderens dato, den "
                          "kommende วันพระ og den næste højtid på alle sprog"),
    "calendar_set_almanac": ("Kalender sat til {choice}: månen viser Old Farmer's regel for "
                             "havearbejde og dagens solunarperioder på alle sprog"),
    "calendar_auto": ("Kalender sat til auto (chinese med --lang zh, japanese med ja, korean "
                      "med ko, vietnamese med vi, thai med th, islamic med fa, ar eller ur, hebrew "
                      "med he, icelandic med is; ellers none)"),

    "hours_description": "Vis eller angiv timesystemet sunshine inddeler dagen efter",
    "hours_help_halachic": ("zmanim efter Gr\"a: fra solopgang til solnedgang delt i tolv, med "
                            "dagens tidspunkter"),
    "hours_help_halachic_mga": ("zmanim efter Magen Avraham: alot til tzeit, tooghalvfjerds "
                                "minutter på hver side"),
    "hours_help_roman": "tolv horae om dagen, fire vigiliae om natten",
    "hours_help_japanese": "不定時法 — seks koku om dagen og seks om natten efter Edo-klokkerne",
    "hours_help_islamic": ("bedetiderne fra Fajr til Isha efter landets konvention, og fasten "
                           "i ramadan"),
    "hours_help_islamic_hanafi": "det samme, med Asr efter hanafi-skolen",
    "hours_help_islamic_shafii": "det samme, med Asr efter shafi'i-skolen",
    "hours_help_method": "konventionen fra {name}",
    "hours_help_swahili": ("swahilitid: saa 1 asubuhi klokken syv, saa 1 usiku klokken syv om "
                           "aftenen"),
    "hours_help_none": "ingen timer, uanset sprog",
    "hours_help_auto": "ryd de gemte timer og følg sproget",
    "hours_natural": "swahili med --lang sw, ellers none",
    "hours_run_to_choose": "Kør {commands} for at inddele dagen efter et af dem.",
    "hours_run_auto": "Kør '{command}' for at rydde indstillingen.",
    "hours_set_none": "Timer slået fra; sunshine beholder det borgerlige ur",
    "hours_set_halachic": ("Timer sat til {choice}: sunshine inddeler dagen i zmanim efter "
                           "Gr\"a: tolv timer fra solopgang til solnedgang og dagens tidspunkter "
                           "fra alot til tzeit"),
    "hours_set_halachic_mga": ("Timer sat til {choice}: sunshine inddeler dagen i zmanim efter "
                               "Magen Avraham: tolv timer fra alot til tzeit, tooghalvfjerds "
                               "minutter før solopgang og efter solnedgang"),
    "hours_set_roman": ("Timer sat til {choice}: sunshine inddeler dagen i dagens tolv horae og "
                        "nattens fire vigiliae"),
    "hours_set_japanese": ("Timer sat til {choice}: sunshine inddeler dagen i dagens og nattens "
                           "seks koku, 明六つ til 暮六つ, som Edo-klokkerne slog dem"),
    "hours_set_islamic": ("Timer sat til {choice}: sunshine inddeler dagen efter bedetiderne "
                          "fra Fajr til Isha efter landets konvention, og fasten i ramadan"),
    "hours_set_swahili": ("Timer sat til {choice}: sunshine inddeler dagen i swahilitid: tolv "
                          "timer fra klokken seks om morgenen og tolv fra klokken seks om "
                          "aftenen, saa 1 asubuhi klokken syv"),
    "hours_set_islamic_hanafi": ("Timer sat til {choice}: sunshine inddeler dagen efter "
                                 "bedetiderne med hanafi-skolens senere Asr"),
    "hours_set_islamic_shafii": ("Timer sat til {choice}: sunshine inddeler dagen efter "
                                 "bedetiderne med shafi'i-skolens Asr, uanset land"),
    "hours_set_method": ("Timer sat til {choice}: sunshine inddeler dagen efter bedetiderne "
                         "ifølge konventionen fra {name}, uanset land"),
    "hours_auto": "Timer sat til auto (swahili med --lang sw, ellers none)",

    "culture_description": ("Vis eller angiv den himmeltradition sky tegner: hvis "
                            "stjernebilleder og stjernenavne den bruger"),
    "culture_help_none": "IAU's himmel, uanset sprog",
    "culture_help_auto": "ryd den gemte himmeltradition og følg sproget",
    "culture_natural": "chinese med --lang zh; ellers IAU's himmel",
    "culture_run_to_fix": ("Kør 'linecast culture NAME' for at låse én fast; 'linecast culture "
                           "--help' viser dem."),
    "culture_set_none": "Himmeltradition slået fra; himlen beholder IAU's stjernebilleder og navne",
    "culture_set": ("Himmeltradition sat til {choice} ({title}): himlen tegner dens "
                    "stjernebilleder og stjernenavne på alle sprog"),
    "culture_auto": "Himmeltradition sat til auto (chinese med --lang zh; ellers IAU's himmel)",
}


DOCTOR = {
    "paths": "stier",
    "terminal": "terminal",
    "preferences": "præferencer",
    "environment": "miljø",
    "providers": "udbydere",
    "version": "version",
    "platform": "platform",
    "install": "installation",
    "settings": "indstillinger",
    "cache": "cache",
    "map_tiles": "kortfliser",
    "color": "farver",
    "size": "størrelse",
    "icons": "ikoner",
    "glyph_check": "glyftest",
    "glyph_width": "glyfbredde",
    "theme": "tema",
    "right_to_left": "højre mod venstre",
    "script_check": "skrifttest",
    "units": "enheder",
    "wind": "vind",
    "clock": "ur",
    "dewpoint": "dugpunkt",
    "week": "uge",
    "dates": "datoer",
    "digits": "cifre",
    "location": "sted",
    "language": "sprog",
    "calendar": "kalender",
    "culture": "himmeltradition",
    "hours": "timer",
    "install_temporary": "midlertidig (get.sh); `pip install linecast` for at beholde den",
    "settings_exists": "findes; {keys}",
    "settings_ignored": "{name} (ignoreret)",
    "settings_no_keys": "ingen nøgler",
    "not_created": "ikke oprettet endnu",
    "cache_exists": "findes; {count} filer, {size}",
    "cache_exists_one": "findes; {count} fil, {size}",
    "more_than": "mere end {count}",
    "cache_writable": "skrivbar",
    "cache_not_writable": "IKKE skrivbar ({reason})",
    "map_tiles_size": "{size} af det (loft {cap}, ryddes når maps starter)",
    "cache_legacy": ("den gamle placering; ~/Library/Caches/linecast tager over, når denne er "
                     "fjernet"),
    "size_unknown": "ukendt (ikke en terminal)",
    "unset": "ikke sat",
    "set": "sat",
    "not_tty": "stdout er ikke en tty",
    "theme_classic": "fast palet (--classic-colors)",
    "theme_probed": "terminalens palet (forespurgt)",
    "theme_not_tty": "fast palet (ikke forespurgt: stdout er ikke en tty)",
    "theme_no_answer": "fast palet (terminalen svarede ikke på forespørgslen)",
    "theme_tmux": "inde i {name}; videresendelse af terminalens palet kræver tmux 3.6 eller nyere",
    "icons_nerd": "nerd font (denne terminal har glyfferne indbygget)",
    "icons_emoji": ("emoji (interaktiv terminal; kør 'linecast icons nerd', hvis din skrifttype "
                    "er en Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout er ikke en tty)",
    "icons_plain_console": ("plain (denne konsol vides ikke at kunne tegne emoji; 'linecast "
                            "icons' vælger et sæt)"),
    "glyphs_measured": "terminalens egne svar",
    "glyphs_assumed": "antaget; terminalen svarede ikke på forespørgslen",
    "bidi_off": "ikke ordnet (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminalen (LINECAST_BIDI=terminal) ordner hvert stykke og forbinder "
                          "bogstaverne, hvor linecast placerer det"),
    "bidi_terminal_known": ("{terminal} ordner hvert stykke og forbinder bogstaverne, hvor "
                            "linecast placerer det"),
    "bidi_misplaces": ("{terminal} tegner det der følger efter højre-mod-venstre-tekst for "
                       "langt til højre, hvilket linecast ikke kan rette: brug en anden "
                       "terminal til persisk, arabisk eller hebraisk"),
    "bidi_reads_backwards": ("hvis persisk, arabisk eller hebraisk læses baglæns, er "
                             "terminalens egen bidi-gengivelse slået fra: sæt "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast ordner og forbinder bogstaverne og beder terminalen tegne dem, "
                      "som de sendes"),
    "bidi_tmux": ("inde i tmux når forespørgslen kun den ydre terminal med 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "tidevand {units} ({source})",
    "location_auto": "auto (IP-geolokalisering)",
    "nothing_set": "intet sat",
    "providers_skipped": "sprunget over (--offline)",
}
