"""Turkish.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Türkçe"


SETTINGS = {
    "decimal": ",",
    "percent": "%{n}",
}


DAY_NAMES = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]


FULL_DAY_NAMES = ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar"]


MONTHS = ["Oca", "Şub", "Mar", "Nis", "May", "Haz",
          "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
FULL_MONTHS = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran",
               "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]


# The months as the Turkish Wikipedia's İran takvimi writes them, the
# Persian names Ottoman Turkish already used
SOLAR_HIJRI_MONTHS = {
    "farvardin": "Ferverdin",
    "ordibehesht": "Ürdibehişt",
    "khordad": "Hordâd",
    "tir": "Tir",
    "mordad": "Mordad",
    "shahrivar": "Şehriver",
    "mehr": "Mihr",
    "aban": "Âbân",
    "azar": "Âzer",
    "dey": "Dey",
    "bahman": "Behmen",
    "esfand": "İsfendârmâz",
}


MOON_PHASES = ["Yeni Ay", "Büyüyen hilal", "İlk dördün", "Büyüyen şişkin Ay",
               "Dolunay", "Küçülen şişkin Ay", "Son dördün", "Küçülen hilal"]


HELP = {
    "settings": "ayarlar",
    "save_settings": "Değişiklikleri kaydet",
    "unsaved": "kaydedilmedi",
    "saved": "kaydedildi",
    "settings_saved": "Varsayılan olarak kaydedildi.",
    "hint_colors": "renkler",
    "hint_mode": "mod",
    "hint_view": "görünüm değiştir",
    "weather_views": "tahmin / ay / yıl görünümü",
    "month_colors": "sıcaklık / ortalamadan sapma",
    "history_refresh": "saatlik geçmişi yenile",
    "hint_help": "yardım",
    "key_wheel": "tekerlek",
    "key_space": "boşluk",
    "key_hover": "üzerine gelme",
    "key_click": "tıklama",
    "key_drag": "sürükleme",
    "key_enter": "enter",
    "forecast": "tahmine göz at",
    "now": "şimdiye dön",
    "alert": "bir uyarıyı oku",
    "radar_hover": "uyarıları, sıcaklığı ve rüzgarı oku",
    "browser": "uyarıyı tarayıcıda aç",
    "refresh": "tahmini yenile",
    "time30": "zamanı 30 dakika oynat",
    "time15": "zamanı 15 dakika oynat",
    "year": "gün / yıl görünümü",
    "bar_colors": "çubuk renkleri",
    "sun_times": "gün doğumu ve batımı saatleri",
    "turn_moon": "Ay'ı döndür",
    "hide_text": "metni gizle / göster",
    "calendar": "disk / takvim görünümü",
    "months": "bir ay kaydır",
    "years": "bir yıl kaydır",
    "days": "bir gün kaydır",
    "ends": "başlangıç / son",
    "tide_views": "gün / ay / yıl / bileşim görünümü",
    "tide_views_no_year": "gün / ay görünümü",
    "tide_times": "o saatteki su seviyesi",
    "moon_times": "evre ve doğuş / batış saatleri",
    "day": "günü disk görünümünde aç",
    "look": "etrafa bak",
    "target": "hedefe git; tekrar basınca doğuş saatine",
    "figures": "takımyıldız şekilleri / adları",
    "cultures": "gök kültürleri",
    "calendars": "geleneksel takvimler",
    "play_time": "zamanı oynat: saniyede saat / gün / hafta",
    "compass": "K, KD, D, GD, G, GB, B, KB yönüne bak",
    "zenith": "tam yukarıya bak",
    "moon": "Ay gökteyken Ay'a bak",
    "frames": "kareleri adımla ve duraklat",
    "play": "oynat / duraklat (duraklatma şimdiye döner)",
    "temperature": "sıcaklık katmanı",
    "wind": "rüzgar katmanı",
    "alerts": "uyarı katmanı",
    "theme": "tema seç",
    "satellite": "radar / uydu",
    "help_title": "tuşlar",
    "help_close": "esc kapat",
    "help_pan": "kaydır",
    "help_hover": "tanımla",
    "help_zoom": "yakınlaştır",
    "help_search": "ara",
    "help_keys": "bu liste",
    "help_quit": "çık",
}


WEATHER = {
    "month_temperature": "Saatlik sıcaklık",
    "month_departure": "{span} saatlik ortalamasından sapma",
    "month_from_average": "ortalamaya göre {value}",
    "month_at_average": "ortalama",
    "month_estimate": "Güncel model tahmini",
    "month_repeat": "Tekrarlanan saat: iki değerin ortalaması",
    "month_small": "Bu görünüm en az {cols} sütun ve {rows} satır gerektirir.",
    "month_loading": "Saatlik geçmiş yükleniyor…",
    "month_unavailable": "Saatlik geçmiş kullanılamıyor.",
    "month_partial": "Saatlik geçmişin bir bölümü kullanılamıyor.",
    "month_average": "Ortalama: aynı saat, yedi gün içindeki tarihler, on yıl.",
    "month_rows": "Kısa terminallerde satır başına iki gün; ikisini okumak için üzerine gelin.",
    "month_missing": "Eksik saatler boş kalır; tekrarlanan saatlerin ortalaması alınır.",
    "month_extremes": "Sağ sütun: her satırın en düşük ve en yüksek saatlik değerleri.",
    "today": "Bugün",
    "today_short": "Bugün",
    # "{day} gününe ait" takes a weekday or an ISO date alike; a bare
    # "{day}'den" would need the suffix to agree with the day's vowels.
    "forecast_stale": "Bu tahmin eski ({day}); daha yenisi alınamadı.",
    "forecast_stale_at": "Bu tahmin eski ({day}); {time} itibarıyla daha yenisi alınamadı.",
    "forecast_fetching": "Daha yeni tahmin alınıyor…",
    "loading": "Yükleniyor",
    "alerts_unavailable": "Uyarılar kontrol edilemedi.",
    "alerts_stale": "Uyarılar {when} itibarıyla; daha yenileri alınamadı.",
    "retry_run": "Yeniden denemek için tekrar çalıştırın.",
    "retry_key": "Yeniden denemek için r tuşuna basın.",
    "credit_forecast": "Hava verileri: {source}",
    "credit_alerts": "Uyarılar: {source}",
    "credit_current": "Güncel hava durumu: {source}",
    "credit_observed": "{time} gözlemi: {place}, {distance} uzaklıkta",
    "precip_inch": "″",
    # Turkish sets units off with a space, and reads the hour as
    # "saat": 3 mm, 12 km/sa.
    "metric_unit_sep": "\u00a0",
    "unit_kmh": "km/sa",
    "feels": "hissedilen",
    "wind": "Rüzgar",
    "gusts": "hamle",
    "humidity": "Nem",
    "chance": "olasılık {p}",
    "chance_of": "{what} olasılığı {p}",
    "amount_between": "{a} ile {b} arasında {amount}",
    "amount_all_day": "gün boyunca {amount}",
    "cloud": "Bulut {p}",
    "heaviest_around": "en yoğun {time} civarında",
    "dew_pt": "Çiy n.",
    "uv": "UV",
    "aqi": "HKİ",
    # {time_dat} is the time in the dative, its suffix chosen by how the
    # time is read aloud: "20:00'ye", "16:00'ya", "21:30'a".
    "until": "{time_dat} kadar",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Yüksek nem nedeniyle hava olduğundan daha sıcak hissediliyor",
    "feels_sun": "Güneş nedeniyle hava olduğundan daha sıcak hissediliyor",
    "feels_wind": "Rüzgar nedeniyle hava olduğundan daha serin hissediliyor",
    "feels_dry": "Kuru hava nedeniyle olduğundan daha serin hissediliyor",
    "feels_wind_cold": "Rüzgar nedeniyle hava olduğundan daha soğuk hissediliyor",
    "feels_dry_cold": "Kuru hava nedeniyle olduğundan daha soğuk hissediliyor",
    # The reference day takes a case suffix, "bugünden", "dünle"; both
    # words end in ü, so one spelling of each suffix serves.
    "same_temp": "{ref_day}yle hemen hemen aynı",
    "bit_warmer": "{ref_day}nden biraz daha yüksek",
    "bit_cooler": "{ref_day}nden biraz daha düşük",
    "warmer": "{ref_day}nden daha yüksek",
    "cooler": "{ref_day}nden daha düşük",
    "much_warmer": "{ref_day}nden çok daha yüksek",
    "much_cooler": "{ref_day}nden çok daha düşük",
    "today_subj": "Bugün en yüksek sıcaklık",
    "tomorrow_subj": "Yarın en yüksek sıcaklık",
    "yesterday": "dünkü",
    "today_ref": "bugünkü",
    "will_be": "{subject} {comparison} olacak",
    "ending": "{desc} {time} sona erecek",
    "continuing": "{desc} gün boyunca sürecek",
    "ending_becoming": "{desc} {peak_time} {peak_art} dönüşecek ve {time} sona erecek",
    "continuing_becoming": "{desc} {peak_time} {peak_art} dönüşecek ve gün boyunca sürecek",
    "starting": "{desc} muhtemelen {time} başlayacak",
    "starting_becoming": "{desc} muhtemelen {time} başlayacak, {peak_time} {peak_art} dönüşecek",
    "shortly": "kısa süre içinde",
    "in_about_an_hour": "yaklaşık bir saat içinde",
    "in_a_couple_hours": "birkaç saat içinde",
    "around": "saat {time} civarında",
    "around_noon": "öğle saatlerinde",
    # Tomorrow's hours and a span of hours, for rain and snow: "yarın
    # saat 07:00 ile 10:00 arasında".  "ile … arasında" needs no case
    # ending on either hour, and "saat" goes with the figure, so that
    # midnight can stand in its place: "gece yarısı ile 03:00 arasında"
    "around_tomorrow": "yarın saat {time} civarında",
    "hour_from": "saat {time}",
    "span_hours": "{start} ile {end} arasında",
    "span_hours_tomorrow": "yarın {start} ile {end} arasında",
    # Noon and midnight by name around them, and midnight at either
    # end of a span; noon in a span stays "12:00"
    "around_midnight": "gece yarısı civarında",
    "around_noon_tomorrow": "yarın öğle saatlerinde",
    "midnight_from": "gece yarısı",
    "midnight_to": "gece yarısı",
    "same_time": "aynı saatlerde",
    # The same as a deadline, for the snow that has fallen "by then"
    "same_time_by": "o zamana kadar",
    "overnight": "gece saatlerinde",
    "early_tomorrow_morning": "yarın sabah erken saatlerde",
    "tomorrow_morning": "yarın sabah",
    "tomorrow_afternoon": "yarın öğleden sonra",
    "tomorrow_evening": "yarın akşam",
    "on_day": "{day} günü",
    "past_precip": "Son 24\u00a0saatte {amt} {ptype} yağdı",
    "snow": "kar",
    "rain": "yağmur",
    "mixed_precip": "karla karışık yağmur",
    "Snow": "Kar",
    "Rain": "Yağmur",
    "Mix": "Karışık",
    "alert_unnamed": "Bilinmeyen",
    "q_to_close": "kapatmak için q",
    "o_to_open": "tarayıcıda açmak için o",
    "scroll": "kaydır",
    "space_to_now": "şimdiye dönmek için boşluk",
    "hist_near_avg": "ortalamaya yakın",
    "hist_above_avg": "ortalamanın {diff} üzerinde",
    "hist_below_avg": "ortalamanın {diff} altında",
    "avg": "ortalama",
    "of_water": "{amt} su",
    "degrees": "{n}\u00a0derece",
    "warmer_by": "{ref_day}nden {diff} daha yüksek",
    "cooler_by": "{ref_day}nden {diff} daha düşük",
    "starting_chance": "{desc} {time} başlayabilir",
    "starting_chance_becoming": "{desc} {time} başlayabilir, {peak_time} {peak_art} dönüşebilir",
    "starting_sure": "{desc} {time} başlayacak",
    "starting_sure_becoming": "{desc} {time} başlayacak, {peak_time} {peak_art} dönüşecek",
    "continuing_night": "{desc} gece boyunca sürecek",
    "continuing_night_becoming": "{desc} {peak_time} {peak_art} dönüşecek ve gece boyunca sürecek",
    "more_later": "{time} yeniden {desc} bekleniyor",
    # Over a span of hours, or likely in a part of the day, nothing
    # "starts": "saat 17:00 ile 20:00 arasında yağmur bekleniyor"
    "starting_span": "{time} {desc} olasılığı yüksek",
    "starting_span_becoming": "{desc} muhtemelen {time} başlayacak, {peak_time} {peak_art} dönüşecek",
    "starting_span_heavier": "{desc} muhtemelen {time} başlayacak, {peak_time} şiddetlenecek",
    "starting_sure_span": "{time} {desc} bekleniyor",
    "starting_ending": "{sentence} ve {time} sona erecek",
    "snow_about": "yaklaşık {amt}",
    "snow_about_inch": "yaklaşık 1″",
    "snow_under_inch": "1\u00a0inçten az",
    "snow_by": "{time} {amount} kar birikecek",
    "snow_first": "Öncesinde {amount} kar birikecek",
    "snow_more_ending": "{sentence}, o zamana kadar {amount} daha birikecek",
    "snow_more_by": "{sentence}, {time} {amount} daha birikecek",
    "snow_in_all": "{sentence}, toplamda {amount} birikecek",
    "fog_ending": "Sis {time} dağılacak",
    "fog_continuing": "Sis gün boyunca sürecek",
    "fog_continuing_night": "Sis gece boyunca sürecek",
    "fog_starting": "{time} sis bekleniyor",
    "fog_starting_ending": "{time} sis bekleniyor, {end} dağılacak",
    "then_early_morning": "sabah erken saatlerde",
    "then_morning": "sabah",
    "then_later_morning": "sabahın ilerleyen saatlerinde",
    "then_afternoon": "öğleden sonra",
    "then_later_afternoon": "öğleden sonra geç saatlerde",
    "then_evening": "akşam",
    "then_later_evening": "akşamın ilerleyen saatlerinde",
    "this_morning": "bu sabah",
    "this_afternoon": "bu öğleden sonra",
    "this_evening": "bu akşam",
    "tonight": "bu gece",
    "sky_clearing": "{time} hava açacak",
    "sky_clouding": "{time} hava kapanacak",
    "on_full_day": "{day} günü",
    "rain_next_chance": "{time} {desc} olasılığı var",
    "rain_next_likely": "{time} {desc} olasılığı yüksek",
    "rain_next": "{time} {desc} bekleniyor",
    "on_two_days": "{first} ve {second} günleri",
    "from_day_to_day": "{first} {last} kadar",
    "rain_run_heaviest": "{sentence}, en yoğun {day}",
    "tomorrow_and_day": "yarın ve {second} günü",
    "from_tomorrow_to_day": "yarından {last} kadar",
    "on_tomorrow": "yarın",
    "rain_run_with": "{sentence}, {day} {with} da bekleniyor",
    "rain_run_then": "{sentence}, ardından {day} {with}",
    "rain_run_heaviest_with": "{sentence}, en yoğun {day}, {with} da bekleniyor",
    "gusts_to": "{time} rüzgar {speed} hıza varan hamlelerle esecek",
    "with_gusts": "{sentence}, rüzgar {speed} hıza varan hamlelerle esecek",
    # A temperature always ends in "derece", so it takes the dative
    # as "dereceye" whatever the number.
    "freeze_tonight": "{time} don bekleniyor, sıcaklık {temp}ye kadar düşecek",
    "freeze_light": "{time} don bekleniyor",
    "feels_ahead_hot": "{time} hissedilen sıcaklık {temp}ye kadar çıkacak",
    "feels_ahead_hot_humid": "Yüksek nem nedeniyle {time} hissedilen sıcaklık {temp}ye kadar çıkacak",
    "feels_ahead_hot_sun": "Güneş nedeniyle {time} hissedilen sıcaklık {temp}ye kadar çıkacak",
    "feels_ahead_cold": "{time} hissedilen sıcaklık {temp}ye kadar düşecek",
    "feels_ahead_cold_wind": "Rüzgar nedeniyle {time} hissedilen sıcaklık {temp}ye kadar düşecek",
    "will_be_then": "En yüksek sıcaklık {comparison} olacak",
    "high_up_to": "{time} sıcaklık {temp}ye kadar çıkacak",
    "high_only_up_to": "{time} sıcaklık en fazla {temp} olacak",
    "highs_warmer": "{day} hava ısınacak",
    "highs_cooler": "{day} hava serinleyecek",
    "highs_much_warmer": "{day} hava epeyce ısınacak",
    "highs_much_cooler": "{day} hava epeyce serinleyecek",
    "highs_then_cooler": "{change}, ardından {then} yeniden serinleyecek",
    "highs_then_warmer": "{change}, ardından {then} yeniden ısınacak",
    "ending_heavier": "{desc} {peak_time} şiddetlenecek ve {time} sona erecek",
    "continuing_heavier": "{desc} {peak_time} şiddetlenecek ve gün boyunca sürecek",
    "continuing_night_heavier": "{desc} {peak_time} şiddetlenecek ve gece boyunca sürecek",
    "starting_heavier": "{desc} muhtemelen {time} başlayacak, {peak_time} şiddetlenecek",
    "starting_chance_heavier": "{desc} {time} başlayabilir, {peak_time} şiddetlenebilir",
    "starting_sure_heavier": "{desc} {time} başlayacak, {peak_time} şiddetlenecek",
    "this_morning_by": "bu sabaha kadar",
    "this_afternoon_by": "bu öğleden sonraya kadar",
    "this_evening_by": "bu akşama kadar",
    "tonight_by": "bu geceye kadar",
    "tomorrow_morning_by": "yarın sabaha kadar",
    "tomorrow_afternoon_by": "yarın öğleden sonraya kadar",
    "tomorrow_evening_by": "yarın akşama kadar",
}


CONDITIONS = {
    0: "Açık", 1: "Az bulutlu", 2: "Parçalı bulutlu", 3: "Kapalı",
    45: "Sis", 48: "Kırçlı sis",
    51: "Hafif çisenti", 53: "Çisenti", 55: "Yoğun çisenti",
    56: "Dondurucu çisenti", 57: "Dondurucu çisenti",
    61: "Hafif yağmur", 63: "Yağmur", 65: "Kuvvetli yağmur",
    66: "Dondurucu yağmur", 67: "Dondurucu yağmur",
    71: "Hafif kar", 73: "Kar", 75: "Yoğun kar", 77: "Kar taneleri",
    80: "Hafif sağanak", 81: "Sağanak", 82: "Kuvvetli sağanak",
    85: "Kar sağanağı", 86: "Kuvvetli kar sağanağı",
    95: "Gök gürültülü fırtına", 96: "Gök gürültülü fırtına", 99: "Gök gürültülü fırtına",
    "mostly_cloudy": "Çok bulutlu",
}


PRECIP = {
    51: "hafif çisenti", 53: "çisenti", 55: "yoğun çisenti",
    56: "dondurucu çisenti", 57: "dondurucu çisenti",
    61: "hafif yağmur", 63: "yağmur", 65: "kuvvetli yağmur",
    66: "dondurucu yağmur", 67: "dondurucu yağmur",
    71: "hafif kar", 73: "kar", 75: "yoğun kar", 77: "kar taneleri",
    80: "hafif sağanak", 81: "sağanak", 82: "kuvvetli sağanak",
    85: "kar sağanağı", 86: "kuvvetli kar sağanağı",
    # MGM's word for thunder is "gök gürültülü sağanak"; a "fırtına"
    # is a gale.
    95: "gök gürültülü sağanak", 96: "gök gürültülü sağanak", 99: "gök gürültülü sağanak",
}


# Turkish turns one thing into another in the dative, "sağanağa
# dönüşecek", and the suffix follows the noun's last vowel and
# softens its last consonant.
PRECIP_PARTITIVES = {
    51: "hafif çisentiye", 53: "çisentiye", 55: "yoğun çisentiye",
    56: "dondurucu çisentiye", 57: "dondurucu çisentiye",
    61: "hafif yağmura", 63: "yağmura", 65: "kuvvetli yağmura",
    66: "dondurucu yağmura", 67: "dondurucu yağmura",
    71: "hafif kara", 73: "kara", 75: "yoğun kara", 77: "kar tanelerine",
    80: "hafif sağanağa", 81: "sağanağa", 82: "kuvvetli sağanağa",
    85: "kar sağanağına", 86: "kuvvetli kar sağanağına",
    95: "gök gürültülü sağanağa", 96: "gök gürültülü sağanağa", 99: "gök gürültülü sağanağa",
}


DAY_SPANS = {
    "from": {0: "Pazartesiden", 1: "Salıdan", 2: "Çarşambadan", 3: "Perşembeden", 4: "Cumadan", 5: "Cumartesiden", 6: "Pazardan"},
    "to": {0: "Pazartesiye", 1: "Salıya", 2: "Çarşambaya", 3: "Perşembeye", 4: "Cumaya", 5: "Cumartesiye", 6: "Pazara"},
}


LOCATIONS = {
    "locations": "Konumlar",
    "add": "Konum ekle",
    "clear": "Son konumları temizle",
    "loading": "{name} yükleniyor…",
    "failed": "{name} için hava durumu yüklenemedi. Lütfen tekrar deneyin.",
    "save": "{name} varsayılan olsun",
    "saved": "{name} tüm görünümler için varsayılan konum olarak kaydedildi.",
    "save_failed": "Varsayılan konum kaydedilemedi. Lütfen tekrar deneyin.",
    "place_failed": "{name} yüklenemedi. Lütfen tekrar deneyin.",
}


RADAR = {
    "loading": "yükleniyor…",
    "hint": "boşluk oynat/duraklat · kaydırma/←→ adımla · +/- yakınlaştır · sürükle / wasd · 1 sıcaklık · 2 rüzgar · c tema · v uydu · q çık",
    "theme": "tema",
    "now": "şimdi",
    # "12 km NE of Paris" would put the genitive on the place name;
    # the place comes first, and the distance after a comma.
    "near": "{name}, {dist} {unit} {dir}",
    "compass": "K KD D GD G GB B KB",
    "forecast": "tahmin",
    "echo_pct": "%{pct} yankı",
    "cloud_pct": "%{pct} bulut",
    "water": "su",
    "radar_unavailable": "radar kullanılamıyor ({err})",
    # The source's name leads, so it takes no suffix
    "credit_model": "{source} yağış modeli (burada radar yok)",
    "no_frames": "radar karesi yok",
}


MAPS = {
    "hint": "wasd · v görünüm · / ara · ? yardım",
    "hint_route": "r yol tarifi · n temizle",
    "credit_terrain": "Arazi: {source}",
    "credit_lights": "Işıklar: {source}",
    "credit_clouds": "Bulutlar: {source}",
    "credit_lake_depths": "Batimetri: {source}",
    "credit_directions": "Yol tarifi: {source}",
    "unavailable": "arazi kullanılamıyor ({err})",
    "streets_unavailable": "sokak karoları kullanılamıyor ({err})",
    "offline": "karo yok",
    "mode_terrain": "arazi",
    "mode_street": "sokak",
    "sun_over": "{place} üzerinde güneş",
    "search_prompt": "yer ara",
    "search_dest_prompt": "varış noktası ara",
    "search_origin_prompt": "başlangıç noktası ara",
    "search_hint": "↑↓ seç · enter git · esc kapat",
    "search_none": "sonuç yok",
    "search_error": "arama kullanılamıyor",
    "dir_wait": "rota hesaplanıyor…",
    "dir_none": "rota yok",
    "dir_unavailable": "yol tarifi kullanılamıyor",
    "profile_car": "arabayla",
    "profile_bike": "bisikletle",
    "profile_foot": "yürüyerek",
    "dir_from": "nereden",
    "dir_to": "nereye",
    "dir_mode": "ulaşım",
    "steps_hint": "↑↓ adım · esc kapat",
    "help_zoom_pointer": "imleçte yakınlaştır",
    "help_reset": "başa dön",
    "help_view": "sokak · arazi",
    "help_labels": "etiketler ve çizgiler",
    "help_sky": "gün ışığı · bulutlar",
    "sky_daylight": "gün ışığı",
    "sky_clouds": "bulutlar",
    "help_spin": "küreyi döndür",
    "help_directions": "yol tarifi",
    "help_origin": "başlangıcı ayarla",
    "help_profile": "ulaşım şekli",
    "poi_airport": "havalimanı",
    "poi_peak": "zirve",
    "poi_station": "istasyon",
    "poi_hospital": "hastane",
    "poi_civic": "kamu · okul",
    "poi_lodging": "konaklama",
    "poi_notable": "müze · gezilecek yer",
    "poi_worship": "ibadet yeri",
    "poi_ferry": "feribot · marina",
    "poi_other": "yer",
    "poi_capital": "başkent",
    "hov_motorway": "otoyol",
    "hov_ramp": "bağlantı yolu",
    "hov_trunk": "devlet yolu",
    "hov_primary": "ana yol",
    "hov_secondary": "ikincil yol",
    "hov_minor": "sokak",
    "hov_service": "servis yolu",
    "hov_path": "patika",
    "hov_rail": "demiryolu",
    "hov_transit": "toplu taşıma hattı",
    "hov_ferry": "feribot",
    "hov_river": "nehir",
    "hov_stream": "dere",
    "hov_runway": "pist",
    "hov_taxiway": "taksi yolu",
    "hov_border": "sınır",
    "hov_coast": "kıyı",
    "hov_water": "su",
    "hov_park": "park",
    "hov_building": "bina",
    "hov_urban": "yerleşim alanı",
}


TIDES = {
    "space_to_now": "şimdiye dönmek için boşluk",
    "waves": "Dalgalar",
    "swell": "Soluğan",
    "water": "Su",
    "tide_model": "Open-Meteo gelgit modeli",
    "model_point": "Gelgit modeli",
    "station_id": "İstasyon {id}",
    "loading": "Yükleniyor",
    "no_tides": "{name} için gelgit tahmini yok.",
    "load_failed": "{name} için gelgit bilgisi yüklenemedi. Lütfen tekrar deneyin.",
    "high": "Met",
    "low": "Cezir",
    "no_data": "Gelgit verisi yok",
    "flood_stage": "taşkın seviyesi",
    "highest_on": "en yüksek {h} {date}",
    "predicted": "tahmin",
    "measured": "ölçüm",
    "modeled": "model",
    # A heading that is a statement: "what makes the tide here", with
    # the textbooks' verb (gelgiti oluşturan etkenler)
    "makeup_headline": "Burada gelgiti oluşturanlar",
    "makeup_twice": "Günde iki kez",
    "makeup_once": "Günde bir kez",
    "makeup_moon": "Ay",
    "makeup_sun": "Güneş",
    "makeup_distance": "Ay'ın uzaklığı",
    "makeup_moon_tilt": "Ay'ın dik açıklığı",
    "makeup_sun_tilt": "Güneş'in dik açıklığı",
    "makeup_key_size": "Her yükseklik, o nedenin oluşturduğu met-cezir farkının yarısıdır.",
    "makeup_key_gain": "×, bunu aynı nedenin ideal bir okyanustaki katkısıyla karşılaştırır.",
    "makeup_key_sea": "Denizin biçimi ve derinliği, bunun buradaki büyüklüğünü değiştirir.",
    "makeup_key_phases": "yeni Ay, dolunay",
    # y for yakın (and yerberi, perigee); the compass marks here are K and G
    "makeup_mark_near": "y",
    "makeup_key_near": "Ay en yakın konumda",
    "makeup_key_far": "en kuzeyde, en güneyde",
    "makeup_key_equator": "Ekvator'un üzerinde",
}


SUNSHINE = {
    "today": "bugün",
    "in_day": "{n} gün sonra",
    "in_days": "{n} gün sonra",
    "day_ago": "{n} gün önce",
    "days_ago": "{n} gün önce",
    "sky_night": "gece",
    "sky_astronomical": "astronomik alacakaranlık",
    "sky_nautical": "denizcilik alacakaranlığı",
    "sky_civil": "sivil alacakaranlık",
    "sky_day": "gündüz",
    "midnight_sun": "gece yarısı güneşi",
    "polar_night": "kutup gecesi",
    "solar_noon": "güneş öğlesi",
    "sunrise": "gün doğumu",
    "sunset": "gün batımı",
}


HOURS = {"night": "gece", "in_time": "{dur} sonra", "koku": "1 koku", "fast": "oruç",
         "midnight": "gece yarısı", "iftar": "iftar",
         # Turkey's Jewish community's "Şabat mum yakma"
         "candles": "mumlar", "candle_lighting": "mum yakma",
         "koku_half": "{name} ½"}


# The koku by the strokes of their bell, "şafak altısı" as one says
# "akşam ezanı", and in full with the hour of the animal, as ZODIAC
# names them
EDO_HOURS = {
    # 明六つ
    "ake_mutsu": "şafak altısı",
    "ake_mutsu_full": "şafak altısı, Tavşan saati",
    # 朝五つ
    "asa_itsutsu": "sabah beşi",
    "asa_itsutsu_full": "sabah beşi, Ejderha saati",
    # 朝四つ
    "asa_yotsu": "sabah dördü",
    "asa_yotsu_full": "sabah dördü, Yılan saati",
    # 昼九つ
    "hiru_kokonotsu": "öğle dokuzu",
    "hiru_kokonotsu_full": "öğle dokuzu, At saati",
    # 昼八つ
    "hiru_yatsu": "gündüz sekizi",
    "hiru_yatsu_full": "gündüz sekizi, Keçi saati",
    # 夕七つ
    "yuu_nanatsu": "akşamüstü yedisi",
    "yuu_nanatsu_full": "akşamüstü yedisi, Maymun saati",
    # 暮六つ
    "kure_mutsu": "akşam altısı",
    "kure_mutsu_full": "akşam altısı, Horoz saati",
    # 夜五つ
    "yoru_itsutsu": "gece beşi",
    "yoru_itsutsu_full": "gece beşi, Köpek saati",
    # 夜四つ
    "yoru_yotsu": "gece dördü",
    "yoru_yotsu_full": "gece dördü, Domuz saati",
    # 夜九つ
    "yoru_kokonotsu": "gece yarısı dokuzu",
    "yoru_kokonotsu_full": "gece yarısı dokuzu, Fare saati",
    # 夜八つ
    "yoru_yatsu": "gece sekizi",
    "yoru_yatsu_full": "gece sekizi, Öküz saati",
    # 暁七つ
    "akatsuki_nanatsu": "seher yedisi",
    "akatsuki_nanatsu_full": "seher yedisi, Kaplan saati",
}


PRAYERS = {
    "imsak": "İmsak",
    "fajr": "İmsak",
    "sunrise": "Güneş",
    "dhuhr": "Öğle",
    "asr": "İkindi",
    "maghrib": "Akşam",
    "isha": "Yatsı",
    "sunset": "Gün batımı",
    "midnight": "Gece yarısı",
    "fajr_after_imsak": "Sabah",
}


MOON = {
    "illuminated": "%{pct} aydınlık",
    "age": "gün {age} / {total}",
    "lunar_age": "Ay yaşı {age} g",
    "up_now": "Şu an gökte",
    "above_horizon": "ufkun {alt}° üzerinde",
    "below_horizon": "Ufkun altında",
    "moonrise": "Ay doğuşu",
    "moonset": "Ay batışı",
    "in_days": "{days} g sonra",
    "begins_at_sunset": "gün batımında başlar",
    "in_time": "{dur} sonra",
    "year_day": "{n}. gün / {total}",
    "week_of_summer": "yazın {n}. haftası",
    "week_of_winter": "kışın {n}. haftası",
    "light_of_moon": "büyüyen ay",
    "dark_of_moon": "küçülen ay",
    "good_for": "{things} için uygun",
    "hold_off": "{things} için bekleyin",
    "light_good": "toprak üstü bitkileri ekmek, aşılamak, fide dikmek",
    "light_hold": "kök bitkileri",
    "dark_good": "kök bitkileri, budama, yabani ot temizliği",
    "dark_hold": "toprak üstü bitkileri ekmek",
    "solunar_major": "Solunar ana",
    "solunar_minor": "ikincil",
    "spring_equinox": "İlkbahar ekinoksu",
    "summer_solstice": "Yaz gündönümü",
    "autumn_equinox": "Sonbahar ekinoksu",
    "winter_solstice": "Kış gündönümü",
    "lunar_date": "{month}. ay {day}. gün",
    "lunar_date_leap": "artık {month}. ay {day}. gün",
    "lunar_month_start": "{month}. ay",
    # "ay 8/8" for the doubled month, where "8/8. ay" would not read
    "thai_month": "ay {month}",
    "thai_waxing": "{month} · büyüyen {day}",
    "thai_waning": "{month} · küçülen {day}",
    "animal_year": "{animal} yılı",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Bugün Wan Phra",
    "hijri_date": "{day} {month} {year} {era}",
    # Hicrî, after the year as the month grid's title sets it
    "hijri_era": "H.",
    "year_turn": "Nevruz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Roş Hodeş {month}",
}


MOON_CALENDARS = {
    "chinese": "Çin",
    "japanese": "Japon",
    "korean": "Kore",
    "vietnamese": "Vietnam",
    "thai": "Tayland",
    "hawaiian": "Hawaii",
    "samoan": "Samoa",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Hicri",
    "hebrew": "İbrani",
    "icelandic": "İzlanda",
    "almanac": "Old Farmer's Almanac",
    "none": "yok",
}


# Turkish has no settled set.  CRI Türkçe gives the pinyin with a gloss
# written for each article; the one full Turkish list, The Epoch Times
# Türkçe's, is machine-translated from English and is not a source.
# These are linecast's own glosses of the Chinese, with no published
# Turkish source; Parlak ve berrak and Bahar yağmurları are found only
# in that machine translation.  The equinoxes and solstices as MOON
# names them.
SOLAR_TERMS = {
    "spring_equinox": "İlkbahar ekinoksu",          # 春分
    "clear_and_bright": "Parlak ve berrak",         # 清明
    "grain_rain": "Tahıl yağmuru",                  # 谷雨
    "start_of_summer": "Yazın başlangıcı",          # 立夏
    "grain_buds": "Tahıl tomurcukları",             # 小满
    "grain_in_ear": "Başaktaki tahıl",              # 芒种
    "summer_solstice": "Yaz gündönümü",             # 夏至
    "minor_heat": "Küçük sıcak",                    # 小暑
    "major_heat": "Büyük sıcak",                    # 大暑
    "start_of_autumn": "Sonbaharın başlangıcı",     # 立秋
    "end_of_heat": "Sıcakların sonu",               # 处暑
    "white_dew": "Beyaz çiy",                       # 白露
    "autumn_equinox": "Sonbahar ekinoksu",          # 秋分
    "cold_dew": "Soğuk çiy",                        # 寒露
    "frosts_descent": "Kırağı düşmesi",             # 霜降
    "start_of_winter": "Kışın başlangıcı",          # 立冬
    "minor_snow": "Küçük kar",                      # 小雪
    "major_snow": "Büyük kar",                      # 大雪
    "winter_solstice": "Kış gündönümü",             # 冬至
    "minor_cold": "Küçük soğuk",                    # 小寒
    "major_cold": "Büyük soğuk",                    # 大寒
    "start_of_spring": "İlkbaharın başlangıcı",     # 立春
    "rain_water": "Bahar yağmurları",               # 雨水
    "awakening_of_insects": "Böceklerin uyanışı",   # 惊蛰
}


# The Turkish Wikipedia's titles (Çin Yeni Yılı, Fener Festivali,
# Ejderha Teknesi Festivali, Qixi Festivali, Ay Festivali, Çifte
# Dokuzlar Festivali); the Japanese, Korean and Vietnamese names it
# keeps as they are, and so does this table.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Çin Yeni Yılı",
    "lantern_festival": "Fener Festivali",
    "dragon_boat": "Ejderha Teknesi Festivali",
    "qixi": "Qixi Festivali",
    "mid_autumn": "Ay Festivali",
    "double_ninth": "Çifte Dokuzlar Festivali",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Hùng Kralları Günü",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Ay Festivali",
    "kitchen_gods": "Mutfak Tanrıları Günü",
}


# Turkish writes the Thai festivals by their Thai names, as English does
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
    "source": "Kaynak: {site}",
}


# The animals as the Turkish press names the Chinese zodiac's years
# ("Ejderha yılı")
ZODIAC = {
    "rat": "Fare",
    "ox": "Öküz",
    "tiger": "Kaplan",
    "rabbit": "Tavşan",
    "dragon": "Ejderha",
    "snake": "Yılan",
    "horse": "At",
    "goat": "Keçi",
    "monkey": "Maymun",
    "rooster": "Horoz",
    "dog": "Köpek",
    "pig": "Domuz",
}


# The Diyanet's names for the months
HIJRI_MONTHS = {
    "muharram": "Muharrem",
    "safar": "Safer",
    "rabi_al_awwal": "Rebiülevvel",
    "rabi_al_thani": "Rebiülahir",
    "jumada_al_ula": "Cemaziyelevvel",
    "jumada_al_thani": "Cemaziyelahir",
    "rajab": "Recep",
    "shaban": "Şaban",
    "ramadan": "Ramazan",
    "shawwal": "Şevval",
    "dhu_al_qadah": "Zilkade",
    "dhu_al_hijjah": "Zilhicce",
}


# The Diyanet's dini günler list.  Arefe is its spelling for the eve of
# the Bayram; the Diyanet keeps Mevlid Kandili and Kadir Gecesi on the
# evening before the day, 11 Rebiülevvel and 26 Ramazan.
HIJRI_OBSERVANCES = {
    "new_year": "Hicri yılbaşı",
    "ashura": "Aşure Günü",
    "mawlid": "Mevlid Kandili",
    "ramadan": "Ramazan başlangıcı",
    "qadr": "Kadir Gecesi",
    "eid_fitr": "Ramazan Bayramı",
    "arafah": "Arefe",
    "eid_adha": "Kurban Bayramı",
}


# Nevruz, Mihrican and Yelda Gecesi as the Turkish Wikipedia has them;
# Sade its title for Sadeh, Çarşamba Suri as Turkish writes the Iranian
# bonfire night; Sizdah Bedar and Tirgan have no Turkish name
SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nevruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mihrican",
    "yalda": "Yelda Gecesi",
    "sadeh": "Sade",
    "chaharshanbe_suri": "Çarşamba Suri",
}


SKY = {
    "sun": "Güneş", "moon": "Ay",
    "mercury": "Merkür", "venus": "Venüs", "mars": "Mars",
    "jupiter": "Jüpiter", "saturn": "Satürn", "uranus": "Uranüs",
    "neptune": "Neptün",
    "facing": "{dir} yönüne bakış",
    "field_of_view": "{deg}° genişlik",
    "overhead": "başucunda",
    "planets_none": "gökte gezegen yok",
    "star": "yıldız",
    # kadir, Turkish astronomy's word for magnitude, after the number
    "magnitude": "{mag} kadir",
    "search_prompt": "ad veya katalog numarası",
    "search_none": "bu adla bir şey yok",
    # The clock time comes after the verb so it carries no suffix;
    # "02:14'te" would spell the suffix by the hour's last syllable.
    "rises_at": "{name} {dir} yönünden doğar, saat {time}",
    "never_rises": "{name} buradan hiç doğmaz",
    "search_jump": "o ana gitmek için tekrar enter",
    "tradition": "gelenek",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "Belarus",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Çin",
    "chinese-modern": "çağdaş Çin",
    "hawaiian": "Hawaii",
    "indian": "Vedik Hint",
    "japanese": "Japon ay durakları",
    "mandar": "Mandar",
    "maori": "Maori",
    "mongolian": "Moğol",
    "norse": "İskandinav",
    "romanian": "Rumen",
    "ruelle": "Ruelle",
    "sami": "Sami",
    "siberian": "Sibirya",
    "tongan": "Tonga",
    "tukano": "Tukano",
    "snt": "Batı (Sky & Telescope)",
    "rey": "Batı (H.A.Rey)",
}


# The Turkish Wikipedia's İbrani takvimi
HEBREW_MONTHS = {
    "nisan": "Nisan",
    "iyar": "İyar",
    "sivan": "Sivan",
    "tammuz": "Tamuz",
    "av": "Av",
    "elul": "Elul",
    "tishrei": "Tişri",
    "cheshvan": "Heşvan",
    "kislev": "Kislev",
    "tevet": "Tevet",
    "shevat": "Şevat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# The names Turkey's Jewish community uses, as the Turkish Wikipedia
# gives them in its titles or beside them (Roş Aşana, Yom Kipur, Pesah,
# where Hamursuz Bayramı is the Bible's)
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Roş Aşana",
    "yom_kippur": "Yom Kipur",
    "sukkot": "Sukot",
    "shemini_atzeret": "Şemini Atseret",
    "simchat_torah": "Simhat Tora",
    "shemini_atzeret_simchat_torah": "Şemini Atseret / Simhat Tora",
    "hanukkah": "Hanuka",
    "tu_bishvat": "Tu Bişvat",
    "purim": "Purim",
    "pesach": "Pesah",
    "shavuot": "Şavuot",
    "tisha_bav": "Tişa Beav",
}


# A slotted word cannot take a suffix, whose vowel would have to agree
# with it, so a slot leads its clause, follows a colon, or stands before
# a noun that takes the suffix in its place ("{commands} komutunu",
# "{directory} dizinine", "{choice} olarak").  The choices, commands and
# flags stay as they are typed; km/sa is what the views show for km/h.
CLI = {
    "or_two": "{first} veya {last}",
    "or_more": "{rest} veya {last}",

    "usage_description": ("linecast {version} — terminal için hava durumu, güneş ışığı, Ay, "
                          "gökyüzü, gelgitler, radar ve haritalar"),
    "section_commands": "komutlar",
    "section_settings": "ayarlar (tek başına gösterir, değer verilince kaydeder)",
    "section_housekeeping": "bakım",
    "usage_epilog": ("Tek bir çalıştırma için bir seçenek ayarın yerini tutar: --location "
                     "\"İzmir\" veya 41.88,-87.63, --lang fr, --imperial, --24h. Seçenekler için "
                     "herhangi bir komutu --help ile çalıştırın."),
    "moon_tonight": "{icon} {name}, {percent} aydınlık",
    "blurb_weather": "Şu anki hava, günün sıcaklık eğrisi, tahmin ve uyarılar",
    "blurb_sunshine": "Güneşin gökteki yayı, şafaktan akşama ya da bütün yıl",
    "blurb_moon": "Ay'ın bu geceki görünümü, doğuşu, batışı, aylık takvimi",
    "blurb_sky": "Üstünüzdeki yıldızlar, gezegenler ve Samanyolu, gözünüzle göreceğiniz gibi",
    "blurb_tides": "En yakın istasyonun gelgit grafiği, yoksa küresel model",
    "blurb_radar": "Harita üzerinde hava radarı, geçen ve gelecek bir saat",
    "blurb_maps": "Sokak haritaları, gölgelendirilmiş arazi ve rotalar",
    "blurb_link": "weather, moon, … kısa komutlarını linecast ile aynı yere kurar",
    "blurb_doctor": "Dosyaların yeri, terminalin destekledikleri, yanıt veren sağlayıcılar",
    "blurb_completion": "Kabuk tamamlama betiği: bash, zsh, fish veya nushell",
    "blurb_location": "IP adresinizin gösterdiği yer yerine sabit bir konum",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: diğer birimlerden bağımsız olarak rüzgar hızı birimi",
    "blurb_clock": "12 saatlik veya 24 saatlik",
    "blurb_week": "{choices}: Ay'ın aylık görünümünde haftanın başladığı gün",
    "blurb_dewpoint": ("{choices}: saatlik sıcaklık eğrisinin arkasında soluk bir çiy noktası "
                       "çizgisi"),
    "blurb_dates": "{choices}: tarihlerin yazıldığı takvim (Farsçada varsayılan solar-hijri)",
    "blurb_digits": ("latin (0-9) veya native: sayıların yazıldığı rakamlar (Farsçada varsayılan "
                     "native, ۰-۹)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: Ay'ın izlediği geleneksel takvim",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong ve on yedi tane daha ya da none: "
                      "gökyüzünün hangi geleneğin takımyıldızlarını çizdiği"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili veya none: "
                    "sunshine komutunun günü okuduğu saatler"),

    "argparse_usage": "kullanım: ",
    "argparse_options": "seçenekler",
    "argparse_positionals": "konumsal argümanlar",
    "argparse_error": "{prog}: hata: {message}",

    "help_flag": "bu yardım mesajını göster ve çık",
    "version_flag": "programın sürüm numarasını göster ve çık",
    "debug_flag": "tanılama bilgilerini stderr çıkışına yaz",

    "view_epilog": "Canlı görünümde denetimler için ? tuşuna basın; Esc yardımı kapatır.",
    "group_units_clock_language": "birimler, saat ve dil",
    "group_units_language": "birimler ve dil",
    "group_clock_language": "saat ve dil",
    "group_language": "dil",
    "group_icons_colors": "simgeler ve renkler",
    "group_output": "çıktı",
    "group_other": "diğer",

    "location_help": "'lat,lng' ya da yer adı olarak konum",
    "celsius_help": "diğer birimlerden bağımsız olarak santigrat sıcaklıklar",
    "fahrenheit_help": "diğer birimlerden bağımsız olarak Fahrenhayt sıcaklıklar",
    "kn_knots": "kn (knot)",
    "wind_units_help": ("{choices}\nRüzgar hızları, diğer birimlerden bağımsız olarak bu birimle. "
                        "Varsayılan: emperyal birimlerle mph; metrik birimlerle, tahminleri m/s "
                        "kullanan dillerde m/s, diğerlerinde km/h; 'linecast wind' birini kaydeder"),
    "clock_24_help": "24 saat biçimi",
    "clock_12_help": "12 saat biçimi",
    "lang_help": ("{codes}; ya da bölgesel bir varyant: {variants}\nArayüz dili. Varsayılan: "
                  "terminalin dili; 'linecast language' birini kaydeder"),
    "icons_help": ("Nerd Font glifleri, standart emoji ya da düz Unicode. Varsayılan: terminalin "
                   "gösterebildiği; 'linecast icons' birini kaydeder"),
    "classic_colors_help": "terminalin renklerine uyan bir palet yerine sabit bir palet",
    "print_help": "canlı görünüm yerine bir kez yazdır",
    "width_help": ("hücre sayısı ya da terminal yüzdesi olarak çizim genişliği, ör. 80 veya 50% "
                   "(--print anlamına gelir)"),
    "height_help": ("hücre sayısı ya da terminal yüzdesi olarak çizim yüksekliği, ör. 24 veya 50% "
                    "(--print anlamına gelir)"),
    "oneline_help": "durum çubuğu veya istem için tek bir satır",
    "prose_help": "tahmini düzyazı olarak yazdır; --oneline ile birlikte verilince onun ardından gelir",
    "json_help": "makinece okunabilir JSON çıktısı (--print anlamına gelir)",
    "search_help": "bir konum ara ve çık",

    "zoom_invalid": "0'dan büyük bir derece bekleniyordu, verilen: {value}",
    "dimension_invalid": "pozitif bir hücre sayısı veya yüzde bekleniyordu (0 < % <= 100)",
    "wind_units_invalid": "{choices} bekleniyordu, verilen: {value}",
    "flags_together": "{first} ile {second} birlikte kullanılamaz",
    "size_flags_together": ("--width ve --height bir görünümü boyutlandırır; şunlarla "
                            "kullanılamaz: {flags}"),
    "view_flag_refused_today": ("{flag} için {mode} çıktısı yok ({flag} bir görünümdür; {mode} "
                                "bugünü anlatır)"),
    "view_flag_refused_now": ("{flag} için {mode} çıktısı yok ({flag} bir görünümdür; {mode} şu "
                              "anı anlatır)"),

    "weather_metric_help": "metrik birimler: santigrat, km/sa (bunu kullanan dillerde m/s), mm",
    "weather_imperial_help": "emperyal birimler: Fahrenhayt, mph, inç",
    "weather_temp_range_help": ("sıcaklık grafiğinin ölçeği: buradaki tipik bir yıl (climate), "
                                "yalnızca bu tahmin (forecast) ya da -40 ile 50°C arası (world). "
                                "Varsayılan: auto, pencere yeterince yüksekse climate"),
    "weather_no_shading_help": "saatlik grafiğin arkasında gece ve gündüz gölgelendirmesi olmasın",
    "weather_dewpoint_help": "saatlik sıcaklık eğrisinin arkasında soluk bir çiy noktası çizgisi",
    "weather_year_help": ("yıl görünümünde aç: en yüksek ve en düşük sıcaklıklar ve yağış, son on "
                          "yılla karşılaştırmalı (v tahmin / ay / yıl arasında geçer)"),
    "weather_month_help": ("bu ayın saatlik sıcaklıklarıyla aç (oklar aylar arasında gezinir; m "
                           "sıcaklık / sapma arasında geçer)"),
    "weather_month_departure_help": "bu ayın on yıllık saatlik ortalamadan sapmalarıyla aç",

    "tides_metric_help": "yükseklikler metre olarak",
    "tides_imperial_help": "yükseklikler fit olarak",
    "tides_location_help": ("konumunuz yerine 'lat,lng' ya da bir yer adına en yakın istasyonu "
                            "bul"),
    "tides_station_help": "istasyon kimliği veya adı (herhangi bir sağlayıcıdan)",
    "tides_search_help": "bir istasyon ara ve çık; sorgu verilmezse --nearby ile aynı",
    "tides_nearby_help": "en yakın gelgit istasyonlarını listele ve çık",
    "tides_month_help": ("ay görünümünde aç: her günün gelgitleri için bir satır (v görünümler "
                         "arasında geçer)"),
    "tides_year_help": ("yıl görünümünde aç: tahmini günlük aralıklar ve, varsa, ölçülen uç "
                        "değerler; yıl boyu tahmin sunan bir kaynak gerekir"),
    "tides_makeup_help": ("gelgiti oluşturanlarla aç: ay, yıl ve Ay'ın uzun döngüsü boyunca "
                          "nedenleri; yıl boyu tahmin sunan bir kaynak gerekir"),

    "sunshine_no_text_help": "konum ve saat dışındaki yardımcı metni gizle (t açar/kapatır)",
    "sunshine_year_help": ("yıl görünümünde aç: yılın her günü gündüz ve gece gökyüzünden bir "
                           "sütun olarak (v görünümler arasında geçer)"),
    "sunshine_dst_help": ("yıl görünümünde saat değişikliklerini basamak olarak göster, her gün "
                          "kendi UTC farkıyla (varsayılan: bugünkü fark bütün yıl)"),
    "sunshine_hours_help": ("{choices}\nGünü bir geleneğin saatleriyle okur. Belirli bir hesaplama "
                            "yöntemine ya da mezhebe göre namaz vakitleri, örneğin islamic-mwl, "
                            "'linecast hours --help' içinde listelenir. Varsayılan: varsa dilinizin "
                            "kendi saatleri; 'linecast hours' birini kaydeder"),

    "moon_no_text_help": "disk görünümünün metnini gizle (t açar/kapatır; takvim değişmez)",
    "moon_month_help": ("aylık görünümde aç: ayın günlerinde Ay'ın evrelerini gösteren bir takvim "
                        "(v görünümler arasında geçer)"),
    "moon_calendar_help": ("{choices}\nGeleneksel bir takvimi ve bayramlarını ya da Old Farmer's "
                           "Almanac kılavuzunu ekler. Varsayılan: varsa dilinizin kendi takvimi; "
                           "'linecast calendar' birini kaydeder"),
    "moon_week_start_help": ("aylık görünümde haftanın başladığı gün. Varsayılan: ülkenizin "
                             "takvimlerinin kullandığı gün; 'linecast week' birini kaydeder"),

    "sky_facing_help": ("bakılacak yön: bir pusula noktası (N, NE, E, …) ya da derece cinsinden "
                        "bir açı (varsayılan: gökteyse Ay, değilse parlak bir gezegen, o da yoksa "
                        "güney)"),
    "sky_at_help": ("bir gök cismini adıyla ya da katalog numarasıyla, çerçeveye sığacak biçimde "
                    "yakınlaştırarak aç (Vega, Jüpiter, Avcı, M31)"),
    "sky_fov_help": ("ekranın bir ucundan öbürüne kaç derece gökyüzü, 6 ile 236 arası (varsayılan "
                     "110; canlı görünümde + ve - ile yakınlaştırın)"),
    "sky_culture_help": ("{choices}\nIAU takımyıldızları yerine başka bir geleneğin "
                         "takımyıldızlarını ve yıldız adlarını çizer; c canlı görünümde aralarında "
                         "geçer. Varsayılan: varsa dilinizin kendi gökyüzü; 'linecast culture' "
                         "birini kaydeder"),

    "radar_metric_help": "metrik birimler: santigrat, km/sa (bunu kullanan dillerde m/s), kilometre",
    "radar_imperial_help": "emperyal birimler: Fahrenhayt, mph, mil",
    "radar_zoom_help": "yukarıdan aşağıya gösterilen enlem derecesi (varsayılan 6)",
    "radar_theme_help": ("{choices}\nYağmur ve karın çizildiği renk ölçeği; t canlı görünümde "
                         "birini seçer. Varsayılan: terminal, terminalinizin kendi paletinden "
                         "yapılmış bir ölçek"),
    "radar_layer_help": ("{choices}\nHaritanın gösterdiği: radardan yağmur ve kar ya da bulutların "
                         "saatlik uydu mozaiği; S canlı görünümde aralarında geçer. Varsayılan: "
                         "radar"),
    "radar_layers_help": ("{choices}\nÜstüne eklenenler: renk tonu olarak sıcaklık, oklar olarak "
                          "rüzgar; 1 ve 2 canlı görünümde açar/kapatır. Varsayılan: hiçbiri"),
    "radar_source_help": ("librewxr, rainviewer veya iem (NEXRAD, yalnızca ABD): kareler için, yere "
                          "göre seçilen yerine tek bir kaynak; her birinin ne gösterdiğini "
                          "karşılaştırmak için"),

    "maps_metric_help": "metrik birimler: kilometre ve metre",
    "maps_imperial_help": "emperyal birimler: mil ve fit",
    "maps_no_text_help": "üst ve alt bilgiyi gizle (t açar/kapatır; f etiketleri denetler)",
    "maps_zoom_help": ("yukarıdan aşağıya gösterilen enlem derecesi (varsayılan sokak görünümünde "
                       "0.05, arazide 4)"),
    # The choices beside their sense, since street and terrain are
    # typed as they are
    "maps_view_help": ("street (sokak haritası), terrain (arazi kabartması) ya da now: gün ışığı ve "
                       "bulutlarla, metin ve etiketler gizli, yavaşça dönen arazi küresi (t, f, boşluk "
                       "açar/kapatır). Varsayılan: street"),
    "maps_to_help": "başlangıç noktasından bir yere ya da 'lat,lng' noktasına rota",
    "maps_from_help": "bir yerden ya da 'lat,lng' noktasından rota (varsayılan: konumunuz)",
    "maps_profile_help": "{choices}: rotanın nasıl gidileceği (varsayılan car)",

    "completion_description": ("Her komutu, seçeneği ve kısa adları kapsayan bir kabuk tamamlama "
                               "betiği yazdır"),
    "completion_epilog": ("Bash ve zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: betiği ~/.config/nushell/completions "
                          "altına kaydedin ve config.nu içinden `use` ile yükleyin; o zamana kadar "
                          "`linecast link` komutunun oluşturduğu kısa adları kapsar."),
    "completion_shell_help": "bash, zsh, fish veya nu (nushell)",
    "completion_unknown_shell": "linecast completion: bilinmeyen kabuk '{shell}'",
    "completion_shells": "Beklenenlerden biri: {shells}",

    "link_description": "Kısa komutları linecast komutuna bağlantı olarak oluştur (ya da kaldır)",
    "link_dir_help": "bağlantıların konacağı yer (varsayılan: linecast ile aynı dizin)",
    "link_remove_help": "bu komutun oluşturduğu bağlantıları kaldır",
    "link_in": "{directory} dizininde:",
    "link_linked": "{name}: linecast komutuna bağlandı",
    "link_copied": "{name}: linecast komutunun kopyası olarak oluşturuldu",
    "link_kept": "zaten bağlı: {names}",
    "link_refused": ("{name}: burada başka bir şey kurulu, dokunulmadı (bunun yerine: alias "
                     "{name}='linecast {name}')"),
    "link_not_on_path": "{directory} dizini PATH değişkeninizde yok.",
    "link_removed": "kaldırıldı: {names}",
    "link_none_removed": "kaldırılacak bir şey yok",
    "link_not_ours": "{name}: linecast komutuna bir bağlantı değil, dokunulmadı",
    "link_no_binary": ("linecast link, kurulu linecast programını gerektirir; python -m üzerinden "
                       "değil, `linecast link` olarak çalıştırın."),
    "link_not_a_directory": "{directory} bir dizin değil.",
    "link_cannot_write": ("{directory} dizinine yazılamıyor: {reason}. --dir, bağlantıları PATH "
                          "üzerindeki kendi dizinlerinizden birine koyar, örneğin ~/.local/bin."),

    "unknown_command": "linecast: bilinmeyen komut '{command}'",
    "did_you_mean": "Şunu mu demek istediniz: '{command}'?",
    "run_help": "Kullanım için 'linecast --help' komutunu çalıştırın.",
    "place_not_found": "\"{query}\" ile eşleşen konum yok.",
    "place_off_planet": ("\"{query}\" gezegende değil: enlem -90 ile 90, boylam -180 ile 180 "
                         "arasındadır."),
    "search_failed": "Arama başarısız oldu: {error}",
    "location_unknown": "Konum belirlenemedi.",
    "weather_unavailable": "Hava durumu verileri alınamadı.",
    # "veya:" padded to the width of "Kullanım:"
    "search_usage_flag": "Kullanım: {prog} --location LAT,LNG",
    "search_usage_or": "    veya: linecast location set LAT,LNG",
    "search_usage": "Kullanım: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: geçersiz profil '{profile}' — şunlardan birini seçin: {choices}",
    "maps_geocoder_unreachable": "maps: {flag} için bir coğrafi kodlama hizmetine ulaşılamadı",
    "radar_unknown_theme": "Bilinmeyen radar teması \"{theme}\". Temalar: {themes}.",
    "radar_unknown_layers": "\"{layers}\" içinde bilinmeyen radar katmanı. Katmanlar: temp, wind.",
    "radar_unknown_layer": "Bilinmeyen radar katmanı. Katmanlar: radar, satellite.",
    "radar_unknown_source": "Bilinmeyen radar kaynağı. Kaynaklar: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "bir yön değil: {text}",
    "sky_not_found": "gökyüzünde {name} adlı bir şey yok",
    # The question particle would have to agree with the name, so the
    # name follows a colon
    "sky_not_found_near": "gökyüzünde {name} adlı bir şey yok; bunu mu demek istediniz: {near}?",
    "tides_no_station_matching": ("\"{query}\" ile eşleşen istasyon yok. En yakın istasyonları "
                                  "listelemek için `linecast tides --nearby` komutunu deneyin."),
    "tides_location_unknown": "Gelgit istasyonu araması için konum belirlenemedi.",
    "tides_no_station": ("100 deniz mili içinde gelgit istasyonu yok ve küresel gelgit modeli "
                         "burayı kapsamıyor (iç kesimde mi?)."),
    "tides_no_station_try": ("En yakın istasyonları listelemek için `linecast tides --nearby` ya da "
                             "`linecast tides --station <id or name>` komutunu deneyin."),
    "tides_tidecheck_hint": ("Daha fazla istasyon için LINECAST_TIDECHECK_KEY değişkenini ayarlayın "
                             "(tidecheck.com adresinde ücretsiz)."),
    "tides_view_unavailable": ("{flag} şu istasyon için kullanılamıyor: {station}. Bu kaynağın yıl "
                               "boyu tahminleri yok; --month deneyin"),
    "tides_nearest": "En yakın gelgit istasyonları:",
    "tides_more_stations": "... ve {n} tane daha",
    "tides_station_hint": "Birini görüntülemek için `linecast tides --station <id or name>` kullanın.",
    "unit_km": "km",
    "unit_mi": "mil",
    "tidecheck_used": ("TideCheck: bugün ücretsiz katmandaki {limit} istekten {used} tanesi "
                       "kullanıldı (UTC)"),
    "tidecheck_spent": ("TideCheck: bugün ücretsiz katmandaki {limit} isteğin tümü kullanıldı "
                        "(UTC); sıfırlanana kadar yalnızca önbellekteki sonuçlar"),
    "tidecheck_sent": "TideCheck: bugün {used} istek gönderildi (UTC)",

    "doctor_description": ("Dosyaların nerede tutulduğunu, terminalin neleri desteklediğini ve "
                           "hangi sağlayıcıların yanıt verdiğini göster"),
    "doctor_offline_help": "sağlayıcı yoklamalarını atla",
    "doctor_json_help": "hata bildirimleri için aynı rapor, tek bir JSON nesnesi olarak",

    "setting_fixed": "sabit",
    "setting_overridden": "Kaydedilmiş ayarı ({saved}) {source} geçersiz kılıyor.",
    "setting_run_to_fix": "Sabitlemek için {commands} komutunu çalıştırın.",
    "setting_run_to_fix_one": "Birini sabitlemek için {commands} komutunu çalıştırın.",
    "setting_run_auto_default": "Varsayılana dönmek için '{command}' komutunu çalıştırın.",
    "setting_run_auto_again": "Yeniden dili izlemek için '{command}' komutunu çalıştırın.",
    "setting_run_auto_instead": "Bunun yerine dili izlemek için '{command}' komutunu çalıştırın.",
    "setting_help_show": "geçerli {name} ayarını göster (varsayılan)",
    "setting_help_auto_language": "kaydedilmiş ayarı sil ve dili izle",
    "config_unsaved": "Ayarlar {path} dosyasına kaydedilemedi: {reason}",
    "config_unreadable": "dosya okunamadı ({error}); düzeltin ya da silin, sonra yeniden deneyin",
    "config_not_object": "dosyada bir JSON nesnesi yok; düzeltin ya da silin, sonra yeniden deneyin",

    "location_description": "IP konum tespitinin yerine geçen sabit bir konumu göster ya da ayarla",
    "location_help_set": "sabit bir konum kaydet",
    "location_help_place": "yer adı ya da 'lat,lng'",
    "location_help_auto": "sabit konumu sil ve IP konum tespitini kullan",
    "location_help_search": "bir sorguyla eşleşen yerleri listele",
    "location_help_query": "bir yer adının bir kısmı",
    "location_auto_tag": "auto (IP konum tespiti)",
    "location_run_auto": ("IP konum tespitine dönmek için 'linecast location auto' komutunu "
                          "çalıştırın."),
    "location_set": "Konum ayarlandı: {label} ({latlng})",
    "location_auto": "Konum auto olarak ayarlandı (IP konum tespiti)",

    "language_description": "Arayüz dilini göster ya da ayarla",
    "language_help_action": ("geçerli dili göster (varsayılan), bir dil kodu kaydet ya da "
                             "terminalin dilini izlemek için auto"),
    "language_epilog": ("Diller: {codes}; bölgesel varyantlar: {variants}. Yerel ayar adları da "
                        "çalışır (zh-TW, zh-Hant; pt_BR, pt demektir); başka iki harfli bir kod da o "
                        "dilde yayın yapan sağlayıcılar için tutulur (örneğin Hindistan'ın "
                        "uyarıları), geri kalanı İngilizce kalır."),
    "language_invalid": "'{value}' bir dil kodu değil; şunlardan birini seçin: {codes}",
    "language_unspoken": ("linecast bu dili konuşmuyor; bir sağlayıcı o dilde yayın yapmıyorsa "
                          "İngilizce"),
    "language_default": "varsayılan",
    "language_pick": "Birini seçmek için 'linecast language <code>' komutunu çalıştırın:",
    "language_variants": "ya da bölgesel bir varyant:",
    "language_run_auto": ("Terminalin dilini izlemek için 'linecast language auto' komutunu "
                          "çalıştırın."),
    "language_set": "Dil ayarlandı: {code} ({name})",
    "language_auto_locale": "Dil auto olarak ayarlandı ({code} {name}, kaynak: {source})",
    "language_auto_english": "Dil auto olarak ayarlandı (İngilizce)",

    "units_description": "Tercih edilen ölçü birimlerini göster ya da ayarla",
    "units_help_metric": "her yerde santigrat, km/sa (bazı dillerde m/s), mm ve metre",
    "units_help_imperial": "her yerde Fahrenhayt, mph, inç ve fit",
    "units_help_auto": "kaydedilmiş birimleri sil ve ülkenizinkileri kullan",
    "units_auto_unknown": "auto: ülke bilinmiyor, bu yüzden metric",
    "units_set_metric": "Birimler metric olarak ayarlandı (santigrat, km/sa ya da m/s, mm, metre)",
    "units_set_imperial": "Birimler imperial olarak ayarlandı (Fahrenhayt, mph, inç, fit)",
    "units_auto": "Birimler auto olarak ayarlandı (metric; ABD'de imperial)",

    "wind_description": "weather ve radar komutlarında rüzgar hızı birimini göster ya da ayarla",
    "wind_help_kmh": "diğer birimlerden bağımsız olarak saatte kilometre",
    "wind_help_ms": "diğer birimlerden bağımsız olarak saniyede metre",
    "wind_help_mph": "diğer birimlerden bağımsız olarak saatte mil",
    "wind_help_kn": "diğer birimlerden bağımsız olarak knot",
    "wind_help_auto": "kaydedilmiş rüzgar birimini sil; birimleri ve dili izle",
    # "dil" added before the code, which reads bare otherwise
    "wind_auto_tag": "auto: birimler {units}, dil {code}",
    "wind_set": "Rüzgar hızları şu birime ayarlandı: {unit}",
    "wind_auto": "Rüzgar hızları auto olarak ayarlandı (birimleri ve dili izler)",

    "clock_description": "Tercih edilen saat biçimini göster ya da ayarla (12 saatlik ya da 24 saatlik)",
    "clock_help_12": "her yerde 12 saat biçimi",
    "clock_help_24": "her yerde 24 saat biçimi",
    "clock_help_auto": "kaydedilmiş saat biçimini sil ve ülkenizinkini kullan",
    "clock_value": "{n} saatlik",
    "clock_auto_unknown": "auto: ülke bilinmiyor, bu yüzden 24 saatlik",
    "clock_set": "Saat biçimi {n} saatlik olarak ayarlandı",
    "clock_auto": "Saat biçimi auto olarak ayarlandı (ülkeyi izler)",

    "week_description": "Ay'ın aylık görünümünde haftanın başladığı günü göster ya da ayarla",
    "week_help_monday": "haftayı her yerde Pazartesi başlat",
    "week_help_sunday": "haftayı her yerde Pazar başlat",
    "week_help_saturday": "haftayı her yerde Cumartesi başlat",
    "week_help_auto": "kaydedilmiş haftayı sil ve ülkenizinkini kullan",
    "week_auto_unknown": "auto: ülke bilinmiyor, bu yüzden monday",
    "week_set": "Haftanın ilk günü ayarlandı: {week}",
    "week_auto": "Hafta auto olarak ayarlandı (ülkeyi izler)",

    "dewpoint_description": "Saatlik grafikteki çiy noktası çizgisini göster ya da ayarla",
    "dewpoint_help_off": "saatlik grafikte çiy noktası çizgisi olmasın",
    "dewpoint_help_on": "saatlik sıcaklık eğrisinin arkasında soluk bir çiy noktası çizgisi",
    "dewpoint_help_auto": "kaydedilmiş ayarı sil (varsayılan: off)",
    "dewpoint_set": "Çiy noktası çizgisi {value} olarak ayarlandı",
    "dewpoint_auto": "Çiy noktası çizgisi auto olarak ayarlandı (varsayılan: off)",

    "dates_description": "Tarihlerin yazıldığı takvimi göster ya da ayarla",
    "dates_help_gregorian": "her dilde Miladi tarihler",
    "dates_help_solar_hijri": "her dilde, İran'ın resmî takvimi olan Hicri-şemsi tarihler",
    "dates_auto_tag": "auto: --lang fa ile solar-hijri, aksi halde gregorian",
    "dates_set": "Tarihler her dilde {choice} takvimine ayarlandı",
    "dates_auto": "Tarihler auto olarak ayarlandı (--lang fa ile solar-hijri, aksi halde gregorian)",

    "digits_description": "Sayıların yazıldığı rakamları göster ya da ayarla",
    "digits_help_latin": "her dilde 0-9",
    "digits_help_native": ("dilin kendi rakamları (Farsçada Farsça ۰-۹); kendi rakamları olmayan "
                           "diller etkilenmez"),
    "digits_auto_tag": "auto: dilin kendi rakamları varsa onlar, yoksa 0-9",
    "digits_set_latin": "Rakamlar her dilde 0-9 olarak ayarlandı",
    "digits_set_native": "Rakamlar, varsa her dilin kendi rakamlarına ayarlandı",
    "digits_auto": "Rakamlar auto olarak ayarlandı (dilin kendi rakamları varsa onlar, yoksa 0-9)",

    "icons_description": "Tercih edilen simge setini göster ya da ayarla",
    "icons_help_nerd": "her yerde Nerd Font glifleri (yazı tipiniz bir Nerd Font olmalı)",
    "icons_help_emoji": "her yerde standart emoji",
    "icons_help_plain": "her yerde düz Unicode",
    "icons_help_auto": "kaydedilmiş simgeleri sil ve terminalden algıla",
    "icons_detected": "Terminalden algılandı; yönlendirilen çıktı her zaman plain olur.",
    "icons_set_nerd": "Simgeler nerd olarak ayarlandı (Nerd Font glifleri)",
    "icons_set_emoji": "Simgeler emoji olarak ayarlandı (standart emoji)",
    "icons_set_plain": "Simgeler plain olarak ayarlandı (düz Unicode)",
    "icons_auto": "Simgeler auto olarak ayarlandı (terminalden algılanır)",

    "calendar_description": "Ay'ın izlediği geleneksel takvimi göster ya da ayarla",
    "calendar_help_chinese": "农历 — UTC+8 saat dilimine göre yeni aylarla başlayan aylar",
    "calendar_help_japanese": "旧暦 — aynı kurallar, UTC+9 saat dilimine göre",
    "calendar_help_korean": "음력 — aynı kurallar, UTC+9 saat dilimine göre",
    "calendar_help_vietnamese": "âm lịch — aynı kurallar, UTC+7 saat dilimine göre",
    "calendar_help_thai": "จันทรคติไทย — Suriyayart hesabı; วันพระ günleri ve bayramlarla",
    "calendar_help_hawaiian": ("Kaulana Mahina — Hawaiʻi üzerinde görülen ilk hilalden sayılan "
                               "geceler"),
    "calendar_help_samoan": ("American Samoa — Pago Pago üzerinde görülen ilk hilalden sayılan "
                             "geceler"),
    "calendar_help_chamorro": "Guam — Hagåtña üzerinde görülen ilk hilalden sayılan geceler",
    "calendar_help_refaluwasch": "CNMI — aynı geceler, CHamoru ve Refaluwasch adları birlikte",
    # The festivals by the names the moon panel gives them
    "calendar_help_islamic": ("Umm al-Qura — Suudi Arabistan'ın resmî kuralına göre Hicri tarih; "
                              "Ramazan, iki bayram ve diğer dini günlerle"),
    "calendar_help_hebrew": ("İbrani — sabit takvime göre tarih; Roş Aşana, Pesah ve diğer "
                             "bayramlarla"),
    "calendar_help_icelandic": ("Misseristal — eski İzlanda takviminin yaz ve kış haftaları, Harpa "
                                "ile Einmánuður arasındaki ayları, adı olan günleri ve kameri "
                                "ayları"),
    "calendar_help_almanac": "Old Farmer's Almanac — Ay'a göre bahçecilik ve solunar dönemler",
    "calendar_help_none": "dil ne olursa olsun takvim satırı yok",
    "calendar_help_auto": "kaydedilmiş takvimi sil ve dili izle",
    "calendar_natural": ("--lang zh ile chinese, ja ile japanese, ko ile korean, vi ile vietnamese, "
                         "th ile thai, fa, ar veya ur ile islamic, he ile hebrew, is ile icelandic; "
                         "aksi halde none"),
    "calendar_set_none": "Takvim kapatıldı; Ay paneli yalnızca evre satırlarını gösterir",
    "calendar_set_lunisolar": ("Takvim {choice} olarak ayarlandı: Ay, her dilde kameri tarihini, "
                               "güneş dönemini ve sıradaki bayramı gösterir"),
    "calendar_set_hawaiian": ("Takvim {choice} olarak ayarlandı: Ay her geceyi adlandırır — pō "
                              "mahina, anahulu ve tavsiyesi — her dilde"),
    "calendar_set_samoan": ("Takvim {choice} olarak ayarlandı: Ay her geceyi Amerikan Samoası ay "
                            "takvimine göre adlandırır — Masina Fou ile Masina Maunā arası — her "
                            "dilde"),
    "calendar_set_chamorro": ("Takvim {choice} olarak ayarlandı: Ay her geceyi Guam ay takvimine "
                              "göre adlandırır — Sinahen Håcha ile Sinahi arası — her dilde"),
    "calendar_set_refaluwasch": ("Takvim {choice} olarak ayarlandı: Ay her geceyi CNMI ay takvimine "
                                 "göre, CHamoru adını Refaluwasch adıyla yan yana vererek, her "
                                 "dilde adlandırır"),
    "calendar_set_islamic": ("Takvim {choice} olarak ayarlandı: Ay, her dilde Umm al-Qura takvimine "
                             "göre Hicri tarihi, gelecek ayı ve sıradaki dini günü gösterir"),
    "calendar_set_hebrew": ("Takvim {choice} olarak ayarlandı: Ay, her dilde İbrani tarihini, "
                            "gelecek ayı ve sıradaki bayramı gösterir"),
    "calendar_set_icelandic": ("Takvim {choice} olarak ayarlandı: Ay, her dilde eski İzlanda "
                               "takviminin yaz ya da kış haftasını, ayını, adı olan günlerini ve "
                               "kameri aylarını gösterir"),
    "calendar_set_thai": ("Takvim {choice} olarak ayarlandı: Ay, her dilde kameri tarihini, "
                          "sıradaki วันพระ gününü ve sıradaki bayramı gösterir"),
    "calendar_set_almanac": ("Takvim {choice} olarak ayarlandı: Ay, her dilde Old Farmer's Almanac "
                             "bahçecilik kuralını ve günün solunar dönemlerini gösterir"),
    "calendar_auto": ("Takvim auto olarak ayarlandı (--lang zh ile chinese, ja ile japanese, ko ile "
                      "korean, vi ile vietnamese, th ile thai, fa, ar veya ur ile islamic, he ile "
                      "hebrew, is ile icelandic; aksi halde none)"),

    # The prayers by their Turkish names, sabah to yatsı, and the schools
    # as Turkish writes them (Hanefi, Şafii)
    "hours_description": "sunshine komutunun günü okuduğu saat sistemini göster ya da ayarla",
    "hours_help_halachic": ("zmanim, Gr\"a görüşüne göre: gün doğumundan batımına on iki parça, "
                            "günün vakitleriyle"),
    "hours_help_halachic_mga": ("zmanim, Magen Avraham görüşüne göre: alot ile tzeit arası, her iki "
                                "yanda yetmiş iki dakika"),
    "hours_help_roman": "gündüz on iki horae, gece dört vigiliae",
    "hours_help_japanese": "不定時法 — Edo çanlarına göre altı gündüz koku ve altı gece koku",
    "hours_help_islamic": ("ülkenin hesaplama yöntemine göre sabahtan yatsıya namaz vakitleri ve "
                           "Ramazan'da oruç"),
    "hours_help_islamic_hanafi": "aynısı, Hanefi ikindisiyle",
    "hours_help_islamic_shafii": "aynısı, Şafii ikindisiyle",
    "hours_help_method": "{name} yöntemi",
    "hours_help_swahili": "Svahili saati: saa 1 asubuhi sabah yedide, saa 1 usiku akşam yedide",
    "hours_help_none": "dil ne olursa olsun saat sistemi yok",
    "hours_help_auto": "kaydedilmiş saat sistemini sil ve dili izle",
    "hours_natural": "--lang sw ile swahili, aksi halde none",
    "hours_run_to_choose": "Günü bunlardan biriyle okumak için {commands} komutunu çalıştırın.",
    "hours_run_auto": "Ayarı silmek için '{command}' komutunu çalıştırın.",
    "hours_set_none": "Saat sistemi kapatıldı; sunshine resmî saati kullanır",
    "hours_set_halachic": ("Saat sistemi {choice} olarak ayarlandı: sunshine günü Gr\"a görüşüne "
                           "göre zmanim ile okur: gün doğumundan batımına on iki saat ve alot ile "
                           "tzeit arasında günün vakitleri"),
    "hours_set_halachic_mga": ("Saat sistemi {choice} olarak ayarlandı: sunshine günü Magen Avraham "
                               "görüşüne göre zmanim ile okur: alot ile tzeit arasında on iki saat, "
                               "Güneş'in doğuşundan önce ve batışından sonra yetmiş iki dakika"),
    "hours_set_roman": ("Saat sistemi {choice} olarak ayarlandı: sunshine günü gündüzün on iki "
                        "horae ve gecenin dört vigiliae birimiyle okur"),
    "hours_set_japanese": ("Saat sistemi {choice} olarak ayarlandı: sunshine günü, Edo çanlarının "
                           "çaldığı gibi, 明六つ ile 暮六つ arasında gündüzün ve gecenin altışar "
                           "koku birimiyle okur"),
    "hours_set_islamic": ("Saat sistemi {choice} olarak ayarlandı: sunshine günü ülkenin hesaplama "
                          "yöntemine göre sabahtan yatsıya namaz vakitleriyle ve Ramazan'da "
                          "oruçla okur"),
    "hours_set_swahili": ("Saat sistemi {choice} olarak ayarlandı: sunshine günü Svahili saatiyle "
                          "okur: sabah altıdan başlayan on iki saat ve akşam altıdan başlayan on "
                          "iki saat; saa 1 asubuhi sabah yedidir"),
    "hours_set_islamic_hanafi": ("Saat sistemi {choice} olarak ayarlandı: sunshine günü Hanefi "
                                 "mezhebinin daha geç ikindi vaktiyle namaz vakitlerine göre okur"),
    "hours_set_islamic_shafii": ("Saat sistemi {choice} olarak ayarlandı: sunshine günü, ülke ne "
                                 "olursa olsun, Şafii mezhebinin ikindi vaktiyle namaz vakitlerine "
                                 "göre okur"),
    "hours_set_method": ("Saat sistemi {choice} olarak ayarlandı: sunshine günü, ülke ne olursa "
                         "olsun, {name} yöntemine göre namaz vakitleriyle okur"),
    "hours_auto": "Saat sistemi auto olarak ayarlandı (--lang sw ile swahili, aksi halde none)",

    "culture_description": ("sky komutunun çizdiği gök kültürünü göster ya da ayarla: hangi "
                            "geleneğin takımyıldızlarını ve yıldız adlarını kullandığını"),
    "culture_help_none": "dil ne olursa olsun IAU gökyüzü",
    "culture_help_auto": "kaydedilmiş kültürü sil ve dili izle",
    "culture_natural": "--lang zh ile chinese; aksi halde IAU gökyüzü",
    "culture_run_to_fix": ("Birini sabitlemek için 'linecast culture NAME' komutunu çalıştırın; "
                           "'linecast culture --help' hepsini listeler."),
    "culture_set_none": "Kültür kapatıldı; gökyüzü IAU takımyıldızlarını ve adlarını kullanır",
    "culture_set": ("Kültür {choice} olarak ayarlandı: gökyüzü her dilde şu geleneğin "
                    "takımyıldızlarını ve yıldız adlarını çizer: {title}"),
    "culture_auto": "Kültür auto olarak ayarlandı (--lang zh ile chinese; aksi halde IAU gökyüzü)",
}


DOCTOR = {
    "paths": "yollar",
    "terminal": "terminal",
    "preferences": "tercihler",
    "environment": "ortam",
    "providers": "sağlayıcılar",
    "version": "sürüm",
    "platform": "platform",
    "install": "kurulum",
    "settings": "ayarlar",
    "cache": "önbellek",
    "map_tiles": "harita karoları",
    "color": "renk",
    "size": "boyut",
    "icons": "simgeler",
    "glyph_check": "glif denetimi",
    "glyph_width": "glif genişliği",
    "theme": "tema",
    "right_to_left": "sağdan sola",
    "script_check": "yazı denetimi",
    "units": "birimler",
    "wind": "rüzgar",
    "clock": "saat",
    "dewpoint": "çiy noktası",
    "week": "hafta",
    "dates": "tarihler",
    "digits": "rakamlar",
    "location": "konum",
    "language": "dil",
    "calendar": "takvim",
    "culture": "kültür",
    "hours": "saatler",
    "install_temporary": "geçici (get.sh); kalıcı olması için `pip install linecast`",
    "settings_exists": "var; {keys}",
    "settings_ignored": "{name} (yok sayıldı)",
    "settings_no_keys": "anahtar yok",
    "not_created": "henüz oluşturulmadı",
    "cache_exists": "var; {count} dosya, {size}",
    # "{count} üzerinde", where "{count}'den fazla" would put a suffix on
    # the number
    "more_than": "{count} üzerinde",
    "cache_writable": "yazılabilir",
    "cache_not_writable": "yazılabilir DEĞİL ({reason})",
    "map_tiles_size": "bunun {size} kadarı (üst sınır {cap}, maps başlarken temizlenir)",
    "cache_legacy": "eski konum; bu silinince ~/Library/Caches/linecast devralır",
    "size_unknown": "bilinmiyor (terminal değil)",
    "unset": "ayarlanmamış",
    "set": "ayarlanmış",
    "not_tty": "stdout bir tty değil",
    "theme_classic": "sabit palet (--classic-colors)",
    "theme_probed": "terminal paleti (yoklandı)",
    "theme_not_tty": "sabit palet (yoklanmadı: stdout bir tty değil)",
    "theme_no_answer": "sabit palet (terminal yoklamaya yanıt vermedi)",
    "theme_tmux": "{name} içinde; terminal paletinin iletilmesi tmux 3.6 veya daha yenisini gerektirir",
    "icons_nerd": "nerd font (bu terminal glifleri içeriyor)",
    "icons_emoji": ("emoji (etkileşimli terminal; yazı tipiniz bir Nerd Font ise 'linecast icons "
                    "nerd' komutunu çalıştırın)"),
    "icons_plain_not_tty": "plain (stdout bir tty değil)",
    "icons_plain_console": ("plain (bu konsolun emoji çizdiği bilinmiyor; 'linecast icons' bir set "
                            "seçer)"),
    "glyphs_measured": "bu terminalin kendi yanıtları",
    "glyphs_assumed": "varsayıldı; terminal yoklamaya yanıt vermedi",
    "bidi_off": "sıralanmıyor (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("linecast yerleşimi yapar; terminal (LINECAST_BIDI=terminal) her parçayı "
                          "sıralar ve harfleri birleştirir"),
    "bidi_terminal_known": ("linecast yerleşimi yapar; {terminal} her parçayı sıralar ve harfleri "
                            "birleştirir"),
    "bidi_misplaces": ("{terminal}, sağdan sola metinden sonra geleni fazla sağa çizer ve linecast "
                       "bunu düzeltemez: Farsça, Arapça ya da İbranice için başka bir terminal "
                       "kullanın"),
    "bidi_reads_backwards": ("Farsça, Arapça ya da İbranice ters okunuyorsa terminalin kendi bidi "
                             "işlemesi kapalıdır: LINECAST_BIDI=linecast ayarlayın"),
    "bidi_linecast": ("linecast harfleri sıralar ve birleştirir, terminalden onları gönderildiği "
                      "gibi çizmesini ister"),
    "bidi_tmux": ("tmux içinde istek dış terminale yalnızca 'set -g allow-passthrough on' ile "
                  "ulaşır"),
    "tides_units": "gelgitler {units} ({source})",
    "location_auto": "auto (IP konum tespiti)",
    "nothing_set": "hiçbiri ayarlanmamış",
    "providers_skipped": "atlandı (--offline)",
}
