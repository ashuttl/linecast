"""Irish.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.

Standard written Irish, An Caighdeán Oifigiúil. An Irish word changes
its first letter after many of the words before it: "báisteach", but
"an bháisteach"; "Luan", but "ó Mháirt"; "Aoine", but "go hAoine";
"Gaillimh", but "i nGaillimh". The strings are written so that a slot
stands where its word keeps its own form, or takes one form the tables
carry: what falls stands as the subject of "beidh … ann" or after a
verb, where nothing mutates it, with its article in PRECIP_DEFINITES;
the days have their "Dé" in ON_DAY, and the forms "ó" and "go" ask for
in DAY_SPANS; a place name follows a colon or a verb, never "i", "ó",
"go", "ar" or "de". A number is written in figures, which do not
mutate, and the noun after a count takes the form the number gives it
by the plural rule ("3 chomhad", "7 gcomhad", "20 comhad").

The weather's words are Met Éireann's and téarma.ie's (ceobhrán,
ceathanna, modartha, ceo seaca, séideán, drúchtphointe, bogthaise);
the command line's are those of the Irish GNU and GNOME catalogues
(taispeáin … agus scoir, réamhshocrú, rogha, comhadlann, taisce).
"""


LANGUAGE_NAME = "Gaeilge"


SETTINGS = {
    # CLDR's Irish rule: a form each for 1 and 2, one for 3 to 6, one for
    # 7 to 10, and one for the rest.  The noun after a number stays
    # singular and takes the number's mutation: lenition to 6, eclipsis
    # from 7 to 10, neither from 11.
    "plural": "irish",
}


# CLDR's abbreviations
DAY_NAMES = ["Luan", "Máirt", "Céad", "Déar", "Aoine", "Sath", "Domh"]


FULL_DAY_NAMES = ["Dé Luain", "Dé Máirt", "Dé Céadaoin", "Déardaoin", "Dé hAoine",
                  "Dé Sathairn", "Dé Domhnaigh"]


MONTHS = ["Ean", "Feabh", "Márta", "Aib", "Beal", "Meith",
          "Iúil", "Lún", "MFómh", "DFómh", "Samh", "Noll"]
FULL_MONTHS = ["Eanáir", "Feabhra", "Márta", "Aibreán", "Bealtaine", "Meitheamh",
               "Iúil", "Lúnasa", "Meán Fómhair", "Deireadh Fómhair", "Samhain", "Nollaig"]


# No Irish source names these months; the customary transliterations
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


MONTH_DAY = "{day} {month}"


# Irish Wikipedia's names (An Ghealach, "Céimeanna na Gealaí"): nuaré,
# béal ceathrún, lánré, an cheathrú dheireanach, corrán, and scothlán
# for the gibbous moon, "ag fás" while it waxes and "ag dul i laghad"
# while it wanes
MOON_PHASES = ["Nuaré", "Corrán ag fás", "Béal ceathrún", "Scothlán ag fás",
               "Lánré", "Scothlán ag dul i laghad", "Ceathrú dheireanach",
               "Corrán ag dul i laghad"]


# The key hints in the imperative, as the Irish GNOME catalogues label
# commands (Cuardaigh, Scoir, Taispeáin)
HELP = {
    "settings": "socruithe",
    "save_settings": "Sábháil na hathruithe",
    "unsaved": "gan sábháil",
    "saved": "sábháilte",
    "settings_saved": "Sábháilte mar réamhshocrú.",
    "hint_colors": "dathanna",
    "hint_mode": "mód",
    "hint_view": "athraigh amharc",
    "weather_views": "réamhaisnéis / mí / bliain",
    "month_colors": "teocht / difríocht ón meán",
    "history_refresh": "athnuaigh an stair in aghaidh na huaire",
    "hint_help": "cabhair",
    "key_wheel": "roth",
    "key_space": "spás",
    "key_hover": "foluain",
    "key_click": "cliceáil",
    "key_drag": "tarraing",
    "key_enter": "enter",
    "forecast": "brabhsáil an réamhaisnéis",
    "now": "ar ais go dtí anois",
    "alert": "léigh rabhadh",
    "radar_hover": "léigh rabhaidh, teocht agus gaoth",
    "browser": "oscail an rabhadh sa bhrabhsálaí",
    "refresh": "athnuaigh an réamhaisnéis",
    "time30": "bog an t-am 30 nóiméad",
    "time15": "bog an t-am 15 nóiméad",
    "year": "amharc lae / bliana",
    "bar_colors": "dathanna na mbarraí",
    "sun_times": "éirí agus luí na gréine",
    "turn_moon": "cas an Ghealach",
    "hide_text": "folaigh / taispeáin an téacs",
    "calendar": "amharc diosca / féilire",
    "months": "bog mí amháin",
    "years": "bog bliain amháin",
    "days": "bog lá amháin",
    "ends": "tús / deireadh",
    "tide_views": "amharc lae / míosa / bliana / comhdhéanaimh",
    "tide_views_no_year": "amharc lae / míosa",
    "tide_times": "an t-uisce ag an uair sin",
    "moon_times": "céim agus amanna éirí / luí",
    "day": "oscail an lá san amharc diosca",
    "look": "féach thart",
    "target": "téigh chuig an sprioc; arís chuig an am éirí",
    "figures": "fíoracha / ainmneacha na réaltbhuíonta",
    "cultures": "cultúir spéire",
    "calendars": "féilirí traidisiúnta",
    "play_time": "seinn an t-am: uair / lá / seachtain sa soicind",
    "compass": "féach T, OT, O, OD, D, ID, I, IT",
    "zenith": "féach díreach suas",
    "moon": "féach ar an nGealach nuair atá sí in airde",
    "frames": "fráma ar fhráma, agus sos",
    "play": "seinn / sos (filleann sos ar anois)",
    "temperature": "sraith teochta",
    "wind": "sraith gaoithe",
    "alerts": "sraith rabhadh",
    "theme": "roghnaigh téama",
    "satellite": "radar / satailít",
    "help_title": "eochracha",
    "help_close": "esc dún",
    "help_pan": "peanáil",
    "help_hover": "aithin",
    "help_zoom": "zúmáil",
    "help_search": "cuardaigh",
    "help_keys": "an liosta seo",
    "help_quit": "scoir",
}


