"""Canadian French: only the words that differ from fr.py.

A key left out here reads as in French, then English.
"""


LANGUAGE_NAME = "Français canadien"


HELP = {
            "key_wheel": "roulette",
            "target": "aller à l’objet; puis à son lever",
}


WEATHER = {
               "chance": "{p} de probabilité",
               "chance_of": "{p} de probabilité de {what}",
               "alerts_stale": "Dernière mise à jour des alertes : {when}; impossible de vérifier s'il y en a de nouvelles.",
               "forecast_stale": "Cette prévision date de {day}; impossible d'en obtenir une plus récente.",
               "forecast_stale_at": "Cette prévision date de {day}; impossible d'en obtenir une plus récente à {time}.",
               "then_morning": "le matin",
               "then_later_morning": "plus tard en matinée",
               "then_afternoon": "en après-midi",
               "then_later_afternoon": "plus tard en après-midi",
               "then_evening": "en soirée",
               "then_later_evening": "plus tard en soirée",
               "freeze_tonight": "gel {time}, jusqu'à {temp}",
               "freeze_light": "gel {time}",
               "will_be_then": "Le maximum sera {comparison}",
               "tomorrow_subj": "Le maximum de demain",
               "today_subj": "Le maximum d'aujourd'hui",
               "same_temp": "proche de celui d'{ref_day}",
               "ending": "{desc} cessant {time}",
               "starting_sure": "{desc} débutant {time}",
               "starting_sure_becoming": "{desc} débutant {time}, puis {peak_art} {peak_time}",
               "starting_ending": "{sentence}, cessant {time}",
               "overnight": "au cours de la nuit",
               "fog_ending": "brouillard se dissipant {time}",
               "fog_starting_ending": "brouillard {time}, se dissipant {end}",
               "sky_clearing": "dégagement {time}",
               "sky_clouding": "ennuagement {time}",
               "gusts_to": "rafales à {speed} {time}",
               "with_gusts": "{sentence}, avec rafales à {speed}",
               "ending_pl": "{desc} cessant {time}",
}


CONDITIONS = {
                  1: "Généralement dégagé",
                  3: "Nuageux",
                  "mostly_cloudy": "Généralement nuageux",
}


MAPS = {
            "poi_ferry": "traversier · port",
            "hov_ferry": "traversier",
}


# In France pieds-noirs are the French of Algeria; in Canada the name is
# the Blackfoot Confederacy's.
SKY_CULTURES = {
                    "blackfoot": "Pieds-Noirs",
}


# Quebec sets no space before a question mark, as the semicolons above
# show, and the statute mile is the mille.
CLI = {
    "radar_imperial_help": "unités impériales\u00a0: Fahrenheit, mph, milles",
    "maps_imperial_help": "unités impériales\u00a0: milles et pieds",
    "wind_help_mph": "milles par heure, quelles que soient les autres unités",
    "did_you_mean": "Vouliez-vous dire '{command}'?",
    "sky_not_found_near": "rien dans le ciel ne s’appelle {name}. Vouliez-vous dire {near}?",
}


# Quebec sets no space before a semicolon either, so doctor joins two
# phrases with a plain one.
DOCTOR = {
    "joiner": "; ",
}
