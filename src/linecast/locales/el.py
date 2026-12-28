"""Greek.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Ελληνικά"


SETTINGS = {
    "decimal": ",",
    "sentence_12h": True,
    "script": "GREEK",
    "numeric_month_axis": True,
}


DAY_NAMES = ["Δευ", "Τρί", "Τετ", "Πέμ", "Παρ", "Σάβ", "Κυρ"]


FULL_DAY_NAMES = ["Δευτέρα", "Τρίτη", "Τετάρτη", "Πέμπτη", "Παρασκευή", "Σάββατο", "Κυριακή"]


MONTHS = ["Ιαν", "Φεβ", "Μαρ", "Απρ", "Μαΐ", "Ιουν", "Ιουλ", "Αυγ", "Σεπ", "Οκτ", "Νοε", "Δεκ"]
FULL_MONTHS = ["Ιανουάριος", "Φεβρουάριος", "Μάρτιος", "Απρίλιος", "Μάιος", "Ιούνιος",
               "Ιούλιος", "Αύγουστος", "Σεπτέμβριος", "Οκτώβριος", "Νοέμβριος", "Δεκέμβριος"]


# The Greek Wikipedia's Ιρανικό ημερολόγιο gives the Solar Hijri months
# in Latin transliteration, with no Greek forms, so they stay as English
# writes them.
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


MOON_PHASES = ["Νέα Σελήνη", "Αύξων μηνίσκος", "Πρώτο τέταρτο", "Αύξουσα αμφίκυρτη", "Πανσέληνος", "Φθίνουσα αμφίκυρτη", "Τελευταίο τέταρτο", "Φθίνων μηνίσκος"]


HELP = {
    "settings": "ρυθμίσεις",
    "save_settings": "Αποθήκευση αλλαγών",
    "unsaved": "μη αποθηκευμένο",
    "saved": "αποθηκευμένο",
    "settings_saved": "Αποθηκεύτηκε ως προεπιλογή.",
    "hint_colors": "χρώματα",
    "hint_mode": "λειτουργία",
    "hint_view": "αλλαγή προβολής",
    "weather_views": "πρόγνωση / μήνας / έτος",
    "month_colors": "θερμοκρασία / απόκλιση από τον μέσο όρο",
    "history_refresh": "ανανέωση ωριαίου ιστορικού",
    "hint_help": "βοήθεια",
    "key_wheel": "ροδέλα",
    "key_space": "space",
    "key_hover": "κατάδειξη",
    "key_click": "κλικ",
    "key_drag": "σύρσιμο",
    "key_enter": "enter",
    "forecast": "περιήγηση στην πρόγνωση",
    "now": "επιστροφή στο τώρα",
    "alert": "ανάγνωση προειδοποίησης",
    "radar_hover": "ανάγνωση προειδοποιήσεων, θερμοκρασίας και ανέμου",
    "browser": "άνοιγμα προειδοποίησης στο πρόγραμμα περιήγησης",
    "refresh": "ανανέωση πρόγνωσης",
    "time30": "μετακίνηση κατά 30 λεπτά",
    "time15": "μετακίνηση κατά 15 λεπτά",
    "year": "προβολή ημέρας / έτους",
    "bar_colors": "χρώματα μπαρών",
    "sun_times": "ώρες ανατολής και δύσης του ήλιου",
    "turn_moon": "περιστροφή της Σελήνης",
    "hide_text": "απόκρυψη / εμφάνιση κειμένου",
    "calendar": "προβολή δίσκου / ημερολογίου",
    "months": "μετακίνηση κατά έναν μήνα",
    "years": "μετακίνηση κατά ένα έτος",
    "days": "μετακίνηση κατά μία ημέρα",
    "ends": "αρχή / τέλος",
    "tide_views": "προβολή ημέρας / μήνα / έτους / σύνθεσης",
    "tide_views_no_year": "προβολή ημέρας / μήνα",
    "tide_times": "στάθμη νερού εκείνη την ώρα",
    "moon_times": "φάση και ώρες ανατολής / δύσης",
    "day": "άνοιγμα ημέρας στην προβολή δίσκου",
    "look": "αλλαγή κατεύθυνσης θέασης",
    "target": "μετάβαση στο αντικείμενο· ξανά για την ανατολή του",
    "figures": "σχήματα / ονόματα αστερισμών",
    "cultures": "ουράνιες παραδόσεις",
    "calendars": "παραδοσιακά ημερολόγια",
    "play_time": "ροή χρόνου: ώρα / ημέρα / εβδομάδα ανά δευτερόλεπτο",
    "compass": "στροφή προς Β, ΒΑ, Α, ΝΑ, Ν, ΝΔ, Δ, ΒΔ",
    "zenith": "θέαση προς το ζενίθ",
    "moon": "στροφή προς τη Σελήνη όταν είναι ορατή",
    "frames": "αλλαγή καρέ και παύση",
    "play": "αναπαραγωγή / παύση (επιστροφή στο τώρα)",
    "temperature": "επίπεδο θερμοκρασίας",
    "wind": "επίπεδο ανέμου",
    "alerts": "επίπεδο προειδοποιήσεων",
    "theme": "επιλογή θέματος",
    "satellite": "ραντάρ / δορυφόρος",
    "help_title": "πλήκτρα",
    "help_close": "esc κλείσιμο",
    "help_pan": "μετακίνηση χάρτη",
    "help_hover": "πληροφορίες σημείου",
    "help_zoom": "μεγέθυνση / σμίκρυνση",
    "help_search": "αναζήτηση",
    "help_keys": "αυτή η λίστα",
    "help_quit": "έξοδος",
}


WEATHER = {
    "month_temperature": "Ωριαία θερμοκρασία",
    "month_departure": "Απόκλιση από τον ωριαίο μέσο όρο {span}",
    "month_from_average": "{value} από τον μέσο όρο",
    "month_at_average": "μέσος όρος",
    "month_estimate": "Πρόσφατη εκτίμηση μοντέλου",
    "month_repeat": "Επαναλαμβανόμενη ώρα: μέσος όρος των δύο τιμών",
    "month_small": "Αυτή η προβολή απαιτεί τουλάχιστον {cols} στήλες και {rows} γραμμές.",
    "month_loading": "Φόρτωση ωριαίου ιστορικού…",
    "month_unavailable": "Το ωριαίο ιστορικό δεν είναι διαθέσιμο.",
    "month_partial": "Μέρος του ωριαίου ιστορικού δεν είναι διαθέσιμο.",
    "month_average": "Μέσος όρος: ίδια ώρα, ημερομηνίες εντός επτά ημερών, δέκα έτη.",
    "month_rows": "Δύο ημέρες ανά γραμμή σε χαμηλά τερματικά· δείξτε για να διαβάσετε και τις δύο.",
    "month_missing": "Οι ώρες που λείπουν μένουν κενές· οι επαναλαμβανόμενες υπολογίζονται ως μέσος όρος.",
    "month_extremes": "Δεξιά στήλη: η χαμηλότερη και η υψηλότερη ωριαία τιμή κάθε γραμμής.",
    "today": "Σήμερα",
    "today_short": "Σήμ",
    "forecast_stale": "Η πρόγνωση είναι από {day}· δεν ήταν δυνατή η λήψη νεότερης.",
    "forecast_stale_at": "Η πρόγνωση είναι από {day}· η προσπάθεια ενημέρωσης στις {time} απέτυχε.",
    "forecast_stale_at_one": "Η πρόγνωση είναι από {day}· η προσπάθεια ενημέρωσης στη {time} απέτυχε.",
    "forecast_fetching": "Λήψη νεότερης πρόγνωσης…",
    "loading": "Φόρτωση",
    "alerts_unavailable": "Δεν ήταν δυνατός ο έλεγχος για προειδοποιήσεις.",
    "alerts_stale": "Τελευταία ενημέρωση προειδοποιήσεων: {when}· δεν ήταν δυνατή η λήψη νεότερων.",
    "retry_run": "Εκτελέστε ξανά για νέα προσπάθεια.",
    "retry_key": "Πατήστε r για νέα προσπάθεια.",
    "credit_forecast": "Μετεωρολογικά δεδομένα: {source}",
    "credit_alerts": "Προειδοποιήσεις: {source}",
    "credit_current": "Τρέχων καιρός: {source}",
    "credit_observed": "Παρατήρηση στις {time}: {place}, σε απόσταση {distance}",
    "metric_unit_sep": "\u00a0",
    "feels": "αισθητή",
    "wind": "Άνεμος",
    "gusts": "ριπές",
    "humidity": "Υγρασία",
    "chance": "πιθανότητα {p}",
    "chance_of": "πιθανότητα {what} {p}",
    "amount_between": "{amount} από {a} έως {b}",
    "amount_all_day": "{amount} στη διάρκεια της ημέρας",
    "cloud": "Νεφοκάλυψη {p}",
    "heaviest_around": "μεγαλύτερη ένταση γύρω στις {time}",
    "heaviest_around_one": "μεγαλύτερη ένταση γύρω στη {time}",
    "dew_pt": "Σημ. δρόσου",
    "uv": "UV",
    "aqi": "AQI",
    "precip_inch": "″",
    "until": "έως {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Η υψηλή υγρασία αυξάνει την αισθητή θερμοκρασία",
    "feels_sun": "Ο ήλιος αυξάνει την αισθητή θερμοκρασία",
    "feels_wind": "Ο άνεμος μειώνει την αισθητή θερμοκρασία",
    "feels_dry": "Ο ξηρός αέρας μειώνει την αισθητή θερμοκρασία",
    "same_temp": "περίπου στα ίδια επίπεδα με {ref_day}",
    "bit_warmer": "λίγο υψηλότερη από {ref_day}",
    "bit_cooler": "λίγο χαμηλότερη από {ref_day}",
    "warmer": "υψηλότερη από {ref_day}",
    "cooler": "χαμηλότερη από {ref_day}",
    "much_warmer": "πολύ υψηλότερη από {ref_day}",
    "much_cooler": "πολύ χαμηλότερη από {ref_day}",
    "today_subj": "Σήμερα",
    "tomorrow_subj": "Αύριο",
    "yesterday": "τη χθεσινή",
    "today_ref": "τη σημερινή",
    "will_be": "{subject} η μέγιστη θερμοκρασία θα είναι {comparison}",
    "will_be_then": "Η μέγιστη θερμοκρασία θα είναι {comparison}",
    "high_up_to": "Η θερμοκρασία θα φτάσει έως και {temp} {time}",
    "high_only_up_to": "Η θερμοκρασία δεν θα ανέβει πάνω από {temp} {time}",
    "highs_warmer": "Άνοδος της θερμοκρασίας {day}",
    "highs_cooler": "Πτώση της θερμοκρασίας {day}",
    "highs_much_warmer": "Αισθητή άνοδος της θερμοκρασίας {day}",
    "highs_much_cooler": "Αισθητή πτώση της θερμοκρασίας {day}",
    "highs_then_cooler": "{change}, και στη συνέχεια νέα πτώση {then}",
    "highs_then_warmer": "{change}, και στη συνέχεια νέα άνοδος {then}",
    "shortly": "σύντομα",
    "in_a_couple_hours": "σε δυο ώρες περίπου",
    "around": "γύρω στις {time}",
    "around_noon": "γύρω στο μεσημέρι",
    "around_one": "γύρω στη {time}",
    "around_midnight": "γύρω στα μεσάνυχτα",
    "around_noon_tomorrow": "αύριο γύρω στο μεσημέρι",
    # Tomorrow's hours, and a span of hours.  Each figure takes its
    # article, the singular at one o'clock, "από τη 1:00 έως τις 3:00";
    # the part of the day two worded hours share is said once, "από τις
    # 7 έως τις 10 το πρωί"; and noon and midnight bring their own
    # article, "έως τα μεσάνυχτα".
    "around_tomorrow": "αύριο γύρω στις {time}",
    "around_tomorrow_one": "αύριο γύρω στη {time}",
    "span_hours": "από {from} έως {end}",
    "span_hours_tomorrow": "αύριο από {from} έως {end}",
    "hour_from": "τις {time}",
    "hour_from_one": "τη {time}",
    "hour_to": "τις {time}",
    "hour_to_one": "τη {time}",
    "noon_from": "το μεσημέρι",
    "noon_to": "το μεσημέρι",
    "midnight_from": "τα μεσάνυχτα",
    "midnight_to": "τα μεσάνυχτα",
    "same_time": "επίσης",
    # After "έως": "περίπου 5 cm χιονιού έως τότε"
    "same_time_by": "τότε",
    "overnight": "μέσα στη νύχτα",
    "early_tomorrow_morning": "αύριο νωρίς το πρωί",
    "tomorrow_morning": "αύριο το πρωί",
    "tomorrow_afternoon": "αύριο το απόγευμα",
    "tomorrow_evening": "αύριο το βράδυ",
    "on_day": "την {day}",
    "past_precip": "Το τελευταίο 24ωρο καταγράφηκαν {amt} {ptype}",
    "snow": "χιονιού",
    "rain": "βροχής",
    "mixed_precip": "μεικτών κατακρημνισμάτων",
    "Snow": "Χιόνι",
    "Rain": "Βροχή",
    "Mix": "Μεικτά",
    # Agrees with προειδοποίηση
    "alert_unnamed": "Άγνωστη",
    "q_to_close": "q για κλείσιμο",
    "o_to_open": "o για άνοιγμα στο πρόγραμμα περιήγησης",
    "scroll": "κύλιση",
    "space_to_now": "space για επιστροφή στο τώρα",
    "hist_near_avg": "κοντά στον μέσο όρο",
    "hist_above_avg": "{diff} πάνω από τον μέσο όρο",
    "hist_below_avg": "{diff} κάτω από τον μέσο όρο",
    "avg": "μέσος όρος",
    "of_water": "{amt} νερού",
    "degrees": "{n}\u00a0βαθμούς",
    "warmer_by": "κατά {diff} υψηλότερη από {ref_day}",
    "cooler_by": "κατά {diff} χαμηλότερη από {ref_day}",
    "starting_chance": "{time} ενδέχεται να αρχίσουν {desc}",
    "starting_chance_becoming": "{time} ενδέχεται να αρχίσουν {desc} και να εξελιχθούν σε {peak} {peak_time}",
    "starting_sure": "{time} θα αρχίσουν {desc}",
    "starting_sure_becoming": "{time} θα αρχίσουν {desc}, που θα εξελιχθούν σε {peak} {peak_time}",
    "continuing_night": "Οι {desc} θα συνεχιστούν όλη τη νύχτα",
    "continuing_night_becoming": "Οι {desc} θα εξελιχθούν σε {peak} {peak_time} και τα φαινόμενα θα συνεχιστούν όλη τη νύχτα",
    # Over a span of hours, or likely in a part of the day, the rain
    # occurs rather than starts: "από 15:00 έως 18:00 θα σημειωθούν
    # βροχές"
    "starting_span": "{time} πιθανότατα θα σημειωθούν {desc}",
    "starting_span_becoming": "{time} πιθανότατα θα σημειωθούν {desc}, που θα εξελιχθούν σε {peak} {peak_time}",
    "starting_span_heavier": "{time} πιθανότατα θα σημειωθούν {desc}, που θα ενταθούν {peak_time}",
    "starting_sure_span": "{time} θα σημειωθούν {desc}",
    # The end, after a start said on its own; every noun is plural
    "starting_ending": "{sentence} και θα σταματήσουν {time}",
    "more_later": "Νέες {desc} {time}",
    "snow_about": "περίπου {amt}",
    "snow_about_inch": "περίπου μία ίντσα",
    "snow_under_inch": "λιγότερο από μία ίντσα",
    "snow_by": "{amount} χιονιού έως {time}",
    "snow_first": "Αρχικά {amount} χιονιού",
    "snow_more_ending": "{sentence}, αφήνοντας ακόμη {amount} χιονιού",
    "snow_more_by": "{sentence}, ακόμη {amount} έως {time}",
    "snow_in_all": "{sentence}, συνολικά {amount}",
    "fog_ending": "Η ομίχλη θα διαλυθεί {time}",
    "fog_continuing": "Ομίχλη όλη την ημέρα",
    "fog_continuing_night": "Ομίχλη όλη τη νύχτα",
    "fog_starting": "Ομίχλη {time}",
    "fog_starting_ending": "Ομίχλη {time}, που θα διαλυθεί {end}",
    "then_early_morning": "νωρίς το πρωί",
    "then_morning": "το πρωί",
    "then_later_morning": "αργότερα το πρωί",
    "then_afternoon": "το απόγευμα",
    "then_later_afternoon": "αργότερα το απόγευμα",
    "then_evening": "το βράδυ",
    "then_later_evening": "αργότερα το βράδυ",
    "this_morning": "σήμερα το πρωί",
    "this_afternoon": "σήμερα το απόγευμα",
    "this_evening": "σήμερα το βράδυ",
    "tonight": "απόψε",
    "sky_clearing": "Ο ουρανός θα καθαρίσει {time}",
    "sky_clouding": "Ο ουρανός θα συννεφιάσει {time}",
    "on_full_day": "την {day}",
    "rain_next_chance": "Πιθανές {desc} {time}",
    "rain_next_likely": "Πιθανότατα {desc} {time}",
    "rain_next": "{desc} {time}",
    "on_two_days": "{first} και {second}",
    "from_day_to_day": "από {first} έως {last}",
    "rain_run_heaviest": "{sentence}, εντονότερες {day}",
    "tomorrow_and_day": "αύριο και {second}",
    "from_tomorrow_to_day": "από αύριο έως {last}",
    "on_tomorrow": "αύριο",
    "rain_run_with": "{sentence}, με {with} {day}",
    "rain_run_then": "{sentence}, και στη συνέχεια {with} {day}",
    "rain_run_heaviest_with": "{sentence}, εντονότερες {day} με {with}",
    "gusts_to": "Ριπές ανέμου έως {speed} {time}",
    "with_gusts": "{sentence}, με ριπές ανέμου έως {speed}",
    # After a freeze, whose sentence may have said 'with' already
    "with_gusts_freeze": "{sentence} και ριπές ανέμου έως {speed}",
    "freeze_tonight": "Παγετός {time}, με τη θερμοκρασία να πέφτει έως {temp}",
    "freeze_light": "Παγετός {time}",
    "feels_ahead_hot": "Η αισθητή θερμοκρασία θα φτάσει έως και {temp} {time}",
    "feels_ahead_hot_humid": "Η υψηλή υγρασία θα αυξήσει την αισθητή θερμοκρασία έως και {temp} {time}",
    "feels_ahead_hot_sun": "Ο ήλιος θα αυξήσει την αισθητή θερμοκρασία έως και {temp} {time}",
    "feels_ahead_cold": "Η αισθητή θερμοκρασία θα πέσει έως και {temp} {time}",
    "feels_ahead_cold_wind": "Ο άνεμος θα μειώσει την αισθητή θερμοκρασία έως και {temp} {time}",
    "degrees_one": "{n}\u00a0βαθμό",
    "ending": "Οι {desc} θα σταματήσουν {time}",
    "ending_becoming": "Οι {desc} θα εξελιχθούν σε {peak} {peak_time} και τα φαινόμενα θα σταματήσουν {time}",
    "ending_heavier": "Οι {desc} θα ενταθούν {peak_time} και θα σταματήσουν {time}",
    "continuing": "Οι {desc} θα συνεχιστούν όλη την ημέρα",
    "continuing_becoming": "Οι {desc} θα εξελιχθούν σε {peak} {peak_time} και τα φαινόμενα θα συνεχιστούν όλη την ημέρα",
    "continuing_heavier": "Οι {desc} θα ενταθούν {peak_time} και θα συνεχιστούν όλη την ημέρα",
    "continuing_night_heavier": "Οι {desc} θα ενταθούν {peak_time} και θα συνεχιστούν όλη τη νύχτα",
    "starting": "{time} πιθανότατα θα αρχίσουν {desc}",
    "starting_becoming": "{time} πιθανότατα θα αρχίσουν {desc}, που θα εξελιχθούν σε {peak} {peak_time}",
    "starting_heavier": "{time} πιθανότατα θα αρχίσουν {desc}, που θα ενταθούν {peak_time}",
    "starting_sure_heavier": "{time} θα αρχίσουν {desc}, που θα ενταθούν {peak_time}",
    "starting_chance_heavier": "{time} ενδέχεται να αρχίσουν {desc} και να ενταθούν {peak_time}",
    "in_about_an_hour": "σε μία ώρα περίπου",
}


CONDITIONS = {
    0: "Αίθριος καιρός",
    1: "Γενικά αίθριος",
    2: "Αραιές νεφώσεις",
    3: "Νεφοσκεπής καιρός",
    45: "Ομίχλη",
    48: "Ομίχλη με απόθεση πάχνης",
    51: "Ασθενές ψιλόβροχο",
    53: "Ψιλόβροχο",
    55: "Έντονο ψιλόβροχο",
    56: "Παγωμένο ψιλόβροχο",
    57: "Έντονο παγωμένο ψιλόβροχο",
    61: "Ασθενής βροχή",
    63: "Βροχή",
    65: "Ισχυρή βροχή",
    66: "Παγωμένη βροχή",
    67: "Ισχυρή παγωμένη βροχή",
    71: "Ασθενής χιονόπτωση",
    73: "Χιονόπτωση",
    75: "Πυκνή χιονόπτωση",
    77: "Κοκκώδες χιόνι",
    80: "Ασθενείς μπόρες",
    81: "Μπόρες",
    82: "Ισχυρές μπόρες",
    85: "Μπόρες χιονιού",
    86: "Ισχυρές μπόρες χιονιού",
    95: "Καταιγίδα",
    96: "Καταιγίδα με χαλάζι",
    99: "Καταιγίδα με ισχυρή χαλαζόπτωση",
    "mostly_cloudy": "Αυξημένες νεφώσεις",
}


# Greek forecast subjects are plural phenomena. Their feminine forms
# also work after "σε" in a transition, without changing the case.
PRECIP = {
    51: "ασθενείς ψιχάλες",
    53: "ψιχάλες",
    55: "έντονες ψιχάλες",
    56: "παγωμένες ψιχάλες",
    57: "έντονες παγωμένες ψιχάλες",
    61: "ασθενείς βροχές",
    63: "βροχές",
    65: "ισχυρές βροχές",
    66: "παγωμένες βροχές",
    67: "ισχυρές παγωμένες βροχές",
    71: "ασθενείς χιονοπτώσεις",
    73: "χιονοπτώσεις",
    75: "πυκνές χιονοπτώσεις",
    77: "πτώσεις κοκκώδους χιονιού",
    80: "ασθενείς μπόρες",
    81: "μπόρες",
    82: "ισχυρές μπόρες",
    85: "μπόρες χιονιού",
    86: "ισχυρές μπόρες χιονιού",
    95: "καταιγίδες",
    96: "καταιγίδες με χαλάζι",
    99: "καταιγίδες με ισχυρή χαλαζόπτωση",
}


ON_DAY = {5: "το {day}"}


ON_FULL_DAY = {0: "τη {day}", 5: "το {day}"}


DAY_SPANS = {
    "and_first": {0: "τη Δευτέρα", 1: "την Τρίτη", 2: "την Τετάρτη", 3: "την Πέμπτη", 4: "την Παρασκευή", 5: "το Σάββατο", 6: "την Κυριακή"},
    "and_second": {0: "τη Δευτέρα", 1: "την Τρίτη", 2: "την Τετάρτη", 3: "την Πέμπτη", 4: "την Παρασκευή", 5: "το Σάββατο", 6: "την Κυριακή"},
    "from": {0: "τη Δευτέρα", 1: "την Τρίτη", 2: "την Τετάρτη", 3: "την Πέμπτη", 4: "την Παρασκευή", 5: "το Σάββατο", 6: "την Κυριακή"},
    "to": {0: "τη Δευτέρα", 1: "την Τρίτη", 2: "την Τετάρτη", 3: "την Πέμπτη", 4: "την Παρασκευή", 5: "το Σάββατο", 6: "την Κυριακή"},
}


LOCATIONS = {
    "locations": "Τοποθεσίες",
    "add": "Προσθήκη τοποθεσίας",
    "clear": "Εκκαθάριση πρόσφατων τοποθεσιών",
    "loading": "Φόρτωση: {name}…",
    "failed": "Δεν ήταν δυνατή η φόρτωση του καιρού για την τοποθεσία {name}. Δοκιμάστε ξανά.",
    "save": "Αποθήκευση ως προεπιλογή: {name}",
    "saved": "Η τοποθεσία {name} αποθηκεύτηκε ως προεπιλογή για όλες τις προβολές.",
    "save_failed": "Δεν ήταν δυνατή η αποθήκευση της προεπιλεγμένης τοποθεσίας. Δοκιμάστε ξανά.",
    "place_failed": "Δεν ήταν δυνατή η φόρτωση: {name}. Δοκιμάστε ξανά.",
}


RADAR = {
    "loading": "φόρτωση…",
    "hint": "space αναπαραγωγή/παύση · κύλιση/←→ καρέ · +/- ζουμ · σύρσιμο / wasd μετακίνηση · 1 θερμ. · 2 άνεμος · c θέμα · v δορυφόρος · q έξοδος",
    "theme": "θέμα",
    "now": "τώρα",
    "near": "{dist} {unit} {dir} από {name}",
    "compass": "Β ΒΑ Α ΝΑ Ν ΝΔ Δ ΒΔ",
    "forecast": "πρόγνωση",
    "echo_pct": "ηχώ {pct}%",
    "cloud_pct": "νεφοκάλυψη {pct}%",
    "water": "νερό",
    "radar_unavailable": "το ραντάρ δεν είναι διαθέσιμο ({err})",
    "credit_model": "Μοντέλο υετού: {source} (εδώ δεν υπάρχει ραντάρ)",
    "no_frames": "δεν υπάρχουν διαθέσιμα καρέ ραντάρ",
}


MAPS = {
    "hint": "wasd · v προβολή · / αναζήτηση · ? βοήθεια",
    "hint_route": "r οδηγίες · n εκκαθάριση",
    "credit_terrain": "Ανάγλυφο: {source}",
    "credit_lights": "Φώτα: {source}",
    "credit_clouds": "Σύννεφα: {source}",
    "credit_lake_depths": "Βάθη λιμνών: {source}",
    "credit_directions": "Οδηγίες διαδρομής: {source}",
    "unavailable": "το ανάγλυφο δεν είναι διαθέσιμο ({err})",
    "streets_unavailable": "ο οδικός χάρτης δεν είναι διαθέσιμος ({err})",
    "offline": "χωρίς χάρτη",
    "mode_terrain": "ανάγλυφο",
    "mode_street": "οδικός χάρτης",
    # The place's bare name cannot follow "πάνω από", which wants the
    # article and the accusative, so it stands after a colon
    "sun_over": "ήλιος στο ζενίθ: {place}",
    "search_prompt": "αναζήτηση τοποθεσίας",
    "search_dest_prompt": "αναζήτηση προορισμού",
    "search_origin_prompt": "αναζήτηση αφετηρίας",
    "search_hint": "↑↓ επιλογή · enter μετάβαση · esc κλείσιμο",
    "search_none": "δεν βρέθηκαν αποτελέσματα",
    "search_error": "η αναζήτηση δεν είναι διαθέσιμη",
    "dir_wait": "υπολογισμός διαδρομής…",
    "dir_none": "δεν βρέθηκε διαδρομή",
    "dir_unavailable": "οι οδηγίες δεν είναι διαθέσιμες",
    "profile_car": "με αυτοκίνητο",
    "profile_bike": "με ποδήλατο",
    "profile_foot": "με τα πόδια",
    "dir_from": "από",
    "dir_to": "προς",
    "dir_mode": "μετακίνηση",
    "steps_hint": "↑↓ βήμα · esc κλείσιμο",
    "help_zoom_pointer": "μεγέθυνση στον δείκτη",
    "help_reset": "επιστροφή στην αρχή",
    "help_view": "οδικός χάρτης · ανάγλυφο",
    "help_labels": "ετικέτες και γραμμές",
    "help_sky": "φως ημέρας · σύννεφα",
    "sky_daylight": "φως ημέρας",
    "sky_clouds": "σύννεφα",
    "help_spin": "περιστροφή υδρογείου",
    "help_directions": "οδηγίες διαδρομής",
    "help_origin": "ορισμός αφετηρίας",
    "help_profile": "τρόπος μετακίνησης",
    "poi_airport": "αεροδρόμιο",
    "poi_peak": "κορυφή",
    "poi_station": "σταθμός",
    "poi_hospital": "νοσοκομείο",
    "poi_civic": "δημόσιο κτίριο · σχολείο",
    "poi_lodging": "κατάλυμα",
    "poi_notable": "μουσείο · αξιοθέατο",
    "poi_worship": "χώρος λατρείας",
    "poi_ferry": "πορθμείο · μαρίνα",
    "poi_other": "τοποθεσία",
    "poi_capital": "πρωτεύουσα",
    "hov_motorway": "αυτοκινητόδρομος",
    "hov_ramp": "κλάδος σύνδεσης",
    "hov_trunk": "οδός ταχείας κυκλοφορίας",
    "hov_primary": "κύρια οδός",
    "hov_secondary": "δευτερεύουσα οδός",
    "hov_minor": "οδός",
    "hov_service": "βοηθητική οδός",
    "hov_path": "μονοπάτι",
    "hov_rail": "σιδηρόδρομος",
    "hov_transit": "γραμμή συγκοινωνίας",
    "hov_ferry": "ακτοπλοϊκή γραμμή",
    "hov_river": "ποταμός",
    "hov_stream": "ρέμα",
    "hov_runway": "διάδρομος απογείωσης",
    "hov_taxiway": "τροχόδρομος",
    "hov_border": "σύνορα",
    "hov_coast": "ακτογραμμή",
    "hov_water": "υδάτινη επιφάνεια",
    "hov_park": "πάρκο",
    "hov_building": "κτίριο",
    "hov_urban": "δομημένη περιοχή",
}


TIDES = {
    "space_to_now": "space για επιστροφή στο τώρα",
    "waves": "Κύματα",
    "swell": "Αποθαλασσία",
    "water": "Νερό",
    "tide_model": "Μοντέλο παλίρροιας Open-Meteo",
    # A point of the model, in the station's slot
    "model_point": "Σημείο μοντέλου",
    "station_id": "Σταθμός {id}",
    "loading": "Φόρτωση",
    "no_tides": "Δεν υπάρχει πρόγνωση παλίρροιας για {name}.",
    "load_failed": "Δεν ήταν δυνατή η φόρτωση της παλίρροιας για {name}. Δοκιμάστε ξανά.",
    "high": "Πλημμυρίδα",
    "low": "Άμπωτη",
    "no_data": "Χωρίς δεδομένα παλίρροιας",
    "flood_stage": "στάθμη πλημμύρας",
    "highest_on": "μέγιστο {h} {date}",
    "predicted": "πρόγνωση",
    "measured": "μέτρηση",
    "modeled": "μοντέλο",
    "makeup_headline": "Τι κινεί την παλίρροια εδώ",
    "makeup_twice": "Δύο φορές την ημέρα",
    "makeup_once": "Μία φορά την ημέρα",
    "makeup_moon": "Σελήνη",
    "makeup_sun": "Ήλιος",
    "makeup_distance": "Απόσταση Σελήνης",
    # απόκλιση is declination, and in everyday use a deviation, here from the
    # equator; κλίση would be read as the axis (κλίση του άξονα)
    "makeup_moon_tilt": "Απόκλιση Σελήνης",
    "makeup_sun_tilt": "Απόκλιση Ήλιου",
    "makeup_key_size": "Κάθε ύψος είναι η μισή διαφορά άμπωτης–πλημμυρίδας από την αιτία αυτή.",
    "makeup_key_gain": "Το × το συγκρίνει με το ύψος από την ίδια αιτία σε έναν ιδανικό ωκεανό.",
    "makeup_key_sea": "Το σχήμα και το βάθος της θάλασσας αλλάζουν το πόσο μεγάλο γίνεται εδώ.",
    "makeup_key_phases": "νέα Σελήνη, πανσέληνος",
    # π for περίγειο and for πλησιέστερο; the compass marks here are Β and Ν
    "makeup_mark_near": "π",
    "makeup_key_near": "Σελήνη στο πλησιέστερο σημείο",
    "makeup_key_far": "στο βορειότερο, νοτιότερο σημείο",
    "makeup_key_equator": "πάνω από τον ισημερινό",
}


SUNSHINE = {
    "today": "σήμερα",
    "in_day": "σε {n} ημέρα",
    "in_days": "σε {n} ημέρες",
    "day_ago": "πριν από {n} ημέρα",
    "days_ago": "πριν από {n} ημέρες",
    "sky_night": "νύχτα",
    "sky_astronomical": "αστρονομικό λυκόφως",
    "sky_nautical": "ναυτικό λυκόφως",
    "sky_civil": "πολιτικό λυκόφως",
    "sky_astronomical_dawn": "αστρονομικό λυκαυγές",
    "sky_nautical_dawn": "ναυτικό λυκαυγές",
    "sky_civil_dawn": "πολιτικό λυκαυγές",
    "sky_day": "φως ημέρας",
    "midnight_sun": "ήλιος του μεσονυκτίου",
    "polar_night": "πολική νύχτα",
    "solar_noon": "ηλιακό μεσημέρι",
    "sunrise": "ανατολή",
    "sunset": "δύση",
}


# Ιουν / Ιουλ both become Ιου in three cells. Month numbers keep
# the year axis unambiguous; dates still use the Greek month names.
CHART_MONTHS = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"]


HOURS = {
    "night": "νύχτα",
    "in_time": "σε {dur}",
    "koku": "1 koku",
    "fast": "νηστεία",
    "midnight": "μεσάνυχτα",
    "iftar": "ιφτάρ",
    "candles": "κεριά",
    "candle_lighting": "άναμμα των κεριών",
    "koku_half": "{name} ½",
}


# The koku by the strokes of their bell, "six of the dawn", and in full
# with the hour of the animal, in the genitive ZODIAC also uses
EDO_HOURS = {
    # 明六つ
    "ake_mutsu": "έξι της αυγής",
    "ake_mutsu_full": "έξι της αυγής, η ώρα του Κουνελιού",
    # 朝五つ
    "asa_itsutsu": "πέντε του πρωινού",
    "asa_itsutsu_full": "πέντε του πρωινού, η ώρα του Δράκου",
    # 朝四つ
    "asa_yotsu": "τέσσερα του πρωινού",
    "asa_yotsu_full": "τέσσερα του πρωινού, η ώρα του Φιδιού",
    # 昼九つ
    "hiru_kokonotsu": "εννιά του μεσημεριού",
    "hiru_kokonotsu_full": "εννιά του μεσημεριού, η ώρα του Αλόγου",
    # 昼八つ
    "hiru_yatsu": "οκτώ της ημέρας",
    "hiru_yatsu_full": "οκτώ της ημέρας, η ώρα της Κατσίκας",
    # 夕七つ
    "yuu_nanatsu": "επτά του απογεύματος",
    "yuu_nanatsu_full": "επτά του απογεύματος, η ώρα του Πιθήκου",
    # 暮六つ
    "kure_mutsu": "έξι του σούρουπου",
    "kure_mutsu_full": "έξι του σούρουπου, η ώρα του Πετεινού",
    # 夜五つ
    "yoru_itsutsu": "πέντε της νύχτας",
    "yoru_itsutsu_full": "πέντε της νύχτας, η ώρα του Σκύλου",
    # 夜四つ
    "yoru_yotsu": "τέσσερα της νύχτας",
    "yoru_yotsu_full": "τέσσερα της νύχτας, η ώρα του Γουρουνιού",
    # 夜九つ
    "yoru_kokonotsu": "εννιά των μεσανυχτών",
    "yoru_kokonotsu_full": "εννιά των μεσανυχτών, η ώρα του Αρουραίου",
    # 夜八つ
    "yoru_yatsu": "οκτώ της νύχτας",
    "yoru_yatsu_full": "οκτώ της νύχτας, η ώρα του Βοδιού",
    # 暁七つ
    "akatsuki_nanatsu": "επτά της χαραυγής",
    "akatsuki_nanatsu_full": "επτά της χαραυγής, η ώρα της Τίγρης",
}


MOON = {
    "illuminated": "φωτισμός {pct}%",
    "age": "ημέρα {age} από {total}",
    "lunar_age": "ηλικία Σελήνης: {age} ημ.",
    "up_now": "Πάνω από τον ορίζοντα",
    "above_horizon": "{alt}° πάνω από τον ορίζοντα",
    "below_horizon": "Κάτω από τον ορίζοντα",
    "moonrise": "Ανατολή Σελήνης",
    "moonset": "Δύση Σελήνης",
    "in_days": "σε {days} ημέρες",
    "in_days_one": "σε {days} ημέρα",
    "begins_at_sunset": "αρχίζει με τη δύση του ήλιου",
    "in_time": "σε {dur}",
    "year_day": "Ημέρα {n} από {total}",
    "week_of_summer": "{n}η εβδομάδα του καλοκαιριού",
    "week_of_winter": "{n}η εβδομάδα του χειμώνα",
    "light_of_moon": "γέμισμα του φεγγαριού",
    "dark_of_moon": "χάση του φεγγαριού",
    "good_for": "Ευνοούνται: {things}",
    "hold_off": "Αναβάλετε: {things}",
    "light_good": "σπορά υπέργειων καλλιεργειών, εμβολιασμοί, μεταφυτεύσεις",
    "light_hold": "καλλιέργειες ριζών",
    "dark_good": "καλλιέργειες ριζών, κλάδεμα, βοτάνισμα",
    "dark_hold": "σπορά υπέργειων καλλιεργειών",
    "solunar_major": "Κύρια ηλιοσεληνιακή περίοδος",
    "solunar_minor": "δευτερεύουσα",
    "spring_equinox": "Εαρινή ισημερία",
    "summer_solstice": "Θερινό ηλιοστάσιο",
    "autumn_equinox": "Φθινοπωρινή ισημερία",
    "winter_solstice": "Χειμερινό ηλιοστάσιο",
    "lunar_date": "μήνας {month}, ημέρα {day}",
    "lunar_date_leap": "εμβόλιμος μήνας {month}, ημέρα {day}",
    "lunar_month_start": "μ{month}",
    "thai_month": "μήνας {month}",
    # The half of the month, after the Moon as MOON_PHASES has it
    "thai_waxing": "{month} · αύξουσα {day}",
    "thai_waning": "{month} · φθίνουσα {day}",
    # ZODIAC carries its article in the genitive: "Χρονιά του Αλόγου"
    "animal_year": "Χρονιά {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Wan Phra σήμερα",
    "hijri_date": "{day} {month} {year} {era}",
    # μετά την Εγίρα
    "hijri_era": "μ.Ε.",
    "year_turn": "Νορούζ {year}",
    "hebrew_date": "{day} {month} {year}",
    # Νεομηνία is the Greek of the Septuagint and the New Testament for
    # the first day of the month (Col. 2:16)
    "rosh_chodesh": "Νεομηνία {month}",
}


MOON_CALENDARS = {
    "chinese": "Κινεζικό",
    "japanese": "Ιαπωνικό",
    "korean": "Κορεατικό",
    "vietnamese": "Βιετναμικό",
    "thai": "Ταϊλανδικό",
    "hawaiian": "Χαβανέζικο",
    "samoan": "Σαμοανό",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Ισλαμικό",
    "hebrew": "Εβραϊκό",
    "icelandic": "Ισλανδικό",
    "almanac": "Old Farmer's Almanac",
    "none": "κανένα",
}


# The names two Greek feng-shui writers share (Λ. Παπανικός,
# fengshui.gr; Τ. Καραγιαννόπουλος, astrofengshui.gr), as the Greek
# People's Daily and CRI write several of them (Λευκή δροσιά, Μεγάλη
# ζέστη); where the two differ, fengshui.gr's.  Σπόροι στο στάχυ for
# 芒种 is a plain rendering: the two lists disagree there.
SOLAR_TERMS = {
    "spring_equinox": "Εαρινή ισημερία",            # 春分
    "clear_and_bright": "Καθαρό φως",               # 清明
    "grain_rain": "Βροχή σιτηρών",                  # 谷雨
    "start_of_summer": "Αρχή του καλοκαιριού",      # 立夏
    "grain_buds": "Μικρή πλήρωση",                  # 小满
    "grain_in_ear": "Σπόροι στο στάχυ",             # 芒种
    "summer_solstice": "Θερινό ηλιοστάσιο",         # 夏至
    "minor_heat": "Μικρή ζέστη",                    # 小暑
    "major_heat": "Μεγάλη ζέστη",                   # 大暑
    "start_of_autumn": "Αρχή του φθινοπώρου",       # 立秋
    "end_of_heat": "Τέλος της ζέστης",              # 处暑
    "white_dew": "Λευκή δροσιά",                    # 白露
    "autumn_equinox": "Φθινοπωρινή ισημερία",       # 秋分
    "cold_dew": "Κρύα δροσιά",                      # 寒露
    "frosts_descent": "Πτώση πάχνης",               # 霜降
    "start_of_winter": "Αρχή του χειμώνα",          # 立冬
    "minor_snow": "Μικρό χιόνι",                    # 小雪
    "major_snow": "Μεγάλο χιόνι",                   # 大雪
    "winter_solstice": "Χειμερινό ηλιοστάσιο",      # 冬至
    "minor_cold": "Μικρό κρύο",                     # 小寒
    "major_cold": "Μεγάλο κρύο",                    # 大寒
    "start_of_spring": "Αρχή της άνοιξης",          # 立春
    "rain_water": "Βρόχινα νερά",                   # 雨水
    "awakening_of_insects": "Ξύπνημα των εντόμων",  # 惊蛰
}


# The Chinese festivals by their Greek names; the Japanese and Korean
# moon nights and the Vietnamese festivals that have no Greek name keep
# their own, as English has them.  Τετ is the Greek of Tết (η Επίθεση
# του Τετ).
LUNAR_FESTIVALS = {
    "chinese_new_year": "Κινεζική Πρωτοχρονιά",
    "lantern_festival": "Γιορτή των Φαναριών",
    "dragon_boat": "Γιορτή των Βαρκών-Δράκων",
    "qixi": "Τσισί",
    "mid_autumn": "Γιορτή του Μεσοφθινόπωρου",
    "double_ninth": "Γιορτή του Διπλού Εννιά",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Τετ",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Ημέρα των Βασιλέων Χουνγκ",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Γιορτή του Μεσοφθινόπωρου",
    "kitchen_gods": "Ημέρα των Θεών της Κουζίνας",
}


# Βεσάκ is the Greek Wikipedia's name for Visakha Bucha; Songkran and
# Loy Krathong as the Greek press writes them; the rest keep the Thai
# names as English writes them.
THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Βεσάκ",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Λόι Κράθονγκ",
    "songkran": "Σονγκράν",
}


PACIFIC_COUNSEL = {
    "source": "Πηγή: {site}",
}


# The animals in the genitive with their article, as animal_year takes
# them: "Χρονιά του Αλόγου".  The names are the Greek zodiac's.
ZODIAC = {
    "rat": "του Αρουραίου",
    "ox": "του Βοδιού",
    "tiger": "της Τίγρης",
    "rabbit": "του Κουνελιού",
    "dragon": "του Δράκου",
    "snake": "του Φιδιού",
    "horse": "του Αλόγου",
    "goat": "της Κατσίκας",
    "monkey": "του Πιθήκου",
    "rooster": "του Πετεινού",
    "dog": "του Σκύλου",
    "pig": "του Γουρουνιού",
}


# The Greek Wikipedia's Ισλαμικό ημερολόγιο; Ραμαζάνι as Greek writes
# the month.
HIJRI_MONTHS = {
    "muharram": "Μουχαράμ",
    "safar": "Σαφάρ",
    "rabi_al_awwal": "Ραμπί αλ-Αουάλ",
    "rabi_al_thani": "Ραμπί αθ-Θανί",
    "jumada_al_ula": "Τζουμαντά αλ-Ουλά",
    "jumada_al_thani": "Τζουμαντά αθ-Θανίγια",
    "rajab": "Ρατζάμπ",
    "shaban": "Σαμπάν",
    "ramadan": "Ραμαζάνι",
    "shawwal": "Σαουάλ",
    "dhu_al_qadah": "Ντου αλ-Καντά",
    "dhu_al_hijjah": "Ντου αλ-Χιτζά",
    # Inside a date Ραμαζάνι takes its genitive, as the Greek Wikipedia's
    # "του Ραμαζανιού"; the other names do not decline
    "ramadan_in_date": "Ραμαζανιού",
}


HIJRI_OBSERVANCES = {
    "new_year": "Ισλαμική Πρωτοχρονιά",
    "ashura": "Ασούρα",
    "mawlid": "Μαουλίντ",
    "ramadan": "Αρχή του Ραμαζανιού",
    "qadr": "Λαϊλάτ αλ-Καντρ",
    "eid_fitr": "Ιντ αλ-Φιτρ",
    "arafah": "Ημέρα της Αραφάτ",
    "eid_adha": "Ιντ αλ-Άντχα",
}


# Νορούζ as the Greek Wikipedia's Ιρανικό ημερολόγιο has it; the others,
# which have no Greek name, transliterated as Greek writes Persian.
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Νορούζ",
    "sizdah_bedar": "Σιζντάχ Μπεντάρ",
    "tirgan": "Τιργκάν",
    "mehregan": "Μεχργκάν",
    "yalda": "Νύχτα του Γιαλντά",
    "sadeh": "Σαντέ",
    "chaharshanbe_suri": "Τσαχαρσανμπέ Σουρί",
}


SKY = {
    "sun": "Ήλιος",
    "moon": "Σελήνη",
    "mercury": "Ερμής",
    "venus": "Αφροδίτη",
    "mars": "Άρης",
    "jupiter": "Δίας",
    "saturn": "Κρόνος",
    "uranus": "Ουρανός",
    "neptune": "Ποσειδώνας",
    "facing": "προς {dir}",
    "field_of_view": "εύρος {deg}°",
    "overhead": "στο ζενίθ",
    "planets_none": "κανένας πλανήτης πάνω από τον ορίζοντα",
    "star": "αστέρας",
    # μέγεθος, the magnitude of the star charts
    "magnitude": "μέγ. {mag}",
    "search_prompt": "όνομα ή κωδικός καταλόγου",
    "search_none": "δεν βρέθηκε αυτό το όνομα",
    "rises_at": "{name}: ανατολή στις {time} προς {dir}",
    "never_rises": "{name}: δεν ανατέλλει από αυτή την τοποθεσία",
    "search_jump": "enter ξανά για μετάβαση σε εκείνη τη στιγμή",
    "tradition": "παράδοση",
}


SKY_CULTURES = {
    "anutan": "Ανούτα",
    "belarusian": "Λευκορωσική",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Κινεζική",
    "chinese-modern": "Σύγχρονη κινεζική",
    "hawaiian": "Χαβανέζικη",
    "indian": "Ινδική βεδική",
    "japanese": "Ιαπωνικοί σεληνιακοί σταθμοί",
    "mandar": "Mandar",
    "maori": "Μαορί",
    "mongolian": "Μογγολική",
    "norse": "Σκανδιναβική",
    "romanian": "Ρουμανική",
    "ruelle": "Ruelle",
    "sami": "Σάμι",
    "siberian": "Σιβηρική",
    "tongan": "Τονγκανή",
    "tukano": "Tukano",
    "snt": "Δυτική (Sky & Telescope)",
    "rey": "Δυτική (H.A.Rey)",
}


# The Greek Wikipedia's Εβραϊκό ημερολόγιο
HEBREW_MONTHS = {
    "nisan": "Νισάν",
    "iyar": "Ιγιάρ",
    "sivan": "Σιβάν",
    "tammuz": "Ταμμούζ",
    "av": "Αβ",
    "elul": "Έλουλ",
    "tishrei": "Τισρί",
    "cheshvan": "Χεσβάν",
    "kislev": "Κισλέφ",
    "tevet": "Τέβετ",
    "shevat": "Σεβάτ",
    "adar": "Αδάρ",
    "adar_2": "Αδάρ Β΄",
    "adar_1": "Αδάρ Α΄",
}


# The Greek Wikipedia's titles: Σκηνοπηγία and Εβραϊκό Πάσχα are the
# names Greek has long had for Sukkot and Pesach
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Ρος Ασανά",
    "yom_kippur": "Γιομ Κιπούρ",
    "sukkot": "Σκηνοπηγία",
    "shemini_atzeret": "Σεμινί Ατσέρετ",
    "simchat_torah": "Σιμχάτ Τορά",
    "shemini_atzeret_simchat_torah": "Σεμινί Ατσέρετ / Σιμχάτ Τορά",
    "hanukkah": "Χανουκά",
    "tu_bishvat": "Του Μπισβάτ",
    "purim": "Πουρίμ",
    "pesach": "Εβραϊκό Πάσχα",
    "shavuot": "Σαβουώτ",
    "tisha_bav": "Τίσα Μπαάβ",
}


# The help reads as Greek command-line tools do, in nouns ("εμφάνιση
# της ρύθμισης"); the commands, flags, choices and placeholders stay as
# they are typed, and a slot stands after a colon, after its noun ("ο
# σταθμός {station}"), or in quotes, where Greek would decline it.
CLI = {
    "or_two": "{first} ή {last}",
    "or_more": "{rest} ή {last}",

    "usage_description": ("linecast {version} — καιρός, ήλιος, Σελήνη, ουρανός, παλίρροιες, "
                          "ραντάρ και χάρτες για το τερματικό"),
    "section_commands": "εντολές",
    "section_settings": "ρυθμίσεις (χωρίς τιμή για εμφάνιση, με τιμή για αποθήκευση)",
    "section_housekeeping": "συντήρηση",
    "usage_epilog": ("Για μία μόνο εκτέλεση, μια επιλογή παίρνει τη θέση μιας ρύθμισης: "
                     "--location \"Θεσσαλονίκη\" ή 41.88,-87.63, --lang fr, --imperial, --24h. "
                     "Για τις επιλογές μιας εντολής, εκτελέστε την με --help."),
    # φωτισμός, as MOON's illuminated, since the phase's name may be of
    # any gender
    "moon_tonight": "{icon} {name}, φωτισμός {percent}",
    "blurb_weather": "Ο καιρός τώρα, η καμπύλη θερμοκρασίας, η πρόγνωση και οι προειδοποιήσεις",
    "blurb_sunshine": "Η τροχιά του ήλιου στον ουρανό, από την αυγή ως το σούρουπο ή όλο το έτος",
    "blurb_moon": "Η Σελήνη όπως φαίνεται απόψε, η ανατολή και η δύση της, και μηνιαίο ημερολόγιο",
    "blurb_sky": "Τα αστέρια, οι πλανήτες και ο Γαλαξίας από πάνω σας, όπως θα τα βλέπατε",
    "blurb_tides": "Διάγραμμα παλίρροιας από τον πλησιέστερο σταθμό ή από παγκόσμιο μοντέλο",
    "blurb_radar": "Ραντάρ καιρού σε χάρτη, η τελευταία ώρα και η επόμενη",
    "blurb_maps": "Οδικοί χάρτες, σκιασμένο ανάγλυφο και διαδρομές",
    "blurb_link": "Σύντομες εντολές weather, moon, … δίπλα στο linecast",
    "blurb_doctor": "Πού είναι τα αρχεία, τι υποστηρίζει το τερματικό, ποιοι πάροχοι απαντούν",
    "blurb_completion": "Σενάριο συμπλήρωσης για bash, zsh, fish ή nushell",
    "blurb_location": "Σταθερή τοποθεσία, αντί για αυτή που υποδεικνύει η διεύθυνση IP σας",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: η μονάδα της ταχύτητας ανέμου, ανεξάρτητα από τις άλλες μονάδες",
    "blurb_clock": "12ωρο ή 24ωρο",
    "blurb_week": "{choices}: η πρώτη ημέρα της εβδομάδας στη μηνιαία προβολή της Σελήνης",
    "blurb_dewpoint": ("{choices}: το σημείο δρόσου ως αχνή γραμμή πίσω από την ωριαία καμπύλη "
                       "θερμοκρασίας"),
    "blurb_dates": "{choices}, για τη γραφή των ημερομηνιών (στα περσικά η προεπιλογή είναι solar-hijri)",
    "blurb_digits": ("latin (0-9) ή native, για τη γραφή των αριθμών (στα περσικά η προεπιλογή "
                     "είναι native, ۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: το παραδοσιακό ημερολόγιο που ακολουθεί η Σελήνη",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong και δεκαεπτά ακόμη, ή none: ποιας "
                      "παράδοσης τους αστερισμούς σχεδιάζει ο ουρανός"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili ή none: οι ώρες "
                    "με τις οποίες το sunshine διαβάζει την ημέρα"),

    "argparse_usage": "χρήση: ",
    "argparse_options": "επιλογές",
    "argparse_positionals": "ορίσματα θέσης",
    "argparse_error": "{prog}: σφάλμα: {message}",

    "help_flag": "εμφάνιση αυτού του μηνύματος βοήθειας και έξοδος",
    "version_flag": "εμφάνιση του αριθμού έκδοσης του προγράμματος και έξοδος",
    "debug_flag": "εμφάνιση διαγνωστικών πληροφοριών στο stderr",

    "view_epilog": "Σε ζωντανή προβολή, πατήστε ? για τα πλήκτρα· το Esc κλείνει τη βοήθεια.",
    "group_units_clock_language": "μονάδες, ρολόι και γλώσσα",
    "group_units_language": "μονάδες και γλώσσα",
    "group_clock_language": "ρολόι και γλώσσα",
    "group_language": "γλώσσα",
    "group_icons_colors": "εικονίδια και χρώματα",
    "group_output": "έξοδος",
    "group_other": "άλλα",

    "location_help": "τοποθεσία ως 'lat,lng' ή όνομα τόπου",
    "celsius_help": "θερμοκρασίες σε βαθμούς Κελσίου, ανεξάρτητα από τις άλλες μονάδες",
    "fahrenheit_help": "θερμοκρασίες σε βαθμούς Φαρενάιτ, ανεξάρτητα από τις άλλες μονάδες",
    "kn_knots": "kn (κόμβοι)",
    "wind_units_help": ("{choices}\nΗ ταχύτητα του ανέμου σε αυτή τη μονάδα, ανεξάρτητα από τις "
                        "άλλες μονάδες. Προεπιλογή: mph με τις αγγλοσαξονικές μονάδες· με τις "
                        "μετρικές, m/s στις γλώσσες που τη χρησιμοποιούν οι προγνώσεις τους, "
                        "αλλιώς km/h· το 'linecast wind' αποθηκεύει μία επιλογή"),
    "clock_24_help": "24ωρο ρολόι",
    "clock_12_help": "12ωρο ρολόι",
    "lang_help": ("{codes}· ή μια περιφερειακή παραλλαγή: {variants}\nΗ γλώσσα του linecast. "
                  "Προεπιλογή: η γλώσσα του τερματικού· το 'linecast language' αποθηκεύει μία "
                  "επιλογή"),
    "icons_help": ("Σύμβολα Nerd Font, τυπικά emoji ή απλό Unicode. Προεπιλογή: ό,τι μπορεί να "
                   "δείξει το τερματικό· το 'linecast icons' αποθηκεύει μία επιλογή"),
    "classic_colors_help": "σταθερή παλέτα, αντί για μια προσαρμοσμένη στα χρώματα του τερματικού",
    "print_help": "εκτύπωση μία φορά, αντί για τη ζωντανή προβολή",
    "width_help": ("πλάτος απόδοσης σε κελιά ή ποσοστό του τερματικού, π.χ. 80 ή 50% "
                   "(συνεπάγεται --print)"),
    "height_help": ("ύψος απόδοσης σε κελιά ή ποσοστό του τερματικού, π.χ. 24 ή 50% "
                    "(συνεπάγεται --print)"),
    "oneline_help": "μία μόνο γραμμή, για γραμμή κατάστασης ή προτροπή",
    "prose_help": "εκτύπωση της πρόγνωσης σε κείμενο· μαζί με το --oneline, έρχεται μετά από αυτό",
    "json_help": "έξοδος JSON για προγράμματα (συνεπάγεται --print)",
    "search_help": "αναζήτηση τοποθεσίας και έξοδος",

    "zoom_invalid": "αναμενόταν αριθμός μοιρών μεγαλύτερος του 0, δόθηκε {value}",
    "dimension_invalid": "αναμενόταν θετικός αριθμός κελιών ή ποσοστό (0 < % <= 100)",
    "wind_units_invalid": "αναμενόταν {choices}, δόθηκε {value}",
    "flags_together": "το {first} δεν μπορεί να συνδυαστεί με το {second}",
    "size_flags_together": ("τα --width και --height ορίζουν το μέγεθος μιας προβολής· δεν "
                            "χρησιμοποιούνται με {flags}"),
    "view_flag_refused_today": ("το {flag} δεν έχει έξοδο {mode} (το {flag} είναι προβολή· το "
                                "{mode} περιγράφει τη σημερινή ημέρα)"),
    "view_flag_refused_now": ("το {flag} δεν έχει έξοδο {mode} (το {flag} είναι προβολή· το "
                              "{mode} περιγράφει την τρέχουσα στιγμή)"),

    "weather_metric_help": ("μετρικές μονάδες: βαθμοί Κελσίου, km/h (m/s στις γλώσσες που τα "
                            "χρησιμοποιούν), mm"),
    "weather_imperial_help": "αγγλοσαξονικές μονάδες: βαθμοί Φαρενάιτ, mph, ίντσες",
    "weather_temp_range_help": ("η κλίμακα του διαγράμματος θερμοκρασίας: ένα τυπικό έτος εδώ "
                                "(climate), μόνο αυτή η πρόγνωση (forecast) ή -40 έως 50°C "
                                "(world). Προεπιλογή: auto, δηλαδή climate όταν το παράθυρο έχει "
                                "αρκετό ύψος"),
    "weather_no_shading_help": "χωρίς σκίαση ημέρας και νύχτας πίσω από το ωριαίο διάγραμμα",
    "weather_dewpoint_help": ("το σημείο δρόσου ως αχνή γραμμή πίσω από την ωριαία καμπύλη "
                              "θερμοκρασίας"),
    "weather_year_help": ("άνοιγμα στην προβολή έτους: μέγιστες, ελάχιστες και υετός σε σύγκριση "
                          "με τα τελευταία δέκα έτη (το v εναλλάσσει πρόγνωση / μήνα / έτος)"),
    "weather_month_help": ("άνοιγμα στις ωριαίες θερμοκρασίες του μήνα (τα βέλη αλλάζουν μήνα· το "
                           "m εναλλάσσει θερμοκρασία / απόκλιση)"),
    "weather_month_departure_help": ("άνοιγμα στις αποκλίσεις του μήνα από τον ωριαίο μέσο όρο της "
                                     "δεκαετίας"),

    "tides_metric_help": "ύψη σε μέτρα",
    "tides_imperial_help": "ύψη σε πόδια",
    "tides_location_help": ("εύρεση του πλησιέστερου σταθμού σε 'lat,lng' ή σε όνομα τόπου, αντί "
                            "για την τοποθεσία σας"),
    "tides_station_help": "κωδικός ή όνομα σταθμού (οποιουδήποτε παρόχου)",
    "tides_search_help": "αναζήτηση σταθμού και έξοδος· χωρίς ερώτημα, ό,τι και το --nearby",
    "tides_nearby_help": "λίστα των πλησιέστερων σταθμών παλίρροιας και έξοδος",
    "tides_month_help": ("άνοιγμα στην προβολή μήνα: μια γραμμή με τις παλίρροιες κάθε ημέρας (το "
                         "v εναλλάσσει τις προβολές)"),
    "tides_year_help": ("άνοιγμα στην προβολή έτους: προβλεπόμενα ημερήσια εύρη και μετρημένες "
                        "ακραίες τιμές, όπου υπάρχουν· απαιτεί πηγή με προβλέψεις για όλο το έτος"),
    "tides_makeup_help": ("άνοιγμα σε ό,τι κινεί την παλίρροια: οι αιτίες της στη διάρκεια του "
                          "μήνα, του έτους και του μακρού κύκλου της Σελήνης· απαιτεί πηγή με "
                          "προβλέψεις για όλο το έτος"),

    "sunshine_no_text_help": ("απόκρυψη του συνοδευτικού κειμένου· μένουν η τοποθεσία και το "
                              "ρολόι (εναλλαγή με t)"),
    "sunshine_year_help": ("άνοιγμα στην προβολή έτους: κάθε ημέρα του έτους ως στήλη ουρανού "
                           "ημέρας και νύχτας (το v εναλλάσσει τις προβολές)"),
    "sunshine_dst_help": ("στην προβολή έτους, οι αλλαγές ώρας ως σκαλοπάτια, με κάθε ημέρα στη "
                          "δική της διαφορά από την UTC (προεπιλογή: η σημερινή διαφορά όλο το "
                          "έτος)"),
    "sunshine_hours_help": ("{choices}\nΔιαβάζει την ημέρα με τις ώρες μιας παράδοσης. Οι ώρες "
                            "προσευχής κατά μια συγκεκριμένη σύμβαση ή σχολή, όπως το "
                            "islamic-mwl, παρατίθενται στο 'linecast hours --help'. Προεπιλογή: "
                            "οι ώρες της γλώσσας σας, αν έχει· το 'linecast hours' αποθηκεύει "
                            "μία επιλογή"),

    "moon_no_text_help": ("απόκρυψη του κειμένου της προβολής δίσκου (εναλλαγή με t· το "
                          "ημερολόγιο δεν αλλάζει)"),
    "moon_month_help": ("άνοιγμα στην προβολή μήνα: ημερολόγιο με τις φάσεις του μήνα (το v "
                        "εναλλάσσει τις προβολές)"),
    "moon_calendar_help": ("{choices}\nΠροσθέτει ένα παραδοσιακό ημερολόγιο και τις γιορτές του, "
                           "ή το Old Farmer's Almanac. Προεπιλογή: το ημερολόγιο της γλώσσας σας, "
                           "αν έχει· το 'linecast calendar' αποθηκεύει μία επιλογή"),
    "moon_week_start_help": ("η πρώτη ημέρα της εβδομάδας στην προβολή μήνα. Προεπιλογή: όποια "
                             "έχουν τα ημερολόγια της χώρας σας· το 'linecast week' αποθηκεύει "
                             "μία επιλογή"),

    "sky_facing_help": ("προς τα πού να κοιτάξετε: σημείο του ορίζοντα (N, NE, E, …) ή αζιμούθιο "
                        "σε μοίρες (προεπιλογή: η Σελήνη, αν είναι πάνω από τον ορίζοντα, αλλιώς "
                        "ένας λαμπρός πλανήτης, αλλιώς ο νότος)"),
    "sky_at_help": ("άνοιγμα σε ένα ουράνιο σώμα με το όνομα ή τον κωδικό καταλόγου του (Βέγας, "
                    "Δίας, Ωρίων, M31), με ζουμ ώστε να χωρά στην οθόνη"),
    "sky_fov_help": ("πόσες μοίρες ουρανού χωρούν στο πλάτος της οθόνης, 6 έως 236 (προεπιλογή "
                     "110· ζουμ ζωντανά με + και -)"),
    "sky_culture_help": ("{choices}\nΣχεδιάζει τους αστερισμούς και τα ονόματα αστεριών μιας "
                         "άλλης παράδοσης στη θέση εκείνων της IAU· το c τις εναλλάσσει ζωντανά. "
                         "Προεπιλογή: ο ουρανός της γλώσσας σας, αν έχει· το 'linecast culture' "
                         "αποθηκεύει μία επιλογή"),

    "radar_metric_help": ("μετρικές μονάδες: βαθμοί Κελσίου, km/h (m/s στις γλώσσες που τα "
                          "χρησιμοποιούν), χιλιόμετρα"),
    "radar_imperial_help": "αγγλοσαξονικές μονάδες: βαθμοί Φαρενάιτ, mph, μίλια",
    "radar_zoom_help": "μοίρες γεωγραφικού πλάτους από πάνω ως κάτω (προεπιλογή 6)",
    "radar_theme_help": ("{choices}\nΗ χρωματική κλίμακα της βροχής και του χιονιού· το t "
                         "επιλέγει ζωντανά. Προεπιλογή: terminal, μια κλίμακα από την παλέτα "
                         "του ίδιου του τερματικού σας"),
    "radar_layer_help": ("{choices}\nΤι δείχνει ο χάρτης: βροχή και χιόνι από το ραντάρ ή το "
                         "ωριαίο δορυφορικό μωσαϊκό των νεφών· το S εναλλάσσει ζωντανά. "
                         "Προεπιλογή: radar"),
    "radar_layers_help": ("{choices}\nΠροστίθενται: η θερμοκρασία ως απόχρωση και ο άνεμος ως "
                          "βέλη· τα 1 και 2 τα εναλλάσσουν ζωντανά. Προεπιλογή: κανένα"),
    "radar_source_help": ("librewxr, rainviewer ή iem (NEXRAD, μόνο ΗΠΑ): μία πηγή για τα καρέ, "
                          "αντί για αυτή που επιλέγεται για τον τόπο, για να συγκρίνετε τι δείχνει "
                          "η καθεμία"),

    "maps_metric_help": "μετρικές μονάδες: χιλιόμετρα και μέτρα",
    "maps_imperial_help": "αγγλοσαξονικές μονάδες: μίλια και πόδια",
    "maps_no_text_help": "απόκρυψη κεφαλίδας και υποσέλιδου (εναλλαγή με t· το f ελέγχει τις ετικέτες)",
    "maps_zoom_help": ("μοίρες γεωγραφικού πλάτους από πάνω ως κάτω (προεπιλογή 0.05 στον οδικό "
                       "χάρτη, 4 στο ανάγλυφο)"),
    # The choices beside their Greek sense, since street and terrain
    # are typed as they are
    "maps_view_help": ("street (οδικός χάρτης), terrain (ανάγλυφο εδάφους) ή now: η υδρόγειος "
                       "με το ανάγλυφο, το φως της ημέρας και τα σύννεφα, σε αργή περιστροφή, με "
                       "το κείμενο και τις ετικέτες κρυμμένα (εναλλαγή με t, f, space). Προεπιλογή: "
                       "street"),
    "maps_to_help": "διαδρομή από την αφετηρία προς έναν τόπο ή 'lat,lng'",
    "maps_from_help": "διαδρομή από έναν τόπο ή 'lat,lng' (προεπιλογή: η τοποθεσία σας)",
    "maps_profile_help": "{choices}: ο τρόπος μετακίνησης στη διαδρομή (προεπιλογή car)",

    "completion_description": ("Εκτύπωση σεναρίου αυτόματης συμπλήρωσης για το κέλυφος, για κάθε "
                               "εντολή, επιλογή και σύντομη εντολή"),
    "completion_epilog": ("Bash και zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: αποθηκεύστε το σενάριο στο "
                          "~/.config/nushell/completions και φορτώστε το με `use` από το "
                          "config.nu· καλύπτει τις σύντομες εντολές που έχει δημιουργήσει ως "
                          "τότε το `linecast link`."),
    "completion_shell_help": "bash, zsh, fish ή nu (nushell)",
    "completion_unknown_shell": "linecast completion: άγνωστο κέλυφος '{shell}'",
    "completion_shells": "Αναμενόταν ένα από: {shells}",

    "link_description": "Δημιουργία (ή αφαίρεση) των σύντομων εντολών ως συνδέσμων προς το linecast",
    "link_dir_help": "πού θα μπουν οι σύνδεσμοι (προεπιλογή: δίπλα στο linecast)",
    "link_remove_help": "αφαίρεση των συνδέσμων που δημιούργησε αυτή η εντολή",
    "link_in": "στο {directory}:",
    "link_linked": "{name}: σύνδεσμος προς το linecast",
    "link_copied": "{name}: αντίγραφο του linecast",
    "link_kept": "ήδη συνδεδεμένες: {names}",
    "link_refused": ("{name}: εδώ είναι εγκατεστημένο κάτι άλλο, δεν το αγγίξαμε (εναλλακτικά: "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "Ο κατάλογος {directory} δεν είναι στο PATH σας.",
    "link_removed": "αφαιρέθηκαν: {names}",
    "link_none_removed": "τίποτα για αφαίρεση",
    "link_not_ours": "{name}: δεν είναι σύνδεσμος προς το linecast, δεν το αγγίξαμε",
    "link_no_binary": ("Το linecast link χρειάζεται το εγκατεστημένο εκτελέσιμο linecast· "
                       "εκτελέστε το ως `linecast link`, όχι μέσω python -m."),
    "link_not_a_directory": "Το {directory} δεν είναι κατάλογος.",
    "link_cannot_write": ("Δεν είναι δυνατή η εγγραφή στο {directory}: {reason}. Με το --dir οι "
                          "σύνδεσμοι μπαίνουν σε δικό σας κατάλογο στο PATH, όπως το ~/.local/bin."),

    "unknown_command": "linecast: άγνωστη εντολή '{command}'",
    "did_you_mean": "Μήπως εννοούσατε '{command}';",
    "run_help": "Εκτελέστε 'linecast --help' για οδηγίες χρήσης.",
    "place_not_found": "Δεν βρέθηκαν τοποθεσίες για «{query}».",
    "place_off_planet": ("Το «{query}» δεν βρίσκεται στον πλανήτη: το γεωγραφικό πλάτος είναι από "
                         "-90 έως 90 και το μήκος από -180 έως 180."),
    "search_failed": "Η αναζήτηση απέτυχε: {error}",
    "location_unknown": "Δεν ήταν δυνατός ο προσδιορισμός της τοποθεσίας.",
    "weather_unavailable": "Δεν ήταν δυνατή η λήψη μετεωρολογικών δεδομένων.",
    # "ή:" padded to the width of "Χρήση:"
    "search_usage_flag": "Χρήση: {prog} --location LAT,LNG",
    "search_usage_or": "    ή: linecast location set LAT,LNG",
    "search_usage": "Χρήση: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: μη έγκυρο προφίλ '{profile}' — επιλέξτε {choices}",
    "maps_geocoder_unreachable": "maps: καμία υπηρεσία γεωκωδικοποίησης δεν ήταν διαθέσιμη για το {flag}",
    "radar_unknown_theme": "Άγνωστο θέμα ραντάρ «{theme}». Θέματα: {themes}.",
    "radar_unknown_layers": "Άγνωστο επίπεδο ραντάρ στο «{layers}». Επίπεδα: temp, wind.",
    "radar_unknown_layer": "Άγνωστο επίπεδο ραντάρ. Επίπεδα: radar, satellite.",
    "radar_unknown_source": "Άγνωστη πηγή ραντάρ. Πηγές: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "δεν είναι κατεύθυνση: {text}",
    "sky_not_found": "δεν υπάρχει τίποτα στον ουρανό με το όνομα {name}",
    # After a colon: "εννοούσατε Αφροδίτη" would want "την Αφροδίτη"
    "sky_not_found_near": "δεν υπάρχει τίποτα στον ουρανό με το όνομα {name}· μήπως εννοούσατε: {near};",
    "tides_no_station_matching": ("Δεν βρέθηκαν σταθμοί για «{query}». Δοκιμάστε `linecast tides "
                                  "--nearby` για τη λίστα των πλησιέστερων σταθμών."),
    "tides_location_unknown": ("Δεν ήταν δυνατός ο προσδιορισμός της τοποθεσίας για την εύρεση "
                               "σταθμού παλίρροιας."),
    "tides_no_station": ("Δεν υπάρχει σταθμός παλίρροιας σε ακτίνα 100 ναυτικών μιλίων και το "
                         "παγκόσμιο μοντέλο παλίρροιας δεν καλύπτει αυτό το σημείο (ενδοχώρα;)."),
    "tides_no_station_try": ("Δοκιμάστε `linecast tides --nearby` για τη λίστα των πλησιέστερων "
                             "σταθμών ή `linecast tides --station <id or name>`."),
    "tides_tidecheck_hint": ("Για περισσότερους σταθμούς, ορίστε το LINECAST_TIDECHECK_KEY "
                             "(δωρεάν στο tidecheck.com)."),
    "tides_view_unavailable": ("Το {flag} δεν είναι διαθέσιμο για τον σταθμό {station}: αυτή η "
                               "πηγή δεν έχει προβλέψεις για όλο το έτος· δοκιμάστε --month"),
    "tides_nearest": "Πλησιέστεροι σταθμοί παλίρροιας:",
    "tides_more_stations": "... και {n} ακόμη",
    "tides_station_hint": "Με `linecast tides --station <id or name>` βλέπετε έναν από αυτούς.",
    "unit_km": "km",
    "unit_mi": "mi",
    "tidecheck_used": "TideCheck: χρησιμοποιήθηκαν σήμερα {used} από τα {limit} δωρεάν αιτήματα (UTC)",
    "tidecheck_used_one": "TideCheck: χρησιμοποιήθηκε σήμερα {used} από τα {limit} δωρεάν αιτήματα (UTC)",
    "tidecheck_spent": ("TideCheck: εξαντλήθηκαν σήμερα και τα {limit} δωρεάν αιτήματα (UTC)· μόνο "
                        "αποθηκευμένα αποτελέσματα μέχρι να μηδενιστούν"),
    "tidecheck_sent": "TideCheck: στάλθηκαν σήμερα {used} αιτήματα (UTC)",
    "tidecheck_sent_one": "TideCheck: στάλθηκε σήμερα {used} αίτημα (UTC)",

    "doctor_description": ("Εμφάνιση του πού κρατά το linecast τα αρχεία του, τι βλέπει από το "
                           "τερματικό και ποιοι πάροχοι απαντούν"),
    "doctor_offline_help": "παράλειψη του ελέγχου των παρόχων",
    "doctor_json_help": "η ίδια αναφορά ως ένα αντικείμενο JSON, για αναφορές σφαλμάτων",

    # The bracket's word for a value the command saved: the ρύθμιση is
    # fixed
    "setting_fixed": "σταθερή",
    "setting_overridden": "Η αποθηκευμένη ρύθμιση ({saved}) παρακάμπτεται από το {source}.",
    "setting_run_to_fix": "Για να την ορίσετε σταθερά, εκτελέστε {commands}.",
    "setting_run_to_fix_one": "Για να ορίσετε σταθερά ένα από αυτά, εκτελέστε {commands}.",
    "setting_run_auto_default": "Εκτελέστε '{command}' για επιστροφή στην προεπιλογή.",
    "setting_run_auto_again": "Εκτελέστε '{command}' για να ακολουθεί ξανά τη γλώσσα.",
    "setting_run_auto_instead": "Εκτελέστε '{command}' για να ακολουθεί αντί γι' αυτό τη γλώσσα.",
    "setting_help_show": "εμφάνιση της τρέχουσας ρύθμισης {name} (προεπιλογή)",
    "setting_help_auto_language": "διαγραφή της αποθηκευμένης ρύθμισης, ώστε να ακολουθείται η γλώσσα",
    "config_unsaved": "Δεν ήταν δυνατή η αποθήκευση των ρυθμίσεων στο {path}: {reason}",
    "config_unreadable": ("δεν ήταν δυνατή η ανάγνωσή του ({error})· διορθώστε το ή αφαιρέστε το "
                          "και δοκιμάστε ξανά"),
    "config_not_object": ("δεν περιέχει αντικείμενο JSON· διορθώστε το ή αφαιρέστε το και "
                          "δοκιμάστε ξανά"),

    "location_description": ("Εμφάνιση ή ορισμός σταθερής τοποθεσίας, που υπερισχύει του "
                             "γεωεντοπισμού IP"),
    "location_help_set": "αποθήκευση σταθερής τοποθεσίας",
    "location_help_place": "όνομα τόπου ή 'lat,lng'",
    "location_help_auto": "διαγραφή της σταθερής τοποθεσίας και χρήση γεωεντοπισμού IP",
    "location_help_search": "λίστα τόπων που ταιριάζουν σε ένα ερώτημα",
    "location_help_query": "μέρος του ονόματος ενός τόπου",
    "location_auto_tag": "auto (γεωεντοπισμός IP)",
    "location_run_auto": "Εκτελέστε 'linecast location auto' για επιστροφή στον γεωεντοπισμό IP.",
    "location_set": "Η τοποθεσία ορίστηκε: {label} ({latlng})",
    "location_auto": "Η τοποθεσία ορίστηκε σε auto (γεωεντοπισμός IP)",

    "language_description": "Εμφάνιση ή ορισμός της γλώσσας του linecast",
    "language_help_action": ("εμφάνιση της τρέχουσας γλώσσας (προεπιλογή), αποθήκευση ενός "
                             "κωδικού γλώσσας, ή auto για να ακολουθείται η γλώσσα του τερματικού"),
    "language_epilog": ("Γλώσσες: {codes}· οι περιφερειακές παραλλαγές {variants}. Δεκτό είναι "
                        "και το όνομα μιας τοπικής ρύθμισης (το zh-TW είναι zh-Hant, το pt_BR "
                        "είναι pt), και κάθε άλλος κωδικός δύο γραμμάτων κρατιέται για τους "
                        "παρόχους που δημοσιεύουν σε αυτή τη γλώσσα (όπως οι προειδοποιήσεις της "
                        "Ινδίας), ενώ τα υπόλοιπα μένουν στα αγγλικά."),
    "language_invalid": "Το '{value}' δεν είναι κωδικός γλώσσας· επιλέξτε από: {codes}",
    "language_unspoken": ("δεν είναι γλώσσα του linecast, άρα αγγλικά, εκτός όπου τη διαθέτει "
                          "κάποιος πάροχος"),
    "language_default": "προεπιλογή",
    "language_pick": "Εκτελέστε 'linecast language <code>' για να επιλέξετε μία από:",
    "language_variants": "ή μια περιφερειακή παραλλαγή:",
    "language_run_auto": "Εκτελέστε 'linecast language auto' για να ακολουθείται η γλώσσα του τερματικού.",
    "language_set": "Η γλώσσα ορίστηκε: {code} ({name})",
    "language_auto_locale": "Η γλώσσα ορίστηκε σε auto ({code} {name}, από το {source})",
    "language_auto_english": "Η γλώσσα ορίστηκε σε auto (αγγλικά)",

    "units_description": "Εμφάνιση ή ορισμός των προτιμώμενων μονάδων μέτρησης",
    "units_help_metric": "βαθμοί Κελσίου, km/h (m/s σε ορισμένες γλώσσες), mm και μέτρα παντού",
    "units_help_imperial": "βαθμοί Φαρενάιτ, mph, ίντσες και πόδια παντού",
    "units_help_auto": "διαγραφή των αποθηκευμένων μονάδων και χρήση εκείνων της χώρας σας",
    "units_auto_unknown": "auto: άγνωστη χώρα, άρα metric",
    "units_set_metric": "Οι μονάδες ορίστηκαν σε metric (βαθμοί Κελσίου, km/h ή m/s, mm, μέτρα)",
    "units_set_imperial": "Οι μονάδες ορίστηκαν σε imperial (βαθμοί Φαρενάιτ, mph, ίντσες, πόδια)",
    "units_auto": "Οι μονάδες ορίστηκαν σε auto (metric· imperial στις ΗΠΑ)",

    "wind_description": ("Εμφάνιση ή ορισμός της μονάδας ταχύτητας ανέμου στις εντολές weather "
                         "και radar"),
    "wind_help_kmh": "χιλιόμετρα ανά ώρα, ανεξάρτητα από τις άλλες μονάδες",
    "wind_help_ms": "μέτρα ανά δευτερόλεπτο, ανεξάρτητα από τις άλλες μονάδες",
    "wind_help_mph": "μίλια ανά ώρα, ανεξάρτητα από τις άλλες μονάδες",
    "wind_help_kn": "κόμβοι, ανεξάρτητα από τις άλλες μονάδες",
    "wind_help_auto": ("διαγραφή της αποθηκευμένης μονάδας ανέμου, ώστε να ακολουθεί τις μονάδες "
                       "και τη γλώσσα"),
    # γλώσσα added before the code, which reads bare otherwise
    "wind_auto_tag": "auto: μονάδες {units}, γλώσσα {code}",
    "wind_set": "Η ταχύτητα ανέμου ορίστηκε σε {unit}",
    "wind_auto": "Η ταχύτητα ανέμου ορίστηκε σε auto (ακολουθεί τις μονάδες και τη γλώσσα)",

    "clock_description": "Εμφάνιση ή ορισμός της προτιμώμενης μορφής ώρας (12ωρη ή 24ωρη)",
    "clock_help_12": "12ωρο ρολόι παντού",
    "clock_help_24": "24ωρο ρολόι παντού",
    "clock_help_auto": "διαγραφή της αποθηκευμένης μορφής ώρας και χρήση εκείνης της χώρας σας",
    "clock_value": "{n}ωρο",
    "clock_auto_unknown": "auto: άγνωστη χώρα, άρα 24ωρο",
    "clock_set": "Το ρολόι ορίστηκε σε {n}ωρο",
    "clock_auto": "Το ρολόι ορίστηκε σε auto (ακολουθεί τη χώρα)",

    "week_description": ("Εμφάνιση ή ορισμός της πρώτης ημέρας της εβδομάδας στη μηνιαία προβολή "
                         "της Σελήνης"),
    "week_help_monday": "η εβδομάδα αρχίζει παντού τη Δευτέρα",
    "week_help_sunday": "η εβδομάδα αρχίζει παντού την Κυριακή",
    "week_help_saturday": "η εβδομάδα αρχίζει παντού το Σάββατο",
    "week_help_auto": "διαγραφή της αποθηκευμένης εβδομάδας και χρήση εκείνης της χώρας σας",
    "week_auto_unknown": "auto: άγνωστη χώρα, άρα monday",
    "week_set": "Η πρώτη ημέρα της εβδομάδας ορίστηκε: {week}",
    "week_auto": "Η εβδομάδα ορίστηκε σε auto (ακολουθεί τη χώρα)",

    "dewpoint_description": "Εμφάνιση ή ορισμός της γραμμής σημείου δρόσου στο ωριαίο διάγραμμα",
    "dewpoint_help_off": "χωρίς γραμμή σημείου δρόσου στο ωριαίο διάγραμμα",
    "dewpoint_help_on": "το σημείο δρόσου ως αχνή γραμμή πίσω από την ωριαία καμπύλη θερμοκρασίας",
    "dewpoint_help_auto": "διαγραφή της αποθηκευμένης ρύθμισης (προεπιλογή: off)",
    "dewpoint_set": "Η γραμμή σημείου δρόσου ορίστηκε σε {value}",
    "dewpoint_auto": "Η γραμμή σημείου δρόσου ορίστηκε σε auto (προεπιλογή: off)",

    "dates_description": "Εμφάνιση ή ορισμός του ημερολογίου στο οποίο γράφονται οι ημερομηνίες",
    "dates_help_gregorian": "γρηγοριανές ημερομηνίες σε κάθε γλώσσα",
    "dates_help_solar_hijri": ("ημερομηνίες του ηλιακού ημερολογίου της Εγίρας, του πολιτικού "
                               "ημερολογίου του Ιράν, σε κάθε γλώσσα"),
    "dates_auto_tag": "auto: solar-hijri με --lang fa, αλλιώς gregorian",
    "dates_set": "Οι ημερομηνίες ορίστηκαν στο ημερολόγιο {choice} σε κάθε γλώσσα",
    "dates_auto": "Οι ημερομηνίες ορίστηκαν σε auto (solar-hijri με --lang fa, αλλιώς gregorian)",

    "digits_description": "Εμφάνιση ή ορισμός των ψηφίων με τα οποία γράφονται οι αριθμοί",
    "digits_help_latin": "0-9 σε κάθε γλώσσα",
    "digits_help_native": ("τα ψηφία της ίδιας της γλώσσας (περσικά ۰-۹ στα περσικά)· οι γλώσσες "
                           "χωρίς δικά τους δεν επηρεάζονται"),
    "digits_auto_tag": "auto: τα ψηφία της γλώσσας, όπου έχει δικά της, αλλιώς 0-9",
    "digits_set_latin": "Τα ψηφία ορίστηκαν σε 0-9 σε κάθε γλώσσα",
    "digits_set_native": "Τα ψηφία ορίστηκαν στα ψηφία κάθε γλώσσας, όπου έχει δικά της",
    "digits_auto": ("Τα ψηφία ορίστηκαν σε auto (τα ψηφία της γλώσσας, όπου έχει δικά της, "
                    "αλλιώς 0-9)"),

    "icons_description": "Εμφάνιση ή ορισμός του προτιμώμενου συνόλου εικονιδίων",
    "icons_help_nerd": "σύμβολα Nerd Font παντού (η γραμματοσειρά σας πρέπει να είναι Nerd Font)",
    "icons_help_emoji": "τυπικά emoji παντού",
    "icons_help_plain": "απλό Unicode παντού",
    "icons_help_auto": "διαγραφή των αποθηκευμένων εικονιδίων και ανίχνευση από το τερματικό",
    "icons_detected": ("Ανιχνεύτηκε από το τερματικό· όταν η έξοδος διοχετεύεται σε pipe, είναι "
                       "πάντα plain."),
    "icons_set_nerd": "Τα εικονίδια ορίστηκαν σε nerd (σύμβολα Nerd Font)",
    "icons_set_emoji": "Τα εικονίδια ορίστηκαν σε emoji (τυπικά emoji)",
    "icons_set_plain": "Τα εικονίδια ορίστηκαν σε plain (απλό Unicode)",
    "icons_auto": "Τα εικονίδια ορίστηκαν σε auto (ανίχνευση από το τερματικό)",

    "calendar_description": "Εμφάνιση ή ορισμός του παραδοσιακού ημερολογίου που ακολουθεί η Σελήνη",
    "calendar_help_chinese": "农历 — μήνες από τις νέες σελήνες σε UTC+8",
    "calendar_help_japanese": "旧暦 — οι ίδιοι κανόνες σε UTC+9",
    "calendar_help_korean": "음력 — οι ίδιοι κανόνες σε UTC+9",
    "calendar_help_vietnamese": "âm lịch — οι ίδιοι κανόνες σε UTC+7",
    "calendar_help_thai": "จันทรคติไทย — η αριθμητική Suriyayart, με τις วันพระ και τις γιορτές",
    "calendar_help_hawaiian": ("Kaulana Mahina — οι νύχτες μετρημένες από τον πρώτο ορατό μηνίσκο "
                               "πάνω από τη Χαβάη"),
    # Χαβάη, Αμερικανική Σαμόα, Πάγκο Πάγκο, Γκουάμ and Χαγκάτνια are the
    # Greek Wikipedia's titles, as calendar_set_samoan and _chamorro name
    # the islands
    "calendar_help_samoan": ("Αμερικανική Σαμόα — οι νύχτες μετρημένες από τον πρώτο ορατό "
                             "μηνίσκο πάνω από το Πάγκο Πάγκο"),
    "calendar_help_chamorro": ("Γκουάμ — οι νύχτες μετρημένες από τον πρώτο ορατό μηνίσκο πάνω από "
                               "τη Χαγκάτνια"),
    "calendar_help_refaluwasch": "CNMI — οι ίδιες νύχτες, με τα ονόματα CHamoru και Refaluwasch μαζί",
    # The festivals by the names the moon panel gives them
    "calendar_help_islamic": ("Umm al-Qura — η ημερομηνία της Εγίρας κατά τον πολιτικό κανόνα της "
                              "Σαουδικής Αραβίας, με το Ραμαζάνι, τα δύο Ιντ και τις άλλες εορτές"),
    "calendar_help_hebrew": ("Εβραϊκό — η ημερομηνία κατά το σταθερό ημερολόγιο, με το Ρος Ασανά, "
                             "το Εβραϊκό Πάσχα και τις άλλες γιορτές"),
    "calendar_help_icelandic": ("Misseristal — οι εβδομάδες του καλοκαιριού και του χειμώνα του "
                                "παλιού ισλανδικού ημερολογίου, οι μήνες του από τον Harpa ως τον "
                                "Einmánuður και οι ημέρες και οι σελήνες του που έχουν όνομα"),
    "calendar_help_almanac": ("Old Farmer's Almanac — κηπουρική με βάση τη Σελήνη και "
                              "ηλιοσεληνιακές περίοδοι"),
    "calendar_help_none": "χωρίς γραμμές ημερολογίου, ανεξάρτητα από τη γλώσσα",
    "calendar_help_auto": "διαγραφή του αποθηκευμένου ημερολογίου, ώστε να ακολουθείται η γλώσσα",
    "calendar_natural": ("chinese με --lang zh, japanese με ja, korean με ko, vietnamese με vi, "
                         "thai με th, islamic με fa, ar ή ur, hebrew με he, icelandic με is· αλλιώς "
                         "none"),
    "calendar_set_none": ("Το ημερολόγιο απενεργοποιήθηκε· ο πίνακας της Σελήνης κρατά μόνο τις "
                          "γραμμές της φάσης"),
    "calendar_set_lunisolar": ("Το ημερολόγιο ορίστηκε σε {choice}: η Σελήνη δείχνει τη "
                               "σεληνιακή ημερομηνία, τον ηλιακό όρο και την επόμενη γιορτή σε "
                               "κάθε γλώσσα"),
    "calendar_set_hawaiian": ("Το ημερολόγιο ορίστηκε σε {choice}: η Σελήνη δίνει το όνομα κάθε "
                              "νύχτας — το pō mahina, το anahulu του και τη συμβουλή του — σε κάθε "
                              "γλώσσα"),
    "calendar_set_samoan": ("Το ημερολόγιο ορίστηκε σε {choice}: η Σελήνη δίνει το όνομα κάθε "
                            "νύχτας κατά το σεληνιακό ημερολόγιο της Αμερικανικής Σαμόα — από "
                            "Masina Fou έως Masina Maunā — σε κάθε γλώσσα"),
    "calendar_set_chamorro": ("Το ημερολόγιο ορίστηκε σε {choice}: η Σελήνη δίνει το όνομα κάθε "
                              "νύχτας κατά το σεληνιακό ημερολόγιο του Γκουάμ — από Sinahen Håcha "
                              "έως Sinahi — σε κάθε γλώσσα"),
    "calendar_set_refaluwasch": ("Το ημερολόγιο ορίστηκε σε {choice}: η Σελήνη δίνει το όνομα κάθε "
                                 "νύχτας κατά το σεληνιακό ημερολόγιο των Βόρειων Μαριανών (CNMI), "
                                 "το όνομα CHamoru με το Refaluwasch δίπλα του, σε κάθε γλώσσα"),
    "calendar_set_islamic": ("Το ημερολόγιο ορίστηκε σε {choice}: η Σελήνη δείχνει την ημερομηνία "
                             "της Εγίρας κατά το ημερολόγιο Umm al-Qura, τον επόμενο μήνα και την "
                             "επόμενη εορτή σε κάθε γλώσσα"),
    "calendar_set_hebrew": ("Το ημερολόγιο ορίστηκε σε {choice}: η Σελήνη δείχνει την εβραϊκή "
                            "ημερομηνία, τον επόμενο μήνα και την επόμενη γιορτή σε κάθε γλώσσα"),
    "calendar_set_icelandic": ("Το ημερολόγιο ορίστηκε σε {choice}: η Σελήνη δείχνει την εβδομάδα "
                               "του καλοκαιριού ή του χειμώνα, τον μήνα και τις ημέρες και τις "
                               "σελήνες με όνομα του παλιού ισλανδικού ημερολογίου σε κάθε γλώσσα"),
    "calendar_set_thai": ("Το ημερολόγιο ορίστηκε σε {choice}: η Σελήνη δείχνει τη σεληνιακή "
                          "ημερομηνία, την επόμενη วันพระ και την επόμενη γιορτή σε κάθε γλώσσα"),
    "calendar_set_almanac": ("Το ημερολόγιο ορίστηκε σε {choice}: η Σελήνη δείχνει τον κανόνα "
                             "κηπουρικής του Old Farmer's Almanac και τις ηλιοσεληνιακές περιόδους "
                             "της ημέρας σε κάθε γλώσσα"),
    "calendar_auto": ("Το ημερολόγιο ορίστηκε σε auto (chinese με --lang zh, japanese με ja, "
                      "korean με ko, vietnamese με vi, thai με th, islamic με fa, ar ή ur, hebrew με "
                      "he, icelandic με is· αλλιώς none)"),

    # The Hebrew, Latin and Japanese words and the prayers' names stay as
    # English writes them, as the hours' marks do in Greek
    "hours_description": ("Εμφάνιση ή ορισμός του συστήματος ωρών με το οποίο το sunshine "
                          "διαβάζει την ημέρα"),
    "hours_help_halachic": ("τα zmanim κατά τον Gr\"a: από την ανατολή ως τη δύση σε δώδεκα, με τα "
                            "ορόσημα της ημέρας"),
    "hours_help_halachic_mga": ("τα zmanim κατά τον Magen Avraham: από το alot ως το tzeit, "
                                "εβδομήντα δύο λεπτά πριν και μετά"),
    "hours_help_roman": "δώδεκα horae τη μέρα, τέσσερις vigiliae τη νύχτα",
    "hours_help_japanese": "不定時法 — έξι koku ημέρας και έξι νύχτας, κατά τις καμπάνες του Έντο",
    "hours_help_islamic": ("οι ώρες προσευχής, από το Fajr ως το Isha, κατά τη σύμβαση της χώρας, "
                           "και η νηστεία του Ραμαζανιού"),
    "hours_help_islamic_hanafi": "το ίδιο, με το Asr της σχολής Hanafi",
    "hours_help_islamic_shafii": "το ίδιο, με το Asr της σχολής Shafi'i",
    "hours_help_method": "η σύμβαση {name}",
    "hours_help_swahili": "ώρα σουαχίλι: saa 1 asubuhi στις επτά το πρωί, saa 1 usiku στις επτά το βράδυ",
    "hours_help_none": "χωρίς ώρες, ανεξάρτητα από τη γλώσσα",
    "hours_help_auto": "διαγραφή των αποθηκευμένων ωρών, ώστε να ακολουθείται η γλώσσα",
    "hours_natural": "swahili με --lang sw, αλλιώς none",
    "hours_run_to_choose": "Εκτελέστε {commands} για να διαβάζετε την ημέρα με ένα από αυτά.",
    "hours_run_auto": "Εκτελέστε '{command}' για να διαγράψετε τη ρύθμιση.",
    "hours_set_none": "Οι ώρες απενεργοποιήθηκαν· το sunshine κρατά το πολιτικό ρολόι",
    "hours_set_halachic": ("Οι ώρες ορίστηκαν σε {choice}: το sunshine διαβάζει την ημέρα με τα "
                           "zmanim κατά τον Gr\"a: δώδεκα ώρες από την ανατολή ως τη δύση, και τα "
                           "ορόσημα της ημέρας από το alot ως το tzeit"),
    "hours_set_halachic_mga": ("Οι ώρες ορίστηκαν σε {choice}: το sunshine διαβάζει την ημέρα με "
                               "τα zmanim κατά τον Magen Avraham: δώδεκα ώρες από το alot ως το "
                               "tzeit, εβδομήντα δύο λεπτά πριν από την ανατολή και μετά τη δύση "
                               "του Ήλιου"),
    "hours_set_roman": ("Οι ώρες ορίστηκαν σε {choice}: το sunshine διαβάζει την ημέρα με τις "
                        "δώδεκα horae της ημέρας και τις τέσσερις vigiliae της νύχτας"),
    "hours_set_japanese": ("Οι ώρες ορίστηκαν σε {choice}: το sunshine διαβάζει την ημέρα με τα έξι "
                           "koku της ημέρας και της νύχτας, από 明六つ έως 暮六つ, όπως τα χτυπούσαν "
                           "οι καμπάνες του Έντο"),
    "hours_set_islamic": ("Οι ώρες ορίστηκαν σε {choice}: το sunshine διαβάζει την ημέρα με τις "
                          "ώρες προσευχής, από το Fajr ως το Isha, κατά τη σύμβαση της χώρας, και "
                          "τη νηστεία του Ραμαζανιού"),
    "hours_set_swahili": ("Οι ώρες ορίστηκαν σε {choice}: το sunshine διαβάζει την ημέρα με την "
                          "ώρα σουαχίλι: δώδεκα ώρες από τις έξι το πρωί και δώδεκα από τις έξι "
                          "το βράδυ, με το saa 1 asubuhi στις επτά"),
    "hours_set_islamic_hanafi": ("Οι ώρες ορίστηκαν σε {choice}: το sunshine διαβάζει την ημέρα με "
                                 "τις ώρες προσευχής, με το μεταγενέστερο Asr της σχολής Hanafi"),
    "hours_set_islamic_shafii": ("Οι ώρες ορίστηκαν σε {choice}: το sunshine διαβάζει την ημέρα με "
                                 "τις ώρες προσευχής, με το Asr της σχολής Shafi'i, ανεξάρτητα από "
                                 "τη χώρα"),
    "hours_set_method": ("Οι ώρες ορίστηκαν σε {choice}: το sunshine διαβάζει την ημέρα με τις ώρες "
                         "προσευχής κατά τη σύμβαση {name}, ανεξάρτητα από τη χώρα"),
    "hours_auto": "Οι ώρες ορίστηκαν σε auto (swahili με --lang sw, αλλιώς none)",

    "culture_description": ("Εμφάνιση ή ορισμός της ουράνιας παράδοσης της εντολής sky: ποιας "
                            "παράδοσης τους αστερισμούς και τα ονόματα αστεριών χρησιμοποιεί"),
    "culture_help_none": "ο ουρανός της IAU, ανεξάρτητα από τη γλώσσα",
    "culture_help_auto": "διαγραφή της αποθηκευμένης παράδοσης, ώστε να ακολουθείται η γλώσσα",
    "culture_natural": "chinese με --lang zh· αλλιώς ο ουρανός της IAU",
    "culture_run_to_fix": ("Εκτελέστε 'linecast culture NAME' για να ορίσετε σταθερά μία· το "
                           "'linecast culture --help' τις απαριθμεί."),
    "culture_set_none": ("Η παράδοση απενεργοποιήθηκε· ο ουρανός κρατά τους αστερισμούς και τα "
                         "ονόματα της IAU"),
    # The culture's name is a feminine adjective in SKY_CULTURES; in
    # quotes after παράδοση it reads as a title
    "culture_set": ("Η παράδοση ορίστηκε σε {choice}: ο ουρανός σχεδιάζει τους αστερισμούς και τα "
                    "ονόματα αστεριών της παράδοσης «{title}» σε κάθε γλώσσα"),
    "culture_auto": "Η παράδοση ορίστηκε σε auto (chinese με --lang zh· αλλιώς ο ουρανός της IAU)",
}


DOCTOR = {
    "paths": "διαδρομές",
    "terminal": "τερματικό",
    "preferences": "προτιμήσεις",
    "environment": "περιβάλλον",
    "providers": "πάροχοι",
    "version": "έκδοση",
    "platform": "πλατφόρμα",
    "install": "εγκατάσταση",
    "settings": "ρυθμίσεις",
    "cache": "προσωρινή μνήμη",
    "map_tiles": "πλακίδια χάρτη",
    "color": "χρώμα",
    "size": "μέγεθος",
    "icons": "εικονίδια",
    "glyph_check": "έλεγχος συμβόλων",
    "glyph_width": "πλάτος συμβόλων",
    "theme": "θέμα",
    "right_to_left": "δεξιά προς αριστερά",
    "script_check": "έλεγχος γραφής",
    "units": "μονάδες",
    "wind": "άνεμος",
    "clock": "ρολόι",
    "dewpoint": "σημείο δρόσου",
    "week": "εβδομάδα",
    "dates": "ημερομηνίες",
    "digits": "ψηφία",
    "location": "τοποθεσία",
    "language": "γλώσσα",
    "calendar": "ημερολόγιο",
    "culture": "παράδοση",
    "hours": "ώρες",
    "install_temporary": "προσωρινή (get.sh)· `pip install linecast` για μόνιμη εγκατάσταση",
    "settings_exists": "υπάρχει· {keys}",
    "settings_ignored": "{name} (αγνοείται)",
    "settings_no_keys": "χωρίς κλειδιά",
    "not_created": "δεν έχει δημιουργηθεί ακόμη",
    "cache_exists": "υπάρχει· {count} αρχεία, {size}",
    "cache_exists_one": "υπάρχει· {count} αρχείο, {size}",
    "more_than": "πάνω από {count}",
    "cache_writable": "εγγράψιμη",
    "cache_not_writable": "ΜΗ εγγράψιμη ({reason})",
    "map_tiles_size": "{size} από αυτά (όριο {cap}, καθαρίζεται όταν ξεκινά το maps)",
    "cache_legacy": "η παλαιότερη θέση· το ~/Library/Caches/linecast αναλαμβάνει μόλις αφαιρεθεί αυτή",
    "size_unknown": "άγνωστο (όχι τερματικό)",
    "unset": "δεν έχει οριστεί",
    "set": "έχει οριστεί",
    "not_tty": "το stdout δεν είναι tty",
    "theme_classic": "σταθερή παλέτα (--classic-colors)",
    "theme_probed": "παλέτα του τερματικού (ανιχνεύτηκε)",
    "theme_not_tty": "σταθερή παλέτα (χωρίς ανίχνευση: το stdout δεν είναι tty)",
    "theme_no_answer": "σταθερή παλέτα (το τερματικό δεν απάντησε στην ανίχνευση)",
    "theme_tmux": "μέσα σε {name}· η προώθηση της παλέτας του τερματικού απαιτεί tmux 3.6 ή νεότερο",
    "icons_nerd": "nerd font (αυτό το τερματικό έχει ενσωματωμένα τα σύμβολα)",
    "icons_emoji": ("emoji (διαδραστικό τερματικό· εκτελέστε 'linecast icons nerd' αν η "
                    "γραμματοσειρά σας είναι Nerd Font)"),
    "icons_plain_not_tty": "plain (το stdout δεν είναι tty)",
    "icons_plain_console": ("plain (δεν είναι γνωστό ότι αυτή η κονσόλα σχεδιάζει emoji· το "
                            "'linecast icons' επιλέγει σύνολο)"),
    "glyphs_measured": "οι απαντήσεις του ίδιου του τερματικού",
    "glyphs_assumed": "εκτίμηση· το τερματικό δεν απάντησε στην ανίχνευση",
    "bidi_off": "χωρίς διάταξη (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("το τερματικό (LINECAST_BIDI=terminal) διατάσσει κάθε τμήμα και ενώνει "
                          "τα γράμματα, στη θέση που του δίνει το linecast"),
    "bidi_terminal_known": ("το {terminal} διατάσσει κάθε τμήμα και ενώνει τα γράμματα, στη θέση "
                            "που του δίνει το linecast"),
    "bidi_misplaces": ("το {terminal} σχεδιάζει ό,τι ακολουθεί κείμενο από δεξιά προς αριστερά πιο "
                       "δεξιά απ' όσο πρέπει, κάτι που το linecast δεν μπορεί να διορθώσει: για "
                       "περσικά, αραβικά ή εβραϊκά, χρησιμοποιήστε άλλο τερματικό"),
    "bidi_reads_backwards": ("αν τα περσικά, τα αραβικά ή τα εβραϊκά διαβάζονται ανάποδα, η "
                             "απόδοση bidi του ίδιου του τερματικού είναι απενεργοποιημένη: "
                             "ορίστε LINECAST_BIDI=linecast"),
    "bidi_linecast": ("το linecast διατάσσει και ενώνει τα γράμματα, και ζητά από το τερματικό να "
                      "τα σχεδιάσει όπως τα στέλνει"),
    "bidi_tmux": ("μέσα στο tmux το αίτημα φτάνει στο εξωτερικό τερματικό μόνο με 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "παλίρροιες {units} ({source})",
    "joiner": " · ",
    "location_auto": "auto (γεωεντοπισμός IP)",
    "nothing_set": "δεν έχει οριστεί τίποτα",
    "providers_skipped": "παραλείφθηκε (--offline)",
}