# The prose's sentences open on their verb, as an Irish forecast's do:
# "Tosóidh báisteach thart ar 15:00", "Beidh ceathanna ann tráthnóna".
# What falls is the subject, after the verb or in "beidh … ann", where
# it keeps its own form; the future verb does not change for the plural,
# so one template serves báisteach and ceathanna alike.  Where a clause
# would need a pronoun for what falls (é, í or iad, by its gender and
# number), it speaks of the weather instead: "cuirfidh sé go trom", "it
# will come down heavily", "glanfaidh sé", "it will clear".
WEATHER = {
    "month_temperature": "Teocht in aghaidh na huaire",
    "month_departure": "Difríocht ón meán in aghaidh na huaire, {span}",
    "month_from_average": "{value} ón meán",
    "month_at_average": "meán",
    "month_estimate": "Meastachán samhla le déanaí",
    "month_repeat": "Uair an chloig faoi dhó: meán an dá léamh",
    "month_small": "Tá {cols} colún agus {rows} ró ar a laghad ag teastáil don amharc seo.",
    "month_loading": "An stair in aghaidh na huaire á luchtú…",
    "month_unavailable": "Níl an stair in aghaidh na huaire ar fáil.",
    "month_partial": "Níl cuid den stair in aghaidh na huaire ar fáil.",
    "month_average": ("Meán: an uair chéanna, dátaí laistigh de sheacht lá, deich mbliana."),
    "month_rows": "Bíonn dhá lá ar ró amháin i dteirminéal íseal; léann an pointeoir an dá cheann.",
    # "Uaireanta" alone reads first as "sometimes"
    "month_missing": ("Fágtar bán aon uair an chloig atá ar iarraidh; déantar meán d'uaireanta "
                      "an chloig a thagann faoi dhó."),
    "month_extremes": "An colún ar dheis: an léamh is ísle agus is airde in aghaidh na huaire i ngach ró.",
    "today": "Inniu",
    "today_short": "Inn",
    # {day} is a weekday's abbreviation or an ISO date, which "ó" would
    # lenite ("ó Mháirt"); it stands in brackets
    "forecast_stale": "Réamhaisnéis níos sine í seo ({day}); níorbh fhéidir ceann níos nuaí a fháil.",
    "forecast_stale_at": ("Réamhaisnéis níos sine í seo ({day}); níorbh fhéidir ceann níos nuaí "
                          "a fháil ag {time}."),
    "forecast_fetching": "Réamhaisnéis níos nuaí á fáil…",
    "loading": "Á luchtú",
    "alerts_unavailable": "Níorbh fhéidir na rabhaidh a sheiceáil.",
    "alerts_stale": "Rabhaidh mar a bhí ({when}); níorbh fhéidir cinn níos nuaí a sheiceáil.",
    "retry_run": "Rith arís é chun triail eile a bhaint as.",
    "retry_key": "Brúigh r chun triail eile a bhaint as.",
    # The source's name after a colon: "ó" would lenite or put "h" on
    # some ("ó Open-Meteo" is right, "ó Environment Canada" too, but a
    # name beginning with a consonant would change)
    "credit_forecast": "Sonraí aimsire: {source}",
    "credit_alerts": "Rabhaidh: {source}",
    "credit_current": "Coinníollacha anois: {source}",
    "credit_observed": "Breathnaithe ag {time}: {place}, {distance} ar shiúl",
    "metric_unit_sep": "",
    "feels": "braitear",
    "wind": "Gaoth",
    "gusts": "séideáin",
    "humidity": "Bogthaise",
    "chance": "seans {p}",
    # After "seans" the kind is in the genitive, as the words for the past
    # day's total below are: "seans 40% báistí"
    "chance_of": "seans {p} {what}",
    "amount_between": "{amount} idir {a} agus {b}",
    "amount_all_day": "{amount} i rith an lae",
    "cloud": "Scamall {p}",
    "heaviest_around": "is troime thart ar {time}",
    "dew_pt": "Drúchtphointe",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    "metric_unit_sep_prose": " ",
    # The noun stays singular after a number, and "orlach" is not
    # mutated by a figure
    "precip_inch_prose": "{n} orlach",
    "until": "go dtí {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    # "Níos fuaire" is cooler and colder alike, so no "_cold" forms
    "feels_humid": "Braitheann sé níos teo de bharr na bogthaise",
    "feels_sun": "Braitheann sé níos teo de bharr na gréine",
    "feels_wind": "Braitheann sé níos fuaire de bharr na gaoithe",
    "feels_dry": "Braitheann sé níos fuaire de bharr an aeir thirim",
    # The day is the subject and its warmth is compared, as a forecaster
    # says it: "Beidh an lá inniu níos teo ná an lá inné".  The reference
    # day carries its article, so "le" reads "leis an" before it.
    "degrees": "{n}°",
    "same_temp": "mórán mar an gcéanna leis {ref_day}",
    "bit_warmer": "beagán níos teo ná {ref_day}",
    "bit_cooler": "beagán níos fuaire ná {ref_day}",
    "warmer": "níos teo ná {ref_day}",
    "cooler": "níos fuaire ná {ref_day}",
    "much_warmer": "i bhfad níos teo ná {ref_day}",
    "much_cooler": "i bhfad níos fuaire ná {ref_day}",
    "warmer_by": "{diff} níos teo ná {ref_day}",
    "cooler_by": "{diff} níos fuaire ná {ref_day}",
    "today_subj": "an lá inniu",
    "tomorrow_subj": "an lá amárach",
    "yesterday": "an lá inné",
    "today_ref": "an lá inniu",
    "will_be": "Beidh {subject} {comparison}",
    "will_be_then": "Beidh sé {comparison}",
    "high_up_to": "Ardóidh an teocht go {temp} {time}",
    "high_only_up_to": "Ní ardóidh an teocht thar {temp} {time}",
    "highs_warmer": "Beidh sé níos teo {day}",
    "highs_cooler": "Beidh sé níos fuaire {day}",
    "highs_much_warmer": "Beidh sé i bhfad níos teo {day}",
    "highs_much_cooler": "Beidh sé i bhfad níos fuaire {day}",
    "highs_then_cooler": "{change}, agus níos fuaire arís {then}",
    "highs_then_warmer": "{change}, agus níos teo arís {then}",
    # Precipitation line.  Its end is the thing itself stopping, with its
    # article: "Stopfaidh an bháisteach thart ar 18:00"
    "ending": "Stopfaidh {desc_def} {time}",
    "continuing": "Leanfaidh {desc_def} ar aghaidh i rith an lae",
    "ending_becoming": "Tá {desc} ann anois, beidh {peak} ann {peak_time}, agus glanfaidh sé {time}",
    "continuing_becoming": ("Tá {desc} ann anois, beidh {peak} ann {peak_time}, agus leanfaidh sé "
                            "ar aghaidh i rith an lae"),
    "starting": "Is dócha go dtosóidh {desc} {time}",
    "starting_becoming": "Is dócha go dtosóidh {desc} {time}, agus go mbeidh {peak} ann {peak_time}",
    "starting_span": "Is dócha go mbeidh {desc} ann {time}",
    "starting_span_becoming": ("Is dócha go mbeidh {desc} ann {time}, agus go mbeidh {peak} ann "
                               "{peak_time}"),
    "starting_span_heavier": "Is dócha go mbeidh {desc} ann {time}, agus go gcuirfidh sé go trom {peak_time}",
    "starting_chance": "Seans go mbeidh {desc} ann {time}",
    "starting_chance_becoming": "Seans go mbeidh {desc} ann {time}, agus go mbeidh {peak} ann {peak_time}",
    "starting_sure": "Tosóidh {desc} {time}",
    "starting_sure_becoming": "Tosóidh {desc} {time}, agus beidh {peak} ann {peak_time}",
    "continuing_night": "Leanfaidh {desc_def} ar aghaidh i rith na hoíche",
    "continuing_night_becoming": ("Tá {desc} ann anois, beidh {peak} ann {peak_time}, agus leanfaidh "
                                  "sé ar aghaidh i rith na hoíche"),
    # The same thing falling harder: the weather "comes down heavily",
    # "cuirfidh sé go trom", which needs no pronoun for what falls
    "ending_heavier": "Tá {desc} ann anois, cuirfidh sé go trom {peak_time}, agus glanfaidh sé {time}",
    "continuing_heavier": ("Tá {desc} ann anois, cuirfidh sé go trom {peak_time}, agus leanfaidh sé "
                           "ar aghaidh i rith an lae"),
    "continuing_night_heavier": ("Tá {desc} ann anois, cuirfidh sé go trom {peak_time}, agus "
                                 "leanfaidh sé ar aghaidh i rith na hoíche"),
    "starting_heavier": "Is dócha go dtosóidh {desc} {time}, agus go gcuirfidh sé go trom {peak_time}",
    "starting_chance_heavier": "Seans go mbeidh {desc} ann {time}, agus go gcuirfidh sé go trom {peak_time}",
    "starting_sure_heavier": "Tosóidh {desc} {time}, agus cuirfidh sé go trom {peak_time}",
    # What comes after a break need not be what fell before it, so it
    # comes, not "again"; and a sentence may stand between the two, so
    # not "after that" either
    # Rain over a span of hours is there, it does not start: "beidh
    # báisteach ann ó 15:00 go dtí 18:00".  The end after a start said
    # on its own is a verbal noun, which agrees with nothing and stands
    # as well after "is dócha go" as after a plain future
    "starting_sure_span": "Beidh {desc} ann {time}",
    "starting_ending": "{sentence}, ag glanadh {time}",
    "more_later": "Tiocfaidh {desc} {time}",
    # The amount takes "tuairim is", so that "thart ar" is not said
    # twice beside an hour: "thart ar 02:00 tar éis tuairim is 7 cm eile"
    "snow_about": "tuairim is {amt}",
    "snow_about_inch": "tuairim is orlach",
    "snow_under_inch": "níos lú ná orlach",
    # The deadline is in the "_by" forms below, "faoi thráthnóna"
    "snow_by": "Titfidh {amount} sneachta {time}",
    "snow_first": "Titfidh {amount} sneachta ar dtús",
    "snow_more_ending": "{sentence} tar éis {amount} eile",
    "snow_more_by": "{sentence}, {amount} eile {time}",
    "snow_in_all": "{sentence}, {amount} san iomlán",
    "fog_ending": "Scaipfidh an ceo {time}",
    "fog_continuing": "Beidh ceo ann i rith an lae",
    "fog_continuing_night": "Beidh ceo ann i rith na hoíche",
    "fog_starting": "Beidh ceo ann {time}",
    "fog_starting_ending": "Beidh ceo ann {time}, ach scaipfidh sé {end}",
    "shortly": "go gairid",
    "in_about_an_hour": "i gceann thart ar uair an chloig",
    "in_a_couple_hours": "i gceann cúpla uair an chloig",
    "around": "thart ar {time}",
    # "Ar" lenites: meán, "thart ar mheán lae"
    "around_noon": "thart ar mheán lae",
    "around_midnight": "thart ar mheán oíche",
    "around_noon_tomorrow": "thart ar mheán lae amárach",
    # Tomorrow's hours and a span of hours.  "Ó" lenites as "ar" does,
    # and "go dtí" does not: "ó mheán lae", "go dtí meán oíche"
    "around_tomorrow": "thart ar {time} amárach",
    "span_hours": "ó {start} go dtí {end}",
    "span_hours_tomorrow": "ó {start} go dtí {end} amárach",
    "noon_from": "mheán lae",
    "noon_to": "meán lae",
    "midnight_from": "mheán oíche",
    "midnight_to": "meán oíche",
    "same_time": "an uair sin",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "faoin am sin",
    "same_part_later": "níos déanaí",
    "overnight": "thar oíche",
    # The afternoon is "iarnóin" and the evening "tráthnóna", as the
    # Caighdeán's terms keep them apart
    "early_tomorrow_morning": "go moch maidin amárach",
    "tomorrow_morning": "maidin amárach",
    "tomorrow_afternoon": "iarnóin amárach",
    "tomorrow_evening": "tráthnóna amárach",
    # The days are in ON_DAY, with their "Dé": "Dé Luain"
    "on_day": "{day}",
    "then_early_morning": "go moch ar maidin",
    "then_morning": "ar maidin",
    "then_later_morning": "níos déanaí ar maidin",
    "then_afternoon": "san iarnóin",
    "then_later_afternoon": "níos déanaí san iarnóin",
    "then_evening": "tráthnóna",
    "then_later_evening": "níos déanaí tráthnóna",
    "this_morning": "ar maidin",
    "this_afternoon": "san iarnóin",
    "this_evening": "tráthnóna",
    "tonight": "anocht",
    # "By" a part of the day is "faoi", which lenites: a deadline at the
    # part's start, as tomorrow's are, not "faoi dheireadh" of it, which
    # would be noon.  Snow that stops in the small hours is down by the
    # morning.
    "this_morning_by": "faoi mhaidin",
    "this_afternoon_by": "faoin iarnóin",
    "this_evening_by": "faoi thráthnóna",
    "tonight_by": "faoi mheán oíche",
    "tomorrow_morning_by": "faoi mhaidin amárach",
    "tomorrow_afternoon_by": "faoi iarnóin amárach",
    "tomorrow_evening_by": "faoi thráthnóna amárach",
    "sky_clearing": "Glanfaidh an spéir {time}",
    "sky_clouding": "Éireoidh sé scamallach {time}",
    # The full names already carry their "Dé"
    "on_full_day": "{day}",
    "rain_next_chance": "Seans go mbeidh {desc} ann {time}",
    "rain_next_likely": "Is dócha go mbeidh {desc} ann {time}",
    "rain_next": "Beidh {desc} ann {time}",
    # Two days are two adverbs, "Dé Céadaoin agus Déardaoin"; a longer run
    # is "ó Luan go hAoine", the days without their "Dé", lenited after "ó"
    # and with "h" before a vowel after "go" (DAY_SPANS)
    "on_two_days": "{first} agus {second}",
    "from_day_to_day": "ó {first} go {last}",
    "rain_run_heaviest": "{sentence}, agus is troime a chuirfidh sé {day}",
    "tomorrow_and_day": "amárach agus {second}",
    "from_tomorrow_to_day": "ó amárach go {last}",
    "on_tomorrow": "amárach",
    "rain_run_with": "{sentence}, le {with} {day}",
    "rain_run_then": "{sentence}, agus ansin {with} {day}",
    "rain_run_heaviest_with": "{sentence}, agus is troime a chuirfidh sé {day}, le {with}",
    "gusts_to": "Séideáin suas le {speed} {time}",
    "with_gusts": "{sentence}, le séideáin suas le {speed}",
    "freeze_tonight": "Beidh sé faoi bhun an reophointe {time}, síos go {temp}",
    "freeze_light": "Beidh sé faoi bhun an reophointe {time}",
    "feels_ahead_hot": "Braithfidh sé chomh te le {temp} {time}",
    "feels_ahead_hot_humid": "De bharr na bogthaise, braithfidh sé chomh te le {temp} {time}",
    "feels_ahead_hot_sun": "De bharr na gréine, braithfidh sé chomh te le {temp} {time}",
    "feels_ahead_cold": "Braithfidh sé chomh fuar le {temp} {time}",
    "feels_ahead_cold_wind": "De bharr na gaoithe, braithfidh sé chomh fuar le {temp} {time}",
    "past_precip": "Thit {amt} {ptype} le 24 uair an chloig anuas",
    # In the genitive, after an amount and after "seans": "4 mm báistí"
    "snow": "sneachta",
    "rain": "báistí",
    "mixed_precip": "frasaíochta measctha",
    "Snow": "Sneachta",
    "Rain": "Báisteach",
    "Mix": "Measctha",
    "alert_unnamed": "Anaithnid",
    "q_to_close": "q chun dúnadh",
    "o_to_open": "o chun oscailt sa bhrabhsálaí",
    "scroll": "scrollaigh",
    "space_to_now": "spás chun filleadh ar anois",
    "hist_near_avg": "gar don mheán",
    "hist_above_avg": "{diff} os cionn an mheáin",
    "hist_below_avg": "{diff} faoi bhun an mheáin",
    "avg": "meán",
    "of_water": "{amt} uisce",
}


