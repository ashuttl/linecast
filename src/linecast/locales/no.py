"""Norwegian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Norsk"


SETTINGS = {
    "decimal": ",",
    "metric_wind": "m/s",
}


DAY_NAMES = ["man", "tir", "ons", "tor", "fre", "lør", "søn"]


FULL_DAY_NAMES = ["mandag", "tirsdag", "onsdag", "torsdag", "fredag", "lørdag", "søndag"]


MONTHS = ["jan", "feb", "mar", "apr", "mai", "jun",
          "jul", "aug", "sep", "okt", "nov", "des"]
FULL_MONTHS = ["januar", "februar", "mars", "april", "mai", "juni",
               "juli", "august", "september", "oktober", "november", "desember"]


# Lower case, as Norwegian writes month names; the usual transliterations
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


MOON_PHASES = ["Nymåne", "Voksende månesigd", "Første kvarter", "Voksende måne",
               "Fullmåne", "Avtagende måne", "Siste kvarter", "Avtagende månesigd"]


HELP = {
    "settings": "innstillinger",
    "save_settings": "Lagre endringer",
    "unsaved": "ikke lagret",
    "saved": "lagret",
    "settings_saved": "Lagret som standard.",
    "hint_colors": "farger",
    "hint_mode": "modus",
    "hint_view": "bytt visning",
    "weather_views": "varsel / måned / år",
    "month_colors": "temperatur / avvik fra gjennomsnitt",
    "history_refresh": "oppdater timehistorikk",
    "hint_help": "hjelp",
    "key_wheel": "hjul",
    "key_space": "mellomrom",
    "key_hover": "pek",
    "key_click": "klikk",
    "key_drag": "dra",
    "key_enter": "enter",
    "forecast": "bla i varselet",
    "now": "tilbake til nå",
    "alert": "les et varsel",
    "radar_hover": "les varsler, temperatur og vind",
    "browser": "åpne varsel i nettleser",
    "refresh": "oppdater varselet",
    "time30": "flytt tiden 30 minutter",
    "time15": "flytt tiden 15 minutter",
    "year": "dag- / årsvisning",
    "bar_colors": "søylefarger",
    "sun_times": "soloppgang og solnedgang",
    "turn_moon": "drei månen",
    "hide_text": "skjul / vis teksten",
    "calendar": "skive / kalender",
    "months": "bytt måned",
    "years": "bytt år",
    "days": "bytt dag",
    "ends": "start / slutt",
    "tide_views": "dag- / måneds- / årsvisning / sammensetning",
    "tide_views_no_year": "dag- / månedsvisning",
    "tide_times": "vannstanden den timen",
    "moon_times": "fase og oppgang / nedgang",
    "day": "åpne dagen i månevisning",
    "look": "se rundt",
    "target": "gå til objekt; igjen til oppgang",
    "figures": "stjernebilder / navn",
    "cultures": "himmeltradisjoner",
    "calendars": "tradisjonelle kalendere",
    "play_time": "tid: time / dag / uke per sekund",
    "compass": "se N, NØ, Ø, SØ, S, SV, V, NV",
    "zenith": "se rett opp",
    "moon": "se mot månen når den er oppe",
    "frames": "bla i bilder og sett på pause",
    "play": "spill / pause (tilbake til nå)",
    "temperature": "temperaturlag",
    "wind": "vindlag",
    "alerts": "varsellag",
    "theme": "velg tema",
    "satellite": "radar / satellitt",
    "help_title": "taster",
    "help_close": "esc lukk",
    "help_pan": "flytt",
    "help_hover": "identifiser",
    "help_zoom": "zoom",
    "help_search": "søk",
    "help_keys": "denne listen",
    "help_quit": "avslutt",
}


WEATHER = {
    "month_temperature": "Temperatur time for time",
    "month_departure": "Avvik fra timegjennomsnittet {span}",
    "month_from_average": "{value} fra gjennomsnittet",
    "month_at_average": "gjennomsnitt",
    "month_estimate": "Nylig modellestimat",
    "month_repeat": "Gjentatt klokkeslett: gjennomsnitt av begge målinger",
    "month_small": "Denne visningen krever minst {cols} kolonner og {rows} rader.",
    "month_loading": "Laster timehistorikk…",
    "month_unavailable": "Timehistorikk er utilgjengelig.",
    "month_partial": "Noe av timehistorikken er utilgjengelig.",
    "month_average": "Gjennomsnitt: samme klokkeslett, datoer innen sju dager, ti år.",
    "month_rows": "To dager per rad i lave terminaler; pek for å lese begge.",
    "month_missing": "Manglende timer er tomme; gjentatte timer vises som gjennomsnitt.",
    "month_extremes": "Høyre kolonne: laveste og høyeste timeverdi i hver rad.",
    "today": "i dag",
    "today_short": "I d",
    "forecast_stale": "Dette varselet er fra {day}; et nyere kunne ikke hentes.",
    "forecast_stale_at": "Dette varselet er fra {day}; et nyere kunne ikke hentes kl. {time}.",
    "forecast_fetching": "Henter et nyere varsel…",
    "loading": "Laster",
    "alerts_unavailable": "Farevarsler kunne ikke hentes.",
    "alerts_stale": "Farevarsler sist oppdatert {when}; nyere kunne ikke hentes.",
    "retry_run": "Kjør på nytt for å prøve igjen.",
    "retry_key": "Trykk r for å prøve igjen.",
    "credit_forecast": "Værdata fra {source}",
    "credit_alerts": "Varsler fra {source}",
    "credit_current": "Været nå fra {source}",
    "credit_observed": "Observert kl. {time} på {place}, {distance} unna",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "unit_kmh": "km/t",
    "feels": "føles",
    "wind": "Vind",
    "gusts": "kast",
    "humidity": "Fuktighet",
    "chance": "{p} sannsynlighet",
    "chance_of": "{p} sannsynlighet for {what}",
    "cloud": "Skyer {p}",
    "heaviest_around": "kraftigst rundt {time}",
    "amount_between": "{amount} mellom {a} og {b}",
    "amount_all_day": "{amount} gjennom dagen",
    "dew_pt": "Duggpkt",
    "uv": "UV",
    "aqi": "AQI",
    "until": "til {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "Den høye luftfuktigheten får det til å føles varmere",
    "feels_sun": "Sola får det til å føles varmere",
    "feels_wind": "Vinden får det til å føles kaldere",
    "feels_dry": "Den tørre lufta får det til å føles kaldere",
    # Comparative line
    "same_temp": "omtrent som {ref_day}",
    "bit_warmer": "litt høyere enn {ref_day}",
    "bit_cooler": "litt lavere enn {ref_day}",
    "warmer": "høyere enn {ref_day}",
    "cooler": "lavere enn {ref_day}",
    "much_warmer": "mye høyere enn {ref_day}",
    "much_cooler": "mye lavere enn {ref_day}",
    "today_subj": "I dag",
    "tomorrow_subj": "I morgen",
    "yesterday": "i går",
    "today_ref": "i dag",
    "will_be": "{subject} blir makstemperaturen {comparison}",
    # Precipitation line
    "ending": "{desc} som gir seg {time}",
    "continuing": "{desc} hele dagen",
    "ending_becoming": "{desc}, deretter {peak} {peak_time}, som gir seg {time}",
    "continuing_becoming": "{desc}, {peak_time} over i {peak} som varer resten av dagen",
    "starting": "Trolig {desc} {time}",
    "starting_becoming": "Trolig {desc} {time}, deretter {peak} {peak_time}",
    "shortly": "snart",
    "in_about_an_hour": "om cirka en time",
    "in_a_couple_hours": "om et par timer",
    "around": "rundt {time}",
    "around_noon": "midt på dagen",
    # Tomorrow's hours by the clock, and a span of hours in one day,
    # its "kl." said once: "fra kl. 7 til 10".  Noon is "midt på
    # dagen", which takes "fra" and "til" but no "rundt"
    "around_tomorrow": "i morgen rundt {time}",
    "span_hours": "fra {start} til {to}",
    "span_hours_tomorrow": "i morgen fra {start} til {to}",
    "around_noon_tomorrow": "i morgen midt på dagen",
    "noon_from": "kl.\u00a012",
    "noon_to": "kl.\u00a012",
    "midnight": "midnatt",
    "same_time": "samtidig",
    # After the word for "by": the snow that is down by then
    "same_time_by": "da",
    "overnight": "i natt",
    "early_tomorrow_morning": "tidlig i morgen",
    "tomorrow_morning": "i morgen formiddag",
    "tomorrow_afternoon": "i morgen ettermiddag",
    "tomorrow_evening": "i morgen kveld",
    "on_day": "på {day}",
    # Past precip
    "past_precip": "{amt} {ptype} det siste døgnet",
    "snow": "snø",
    "rain": "regn",
    "mixed_precip": "blandet nedbør",
    # Daily precip types
    "Snow": "Snø",
    "Rain": "Regn",
    "Mix": "Bland.",
    "alert_unnamed": "Ukjent",
    # Alert modal hints
    "q_to_close": "q for å lukke",
    "o_to_open": "o for å åpne i nettleser",
    "scroll": "rull",
    "space_to_now": "mellomrom for å gå tilbake",
    # Historical comparison
    "hist_near_avg": "nær gj.snitt",
    "hist_above_avg": "{diff} over gj.snitt",
    "hist_below_avg": "{diff} under gj.snitt",
    "avg": "gj.snitt",
    "of_water": "{amt} vann",
    "degrees": "{n}\u00a0grader",
    "warmer_by": "{diff} høyere enn {ref_day}",
    "cooler_by": "{diff} lavere enn {ref_day}",
    "starting_chance": "Mulighet for {desc} {time}",
    "starting_chance_becoming": "Mulighet for {desc} {time}, deretter {peak} {peak_time}",
    "starting_sure": "{desc} {time}",
    "starting_sure_becoming": "{desc} {time}, deretter {peak} {peak_time}",
    "continuing_night": "{desc} hele natten",
    "continuing_night_becoming": "{desc}, {peak_time} over i {peak} som varer resten av natten",
    "more_later": "{desc} igjen {time}",
    # The end of rain still to come, said after its start
    "starting_ending": "{sentence}, før det gir seg {time}",
    # The snowfall on the sentence about the snow; the inch keeps its mark
    "snow_about": "omtrent {amt}",
    "snow_about_inch": "omtrent 1″",
    "snow_under_inch": "under 1″",
    "snow_by": "{time} ligger det {amount} snø",
    "snow_first": "Først kommer det {amount} snø",
    "snow_more_ending": "{sentence} etter {amount} til",
    "snow_more_by": "{sentence}, {amount} til innen {time}",
    "snow_in_all": "{sentence}, totalt {amount}",
    "fog_ending": "Tåken letter {time}",
    "fog_continuing": "Tåke hele dagen",
    "fog_continuing_night": "Tåke hele natten",
    "fog_starting": "Tåke {time}",
    "fog_starting_ending": "Tåke {time}, som letter {end}",
    "then_early_morning": "tidlig om morgenen",
    "then_morning": "om formiddagen",
    "then_later_morning": "senere på formiddagen",
    "then_afternoon": "om ettermiddagen",
    "then_later_afternoon": "senere på ettermiddagen",
    "then_evening": "om kvelden",
    "then_later_evening": "senere på kvelden",
    "this_morning": "i formiddag",
    "this_afternoon": "i ettermiddag",
    "this_evening": "i kveld",
    "tonight": "i natt",
    "sky_clearing": "Det klarner opp {time}",
    "sky_clouding": "Det skyer til {time}",
    "on_full_day": "på {day}",
    "rain_next_chance": "Mulighet for {desc} {time}",
    "rain_next_likely": "Trolig {desc} {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "på {first} og {second}",
    "from_day_to_day": "fra {first} til {last}",
    "rain_run_heaviest": "{sentence}, kraftigst {day}",
    "tomorrow_and_day": "i morgen og på {second}",
    "from_tomorrow_to_day": "fra i morgen til {last}",
    "on_tomorrow": "i morgen",
    "rain_run_with": "{sentence}, med {with} {day}",
    "rain_run_then": "{sentence}, deretter {with} {day}",
    "rain_run_heaviest_with": "{sentence}, kraftigst {day} med {with}",
    "gusts_to": "Vindkast opp til {speed} {time}",
    "with_gusts": "{sentence}, med vindkast opp til {speed}",
    "freeze_tonight": "Frost {time}, ned til {temp}",
    "freeze_light": "Frost {time}",
    "feels_ahead_hot": "{time} føles det som {temp}",
    "feels_ahead_hot_humid": "{time} får den høye luftfuktigheten det til å føles som {temp}",
    "feels_ahead_hot_sun": "{time} får sola det til å føles som {temp}",
    "feels_ahead_cold": "{time} føles det som {temp}",
    "feels_ahead_cold_wind": "{time} får vinden det til å føles som {temp}",
    "degrees_one": "{n}\u00a0grad",
    "will_be_then": "Makstemperaturen blir da {comparison}",
    "high_up_to": "Temperaturen kommer opp i {temp} {time}",
    "high_only_up_to": "Temperaturen kommer bare opp i {temp} {time}",
    "highs_warmer": "Varmere {day}",
    "highs_cooler": "Kjøligere {day}",
    "highs_much_warmer": "Mye varmere {day}",
    "highs_much_cooler": "Mye kjøligere {day}",
    "highs_then_cooler": "{change}, deretter kjøligere igjen {then}",
    "highs_then_warmer": "{change}, deretter varmere igjen {then}",
    "ending_heavier": "{desc} som tiltar {peak_time} og gir seg {time}",
    "continuing_heavier": "{desc} hele dagen, tiltakende {peak_time}",
    "continuing_night_heavier": "{desc} hele natten, tiltakende {peak_time}",
    "starting_heavier": "Trolig {desc} {time}, tiltakende {peak_time}",
    "starting_chance_heavier": "Mulighet for {desc} {time}, tiltakende {peak_time}",
    "starting_sure_heavier": "{desc} {time}, tiltakende {peak_time}",
}


CONDITIONS = {
    0: "Klart", 1: "Lettskyet", 2: "Delvis skyet", 3: "Overskyet",
    45: "Tåke", 48: "Rimtåke",
    51: "Lett yr", 53: "Yr", 55: "Kraftig yr",
    56: "Underkjølt yr", 57: "Underkjølt yr",
    61: "Lett regn", 63: "Regn", 65: "Kraftig regn",
    66: "Underkjølt regn", 67: "Underkjølt regn",
    71: "Lett snø", 73: "Snø", 75: "Kraftig snø", 77: "Snøkorn",
    80: "Lette byger", 81: "Byger", 82: "Kraftige byger",
    85: "Snøbyger", 86: "Kraftige snøbyger",
    95: "Tordenvær", 96: "Tordenvær", 99: "Tordenvær",
    "mostly_cloudy": "Skyet",
}


PRECIP = {
    51: "lett yr", 53: "yr", 55: "kraftig yr",
    56: "underkjølt yr", 57: "underkjølt yr",
    61: "lett regn", 63: "regn", 65: "kraftig regn",
    66: "underkjølt regn", 67: "underkjølt regn",
    71: "lett snø", 73: "snø", 75: "kraftig snø", 77: "snøkorn",
    80: "lette byger", 81: "byger", 82: "kraftige byger",
    85: "snøbyger", 86: "kraftige snøbyger",
    95: "tordenvær", 96: "tordenvær", 99: "tordenvær",
}


LOCATIONS = {
    "locations": "Steder",
    "add": "Legg til sted",
    "clear": "Tøm nylige steder",
    "loading": "Laster {name}…",
    "failed": "Kunne ikke laste været for {name}. Prøv igjen.",
    "save": "Lagre {name} som standard",
    "saved": "{name} er lagret som standardsted for alle visninger.",
    "save_failed": "Kunne ikke lagre standardstedet. Prøv igjen.",
    "place_failed": "Kunne ikke laste {name}. Prøv igjen.",
}


RADAR = {
    "loading": "laster…",
    "hint": "mellomrom spill/pause · rull/←→ steg · +/- zoom · dra for å flytte / wasd · 1 temp · 2 vind · c tema · v satellitt · q avslutt",
    "theme": "tema",
    "now": "nå",
    "near": "{dist} {unit} {dir} for {name}",
    "compass": "N NØ Ø SØ S SV V NV",
    "forecast": "prognose",
    "echo_pct": "{pct}% ekko",
    "cloud_pct": "{pct}% skyer",
    "water": "vann",
    "radar_unavailable": "radar utilgjengelig ({err})",
    "credit_model": "Nedbørsmodell fra {source} (ingen radar her)",
    "no_frames": "ingen radarbilder tilgjengelig",
}


MAPS = {
    "hint": "wasd · v visning · / søk · ? hjelp",
    "hint_route": "r rute · n tøm",
    "credit_terrain": "Terreng: {source}",
    "credit_lights": "Lys: {source}",
    "credit_clouds": "Skyer: {source}",
    "credit_lake_depths": "Innsjødybder: {source}",
    "credit_directions": "Ruter: {source}",
    "unavailable": "terreng utilgjengelig ({err})",
    "streets_unavailable": "fliser utilgjengelige ({err})",
    "offline": "ingen fliser",
    "mode_terrain": "terreng",
    "mode_street": "gatekart",
    "sun_over": "solen over {place}",
    "search_prompt": "søk etter steder",
    "search_dest_prompt": "søk etter mål",
    "search_origin_prompt": "søk etter start",
    "search_hint": "↑↓ velg · enter dra · esc lukk",
    "search_none": "ingen treff",
    "search_error": "søk utilgjengelig",
    "dir_wait": "beregner…",
    "dir_none": "ingen rute",
    "dir_unavailable": "ruter utilgjengelige",
    "profile_car": "med bil",
    "profile_bike": "med sykkel",
    "profile_foot": "til fots",
    "dir_from": "fra",
    "dir_to": "til",
    "dir_mode": "modus",
    "steps_hint": "↑↓ steg · esc lukk",
    "help_zoom_pointer": "zoom ved pekeren",
    "help_reset": "tilbake til start",
    "help_view": "gatekart · terreng",
    "help_labels": "etiketter & linjer",
    "help_sky": "dagslys · skyer",
    "sky_daylight": "dagslys",
    "sky_clouds": "skyer",
    "help_spin": "snurr globusen",
    "help_directions": "rute",
    "help_origin": "velg start",
    "help_profile": "reisemåte",
    "poi_airport": "flyplass",
    "poi_peak": "topp",
    "poi_station": "stasjon",
    "poi_hospital": "sykehus",
    "poi_civic": "offentlig · skole",
    "poi_lodging": "overnatting",
    "poi_notable": "museum · severdighet",
    "poi_worship": "gudshus",
    "poi_ferry": "ferje · havn",
    "poi_other": "sted",
    "poi_capital": "hovedstad",
    "hov_motorway": "motorvei",
    "hov_ramp": "avkjøring",
    "hov_trunk": "riksvei",
    "hov_primary": "hovedvei",
    "hov_secondary": "sekundærvei",
    "hov_minor": "gate",
    "hov_service": "servicevei",
    "hov_path": "sti",
    "hov_rail": "jernbane",
    "hov_transit": "kollektivlinje",
    "hov_ferry": "ferge",
    "hov_river": "elv",
    "hov_stream": "bekk",
    "hov_runway": "rullebane",
    "hov_taxiway": "taksebane",
    "hov_border": "grense",
    "hov_coast": "kystlinje",
    "hov_water": "vann",
    "hov_park": "park",
    "hov_building": "bygning",
    "hov_urban": "bebyggelse",
}


TIDES = {
    "space_to_now": "mellomrom for å gå tilbake",
    "waves": "Bølger",
    "swell": "Dønning",
    "water": "Vann",
    "tide_model": "Open-Meteos tidevannsmodell",
    "model_point": "Tidevannsmodell",
    "station_id": "Stasjon {id}",
    "loading": "Laster",
    "no_tides": "Ingen tidevannsvarsel for {name}.",
    "load_failed": "Kunne ikke laste tidevannet for {name}. Prøv igjen.",
    "high": "Høyvann",
    "low": "Lavvann",
    "no_data": "Ingen tidevannsdata",
    "flood_stage": "oversvømmelsesgrense",
    "highest_on": "høyest {h} {date}",
    # Not "varslet": Kartverket's vannstandsvarsel adds the weather; this is the tide table alone
    "predicted": "forutsagt",
    "measured": "målt",
    "modeled": "modellert",
    "makeup_headline": "Hva som beveger tidevannet her",
    "makeup_twice": "To ganger i døgnet",
    "makeup_once": "Én gang i døgnet",
    "makeup_moon": "Månen",
    "makeup_sun": "Solen",
    "makeup_distance": "Månens avstand",
    # The tilt of the path, not of the body, which would read as an axis or a tipped crescent
    "makeup_moon_tilt": "Månebanens helning",
    "makeup_sun_tilt": "Solbanens helning",
    "makeup_key_size": "Hver høyde er halve tidevannsforskjellen fra den årsaken alene.",
    "makeup_key_gain": "× sammenligner høyden med det samme bidraget i et idealisert verdenshav.",
    "makeup_key_sea": "Havets form og dybde endrer hvor stort bidraget blir her.",
    "makeup_key_phases": "nymåne, fullmåne",
    "makeup_mark_near": "p",
    "makeup_key_near": "månen nærmest",
    "makeup_key_far": "lengst mot nord, sør",
    "makeup_key_equator": "over ekvator",
}


SUNSHINE = {
    "today": "i dag",
    "in_day": "om {n} dag",
    "in_days": "om {n} dager",
    "day_ago": "for {n} dag siden",
    "days_ago": "for {n} dager siden",
    "sky_night": "natt",
    "sky_astronomical": "astronomisk tussmørke",
    "sky_nautical": "nautisk tussmørke",
    "sky_civil": "borgerlig tussmørke",
    "sky_day": "dag",
    "midnight_sun": "midnattssol",
    "polar_night": "mørketid",
    "solar_noon": "solmiddag",
    "sunrise": "soloppgang",
    "sunset": "solnedgang",
}


HOURS = {"night": "natt", "in_time": "om {dur}", "koku": "1 koku", "fast": "faste",
         "midnight": "midnatt", "iftar": "iftar",
         "candles": "lys", "candle_lighting": "lystenning",
         "koku_half": "{name} ½"}


# The animals as no.wikipedia's "Den kinesiske kalender" names the years:
# hare, sau
EDO_HOURS = {
    "ake_mutsu": "daggry seks",
    "ake_mutsu_full": "daggry seks, harens time",
    "asa_itsutsu": "morgen fem",
    "asa_itsutsu_full": "morgen fem, dragens time",
    "asa_yotsu": "morgen fire",
    "asa_yotsu_full": "morgen fire, slangens time",
    "hiru_kokonotsu": "middag ni",
    "hiru_kokonotsu_full": "middag ni, hestens time",
    "hiru_yatsu": "dag åtte",
    "hiru_yatsu_full": "dag åtte, sauens time",
    "yuu_nanatsu": "kveld sju",
    "yuu_nanatsu_full": "kveld sju, apens time",
    "kure_mutsu": "skumring seks",
    "kure_mutsu_full": "skumring seks, hanens time",
    "yoru_itsutsu": "natt fem",
    "yoru_itsutsu_full": "natt fem, hundens time",
    "yoru_yotsu": "natt fire",
    "yoru_yotsu_full": "natt fire, grisens time",
    "yoru_kokonotsu": "midnatt ni",
    "yoru_kokonotsu_full": "midnatt ni, rottens time",
    "yoru_yatsu": "natt åtte",
    "yoru_yatsu_full": "natt åtte, oksens time",
    "akatsuki_nanatsu": "morgengry sju",
    "akatsuki_nanatsu_full": "morgengry sju, tigerens time",
}


MOON = {
    "illuminated": "{pct} % belyst",
    "age": "dag {age} av {total}",
    "lunar_age": "månens alder {age} d",
    "up_now": "Oppe nå",
    "above_horizon": "{alt}° over horisonten",
    "below_horizon": "Under horisonten",
    "moonrise": "Måneoppgang",
    "moonset": "Månenedgang",
    "in_days": "om {days} d",
    "begins_at_sunset": "begynner ved solnedgang",
    "in_time": "om {dur}",
    "year_day": "Dag {n} av {total}",
    "week_of_summer": "uke {n} av sommeren",
    "week_of_winter": "uke {n} av vinteren",
    "light_of_moon": "voksende måne",
    "dark_of_moon": "minkende måne",
    "good_for": "Godt for {things}",
    "hold_off": "Vent med {things}",
    "light_good": "såing av vekster over jorden, poding, omplanting",
    "light_hold": "rotvekster",
    "dark_good": "rotvekster, beskjæring, luking",
    "dark_hold": "såing av vekster over jorden",
    "solunar_major": "Solunar hovedperiode",
    "solunar_minor": "biperiode",
    "spring_equinox": "Vårjevndøgn",
    "summer_solstice": "Sommersolverv",
    "autumn_equinox": "Høstjevndøgn",
    "winter_solstice": "Vintersolverv",
    "lunar_date": "måned {month}, dag {day}",
    "lunar_date_leap": "skuddmåned {month}, dag {day}",
    "lunar_month_start": "m{month}",
    "thai_month": "måned {month}",
    "thai_waxing": "{month} · voksende {day}",
    "thai_waning": "{month} · avtagende {day}",
    # ZODIAC holds the genitive: "Hestens år", as no.wikipedia's
    # "hundens år", "grisens år"
    "animal_year": "{animal} år",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra i dag",
    "hijri_date": "{day}. {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nouruz {year}",
    "hebrew_date": "{day}. {month} {year}",
    "rosh_chodesh": "Rosh chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "Kinesisk",
    "japanese": "Japansk",
    "korean": "Koreansk",
    "vietnamese": "Vietnamesisk",
    "thai": "Thailandsk",
    "hawaiian": "Hawaiisk",
    "samoan": "Samoansk",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Islamsk",
    "hebrew": "Jødisk",
    "icelandic": "Islandsk",
    "almanac": "Old Farmer's Almanac",
    "none": "ingen",
}


# no.wikipedia, "Den kinesiske kalender", whose list is translated from
# de.wikipedia's; corrected where it misreads the German: Hvit dugg and
# Kald dugg (it has "tø", thaw, for Tau), Frosten faller (it has
# "Fallende moden frukt", for Reif), Korn i aks, our own gloss (it has
# "Grøde med korn", for Körner mit Grannen), Liten snø and Liten kulde
# (it has "Midlere", for mäßig).  Klar og lys as no.wikipedia's Qingming
# article and LC Chinese School (Oslo) write it.  The equinoxes and
# solstices as MOON names them.
SOLAR_TERMS = {
    "spring_equinox": "Vårjevndøgn",
    "clear_and_bright": "Klar og lys",
    "grain_rain": "Kornregn",
    "start_of_summer": "Sommerstart",
    "grain_buds": "Liten fylde",
    "grain_in_ear": "Korn i aks",
    "summer_solstice": "Sommersolverv",
    "minor_heat": "Liten hete",
    "major_heat": "Stor hete",
    "start_of_autumn": "Høststart",
    "end_of_heat": "Slutt på heten",
    "white_dew": "Hvit dugg",
    "autumn_equinox": "Høstjevndøgn",
    "cold_dew": "Kald dugg",
    "frosts_descent": "Frosten faller",
    "start_of_winter": "Vinterstart",
    "minor_snow": "Liten snø",
    "major_snow": "Stor snø",
    "winter_solstice": "Vintersolverv",
    "minor_cold": "Liten kulde",
    "major_cold": "Stor kulde",
    "start_of_spring": "Vårstart",
    "rain_water": "Regnvann",
    "awakening_of_insects": "Insektenes oppvåkning",
}


# no.wikipedia: Kinesisk nyttår, and Lanternefesten, Dragebåtfesten and
# Månefesten as "Den kinesiske kalender" lists the festivals.  The Korean, Japanese, and Vietnamese names
# stay as they are; the two Vietnamese days English glosses have no
# Norwegian name and read in Vietnamese, as the other Vietnamese days do.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Kinesisk nyttår",
    "lantern_festival": "Lanternefesten",
    "dragon_boat": "Dragebåtfesten",
    "qixi": "Qixi",
    "mid_autumn": "Månefesten",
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
    "tet_trung_thu": "Månefesten",
    "kitchen_gods": "Ông Táo về trời",
}


# The Thai names, as Norwegian writes them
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


# The genitive animal_year takes, with no.wikipedia's hare and sau
ZODIAC = {
    "rat": "Rottens",
    "ox": "Oksens",
    "tiger": "Tigerens",
    "rabbit": "Harens",
    "dragon": "Dragens",
    "snake": "Slangens",
    "horse": "Hestens",
    "goat": "Sauens",
    "monkey": "Apens",
    "rooster": "Hanens",
    "dog": "Hundens",
    "pig": "Grisens",
}


# snl.no, "den islamske kalenderen", in lower case as there
HIJRI_MONTHS = {
    "muharram": "muharram",
    "safar": "safar",
    "rabi_al_awwal": "rabiʻ al-awwal",
    "rabi_al_thani": "rabiʻ al-thani",
    "jumada_al_ula": "jumada al-ula",
    "jumada_al_thani": "jumada al-thania",
    "rajab": "rajab",
    "shaban": "shaʻban",
    "ramadan": "ramadan",
    "shawwal": "shawwal",
    "dhu_al_qadah": "dhu al-qaʻda",
    "dhu_al_hijjah": "dhu al-hijja",
}


# snl.no and no.wikipedia (Id al-fitr, Id al-adha, laylat al-qadr, Mawlid);
# Arafat-dagen on the place's name as no.wikipedia's Hajj writes it
# ("Arafat-sletten"; nn.wikipedia has "Arafa-dagen")
HIJRI_OBSERVANCES = {
    "new_year": "Islamsk nyttår",
    "ashura": "Ashura",
    "mawlid": "Mawlid",
    "ramadan": "Ramadan begynner",
    "qadr": "Laylat al-qadr",
    "eid_fitr": "Id al-fitr",
    "arafah": "Arafat-dagen",
    "eid_adha": "Id al-adha",
}


# no.wikipedia's Nouruz; the rest transliterated, Shab-e yalda as
# sv.wikipedia names the night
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
    "mercury": "Merkur", "venus": "Venus", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturn", "uranus": "Uranus",
    "neptune": "Neptun",
    "facing": "mot {dir}",
    "field_of_view": "{deg}° bredt",
    "overhead": "i senit",
    "planets_none": "ingen planeter oppe",
    "star": "stjerne",
    "magnitude": "mag {mag}",
    "search_prompt": "navn eller katalognummer",
    "search_none": "ingenting med det navnet",
    "rises_at": "{name} står opp {time} i {dir}",
    "never_rises": "{name} står aldri opp herfra",
    "search_jump": "enter igjen for å gå til det øyeblikket",
    "tradition": "tradisjon",
}


SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "Belarusisk",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Kinesisk",
    "chinese-modern": "Moderne kinesisk",
    "hawaiian": "Hawaiisk",
    "indian": "Indisk vedisk",
    "japanese": "Japanske månestasjoner",
    "mandar": "Mandar",
    "maori": "Maori",
    "mongolian": "Mongolsk",
    "norse": "Norrøn",
    "romanian": "Rumensk",
    "ruelle": "Ruelle",
    "sami": "Samisk",
    "siberian": "Sibirsk",
    "tongan": "Tongansk",
    "tukano": "Tukano",
    "snt": "Vestlig (Sky & Telescope)",
    "rey": "Vestlig (H.A.Rey)",
}


# snl.no, "den jødiske kalenderen", in lower case as there
HEBREW_MONTHS = {
    "nisan": "nisan",
    "iyar": "iyar",
    "sivan": "sivan",
    "tammuz": "tammuz",
    "av": "av",
    "elul": "elul",
    "tishrei": "tishrei",
    "cheshvan": "heshvan",
    "kislev": "kislev",
    "tevet": "tevet",
    "shevat": "shevat",
    "adar": "adar",
    "adar_2": "adar II",
    "adar_1": "adar I",
}


# snl.no: rosh hashana, jom kippur, sukkot, simhat Tora, hanukka,
# tu bi-shevat, pesach, shavuot, tisha be-av
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh hashana",
    "yom_kippur": "Jom kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shemini atzeret",
    "simchat_torah": "Simhat Tora",
    "shemini_atzeret_simchat_torah": "Shemini atzeret / simhat Tora",
    "hanukkah": "Hanukka",
    "tu_bishvat": "Tu bi-shevat",
    "purim": "Purim",
    "pesach": "Pesach",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha be-av",
}


CLI = {
    "or_two": "{first} eller {last}",
    "or_more": "{rest} eller {last}",

    "usage_description": ("linecast {version} — vær, sollys, månen, himmelen, tidevann, radar "
                          "og kart for terminalen"),
    "section_commands": "kommandoer",
    "section_settings": "innstillinger (kjør alene for å vise, oppgi en verdi for å lagre)",
    "section_housekeeping": "vedlikehold",
    "usage_epilog": ("For én kjøring kan et flagg erstatte en innstilling: --location "
                     "\"Tromsø\" eller 41.88,-87.63, --lang fr, --imperial, --24h. Kjør "
                     "hvilken som helst kommando med --help for å se valgene."),
    "moon_tonight": "{icon} {name}, {percent} belyst",
    "blurb_weather": "Været nå, dagens temperaturkurve, varsel og farevarsler",
    "blurb_sunshine": "Solens bue over himmelen fra daggry til skumring, eller hele året",
    "blurb_moon": "Månen slik den ser ut i kveld, opp- og nedgang og en månedskalender",
    "blurb_sky": "Stjernene, planetene og Melkeveien over deg, slik du ville sett dem",
    "blurb_tides": ("Tidevannsdiagram fra nærmeste stasjon, eller en global modell der det "
                    "ikke finnes noen"),
    "blurb_radar": "Værradar over et kart, den siste timen og den neste",
    "blurb_maps": "Gatekart, terreng med relieff og ruter",
    "blurb_link": "Lag weather, moon, … som lenker ved siden av linecast",
    "blurb_doctor": "Hvor filene ligger, hva terminalen støtter og hvilke leverandører som svarer",
    "blurb_completion": "Fullføringsskript for bash, zsh, fish eller nushell",
    "blurb_location": "Et fast sted i stedet for det IP-adressen din tyder på",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: enheten for vindhastighet, uavhengig av de andre enhetene",
    "blurb_clock": "12-timersklokke eller 24-timersklokke",
    "blurb_week": "{choices}: dagen uken starter på i månens månedsvisning",
    "blurb_dewpoint": "{choices}: duggpunktet som en svak linje bak timekurven for temperatur",
    "blurb_dates": "{choices}, for datoer (solar-hijri er standard på persisk)",
    "blurb_digits": ("latin (0-9) eller native, for tall (native, ۰-۹, er standard på "
                     "persisk)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: den tradisjonelle kalenderen månen følger",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong og sytten andre, eller none: "
                      "hvilken tradisjons stjernebilder himmelen viser"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili eller none: "
                    "timesystemet sunshine deler dagen inn etter"),

    "argparse_usage": "bruk: ",
    "argparse_options": "valg",
    "argparse_positionals": "posisjonsargumenter",
    "argparse_error": "{prog}: feil: {message}",

    "help_flag": "vis denne hjelpeteksten og avslutt",
    "version_flag": "vis programmets versjonsnummer og avslutt",
    "debug_flag": "vis diagnostikk på stderr",

    "view_epilog": "I den interaktive visningen viser ? tastene; Esc lukker hjelpen.",
    "group_units_clock_language": "enheter, klokke og språk",
    "group_units_language": "enheter og språk",
    "group_clock_language": "klokke og språk",
    "group_language": "språk",
    "group_icons_colors": "ikoner og farger",
    "group_output": "utdata",
    "group_other": "annet",

    "location_help": "sted som 'lat,lng' eller stedsnavn",
    "celsius_help": "temperaturer i celsius, uavhengig av de andre enhetene",
    "fahrenheit_help": "temperaturer i fahrenheit, uavhengig av de andre enhetene",
    "kn_knots": "kn (knop)",
    "wind_units_help": ("{choices}\nVindhastighet i denne enheten, uavhengig av de andre "
                        "enhetene. Standard: mph med imperiske enheter; med metriske m/s på "
                        "språkene der værvarslene bruker det, ellers km/h; 'linecast wind' "
                        "lagrer et valg"),
    "clock_24_help": "24-timersklokke",
    "clock_12_help": "12-timersklokke",
    "lang_help": ("{codes}; eller en regional variant: {variants}\nSpråket linecast snakker. "
                  "Standard: terminalens; 'linecast language' lagrer et valg"),
    "icons_help": ("Nerd Font-glyfer, standard-emoji eller ren Unicode. Standard: det "
                   "terminalen kan vise; 'linecast icons' lagrer et valg"),
    "classic_colors_help": "en fast palett i stedet for en som er tilpasset terminalens farger",
    "print_help": "skriv ut én gang i stedet for den interaktive visningen",
    "width_help": ("bredde i tegnceller eller prosent av terminalen, f.eks. 80 eller 50% "
                   "(innebærer --print)"),
    "height_help": ("høyde i tegnceller eller prosent av terminalen, f.eks. 24 eller 50% "
                    "(innebærer --print)"),
    "oneline_help": "én enkelt linje, for en statuslinje eller ledetekst",
    "prose_help": "skriv ut varselet som tekst; kommer etter --oneline når de kombineres",
    "json_help": "maskinlesbare JSON-data (innebærer --print)",
    "search_help": "søk etter et sted og avslutt",

    "zoom_invalid": "forventet grader over 0, fikk {value}",
    "dimension_invalid": "forventet et positivt antall celler eller en prosentandel (0 < % <= 100)",
    "wind_units_invalid": "forventet {choices}, fikk {value}",
    "flags_together": "{first} kan ikke kombineres med {second}",
    "size_flags_together": ("--width og --height bestemmer størrelsen på en visning; kan ikke "
                            "brukes med {flags}"),
    "view_flag_refused_today": ("{flag} gir ingen utdata med {mode} ({flag} er en visning; "
                                "{mode} beskriver i dag)"),
    "view_flag_refused_now": ("{flag} gir ingen utdata med {mode} ({flag} er en visning; "
                              "{mode} beskriver øyeblikket)"),

    "weather_metric_help": "metriske enheter: celsius, km/t (m/s på språkene som bruker det), mm",
    "weather_imperial_help": "imperiske enheter: fahrenheit, mph, tommer",
    "weather_temp_range_help": ("skalaen på temperaturgrafen: et typisk år her (climate), bare "
                                "dette varselet (forecast) eller -40 til 50 °C (world). "
                                "Standard: auto, som er climate når vinduet er høyt nok"),
    "weather_no_shading_help": "ingen skyggelegging av dag og natt bak timegrafen",
    "weather_dewpoint_help": "duggpunktet som en svak linje bak timekurven for temperatur",
    "weather_year_help": ("åpne årsvisningen: høyeste og laveste temperaturer og nedbør "
                          "sammenlignet med de siste ti årene (v bytter mellom varsel / måned "
                          "/ år)"),
    "weather_month_help": ("åpne med månedens timetemperaturer (piltastene blar mellom "
                           "månedene; m bytter mellom temperatur / avvik)"),
    "weather_month_departure_help": ("åpne med månedens avvik fra timegjennomsnittet over ti "
                                     "år"),

    "tides_metric_help": "høyder i meter",
    "tides_imperial_help": "høyder i fot",
    "tides_location_help": ("finn nærmeste stasjon til 'lat,lng' eller et stedsnavn i stedet "
                            "for din posisjon"),
    "tides_station_help": "stasjons-ID eller -navn (alle leverandører)",
    "tides_search_help": "søk etter en stasjon og avslutt; uten søkeord det samme som --nearby",
    "tides_nearby_help": "vis de nærmeste tidevannsstasjonene og avslutt",
    "tides_month_help": ("åpne månedsvisningen: én rad for hver dags tidevann (v bytter "
                         "mellom visningene)"),
    "tides_year_help": ("åpne årsvisningen: forutsagte daglige tidevannsforskjeller og målte "
                        "ytterpunkter der de finnes; krever en kilde med forutsigelser for "
                        "hele året"),
    "tides_makeup_help": ("åpne med hva som beveger tidevannet: årsakene gjennom måneden, året "
                          "og Månens lange syklus; krever en kilde med forutsigelser for hele "
                          "året"),

    "sunshine_no_text_help": "skjul tilleggsteksten, men behold sted og klokke (t slår av/på)",
    "sunshine_year_help": ("åpne årsvisningen: hver av årets dager som en søyle av dag- og "
                           "nattehimmel (v bytter mellom visningene)"),
    "sunshine_dst_help": ("vis i årsvisningen overgangene mellom sommertid og normaltid som "
                          "trinn, hver dag med sin egen UTC-forskyvning (standard: dagens "
                          "forskyvning hele året)"),
    "sunshine_hours_help": ("{choices}\nDeler dagen inn etter en tradisjons timer. Bønnetidene "
                            "etter en navngitt konvensjon eller rettsskole, som islamic-mwl, "
                            "står i 'linecast hours --help'. Standard: språkets egne, om det "
                            "har noen; 'linecast hours' lagrer et valg"),

    "moon_no_text_help": "skjul teksten i skivevisningen (t slår av/på; kalenderen uendret)",
    "moon_month_help": ("åpne månedsvisningen: en kalender over månedens faser (v bytter "
                        "mellom visningene)"),
    "moon_calendar_help": ("{choices}\nLegger til en tradisjonell kalender med høytidene sine, "
                           "eller Old Farmer's Almanac. Standard: språkets egen kalender, om "
                           "det har en; 'linecast calendar' lagrer et valg"),
    "moon_week_start_help": ("dagen uken starter på i månedsvisningen. Standard: den "
                             "kalenderne i landet ditt bruker; 'linecast week' lagrer et valg"),

    "sky_facing_help": ("hvilken vei du ser: et kompasspunkt (N, NE, E, …) eller en retning i "
                        "grader (standard: Månen hvis den er oppe, ellers en klar planet, "
                        "ellers sør)"),
    "sky_at_help": ("åpne ved et himmelobjekt etter navn eller katalognummer (Vega, Jupiter, "
                    "Orion, M31), zoomet slik at det fyller bildet"),
    "sky_fov_help": ("hvor mange grader av himmelen skjermen spenner over, 6 til 236 (standard "
                     "110; zoom direkte med + og -)"),
    "sky_culture_help": ("{choices}\nTegner en annen tradisjons stjernebilder og stjernenavn i "
                         "stedet for IAUs; c blar gjennom dem direkte. Standard: språkets egen "
                         "himmel, om det har en; 'linecast culture' lagrer et valg"),

    "radar_metric_help": ("metriske enheter: celsius, km/t (m/s på språkene som bruker det), "
                          "kilometer"),
    "radar_imperial_help": "imperiske enheter: fahrenheit, mph, miles",
    "radar_zoom_help": "breddegrader vist fra topp til bunn (standard 6)",
    "radar_theme_help": ("{choices}\nFargeskalaen regn og snø tegnes i; t velger en direkte. "
                         "Standard: terminal, en skala laget av terminalens egen palett"),
    "radar_layer_help": ("{choices}\nHva kartet viser: regn og snø fra radar, eller den "
                         "timevise satellittmosaikken av skyer; S bytter mellom dem direkte. "
                         "Standard: radar"),
    "radar_layers_help": ("{choices}\nLagt oppå: temperaturen som fargetone og vinden som "
                          "piler; 1 og 2 slår dem av og på direkte. Standard: ingen av dem"),
    "radar_source_help": ("librewxr, rainviewer eller iem (NEXRAD, bare USA): én kilde for "
                          "bildene i stedet for den som er valgt for stedet, for å sammenligne "
                          "hva hver av dem viser"),

    "maps_metric_help": "metriske enheter: kilometer og meter",
    "maps_imperial_help": "imperiske enheter: miles og fot",
    "maps_no_text_help": "skjul topp- og bunnlinjen (t slår av/på; f styrer etiketter)",
    "maps_zoom_help": ("breddegrader vist fra topp til bunn (standard 0.05 i gatevisning, 4 i "
                       "terreng)"),
    "maps_view_help": ("et gatekart, terrengrelieff eller now: terrengglobusen med dagslys og "
                       "skyer, som roterer langsomt med tekst og etiketter skjult (t, f, mellomrom "
                       "slår av/på). Standard: street"),
    "maps_to_help": "rute til et sted eller 'lat,lng' fra startpunktet",
    "maps_from_help": "rute fra et sted eller 'lat,lng' (standard: din posisjon)",
    "maps_profile_help": "{choices}: reisemåte for ruten (standard car)",

    "completion_description": ("Skriv ut et fullføringsskript for skallet som dekker alle "
                               "kommandoer, flagg og de korte navnene"),
    "completion_epilog": ("Bash og zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: lagre skriptet under "
                          "~/.config/nushell/completions og `use` det fra config.nu; det "
                          "dekker de korte navnene `linecast link` har laget til da."),
    "completion_shell_help": "bash, zsh, fish eller nu (nushell)",
    "completion_unknown_shell": "linecast completion: ukjent skall '{shell}'",
    "completion_shells": "Forventet ett av: {shells}",

    "link_description": "Lag (eller fjern) de korte kommandoene som lenker til linecast",
    "link_dir_help": "hvor lenkene skal ligge (standard: ved siden av linecast)",
    "link_remove_help": "fjern lenkene denne kommandoen har laget",
    "link_in": "i {directory}:",
    "link_linked": "{name}: lenket til linecast",
    "link_copied": "{name}: kopi av linecast",
    "link_kept": "allerede lenket: {names}",
    "link_refused": ("{name}: noe annet er installert her og blir latt være (bruk heller "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} er ikke i PATH.",
    "link_removed": "fjernet: {names}",
    "link_none_removed": "ingenting å fjerne",
    "link_not_ours": "{name}: ikke en lenke til linecast, blir latt være",
    "link_no_binary": ("linecast link trenger det installerte linecast-programmet; kjør det "
                       "som `linecast link`, ikke via python -m."),
    "link_not_a_directory": "{directory} er ikke en mappe.",
    "link_cannot_write": ("Kan ikke skrive i {directory}: {reason}. --dir legger lenkene i en "
                          "egen mappe i PATH, for eksempel ~/.local/bin."),

    "unknown_command": "linecast: ukjent kommando '{command}'",
    "did_you_mean": "Mente du '{command}'?",
    "run_help": "Kjør 'linecast --help' for hjelp.",
    "place_not_found": "Fant ingen steder som passer til \"{query}\".",
    "place_off_planet": ("\"{query}\" er ikke på planeten: breddegrad går fra -90 til 90, og "
                         "lengdegrad fra -180 til 180."),
    "search_failed": "Søket mislyktes: {error}",
    "location_unknown": "Kunne ikke fastslå stedet.",
    "weather_unavailable": "Kunne ikke hente værdata.",
    # "eller:" is a letter wider than "Bruk:", so "Bruk:" takes the pad
    "search_usage_flag": "Bruk:  {prog} --location LAT,LNG",
    "search_usage_or": "eller: linecast location set LAT,LNG",
    "search_usage": "Bruk: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: ugyldig profil '{profile}' — velg {choices}",
    "maps_geocoder_unreachable": "maps: fikk ikke kontakt med en geokoder for {flag}",
    "radar_unknown_theme": "Ukjent radartema \"{theme}\". Temaer: {themes}.",
    "radar_unknown_layers": "Ukjent radarlag i \"{layers}\". Lag: temp, wind.",
    "radar_unknown_layer": "Ukjent radarlag. Lag: radar, satellite.",
    "radar_unknown_source": "Ukjent radarkilde. Kilder: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "ikke en retning: {text}",
    "sky_not_found": "ingenting på himmelen heter {name}",
    "sky_not_found_near": "ingenting på himmelen heter {name}; mente du {near}?",
    "tides_no_station_matching": ("Fant ingen stasjoner som passer til \"{query}\". Prøv "
                                  "`linecast tides --nearby` for å se de nærmeste stasjonene."),
    "tides_location_unknown": "Kunne ikke fastslå stedet for å finne en tidevannsstasjon.",
    "tides_no_station": ("Ingen tidevannsstasjon innenfor 100 nautiske mil, og den globale "
                         "tidevannsmodellen dekker ikke dette stedet (inne i landet?)."),
    "tides_no_station_try": ("Prøv `linecast tides --nearby` for å se de nærmeste stasjonene, "
                             "eller `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Sett LINECAST_TIDECHECK_KEY (gratis på tidecheck.com) for å "
                             "dekke flere stasjoner."),
    "tides_view_unavailable": ("{flag} er ikke tilgjengelig for {station}: denne kilden har "
                               "ingen forutsigelser for hele året; prøv --month"),
    "tides_nearest": "Nærmeste tidevannsstasjoner:",
    "tides_more_stations": "... og {n} til",
    "tides_station_hint": "Bruk `linecast tides --station <id or name>` for å vise én.",
    "tidecheck_used": "TideCheck: {used} av {limit} gratis forespørsler brukt i dag (UTC)",
    "tidecheck_spent": ("TideCheck: alle {limit} gratis forespørsler er brukt i dag (UTC); bare "
                        "bufrede resultater til kvoten nullstilles"),
    "tidecheck_sent": "TideCheck: {used} forespørsler sendt i dag (UTC)",
    "tidecheck_sent_one": "TideCheck: {used} forespørsel sendt i dag (UTC)",

    "doctor_description": ("Vis hvor linecast lagrer filene sine, hva den ser av terminalen og "
                           "hvilke leverandører som svarer"),
    "doctor_offline_help": "hopp over sjekken av leverandørene",
    "doctor_json_help": "den samme rapporten som ett JSON-objekt, for feilrapporter",

    "setting_fixed": "fast",
    "setting_overridden": "Den lagrede innstillingen ({saved}) overstyres av {source}.",
    "setting_run_to_fix": "Kjør {commands} for å låse den.",
    "setting_run_to_fix_one": "Kjør {commands} for å låse én.",
    "setting_run_auto_default": "Kjør '{command}' for å gå tilbake til standard.",
    "setting_run_auto_again": "Kjør '{command}' for å følge språket igjen.",
    "setting_run_auto_instead": "Kjør '{command}' for å følge språket i stedet.",
    "setting_help_show": "vis gjeldende innstilling for {name} (standard)",
    "setting_help_auto_language": "fjern den lagrede innstillingen og følg språket",
    "config_unsaved": "Kunne ikke lagre innstillingene i {path}: {reason}",
    "config_unreadable": "den kunne ikke leses ({error}); rett eller fjern den, og prøv igjen",
    "config_not_object": ("den inneholder ikke et JSON-objekt; rett eller fjern den, og prøv "
                          "igjen"),

    "location_description": "Vis eller angi et fast sted som overstyrer IP-geolokalisering",
    "location_help_set": "lagre et fast sted",
    "location_help_place": "stedsnavn eller 'lat,lng'",
    "location_help_auto": "fjern det faste stedet og bruk IP-geolokalisering",
    "location_help_search": "vis steder som passer til et søk",
    "location_help_query": "en del av et stedsnavn",
    "location_auto_tag": "auto (IP-geolokalisering)",
    "location_run_auto": "Kjør 'linecast location auto' for å gå tilbake til IP-geolokalisering.",
    "location_set": "Sted satt til {label} ({latlng})",
    "location_auto": "Sted satt til auto (IP-geolokalisering)",

    "language_description": "Vis eller angi språket linecast snakker",
    "language_help_action": ("vis gjeldende språk (standard), lagre en språkkode, eller auto "
                             "for å følge terminalens språk"),
    "language_epilog": ("Språk: {codes}; de regionale variantene {variants}. Navnet på en "
                        "locale virker også (zh-TW er zh-Hant, pt_BR er pt), og en annen kode "
                        "på to bokstaver beholdes for leverandørene som publiserer på det "
                        "språket (for eksempel Indias farevarsler), mens resten forblir på "
                        "engelsk."),
    "language_invalid": "'{value}' er ikke en språkkode; velg blant {codes}",
    "language_unspoken": "ikke et språk linecast snakker, så engelsk unntatt der en leverandør har det",
    "language_default": "standard",
    "language_pick": "Kjør 'linecast language <code>' for å velge ett av:",
    "language_variants": "eller en regional variant:",
    "language_run_auto": "Kjør 'linecast language auto' for å følge terminalens språk.",
    "language_set": "Språk satt til {code} ({name})",
    "language_auto_locale": "Språk satt til auto ({code} {name}, fra {source})",
    "language_auto_english": "Språk satt til auto (engelsk)",

    "units_description": "Vis eller angi foretrukne måleenheter",
    "units_help_metric": "celsius, km/t (m/s på noen språk), mm og meter overalt",
    "units_help_imperial": "fahrenheit, mph, tommer og fot overalt",
    "units_help_auto": "fjern de lagrede enhetene og bruk landets",
    "units_auto_unknown": "auto: ukjent land, derfor metric",
    "units_set_metric": "Enheter satt til metric (celsius, km/t eller m/s, mm, meter)",
    "units_set_imperial": "Enheter satt til imperial (fahrenheit, mph, tommer, fot)",
    "units_auto": "Enheter satt til auto (metric; imperial i USA)",

    "wind_description": "Vis eller angi enheten for vindhastighet i weather og radar",
    "wind_help_kmh": "kilometer i timen, uavhengig av de andre enhetene",
    "wind_help_ms": "meter per sekund, uavhengig av de andre enhetene",
    "wind_help_mph": "miles i timen, uavhengig av de andre enhetene",
    "wind_help_kn": "knop, uavhengig av de andre enhetene",
    "wind_help_auto": "fjern den lagrede vindenheten og følg enhetene og språket",
    "wind_auto_tag": "auto: enheter {units}, {code}",
    "wind_set": "Vindhastighet satt til {unit}",
    "wind_auto": "Vindhastighet satt til auto (følger enhetene og språket)",

    "clock_description": "Vis eller angi foretrukket klokkeformat (12 eller 24 timer)",
    "clock_help_12": "12-timersklokke overalt",
    "clock_help_24": "24-timersklokke overalt",
    "clock_help_auto": "fjern den lagrede klokka og bruk landets",
    "clock_value": "{n}-timers",
    "clock_auto_unknown": "auto: ukjent land, derfor 24-timers",
    "clock_set": "Klokke satt til {n}-timersformat",
    "clock_auto": "Klokke satt til auto (følger landet)",

    "week_description": "Vis eller angi dagen uken starter på i månens månedsvisning",
    "week_help_monday": "start uken på mandag overalt",
    "week_help_sunday": "start uken på søndag overalt",
    "week_help_saturday": "start uken på lørdag overalt",
    "week_help_auto": "fjern den lagrede ukestarten og bruk landets",
    "week_auto_unknown": "auto: ukjent land, derfor monday",
    "week_set": "Ukestart satt til {week}",
    "week_auto": "Ukestart satt til auto (følger landet)",

    "dewpoint_description": "Vis eller angi om timegrafen har en duggpunktlinje",
    "dewpoint_help_off": "ingen duggpunktlinje på timegrafen",
    "dewpoint_help_on": "duggpunktet som en svak linje bak timekurven for temperatur",
    "dewpoint_help_auto": "fjern den lagrede innstillingen (off som standard)",
    "dewpoint_set": "Duggpunktlinje satt til {value}",
    "dewpoint_auto": "Duggpunktlinje satt til auto (off som standard)",

    "dates_description": "Vis eller angi kalenderen datoer skrives i",
    "dates_help_gregorian": "gregorianske datoer på alle språk",
    "dates_help_solar_hijri": "datoer i solar hijri, Irans sivile kalender, på alle språk",
    "dates_auto_tag": "auto: solar-hijri med --lang fa, ellers gregorian",
    "dates_set": "Kalender for datoer satt til {choice} på alle språk",
    "dates_auto": "Datoer satt til auto (solar-hijri med --lang fa, ellers gregorian)",

    "digits_description": "Vis eller angi sifrene tall skrives med",
    "digits_help_latin": "0-9 på alle språk",
    "digits_help_native": ("språkets egne sifre (persisk ۰-۹ på persisk); språk uten egne "
                           "sifre påvirkes ikke"),
    "digits_auto_tag": "auto: språkets egne sifre der det har dem, ellers 0-9",
    "digits_set_latin": "Sifre satt til 0-9 på alle språk",
    "digits_set_native": "Sifre satt til hvert språks egne der det har dem",
    "digits_auto": "Sifre satt til auto (språkets egne sifre der det har dem, ellers 0-9)",

    "icons_description": "Vis eller angi foretrukket ikonsett",
    "icons_help_nerd": "Nerd Font-glyfer overalt (skriften din må være en Nerd Font)",
    "icons_help_emoji": "standard-emoji overalt",
    "icons_help_plain": "ren Unicode overalt",
    "icons_help_auto": "fjern det lagrede ikonsettet og velg ut fra terminalen",
    "icons_detected": "Valgt ut fra terminalen; utdata til en pipe er alltid plain.",
    "icons_set_nerd": "Ikoner satt til nerd (Nerd Font-glyfer)",
    "icons_set_emoji": "Ikoner satt til emoji (standard-emoji)",
    "icons_set_plain": "Ikoner satt til plain (ren Unicode)",
    "icons_auto": "Ikoner satt til auto (valgt ut fra terminalen)",

    "calendar_description": "Vis eller angi den tradisjonelle kalenderen månen følger",
    "calendar_help_chinese": "农历 — måneder fra nymåner ved UTC+8",
    "calendar_help_japanese": "旧暦 — de samme reglene ved UTC+9",
    "calendar_help_korean": "음력 — de samme reglene ved UTC+9",
    "calendar_help_vietnamese": "âm lịch — de samme reglene ved UTC+7",
    "calendar_help_thai": "จันทรคติไทย — Suriyayart-beregningen med วันพระ og høytider",
    "calendar_help_hawaiian": ("Kaulana Mahina — netter talt fra den første synlige "
                               "månesigden over Hawaiʻi"),
    "calendar_help_samoan": ("Amerikansk Samoa — netter talt fra den første synlige "
                             "månesigden over Pago Pago"),
    "calendar_help_chamorro": ("Guam — netter talt fra den første synlige månesigden over "
                               "Hagåtña"),
    "calendar_help_refaluwasch": ("CNMI — de samme nettene, med CHamoru- og Refaluwasch-navnene "
                                  "sammen"),
    "calendar_help_islamic": ("Umm al-Qura — hijri-datoen etter Saudi-Arabias sivile regel, "
                              "med ramadan, de to id-festene og de andre høytidene"),
    "calendar_help_hebrew": ("Jødisk kalender — datoen etter den faste kalenderen, med rosh "
                             "hashana, pesach og de andre høytidene"),
    "calendar_help_icelandic": ("Misseristal — den gamle islandske kalenderens sommer- og "
                                "vinteruker, månedene fra Harpa til Einmánuður og de navngitte "
                                "dagene og månene"),
    "calendar_help_almanac": "Old Farmer's Almanac — hagearbeid etter månen og solunarperioder",
    "calendar_help_none": "ingen kalenderlinjer, uansett språk",
    "calendar_help_auto": "fjern den lagrede kalenderen og følg språket",
    "calendar_natural": ("chinese med --lang zh, japanese med ja, korean med ko, vietnamese "
                         "med vi, thai med th, islamic med fa, ar eller ur, hebrew med he, "
                         "icelandic med is; ellers none"),
    "calendar_set_none": "Kalender slått av; månepanelet viser bare fasen",
    "calendar_set_lunisolar": ("Kalender satt til {choice}: månen viser månekalenderens dato, "
                               "solperioden og neste høytid på alle språk"),
    "calendar_set_hawaiian": ("Kalender satt til {choice}: månen navngir hver natt — pō "
                              "mahina, dens anahulu og dens råd — på alle språk"),
    "calendar_set_samoan": ("Kalender satt til {choice}: månen navngir hver natt etter "
                            "månekalenderen på Amerikansk Samoa — Masina Fou til Masina Maunā "
                            "— på alle språk"),
    "calendar_set_chamorro": ("Kalender satt til {choice}: månen navngir hver natt etter "
                              "månekalenderen på Guam — Sinahen Håcha til Sinahi — på alle "
                              "språk"),
    "calendar_set_refaluwasch": ("Kalender satt til {choice}: månen navngir hver natt etter "
                                 "CNMIs månekalender, med CHamoru-navnet og Refaluwasch-navnet "
                                 "ved siden av, på alle språk"),
    "calendar_set_islamic": ("Kalender satt til {choice}: månen viser hijri-datoen etter Umm "
                             "al-Qura-kalenderen, den kommende måneden og neste høytid på alle "
                             "språk"),
    "calendar_set_hebrew": ("Kalender satt til {choice}: månen viser den jødiske datoen, den "
                            "kommende måneden og neste høytid på alle språk"),
    "calendar_set_icelandic": ("Kalender satt til {choice}: månen viser sommer- eller "
                               "vinteruken, måneden og den gamle islandske kalenderens "
                               "navngitte dager og måner på alle språk"),
    "calendar_set_thai": ("Kalender satt til {choice}: månen viser månekalenderens dato, neste "
                          "วันพระ og neste høytid på alle språk"),
    "calendar_set_almanac": ("Kalender satt til {choice}: månen viser Old Farmer's regel for "
                             "hagearbeid og dagens solunarperioder på alle språk"),
    "calendar_auto": ("Kalender satt til auto (chinese med --lang zh, japanese med ja, korean "
                      "med ko, vietnamese med vi, thai med th, islamic med fa, ar eller ur, hebrew "
                      "med he, icelandic med is; ellers none)"),

    "hours_description": "Vis eller angi timesystemet sunshine deler dagen inn etter",
    "hours_help_halachic": ("zmanim etter Gr\"a: fra soloppgang til solnedgang delt i tolv, "
                            "med dagens tidspunkter"),
    "hours_help_halachic_mga": ("zmanim etter Magen Avraham: alot til tzeit, syttito minutter "
                                "på hver side"),
    "hours_help_roman": "tolv horae om dagen, fire vigiliae om natten",
    "hours_help_japanese": "不定時法 — seks koku om dagen og seks om natten, etter Edo-klokkene",
    "hours_help_islamic": ("bønnetidene fra Fajr til Isha etter landets konvensjon, og fasten "
                           "i ramadan"),
    "hours_help_islamic_hanafi": "det samme, med Asr etter hanafi-skolen",
    "hours_help_islamic_shafii": "det samme, med Asr etter shafi'i-skolen",
    "hours_help_method": "konvensjonen fra {name}",
    "hours_help_swahili": ("swahilitid: saa 1 asubuhi klokka sju, saa 1 usiku klokka sju om "
                           "kvelden"),
    "hours_help_none": "ingen timer, uansett språk",
    "hours_help_auto": "fjern de lagrede timene og følg språket",
    "hours_natural": "swahili med --lang sw, ellers none",
    "hours_run_to_choose": "Kjør {commands} for å dele dagen inn etter ett av dem.",
    "hours_run_auto": "Kjør '{command}' for å fjerne innstillingen.",
    "hours_set_none": "Timer slått av; sunshine beholder vanlig klokketid",
    "hours_set_halachic": ("Timer satt til {choice}: sunshine deler dagen inn i zmanim etter "
                           "Gr\"a: tolv timer fra soloppgang til solnedgang, og dagens "
                           "tidspunkter fra alot til tzeit"),
    "hours_set_halachic_mga": ("Timer satt til {choice}: sunshine deler dagen inn i zmanim "
                               "etter Magen Avraham: tolv timer fra alot til tzeit, syttito "
                               "minutter før soloppgang og etter solnedgang"),
    "hours_set_roman": ("Timer satt til {choice}: sunshine deler dagen inn i dagens tolv horae "
                        "og nattens fire vigiliae"),
    "hours_set_japanese": ("Timer satt til {choice}: sunshine deler dagen inn i dagens og "
                           "nattens seks koku, 明六つ til 暮六つ, slik Edo-klokkene slo dem"),
    "hours_set_islamic": ("Timer satt til {choice}: sunshine deler dagen inn etter bønnetidene "
                          "fra Fajr til Isha etter landets konvensjon, og fasten i ramadan"),
    "hours_set_swahili": ("Timer satt til {choice}: sunshine deler dagen inn i swahilitid: tolv "
                          "timer fra klokka seks om morgenen og tolv fra klokka seks om "
                          "kvelden, saa 1 asubuhi klokka sju"),
    "hours_set_islamic_hanafi": ("Timer satt til {choice}: sunshine deler dagen inn etter "
                                 "bønnetidene med hanafi-skolens senere Asr"),
    "hours_set_islamic_shafii": ("Timer satt til {choice}: sunshine deler dagen inn etter "
                                 "bønnetidene med shafi'i-skolens Asr, uansett land"),
    "hours_set_method": ("Timer satt til {choice}: sunshine deler dagen inn etter bønnetidene "
                         "ifølge konvensjonen fra {name}, uansett land"),
    "hours_auto": "Timer satt til auto (swahili med --lang sw, ellers none)",

    "culture_description": ("Vis eller angi himmeltradisjonen sky tegner: hvilke stjernebilder "
                            "og stjernenavn den bruker"),
    "culture_help_none": "IAUs himmel, uansett språk",
    "culture_help_auto": "fjern den lagrede himmeltradisjonen og følg språket",
    "culture_natural": "chinese med --lang zh; ellers IAUs himmel",
    "culture_run_to_fix": ("Kjør 'linecast culture NAME' for å låse én; 'linecast culture "
                           "--help' viser dem."),
    "culture_set_none": "Himmeltradisjon slått av; himmelen beholder IAUs stjernebilder og navn",
    "culture_set": ("Himmeltradisjon satt til {choice} ({title}): himmelen tegner dens "
                    "stjernebilder og stjernenavn på alle språk"),
    "culture_auto": "Himmeltradisjon satt til auto (chinese med --lang zh; ellers IAUs himmel)",
}


DOCTOR = {
    "paths": "stier",
    "terminal": "terminal",
    "preferences": "preferanser",
    "environment": "miljø",
    "providers": "leverandører",
    "version": "versjon",
    "platform": "plattform",
    "install": "installasjon",
    "settings": "innstillinger",
    "cache": "hurtigbuffer",
    "map_tiles": "kartfliser",
    "color": "farger",
    "size": "størrelse",
    "icons": "ikoner",
    "glyph_check": "glyftest",
    "glyph_width": "glyfbredde",
    "theme": "tema",
    "right_to_left": "høyre mot venstre",
    "script_check": "skrifttest",
    "units": "enheter",
    "wind": "vind",
    "clock": "klokke",
    "dewpoint": "duggpunkt",
    "week": "uke",
    "dates": "datoer",
    "digits": "sifre",
    "location": "sted",
    "language": "språk",
    "calendar": "kalender",
    "culture": "himmeltradisjon",
    "hours": "timer",
    "install_temporary": "midlertidig (get.sh); `pip install linecast` for å beholde den",
    "settings_exists": "finnes; {keys}",
    "settings_ignored": "{name} (ignorert)",
    "settings_no_keys": "ingen nøkler",
    "not_created": "ikke opprettet ennå",
    "cache_exists": "finnes; {count} filer, {size}",
    "cache_exists_one": "finnes; {count} fil, {size}",
    "more_than": "mer enn {count}",
    "cache_writable": "skrivbar",
    "cache_not_writable": "IKKE skrivbar ({reason})",
    "map_tiles_size": "{size} av dette (tak {cap}, ryddes når maps starter)",
    "cache_legacy": ("den gamle plasseringen; ~/Library/Caches/linecast tar over når denne er "
                     "fjernet"),
    "size_unknown": "ukjent (ikke en terminal)",
    "unset": "ikke satt",
    "set": "satt",
    "not_tty": "stdout er ikke en tty",
    "theme_classic": "fast palett (--classic-colors)",
    "theme_probed": "terminalens palett (avlest)",
    "theme_not_tty": "fast palett (ikke avlest: stdout er ikke en tty)",
    "theme_no_answer": "fast palett (terminalen svarte ikke på forespørselen)",
    "theme_tmux": "inne i {name}; videresending av terminalens palett krever tmux 3.6 eller nyere",
    "icons_nerd": "nerd font (denne terminalen har glyfene innebygd)",
    "icons_emoji": ("emoji (interaktiv terminal; kjør 'linecast icons nerd' hvis skriften din "
                    "er en Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout er ikke en tty)",
    "icons_plain_console": ("plain (denne konsollen er ikke kjent for å tegne emoji; 'linecast "
                            "icons' velger et sett)"),
    "glyphs_measured": "terminalens egne svar",
    "glyphs_assumed": "antatt; terminalen svarte ikke på forespørselen",
    "bidi_off": "ikke ordnet (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminalen (LINECAST_BIDI=terminal) ordner hver bit og binder "
                          "sammen bokstavene der linecast plasserer teksten"),
    "bidi_terminal_known": ("{terminal} ordner hver bit og binder sammen bokstavene der "
                            "linecast plasserer teksten"),
    "bidi_misplaces": ("{terminal} tegner det som følger etter høyre-mot-venstre-tekst for "
                       "langt til høyre, noe linecast ikke kan rette opp: bruk en annen "
                       "terminal for persisk, arabisk eller hebraisk"),
    "bidi_reads_backwards": ("hvis persisk, arabisk eller hebraisk leses baklengs, er "
                             "terminalens egen bidi-gjengivelse slått av: sett "
                             "LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast ordner og binder sammen bokstavene, og ber terminalen tegne "
                      "dem slik de sendes"),
    "bidi_tmux": ("inne i tmux når forespørselen bare den ytre terminalen med 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "tidevann {units} ({source})",
    "location_auto": "auto (IP-geolokalisering)",
    "nothing_set": "ingenting satt",
    "providers_skipped": "hoppet over (--offline)",
}
