"""Indonesian.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Bahasa Indonesia"


SETTINGS = {
    "decimal": ",",
}


DAY_NAMES = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]


FULL_DAY_NAMES = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]


MONTHS = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
          "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
FULL_MONTHS = ["Januari", "Februari", "Maret", "April", "Mei", "Juni",
               "Juli", "Agustus", "September", "Oktober", "November", "Desember"]


# Indonesian writes the Persian months as English does (id.wikipedia,
# Kalender Persia).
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


MOON_PHASES = ["Bulan baru", "Sabit awal", "Kuarter pertama", "Cembung awal",
               "Bulan purnama", "Cembung akhir", "Kuarter akhir", "Sabit akhir"]


HELP = {
    "settings": "pengaturan",
    "save_settings": "Simpan perubahan",
    "unsaved": "belum disimpan",
    "saved": "tersimpan",
    "settings_saved": "Disimpan sebagai bawaan.",
    "hint_colors": "warna",
    "hint_mode": "mode",
    "hint_view": "ganti tampilan",
    "weather_views": "prakiraan / bulan / tahun",
    "month_colors": "suhu / selisih dari rata-rata",
    "history_refresh": "perbarui riwayat per jam",
    "hint_help": "bantuan",
    "key_wheel": "roda",
    "key_space": "spasi",
    "key_hover": "arahkan",
    "key_click": "klik",
    "key_drag": "seret",
    "key_enter": "enter",
    "forecast": "telusuri prakiraan",
    "now": "kembali ke sekarang",
    "alert": "baca peringatan",
    "radar_hover": "baca peringatan, suhu, dan angin",
    "browser": "buka peringatan di peramban",
    "refresh": "perbarui prakiraan",
    "time30": "geser waktu 30 menit",
    "time15": "geser waktu 15 menit",
    "year": "tampilan hari / tahun",
    "bar_colors": "warna batang",
    "sun_times": "waktu matahari terbit dan terbenam",
    "turn_moon": "putar Bulan",
    "hide_text": "sembunyikan / tampilkan teks",
    "calendar": "cakram / kalender",
    "months": "pindah bulan",
    "years": "pindah tahun",
    "days": "pindah hari",
    "ends": "awal / akhir",
    "tide_views": "tampilan hari / bulan / tahun / komposisi",
    "tide_views_no_year": "tampilan hari / bulan",
    "tide_times": "tinggi air pada jam itu",
    "moon_times": "fase dan waktu terbit / terbenam",
    "day": "buka cakram pada hari itu",
    "look": "lihat sekeliling",
    "target": "ke objek; sekali lagi ke waktu terbit",
    "figures": "pola / nama rasi bintang",
    "cultures": "tradisi langit",
    "calendars": "kalender tradisional",
    "play_time": "waktu: jam / hari / minggu per detik",
    "compass": "arah U, TL, T, TG, S, BD, B, BL",
    "zenith": "lihat lurus ke atas",
    "moon": "hadap Bulan saat di atas horizon",
    "frames": "langkahkan bingkai dan jeda",
    "play": "putar / jeda (kembali ke sekarang)",
    "temperature": "lapisan suhu",
    "wind": "lapisan angin",
    "alerts": "lapisan peringatan",
    "theme": "pilih tema",
    "satellite": "radar / satelit",
    "help_title": "tombol",
    "help_close": "esc tutup",
    "help_pan": "geser",
    "help_hover": "identifikasi",
    "help_zoom": "zoom",
    "help_search": "cari",
    "help_keys": "daftar ini",
    "help_quit": "keluar",
}


WEATHER = {
    "month_temperature": "Suhu per jam",
    "month_departure": "Selisih dari rata-rata per jam {span}",
    "month_from_average": "{value} dari rata-rata",
    "month_at_average": "rata-rata",
    "month_estimate": "Perkiraan model terbaru",
    "month_repeat": "Jam berulang: rata-rata kedua nilai",
    "month_small": "Tampilan ini memerlukan setidaknya {cols} kolom dan {rows} baris.",
    "month_loading": "Memuat riwayat per jam…",
    "month_unavailable": "Riwayat per jam tidak tersedia.",
    "month_partial": "Sebagian riwayat per jam tidak tersedia.",
    "month_average": "Rata-rata: jam yang sama, tanggal dalam rentang tujuh hari, sepuluh tahun.",
    "month_rows": "Dua hari per baris pada terminal pendek; arahkan kursor untuk membaca keduanya.",
    "month_missing": "Jam yang hilang tetap kosong; jam berulang dirata-ratakan.",
    "month_extremes": "Kolom kanan: nilai per jam terendah dan tertinggi pada setiap baris.",
    "today": "hari ini",
    "today_short": "Hri",
    "forecast_stale": "Prakiraan ini dari {day}; prakiraan yang lebih baru tidak dapat diambil.",
    "forecast_stale_at": "Prakiraan ini dari {day}; prakiraan yang lebih baru tidak dapat diambil pada {time}.",
    "forecast_fetching": "Mengambil prakiraan yang lebih baru…",
    "loading": "Memuat",
    "alerts_unavailable": "Peringatan tidak dapat diperiksa.",
    "alerts_stale": "Peringatan per {when}; peringatan yang lebih baru tidak dapat diperiksa.",
    "retry_run": "Jalankan lagi untuk mencoba kembali.",
    "retry_key": "Tekan r untuk mencoba lagi.",
    "credit_forecast": "Data cuaca dari {source}",
    "credit_alerts": "Peringatan dari {source}",
    "credit_current": "Cuaca terkini dari {source}",
    "credit_observed": "Diamati pukul {time} di {place}, {distance} dari sini",
    "metric_unit_sep": "\u00a0",
    "precip_inch": "″",
    "unit_kmh": "km/jam",
    "unit_kn": "knot",
    "feels": "terasa",
    "wind": "Angin",
    "gusts": "hemb.",
    "humidity": "Kelembapan",
    "chance": "peluang {p}",
    "chance_of": "peluang {what} {p}",
    "cloud": "Awan {p}",
    "heaviest_around": "terlebat sekitar {time}",
    "amount_between": "{amount} antara {a} dan {b}",
    "amount_all_day": "{amount} sepanjang hari",
    "dew_pt": "Tt embun",
    "uv": "UV",
    "aqi": "IKU",
    "until": "hingga {time}",
    # Sentence punctuation for the prose lines
    "sentence_end": ".",
    "sentence_join": ". ",
    # Feels-like line
    "feels_humid": "Kelembapan tinggi membuat udara terasa lebih gerah",
    "feels_sun": "Sinar matahari membuat udara terasa lebih panas",
    "feels_wind": "Angin membuat udara terasa lebih dingin",
    "feels_dry": "Udara kering membuat suhu terasa lebih sejuk",
    "feels_dry_cold": "Udara kering membuat suhu terasa lebih dingin",
    # Comparative line
    "same_temp": "hampir sama dengan {ref_day}",
    "bit_warmer": "sedikit lebih tinggi daripada {ref_day}",
    "bit_cooler": "sedikit lebih rendah daripada {ref_day}",
    "warmer": "lebih tinggi daripada {ref_day}",
    "cooler": "lebih rendah daripada {ref_day}",
    "much_warmer": "jauh lebih tinggi daripada {ref_day}",
    "much_cooler": "jauh lebih rendah daripada {ref_day}",
    "today_subj": "Suhu tertinggi hari ini",
    "tomorrow_subj": "Suhu tertinggi besok",
    "yesterday": "kemarin",
    "today_ref": "hari ini",
    "will_be": "{subject} diperkirakan {comparison}",
    # Precipitation line
    "ending": "{desc} akan reda {time}",
    "continuing": "{desc} akan terus turun sepanjang hari",
    "ending_becoming": "{desc} akan berubah menjadi {peak} {peak_time}, lalu reda {time}",
    "continuing_becoming": "{desc} akan berubah menjadi {peak} {peak_time} dan terus turun sepanjang hari",
    "starting": "{desc} kemungkinan turun {time}",
    "starting_becoming": "{desc} kemungkinan turun {time}, lalu berubah menjadi {peak} {peak_time}",
    "shortly": "sebentar lagi",
    "in_about_an_hour": "sekitar satu jam lagi",
    "in_a_couple_hours": "dalam beberapa jam",
    "around": "sekitar {time}",
    "around_noon": "sekitar tengah hari",
    # Tomorrow's hours and a span of hours, for rain and snow: "besok
    # dari pukul 7.00 hingga 10.00", "pukul" said once
    "around_tomorrow": "besok sekitar {time}",
    "span_hours": "dari {start} hingga {to}",
    "span_hours_tomorrow": "besok dari {start} hingga {to}",
    "noon": "tengah hari",
    "midnight": "tengah malam",
    "same_time": "pada saat yang sama",
    "overnight": "malam ini",
    "early_tomorrow_morning": "besok dini hari",
    "tomorrow_morning": "besok pagi",
    "tomorrow_afternoon": "besok siang",
    "tomorrow_evening": "besok malam",
    "on_day": "hari {day}",
    # Past precip
    "past_precip": "Dalam 24\u00a0jam terakhir turun {ptype} sebanyak {amt}",
    "snow": "salju",
    "rain": "hujan",
    "mixed_precip": "hujan bercampur salju",
    # Daily precip types
    "Snow": "Salju",
    "Rain": "Hujan",
    "Mix": "Camp.",
    "alert_unnamed": "Tidak diketahui",
    # Alert modal hints
    "q_to_close": "q untuk menutup",
    "o_to_open": "o untuk membuka di browser",
    "scroll": "gulir",
    "space_to_now": "spasi untuk kembali",
    # Historical comparison
    "hist_near_avg": "mendekati rata-rata",
    "hist_above_avg": "{diff} di atas rata-rata",
    "hist_below_avg": "{diff} di bawah rata-rata",
    "avg": "rata-rata",
    "of_water": "{amt} air",
    "degrees": "{n}\u00a0derajat",
    "warmer_by": "{diff} lebih tinggi daripada {ref_day}",
    "cooler_by": "{diff} lebih rendah daripada {ref_day}",
    "starting_chance": "Berpeluang terjadi {desc} {time}",
    "starting_chance_becoming": "Berpeluang terjadi {desc} {time}, lalu berubah menjadi {peak} {peak_time}",
    "starting_sure": "{desc} akan turun {time}",
    "starting_sure_becoming": "{desc} akan turun {time}, lalu berubah menjadi {peak} {peak_time}",
    "continuing_night": "{desc} akan terus turun sepanjang malam",
    "continuing_night_becoming": "{desc} akan berubah menjadi {peak} {peak_time} dan terus turun sepanjang malam",
    "more_later": "{desc} akan turun lagi {time}",
    "starting_ending": "{sentence} dan reda {time}",
    # "Hingga saat itu", for a deadline the sentence before has named
    "same_time_by": "saat itu",
    "snow_about": "sekitar {amt}",
    "snow_about_inch": "sekitar 1″",
    "snow_under_inch": "kurang dari 1″",
    "snow_by": "Hingga {time}, salju akan menumpuk setebal {amount}",
    "snow_first": "Sebelum itu, salju akan menumpuk setebal {amount}",
    "snow_more_ending": "{sentence} setelah bertambah tebal {amount}",
    "snow_more_by": "{sentence}, bertambah tebal {amount} hingga {time}",
    "snow_in_all": "{sentence}, dengan total {amount}",
    "fog_ending": "Kabut akan menghilang {time}",
    "fog_continuing": "Kabut akan bertahan sepanjang hari",
    "fog_continuing_night": "Kabut akan bertahan sepanjang malam",
    "fog_starting": "Kabut akan muncul {time}",
    "fog_starting_ending": "Kabut akan muncul {time} dan menghilang {end}",
    "then_early_morning": "pada dini hari",
    "then_morning": "pada pagi hari",
    "then_later_morning": "menjelang siang",
    "then_afternoon": "pada siang hari",
    "then_later_afternoon": "menjelang sore",
    "then_evening": "pada malam hari",
    "then_later_evening": "larut malam",
    "this_morning": "pagi ini",
    "this_afternoon": "siang ini",
    "this_evening": "sore ini",
    "tonight": "malam ini",
    "sky_clearing": "Langit akan cerah {time}",
    "sky_clouding": "Langit akan mendung {time}",
    "on_full_day": "hari {day}",
    "rain_next_chance": "Berpeluang terjadi {desc} {time}",
    "rain_next_likely": "{desc} kemungkinan turun {time}",
    "rain_next": "{desc} akan turun {time}",
    "on_two_days": "hari {first} dan {second}",
    "from_day_to_day": "dari hari {first} hingga {last}",
    "rain_run_heaviest": "{sentence}, terlebat {day}",
    "tomorrow_and_day": "besok dan hari {second}",
    "from_tomorrow_to_day": "dari besok hingga {last}",
    "on_tomorrow": "besok",
    "rain_run_with": "{sentence}, disertai {with} {day}",
    "rain_run_then": "{sentence}, lalu {with} {day}",
    "rain_run_heaviest_with": "{sentence}, terlebat {day} disertai {with}",
    "gusts_to": "Embusan angin akan mencapai {speed} {time}",
    "with_gusts": "{sentence}, disertai embusan angin hingga {speed}",
    "freeze_tonight": "Suhu akan turun di bawah titik beku {time}, hingga {temp}",
    "freeze_light": "Suhu akan turun di bawah titik beku {time}",
    "feels_ahead_hot": "Suhu akan terasa hingga {temp} {time}",
    "feels_ahead_hot_humid": "Kelembapan tinggi akan membuat suhu terasa hingga {temp} {time}",
    "feels_ahead_hot_sun": "Sinar matahari akan membuat suhu terasa hingga {temp} {time}",
    "feels_ahead_cold": "Suhu akan terasa serendah {temp} {time}",
    "feels_ahead_cold_wind": "Angin akan membuat suhu terasa serendah {temp} {time}",
    "will_be_then": "Suhu tertinggi diperkirakan {comparison}",
    "high_up_to": "Suhu akan naik hingga {temp} {time}",
    "high_only_up_to": "Suhu hanya akan naik hingga {temp} {time}",
    "highs_warmer": "Suhu akan naik {day}",
    "highs_cooler": "Suhu akan turun {day}",
    "highs_much_warmer": "Suhu akan naik tajam {day}",
    "highs_much_cooler": "Suhu akan turun tajam {day}",
    "highs_then_cooler": "{change}, lalu turun lagi {then}",
    "highs_then_warmer": "{change}, lalu naik lagi {then}",
}


CONDITIONS = {
    0: "Cerah", 1: "Cerah berawan", 2: "Berawan sebagian", 3: "Mendung",
    45: "Berkabut", 48: "Kabut beku",
    51: "Gerimis ringan", 53: "Gerimis", 55: "Gerimis lebat",
    56: "Gerimis beku", 57: "Gerimis beku",
    61: "Hujan ringan", 63: "Hujan", 65: "Hujan lebat",
    66: "Hujan beku", 67: "Hujan beku",
    71: "Salju ringan", 73: "Salju", 75: "Salju lebat", 77: "Butiran salju",
    80: "Hujan ringan sesaat", 81: "Hujan singkat", 82: "Hujan deras singkat",
    85: "Hujan salju singkat", 86: "Hujan salju deras",
    95: "Badai petir", 96: "Badai petir", 99: "Badai petir",
    "mostly_cloudy": "Berawan",
}


PRECIP = {
    51: "gerimis ringan", 53: "gerimis", 55: "gerimis lebat",
    56: "gerimis beku", 57: "gerimis beku",
    61: "hujan ringan", 63: "hujan", 65: "hujan lebat",
    66: "hujan beku", 67: "hujan beku",
    71: "salju ringan", 73: "salju", 75: "salju lebat", 77: "butiran salju",
    # A shower is rain that comes and goes, "sesaat"; a thunderstorm
    # is BMKG's "hujan petir".  Everything here "turun".
    80: "hujan ringan sesaat", 81: "hujan sesaat", 82: "hujan lebat sesaat",
    85: "hujan salju sesaat", 86: "hujan salju lebat",
    95: "hujan petir", 96: "hujan petir", 99: "hujan petir",
}


LOCATIONS = {
    "locations": "Lokasi",
    "add": "Tambah lokasi",
    "clear": "Hapus lokasi terbaru",
    "loading": "Memuat {name}…",
    "failed": "Tidak dapat memuat cuaca untuk {name}. Silakan coba lagi.",
    "save": "Simpan {name} sebagai bawaan",
    "saved": "{name} disimpan sebagai lokasi bawaan semua tampilan.",
    "save_failed": "Tidak dapat menyimpan lokasi bawaan. Silakan coba lagi.",
    "place_failed": "Tidak dapat memuat {name}. Silakan coba lagi.",
}


RADAR = {
    "loading": "memuat…",
    "hint": "spasi putar/jeda · gulir/←→ langkah · +/- zoom · seret untuk geser / wasd · 1 suhu · 2 angin · c tema · v satelit · q keluar",
    "theme": "tema",
    "now": "sekarang",
    "near": "{dist} {unit} di {dir} {name}",
    "compass": "U TL T TG S BD B BL",
    "forecast": "prakiraan",
    "echo_pct": "{pct}% gema",
    "cloud_pct": "{pct}% awan",
    "water": "air",
    "radar_unavailable": "radar tidak tersedia ({err})",
    "credit_model": "Model curah hujan dari {source} (tak ada radar di sini)",
    "no_frames": "tidak ada citra radar",
}


MAPS = {
    "hint": "wasd · v tampilan · / cari · ? bantuan",
    "hint_route": "r rute · n hapus",
    "credit_terrain": "Medan: {source}",
    "credit_lights": "Lampu: {source}",
    "credit_clouds": "Awan: {source}",
    "credit_lake_depths": "Kedalaman: {source}",
    "credit_directions": "Rute {source}",
    "unavailable": "medan tidak tersedia ({err})",
    "streets_unavailable": "ubin tidak tersedia ({err})",
    "offline": "tidak ada ubin",
    "mode_terrain": "medan",
    "mode_street": "jalan",
    "sun_over": "matahari di atas {place}",
    "search_prompt": "cari tempat",
    "search_dest_prompt": "cari tujuan",
    "search_origin_prompt": "cari titik awal",
    "search_hint": "↑↓ pilih · enter pergi · esc tutup",
    "search_none": "tidak ada hasil",
    "search_error": "pencarian tidak tersedia",
    "dir_wait": "menghitung…",
    "dir_none": "tidak ada rute",
    "dir_unavailable": "rute tidak tersedia",
    "profile_car": "berkendara",
    "profile_bike": "bersepeda",
    "profile_foot": "berjalan",
    "dir_from": "dari",
    "dir_to": "ke",
    "dir_mode": "moda",
    "steps_hint": "↑↓ langkah · esc tutup",
    "help_zoom_pointer": "zoom di penunjuk",
    "help_reset": "kembali ke awal",
    "help_view": "jalan · medan",
    "help_labels": "label & garis",
    "help_sky": "siang · awan",
    "sky_daylight": "siang",
    "sky_clouds": "awan",
    "help_spin": "putar bola dunia",
    "help_directions": "rute",
    "help_origin": "atur titik awal",
    "help_profile": "moda perjalanan",
    "poi_airport": "bandara",
    "poi_peak": "puncak",
    "poi_station": "stasiun",
    "poi_hospital": "rumah sakit",
    "poi_civic": "publik · sekolah",
    "poi_lodging": "penginapan",
    "poi_notable": "museum · objek wisata",
    "poi_worship": "rumah ibadah",
    "poi_ferry": "feri · pelabuhan",
    "poi_other": "tempat",
    "poi_capital": "ibu kota",
    "hov_motorway": "jalan tol",
    "hov_ramp": "jalan penghubung",
    "hov_trunk": "jalan raya",
    "hov_primary": "jalan utama",
    "hov_secondary": "jalan sekunder",
    "hov_minor": "jalan",
    "hov_service": "jalan layanan",
    "hov_path": "jalur setapak",
    "hov_rail": "rel kereta",
    "hov_transit": "jalur transit",
    "hov_ferry": "feri",
    "hov_river": "sungai",
    "hov_stream": "anak sungai",
    "hov_runway": "landasan pacu",
    "hov_taxiway": "landasan taksi",
    "hov_border": "batas",
    "hov_coast": "garis pantai",
    "hov_water": "air",
    "hov_park": "taman",
    "hov_building": "bangunan",
    "hov_urban": "kawasan terbangun",
}


TIDES = {
    "space_to_now": "spasi untuk kembali ke sekarang",
    "waves": "Gelombang",
    "swell": "Alun",
    "water": "Air",
    "tide_model": "Model pasang surut Open-Meteo",
    # "Pasut" is the usual short form of pasang surut, as BIG writes it.
    "model_point": "Model pasut",
    "station_id": "Stasiun {id}",
    "loading": "Memuat",
    "no_tides": "Tidak ada prakiraan pasang surut untuk {name}.",
    "load_failed": "Tidak dapat memuat pasang surut untuk {name}. Silakan coba lagi.",
    "high": "Pasang",
    "low": "Surut",
    "no_data": "Tidak ada data pasang surut",
    "flood_stage": "ambang banjir",
    "highest_on": "tertinggi {h} {date}",
    "predicted": "prakiraan",
    "measured": "pengukuran",
    "modeled": "model",
    "makeup_headline": "Penggerak pasang surut di sini",
    "makeup_twice": "Dua kali sehari",
    "makeup_once": "Sekali sehari",
    "makeup_moon": "Bulan",
    "makeup_sun": "Matahari",
    "makeup_distance": "Jarak Bulan",
    # "Tilt" is standing north or south of the equator; kemiringan would be a tilted
    # axis, and "lintang Bulan" is the falak term for the Moon's ecliptic latitude.
    "makeup_moon_tilt": "Deklinasi Bulan",
    "makeup_sun_tilt": "Deklinasi Matahari",
    "makeup_key_size": "Tiap nilai tinggi adalah separuh selisih surut–pasang dari penyebab itu.",
    "makeup_key_gain": "× membandingkannya dengan tinggi dari penyebab yang sama di samudra ideal.",
    "makeup_key_sea": "Bentuk dan kedalaman laut mengubah seberapa besar tinggi itu di sini.",
    "makeup_key_phases": "bulan baru, purnama",
    "makeup_mark_near": "p",
    "makeup_key_near": "Bulan terdekat dari Bumi",
    "makeup_key_far": "terjauh di utara, selatan",
    "makeup_key_equator": "di atas khatulistiwa",
}


SUNSHINE = {
    "today": "hari ini",
    "in_day": "{n} hari lagi",
    "in_days": "{n} hari lagi",
    "day_ago": "{n} hari lalu",
    "days_ago": "{n} hari lalu",
    "sky_night": "malam",
    "sky_astronomical": "senja astronomi",
    "sky_nautical": "senja nautika",
    "sky_civil": "senja sipil",
    "sky_astronomical_dawn": "fajar astronomi",
    "sky_nautical_dawn": "fajar nautika",
    "sky_civil_dawn": "fajar sipil",
    "sky_day": "siang",
    "midnight_sun": "matahari tengah malam",
    "polar_night": "malam kutub",
    "solar_noon": "tengah hari surya",
    "sunrise": "matahari terbit",
    "sunset": "matahari terbenam",
}


HOURS = {"night": "malam", "in_time": "dalam {dur}", "koku": "1 koku", "fast": "puasa",
         "midnight": "tengah malam", "iftar": "berbuka",
         "candles": "lilin", "candle_lighting": "penyalaan lilin"}



# The animals of the hours are the shio's, as Indonesian names them.
EDO_HOURS = {
    "ake_mutsu": "fajar enam",
    "ake_mutsu_full": "fajar enam, jam Kelinci",
    "asa_itsutsu": "pagi lima",
    "asa_itsutsu_full": "pagi lima, jam Naga",
    "asa_yotsu": "pagi empat",
    "asa_yotsu_full": "pagi empat, jam Ular",
    "hiru_kokonotsu": "tengah hari sembilan",
    "hiru_kokonotsu_full": "tengah hari sembilan, jam Kuda",
    "hiru_yatsu": "siang delapan",
    "hiru_yatsu_full": "siang delapan, jam Kambing",
    "yuu_nanatsu": "sore tujuh",
    "yuu_nanatsu_full": "sore tujuh, jam Monyet",
    "kure_mutsu": "senja enam",
    "kure_mutsu_full": "senja enam, jam Ayam",
    "yoru_itsutsu": "malam lima",
    "yoru_itsutsu_full": "malam lima, jam Anjing",
    "yoru_yotsu": "malam empat",
    "yoru_yotsu_full": "malam empat, jam Babi",
    "yoru_kokonotsu": "tengah malam sembilan",
    "yoru_kokonotsu_full": "tengah malam sembilan, jam Tikus",
    "yoru_yatsu": "malam delapan",
    "yoru_yatsu_full": "malam delapan, jam Kerbau",
    "akatsuki_nanatsu": "dini hari tujuh",
    "akatsuki_nanatsu_full": "dini hari tujuh, jam Macan",
}

PRAYERS = {
    "imsak": "Imsak",
    "fajr": "Subuh",
    "sunrise": "Terbit",
    "dhuhr": "Zuhur",
    "asr": "Asar",
    "maghrib": "Magrib",
    "isha": "Isya",
    "sunset": "Terbenam",
    "midnight": "Tengah malam",
}


MOON = {
    "illuminated": "{pct}% diterangi",
    "age": "hari {age} dari {total}",
    "lunar_age": "umur bulan {age} hr",
    "up_now": "Di atas cakrawala",
    "above_horizon": "{alt}° di atas cakrawala",
    "below_horizon": "Di bawah cakrawala",
    "moonrise": "Bulan terbit",
    "moonset": "Bulan terbenam",
    "in_days": "dalam {days} hr",
    "begins_at_sunset": "mulai saat matahari terbenam",
    "in_time": "dalam {dur}",
    "year_day": "Hari ke-{n} dari {total}",
    "week_of_summer": "minggu ke-{n} musim panas",
    "week_of_winter": "minggu ke-{n} musim dingin",
    "light_of_moon": "bulan membesar",
    "dark_of_moon": "bulan mengecil",
    "good_for": "Baik untuk {things}",
    "hold_off": "Tunda {things}",
    "light_good": "menyemai tanaman di atas tanah, menyambung, memindahkan tanam",
    "light_hold": "tanaman umbi",
    "dark_good": "tanaman umbi, memangkas, menyiangi",
    "dark_hold": "menyemai tanaman di atas tanah",
    "solunar_major": "Solunar utama",
    "solunar_minor": "minor",
    "spring_equinox": "Ekuinoks musim semi",
    "summer_solstice": "Solstis musim panas",
    "autumn_equinox": "Ekuinoks musim gugur",
    "winter_solstice": "Solstis musim dingin",
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "H",
    # The Chinese calendar's date as Indonesian writes it: "tanggal 15
    # bulan 8 Imlek"
    "lunar_date": "tanggal {day} bulan {month}",
    "lunar_date_leap": "tanggal {day} bulan kabisat {month}",
    "lunar_month_start": "bln {month}",
    # The Moon is "membesar" and "mengecil" here as in light_of_moon
    "thai_month": "bulan {month}",
    "thai_waxing": "{month} · hari ke-{day} bulan membesar",
    "thai_waning": "{month} · hari ke-{day} bulan mengecil",
    "animal_year": "Tahun {animal}",
    # Hari uposatha, as Indonesian Buddhists name the holy day
    # (id.wikipedia, Uposatha)
    "wan_phra": "Uposatha",
    "wan_phra_today": "Hari ini Uposatha",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Rosh Chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "Tiongkok",
    "japanese": "Jepang",
    "korean": "Korea",
    "vietnamese": "Vietnam",
    "thai": "Thailand",
    "hawaiian": "Hawaii",
    "samoan": "Samoa",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Hijriah",
    "hebrew": "Ibrani",
    "icelandic": "Islandia",
    "almanac": "Old Farmer's Almanac",
    "none": "tidak ada",
}



# id.wikipedia's Posisi matahari table, but for four names.  Cengbeng is
# KBBI's word for 清明.  The table's glosses for 小满, 芒种 and 处暑
# misread the Chinese, so Penuh kecil is from id.wikipedia's Xiaoman
# article, and Mangzhong and Berakhirnya musim panas are as CRI
# Indonesian names them.  The solstices as MOON names them.
SOLAR_TERMS = {
    "spring_equinox": "Ekuinoks musim semi",
    "clear_and_bright": "Cengbeng",
    "grain_rain": "Hujan padi-padian",
    "start_of_summer": "Awal musim panas",
    "grain_buds": "Penuh kecil",
    "grain_in_ear": "Mangzhong",
    "summer_solstice": "Solstis musim panas",
    "minor_heat": "Panas kecil",
    "major_heat": "Panas besar",
    "start_of_autumn": "Awal musim gugur",
    "end_of_heat": "Berakhirnya musim panas",
    "white_dew": "Embun putih",
    "autumn_equinox": "Ekuinoks musim gugur",
    "cold_dew": "Embun dingin",
    "frosts_descent": "Embun beku",
    "start_of_winter": "Awal musim dingin",
    "minor_snow": "Salju kecil",
    "major_snow": "Salju besar",
    "winter_solstice": "Solstis musim dingin",
    "minor_cold": "Dingin kecil",
    "major_cold": "Dingin besar",
    "start_of_spring": "Awal musim semi",
    "rain_water": "Air hujan",
    "awakening_of_insects": "Serangga bangun",
}


# China's as Indonesia keeps them (Tahun Baru Imlek, Cap Go Meh;
# id.wikipedia, Kalender Tionghoa and Festival Chongyang); Japan's,
# Korea's and Vietnam's under their own names.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Tahun Baru Imlek",
    "lantern_festival": "Cap Go Meh",
    "dragon_boat": "Festival Perahu Naga",
    "qixi": "Festival Qixi",
    "mid_autumn": "Festival Pertengahan Musim Gugur",
    "double_ninth": "Festival Chongyang",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết",
    "tet_nguyen_tieu": "Tết Nguyên Tiêu",
    "hung_kings": "Hari Peringatan Raja Hùng",
    "tet_doan_ngo": "Tết Đoan Ngọ",
    "vu_lan": "Vu Lan",
    "tet_trung_thu": "Festival Pertengahan Musim Gugur",
    "kitchen_gods": "Hari Dewa Dapur",
}


# The Buddhist days as Indonesian Buddhists name them (Magha Puja,
# Waisak, Asadha); the rest by their Thai names.
THAI_FESTIVALS = {
    "makha": "Magha Puja",
    "visakha": "Waisak",
    "asalha": "Asadha",
    "khao_phansa": "Khao Phansa",
    "ok_phansa": "Ok Phansa",
    "loy_krathong": "Loy Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Sumber: {site}",
}


# The shio, for animal_year
ZODIAC = {
    "rat": "Tikus",
    "ox": "Kerbau",
    "tiger": "Macan",
    "rabbit": "Kelinci",
    "dragon": "Naga",
    "snake": "Ular",
    "horse": "Kuda",
    "goat": "Kambing",
    "monkey": "Monyet",
    "rooster": "Ayam",
    "dog": "Anjing",
    "pig": "Babi",
}

HIJRI_MONTHS = {
    "muharram": "Muharam",
    "safar": "Safar",
    "rabi_al_awwal": "Rabiulawal",
    "rabi_al_thani": "Rabiulakhir",
    "jumada_al_ula": "Jumadilawal",
    "jumada_al_thani": "Jumadilakhir",
    "rajab": "Rajab",
    "shaban": "Syakban",
    "ramadan": "Ramadan",
    "shawwal": "Syawal",
    "dhu_al_qadah": "Zulkaidah",
    "dhu_al_hijjah": "Zulhijah",
}


HIJRI_OBSERVANCES = {
    "new_year": "Tahun Baru Islam",
    "ashura": "Asyura",
    "mawlid": "Maulid Nabi",
    "ramadan": "Awal Ramadan",
    "qadr": "Lailatulkadar",
    "eid_fitr": "Idulfitri",
    "arafah": "Hari Arafah",
    "eid_adha": "Iduladha",
}


SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Malam Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Matahari", "moon": "Bulan",
    "mercury": "Merkurius", "venus": "Venus", "mars": "Mars",
    "jupiter": "Jupiter", "saturn": "Saturnus", "uranus": "Uranus",
    "neptune": "Neptunus",
    "facing": "menghadap {dir}",
    "field_of_view": "lebar {deg}°",
    "overhead": "di zenit",
    "planets_none": "tidak ada planet terlihat",
    "star": "bintang",
    "magnitude": "mag {mag}",
    "search_prompt": "nama atau nomor katalog",
    "search_none": "tidak ada dengan nama itu",
    "rises_at": "{name} terbit pukul {time} di {dir}",
    "never_rises": "{name} tidak pernah terbit dari sini",
    "search_jump": "enter lagi untuk ke saat itu",
    "tradition": "tradisi",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "Belarus",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Tiongkok",
    "chinese-modern": "Tiongkok Modern",
    "hawaiian": "Hawaii",
    "indian": "Weda India",
    "japanese": "Rumah Bulan Jepang",
    "mandar": "Mandar",
    "maori": "Māori",
    "mongolian": "Mongolia",
    "norse": "Nordik",
    "romanian": "Rumania",
    "ruelle": "Ruelle",
    "sami": "Sami",
    "siberian": "Siberia",
    "tongan": "Tonga",
    "tukano": "Tukano",
    "snt": "Barat (Sky & Telescope)",
    "rey": "Barat (H.A.Rey)",
}


# id.wikipedia, Kalender Ibrani
HEBREW_MONTHS = {
    "nisan": "Nisan",
    "iyar": "Iyar",
    "sivan": "Siwan",
    "tammuz": "Tamus",
    "av": "Ab",
    "elul": "Elul",
    "tishrei": "Tisyri",
    "cheshvan": "Hesywan",
    "kislev": "Kislew",
    "tevet": "Tebet",
    "shevat": "Syebat",
    "adar": "Adar",
    "adar_2": "Adar II",
    "adar_1": "Adar I",
}


# The names id.wikipedia's Kalender Ibrani uses, Pesach as Paskah Yahudi
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh Hashanah",
    "yom_kippur": "Yom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shmini Atzeret",
    "simchat_torah": "Simchat Torah",
    "shemini_atzeret_simchat_torah": "Shmini Atzeret / Simchat Torah",
    "hanukkah": "Hanukkah",
    "tu_bishvat": "Tu Bishvat",
    "purim": "Purim",
    "pesach": "Paskah Yahudi",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha B'Av",
}


# The command line.  Opsi for an option or a flag, bawaan for a
# default, pengaturan for a setting, berkas for a file, as the rest of
# the file and Indonesian software have them.
CLI = {
    "or_two": "{first} atau {last}",
    "or_more": "{rest}, atau {last}",

    "usage_description": ("linecast {version} — cuaca, sinar matahari, bulan, langit, pasang "
                          "surut, radar, dan peta untuk terminal"),
    "section_commands": "perintah",
    "section_settings": "pengaturan (jalankan tanpa nilai untuk melihat, beri nilai untuk mengatur)",
    "section_housekeeping": "pemeliharaan",
    "usage_epilog": ("Untuk sekali jalan, sebuah opsi menggantikan pengaturan: --location "
                     "\"Yogyakarta\" atau 41.88,-87.63, --lang id, --imperial, --24h. Jalankan "
                     "perintah apa pun dengan --help untuk melihat opsinya."),
    "moon_tonight": "{icon} {name}, {percent} diterangi",
    "blurb_weather": "Cuaca saat ini, kurva suhu hari ini, prakiraan, dan peringatan",
    "blurb_sunshine": "Lintasan matahari di langit, dari fajar hingga senja, atau sepanjang tahun",
    "blurb_moon": "Bulan seperti tampak malam ini, terbit dan terbenamnya, dan kalender bulanan",
    "blurb_sky": "Bintang, planet, dan Bima Sakti di atas Anda, seperti yang Anda lihat",
    "blurb_tides": "Grafik pasang surut dari stasiun terdekat, atau model global jika tidak ada",
    "blurb_radar": "Radar cuaca di peta, sejam terakhir dan sejam ke depan",
    "blurb_maps": "Peta jalan, relief medan berbayang, dan rute",
    "blurb_link": "Perintah pendek weather, moon, … di samping linecast",
    "blurb_doctor": "Letak berkas, kemampuan terminal, dan penyedia yang merespons",
    "blurb_completion": "Skrip pelengkapan untuk bash, zsh, fish, atau nushell",
    "blurb_location": "Tempat tetap, alih-alih tebakan dari alamat IP Anda",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: satuan kecepatan angin, apa pun satuan lainnya",
    "blurb_clock": "12 jam atau 24 jam",
    "blurb_week": "{choices}: hari pertama minggu di tampilan bulanan moon",
    "blurb_dewpoint": "{choices}: garis titik embun yang redup di belakang kurva suhu per jam",
    "blurb_dates": "{choices}, untuk menulis tanggal (solar-hijri adalah bawaan dalam bahasa Persia)",
    "blurb_digits": ("latin (0-9) atau native, untuk menulis angka (native, ۰-۹, adalah bawaan "
                     "dalam bahasa Persia)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: kalender tradisional untuk tampilan bulan",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong, dan tujuh belas lainnya, atau "
                      "none: tradisi rasi bintang yang digambar sky"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili, atau none: "
                    "sistem jam yang dipakai sunshine untuk membaca hari"),

    "argparse_usage": "penggunaan: ",
    "argparse_options": "opsi",
    "argparse_positionals": "argumen posisi",
    "argparse_error": "{prog}: galat: {message}",

    "help_flag": "tampilkan pesan bantuan ini lalu keluar",
    "version_flag": "tampilkan nomor versi program lalu keluar",
    "debug_flag": "tampilkan info diagnostik di stderr",

    "view_epilog": "Dalam tampilan interaktif, tekan ? untuk kontrol; Esc menutup bantuan.",
    "group_units_clock_language": "satuan, jam, dan bahasa",
    "group_units_language": "satuan dan bahasa",
    "group_clock_language": "jam dan bahasa",
    "group_language": "bahasa",
    "group_icons_colors": "ikon dan warna",
    "group_output": "keluaran",
    "group_other": "lainnya",

    "location_help": "lokasi sebagai 'lat,lng' atau nama tempat",
    "celsius_help": "suhu dalam Celsius, apa pun satuan lainnya",
    "fahrenheit_help": "suhu dalam Fahrenheit, apa pun satuan lainnya",
    "kn_knots": "kn (knot)",
    "wind_units_help": ("{choices}\nKecepatan angin dalam satuan ini, apa pun satuan lainnya. "
                        "Bawaan: mph dengan satuan imperial; dengan satuan metrik, m/s dalam "
                        "bahasa yang prakiraannya memakai m/s, selain itu km/h; 'linecast wind' "
                        "menyimpan pilihan"),
    "clock_24_help": "format 24 jam",
    "clock_12_help": "format 12 jam",
    "lang_help": ("{codes}; atau varian regional: {variants}\nBahasa yang digunakan linecast. "
                  "Bawaan: bahasa terminal; 'linecast language' menyimpan pilihan"),
    "icons_help": ("glyph Nerd Font, emoji standar, atau Unicode polos. Bawaan: yang dapat "
                   "ditampilkan terminal; 'linecast icons' menyimpan pilihan"),
    "classic_colors_help": "palet tetap, alih-alih palet yang disesuaikan dengan warna terminal",
    "print_help": "cetak sekali, alih-alih tampilan interaktif",
    "width_help": ("lebar tampilan dalam sel atau persentase terminal, misalnya 80 atau 50% "
                   "(sekaligus --print)"),
    "height_help": ("tinggi tampilan dalam sel atau persentase terminal, misalnya 24 atau 50% "
                    "(sekaligus --print)"),
    "oneline_help": "satu baris saja, untuk bilah status atau prompt",
    "prose_help": "cetak prakiraan dalam bentuk kalimat; setelah --oneline jika digabungkan",
    "json_help": "keluaran JSON yang dapat dibaca mesin (sekaligus --print)",
    "search_help": "cari lokasi lalu keluar",

    "zoom_invalid": "harus berupa derajat di atas 0, bukan {value}",
    "dimension_invalid": "harus berupa jumlah sel positif atau persentase (0 < % <= 100)",
    "wind_units_invalid": "harus {choices}, bukan {value}",
    "flags_together": "{first} tidak dapat digabungkan dengan {second}",
    "size_flags_together": ("--width dan --height mengatur ukuran tampilan; tidak dapat dipakai "
                            "dengan {flags}"),
    "view_flag_refused_today": ("{flag} tidak punya keluaran {mode} ({flag} adalah tampilan; "
                                "{mode} menggambarkan hari ini)"),
    "view_flag_refused_now": ("{flag} tidak punya keluaran {mode} ({flag} adalah tampilan; "
                              "{mode} menggambarkan saat ini)"),

    "weather_metric_help": "satuan metrik: Celsius, km/jam (m/s dalam bahasa yang memakainya), mm",
    "weather_imperial_help": "satuan imperial: Fahrenheit, mph, inci",
    "weather_temp_range_help": ("skala grafik suhu: tahun yang lazim di tempat ini (climate), "
                                "prakiraan ini saja (forecast), atau -40 hingga 50°C (world). "
                                "Bawaan: auto, yaitu climate jika jendela cukup tinggi"),
    "weather_no_shading_help": "tanpa arsiran siang dan malam di belakang grafik per jam",
    "weather_dewpoint_help": "garis titik embun yang redup di belakang kurva suhu per jam",
    "weather_year_help": ("buka di tampilan tahun: suhu tertinggi, terendah, dan curah hujan "
                          "dibandingkan sepuluh tahun terakhir (v berganti prakiraan / bulan / "
                          "tahun)"),
    "weather_month_help": ("buka di suhu per jam bulan ini (panah untuk berpindah bulan; m "
                           "berganti suhu / selisih)"),
    "weather_month_departure_help": "buka di selisih bulan ini dari rata-rata per jam sepuluh tahun",

    "tides_metric_help": "tinggi dalam meter",
    "tides_imperial_help": "tinggi dalam kaki",
    "tides_location_help": ("cari stasiun terdekat dari 'lat,lng' atau nama tempat, alih-alih "
                            "lokasi Anda"),
    "tides_station_help": "ID atau nama stasiun (penyedia mana pun)",
    "tides_search_help": "cari stasiun lalu keluar; tanpa kata kunci, sama dengan --nearby",
    "tides_nearby_help": "tampilkan daftar stasiun pasang surut terdekat lalu keluar",
    "tides_month_help": ("buka di tampilan bulan: satu baris untuk pasang surut tiap hari (v "
                         "berganti tampilan)"),
    "tides_year_help": ("buka di tampilan tahun: rentang harian yang diprakirakan dan ekstrem "
                        "terukur, jika ada; memerlukan sumber dengan prakiraan sepanjang tahun"),
    "tides_makeup_help": ("buka di penggerak pasang surut: penyebabnya sepanjang bulan, tahun, dan "
                          "siklus panjang Bulan; memerlukan sumber dengan prakiraan sepanjang "
                          "tahun"),

    "sunshine_no_text_help": ("sembunyikan teks pendukung, kecuali lokasi dan jam (t: tampilkan/"
                              "sembunyikan)"),
    "sunshine_year_help": ("buka di tampilan tahun: setiap hari dalam setahun sebagai kolom langit "
                           "siang dan malam (v berpindah antartampilan)"),
    "sunshine_dst_help": ("di tampilan tahun, tunjukkan pergantian jam sebagai undakan, tiap hari "
                          "dengan selisih UTC-nya sendiri (bawaan: selisih hari ini sepanjang "
                          "tahun)"),
    "sunshine_hours_help": ("{choices}\nMembaca hari dalam sistem jam suatu tradisi. Waktu salat "
                            "menurut konvensi atau mazhab tertentu, seperti islamic-mwl, tercantum "
                            "di 'linecast hours --help'. Bawaan: sistem bahasa Anda sendiri, jika "
                            "ada; 'linecast hours' menyimpan pilihan"),

    "moon_no_text_help": ("sembunyikan teks tampilan cakram (t: tampilkan/sembunyikan; kalender "
                          "tidak berubah)"),
    "moon_month_help": ("buka di tampilan bulan: kalender fase-fase bulan ini (v berpindah "
                        "antartampilan)"),
    "moon_calendar_help": ("{choices}\nMenambahkan kalender tradisional dan hari rayanya, atau "
                           "Old Farmer's Almanac. Bawaan: kalender bahasa Anda sendiri, jika ada; "
                           "'linecast calendar' menyimpan pilihan"),
    "moon_week_start_help": ("hari pertama minggu di tampilan bulan. Bawaan: yang dipakai kalender "
                             "negara Anda; 'linecast week' menyimpan pilihan"),

    "sky_facing_help": ("arah pandang: titik mata angin (N, NE, E, …) atau arah dalam derajat "
                        "(bawaan: Bulan jika di atas cakrawala, jika tidak planet yang terang, "
                        "jika tidak selatan)"),
    "sky_at_help": ("buka pada objek langit berdasarkan nama atau ID katalog (Vega, Jupiter, "
                    "Orion, M31), diperbesar untuk membingkainya"),
    "sky_fov_help": ("berapa derajat langit selebar layar, 6 hingga 236 (bawaan 110; perbesar "
                     "langsung dengan + dan -)"),
    "sky_culture_help": ("{choices}\nMenggambar rasi bintang dan nama bintang tradisi lain sebagai "
                         "pengganti milik IAU; c berpindah antartradisi secara langsung. Bawaan: "
                         "langit bahasa Anda sendiri, jika ada; 'linecast culture' menyimpan "
                         "pilihan"),

    "radar_metric_help": ("satuan metrik: Celsius, km/jam (m/s dalam bahasa yang memakainya), "
                          "kilometer"),
    "radar_imperial_help": "satuan imperial: Fahrenheit, mph, mil",
    "radar_zoom_help": "derajat lintang yang ditampilkan dari atas ke bawah (bawaan 6)",
    "radar_theme_help": ("{choices}\nSkala warna untuk hujan dan salju; t memilih secara "
                         "langsung. Bawaan: terminal, skala dari palet terminal Anda sendiri"),
    "radar_layer_help": ("{choices}\nYang ditampilkan peta: hujan dan salju dari radar, atau "
                         "mosaik awan satelit per jam; S beralih di antara keduanya secara "
                         "langsung. Bawaan: radar"),
    "radar_layers_help": ("{choices}\nDitambahkan di atasnya: suhu sebagai rona dan angin sebagai "
                          "panah; 1 dan 2 menyalakan atau mematikannya secara langsung. Bawaan: "
                          "tidak keduanya"),
    "radar_source_help": ("librewxr, rainviewer, atau iem (NEXRAD, hanya AS): satu sumber citra, "
                          "alih-alih yang dipilih untuk tempat itu, untuk membandingkan tampilan "
                          "masing-masing"),

    "maps_metric_help": "satuan metrik: kilometer dan meter",
    "maps_imperial_help": "satuan imperial: mil dan kaki",
    "maps_no_text_help": ("sembunyikan baris atas dan bawah (t: tampilkan/sembunyikan; f mengatur "
                          "label)"),
    "maps_zoom_help": ("derajat lintang yang ditampilkan dari atas ke bawah (bawaan 0.05 di "
                       "tampilan jalan, 4 di medan)"),
    "maps_view_help": ("peta jalan (street), relief medan (terrain), atau now: bola dunia medan "
                       "dengan siang hari dan awan, berputar perlahan dengan teks dan label "
                       "tersembunyi (t, f, spasi menampilkannya). Bawaan: street"),
    "maps_to_help": "rute ke suatu tempat atau 'lat,lng' dari titik awal",
    "maps_from_help": "rute dari suatu tempat atau 'lat,lng' (bawaan: lokasi Anda)",
    "maps_profile_help": "{choices}: cara menempuh rute (bawaan car)",

    "completion_description": ("Cetak skrip pelengkapan untuk shell, mencakup setiap perintah, "
                               "opsi, dan nama pendek"),
    "completion_epilog": ("Bash dan zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: simpan skrip di "
                          "~/.config/nushell/completions lalu `use` dari config.nu; skrip itu "
                          "mencakup nama pendek yang sudah dibuat `linecast link` saat itu."),
    "completion_shell_help": "bash, zsh, fish, atau nu (nushell)",
    "completion_unknown_shell": "linecast completion: shell '{shell}' tidak dikenal",
    "completion_shells": "Pilihan yang ada: {shells}",

    "link_description": "Buat (atau hapus) perintah pendek sebagai tautan ke linecast",
    "link_dir_help": "tempat menaruh tautan (bawaan: di samping linecast)",
    "link_remove_help": "hapus tautan yang dibuat perintah ini",
    "link_in": "di {directory}:",
    "link_linked": "{name}: ditautkan ke linecast",
    "link_copied": "{name}: salinan linecast",
    "link_kept": "sudah ditautkan: {names}",
    "link_refused": ("{name}: ada program lain terpasang di sini, dibiarkan (sebagai gantinya, "
                     "alias {name}='linecast {name}')"),
    "link_not_on_path": "{directory} tidak ada di PATH Anda.",
    "link_removed": "dihapus: {names}",
    "link_none_removed": "tidak ada yang perlu dihapus",
    "link_not_ours": "{name}: bukan tautan ke linecast, dibiarkan",
    "link_no_binary": ("linecast link memerlukan berkas biner linecast yang terpasang; jalankan "
                       "sebagai `linecast link`, bukan melalui python -m."),
    "link_not_a_directory": "{directory} bukan direktori.",
    "link_cannot_write": ("Tidak dapat menulis di {directory}: {reason}. --dir menaruh tautan di "
                          "direktori milik Anda sendiri yang ada di PATH, seperti ~/.local/bin."),

    "unknown_command": "linecast: perintah '{command}' tidak dikenal",
    "did_you_mean": "Maksud Anda '{command}'?",
    "run_help": "Jalankan 'linecast --help' untuk melihat cara penggunaan.",
    "place_not_found": "Tidak ada lokasi yang cocok dengan \"{query}\".",
    "place_off_planet": ("\"{query}\" tidak ada di planet ini: lintang berkisar dari -90 hingga 90, "
                         "dan bujur dari -180 hingga 180."),
    "search_failed": "Pencarian gagal: {error}",
    "location_unknown": "Lokasi tidak dapat ditentukan.",
    "weather_unavailable": "Data cuaca tidak dapat diambil.",
    # "atau:" is padded to the width of "Penggunaan:"
    "search_usage_flag": "Penggunaan: {prog} --location LAT,LNG",
    "search_usage_or": "      atau: linecast location set LAT,LNG",
    "search_usage": "Penggunaan: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: profil '{profile}' tidak valid — pilih {choices}",
    "maps_geocoder_unreachable": "maps: layanan geokode untuk {flag} tidak dapat dihubungi",
    "radar_unknown_theme": "Tema radar \"{theme}\" tidak dikenal. Tema: {themes}.",
    "radar_unknown_layers": "Lapisan radar tidak dikenal dalam \"{layers}\". Lapisan: temp, wind.",
    "radar_unknown_layer": "Lapisan radar tidak dikenal. Lapisan: radar, satellite.",
    "radar_unknown_source": "Sumber radar tidak dikenal. Sumber: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "bukan arah: {text}",
    "sky_not_found": "tidak ada apa pun di langit yang bernama {name}",
    "sky_not_found_near": "tidak ada apa pun di langit yang bernama {name}; maksud Anda {near}?",
    "tides_no_station_matching": ("Tidak ada stasiun yang cocok dengan \"{query}\". Coba `linecast "
                                  "tides --nearby` untuk melihat daftar stasiun terdekat."),
    "tides_location_unknown": "Lokasi untuk mencari stasiun pasang surut tidak dapat ditentukan.",
    "tides_no_station": ("Tidak ada stasiun pasang surut dalam radius 100 mil laut, dan model "
                         "pasang surut global tidak mencakup tempat ini (di daratan?)."),
    "tides_no_station_try": ("Coba `linecast tides --nearby` untuk melihat daftar stasiun "
                             "terdekat, atau `linecast tides --station <ID atau nama>`."),
    "tides_tidecheck_hint": ("Untuk cakupan stasiun yang lebih luas, atur LINECAST_TIDECHECK_KEY "
                             "(gratis di tidecheck.com)."),
    "tides_view_unavailable": ("{flag} tidak tersedia untuk {station}: sumber ini tidak punya "
                               "prakiraan sepanjang tahun; coba --month"),
    "tides_nearest": "Stasiun pasang surut terdekat:",
    "tides_more_stations": "... dan {n} lainnya",
    "tides_station_hint": "Gunakan `linecast tides --station <ID atau nama>` untuk melihat salah satunya.",
    "tidecheck_used": "TideCheck: {used} dari {limit} permintaan gratis terpakai hari ini (UTC)",
    "tidecheck_spent": ("TideCheck: semua {limit} permintaan gratis hari ini (UTC) sudah terpakai; "
                        "hanya hasil tersimpan sampai kuota diatur ulang"),
    "tidecheck_sent": "TideCheck: {used} permintaan terkirim hari ini (UTC)",

    "doctor_description": ("Tampilkan tempat linecast menyimpan berkasnya, apa yang dilihatnya "
                           "dari terminal, dan penyedia mana yang merespons"),
    "doctor_offline_help": "lewati pemeriksaan penyedia",
    "doctor_json_help": "laporan yang sama sebagai satu objek JSON, untuk laporan bug",

    "setting_fixed": "tetap",
    "setting_overridden": "Pengaturan tersimpan ({saved}) ditimpa oleh {source}.",
    "setting_run_to_fix": "Jalankan {commands} untuk menetapkannya.",
    "setting_run_to_fix_one": "Jalankan {commands} untuk menetapkan salah satunya.",
    "setting_run_auto_default": "Jalankan '{command}' untuk kembali ke bawaan.",
    "setting_run_auto_again": "Jalankan '{command}' untuk kembali mengikuti bahasa.",
    "setting_run_auto_instead": "Jalankan '{command}' untuk mengikuti bahasa sebagai gantinya.",
    "setting_help_show": "tampilkan pengaturan {name} saat ini (bawaan)",
    "setting_help_auto_language": "hapus pengaturan tersimpan dan ikuti bahasa",
    "config_unsaved": "Tidak dapat menyimpan pengaturan ke {path}: {reason}",
    "config_unreadable": "berkas tidak dapat dibaca ({error}); perbaiki atau hapus, lalu coba lagi",
    "config_not_object": "berkas tidak berisi objek JSON; perbaiki atau hapus, lalu coba lagi",

    "location_description": "Tampilkan atau atur lokasi tetap yang menggantikan geolokasi IP",
    "location_help_set": "simpan lokasi tetap",
    "location_help_place": "nama tempat atau 'lat,lng'",
    "location_help_auto": "hapus lokasi tetap dan gunakan geolokasi IP",
    "location_help_search": "tampilkan daftar tempat yang cocok dengan kata kunci",
    "location_help_query": "sebagian nama tempat",
    "location_auto_tag": "auto (geolokasi IP)",
    "location_run_auto": "Jalankan 'linecast location auto' untuk kembali ke geolokasi IP.",
    "location_set": "Lokasi diatur ke {label} ({latlng})",
    "location_auto": "Lokasi diatur ke auto (geolokasi IP)",

    "language_description": "Tampilkan atau atur bahasa yang digunakan linecast",
    "language_help_action": ("tampilkan bahasa saat ini (bawaan), simpan kode bahasa, atau auto "
                             "untuk mengikuti bahasa terminal"),
    "language_epilog": ("Bahasa: {codes}; varian regional: {variants}. Nama lokal juga dapat "
                        "dipakai (zh-TW adalah zh-Hant, pt_BR adalah pt), dan kode dua huruf lain "
                        "disimpan untuk penyedia yang menerbitkan dalam bahasa itu (misalnya "
                        "peringatan India), sementara selebihnya tetap dalam bahasa Inggris."),
    "language_invalid": "'{value}' bukan kode bahasa; pilih dari {codes}",
    "language_unspoken": ("bukan bahasa yang digunakan linecast, jadi bahasa Inggris kecuali "
                          "penyedia memilikinya"),
    "language_default": "bawaan",
    "language_pick": "Jalankan 'linecast language <code>' untuk memilih salah satu:",
    "language_variants": "atau varian regional:",
    "language_run_auto": "Jalankan 'linecast language auto' untuk mengikuti bahasa terminal.",
    "language_set": "Bahasa diatur ke {code} ({name})",
    "language_auto_locale": "Bahasa diatur ke auto ({code} {name}, dari {source})",
    "language_auto_english": "Bahasa diatur ke auto (bahasa Inggris)",

    "units_description": "Tampilkan atau atur satuan ukur pilihan",
    "units_help_metric": "Celsius, km/jam (m/s dalam beberapa bahasa), mm, dan meter di mana saja",
    "units_help_imperial": "Fahrenheit, mph, inci, dan kaki di mana saja",
    "units_help_auto": "hapus satuan tersimpan dan gunakan satuan negara Anda",
    "units_auto_unknown": "auto: negara tidak diketahui, jadi metric",
    "units_set_metric": "Satuan diatur ke metric (Celsius, km/jam atau m/s, mm, meter)",
    "units_set_imperial": "Satuan diatur ke imperial (Fahrenheit, mph, inci, kaki)",
    "units_auto": "Satuan diatur ke auto (metrik; imperial di AS)",

    "wind_description": "Tampilkan atau atur satuan kecepatan angin di weather dan radar",
    "wind_help_kmh": "kilometer per jam, apa pun satuan lainnya",
    "wind_help_ms": "meter per detik, apa pun satuan lainnya",
    "wind_help_mph": "mil per jam, apa pun satuan lainnya",
    "wind_help_kn": "knot, apa pun satuan lainnya",
    "wind_help_auto": "hapus satuan angin tersimpan dan ikuti satuan serta bahasa",
    "wind_auto_tag": "auto: satuan {units}, {code}",
    "wind_set": "Kecepatan angin diatur ke {unit}",
    "wind_auto": "Kecepatan angin diatur ke auto (mengikuti satuan dan bahasa)",

    "clock_description": "Tampilkan atau atur format jam pilihan (12 jam atau 24 jam)",
    "clock_help_12": "format 12 jam di mana saja",
    "clock_help_24": "format 24 jam di mana saja",
    "clock_help_auto": "hapus format jam tersimpan dan gunakan format negara Anda",
    "clock_value": "{n} jam",
    "clock_auto_unknown": "auto: negara tidak diketahui, jadi 24 jam",
    "clock_set": "Jam diatur ke format {n} jam",
    "clock_auto": "Jam diatur ke auto (mengikuti negara)",

    "week_description": "Tampilkan atau atur hari pertama minggu di tampilan bulanan moon",
    "week_help_monday": "minggu dimulai hari Senin di mana saja",
    "week_help_sunday": "minggu dimulai hari Minggu di mana saja",
    "week_help_saturday": "minggu dimulai hari Sabtu di mana saja",
    "week_help_auto": "hapus pengaturan minggu tersimpan dan gunakan kebiasaan negara Anda",
    "week_auto_unknown": "auto: negara tidak diketahui, jadi monday",
    "week_set": "Minggu diatur dimulai pada {week}",
    "week_auto": "Minggu diatur ke auto (mengikuti negara)",

    "dewpoint_description": "Tampilkan atau atur garis titik embun pada grafik per jam",
    "dewpoint_help_off": "tanpa garis titik embun pada grafik per jam",
    "dewpoint_help_on": "garis titik embun yang redup di belakang kurva suhu per jam",
    "dewpoint_help_auto": "hapus pengaturan tersimpan (bawaan: off)",
    "dewpoint_set": "Garis titik embun diatur ke {value}",
    "dewpoint_auto": "Garis titik embun diatur ke auto (bawaan: off)",

    "dates_description": "Tampilkan atau atur kalender untuk menulis tanggal",
    "dates_help_gregorian": "tanggal Masehi dalam setiap bahasa",
    "dates_help_solar_hijri": "tanggal Hijriah Syamsiah, kalender sipil Iran, dalam setiap bahasa",
    "dates_auto_tag": "auto: solar-hijri dengan --lang fa, selain itu gregorian",
    "dates_set": "Tanggal diatur ke kalender {choice} dalam setiap bahasa",
    "dates_auto": "Tanggal diatur ke auto (solar-hijri dengan --lang fa, selain itu gregorian)",

    "digits_description": "Tampilkan atau atur digit untuk menulis angka",
    "digits_help_latin": "0-9 dalam setiap bahasa",
    "digits_help_native": ("digit milik bahasa itu sendiri (۰-۹ Persia dalam bahasa Persia); "
                           "bahasa tanpa digit sendiri tidak terpengaruh"),
    "digits_auto_tag": "auto: digit milik bahasa itu jika ada, selain itu 0-9",
    "digits_set_latin": "Digit diatur ke 0-9 dalam setiap bahasa",
    "digits_set_native": "Digit diatur ke milik masing-masing bahasa, jika ada",
    "digits_auto": "Digit diatur ke auto (digit milik bahasa itu jika ada, selain itu 0-9)",

    "icons_description": "Tampilkan atau atur set ikon pilihan",
    "icons_help_nerd": "glyph Nerd Font di mana saja (fon Anda harus Nerd Font)",
    "icons_help_emoji": "emoji standar di mana saja",
    "icons_help_plain": "Unicode polos di mana saja",
    "icons_help_auto": "hapus ikon tersimpan dan deteksi dari terminal",
    "icons_detected": "Terdeteksi dari terminal; keluaran lewat pipe selalu plain.",
    "icons_set_nerd": "Ikon diatur ke nerd (glyph Nerd Font)",
    "icons_set_emoji": "Ikon diatur ke emoji (emoji standar)",
    "icons_set_plain": "Ikon diatur ke plain (Unicode polos)",
    "icons_auto": "Ikon diatur ke auto (dideteksi dari terminal)",

    # "Bulan" is both the month and the Moon; the moon command is
    # "tampilan bulan", the view, where the sentence would blur them.
    "calendar_description": "Tampilkan atau atur kalender tradisional untuk tampilan bulan",
    "calendar_help_chinese": "农历 — awal bulan pada bulan baru, menurut UTC+8",
    "calendar_help_japanese": "旧暦 — aturan yang sama pada UTC+9",
    "calendar_help_korean": "음력 — aturan yang sama pada UTC+9",
    "calendar_help_vietnamese": "âm lịch — aturan yang sama pada UTC+7",
    "calendar_help_thai": "จันทรคติไทย — aritmetika Suriyayart, dengan วันพระ dan hari raya",
    "calendar_help_hawaiian": ("Kaulana Mahina — malam dihitung dari bulan sabit pertama yang "
                               "terlihat di atas Hawaiʻi"),
    "calendar_help_samoan": ("Samoa Amerika — malam dihitung dari bulan sabit pertama yang "
                             "terlihat di atas Pago Pago"),
    "calendar_help_chamorro": ("Guam — malam dihitung dari bulan sabit pertama yang terlihat di "
                               "atas Hagåtña"),
    "calendar_help_refaluwasch": "CNMI — malam yang sama, nama CHamoru dan Refaluwasch bersama-sama",
    "calendar_help_islamic": ("Umm al-Qura — tanggal Hijriah menurut aturan sipil Arab Saudi, "
                              "dengan Ramadan, Idulfitri dan Iduladha, dan hari besar lainnya"),
    "calendar_help_hebrew": ("Ibrani — tanggal menurut kalender tetap, dengan Rosh Hashanah, "
                             "Pesach, dan hari raya lainnya"),
    "calendar_help_icelandic": ("Misseristal — minggu-minggu musim panas dan musim dingin kalender "
                                "Islandia lama, bulan-bulannya dari Harpa hingga Einmánuður, serta "
                                "hari dan bulan kamariahnya yang bernama"),
    "calendar_help_almanac": "Old Farmer's Almanac — berkebun menurut bulan dan periode solunar",
    "calendar_help_none": "tanpa baris kalender, apa pun bahasanya",
    "calendar_help_auto": "hapus kalender tersimpan dan ikuti bahasa",
    "calendar_natural": ("chinese dengan --lang zh, japanese dengan ja, korean dengan ko, "
                         "vietnamese dengan vi, thai dengan th, islamic dengan fa, ar atau ur, hebrew "
                         "dengan he, icelandic dengan is; selain itu none"),
    "calendar_set_none": "Kalender dimatikan; panel bulan hanya menampilkan baris fase",
    "calendar_set_lunisolar": ("Kalender diatur ke {choice}: tampilan bulan menampilkan tanggal "
                               "lunar, posisi matahari, dan hari raya berikutnya dalam setiap "
                               "bahasa"),
    "calendar_set_hawaiian": ("Kalender diatur ke {choice}: tampilan bulan menamai setiap malam — "
                              "pō mahina, anahulu-nya, dan nasihatnya — dalam setiap bahasa"),
    "calendar_set_samoan": ("Kalender diatur ke {choice}: tampilan bulan menamai setiap malam "
                            "menurut kalender bulan Samoa Amerika — Masina Fou hingga Masina "
                            "Maunā — dalam setiap bahasa"),
    "calendar_set_chamorro": ("Kalender diatur ke {choice}: tampilan bulan menamai setiap malam "
                              "menurut kalender bulan Guam — Sinahen Håcha hingga Sinahi — dalam "
                              "setiap bahasa"),
    "calendar_set_refaluwasch": ("Kalender diatur ke {choice}: tampilan bulan menamai setiap malam "
                                 "menurut kalender bulan CNMI, nama CHamoru dengan nama "
                                 "Refaluwasch di sampingnya, dalam setiap bahasa"),
    "calendar_set_islamic": ("Kalender diatur ke {choice}: tampilan bulan menampilkan tanggal "
                             "Hijriah menurut kalender Umm al-Qura, bulan berikutnya, dan hari "
                             "besar berikutnya dalam setiap bahasa"),
    "calendar_set_hebrew": ("Kalender diatur ke {choice}: tampilan bulan menampilkan tanggal "
                            "Ibrani, bulan berikutnya, dan hari raya berikutnya dalam setiap "
                            "bahasa"),
    "calendar_set_icelandic": ("Kalender diatur ke {choice}: tampilan bulan menampilkan minggu "
                               "musim panas atau musim dingin, bulannya, serta hari dan bulan "
                               "kamariah yang bernama dari kalender Islandia lama dalam setiap "
                               "bahasa"),
    "calendar_set_thai": ("Kalender diatur ke {choice}: tampilan bulan menampilkan tanggal "
                          "lunarnya, วันพระ berikutnya, dan hari raya berikutnya dalam setiap "
                          "bahasa"),
    "calendar_set_almanac": ("Kalender diatur ke {choice}: tampilan bulan menampilkan aturan "
                             "berkebun Old Farmer's dan periode solunar hari itu dalam setiap "
                             "bahasa"),
    "calendar_auto": ("Kalender diatur ke auto (chinese dengan --lang zh, japanese dengan ja, "
                      "korean dengan ko, vietnamese dengan vi, thai dengan th, islamic dengan fa, "
                      "ar atau ur, hebrew dengan he, icelandic dengan is; selain itu none)"),

    # The prayers by the names PRAYERS gives them: Subuh, Asar, Isya
    "hours_description": "Tampilkan atau atur sistem jam yang dipakai sunshine untuk membaca hari",
    "hours_help_halachic": ("zmanim menurut Gr\"a: matahari terbit hingga terbenam dibagi dua "
                            "belas, dengan penanda hari itu"),
    "hours_help_halachic_mga": ("zmanim menurut Magen Avraham: alot hingga tzeit, tujuh puluh dua "
                                "menit di kedua sisi"),
    "hours_help_roman": "dua belas horae pada siang hari, empat vigiliae pada malam hari",
    "hours_help_japanese": "不定時法 — enam koku siang dan enam koku malam, menurut lonceng Edo",
    "hours_help_islamic": ("waktu salat, Subuh hingga Isya, menurut konvensi negara, dan puasa "
                           "di bulan Ramadan"),
    "hours_help_islamic_hanafi": "sama, dengan Asar mazhab Hanafi",
    "hours_help_islamic_shafii": "sama, dengan Asar mazhab Syafii",
    "hours_help_method": "konvensi {name}",
    "hours_help_swahili": ("waktu Swahili: saa 1 asubuhi pukul tujuh pagi, saa 1 usiku pukul "
                           "tujuh malam"),
    "hours_help_none": "tanpa sistem jam, apa pun bahasanya",
    "hours_help_auto": "hapus sistem jam tersimpan dan ikuti bahasa",
    "hours_natural": "swahili dengan --lang sw, selain itu none",
    "hours_run_to_choose": "Jalankan {commands} untuk membaca hari dengan salah satunya.",
    "hours_run_auto": "Jalankan '{command}' untuk menghapus pengaturan.",
    "hours_set_none": "Sistem jam dimatikan; sunshine tetap memakai jam sipil",
    "hours_set_halachic": ("Sistem jam diatur ke {choice}: sunshine membaca hari dalam zmanim "
                           "menurut Gr\"a: dua belas jam dari matahari terbit hingga terbenam, dan "
                           "penanda hari itu dari alot hingga tzeit"),
    "hours_set_halachic_mga": ("Sistem jam diatur ke {choice}: sunshine membaca hari dalam zmanim "
                               "menurut Magen Avraham: dua belas jam dari alot hingga tzeit, tujuh "
                               "puluh dua menit di kedua sisi Matahari"),
    "hours_set_roman": ("Sistem jam diatur ke {choice}: sunshine membaca hari dalam dua belas "
                        "horae siang dan empat vigiliae malam"),
    "hours_set_japanese": ("Sistem jam diatur ke {choice}: sunshine membaca hari dalam enam koku "
                           "siang dan malam, 明六つ hingga 暮六つ, seperti yang dipukul lonceng "
                           "Edo"),
    "hours_set_islamic": ("Sistem jam diatur ke {choice}: sunshine membaca hari dalam waktu salat, "
                          "Subuh hingga Isya, menurut konvensi negara, dan puasa di bulan "
                          "Ramadan"),
    "hours_set_swahili": ("Sistem jam diatur ke {choice}: sunshine membaca hari dalam waktu "
                          "Swahili: dua belas jam dari pukul enam pagi dan dua belas jam dari "
                          "pukul enam sore, saa 1 asubuhi pukul tujuh"),
    "hours_set_islamic_hanafi": ("Sistem jam diatur ke {choice}: sunshine membaca hari dalam waktu "
                                 "salat dengan Asar mazhab Hanafi yang lebih lambat"),
    "hours_set_islamic_shafii": ("Sistem jam diatur ke {choice}: sunshine membaca hari dalam waktu "
                                 "salat dengan Asar mazhab Syafii, apa pun negaranya"),
    "hours_set_method": ("Sistem jam diatur ke {choice}: sunshine membaca hari dalam waktu salat "
                         "menurut konvensi {name}, apa pun negaranya"),
    "hours_auto": "Sistem jam diatur ke auto (swahili dengan --lang sw, selain itu none)",

    "culture_description": ("Tampilkan atau atur tradisi langit yang digambar perintah sky: rasi "
                            "bintang dan nama bintang dari tradisi mana yang dipakainya"),
    "culture_help_none": "langit IAU, apa pun bahasanya",
    "culture_help_auto": "hapus tradisi tersimpan dan ikuti bahasa",
    "culture_natural": "chinese dengan --lang zh; selain itu langit IAU",
    "culture_run_to_fix": ("Jalankan 'linecast culture NAME' untuk menetapkan salah satunya; "
                           "'linecast culture --help' menampilkan daftarnya."),
    "culture_set_none": "Tradisi langit dimatikan; sky tetap memakai rasi bintang dan nama IAU",
    "culture_set": ("Tradisi langit diatur ke {choice}: sky menggambar rasi bintang dan nama "
                    "bintang tradisi {title} dalam setiap bahasa"),
    "culture_auto": "Tradisi langit diatur ke auto (chinese dengan --lang zh; selain itu langit IAU)",
}


DOCTOR = {
    "paths": "jalur",
    "terminal": "terminal",
    "preferences": "preferensi",
    "environment": "lingkungan",
    "providers": "penyedia",
    "version": "versi",
    "platform": "platform",
    "install": "instalasi",
    "settings": "pengaturan",
    "cache": "cache",
    "map_tiles": "ubin peta",
    "color": "warna",
    "size": "ukuran",
    "icons": "ikon",
    "glyph_check": "cek glyph",
    "glyph_width": "lebar glyph",
    "theme": "tema",
    "right_to_left": "kanan ke kiri",
    "script_check": "cek aksara",
    "units": "satuan",
    "wind": "angin",
    "clock": "jam",
    "dewpoint": "titik embun",
    "week": "minggu",
    "dates": "tanggal",
    "digits": "digit",
    "location": "lokasi",
    "language": "bahasa",
    "calendar": "kalender",
    "culture": "tradisi",
    "hours": "sistem jam",
    "install_temporary": "sementara (get.sh); `pip install linecast` untuk memasangnya tetap",
    "settings_exists": "ada; {keys}",
    "settings_ignored": "{name} (diabaikan)",
    "settings_no_keys": "tanpa kunci",
    "not_created": "belum dibuat",
    "cache_exists": "ada; {count} berkas, {size}",
    "more_than": "lebih dari {count}",
    "cache_writable": "dapat ditulis",
    "cache_not_writable": "TIDAK dapat ditulis ({reason})",
    "map_tiles_size": "{size} di antaranya (batas {cap}, dibersihkan saat maps dimulai)",
    "cache_legacy": "lokasi lama; ~/Library/Caches/linecast mengambil alih setelah yang ini dihapus",
    "size_unknown": "tidak diketahui (bukan terminal)",
    "unset": "tidak diatur",
    "set": "diatur",
    "not_tty": "stdout bukan tty",
    "theme_classic": "palet tetap (--classic-colors)",
    "theme_probed": "palet terminal (diperiksa)",
    "theme_not_tty": "palet tetap (tidak diperiksa: stdout bukan tty)",
    "theme_no_answer": "palet tetap (terminal tidak menjawab pemeriksaan)",
    "theme_tmux": "di dalam {name}; penerusan palet terminal memerlukan tmux 3.6 atau lebih baru",
    "icons_nerd": "nerd font (terminal ini menyertakan glyph-nya)",
    "icons_emoji": ("emoji (terminal interaktif; jalankan 'linecast icons nerd' jika fon Anda "
                    "Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout bukan tty)",
    "icons_plain_console": ("plain (konsol ini tidak diketahui dapat menggambar emoji; 'linecast "
                            "icons' memilih set)"),
    "glyphs_measured": "jawaban terminal ini sendiri",
    "glyphs_assumed": "diasumsikan; terminal tidak menjawab pemeriksaan",
    "bidi_off": "tidak diurutkan (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminal (LINECAST_BIDI=terminal) mengurutkan setiap bagian dan "
                          "menyambung hurufnya, di tempat yang ditata linecast"),
    "bidi_terminal_known": ("{terminal} mengurutkan setiap bagian dan menyambung hurufnya, di "
                            "tempat yang ditata linecast"),
    "bidi_misplaces": ("{terminal} menggambar teks setelah teks kanan-ke-kiri terlalu jauh ke "
                       "kanan, dan linecast tidak dapat memperbaikinya: untuk bahasa Persia, Arab, "
                       "atau Ibrani, gunakan terminal lain"),
    "bidi_reads_backwards": ("jika bahasa Persia, Arab, atau Ibrani terbaca terbalik, rendering "
                             "bidi bawaan terminal mati: atur LINECAST_BIDI=linecast"),
    "bidi_linecast": ("linecast mengurutkan dan menyambung huruf, lalu meminta terminal "
                      "menggambarnya apa adanya"),
    "bidi_tmux": ("di dalam tmux, permintaan itu sampai ke terminal luar hanya dengan 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "pasang surut {units} ({source})",
    "location_auto": "auto (geolokasi IP)",
    "nothing_set": "tidak ada yang diatur",
    "providers_skipped": "dilewati (--offline)",
}