# Met Éireann's and téarma.ie's words: spéir ghlan and modartha as the
# Irish GNOME weather catalogue has them, breacscamallach from foclóir.ie
# (s.v. partly), ceo seaca for freezing fog (téarma.ie), ceobhrán,
# ceathanna (cith), stoirm thoirní.  Freezing rain is "báisteach reo",
# after téarma.ie's "reo" for freezing; snow grains "gráinní sneachta".
CONDITIONS = {
    0: "Spéir ghlan", 1: "Glan den chuid is mó", 2: "Breacscamallach", 3: "Modartha",
    45: "Ceo", 48: "Ceo seaca",
    51: "Ceobhrán éadrom", 53: "Ceobhrán", 55: "Ceobhrán trom",
    56: "Ceobhrán reo", 57: "Ceobhrán reo",
    61: "Báisteach éadrom", 63: "Báisteach", 65: "Báisteach throm",
    66: "Báisteach reo", 67: "Báisteach reo",
    71: "Sneachta éadrom", 73: "Sneachta", 75: "Sneachta trom", 77: "Gráinní sneachta",
    80: "Ceathanna éadroma", 81: "Ceathanna", 82: "Ceathanna troma",
    85: "Ceathanna sneachta", 86: "Ceathanna troma sneachta",
    95: "Stoirm thoirní", 96: "Stoirm thoirní", 99: "Stoirm thoirní",
    "mostly_cloudy": "Scamallach den chuid is mó",
}


# Storms are plural in the prose; the header names the one overhead.
# No noun begins with a vowel, so "le" never puts an "h" before one.
PRECIP = {
    51: "ceobhrán éadrom", 53: "ceobhrán", 55: "ceobhrán trom",
    56: "ceobhrán reo", 57: "ceobhrán reo",
    61: "báisteach éadrom", 63: "báisteach", 65: "báisteach throm",
    66: "báisteach reo", 67: "báisteach reo",
    71: "sneachta éadrom", 73: "sneachta", 75: "sneachta trom", 77: "gráinní sneachta",
    80: "ceathanna éadroma", 81: "ceathanna", 82: "ceathanna troma",
    85: "ceathanna sneachta", 86: "ceathanna troma sneachta",
    95: "stoirmeacha toirní", 96: "stoirmeacha toirní", 99: "stoirmeacha toirní",
}


# With the article, which lenites the feminine báisteach: "an bháisteach"
PRECIP_DEFINITES = {
    51: "an ceobhrán éadrom", 53: "an ceobhrán", 55: "an ceobhrán trom",
    56: "an ceobhrán reo", 57: "an ceobhrán reo",
    61: "an bháisteach éadrom", 63: "an bháisteach", 65: "an bháisteach throm",
    66: "an bháisteach reo", 67: "an bháisteach reo",
    71: "an sneachta éadrom", 73: "an sneachta", 75: "an sneachta trom",
    77: "na gráinní sneachta",
    80: "na ceathanna éadroma", 81: "na ceathanna", 82: "na ceathanna troma",
    85: "na ceathanna sneachta", 86: "na ceathanna troma sneachta",
    95: "na stoirmeacha toirní", 96: "na stoirmeacha toirní", 99: "na stoirmeacha toirní",
}


# A day in a sentence takes "Dé", as the full names do: the prose gets
# "Dé Céadaoin", not the abbreviation "Céad"
ON_DAY = {0: "Dé Luain", 1: "Dé Máirt", 2: "Dé Céadaoin", 3: "Déardaoin",
          4: "Dé hAoine", 5: "Dé Sathairn", 6: "Dé Domhnaigh"}


# "Ó Luan go hAoine": after "ó" the day without "Dé" is lenited, after
# "go" it takes "h" before a vowel
DAY_SPANS = {
    "from": {0: "Luan", 1: "Mháirt", 2: "Chéadaoin", 3: "Dhéardaoin", 4: "Aoine",
             5: "Shatharn", 6: "Dhomhnach"},
    "to": {0: "Luan", 1: "Máirt", 2: "Céadaoin", 3: "Déardaoin", 4: "hAoine",
           5: "Satharn", 6: "Domhnach"},
}


# A place's name would mutate after "do", "i" or "ó"; it stands as the
# subject, after a verbal noun's "á", or after a colon
LOCATIONS = {
    "locations": "Suíomhanna",
    "add": "Cuir suíomh leis",
    "clear": "Glan na suíomhanna le déanaí",
    "loading": "{name} á luchtú…",
    "failed": "Níorbh fhéidir an aimsir a luchtú: {name}. Bain triail eile as.",
    "save": "Sábháil mar réamhshocrú: {name}",
    "saved": "Sábháladh mar réamhshocrú do gach amharc: {name}.",
    "save_failed": "Níorbh fhéidir an suíomh réamhshocraithe a shábháil. Bain triail eile as.",
    "place_failed": "Níorbh fhéidir {name} a luchtú. Bain triail eile as.",
}


RADAR = {
    "loading": "á luchtú…",
    "hint": "spás seinn/sos · scrollaigh/←→ céim · +/- zúmáil · tarraing peanáil / wasd · 1 teocht · 2 gaoth · c téama · v satailít · q scoir",
    "theme": "téama",
    "now": "anois",
    # "12 km SW de Ghaillimh" would lenite the place's name; the place
    # comes first, and the distance after a colon
    "near": "{name}: {dist} {unit} {dir}",
    # téarma.ie's abbreviations (Airde an Chompáis): T thuaidh, O thoir,
    # D theas, I thiar; OT thoir thuaidh, OD, ID, IT.  sky --facing takes
    # these as well as the English letters.
    "compass": "T OT O OD D ID I IT",
    "forecast": "réamhaisnéis",
    "echo_pct": "{pct}% macalla",
    "cloud_pct": "{pct}% scamall",
    "water": "uisce",
    "radar_unavailable": "níl an radar ar fáil ({err})",
    "credit_model": "Samhail fhrasaíochta: {source} (gan radar anseo)",
    "no_frames": "níl frámaí radair ar fáil",
}


MAPS = {
    "hint": "wasd · v amharc · / cuardaigh · ? cabhair",
    "hint_route": "r treoracha · n glan",
    "credit_terrain": "Tír-raon: {source}",
    "credit_lights": "Soilse: {source}",
    "credit_clouds": "Scamaill: {source}",
    "credit_lake_depths": "Doimhneacht: {source}",
    "credit_directions": "Treoracha {source}",
    "unavailable": "níl an tír-raon ar fáil ({err})",
    "streets_unavailable": "níl tíleanna sráide ar fáil ({err})",
    "offline": "gan tíleanna",
    "mode_terrain": "tír-raon",
    "mode_street": "sráideanna",
    # The place after a colon: "os cionn" takes the genitive, which no
    # slotted name can give
    "sun_over": "grian sa bhuaic: {place}",
    "search_prompt": "cuardaigh áiteanna",
    "search_dest_prompt": "cuardaigh ceann scríbe",
    "search_origin_prompt": "cuardaigh pointe tosaigh",
    "search_hint": "↑↓ roghnaigh · enter téigh · esc dún",
    "search_none": "gan torthaí",
    "search_error": "níl cuardach ar fáil",
    "dir_wait": "bealach á aimsiú…",
    "dir_none": "gan bhealach",
    "dir_unavailable": "níl treoracha ar fáil",
    "profile_car": "ag tiomáint",
    "profile_bike": "ag rothaíocht",
    "profile_foot": "ag siúl",
    # Labels before the two places' names, which "ó" and "go" would
    # mutate: the start and the end, as nouns
    "dir_from": "tús",
    "dir_to": "ceann scríbe",
    "dir_mode": "mód",
    "steps_hint": "↑↓ céim · esc dún",
    "help_zoom_pointer": "zúmáil ag an bpointeoir",
    "help_reset": "ar ais go dtí an tús",
    "help_view": "sráideanna · tír-raon",
    "help_labels": "lipéid agus línte",
    "help_sky": "solas an lae · scamaill",
    "sky_daylight": "solas an lae",
    "sky_clouds": "scamaill",
    "help_spin": "cas an chruinne",
    "help_directions": "treoracha",
    "help_origin": "socraigh pointe tosaigh",
    "help_profile": "modh taistil",
    "poi_airport": "aerfort",
    "poi_peak": "buaic",
    "poi_station": "stáisiún",
    "poi_hospital": "ospidéal",
    "poi_civic": "cathartha · scoil",
    "poi_lodging": "lóistín",
    "poi_notable": "músaem · radharc",
    "poi_worship": "áit adhartha",
    "poi_ferry": "bád farantóireachta · muiríne",
    "poi_other": "áit",
    "poi_capital": "príomhchathair",
    "hov_motorway": "mótarbhealach",
    "hov_ramp": "sliosbhóthar",
    "hov_trunk": "bóthar príomha náisiúnta",
    "hov_primary": "príomhbhóthar",
    "hov_secondary": "bóthar tánaisteach",
    "hov_minor": "sráid",
    "hov_service": "bóthar seirbhíse",
    "hov_path": "cosán",
    "hov_rail": "iarnród",
    "hov_transit": "líne iompair",
    "hov_ferry": "bád farantóireachta",
    "hov_river": "abhainn",
    "hov_stream": "sruthán",
    "hov_runway": "rúidbhealach",
    "hov_taxiway": "bealach tacsaithe",
    "hov_border": "teorainn",
    "hov_coast": "cósta",
    "hov_water": "uisce",
    "hov_park": "páirc",
    "hov_building": "foirgneamh",
    "hov_urban": "limistéar tógtha",
}


TIDES = {
    "space_to_now": "spás chun filleadh ar anois",
    "waves": "Tonnta",
    "swell": "Suaill",
    "water": "Uisce",
    "tide_model": "Samhail taoide Open-Meteo",
    "model_point": "Samhail taoide",
    "station_id": "Stáisiún {id}",
    "loading": "Á luchtú",
    "no_tides": "Níl tuar taoide ann: {name}.",
    "load_failed": "Níorbh fhéidir na taoidí a luchtú: {name}. Bain triail eile as.",
    # High water and low water, as an Irish tide table names them
    "high": "Lán mara",
    "low": "Lag trá",
    "no_data": "Gan sonraí taoide",
    "flood_stage": "leibhéal tuile",
    "highest_on": "is airde {h} {date}",
    "predicted": "tuartha",
    "measured": "tomhaiste",
    "modeled": "samhaltaithe",
    "makeup_headline": "An rud a ghluaiseann an taoide anseo",
    "makeup_twice": "Dhá uair sa lá",
    "makeup_once": "Uair sa lá",
    "makeup_moon": "An Ghealach",
    "makeup_sun": "An Ghrian",
    "makeup_distance": "Fad na Gealaí",
    # Diallas, téarma.ie's word for declination in astronomy
    "makeup_moon_tilt": "Diallas na Gealaí",
    "makeup_sun_tilt": "Diallas na Gréine",
    "makeup_key_size": "Is ionann gach airde agus leath an raoin ó íseal go hard ón gcúis sin.",
    "makeup_key_gain": "Cuireann × an méid sin i gcomparáid leis an méid céanna in aigéan idéalach.",
    "makeup_key_sea": "Athraíonn cruth agus doimhneacht na farraige an méid sin anseo.",
    "makeup_key_phases": "nuaré, lánré",
    "makeup_mark_near": "p",
    "makeup_key_near": "Gealach is gaire",
    "makeup_key_far": "is faide ó thuaidh, ó dheas",
    "makeup_key_equator": "os cionn an mheánchiorcail",
}


SUNSHINE = {
    "today": "inniu",
    # "Lá" after a number stays as it is at every count: "3 lá", "7 lá"
    "in_day": "i gceann lae",
    "in_days": "i gceann {n} lá",
    "day_ago": "lá ó shin",
    "days_ago": "{n} lá ó shin",
    "sky_night": "oíche",
    # téarma.ie: breacsholas, with maidneachan for the morning's
    "sky_astronomical": "breacsholas réalteolaíoch",
    "sky_nautical": "breacsholas muirí",
    "sky_civil": "breacsholas oifigiúil",
    "sky_astronomical_dawn": "maidneachan réalteolaíoch",
    "sky_nautical_dawn": "maidneachan muirí",
    "sky_civil_dawn": "maidneachan oifigiúil",
    "sky_day": "solas an lae",
    "midnight_sun": "grian mheán oíche",
    "polar_night": "oíche pholach",
    "solar_noon": "meán lae gréine",
    "sunrise": "éirí na gréine",
    "sunset": "luí na gréine",
}


HOURS = {"night": "oíche", "in_time": "i gceann {dur}", "koku": "1 koku", "fast": "troscadh",
         "midnight": "meán oíche", "iftar": "iftar",
         "candles": "coinnle", "candle_lighting": "lasadh na gcoinneal",
         "koku_half": "{name} ½"}


# The part of the day, then the bell's count, as the kanji have them;
# the animals' names are those of ZODIAC, in the genitive after "uair":
# "uair an Choinín"
EDO_HOURS = {
    "ake_mutsu": "breacadh sé",
    "ake_mutsu_full": "breacadh sé, uair an Choinín",
    "asa_itsutsu": "maidin cúig",
    "asa_itsutsu_full": "maidin cúig, uair an Dragain",
    "asa_yotsu": "maidin ceathair",
    "asa_yotsu_full": "maidin ceathair, uair na Nathrach",
    "hiru_kokonotsu": "meán lae naoi",
    "hiru_kokonotsu_full": "meán lae naoi, uair an Chapaill",
    "hiru_yatsu": "lá ocht",
    "hiru_yatsu_full": "lá ocht, uair an Ghabhair",
    "yuu_nanatsu": "tráthnóna seacht",
    "yuu_nanatsu_full": "tráthnóna seacht, uair an Mhoncaí",
    "kure_mutsu": "clapsholas sé",
    "kure_mutsu_full": "clapsholas sé, uair an Choiligh",
    "yoru_itsutsu": "oíche cúig",
    "yoru_itsutsu_full": "oíche cúig, uair an Chú",
    "yoru_yotsu": "oíche ceathair",
    "yoru_yotsu_full": "oíche ceathair, uair na Muice",
    "yoru_kokonotsu": "meán oíche naoi",
    "yoru_kokonotsu_full": "meán oíche naoi, uair an Fhrancaigh",
    "yoru_yatsu": "oíche ocht",
    "yoru_yatsu_full": "oíche ocht, uair an Daimh",
    "akatsuki_nanatsu": "fáinne an lae seacht",
    "akatsuki_nanatsu_full": "fáinne an lae seacht, uair an Tíogair",
}


MOON = {
    "illuminated": "{pct}% soilsithe",
    "age": "lá {age} as {total}",
    "lunar_age": "aois na gealaí {age} lá",
    "up_now": "In airde anois",
    "above_horizon": "{alt}° os cionn na léaslíne",
    "below_horizon": "Faoi bhun na léaslíne",
    "moonrise": "Éirí na gealaí",
    "moonset": "Luí na gealaí",
    # "Lá" is the same after every count; "24.4 lá eile", 24.4 days more,
    # is shorter in the panel's corner than "i gceann"
    "in_days": "{days} lá eile",
    "begins_at_sunset": "tosaíonn ag luí na gréine",
    "in_time": "i gceann {dur}",
    "year_day": "Lá {n} as {total}",
    "week_of_summer": "seachtain {n} den tsamhradh",
    "week_of_winter": "seachtain {n} den gheimhreadh",
    "light_of_moon": "solas na gealaí",
    "dark_of_moon": "dorchadas na gealaí",
    # The things follow a colon, so a verbal noun and a noun can share
    # the list
    "good_for": "Tráth maith: {things}",
    "hold_off": "Ná déan fós: {things}",
    "light_good": "barra os cionn talún a chur, nódú, athphlandú",
    "light_hold": "barra fréimhe",
    "dark_good": "barra fréimhe, bearradh, gortghlanadh",
    "dark_hold": "barra os cionn talún a chur",
    # Tréimhse is feminine, so the second line's adjective is lenited
    # as the first's is: "mhór", "bheag"
    "solunar_major": "Tréimhse sholúnach mhór",
    "solunar_minor": "bheag",
    # Irish Wikipedia's cónocht and grianstad
    "spring_equinox": "Cónocht an earraigh",
    "summer_solstice": "Grianstad an tsamhraidh",
    "autumn_equinox": "Cónocht an fhómhair",
    "winter_solstice": "Grianstad an gheimhridh",
    "lunar_date": "mí {month} lá {day}",
    "lunar_date_leap": "mí bhreise {month} lá {day}",
    "lunar_month_start": "m{month}",
    # The halves of the month in foclóir.ie's words for the Moon, "ag
    # líonadh" and "ag dul ar gcúl": the date stands on the phase's line,
    # whose "ag fás" and "ag dul i laghad" it would otherwise repeat
    "thai_month": "mí {month}",
    "thai_waxing": "{month} · ag líonadh {day}",
    "thai_waning": "{month} · ag dul ar gcúl {day}",
    # ZODIAC holds each animal in the genitive with its article: "Bliain
    # an Chapaill", "Bliain na Muice"
    "animal_year": "Bliain {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra inniu",
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Rosh Chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "Síneach",
    "japanese": "Seapánach",
    "korean": "Cóiréach",
    "vietnamese": "Vítneamach",
    "thai": "Téalannach",
    "hawaiian": "Haváíoch",
    "samoan": "Samóch",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Ioslamach",
    "hebrew": "Eabhrach",
    "icelandic": "Íoslannach",
    "almanac": "Old Farmer's Almanac",
    "none": "gan féilire",
}


# No Irish source names the terms; they are in pinyin, as the Chinese is
# transliterated, and the equinoxes and solstices take the names MOON
# gives them
SOLAR_TERMS = {
    "spring_equinox": "Cónocht an earraigh",
    "clear_and_bright": "Qingming",
    "grain_rain": "Guyu",
    "start_of_summer": "Lixia",
    "grain_buds": "Xiaoman",
    "grain_in_ear": "Mangzhong",
    "summer_solstice": "Grianstad an tsamhraidh",
    "minor_heat": "Xiaoshu",
    "major_heat": "Dashu",
    "start_of_autumn": "Liqiu",
    "end_of_heat": "Chushu",
    "white_dew": "Bailu",
    "autumn_equinox": "Cónocht an fhómhair",
    "cold_dew": "Hanlu",
    "frosts_descent": "Shuangjiang",
    "start_of_winter": "Lidong",
    "minor_snow": "Xiaoxue",
    "major_snow": "Daxue",
    "winter_solstice": "Grianstad an gheimhridh",
    "minor_cold": "Xiaohan",
    "major_cold": "Dahan",
    "start_of_spring": "Lichun",
    "rain_water": "Yushui",
    "awakening_of_insects": "Jingzhe",
}


# Irish Wikipedia's "Bliain Nua na Síneach", and its "Féile na Laindéar"
# for the fifteenth day; the festivals no Irish source names read as in
# English, and the Korean, Japanese, and Vietnamese names stand as they
# are
LUNAR_FESTIVALS = {
    "chinese_new_year": "Bliain Nua na Síneach",
    "lantern_festival": "Féile na Laindéar",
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
    "hung_kings": "Giỗ Tổ Hùng Vương",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Tết Trung Thu",
    "kitchen_gods": "Ông Táo",
}


# Irish Wikipedia has "Féile Loy Krathong"; the rest keep their Thai
# names
THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Visakha Bucha",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Féile Loy Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Foinse: {site}",
}


# Irish Wikipedia's names (Stoidiaca Síneach), in the genitive after the
# article, for animal_year: "Bliain an Chapaill", "Bliain na Muice"
ZODIAC = {
    "rat": "an Fhrancaigh",
    "ox": "an Daimh",
    "tiger": "an Tíogair",
    "rabbit": "an Choinín",
    "dragon": "an Dragain",
    "snake": "na Nathrach",
    "horse": "an Chapaill",
    "goat": "an Ghabhair",
    "monkey": "an Mhoncaí",
    "rooster": "an Choiligh",
    "dog": "an Chú",
    "pig": "na Muice",
}


# No Irish source lists the months; the customary transliterations, as
# Irish Wikipedia writes Ramadan and Shawwal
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


# Eid al-Fitr and Eid al-Adha are Irish Wikipedia's titles
HIJRI_OBSERVANCES = {
    "new_year": "Athbhliain Ioslamach",
    "ashura": "Ashura",
    "mawlid": "Mawlid",
    "ramadan": "Tús Ramadan",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Eid al-Fitr",
    "arafah": "Lá Arafah",
    "eid_adha": "Eid al-Adha",
}


SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Oíche Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


# Irish Wikipedia's names for the Sun, the Moon, and the planets
SKY = {
    "sun": "Grian", "moon": "Gealach",
    "mercury": "Mearcair", "venus": "Véineas", "mars": "Mars",
    "jupiter": "Iúpatar", "saturn": "Satarn", "uranus": "Úránas",
    "neptune": "Neiptiún",
    "facing": "i dtreo {dir}",
    "field_of_view": "{deg}° ar leithead",
    "overhead": "os ár gcionn",
    "planets_none": "gan phláinéid in airde",
    "star": "réalta",
    "magnitude": "méid {mag}",
    "search_prompt": "ainm nó ID catalóige",
    "search_none": "faic leis an ainm sin",
    # The name before a colon: as a verb's subject the Sun and the Moon
    # would want their article, "an Ghrian", "an Ghealach"
    "rises_at": "{name}: éirí ag {time}, i dtreo {dir}",
    "never_rises": "{name}: faoi bhun na léaslíne i gcónaí anseo",
    "search_jump": "enter arís chun dul chuig an nóiméad sin",
    "tradition": "traidisiún",
}


SKY_CULTURES = {
    "anutan": "Anutan",
    "belarusian": "Bealarúiseach",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Síneach",
    "chinese-modern": "Síneach comhaimseartha",
    "hawaiian": "Haváíoch",
    "indian": "Indiach Védach",
    "japanese": "Stáisiúin ghealaí na Seapáine",
    "mandar": "Mandar",
    "maori": "Māori",
    "mongolian": "Mongólach",
    "norse": "Lochlannach",
    "romanian": "Rómánach",
    "ruelle": "Ruelle",
    "sami": "Sámach",
    "siberian": "Sibéarach",
    "tongan": "Tongach",
    "tukano": "Tukano",
    "snt": "Iartharach (Sky & Telescope)",
    "rey": "Iartharach (H.A.Rey)",
}


# No Irish source lists the months; the customary transliterations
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


# Irish Wikipedia's titles: Cáisc na nGiúdach for Pesach, Féile an
# Tiomnaithe for Hanukkah, and Yom Kippur; the rest as in English
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh Hashanah",
    "yom_kippur": "Yom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simchat Torah",
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simchat Torah",
    "hanukkah": "Féile an Tiomnaithe",
    "tu_bishvat": "Tu BiShvat",
    "purim": "Purim",
    "pesach": "Cáisc na nGiúdach",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha B'Av",
}


# The command line.  Help lines are in the imperative, as the Irish GNU
# catalogues write them ("taispeáin an chabhair seo agus scoir"); what
# the program tells the user is in the singular imperative too ("Rith",
# "Bain triail eile as").  A slotted code word, path, or name follows a
# colon or stands where nothing mutates it: "Socraíodh na haonaid:
# metric", not "socraithe go metric".  A count takes the noun's form for
# the number (cache_exists_one … _many).
CLI = {
    "or_two": "{first} nó {last}",
    "or_more": "{rest} nó {last}",

    "usage_description": ("linecast {version} — an aimsir, solas na gréine, an ghealach, an "
                          "spéir, taoidí, radar agus léarscáileanna don teirminéal"),
    "section_commands": "orduithe",
    "section_settings": "socruithe (rith leis féin chun é a thaispeáint, tabhair luach chun é a shocrú)",
    "section_housekeeping": "cothabháil",
    "usage_epilog": ("Le haghaidh rith amháin, seasann rogha in áit socraithe: --location "
                     "\"Gaillimh\" nó 41.88,-87.63, --lang fr, --imperial, --24h. Rith ordú ar bith "
                     "le --help chun a roghanna a fheiceáil."),
    "moon_tonight": "{icon} {name}, {percent} soilsithe",
    "blurb_weather": "Aimsir anois, teocht an lae, réamhaisnéis agus rabhaidh",
    "blurb_sunshine": "Stua na gréine ó bhreacadh go clapsholas, nó an bhliain",
    "blurb_moon": "An ghealach anocht, a héirí is a luí, féilire míosa",
    "blurb_sky": "Réaltaí, pláinéid agus Bealach na Bó Finne os do chionn",
    "blurb_tides": "Cairt taoide ón stáisiún is gaire, nó samhail dhomhanda",
    "blurb_radar": "Radar aimsire ar léarscáil, uair siar is uair chun cinn",
    "blurb_maps": "Léarscáileanna sráide, tír-raon scáthaithe agus bealaí",
    "blurb_link": "Orduithe gearra (weather, moon, …) le hais linecast",
    "blurb_doctor": "Comhaid, teirminéal agus soláthraithe a fhreagraíonn",
    "blurb_completion": "Script chomhlánaithe: bash, zsh, fish nó nushell",
    "blurb_location": "Suíomh seasta, seachas an ceann ó do sheoladh IP",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: aonad luas na gaoithe, beag beann ar na haonaid eile",
    "blurb_clock": "Clog 12 uair nó 24 uair",
    "blurb_week": "{choices}: tús na seachtaine in amharc míosa na gealaí",
    "blurb_dewpoint": ("{choices}: an drúchtphointe ina líne fhann taobh thiar de chuar na "
                       "teochta in aghaidh na huaire"),
    "blurb_dates": "{choices}, chun dátaí a scríobh (solar-hijri sa Pheirsis)",
    "blurb_digits": "latin (0-9) nó native, chun uimhreacha a scríobh (native, ۰-۹, sa Pheirsis)",
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: an féilire traidisiúnta in amharc na gealaí",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong, agus seacht gcinn déag eile, nó "
                      "none: cé leis na réaltbhuíonta a tharraingíonn sky"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili, nó none: na "
                    "huaireanta a léann sunshine an lá iontu"),

    "argparse_usage": "úsáid: ",
    "argparse_options": "roghanna",
    "argparse_positionals": "argóintí suímh",
    "argparse_error": "{prog}: earráid: {message}",

    "help_flag": "taispeáin an chabhair seo agus scoir",
    "version_flag": "taispeáin eolas faoin leagan agus scoir",
    "debug_flag": "taispeáin eolas diagnóiseach ar stderr",

    "view_epilog": "In amharc beo, brúigh ? le haghaidh na n-eochracha; dúnann Esc an chabhair.",
    "group_units_clock_language": "aonaid, clog agus teanga",
    "group_units_language": "aonaid agus teanga",
    "group_clock_language": "clog agus teanga",
    "group_language": "teanga",
    "group_icons_colors": "deilbhíní agus dathanna",
    "group_output": "aschur",
    "group_other": "eile",

    "location_help": "suíomh mar 'lat,lng' nó ainm áite",
    "celsius_help": "teochtaí i gcéimeanna Celsius, beag beann ar na haonaid eile",
    "fahrenheit_help": "teochtaí i gcéimeanna Fahrenheit, beag beann ar na haonaid eile",
    "kn_knots": "kn (muirmhílte san uair)",
    "wind_units_help": ("{choices}\nLuas na gaoithe san aonad seo, beag beann ar na haonaid eile. "
                        "Réamhshocrú: mph le haonaid impiriúla; le haonaid mhéadracha, m/s sna "
                        "teangacha a úsáideann a réamhaisnéisí é, km/h sna cinn eile; sábhálann "
                        "'linecast wind' ceann acu"),
    "clock_24_help": "clog 24 uair",
    "clock_12_help": "clog 12 uair",
    "lang_help": ("{codes}; nó leagan réigiúnach: {variants}\nAn teanga a labhraíonn linecast. "
                  "Réamhshocrú: teanga an teirminéil; sábhálann 'linecast language' ceann acu"),
    "icons_help": ("glifeanna Nerd Font, emoji caighdeánacha nó Unicode simplí. Réamhshocrú: "
                   "an rud is féidir leis an teirminéal a thaispeáint; sábhálann 'linecast icons' "
                   "ceann acu"),
    "classic_colors_help": "pailéad seasta, in áit pailéid a mheaitseálann dathanna an teirminéil",
    "print_help": "priontáil uair amháin, in áit an amhairc bheo",
    "width_help": ("leithead i gcealla nó mar chéatadán den teirminéal, m.sh. 80 nó 50% (cuireann sé "
                   "--print i bhfeidhm)"),
    "height_help": ("airde i gcealla nó mar chéatadán den teirminéal, m.sh. 24 nó 50% (cuireann sé "
                    "--print i bhfeidhm)"),
    "oneline_help": "líne amháin, le haghaidh barra stádais nó leide",
    "prose_help": "priontáil an réamhaisnéis i bprós; i ndiaidh --oneline má úsáidtear le chéile iad",
    "json_help": "aschur JSON inléite ag meaisín (cuireann sé --print i bhfeidhm)",
    "search_help": "cuardaigh suíomh agus scoir",

    "zoom_invalid": "bhíothas ag súil le céimeanna os cionn 0, ach fuarthas {value}",
    "dimension_invalid": "bhíothas ag súil le líon dearfach ceall nó le céatadán (0 < % <= 100)",
    "wind_units_invalid": "bhíothas ag súil le {choices}, ach fuarthas {value}",
    "flags_together": "ní féidir {first} a úsáid in éineacht le {second}",
    "size_flags_together": ("socraíonn --width agus --height méid amhairc; ní féidir iad a úsáid "
                            "le {flags}"),
    "view_flag_refused_today": ("níl aschur {mode} ag {flag} (amharc is ea {flag}; déanann {mode} "
                                "cur síos ar an lá inniu)"),
    "view_flag_refused_now": ("níl aschur {mode} ag {flag} (amharc is ea {flag}; déanann {mode} "
                              "cur síos ar an nóiméad seo)"),

    "weather_metric_help": "aonaid mhéadracha: celsius, km/h (m/s sna teangacha a úsáideann é), mm",
    "weather_imperial_help": "aonaid impiriúla: fahrenheit, mph, orlaí",
    "weather_temp_range_help": ("scála graf na teochta: gnáthbhliain anseo (climate), an "
                                "réamhaisnéis seo amháin (forecast), nó -40 go 50°C (world). "
                                "Réamhshocrú: auto, is é sin climate nuair atá an fhuinneog ard go "
                                "leor"),
    "weather_no_shading_help": "gan scáthú lae agus oíche taobh thiar den ghraf in aghaidh na huaire",
    "weather_dewpoint_help": ("an drúchtphointe ina líne fhann taobh thiar de chuar na teochta in "
                              "aghaidh na huaire"),
    "weather_year_help": ("oscail ar amharc na bliana: uasteochtaí, íosteochtaí agus frasaíocht i "
                          "gcomparáid leis na deich mbliana seo caite (téann v trí réamhaisnéis / "
                          "mí / bliain)"),
    "weather_month_help": ("oscail ar theochtaí na míosa seo in aghaidh na huaire (brabhsálann na "
                           "saigheada na míonna; athraíonn m idir teocht / difríocht)"),
    "weather_month_departure_help": ("oscail ar dhifríochtaí na míosa seo ón meán deich mbliana in "
                                     "aghaidh na huaire"),

    "tides_metric_help": "airdí i méadair",
    "tides_imperial_help": "airdí i dtroithe",
    "tides_location_help": ("aimsigh an stáisiún is gaire do 'lat,lng' nó d'ainm áite in áit do "
                            "shuímh féin"),
    "tides_station_help": "ID nó ainm an stáisiúin (soláthraí ar bith)",
    "tides_search_help": "cuardaigh stáisiún agus scoir; gan téarma cuardaigh, is ionann é agus --nearby",
    "tides_nearby_help": "liostaigh na stáisiúin taoide is gaire agus scoir",
    "tides_month_help": ("oscail ar amharc na míosa: ró do thaoidí gach lae (téann v trí na "
                         "hamhairc)"),
    "tides_year_help": ("oscail ar amharc na bliana: raonta laethúla tuartha agus foircinn "
                        "tomhaiste, mar a bhfuil siad ar fáil; tá foinse le tuar ar feadh na "
                        "bliana ag teastáil"),
    "tides_makeup_help": ("oscail ar an amharc comhdhéanaimh: an rud a ghluaiseann an taoide, a "
                          "cúiseanna ar feadh na míosa, na bliana agus timthriall fada na Gealaí; "
                          "tá foinse le tuar ar feadh na bliana ag teastáil"),

    "sunshine_no_text_help": "folaigh an téacs tacaíochta, ach coinnigh an suíomh agus an clog (scoránaíonn t é)",
    "sunshine_year_help": ("oscail ar amharc na bliana: gach lá den bhliain ina cholún de spéir lae "
                           "agus oíche (athraíonn v idir na hamhairc)"),
    "sunshine_dst_help": ("in amharc na bliana, taispeáin athruithe an chloig mar chéimeanna, gach "
                          "lá ina fhritháireamh UTC féin (réamhshocrú: fritháireamh an lae inniu ar "
                          "feadh na bliana)"),
    "sunshine_hours_help": ("{choices}\nLéitear an lá in uaireanta traidisiúin. Tá amanna urnaí "
                            "de réir gnáis nó scoile ar leith, mar islamic-mwl, liostaithe in "
                            "'linecast hours --help'. Réamhshocrú: uaireanta do theanga féin, más "
                            "ann dóibh; sábhálann 'linecast hours' ceann acu"),

    "moon_no_text_help": "folaigh téacs an amhairc diosca (scoránaíonn t é; ní athraítear an féilire)",
    "moon_month_help": ("oscail ar amharc na míosa: féilire de chéimeanna na gealaí sa mhí (athraíonn "
                        "v idir na hamhairc)"),
    "moon_calendar_help": ("{choices}\nCuirtear féilire traidisiúnta agus a fhéilte leis, nó an "
                           "Old Farmer's Almanac. Réamhshocrú: féilire do theanga féin, más ann dó; "
                           "sábhálann 'linecast calendar' ceann acu"),
    "moon_week_start_help": ("an lá a dtosaíonn seachtain amharc na míosa air. Réamhshocrú: an lá "
                             "a úsáideann féilirí do thíre; sábhálann 'linecast week' ceann acu"),

    "sky_facing_help": ("an treo le féachaint: pointe compáis (N, NE, E, …) nó treo-uillinn i "
                        "gcéimeanna (réamhshocrú: an Ghealach má tá sí in airde, nó pláinéad geal, "
                        "nó an deisceart)"),
    "sky_at_help": ("oscail ar rud sa spéir de réir ainm nó ID catalóige (Vega, Iúpatar, Orion, "
                    "M31), zúmáilte chun é a fhrámú"),
    "sky_fov_help": ("cé mhéad céim den spéir trasna an scáileáin, 6 go 236 (réamhshocrú 110; "
                     "zúmáil beo le + agus -)"),
    "sky_culture_help": ("{choices}\nTarraingítear réaltbhuíonta agus ainmneacha réaltaí "
                         "traidisiúin eile in áit cinn an IAU; téann c tríothu beo. "
                         "Réamhshocrú: spéir do theanga féin, más ann di; sábhálann 'linecast "
                         "culture' ceann acu"),

    "radar_metric_help": "aonaid mhéadracha: celsius, km/h (m/s sna teangacha a úsáideann é), ciliméadair",
    "radar_imperial_help": "aonaid impiriúla: fahrenheit, mph, mílte",
    "radar_zoom_help": "céimeanna domhanleithid ó bharr go bun (réamhshocrú 6)",
    "radar_theme_help": ("{choices}\nAn scála dathanna don bháisteach agus don tsneachta; roghnaíonn t "
                         "ceann beo. Réamhshocrú: terminal, scála a rinneadh as pailéad do "
                         "theirminéil féin"),
    "radar_layer_help": ("{choices}\nAn rud a thaispeánann an léarscáil: báisteach agus sneachta ón "
                         "radar, nó mósáic satailíte de na scamaill in aghaidh na huaire; athraíonn "
                         "S eatarthu beo. Réamhshocrú: radar"),
    "radar_layers_help": ("{choices}\nCurtha leis: an teocht mar imir agus an ghaoth mar shaigheada; "
                          "scoránaíonn 1 agus 2 iad beo. Réamhshocrú: gan ceachtar acu"),
    "radar_source_help": ("librewxr, rainviewer nó iem (NEXRAD, SAM amháin): foinse amháin do na "
                          "frámaí, in áit na foinse a roghnaíodh don áit, chun an rud a thaispeánann "
                          "gach ceann a chur i gcomparáid"),

    "maps_metric_help": "aonaid mhéadracha: ciliméadair agus méadair",
    "maps_imperial_help": "aonaid impiriúla: mílte agus troithe",
    "maps_no_text_help": "folaigh an ceanntásc agus an buntásc (scoránaíonn t iad; rialaíonn f na lipéid)",
    "maps_zoom_help": ("céimeanna domhanleithid ó bharr go bun (réamhshocrú 0.05 san amharc "
                       "sráide, 4 sa tír-raon)"),
    "maps_view_help": ("léarscáil sráide, faoiseamh tír-raoin, nó now: cruinne an tír-raoin le "
                       "solas an lae agus scamaill, ag casadh go mall gan téacs ná lipéid "
                       "(scoránaíonn t, f, spás iad). Réamhshocrú: street"),
    "maps_to_help": "bealach chuig áit nó 'lat,lng' ón bpointe tosaigh",
    "maps_from_help": "bealach ó áit nó 'lat,lng' (réamhshocrú: do shuíomh)",
    "maps_profile_help": "{choices}: conas an bealach a thaisteal (réamhshocrú car)",

    "completion_description": ("Priontáil script chomhlánaithe don bhlaosc, a chuimsíonn gach ordú, "
                               "gach rogha agus na hainmneacha gearra"),
    "completion_epilog": ("Bash agus zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: sábháil an script faoi "
                          "~/.config/nushell/completions agus lódáil ó config.nu é le `use`; "
                          "cuimsíonn an script na hainmneacha gearra a bheidh déanta ag `linecast link` "
                          "faoin am sin."),
    "completion_shell_help": "bash, zsh, fish nó nu (nushell)",
    "completion_unknown_shell": "linecast completion: blaosc anaithnid '{shell}'",
    "completion_shells": "Bhíothas ag súil le ceann díobh seo: {shells}",

    "link_description": "Déan (nó bain) na horduithe gearra mar naisc le linecast",
    "link_dir_help": "cá gcuirfear na naisc (réamhshocrú: le hais linecast)",
    "link_remove_help": "bain na naisc a rinne an t-ordú seo",
    # "I" would eclipse a path that began with a letter; the directory
    # follows its noun instead
    "link_in": "sa chomhadlann {directory}:",
    "link_linked": "{name}: nasctha le linecast",
    "link_copied": "{name}: cóipeáilte ó linecast",
    "link_kept": "nasctha cheana: {names}",
    "link_refused": ("{name}: tá rud éigin eile suiteáilte anseo, fágadh mar atá é (úsáid alias "
                     "{name}='linecast {name}' ina ionad)"),
    "link_not_on_path": "Níl {directory} ar do PATH.",
    "link_removed": "bainte: {names}",
    "link_none_removed": "faic le baint",
    "link_not_ours": "{name}: ní nasc le linecast é, fágadh mar atá é",
    "link_no_binary": ("Tá an clár linecast suiteáilte ag teastáil ó linecast link; rith mar "
                       "`linecast link` é, ní trí python -m."),
    "link_not_a_directory": "Ní comhadlann é {directory}.",
    "link_cannot_write": ("Ní féidir scríobh sa chomhadlann {directory}: {reason}. Cuireann --dir "
                          "na naisc i gcomhadlann de do chuid féin ar do PATH, mar ~/.local/bin."),

    "unknown_command": "linecast: ordú anaithnid '{command}'",
    "did_you_mean": "An raibh '{command}' i gceist agat?",
    "run_help": "Rith 'linecast --help' le haghaidh úsáide.",
    "place_not_found": "Níl suíomh ar bith a mheaitseálann \"{query}\".",
    "place_off_planet": ("Níl \"{query}\" ar an bpláinéad: téann domhanleithead ó -90 go 90, agus "
                         "domhanfhad ó -180 go 180."),
    "search_failed": "Theip ar an gcuardach: {error}",
    "location_unknown": "Níorbh fhéidir an suíomh a aimsiú.",
    "weather_unavailable": "Níorbh fhéidir sonraí aimsire a fháil.",
    "search_usage_flag": "Úsáid: {prog} --location LAT,LNG",
    "search_usage_or": "   nó: linecast location set LAT,LNG",
    "search_usage": "Úsáid: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: próifíl neamhbhailí '{profile}' — roghnaigh {choices}",
    "maps_geocoder_unreachable": "maps: níorbh fhéidir seirbhís gheochódaithe a shroicheadh do {flag}",
    "radar_unknown_theme": "Téama radair anaithnid \"{theme}\". Téamaí: {themes}.",
    "radar_unknown_layers": "Sraith radair anaithnid in \"{layers}\". Sraitheanna: temp, wind.",
    "radar_unknown_layer": "Sraith radair anaithnid. Sraitheanna: radar, satellite.",
    "radar_unknown_source": "Foinse radair anaithnid. Foinsí: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "ní treo é: {text}",
    "sky_not_found": "níl rud ar bith sa spéir darb ainm {name}",
    # {near} after a colon, where it keeps its own form
    "sky_not_found_near": "níl rud ar bith sa spéir darb ainm {name}; an é seo a bhí i gceist: {near}?",
    "tides_no_station_matching": ("Níl stáisiún ar bith a mheaitseálann \"{query}\". Bain triail as "
                                  "`linecast tides --nearby` chun na stáisiúin is gaire a liostú."),
    "tides_location_unknown": "Níorbh fhéidir an suíomh a aimsiú chun stáisiún taoide a lorg.",
    # Muirmhíle, the nautical mile; the noun stays singular after a number
    "tides_no_station": ("Níl stáisiún taoide laistigh de 100 muirmhíle, agus níl an tsamhail "
                         "taoide dhomhanda ag clúdach na háite seo (intíre?)."),
    "tides_no_station_try": ("Bain triail as `linecast tides --nearby` chun na stáisiúin is gaire a "
                             "liostú, nó as `linecast tides --station <id nó ainm>`."),
    "tides_tidecheck_hint": ("Le haghaidh tuilleadh stáisiún, socraigh LINECAST_TIDECHECK_KEY (saor "
                             "in aisce ag tidecheck.com)."),
    "tides_view_unavailable": ("Níl {flag} ar fáil ag an stáisiún seo ({station}): níl tuar ar "
                               "feadh na bliana ag an bhfoinse seo; bain triail as --month"),
    "tides_nearest": "Na stáisiúin taoide is gaire:",
    "tides_more_stations": "... agus {n} eile",
    "tides_station_hint": "Úsáid `linecast tides --station <id nó ainm>` chun ceann a fheiceáil.",
    "unit_km": "km",
    "unit_mi": "míle",
    # The noun after the limit is singular, as after any number: "50
    # iarratas"; seven to ten eclipse it, "7 n-iarratas"
    "tidecheck_used": "TideCheck: {used} as {limit} iarratas saor in aisce úsáidte inniu (UTC)",
    "tidecheck_spent": ("TideCheck: na {limit} iarratas saor in aisce go léir úsáidte inniu (UTC); "
                        "torthaí ón taisce amháin go dtí go n-athshocraítear é"),
    "tidecheck_sent": "TideCheck: {used} iarratas seolta inniu (UTC)",
    "tidecheck_sent_many": "TideCheck: {used} n-iarratas seolta inniu (UTC)",

    "doctor_description": ("Taispeáin cá gcoinníonn linecast a chomhaid, a bhfeiceann sé den "
                           "teirminéal, agus na soláthraithe a fhreagraíonn"),
    "doctor_offline_help": "ná tástáil na soláthraithe",
    "doctor_json_help": "an tuairisc chéanna mar réad JSON amháin, le haghaidh tuairiscí fabhtanna",

    "setting_fixed": "seasta",
    "setting_overridden": "Tá {source} ag sárú an tsocraithe shábháilte ({saved}).",
    "setting_run_to_fix": "Rith {commands} chun é a shocrú go buan.",
    "setting_run_to_fix_one": "Rith {commands} chun ceann a shocrú go buan.",
    "setting_run_auto_default": "Rith '{command}' chun filleadh ar an réamhshocrú.",
    "setting_run_auto_again": "Rith '{command}' chun an teanga a leanúint arís.",
    "setting_run_auto_instead": "Rith '{command}' chun an teanga a leanúint ina ionad.",
    # The command's name in apposition to "an ordaithe", where it stands
    # as typed
    "setting_help_show": "taispeáin socrú reatha an ordaithe {name} (réamhshocrú)",
    "setting_help_auto_language": "glan an socrú sábháilte agus lean an teanga",
    "config_unsaved": "Níorbh fhéidir na socruithe a shábháil ({path}): {reason}",
    "config_unreadable": ("níorbh fhéidir an comhad a léamh ({error}); deisigh nó scrios é, agus "
                          "bain triail eile as"),
    "config_not_object": ("níl réad JSON sa chomhad; deisigh nó scrios é, agus bain triail eile "
                          "as"),

    "location_description": "Taispeáin nó socraigh suíomh seasta a sháraíonn geoshuíomh IP",
    "location_help_set": "sábháil suíomh seasta",
    "location_help_place": "ainm áite nó 'lat,lng'",
    "location_help_auto": "glan an suíomh seasta agus úsáid geoshuíomh IP",
    "location_help_search": "liostaigh áiteanna a mheaitseálann téarma cuardaigh",
    "location_help_query": "cuid d'ainm áite",
    "location_auto_tag": "auto (geoshuíomh IP)",
    "location_run_auto": "Rith 'linecast location auto' chun filleadh ar gheoshuíomh IP.",
    "location_set": "Socraíodh an suíomh: {label} ({latlng})",
    "location_auto": "Socraíodh an suíomh: auto (geoshuíomh IP)",

    "language_description": "Taispeáin nó socraigh an teanga a labhraíonn linecast",
    "language_help_action": ("taispeáin an teanga reatha (réamhshocrú), sábháil cód teanga, nó "
                             "auto chun teanga an teirminéil a leanúint"),
    "language_epilog": ("Teangacha: {codes}; na leaganacha réigiúnacha {variants}. Oibríonn ainm "
                        "logchaighdeáin freisin (is ionann zh-TW agus zh-Hant, pt_BR agus pt), agus "
                        "coinnítear cód eile dhá litir do na soláthraithe a fhoilsíonn sa teanga "
                        "sin (rabhaidh na hIndia, mar shampla) agus an chuid eile i mBéarla."),
    "language_invalid": "Ní cód teanga é '{value}'; roghnaigh as {codes}",
    "language_unspoken": "ní teanga de chuid linecast í, mar sin Béarla ach amháin mar a bhfuil sí ag soláthraí",
    "language_default": "réamhshocrú",
    "language_pick": "Rith 'linecast language <code>' chun ceann díobh seo a roghnú:",
    "language_variants": "nó leagan réigiúnach:",
    "language_run_auto": "Rith 'linecast language auto' chun teanga an teirminéil a leanúint.",
    "language_set": "Socraíodh an teanga: {code} ({name})",
    "language_auto_locale": "Socraíodh an teanga: auto ({code} {name}, ó {source})",
    "language_auto_english": "Socraíodh an teanga: auto (Béarla)",

    "units_description": "Taispeáin nó socraigh na haonaid tomhais is fearr leat",
    "units_help_metric": "celsius, km/h (m/s i dteangacha áirithe), mm, agus méadair i ngach áit",
    "units_help_imperial": "fahrenheit, mph, orlaí, agus troithe i ngach áit",
    "units_help_auto": "glan na haonaid shábháilte agus úsáid aonaid do thíre",
    "units_auto_unknown": "auto: tír anaithnid, mar sin méadrach",
    "units_set_metric": "Socraíodh na haonaid: méadrach (celsius, km/h nó m/s, mm, méadair)",
    "units_set_imperial": "Socraíodh na haonaid: impiriúil (fahrenheit, mph, orlaí, troithe)",
    "units_auto": "Socraíodh na haonaid: auto (méadrach; impiriúil i SAM)",

    "wind_description": "Taispeáin nó socraigh aonad luas na gaoithe sna horduithe weather agus radar",
    "wind_help_kmh": "ciliméadair san uair, beag beann ar na haonaid eile",
    "wind_help_ms": "méadair sa soicind, beag beann ar na haonaid eile",
    "wind_help_mph": "mílte san uair, beag beann ar na haonaid eile",
    "wind_help_kn": "muirmhílte san uair, beag beann ar na haonaid eile",
    "wind_help_auto": "glan aonad sábháilte na gaoithe agus lean na haonaid agus an teanga",
    "wind_auto_tag": "auto: aonaid {units}, {code}",
    "wind_set": "Socraíodh luas na gaoithe: {unit}",
    "wind_auto": "Socraíodh luas na gaoithe: auto (leanann sé na haonaid agus an teanga)",

    "clock_description": "Taispeáin nó socraigh stíl an chloig is fearr leat (12 uair nó 24 uair)",
    "clock_help_12": "clog 12 uair i ngach áit",
    "clock_help_24": "clog 24 uair i ngach áit",
    "clock_help_auto": "glan an clog sábháilte agus úsáid clog do thíre",
    "clock_value": "{n} uair",
    "clock_auto_unknown": "auto: tír anaithnid, mar sin 24 uair",
    "clock_set": "Socraíodh an clog: {n} uair",
    "clock_auto": "Socraíodh an clog: auto (leanann sé an tír)",

    "week_description": "Taispeáin nó socraigh an lá a dtosaíonn an tseachtain air in amharc míosa na gealaí",
    "week_help_monday": "tosaigh an tseachtain Dé Luain i ngach áit",
    "week_help_sunday": "tosaigh an tseachtain Dé Domhnaigh i ngach áit",
    "week_help_saturday": "tosaigh an tseachtain Dé Sathairn i ngach áit",
    "week_help_auto": "glan an tseachtain shábháilte agus úsáid seachtain do thíre",
    "week_auto_unknown": "auto: tír anaithnid, mar sin monday",
    "week_set": "Socraíodh tús na seachtaine: {week}",
    "week_auto": "Socraíodh an tseachtain: auto (leanann sí an tír)",

    "dewpoint_description": ("Taispeáin nó socraigh líne an drúchtphointe ar an ngraf in aghaidh "
                             "na huaire"),
    "dewpoint_help_off": "gan líne drúchtphointe ar an ngraf in aghaidh na huaire",
    "dewpoint_help_on": ("an drúchtphointe ina líne fhann taobh thiar de chuar na teochta in "
                         "aghaidh na huaire"),
    "dewpoint_help_auto": "glan an socrú sábháilte (off an réamhshocrú)",
    "dewpoint_set": "Socraíodh líne an drúchtphointe: {value}",
    "dewpoint_auto": "Socraíodh líne an drúchtphointe: auto (off an réamhshocrú)",

    "dates_description": "Taispeáin nó socraigh an féilire a scríobhtar dátaí ann",
    "dates_help_gregorian": "dátaí Gréagóracha i ngach teanga",
    "dates_help_solar_hijri": "dátaí an fhéilire Hijri gréine, féilire sibhialta na hIaráine, i ngach teanga",
    "dates_auto_tag": "auto: solar-hijri le --lang fa, gregorian i gcásanna eile",
    "dates_set": "Socraíodh féilire na ndátaí i ngach teanga: {choice}",
    "dates_auto": "Socraíodh na dátaí: auto (solar-hijri le --lang fa, gregorian i gcásanna eile)",

    "digits_description": "Taispeáin nó socraigh na digití a scríobhtar uimhreacha iontu",
    "digits_help_latin": "0-9 i ngach teanga",
    "digits_help_native": ("digití na teanga féin (۰-۹ na Peirsise sa Pheirsis); ní athraítear "
                           "teangacha nach bhfuil digití dá gcuid féin acu"),
    "digits_auto_tag": "auto: digití na teanga féin mar a bhfuil siad aici, 0-9 i gcásanna eile",
    "digits_set_latin": "Socraíodh na digití: 0-9 i ngach teanga",
    "digits_set_native": "Socraíodh na digití: digití gach teanga féin, mar a bhfuil siad aici",
    "digits_auto": ("Socraíodh na digití: auto (digití na teanga féin mar a bhfuil siad aici, 0-9 i "
                    "gcásanna eile)"),

    "icons_description": "Taispeáin nó socraigh an tacar deilbhíní is fearr leat",
    "icons_help_nerd": "glifeanna Nerd Font i ngach áit (caithfidh do chlófhoireann a bheith ina Nerd Font)",
    "icons_help_emoji": "emoji caighdeánacha i ngach áit",
    "icons_help_plain": "Unicode simplí i ngach áit",
    "icons_help_auto": "glan na deilbhíní sábháilte agus aimsigh ón teirminéal iad",
    "icons_detected": "Aimsithe ón teirminéal; bíonn aschur trí phíopa simplí i gcónaí.",
    "icons_set_nerd": "Socraíodh na deilbhíní: nerd (glifeanna Nerd Font)",
    "icons_set_emoji": "Socraíodh na deilbhíní: emoji (emoji caighdeánacha)",
    "icons_set_plain": "Socraíodh na deilbhíní: plain (Unicode simplí)",
    "icons_auto": "Socraíodh na deilbhíní: auto (aimsithe ón teirminéal)",

    # The places follow "os cionn", which takes the genitive; their names
    # stand in brackets instead
    "calendar_description": "Taispeáin nó socraigh an féilire traidisiúnta in amharc na gealaí",
    "calendar_help_chinese": "农历 — míonna ón nuaré ag UTC+8",
    "calendar_help_japanese": "旧暦 — na rialacha céanna ag UTC+9",
    "calendar_help_korean": "음력 — na rialacha céanna ag UTC+9",
    "calendar_help_vietnamese": "âm lịch — na rialacha céanna ag UTC+7",
    "calendar_help_thai": "จันทรคติไทย — áireamh Suriyayart, le วันพระ agus féilte",
    "calendar_help_hawaiian": ("Kaulana Mahina — oícheanta comhairthe ón gcéad chorrán infheicthe "
                               "(Hawaiʻi)"),
    "calendar_help_samoan": ("American Samoa — oícheanta comhairthe ón gcéad chorrán infheicthe "
                             "(Pago Pago)"),
    "calendar_help_chamorro": "Guam — oícheanta comhairthe ón gcéad chorrán infheicthe (Hagåtña)",
    "calendar_help_refaluwasch": ("CNMI — na hoícheanta céanna, na hainmneacha CHamoru agus "
                                  "Refaluwasch le chéile"),
    "calendar_help_islamic": ("Umm al-Qura — an dáta Hijri de réir rialach sibhialta na hAraibe "
                              "Sádaí, le Ramadan, Eid al-Fitr, Eid al-Adha agus na féilte eile"),
    "calendar_help_hebrew": ("An féilire Eabhrach — an dáta de réir an fhéilire sheasta, le Rosh "
                             "Hashanah, Cáisc na nGiúdach agus na laethanta saoire eile"),
    "calendar_help_icelandic": ("Misseristal — seachtainí samhraidh agus geimhridh i seanfhéilire "
                                "na hÍoslainne, na míonna, Harpa–Einmánuður, agus na laethanta "
                                "agus na gealacha ainmnithe"),
    "calendar_help_almanac": ("Old Farmer's Almanac — garraíodóireacht de réir na gealaí agus "
                              "tréimhsí solúnacha"),
    "calendar_help_none": "gan línte féilire, cibé teanga atá ann",
    "calendar_help_auto": "glan an féilire sábháilte agus lean an teanga",
    "calendar_natural": ("chinese le --lang zh, japanese le ja, korean le ko, vietnamese le vi, "
                         "thai le th, islamic le fa nó ar, hebrew le he, icelandic le is; none i "
                         "gcásanna eile"),
    "calendar_set_none": "Múchadh an féilire; ní choinníonn painéal na gealaí ach línte na céime",
    "calendar_set_lunisolar": ("Socraíodh an féilire: {choice} — taispeánann an ghealach a dáta "
                               "gealaí, an téarma gréine agus an chéad fhéile eile i ngach teanga"),
    "calendar_set_hawaiian": ("Socraíodh an féilire: {choice} — ainmníonn an ghealach gach oíche i "
                              "ngach teanga: an pō mahina, an anahulu agus an chomhairle"),
    "calendar_set_samoan": ("Socraíodh an féilire: {choice} — ainmníonn an ghealach gach oíche de "
                            "réir féilire gealaí American Samoa (Masina Fou–Masina Maunā) i ngach "
                            "teanga"),
    "calendar_set_chamorro": ("Socraíodh an féilire: {choice} — ainmníonn an ghealach gach oíche de "
                              "réir féilire gealaí Guam (Sinahen Håcha–Sinahi) i ngach teanga"),
    "calendar_set_refaluwasch": ("Socraíodh an féilire: {choice} — ainmníonn an ghealach gach oíche "
                                 "de réir féilire gealaí CNMI, an t-ainm CHamoru agus an t-ainm "
                                 "Refaluwasch lena thaobh, i ngach teanga"),
    "calendar_set_islamic": ("Socraíodh an féilire: {choice} — taispeánann an ghealach an dáta Hijri "
                             "de réir féilire Umm al-Qura, an chéad mhí eile agus an chéad fhéile "
                             "eile i ngach teanga"),
    "calendar_set_hebrew": ("Socraíodh an féilire: {choice} — taispeánann an ghealach an dáta "
                            "Eabhrach, an chéad mhí eile agus an chéad lá saoire eile i ngach "
                            "teanga"),
    "calendar_set_icelandic": ("Socraíodh an féilire: {choice} — taispeánann an ghealach seachtain an "
                               "tsamhraidh nó an gheimhridh, an mhí, agus na laethanta agus na gealacha "
                               "ainmnithe i seanfhéilire na hÍoslainne, i ngach teanga"),
    "calendar_set_thai": ("Socraíodh an féilire: {choice} — taispeánann an ghealach a dáta gealaí, "
                          "an chéad วันพระ eile agus an chéad fhéile eile i ngach teanga"),
    "calendar_set_almanac": ("Socraíodh an féilire: {choice} — taispeánann an ghealach riail "
                             "gharraíodóireachta an Old Farmer's Almanac agus tréimhsí solúnacha "
                             "an lae i ngach teanga"),
    "calendar_auto": ("Socraíodh an féilire: auto (chinese le --lang zh, japanese le ja, korean le "
                      "ko, vietnamese le vi, thai le th, islamic le fa nó ar, hebrew le he, "
                      "icelandic le is; none i gcásanna eile)"),

    "hours_description": "Taispeáin nó socraigh córas na n-uaireanta a léann sunshine an lá iontu",
    "hours_help_halachic": ("na zmanim de réir an Gr\"a: ó éirí go luí na gréine i ndá chuid déag, "
                            "le marcanna an lae"),
    "hours_help_halachic_mga": ("na zmanim de réir an Magen Avraham: ón alot go dtí an tzeit, 72 "
                                "nóiméad ar gach taobh"),
    "hours_help_roman": "dhá horae déag sa lá, ceithre vigiliae san oíche",
    "hours_help_japanese": "不定時法 — sé koku lae agus sé koku oíche, de réir clog Edo",
    "hours_help_islamic": ("amanna urnaí, Fajr go Isha, de réir gnás na tíre, agus an troscadh i "
                           "rith Ramadan"),
    "hours_help_islamic_hanafi": "mar an gcéanna, le hAsr Hanafi",
    "hours_help_islamic_shafii": "mar an gcéanna, le hAsr Shafi'i",
    "hours_help_method": "gnás: {name}",
    "hours_help_swahili": "am Svahaílis: saa 1 asubuhi ag a seacht ar maidin, saa 1 usiku ag a seacht tráthnóna",
    "hours_help_none": "gan uaireanta, cibé teanga atá ann",
    "hours_help_auto": "glan na huaireanta sábháilte agus lean an teanga",
    "hours_natural": "swahili le --lang sw, none i gcásanna eile",
    "hours_run_to_choose": "Rith {commands} chun an lá a léamh i gceann acu.",
    "hours_run_auto": "Rith '{command}' chun an socrú a ghlanadh.",
    "hours_set_none": "Múchadh na huaireanta; coinníonn sunshine an clog sibhialta",
    "hours_set_halachic": ("Socraíodh na huaireanta: {choice} — léann sunshine an lá sna zmanim de "
                           "réir an Gr\"a: dhá uair déag ó éirí go luí na gréine, agus marcanna an "
                           "lae ón alot go dtí an tzeit"),
    "hours_set_halachic_mga": ("Socraíodh na huaireanta: {choice} — léann sunshine an lá sna zmanim "
                               "de réir an Magen Avraham: dhá uair déag ón alot go dtí an tzeit, 72 "
                               "nóiméad ar gach taobh den ghrian"),
    "hours_set_roman": ("Socraíodh na huaireanta: {choice} — léann sunshine an lá sna dhá horae "
                        "déag sa lá agus sna ceithre vigiliae san oíche"),
    "hours_set_japanese": ("Socraíodh na huaireanta: {choice} — léann sunshine an lá sna sé koku lae "
                           "agus oíche, 明六つ go 暮六つ, mar a bhuail cloig Edo iad"),
    "hours_set_islamic": ("Socraíodh na huaireanta: {choice} — léann sunshine an lá in amanna "
                          "urnaí, Fajr go Isha, de réir gnás na tíre, agus an troscadh i rith "
                          "Ramadan"),
    "hours_set_swahili": ("Socraíodh na huaireanta: {choice} — léann sunshine an lá in am "
                          "Svahaílis: dhá uair déag ó a sé ar maidin agus dhá uair déag ó a sé "
                          "tráthnóna, saa 1 asubuhi ag a seacht"),
    "hours_set_islamic_hanafi": ("Socraíodh na huaireanta: {choice} — léann sunshine an lá in "
                                 "amanna urnaí, le hAsr níos déanaí na scoile Hanafi"),
    "hours_set_islamic_shafii": ("Socraíodh na huaireanta: {choice} — léann sunshine an lá in "
                                 "amanna urnaí, le hAsr na scoile Shafi'i, cibé tír atá ann"),
    "hours_set_method": ("Socraíodh na huaireanta: {choice} — léann sunshine an lá in amanna urnaí "
                         "gnáis ar leith, cibé tír atá ann: {name}"),
    "hours_auto": "Socraíodh na huaireanta: auto (swahili le --lang sw, none i gcásanna eile)",

    "culture_description": ("Taispeáin nó socraigh an cultúr spéire a tharraingíonn an t-ordú sky: "
                            "cé leis na réaltbhuíonta agus na hainmneacha réaltaí a úsáideann sé"),
    "culture_help_none": "spéir an IAU, cibé teanga atá ann",
    "culture_help_auto": "glan an cultúr sábháilte agus lean an teanga",
    "culture_natural": "chinese le --lang zh; spéir an IAU i gcásanna eile",
    "culture_run_to_fix": ("Rith 'linecast culture NAME' chun ceann a shocrú go buan; liostaíonn "
                           "'linecast culture --help' iad."),
    "culture_set_none": "Múchadh an cultúr; coinníonn an spéir réaltbhuíonta agus ainmneacha an IAU",
    "culture_set": ("Socraíodh an cultúr: {choice} — tarraingíonn an spéir réaltbhuíonta agus "
                    "ainmneacha réaltaí an traidisiúin seo i ngach teanga: {title}"),
    "culture_auto": "Socraíodh an cultúr: auto (chinese le --lang zh; spéir an IAU i gcásanna eile)",
}


DOCTOR = {
    "paths": "conairí",
    "terminal": "teirminéal",
    "preferences": "sainroghanna",
    "environment": "timpeallacht",
    "providers": "soláthraithe",
    "version": "leagan",
    "platform": "ardán",
    "install": "suiteáil",
    "settings": "socruithe",
    "cache": "taisce",
    "map_tiles": "tíleanna léarscáile",
    "color": "dath",
    "size": "méid",
    "icons": "deilbhíní",
    "glyph_check": "seiceáil glifeanna",
    "glyph_width": "leithead glifeanna",
    "theme": "téama",
    "right_to_left": "deas go clé",
    "script_check": "seiceáil scripte",
    "units": "aonaid",
    "wind": "gaoth",
    "clock": "clog",
    "dewpoint": "drúchtphointe",
    "week": "seachtain",
    "dates": "dátaí",
    "digits": "digití",
    "location": "suíomh",
    "language": "teanga",
    "calendar": "féilire",
    "culture": "cultúr",
    "hours": "uaireanta",
    "install_temporary": "sealadach (get.sh); `pip install linecast` chun é a choinneáil",
    "settings_exists": "ann; {keys}",
    "settings_ignored": "{name} (rinneadh neamhaird de)",
    "settings_no_keys": "gan eochracha",
    "not_created": "gan cruthú fós",
    # "Comhad" after a count: lenited from 1 to 6, eclipsed from 7 to 10,
    # as it stands from 11, as the Irish GNOME catalogues write it
    "cache_exists": "ann; {count} comhad, {size}",
    "cache_exists_one": "ann; {count} chomhad, {size}",
    "cache_exists_two": "ann; {count} chomhad, {size}",
    "cache_exists_few": "ann; {count} chomhad, {size}",
    "cache_exists_many": "ann; {count} gcomhad, {size}",
    "more_than": "níos mó ná {count}",
    "cache_writable": "inscríofa",
    "cache_not_writable": "NÍL sé inscríofa ({reason})",
    "map_tiles_size": "{size} de sin (uasmhéid {cap}, glantar é nuair a thosaíonn maps)",
    "cache_legacy": ("an seansuíomh; glacann ~/Library/Caches/linecast a áit nuair a bhaintear an "
                     "ceann seo"),
    "size_unknown": "anaithnid (ní teirminéal é)",
    "unset": "gan socrú",
    "set": "socraithe",
    "not_tty": "ní tty é stdout",
    "theme_classic": "pailéad seasta (--classic-colors)",
    "theme_probed": "pailéad an teirminéil (fiosraithe)",
    "theme_not_tty": "pailéad seasta (gan fiosrú: ní tty é stdout)",
    "theme_no_answer": "pailéad seasta (níor fhreagair an teirminéal an fiosrú)",
    "theme_tmux": ("laistigh de {name}; tá tmux 3.6 nó níos nuaí ag teastáil chun pailéad an "
                   "teirminéil a chur ar aghaidh"),
    "icons_nerd": "nerd font (tá na glifeanna sa teirminéal seo)",
    "icons_emoji": ("emoji (teirminéal idirghníomhach; rith 'linecast icons nerd' más Nerd Font í "
                    "do chlófhoireann)"),
    "icons_plain_not_tty": "plain (ní tty é stdout)",
    "icons_plain_console": ("plain (ní fios an dtaispeánann an consól seo emoji; roghnaíonn "
                            "'linecast icons' tacar)"),
    "glyphs_measured": "freagraí an teirminéil seo féin",
    "glyphs_assumed": "glactha leis; níor fhreagair an teirminéal an fiosrú",
    "bidi_off": "gan ord (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("an teirminéal (LINECAST_BIDI=terminal) a chuireann gach píosa in ord "
                          "agus a nascann na litreacha, agus leagann linecast amach é"),
    "bidi_terminal_known": ("{terminal} a chuireann gach píosa in ord agus a nascann na litreacha, "
                            "agus leagann linecast amach é"),
    "bidi_misplaces": ("tarraingíonn {terminal} an méid a thagann i ndiaidh téacs ó dheas go clé "
                       "rófhada ar dheis, rud nach féidir le linecast a cheartú: don Pheirsis, don "
                       "Araibis nó don Eabhrais, úsáid teirminéal eile"),
    "bidi_reads_backwards": ("má léann an Pheirsis, an Araibis nó an Eabhrais droim ar ais, tá "
                             "rindreáil bidi an teirminéil féin múchta: socraigh LINECAST_BIDI=linecast"),
    "bidi_linecast": ("cuireann linecast na litreacha in ord agus nascann sé iad, agus iarrann sé "
                      "ar an teirminéal iad a tharraingt mar a seoladh iad"),
    "bidi_tmux": ("laistigh de tmux, ní shroicheann an t-iarratas an teirminéal seachtrach ach le "
                  "'set -g allow-passthrough on'"),
    "tides_units": "taoidí {units} ({source})",
    "location_auto": "auto (geoshuíomh IP)",
    "nothing_set": "faic socraithe",
    "providers_skipped": "ligeadh thart iad (--offline)",
}
