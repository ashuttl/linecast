"""Vietnamese.

en.py is the reference, with every key and notes on each; a key
left out here reads in English.
"""


LANGUAGE_NAME = "Tiếng Việt"


SETTINGS = {
    "decimal": ",",
    "numeric_month_axis": True,
    "absolute_seasons": True,
    "calendar": "vietnamese",
}


DAY_NAMES = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]


FULL_DAY_NAMES = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ Nhật"]


# Vietnamese months are numbered; CLDR's short form.
MONTHS = [
    "thg 1",
    "thg 2",
    "thg 3",
    "thg 4",
    "thg 5",
    "thg 6",
    "thg 7",
    "thg 8",
    "thg 9",
    "thg 10",
    "thg 11",
    "thg 12",
]


# Vietnamese writes the Persian months as English does (vi.wikipedia,
# Lịch Iran).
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


MOON_PHASES = ["Trăng non", "Trăng lưỡi liềm đầu tháng", "Trăng thượng huyền", "Trăng khuyết đầu tháng",
               "Trăng tròn", "Trăng khuyết cuối tháng", "Trăng hạ huyền", "Trăng lưỡi liềm cuối tháng"]


HELP = {
    "settings": "cài đặt",
    "save_settings": "Lưu thay đổi",
    "unsaved": "chưa lưu",
    "saved": "đã lưu",
    "settings_saved": "Đã lưu làm mặc định.",
    "hint_colors": "màu",
    "hint_mode": "chế độ",
    "hint_view": "đổi chế độ xem",
    "weather_views": "dự báo / tháng / năm",
    "month_colors": "nhiệt độ / độ lệch so với trung bình",
    "history_refresh": "làm mới lịch sử theo giờ",
    "hint_help": "trợ giúp",
    "key_wheel": "con lăn",
    "key_space": "phím cách",
    "key_hover": "rê chuột",
    "key_click": "nhấp",
    "key_drag": "kéo",
    "key_enter": "enter",
    "forecast": "duyệt dự báo",
    "now": "trở về hiện tại",
    "alert": "đọc cảnh báo",
    "radar_hover": "đọc cảnh báo, nhiệt độ và gió",
    "browser": "mở cảnh báo trong trình duyệt",
    "refresh": "tải lại dự báo",
    "time30": "dịch thời gian 30 phút",
    "time15": "dịch thời gian 15 phút",
    "year": "xem theo ngày / năm",
    "bar_colors": "màu cột",
    "sun_times": "giờ mặt trời mọc và lặn",
    "turn_moon": "xoay Mặt Trăng",
    "hide_text": "ẩn / hiện chữ",
    "calendar": "xem đĩa / lịch",
    "months": "lùi hoặc tiến một tháng",
    "years": "lùi hoặc tiến một năm",
    "days": "lùi hoặc tiến một ngày",
    "ends": "đầu / cuối",
    "tide_views": "xem theo ngày / tháng / năm / thành phần",
    "tide_views_no_year": "xem theo ngày / tháng",
    "tide_times": "mực nước vào giờ đó",
    "moon_times": "pha và giờ mọc / lặn",
    "day": "mở ngày ở dạng đĩa",
    "look": "nhìn quanh",
    "target": "đến mục tiêu; lần nữa đến lúc nó mọc",
    "figures": "hình vẽ / tên chòm sao",
    "cultures": "truyền thống bầu trời",
    "calendars": "lịch truyền thống",
    "play_time": "chạy thời gian: giờ / ngày / tuần mỗi giây",
    "compass": "nhìn về B, ĐB, Đ, ĐN, N, TN, T, TB",
    "zenith": "nhìn thẳng lên",
    "moon": "nhìn về Mặt Trăng khi nó đang lên",
    "frames": "từng khung hình và tạm dừng",
    "play": "phát / tạm dừng (tạm dừng trở về hiện tại)",
    "temperature": "lớp nhiệt độ",
    "wind": "lớp gió",
    "alerts": "lớp cảnh báo",
    "theme": "chọn chủ đề",
    "satellite": "radar / vệ tinh",
    "help_title": "phím",
    "help_close": "esc đóng",
    "help_pan": "di chuyển",
    "help_hover": "nhận diện",
    "help_zoom": "thu phóng",
    "help_search": "tìm kiếm",
    "help_keys": "danh sách này",
    "help_quit": "thoát",
}


WEATHER = {
    "month_temperature": "Nhiệt độ theo giờ",
    "month_departure": "Độ lệch so với trung bình theo giờ giai đoạn {span}",
    "month_from_average": "{value} so với trung bình",
    "month_at_average": "trung bình",
    "month_estimate": "Ước tính gần đây từ mô hình",
    "month_repeat": "Giờ lặp lại: trung bình của hai giá trị",
    "month_small": "Chế độ xem này cần ít nhất {cols} cột và {rows} hàng.",
    "month_loading": "Đang tải lịch sử theo giờ…",
    "month_unavailable": "Không có lịch sử theo giờ.",
    "month_partial": "Một phần lịch sử theo giờ không có sẵn.",
    "month_average": "Trung bình: cùng giờ, các ngày trong phạm vi bảy ngày, mười năm.",
    "month_rows": "Hai ngày mỗi hàng khi cửa sổ thấp; di chuột để đọc cả hai.",
    "month_missing": "Giờ thiếu để trống; giờ lặp lại được lấy trung bình.",
    "month_extremes": "Cột bên phải: giá trị theo giờ thấp nhất và cao nhất ở mỗi hàng.",
    "today": "Hôm nay",
    "today_short": "Nay",
    "forecast_stale": "Dự báo này là của {day}; không tải được bản mới hơn.",
    "forecast_stale_at": "Dự báo này là của {day}; không tải được bản mới hơn lúc {time}.",
    "forecast_fetching": "Đang tải dự báo mới hơn…",
    "loading": "Đang tải",
    "alerts_unavailable": "Không kiểm tra được cảnh báo.",
    "alerts_stale": "Cảnh báo tính đến {when}; không tải được bản mới hơn.",
    "retry_run": "Chạy lại để thử lại.",
    "retry_key": "Nhấn r để thử lại.",
    "credit_forecast": "Dữ liệu thời tiết: {source}",
    "credit_alerts": "Cảnh báo: {source}",
    "credit_current": "Thời tiết hiện tại: {source}",
    "credit_observed": "Quan trắc lúc {time} tại {place}, cách {distance}",
    "precip_inch": "″",
    # Vietnamese sets units off with a space: 3 mm, 12 km/h.
    "metric_unit_sep": "\u00a0",
    "feels": "cảm giác",
    "wind": "Gió",
    "gusts": "giật",
    "humidity": "Độ ẩm",
    "chance": "khả năng {p}",
    "chance_of": "khả năng {what} {p}",
    "amount_between": "{amount} từ {a} đến {b}",
    "amount_all_day": "{amount} trong cả ngày",
    "cloud": "Mây {p}",
    "heaviest_around": "mạnh nhất vào khoảng {time}",
    "dew_pt": "Đ. sương",
    "uv": "UV",
    "aqi": "AQI",
    "until": "đến {time}",
    "sentence_end": ".",
    "sentence_join": ". ",
    "feels_humid": "Độ ẩm cao khiến trời có cảm giác nóng hơn",
    "feels_sun": "Nắng khiến trời có cảm giác nóng hơn",
    "feels_wind": "Gió khiến trời có cảm giác lạnh hơn",
    "feels_dry": "Không khí khô khiến trời có cảm giác lạnh hơn",
    "same_temp": "gần bằng {ref_day}",
    "bit_warmer": "cao hơn {ref_day} một chút",
    "bit_cooler": "thấp hơn {ref_day} một chút",
    "warmer": "cao hơn {ref_day}",
    "cooler": "thấp hơn {ref_day}",
    "much_warmer": "cao hơn {ref_day} nhiều",
    "much_cooler": "thấp hơn {ref_day} nhiều",
    "today_subj": "Nhiệt độ cao nhất hôm nay",
    "tomorrow_subj": "Nhiệt độ cao nhất ngày mai",
    "yesterday": "hôm qua",
    "today_ref": "hôm nay",
    "will_be": "{subject} sẽ {comparison}",
    "ending": "{desc} sẽ ngừng {time}",
    "continuing": "{desc} sẽ kéo dài cả ngày",
    "ending_becoming": "{desc} sẽ chuyển thành {peak} {peak_time}, rồi ngừng {time}",
    "continuing_becoming": "{desc} sẽ chuyển thành {peak} {peak_time} và kéo dài cả ngày",
    "starting": "{desc} nhiều khả năng sẽ bắt đầu {time}",
    "starting_becoming": "{desc} nhiều khả năng sẽ bắt đầu {time}, rồi chuyển thành {peak} {peak_time}",
    "shortly": "trong giờ tới",
    "in_about_an_hour": "trong khoảng một giờ nữa",
    "in_a_couple_hours": "trong vài giờ nữa",
    "around": "vào khoảng {time}",
    "around_noon": "vào khoảng giữa trưa",
    # Tomorrow's hours and a span of hours, for rain and snow: "từ 7h
    # đến 10h ngày mai"
    "around_tomorrow": "vào khoảng {time} ngày mai",
    "span_hours": "từ {start} đến {end}",
    "span_hours_tomorrow": "từ {start} đến {end} ngày mai",
    "noon": "giữa trưa",
    "midnight": "nửa đêm",
    "same_time": "cùng lúc đó",
    "overnight": "trong đêm",
    "early_tomorrow_morning": "sáng sớm mai",
    "tomorrow_morning": "sáng mai",
    "tomorrow_afternoon": "chiều mai",
    "tomorrow_evening": "tối mai",
    "on_day": "vào {day}",
    "past_precip": "Lượng {ptype} trong 24\u00a0giờ qua là {amt}",
    "snow": "tuyết",
    "rain": "mưa",
    "mixed_precip": "mưa lẫn tuyết",
    "Snow": "Tuyết",
    "Rain": "Mưa",
    "Mix": "Hỗn hợp",
    "alert_unnamed": "Không rõ",
    "q_to_close": "q để đóng",
    "o_to_open": "o để mở trong trình duyệt",
    "scroll": "cuộn",
    "space_to_now": "phím cách để về hiện tại",
    "hist_near_avg": "gần trung bình",
    "hist_above_avg": "cao hơn trung bình {diff}",
    "hist_below_avg": "thấp hơn trung bình {diff}",
    "avg": "trung bình",
    "of_water": "{amt} nước",
    "degrees": "{n}\u00a0độ",
    "warmer_by": "cao hơn {ref_day} {diff}",
    "cooler_by": "thấp hơn {ref_day} {diff}",
    "starting_chance": "Có thể có {desc} {time}",
    "starting_chance_becoming": "Có thể có {desc} {time}, rồi chuyển thành {peak} {peak_time}",
    "starting_sure": "{desc} sẽ bắt đầu {time}",
    "starting_sure_becoming": "{desc} sẽ bắt đầu {time}, rồi chuyển thành {peak} {peak_time}",
    "continuing_night": "{desc} sẽ kéo dài suốt đêm",
    "continuing_night_becoming": "{desc} sẽ chuyển thành {peak} {peak_time} và kéo dài suốt đêm",
    "more_later": "{desc} sẽ trở lại {time}",
    # Over a span of hours, or likely in a part of the day, nothing
    # "starts": "Nhiều khả năng có mưa từ 17h đến 20h"
    "starting_span": "Nhiều khả năng có {desc} {time}",
    "starting_span_becoming": "Nhiều khả năng có {desc} {time}, rồi chuyển thành {peak} {peak_time}",
    "starting_sure_span": "Sẽ có {desc} {time}",
    "starting_ending": "{sentence} và kết thúc {time}",
    # "Đến lúc đó", for a deadline the sentence before has named
    "same_time_by": "lúc đó",
    "snow_about": "khoảng {amt}",
    "snow_about_inch": "khoảng 1″",
    "snow_under_inch": "chưa đến 1″",
    "snow_by": "Đến {time}, tuyết sẽ dày {amount}",
    "snow_first": "Trước đó, tuyết sẽ dày {amount}",
    "snow_more_ending": "{sentence} sau khi dày thêm {amount}",
    "snow_more_by": "{sentence}, đến {time} sẽ dày thêm {amount}",
    "snow_in_all": "{sentence}, tổng cộng {amount}",
    "fog_ending": "Sương mù sẽ tan {time}",
    "fog_continuing": "Sương mù sẽ kéo dài cả ngày",
    "fog_continuing_night": "Sương mù sẽ kéo dài suốt đêm",
    "fog_starting": "{time} có sương mù",
    "fog_starting_ending": "{time} có sương mù, {end} sương sẽ tan",
    "then_early_morning": "vào sáng sớm",
    "then_morning": "vào buổi sáng",
    "then_later_morning": "vào cuối buổi sáng",
    "then_afternoon": "vào buổi chiều",
    "then_later_afternoon": "vào cuối buổi chiều",
    "then_evening": "vào buổi tối",
    "then_later_evening": "vào cuối buổi tối",
    "this_morning": "sáng nay",
    "this_afternoon": "chiều nay",
    "this_evening": "tối nay",
    "tonight": "đêm nay",
    "sky_clearing": "Trời sẽ quang mây dần {time}",
    "sky_clouding": "Trời sẽ chuyển nhiều mây {time}",
    "on_full_day": "vào {day}",
    "rain_next_chance": "Có thể có {desc} {time}",
    "rain_next_likely": "Nhiều khả năng có {desc} {time}",
    "rain_next": "Sẽ có {desc} {time}",
    "on_two_days": "vào {first} và {second}",
    "from_day_to_day": "từ {first} đến {last}",
    "rain_run_heaviest": "{sentence}, mạnh nhất {day}",
    "tomorrow_and_day": "vào ngày mai và {second}",
    "from_tomorrow_to_day": "từ ngày mai đến {last}",
    "on_tomorrow": "ngày mai",
    "rain_run_with": "{sentence}, kèm {with} {day}",
    "rain_run_then": "{sentence}, rồi chuyển thành {with} {day}",
    "rain_run_heaviest_with": "{sentence}, mạnh nhất {day} kèm {with}",
    "gusts_to": "{time} có gió giật tới {speed}",
    "with_gusts": "{sentence}, kèm gió giật tới {speed}",
    "freeze_tonight": "{time} nhiệt độ sẽ xuống dưới mức đóng băng, thấp nhất {temp}",
    "freeze_light": "{time} nhiệt độ sẽ xuống dưới mức đóng băng",
    "feels_ahead_hot": "{time}, nhiệt độ cảm nhận sẽ lên tới {temp}",
    "feels_ahead_hot_humid": "{time}, độ ẩm cao sẽ khiến nhiệt độ cảm nhận lên tới {temp}",
    "feels_ahead_hot_sun": "{time}, nắng sẽ khiến nhiệt độ cảm nhận lên tới {temp}",
    "feels_ahead_cold": "{time}, nhiệt độ cảm nhận sẽ xuống tới {temp}",
    "feels_ahead_cold_wind": "{time}, gió sẽ khiến nhiệt độ cảm nhận xuống tới {temp}",
    "will_be_then": "Nhiệt độ cao nhất sẽ {comparison}",
    "high_up_to": "{time}, nhiệt độ sẽ lên tới {temp}",
    "high_only_up_to": "{time}, nhiệt độ chỉ lên tới {temp}",
    "highs_warmer": "Nhiệt độ sẽ tăng {day}",
    "highs_cooler": "Nhiệt độ sẽ giảm {day}",
    "highs_much_warmer": "Nhiệt độ sẽ tăng mạnh {day}",
    "highs_much_cooler": "Nhiệt độ sẽ giảm mạnh {day}",
    "highs_then_cooler": "{change}, rồi giảm trở lại {then}",
    "highs_then_warmer": "{change}, rồi tăng trở lại {then}",
}


CONDITIONS = {
    0: "Trời quang", 1: "Ít mây", 2: "Có mây", 3: "Âm u",
    45: "Sương mù", 48: "Sương mù đóng băng",
    51: "Mưa phùn nhẹ", 53: "Mưa phùn", 55: "Mưa phùn dày",
    56: "Mưa phùn đóng băng", 57: "Mưa phùn đóng băng",
    61: "Mưa nhỏ", 63: "Mưa", 65: "Mưa to",
    66: "Mưa đóng băng", 67: "Mưa đóng băng",
    71: "Tuyết rơi nhẹ", 73: "Tuyết rơi", 75: "Tuyết rơi dày", 77: "Hạt tuyết",
    80: "Mưa rào nhẹ", 81: "Mưa rào", 82: "Mưa rào to",
    85: "Mưa tuyết nhẹ", 86: "Mưa tuyết to",
    95: "Mưa dông", 96: "Mưa dông", 99: "Mưa dông",
    "mostly_cloudy": "Nhiều mây",
}


PRECIP = {
    51: "mưa phùn nhẹ", 53: "mưa phùn", 55: "mưa phùn dày",
    56: "mưa phùn đóng băng", 57: "mưa phùn đóng băng",
    61: "mưa nhỏ", 63: "mưa", 65: "mưa to",
    66: "mưa đóng băng", 67: "mưa đóng băng",
    71: "tuyết rơi nhẹ", 73: "tuyết rơi", 75: "tuyết rơi dày", 77: "hạt tuyết",
    80: "mưa rào nhẹ", 81: "mưa rào", 82: "mưa rào to",
    85: "mưa tuyết nhẹ", 86: "mưa tuyết to",
    95: "mưa dông", 96: "mưa dông", 99: "mưa dông",
}


LOCATIONS = {
    "locations": "Địa điểm",
    "add": "Thêm địa điểm",
    "clear": "Xóa địa điểm gần đây",
    "loading": "Đang tải {name}…",
    "failed": "Không thể tải thời tiết cho {name}. Vui lòng thử lại.",
    "save": "Đặt {name} làm mặc định",
    "saved": "Đã lưu {name} làm địa điểm mặc định cho mọi chế độ xem.",
    "save_failed": "Không thể lưu địa điểm mặc định. Vui lòng thử lại.",
    "place_failed": "Không thể tải {name}. Vui lòng thử lại.",
}


RADAR = {
    "loading": "đang tải…",
    "hint": "phím cách phát/dừng · cuộn/←→ từng khung · +/- thu phóng · kéo / wasd · 1 nhiệt độ · 2 gió · c chủ đề · v vệ tinh · q thoát",
    "theme": "chủ đề",
    "now": "hiện tại",
    "near": "cách {name} {dist} {unit} về phía {dir}",
    "compass": "B ĐB Đ ĐN N TN T TB",
    "forecast": "dự báo",
    "echo_pct": "{pct}% phản hồi",
    "cloud_pct": "{pct}% mây",
    "water": "nước",
    "radar_unavailable": "không có radar ({err})",
    "credit_model": "Mô hình lượng mưa: {source} (nơi này không có radar)",
    "no_frames": "không có khung hình radar",
}


MAPS = {
    "hint": "wasd · v chế độ · / tìm · ? trợ giúp",
    "hint_route": "r chỉ đường · n xóa",
    "credit_terrain": "Địa hình: {source}",
    "credit_lights": "Ánh đèn: {source}",
    "credit_clouds": "Mây: {source}",
    "credit_lake_depths": "Độ sâu hồ: {source}",
    "credit_directions": "Chỉ đường {source}",
    "unavailable": "không có địa hình ({err})",
    "streets_unavailable": "không có ô bản đồ đường phố ({err})",
    "offline": "không có ô bản đồ",
    "mode_terrain": "địa hình",
    "mode_street": "đường phố",
    "sun_over": "mặt trời trên {place}",
    "search_prompt": "tìm địa điểm",
    "search_dest_prompt": "tìm điểm đến",
    "search_origin_prompt": "tìm điểm đi",
    "search_hint": "↑↓ chọn · enter đi · esc đóng",
    "search_none": "không có kết quả",
    "search_error": "không tìm kiếm được",
    "dir_wait": "đang tìm đường…",
    "dir_none": "không có tuyến đường",
    "dir_unavailable": "không có chỉ đường",
    "profile_car": "ô tô",
    "profile_bike": "xe đạp",
    "profile_foot": "đi bộ",
    "dir_from": "từ",
    "dir_to": "đến",
    "dir_mode": "phương tiện",
    "steps_hint": "↑↓ bước · esc đóng",
    "help_zoom_pointer": "thu phóng tại con trỏ",
    "help_reset": "về điểm đầu",
    "help_view": "đường phố · địa hình",
    "help_labels": "nhãn và đường nét",
    "help_sky": "ánh sáng ban ngày · mây",
    "sky_daylight": "ánh sáng ban ngày",
    "sky_clouds": "mây",
    "help_spin": "xoay quả địa cầu",
    "help_directions": "chỉ đường",
    "help_origin": "đặt điểm đi",
    "help_profile": "phương tiện",
    "poi_airport": "sân bay",
    "poi_peak": "đỉnh núi",
    "poi_station": "nhà ga",
    "poi_hospital": "bệnh viện",
    "poi_civic": "công sở · trường học",
    "poi_lodging": "chỗ nghỉ",
    "poi_notable": "bảo tàng · thắng cảnh",
    "poi_worship": "nơi thờ tự",
    "poi_ferry": "bến phà · bến du thuyền",
    "poi_other": "địa điểm",
    "poi_capital": "thủ đô",
    "hov_motorway": "đường cao tốc",
    "hov_ramp": "đường nhánh",
    "hov_trunk": "quốc lộ",
    "hov_primary": "đường chính",
    "hov_secondary": "đường phụ",
    "hov_minor": "đường phố",
    "hov_service": "đường nội bộ",
    "hov_path": "lối mòn",
    "hov_rail": "đường sắt",
    "hov_transit": "tuyến giao thông công cộng",
    "hov_ferry": "phà",
    "hov_river": "sông",
    "hov_stream": "suối",
    "hov_runway": "đường băng",
    "hov_taxiway": "đường lăn",
    "hov_border": "biên giới",
    "hov_coast": "bờ biển",
    "hov_water": "mặt nước",
    "hov_park": "công viên",
    "hov_building": "tòa nhà",
    "hov_urban": "khu đô thị",
}


TIDES = {
    "space_to_now": "phím cách để về hiện tại",
    "waves": "Sóng",
    "swell": "Sóng lừng",
    "water": "Nước",
    "tide_model": "Mô hình thủy triều Open-Meteo",
    "model_point": "Mô hình triều",
    "station_id": "Trạm {id}",
    "loading": "Đang tải",
    "no_tides": "Không có dự báo thủy triều cho {name}.",
    "load_failed": "Không thể tải thủy triều cho {name}. Vui lòng thử lại.",
    "high": "Triều cao",
    "low": "Triều thấp",
    "no_data": "Không có dữ liệu thủy triều",
    "flood_stage": "mức báo động",
    "highest_on": "cao nhất {h} {date}",
    "predicted": "dự báo",
    "measured": "thực đo",
    "modeled": "mô hình",
    "makeup_headline": "Những gì chi phối thủy triều ở đây",
    "makeup_twice": "Mỗi ngày hai lần",
    "makeup_once": "Mỗi ngày một lần",
    "makeup_moon": "Mặt Trăng",
    "makeup_sun": "Mặt Trời",
    "makeup_distance": "Khoảng cách Mặt Trăng",
    # "Tilt" is standing north or south of the equator; độ nghiêng would be a tilted axis.
    "makeup_moon_tilt": "Mặt Trăng lệch bắc–nam",
    "makeup_sun_tilt": "Mặt Trời lệch bắc–nam",
    "makeup_key_size": "Mỗi độ cao bằng nửa mức chênh giữa triều thấp và triều cao do nguyên nhân đó.",
    "makeup_key_gain": "× so sánh độ cao đó với độ cao tương ứng trong một đại dương lý tưởng.",
    "makeup_key_sea": "Hình dạng và độ sâu của biển khiến độ cao đó ở đây lớn hơn hoặc nhỏ hơn.",
    "makeup_key_phases": "trăng non, trăng tròn",
    # g for gần.
    "makeup_mark_near": "g",
    "makeup_key_near": "Mặt Trăng gần nhất",
    "makeup_key_far": "xa nhất về phía bắc, nam",
    "makeup_key_equator": "ngay trên xích đạo",
}


SUNSHINE = {
    "today": "hôm nay",
    "in_day": "{n} ngày nữa",
    "in_days": "{n} ngày nữa",
    "day_ago": "{n} ngày trước",
    "days_ago": "{n} ngày trước",
    "sky_night": "đêm",
    "sky_astronomical": "chạng vạng thiên văn",
    "sky_nautical": "chạng vạng hàng hải",
    "sky_civil": "chạng vạng dân dụng",
    "sky_astronomical_dawn": "bình minh thiên văn",
    "sky_nautical_dawn": "bình minh hàng hải",
    "sky_civil_dawn": "bình minh dân dụng",
    "sky_astronomical_dusk": "hoàng hôn thiên văn",
    "sky_nautical_dusk": "hoàng hôn hàng hải",
    "sky_civil_dusk": "hoàng hôn dân dụng",
    "sky_day": "ban ngày",
    "midnight_sun": "mặt trời nửa đêm",
    "polar_night": "đêm vùng cực",
    "solar_noon": "chính ngọ",
    "sunrise": "mặt trời mọc",
    "sunset": "mặt trời lặn",
}


# T1 … T12, as Vietnamese charts letter their months.
CHART_MONTHS = ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10", "T11", "T12"]


HOURS = {"night": "đêm", "in_time": "còn {dur}", "koku": "1 koku", "fast": "nhịn chay",
         "midnight": "nửa đêm", "iftar": "iftar",
         "candles": "nến", "candle_lighting": "thắp nến"}


# The animals of the koku are the hours Vietnam names by the same
# branches: giờ Mão, giờ Thìn.
EDO_HOURS = {
    "ake_mutsu": "rạng đông sáu",
    "ake_mutsu_full": "rạng đông sáu, giờ Mão",
    "asa_itsutsu": "sáng năm",
    "asa_itsutsu_full": "sáng năm, giờ Thìn",
    "asa_yotsu": "sáng bốn",
    "asa_yotsu_full": "sáng bốn, giờ Tỵ",
    "hiru_kokonotsu": "trưa chín",
    "hiru_kokonotsu_full": "trưa chín, giờ Ngọ",
    "hiru_yatsu": "ngày tám",
    "hiru_yatsu_full": "ngày tám, giờ Mùi",
    "yuu_nanatsu": "chiều bảy",
    "yuu_nanatsu_full": "chiều bảy, giờ Thân",
    "kure_mutsu": "hoàng hôn sáu",
    "kure_mutsu_full": "hoàng hôn sáu, giờ Dậu",
    "yoru_itsutsu": "đêm năm",
    "yoru_itsutsu_full": "đêm năm, giờ Tuất",
    "yoru_yotsu": "đêm bốn",
    "yoru_yotsu_full": "đêm bốn, giờ Hợi",
    "yoru_kokonotsu": "nửa đêm chín",
    "yoru_kokonotsu_full": "nửa đêm chín, giờ Tý",
    "yoru_yatsu": "đêm tám",
    "yoru_yatsu_full": "đêm tám, giờ Sửu",
    "akatsuki_nanatsu": "tảng sáng bảy",
    "akatsuki_nanatsu_full": "tảng sáng bảy, giờ Dần",
}


MOON = {
    "illuminated": "độ sáng {pct}%",
    "age": "ngày {age} trên {total}",
    "lunar_age": "tuổi trăng {age} ngày",
    "up_now": "Đang trên bầu trời",
    "above_horizon": "{alt}° trên chân trời",
    "below_horizon": "Dưới chân trời",
    "moonrise": "Trăng mọc",
    "moonset": "Trăng lặn",
    "in_days": "còn {days} ngày",
    "begins_at_sunset": "bắt đầu lúc mặt trời lặn",
    "in_time": "còn {dur}",
    "year_day": "Ngày {n} trên {total}",
    "week_of_summer": "tuần {n} của mùa hè",
    "week_of_winter": "tuần {n} của mùa đông",
    "light_of_moon": "trăng tròn dần",
    "dark_of_moon": "trăng khuyết dần",
    "good_for": "Tốt cho {things}",
    "hold_off": "Hoãn {things}",
    "light_good": "gieo cây trồng trên mặt đất, ghép cành, trồng lại",
    "light_hold": "cây lấy củ",
    "dark_good": "cây lấy củ, tỉa cành, làm cỏ",
    "dark_hold": "gieo cây trồng trên mặt đất",
    "solunar_major": "Solunar chính",
    "solunar_minor": "phụ",
    "spring_equinox": "Xuân phân",
    "summer_solstice": "Hạ chí",
    "autumn_equinox": "Thu phân",
    "winter_solstice": "Đông chí",
    # The month and its waxing or waning night, the Moon "tròn dần" and
    # "khuyết dần" as in light_of_moon
    "thai_month": "tháng {month}",
    "thai_waxing": "{month} · ngày {day} trăng tròn dần",
    "thai_waning": "{month} · ngày {day} trăng khuyết dần",
    # The year by its earthly branch, as Vietnamese names its own years
    "animal_year": "Năm {animal}",
    "wan_phra": "Wan Phra",
    "wan_phra_today": "Hôm nay là Wan Phra",
    # As vi.wikipedia writes Islamic dates: 23 Ramadan 1447 AH
    "hijri_date": "{day} {month} {year} {era}",
    "hijri_era": "AH",
    "year_turn": "Nowruz {year}",
    "hebrew_date": "{day} {month} {year}",
    "rosh_chodesh": "Rosh Chodesh {month}",
}


MOON_CALENDARS = {
    "chinese": "Trung Hoa",
    "japanese": "Nhật Bản",
    "korean": "Hàn Quốc",
    "vietnamese": "Việt Nam",
    "thai": "Thái Lan",
    "hawaiian": "Hawaii",
    "samoan": "Samoa",
    "chamorro": "CHamoru",
    "refaluwasch": "Refaluwasch",
    "islamic": "Hồi giáo",
    "hebrew": "Do Thái",
    "icelandic": "Iceland",
    "almanac": "Old Farmer's Almanac",
    "none": "không có",
}


SOLAR_TERMS = {
    "spring_equinox": "Xuân phân",
    "clear_and_bright": "Thanh minh",
    "grain_rain": "Cốc vũ",
    "start_of_summer": "Lập hạ",
    "grain_buds": "Tiểu mãn",
    "grain_in_ear": "Mang chủng",
    "summer_solstice": "Hạ chí",
    "minor_heat": "Tiểu thử",
    "major_heat": "Đại thử",
    "start_of_autumn": "Lập thu",
    "end_of_heat": "Xử thử",
    "white_dew": "Bạch lộ",
    "autumn_equinox": "Thu phân",
    "cold_dew": "Hàn lộ",
    "frosts_descent": "Sương giáng",
    "start_of_winter": "Lập đông",
    "minor_snow": "Tiểu tuyết",
    "major_snow": "Đại tuyết",
    "winter_solstice": "Đông chí",
    "minor_cold": "Tiểu hàn",
    "major_cold": "Đại hàn",
    "start_of_spring": "Lập xuân",
    "rain_water": "Vũ thủy",
    "awakening_of_insects": "Kinh trập",
}


# A festival's name capitalises only the first syllable of the name
# itself (Tết Nguyên đán, Tết Trung thu, Thất tịch), as the government's
# rule writes them (Nghị định 30/2020: "tết Đoan ngọ, tết Trung thu")
# and VnExpress, Tuổi Trẻ and most vi.wikipedia titles print them; a
# proper name inside keeps its own (Vu Lan, Hùng Vương, tháng Giêng).  China's are Vietnam's names for the same days
# (vi.wikipedia); Japan's and Korea's stay under their own names, as
# vi.wikipedia titles them.
LUNAR_FESTIVALS = {
    "chinese_new_year": "Tết Nguyên đán",
    "lantern_festival": "Tết Nguyên tiêu",
    "dragon_boat": "Tết Đoan ngọ",
    "qixi": "Thất tịch",
    "mid_autumn": "Tết Trung thu",
    "double_ninth": "Tết Trùng cửu",
    "tsukimi": "Tsukimi",
    "jusanya": "Jūsan'ya",
    "seollal": "Seollal",
    "daeboreum": "Daeboreum",
    "dano": "Dano",
    "chuseok": "Chuseok",
    "tet": "Tết Nguyên đán",
    "tet_nguyen_tieu": "Rằm tháng Giêng",
    "hung_kings": "Giỗ Tổ Hùng Vương",
    "tet_doan_ngo": "Tết Đoan ngọ",
    "vu_lan": "Lễ Vu Lan",
    "tet_trung_thu": "Tết Trung thu",
    "kitchen_gods": "Ông Táo về trời",
}


# Visakha Bucha is Vesak, Lễ Phật đản; the rains retreat opens and
# closes as Vietnamese Buddhism names it, nhập hạ and mãn hạ (vi.wikipedia,
# An cư kiết hạ); the rest by their Thai names.
THAI_FESTIVALS = {
    "makha": "Makha Bucha",
    "visakha": "Lễ Phật đản",
    "asalha": "Asalha Bucha",
    "khao_phansa": "Nhập hạ",
    "ok_phansa": "Mãn hạ",
    "loy_krathong": "Loy Krathong",
    "songkran": "Songkran",
}


PACIFIC_COUNSEL = {
    "source": "Nguồn: {site}",
}


# The earthly branches, for animal_year: năm Ngọ
ZODIAC = {
    "rat": "Tý",
    "ox": "Sửu",
    "tiger": "Dần",
    "rabbit": "Mão",
    "dragon": "Thìn",
    "snake": "Tỵ",
    "horse": "Ngọ",
    "goat": "Mùi",
    "monkey": "Thân",
    "rooster": "Dậu",
    "dog": "Tuất",
    "pig": "Hợi",
}


# Vietnamese writes the months in the Latin transliteration English
# uses (vi.wikipedia, Lịch Hồi giáo).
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


# vi.wikipedia, Lịch Hồi giáo
HIJRI_OBSERVANCES = {
    "new_year": "Năm mới Hồi giáo",
    "ashura": "Ngày Ashura",
    "mawlid": "Mawlid",
    "ramadan": "Bắt đầu tháng Ramadan",
    "qadr": "Laylat al-Qadr",
    "eid_fitr": "Lễ Eid al-Fitr",
    "arafah": "Ngày Arafah",
    "eid_adha": "Lễ Eid al-Adha",
}


SOLAR_HIJRI_OBSERVANCES = {
    "nowruz": "Nowruz",
    "sizdah_bedar": "Sizdah Bedar",
    "tirgan": "Tirgan",
    "mehregan": "Mehregan",
    "yalda": "Đêm Yalda",
    "sadeh": "Sadeh",
    "chaharshanbe_suri": "Chaharshanbe Suri",
}


SKY = {
    "sun": "Mặt Trời", "moon": "Mặt Trăng",
    "mercury": "Sao Thủy", "venus": "Sao Kim", "mars": "Sao Hỏa",
    "jupiter": "Sao Mộc", "saturn": "Sao Thổ", "uranus": "Sao Thiên Vương",
    "neptune": "Sao Hải Vương",
    "facing": "nhìn về hướng {dir}",
    "field_of_view": "rộng {deg}°",
    "overhead": "trên đỉnh đầu",
    "planets_none": "không có hành tinh nào trên bầu trời",
    "star": "sao",
    # Cấp sao, the magnitude, by its unit as vi.wikipedia counts it ("6
    # cấp"); the full term overran the chip
    "magnitude": "cấp {mag}",
    "search_prompt": "tên hoặc mã danh mục",
    "search_none": "không có gì mang tên đó",
    "rises_at": "{name} mọc lúc {time} ở hướng {dir}",
    "never_rises": "{name} không bao giờ mọc ở đây",
    "search_jump": "enter lần nữa để đến thời điểm đó",
    "tradition": "truyền thống",
}


SKY_CULTURES = {
    "anutan": "Anuta",
    "belarusian": "Belarus",
    "blackfoot": "Blackfoot",
    "boorong": "Boorong",
    "bugis": "Bugis",
    "chinese": "Trung Hoa",
    "chinese-modern": "Trung Quốc hiện đại",
    "hawaiian": "Hawaii",
    "indian": "Vệ Đà Ấn Độ",
    "japanese": "Nhị thập bát tú Nhật Bản",
    "mandar": "Mandar",
    "maori": "Māori",
    "mongolian": "Mông Cổ",
    "norse": "Bắc Âu",
    "romanian": "Romania",
    "ruelle": "Ruelle",
    "sami": "Sami",
    "siberian": "Siberia",
    "tongan": "Tonga",
    "tukano": "Tukano",
    "snt": "Phương Tây (Sky & Telescope)",
    "rey": "Phương Tây (H.A.Rey)",
}


# Vietnamese writes the months in the Latin transliteration English uses.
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


# Pesach as vi.wikipedia names it, Lễ Vượt Qua; the rest by their
# Hebrew names, as Vietnamese writes them.
HEBREW_HOLIDAYS = {
    "rosh_hashanah": "Rosh Hashanah",
    "yom_kippur": "Yom Kippur",
    "sukkot": "Sukkot",
    "shemini_atzeret": "Shemini Atzeret",
    "simchat_torah": "Simchat Torah",
    "shemini_atzeret_simchat_torah": "Shemini Atzeret / Simchat Torah",
    "hanukkah": "Hanukkah",
    "tu_bishvat": "Tu BiShvat",
    "purim": "Purim",
    "pesach": "Lễ Vượt Qua",
    "shavuot": "Shavuot",
    "tisha_bav": "Tisha B'Av",
}


# The command line.  Lệnh for a command, tùy chọn for an option or a
# flag, mặc định for a default, cài đặt for a setting, tệp for a file;
# a live view is "chế độ xem tương tác".  The status lines read "Đã đặt
# … thành …".
CLI = {
    "or_two": "{first} hoặc {last}",
    "or_more": "{rest} hoặc {last}",

    "usage_description": ("linecast {version} — thời tiết, ánh nắng, mặt trăng, bầu trời, thủy "
                          "triều, radar và bản đồ cho terminal"),
    "section_commands": "lệnh",
    "section_settings": "cài đặt (chạy riêng để xem, thêm giá trị để đặt)",
    "section_housekeeping": "bảo trì",
    "usage_epilog": ("Trong một lần chạy, một tùy chọn có thể thay cho một cài đặt: --location "
                     "\"Huế\" hoặc 41.88,-87.63, --lang vi, --imperial, --24h. Chạy bất kỳ lệnh "
                     "nào với --help để xem các tùy chọn."),
    "moon_tonight": "{icon} {name}, sáng {percent}",
    "blurb_weather": "Thời tiết hiện tại, đường nhiệt độ trong ngày, dự báo và cảnh báo",
    "blurb_sunshine": "Đường đi của mặt trời trên bầu trời, từ bình minh đến hoàng hôn, hoặc cả năm",
    "blurb_moon": "Mặt Trăng đêm nay trông thế nào, giờ mọc và lặn, cùng lịch tháng",
    "blurb_sky": "Các vì sao, hành tinh và Dải Ngân Hà trên đầu bạn, như bạn sẽ thấy",
    "blurb_tides": "Biểu đồ thủy triều từ trạm gần nhất, hoặc mô hình toàn cầu nếu không có trạm",
    "blurb_radar": "Radar thời tiết trên bản đồ, một giờ qua và một giờ tới",
    "blurb_maps": "Bản đồ đường phố, địa hình đổ bóng và chỉ đường",
    "blurb_link": "Tạo weather, moon, … thành lệnh ngắn bên cạnh linecast",
    "blurb_doctor": "Tệp nằm ở đâu, terminal hỗ trợ gì, nhà cung cấp nào phản hồi",
    "blurb_completion": "Tập lệnh tự hoàn thành cho bash, zsh, fish hoặc nushell",
    "blurb_location": "Địa điểm cố định, thay cho nơi địa chỉ IP của bạn gợi ý",
    "blurb_units": "{choices}",
    "blurb_wind": "{choices}: đơn vị tốc độ gió, bất kể các đơn vị khác",
    "blurb_clock": "12 giờ hoặc 24 giờ",
    "blurb_week": "{choices}: ngày bắt đầu tuần trong chế độ xem tháng của moon",
    "blurb_dewpoint": "{choices}: đường điểm sương mờ phía sau đường nhiệt độ theo giờ",
    "blurb_dates": "{choices}, để viết ngày tháng (solar-hijri là mặc định trong tiếng Ba Tư)",
    "blurb_digits": ("latin (0-9) hoặc native, để viết số (native, ۰-۹, là mặc định trong tiếng "
                     "Ba Tư)"),
    "blurb_icons": "{choices}",
    "blurb_calendar": "{choices}: lịch truyền thống của chế độ xem mặt trăng",
    "blurb_culture": ("chinese, hawaiian, norse, maori, boorong và mười bảy lựa chọn khác, hoặc "
                      "none: sky vẽ chòm sao theo truyền thống nào"),
    "blurb_hours": ("halachic, halachic-mga, roman, japanese, islamic, swahili hoặc none: hệ giờ "
                    "mà sunshine dùng để đọc ngày"),

    "argparse_usage": "cách dùng: ",
    "argparse_options": "tùy chọn",
    "argparse_positionals": "đối số vị trí",
    "argparse_error": "{prog}: lỗi: {message}",

    "help_flag": "hiện trợ giúp này rồi thoát",
    "version_flag": "hiện số phiên bản của chương trình rồi thoát",
    "debug_flag": "hiện thông tin chẩn đoán trên stderr",

    "view_epilog": ("Trong chế độ xem tương tác, nhấn ? để xem các phím điều khiển; Esc đóng "
                    "trợ giúp."),
    "group_units_clock_language": "đơn vị, đồng hồ và ngôn ngữ",
    "group_units_language": "đơn vị và ngôn ngữ",
    "group_clock_language": "đồng hồ và ngôn ngữ",
    "group_language": "ngôn ngữ",
    "group_icons_colors": "biểu tượng và màu sắc",
    "group_output": "đầu ra",
    "group_other": "khác",

    "location_help": "địa điểm dạng 'lat,lng' hoặc tên địa danh",
    "celsius_help": "nhiệt độ theo độ C, bất kể các đơn vị khác",
    "fahrenheit_help": "nhiệt độ theo độ F, bất kể các đơn vị khác",
    "kn_knots": "kn (hải lý/giờ)",
    "wind_units_help": ("{choices}\nTốc độ gió theo đơn vị này, bất kể các đơn vị khác. Mặc định: "
                        "mph với hệ Anh; với hệ mét, m/s ở các ngôn ngữ mà dự báo dùng đơn vị "
                        "này, còn lại là km/h; 'linecast wind' lưu một lựa chọn"),
    "clock_24_help": "đồng hồ 24 giờ",
    "clock_12_help": "đồng hồ 12 giờ",
    "lang_help": ("{codes}; hoặc một biến thể khu vực: {variants}\nNgôn ngữ linecast dùng. Mặc "
                  "định: ngôn ngữ của terminal; 'linecast language' lưu một lựa chọn"),
    "icons_help": ("biểu tượng Nerd Font, emoji chuẩn hoặc Unicode thuần. Mặc định: những gì "
                   "terminal hiển thị được; 'linecast icons' lưu một lựa chọn"),
    "classic_colors_help": "bảng màu cố định, thay cho bảng màu khớp với màu của terminal",
    "print_help": "in một lần, thay cho chế độ xem tương tác",
    "width_help": ("chiều rộng hiển thị theo số ô hoặc phần trăm terminal, ví dụ 80 hoặc 50% "
                   "(kéo theo --print)"),
    "height_help": ("chiều cao hiển thị theo số ô hoặc phần trăm terminal, ví dụ 24 hoặc 50% "
                    "(kéo theo --print)"),
    "oneline_help": "một dòng duy nhất, cho thanh trạng thái hoặc dấu nhắc lệnh",
    "prose_help": "in bản dự báo dạng câu văn; đứng sau --oneline khi dùng cùng nhau",
    "json_help": "đầu ra JSON cho máy đọc (kéo theo --print)",
    "search_help": "tìm một địa điểm rồi thoát",

    "zoom_invalid": "cần số độ lớn hơn 0, nhận được {value}",
    "dimension_invalid": "cần số ô dương hoặc phần trăm (0 < % <= 100)",
    "wind_units_invalid": "cần {choices}, nhận được {value}",
    "flags_together": "không thể dùng {first} cùng với {second}",
    "size_flags_together": ("--width và --height định cỡ một chế độ xem; không thể dùng với "
                            "{flags}"),
    "view_flag_refused_today": ("{flag} không có đầu ra {mode} ({flag} là một chế độ xem; {mode} "
                                "mô tả hôm nay)"),
    "view_flag_refused_now": ("{flag} không có đầu ra {mode} ({flag} là một chế độ xem; {mode} mô "
                              "tả hiện tại)"),

    "weather_metric_help": "hệ mét: độ C, km/h (m/s ở các ngôn ngữ dùng đơn vị này), mm",
    "weather_imperial_help": "hệ Anh: độ F, mph, inch",
    "weather_temp_range_help": ("thang của biểu đồ nhiệt độ: một năm điển hình ở đây (climate), "
                                "riêng dự báo này (forecast), hoặc -40 đến 50°C (world). Mặc "
                                "định: auto, tức climate khi cửa sổ đủ cao"),
    "weather_no_shading_help": "không tô bóng ngày và đêm phía sau biểu đồ theo giờ",
    "weather_dewpoint_help": "đường điểm sương mờ phía sau đường nhiệt độ theo giờ",
    "weather_year_help": ("mở ở chế độ xem năm: nhiệt độ cao, thấp và lượng mưa so với mười năm "
                          "qua (v chuyển dự báo / tháng / năm)"),
    "weather_month_help": ("mở ở nhiệt độ theo giờ của tháng này (phím mũi tên duyệt các tháng; m "
                           "chuyển nhiệt độ / độ lệch)"),
    "weather_month_departure_help": ("mở ở độ lệch của tháng này so với trung bình theo giờ mười "
                                     "năm"),

    "tides_metric_help": "độ cao theo mét",
    "tides_imperial_help": "độ cao theo feet",
    "tides_location_help": ("tìm trạm gần 'lat,lng' hoặc một địa danh nhất, thay cho vị trí của "
                            "bạn"),
    "tides_station_help": "mã hoặc tên trạm (nhà cung cấp nào cũng được)",
    "tides_search_help": "tìm một trạm rồi thoát; không có từ khóa thì giống --nearby",
    "tides_nearby_help": "liệt kê các trạm thủy triều gần nhất rồi thoát",
    "tides_month_help": ("mở ở chế độ xem tháng: thủy triều mỗi ngày một hàng (v chuyển qua các "
                         "chế độ xem)"),
    "tides_year_help": ("mở ở chế độ xem năm: biên độ dự báo hằng ngày và các cực trị đo được, nếu "
                        "có; cần nguồn có dự báo quanh năm"),
    "tides_makeup_help": ("mở ở những gì chi phối thủy triều: các nguyên nhân qua tháng, năm và "
                          "chu kỳ dài của Mặt Trăng; cần nguồn có dự báo quanh năm"),

    "sunshine_no_text_help": "ẩn chữ phụ, chỉ giữ địa điểm và đồng hồ (t bật/tắt)",
    "sunshine_year_help": ("mở ở chế độ xem năm: mỗi ngày trong năm là một cột trời ngày và đêm "
                           "(v chuyển giữa các chế độ xem)"),
    "sunshine_dst_help": ("trong chế độ xem năm, hiện các lần đổi giờ thành bậc, mỗi ngày theo độ "
                          "lệch UTC của chính nó (mặc định: độ lệch hôm nay cho cả năm)"),
    "sunshine_hours_help": ("{choices}\nĐọc ngày theo hệ giờ của một truyền thống. Giờ cầu nguyện "
                            "theo một quy ước hoặc trường phái cụ thể, như islamic-mwl, được liệt "
                            "kê trong 'linecast hours --help'. Mặc định: hệ giờ riêng của ngôn "
                            "ngữ bạn, nếu có; 'linecast hours' lưu một lựa chọn"),

    "moon_no_text_help": "ẩn chữ của chế độ xem đĩa (t bật/tắt; lịch không đổi)",
    "moon_month_help": ("mở ở chế độ xem tháng: lịch các pha trăng trong tháng (v chuyển giữa các "
                        "chế độ xem)"),
    "moon_calendar_help": ("{choices}\nThêm một lịch truyền thống và các ngày lễ của nó, hoặc Old "
                           "Farmer's Almanac. Mặc định: lịch riêng của ngôn ngữ bạn, nếu có; "
                           "'linecast calendar' lưu một lựa chọn"),
    "moon_week_start_help": ("ngày bắt đầu tuần trong chế độ xem tháng. Mặc định: theo lịch của "
                             "quốc gia bạn; 'linecast week' lưu một lựa chọn"),

    "sky_facing_help": ("hướng nhìn: một hướng la bàn (N, NE, E, …) hoặc phương vị theo độ (mặc "
                        "định: Mặt Trăng nếu đang trên trời, nếu không thì một hành tinh sáng, "
                        "nếu không nữa thì hướng nam)"),
    "sky_at_help": ("mở tại một thiên thể theo tên hoặc mã danh mục (Vega, Jupiter, Orion, M31), "
                    "phóng to cho vừa khung"),
    "sky_fov_help": ("bao nhiêu độ bầu trời trên chiều ngang màn hình, 6 đến 236 (mặc định 110; "
                     "thu phóng trực tiếp bằng + và -)"),
    "sky_culture_help": ("{choices}\nVẽ chòm sao và tên sao của một truyền thống khác thay cho của "
                         "IAU; c chuyển qua từng truyền thống ngay khi xem. Mặc định: bầu trời "
                         "riêng của ngôn ngữ bạn, nếu có; 'linecast culture' lưu một lựa chọn"),

    "radar_metric_help": "hệ mét: độ C, km/h (m/s ở các ngôn ngữ dùng đơn vị này), kilômét",
    "radar_imperial_help": "hệ Anh: độ F, mph, dặm",
    "radar_zoom_help": "số độ vĩ hiển thị từ trên xuống dưới (mặc định 6)",
    "radar_theme_help": ("{choices}\nThang màu để vẽ mưa và tuyết; t chọn ngay khi xem. Mặc định: "
                         "terminal, thang màu tạo từ bảng màu của chính terminal bạn"),
    "radar_layer_help": ("{choices}\nNội dung bản đồ: mưa và tuyết từ radar, hoặc ảnh ghép mây vệ "
                         "tinh theo giờ; S chuyển qua lại ngay khi xem. Mặc định: radar"),
    "radar_layers_help": ("{choices}\nThêm lên trên: nhiệt độ dạng sắc màu và gió dạng mũi tên; 1 "
                          "và 2 bật/tắt ngay khi xem. Mặc định: không có"),
    "radar_source_help": ("librewxr, rainviewer hoặc iem (NEXRAD, chỉ ở Mỹ): một nguồn khung hình "
                          "duy nhất, thay cho nguồn được chọn cho nơi đó, để so sánh mỗi nguồn "
                          "hiển thị gì"),

    "maps_metric_help": "hệ mét: kilômét và mét",
    "maps_imperial_help": "hệ Anh: dặm và feet",
    "maps_no_text_help": "ẩn phần đầu và phần cuối (t bật/tắt; f điều khiển nhãn)",
    "maps_zoom_help": ("số độ vĩ hiển thị từ trên xuống dưới (mặc định 0.05 ở chế độ đường phố, 4 "
                       "ở địa hình)"),
    "maps_view_help": ("bản đồ đường phố (street), địa hình nổi (terrain), hoặc now: quả địa cầu "
                       "địa hình với ánh sáng ban ngày và mây, xoay chậm, ẩn chữ và nhãn (t, f, phím cách "
                       "bật/tắt). Mặc định: street"),
    "maps_to_help": "chỉ đường đến một địa điểm hoặc 'lat,lng' từ điểm đi",
    "maps_from_help": "chỉ đường từ một địa điểm hoặc 'lat,lng' (mặc định: vị trí của bạn)",
    "maps_profile_help": "{choices}: cách đi tuyến đường (mặc định car)",

    "completion_description": ("In tập lệnh tự hoàn thành cho shell, gồm mọi lệnh, tùy chọn và "
                               "các tên ngắn"),
    "completion_epilog": ("Bash và zsh: source <(linecast completion bash). Fish: linecast "
                          "completion fish | source. Nushell: lưu tập lệnh vào "
                          "~/.config/nushell/completions rồi `use` nó trong config.nu; tập lệnh "
                          "gồm các tên ngắn mà `linecast link` đã tạo đến lúc đó."),
    "completion_shell_help": "bash, zsh, fish hoặc nu (nushell)",
    "completion_unknown_shell": "linecast completion: shell '{shell}' không xác định",
    "completion_shells": "Cần một trong: {shells}",

    "link_description": "Tạo (hoặc xóa) các lệnh ngắn dưới dạng liên kết tới linecast",
    "link_dir_help": "nơi đặt các liên kết (mặc định: bên cạnh linecast)",
    "link_remove_help": "xóa các liên kết mà lệnh này đã tạo",
    "link_in": "trong {directory}:",
    "link_linked": "{name}: đã liên kết tới linecast",
    "link_copied": "{name}: đã tạo bản sao của linecast",
    "link_kept": "đã liên kết sẵn: {names}",
    "link_refused": ("{name}: đã có chương trình khác ở đây, giữ nguyên (hãy dùng alias "
                     "{name}='linecast {name}')"),
    "link_not_on_path": "{directory} không nằm trong PATH của bạn.",
    "link_removed": "đã xóa: {names}",
    "link_none_removed": "không có gì để xóa",
    "link_not_ours": "{name}: không phải liên kết tới linecast, giữ nguyên",
    "link_no_binary": ("linecast link cần tệp thực thi linecast đã cài; hãy chạy `linecast link`, "
                       "không qua python -m."),
    "link_not_a_directory": "{directory} không phải là thư mục.",
    "link_cannot_write": ("Không thể ghi vào {directory}: {reason}. --dir đặt các liên kết vào một "
                          "thư mục riêng của bạn có trong PATH, chẳng hạn ~/.local/bin."),

    "unknown_command": "linecast: lệnh không xác định '{command}'",
    "did_you_mean": "Có phải ý bạn là '{command}'?",
    "run_help": "Chạy 'linecast --help' để xem cách dùng.",
    "place_not_found": "Không có địa điểm nào khớp với \"{query}\".",
    "place_off_planet": ("\"{query}\" không nằm trên hành tinh này: vĩ độ từ -90 đến 90, kinh độ "
                         "từ -180 đến 180."),
    "search_failed": "Tìm kiếm thất bại: {error}",
    "location_unknown": "Không xác định được vị trí.",
    "weather_unavailable": "Không tải được dữ liệu thời tiết.",
    # "hoặc:" is padded to the width of "Cách dùng:"
    "search_usage_flag": "Cách dùng: {prog} --location LAT,LNG",
    "search_usage_or": "     hoặc: linecast location set LAT,LNG",
    "search_usage": "Cách dùng: linecast location set LAT,LNG",
    "maps_invalid_profile": "maps: phương tiện '{profile}' không hợp lệ — hãy chọn {choices}",
    "maps_geocoder_unreachable": "maps: không kết nối được dịch vụ tra cứu địa điểm cho {flag}",
    "radar_unknown_theme": "Chủ đề radar \"{theme}\" không xác định. Các chủ đề: {themes}.",
    "radar_unknown_layers": "Có lớp radar không xác định trong \"{layers}\". Các lớp: temp, wind.",
    "radar_unknown_layer": "Lớp radar không xác định. Các lớp: radar, satellite.",
    "radar_unknown_source": "Nguồn radar không xác định. Các nguồn: librewxr, rainviewer, iem.",
    "sky_not_a_direction": "không phải một hướng: {text}",
    "sky_not_found": "không có gì trên bầu trời tên là {name}",
    "sky_not_found_near": "không có gì trên bầu trời tên là {name}; có phải ý bạn là {near}?",
    "tides_no_station_matching": ("Không có trạm nào khớp với \"{query}\". Hãy thử `linecast tides "
                                  "--nearby` để liệt kê các trạm gần nhất."),
    "tides_location_unknown": "Không xác định được vị trí để tìm trạm thủy triều.",
    "tides_no_station": ("Không có trạm thủy triều nào trong vòng 100 hải lý, và mô hình thủy "
                         "triều toàn cầu không phủ tới nơi này (trong đất liền?)."),
    "tides_no_station_try": ("Hãy thử `linecast tides --nearby` để liệt kê các trạm gần nhất, hoặc "
                             "`linecast tides --station <mã hoặc tên>`."),
    "tides_tidecheck_hint": ("Để có thêm trạm, hãy đặt LINECAST_TIDECHECK_KEY (miễn phí tại "
                             "tidecheck.com)."),
    "tides_view_unavailable": ("{flag} không dùng được cho {station}: nguồn này không có dự báo "
                               "quanh năm; hãy thử --month"),
    "tides_nearest": "Các trạm thủy triều gần nhất:",
    "tides_more_stations": "... và {n} trạm nữa",
    "tides_station_hint": "Dùng `linecast tides --station <mã hoặc tên>` để xem một trạm.",
    "tidecheck_used": "TideCheck: đã dùng {used} trên {limit} yêu cầu miễn phí hôm nay (UTC)",
    "tidecheck_spent": ("TideCheck: đã dùng hết {limit} yêu cầu miễn phí hôm nay (UTC); chỉ có kết "
                        "quả đã lưu cho đến khi hạn mức được đặt lại"),
    "tidecheck_sent": "TideCheck: đã gửi {used} yêu cầu hôm nay (UTC)",

    "doctor_description": ("Hiện nơi linecast lưu tệp, những gì nó thấy về terminal, và nhà cung "
                           "cấp nào phản hồi"),
    "doctor_offline_help": "bỏ qua việc thăm dò các nhà cung cấp",
    "doctor_json_help": "cùng báo cáo đó dưới dạng một đối tượng JSON, để báo lỗi",

    "setting_fixed": "cố định",
    "setting_overridden": "Cài đặt đã lưu ({saved}) bị {source} ghi đè.",
    "setting_run_to_fix": "Chạy {commands} để cố định.",
    "setting_run_to_fix_one": "Chạy {commands} để cố định một lựa chọn.",
    "setting_run_auto_default": "Chạy '{command}' để trở về mặc định.",
    "setting_run_auto_again": "Chạy '{command}' để theo ngôn ngữ trở lại.",
    "setting_run_auto_instead": "Chạy '{command}' để chuyển sang theo ngôn ngữ.",
    "setting_help_show": "hiện cài đặt {name} hiện tại (mặc định)",
    "setting_help_auto_language": "xóa cài đặt đã lưu và theo ngôn ngữ",
    "config_unsaved": "Không thể lưu cài đặt vào {path}: {reason}",
    "config_unreadable": "không đọc được tệp ({error}); hãy sửa hoặc xóa nó rồi thử lại",
    "config_not_object": "tệp không chứa một đối tượng JSON; hãy sửa hoặc xóa nó rồi thử lại",

    "location_description": "Hiện hoặc đặt một địa điểm cố định thay cho định vị theo IP",
    "location_help_set": "lưu một địa điểm cố định",
    "location_help_place": "tên địa danh hoặc 'lat,lng'",
    "location_help_auto": "xóa địa điểm cố định và dùng định vị theo IP",
    "location_help_search": "liệt kê các địa điểm khớp với từ khóa",
    "location_help_query": "một phần tên địa danh",
    "location_auto_tag": "auto (định vị theo IP)",
    "location_run_auto": "Chạy 'linecast location auto' để trở về định vị theo IP.",
    "location_set": "Đã đặt địa điểm thành {label} ({latlng})",
    "location_auto": "Đã đặt địa điểm thành auto (định vị theo IP)",

    "language_description": "Hiện hoặc đặt ngôn ngữ linecast dùng",
    "language_help_action": ("hiện ngôn ngữ hiện tại (mặc định), lưu một mã ngôn ngữ, hoặc auto "
                             "để theo ngôn ngữ của terminal"),
    "language_epilog": ("Ngôn ngữ: {codes}; các biến thể khu vực: {variants}. Tên locale cũng dùng "
                        "được (zh-TW là zh-Hant, pt_BR là pt), và một mã hai chữ cái khác được giữ "
                        "lại cho các nhà cung cấp phát hành bằng ngôn ngữ đó (ví dụ cảnh báo của "
                        "Ấn Độ), còn lại vẫn bằng tiếng Anh."),
    "language_invalid": "'{value}' không phải là mã ngôn ngữ; hãy chọn trong {codes}",
    "language_unspoken": ("linecast không có ngôn ngữ này, nên dùng tiếng Anh, trừ chỗ nhà cung "
                          "cấp có ngôn ngữ đó"),
    "language_default": "mặc định",
    "language_pick": "Chạy 'linecast language <code>' để chọn một trong:",
    "language_variants": "hoặc một biến thể khu vực:",
    "language_run_auto": "Chạy 'linecast language auto' để theo ngôn ngữ của terminal.",
    "language_set": "Đã đặt ngôn ngữ thành {code} ({name})",
    "language_auto_locale": "Đã đặt ngôn ngữ thành auto ({code} {name}, từ {source})",
    "language_auto_english": "Đã đặt ngôn ngữ thành auto (tiếng Anh)",

    "units_description": "Hiện hoặc đặt hệ đơn vị đo ưa dùng",
    "units_help_metric": "độ C, km/h (m/s ở một số ngôn ngữ), mm và mét ở mọi nơi",
    "units_help_imperial": "độ F, mph, inch và feet ở mọi nơi",
    "units_help_auto": "xóa đơn vị đã lưu và dùng đơn vị của quốc gia bạn",
    "units_auto_unknown": "auto: không rõ quốc gia, nên dùng metric",
    "units_set_metric": "Đã đặt đơn vị thành metric (độ C, km/h hoặc m/s, mm, mét)",
    "units_set_imperial": "Đã đặt đơn vị thành imperial (độ F, mph, inch, feet)",
    "units_auto": "Đã đặt đơn vị thành auto (hệ mét; hệ Anh ở Mỹ)",

    "wind_description": "Hiện hoặc đặt đơn vị tốc độ gió trong weather và radar",
    "wind_help_kmh": "kilômét mỗi giờ, bất kể các đơn vị khác",
    "wind_help_ms": "mét mỗi giây, bất kể các đơn vị khác",
    "wind_help_mph": "dặm mỗi giờ, bất kể các đơn vị khác",
    "wind_help_kn": "hải lý mỗi giờ, bất kể các đơn vị khác",
    "wind_help_auto": "xóa đơn vị gió đã lưu và theo hệ đơn vị cùng ngôn ngữ",
    "wind_auto_tag": "auto: đơn vị {units}, {code}",
    "wind_set": "Đã đặt tốc độ gió thành {unit}",
    "wind_auto": "Đã đặt tốc độ gió thành auto (theo hệ đơn vị và ngôn ngữ)",

    "clock_description": "Hiện hoặc đặt kiểu đồng hồ ưa dùng (12 giờ hoặc 24 giờ)",
    "clock_help_12": "đồng hồ 12 giờ ở mọi nơi",
    "clock_help_24": "đồng hồ 24 giờ ở mọi nơi",
    "clock_help_auto": "xóa kiểu đồng hồ đã lưu và dùng kiểu của quốc gia bạn",
    "clock_value": "{n} giờ",
    "clock_auto_unknown": "auto: không rõ quốc gia, nên dùng 24 giờ",
    "clock_set": "Đã đặt đồng hồ thành {n} giờ",
    "clock_auto": "Đã đặt đồng hồ thành auto (theo quốc gia)",

    "week_description": "Hiện hoặc đặt ngày bắt đầu tuần trong chế độ xem tháng của moon",
    "week_help_monday": "tuần bắt đầu vào Thứ Hai ở mọi nơi",
    "week_help_sunday": "tuần bắt đầu vào Chủ Nhật ở mọi nơi",
    "week_help_saturday": "tuần bắt đầu vào Thứ Bảy ở mọi nơi",
    "week_help_auto": "xóa cài đặt tuần đã lưu và dùng cách của quốc gia bạn",
    "week_auto_unknown": "auto: không rõ quốc gia, nên dùng monday",
    "week_set": "Đã đặt tuần bắt đầu vào {week}",
    "week_auto": "Đã đặt tuần thành auto (theo quốc gia)",

    "dewpoint_description": "Hiện hoặc đặt đường điểm sương trên biểu đồ theo giờ",
    "dewpoint_help_off": "không có đường điểm sương trên biểu đồ theo giờ",
    "dewpoint_help_on": "đường điểm sương mờ phía sau đường nhiệt độ theo giờ",
    "dewpoint_help_auto": "xóa cài đặt đã lưu (mặc định là off)",
    "dewpoint_set": "Đã đặt đường điểm sương thành {value}",
    "dewpoint_auto": "Đã đặt đường điểm sương thành auto (mặc định là off)",

    "dates_description": "Hiện hoặc đặt loại lịch dùng để viết ngày tháng",
    "dates_help_gregorian": "ngày theo lịch Gregory ở mọi ngôn ngữ",
    "dates_help_solar_hijri": "ngày theo lịch Hijri mặt trời, lịch dân sự của Iran, ở mọi ngôn ngữ",
    "dates_auto_tag": "auto: solar-hijri với --lang fa, còn lại gregorian",
    "dates_set": "Đã đặt ngày tháng theo lịch {choice} ở mọi ngôn ngữ",
    "dates_auto": "Đã đặt ngày tháng thành auto (solar-hijri với --lang fa, còn lại gregorian)",

    "digits_description": "Hiện hoặc đặt bộ chữ số dùng để viết số",
    "digits_help_latin": "0-9 ở mọi ngôn ngữ",
    "digits_help_native": ("chữ số riêng của ngôn ngữ (۰-۹ trong tiếng Ba Tư); các ngôn ngữ không "
                           "có chữ số riêng không bị ảnh hưởng"),
    "digits_auto_tag": "auto: chữ số riêng của ngôn ngữ nếu có, còn lại 0-9",
    "digits_set_latin": "Đã đặt chữ số thành 0-9 ở mọi ngôn ngữ",
    "digits_set_native": "Đã đặt chữ số thành chữ số riêng của từng ngôn ngữ, nếu có",
    "digits_auto": "Đã đặt chữ số thành auto (chữ số riêng của ngôn ngữ nếu có, còn lại 0-9)",

    "icons_description": "Hiện hoặc đặt bộ biểu tượng ưa dùng",
    "icons_help_nerd": "biểu tượng Nerd Font ở mọi nơi (phông chữ của bạn phải là Nerd Font)",
    "icons_help_emoji": "emoji chuẩn ở mọi nơi",
    "icons_help_plain": "Unicode thuần ở mọi nơi",
    "icons_help_auto": "xóa biểu tượng đã lưu và tự nhận biết từ terminal",
    "icons_detected": "Nhận biết từ terminal; đầu ra qua pipe luôn là plain.",
    "icons_set_nerd": "Đã đặt biểu tượng thành nerd (biểu tượng Nerd Font)",
    "icons_set_emoji": "Đã đặt biểu tượng thành emoji (emoji chuẩn)",
    "icons_set_plain": "Đã đặt biểu tượng thành plain (Unicode thuần)",
    "icons_auto": "Đã đặt biểu tượng thành auto (nhận biết từ terminal)",

    "calendar_description": "Hiện hoặc đặt lịch truyền thống cho chế độ xem mặt trăng",
    "calendar_help_chinese": "农历 — tháng tính từ trăng non theo UTC+8",
    "calendar_help_japanese": "旧暦 — cùng quy tắc theo UTC+9",
    "calendar_help_korean": "음력 — cùng quy tắc theo UTC+9",
    "calendar_help_vietnamese": "âm lịch — cùng quy tắc theo UTC+7",
    "calendar_help_thai": "จันทรคติไทย — phép tính Suriyayart, với วันพระ và các ngày lễ",
    "calendar_help_hawaiian": ("Kaulana Mahina — các đêm tính từ trăng lưỡi liềm đầu tiên nhìn "
                               "thấy trên Hawaiʻi"),
    "calendar_help_samoan": ("Samoa thuộc Mỹ — các đêm tính từ trăng lưỡi liềm đầu tiên nhìn thấy "
                             "trên Pago Pago"),
    "calendar_help_chamorro": ("Guam — các đêm tính từ trăng lưỡi liềm đầu tiên nhìn thấy trên "
                               "Hagåtña"),
    "calendar_help_refaluwasch": "CNMI — cùng các đêm đó, tên CHamoru và Refaluwasch đi cùng nhau",
    "calendar_help_islamic": ("Umm al-Qura — ngày Hijri theo quy tắc dân sự của Ả Rập Xê Út, với "
                              "Ramadan, hai lễ Eid và các ngày lễ khác"),
    "calendar_help_hebrew": ("Do Thái — ngày theo lịch cố định, với Rosh Hashanah, Pesach và các "
                             "ngày lễ khác"),
    "calendar_help_icelandic": ("Misseristal — các tuần mùa hè và mùa đông của lịch Iceland cổ, "
                                "các tháng từ Harpa đến Einmánuður, cùng các ngày và các tuần "
                                "trăng có tên"),
    "calendar_help_almanac": "Old Farmer's Almanac — làm vườn theo mặt trăng và các khoảng solunar",
    "calendar_help_none": "không có dòng lịch, bất kể ngôn ngữ",
    "calendar_help_auto": "xóa lịch đã lưu và theo ngôn ngữ",
    "calendar_natural": ("chinese với --lang zh, japanese với ja, korean với ko, vietnamese với "
                         "vi, thai với th, islamic với fa, ar hoặc ur, hebrew với he, icelandic với "
                         "is; còn lại none"),
    "calendar_set_none": "Đã tắt lịch; bảng mặt trăng chỉ giữ các dòng về pha",
    "calendar_set_lunisolar": ("Đã đặt lịch thành {choice}: chế độ xem mặt trăng hiện ngày âm "
                               "lịch, tiết khí và ngày lễ sắp tới ở mọi ngôn ngữ"),
    "calendar_set_hawaiian": ("Đã đặt lịch thành {choice}: chế độ xem mặt trăng gọi tên từng đêm — "
                              "pō mahina, anahulu của đêm đó và lời khuyên — ở mọi ngôn ngữ"),
    "calendar_set_samoan": ("Đã đặt lịch thành {choice}: chế độ xem mặt trăng gọi tên từng đêm theo "
                            "lịch trăng của Samoa thuộc Mỹ — từ Masina Fou đến Masina Maunā — ở "
                            "mọi ngôn ngữ"),
    "calendar_set_chamorro": ("Đã đặt lịch thành {choice}: chế độ xem mặt trăng gọi tên từng đêm "
                              "theo lịch trăng của Guam — từ Sinahen Håcha đến Sinahi — ở mọi ngôn "
                              "ngữ"),
    "calendar_set_refaluwasch": ("Đã đặt lịch thành {choice}: chế độ xem mặt trăng gọi tên từng "
                                 "đêm theo lịch trăng của CNMI, tên CHamoru với tên Refaluwasch bên "
                                 "cạnh, ở mọi ngôn ngữ"),
    "calendar_set_islamic": ("Đã đặt lịch thành {choice}: chế độ xem mặt trăng hiện ngày Hijri theo "
                             "lịch Umm al-Qura, tháng sắp tới và ngày lễ sắp tới ở mọi ngôn ngữ"),
    "calendar_set_hebrew": ("Đã đặt lịch thành {choice}: chế độ xem mặt trăng hiện ngày theo lịch "
                            "Do Thái, tháng sắp tới và ngày lễ sắp tới ở mọi ngôn ngữ"),
    "calendar_set_icelandic": ("Đã đặt lịch thành {choice}: chế độ xem mặt trăng hiện tuần của mùa "
                               "hè hoặc mùa đông, tháng, cùng các ngày và tuần trăng có tên của "
                               "lịch Iceland cổ ở mọi ngôn ngữ"),
    "calendar_set_thai": ("Đã đặt lịch thành {choice}: chế độ xem mặt trăng hiện ngày âm lịch, "
                          "วันพระ sắp tới và ngày lễ sắp tới ở mọi ngôn ngữ"),
    "calendar_set_almanac": ("Đã đặt lịch thành {choice}: chế độ xem mặt trăng hiện quy tắc làm "
                             "vườn của Old Farmer's và các khoảng solunar trong ngày ở mọi ngôn "
                             "ngữ"),
    "calendar_auto": ("Đã đặt lịch thành auto (chinese với --lang zh, japanese với ja, korean với "
                      "ko, vietnamese với vi, thai với th, islamic với fa, ar hoặc ur, hebrew với he, "
                      "icelandic với is; còn lại none)"),

    "hours_description": "Hiện hoặc đặt hệ giờ mà sunshine dùng để đọc ngày",
    "hours_help_halachic": ("zmanim theo Gr\"a: từ lúc mặt trời mọc đến lúc lặn chia làm mười hai, "
                            "với các mốc trong ngày"),
    "hours_help_halachic_mga": ("zmanim theo Magen Avraham: từ alot đến tzeit, bảy mươi hai phút "
                                "mỗi bên"),
    "hours_help_roman": "mười hai horae ban ngày, bốn vigiliae ban đêm",
    "hours_help_japanese": "不定時法 — sáu koku ban ngày và sáu koku ban đêm, theo chuông thời Edo",
    "hours_help_islamic": ("giờ cầu nguyện, từ Fajr đến Isha, theo quy ước của quốc gia, và giờ "
                           "nhịn chay trong tháng Ramadan"),
    "hours_help_islamic_hanafi": "như trên, với giờ Asr theo trường phái Hanafi",
    "hours_help_islamic_shafii": "như trên, với giờ Asr theo trường phái Shafi'i",
    "hours_help_method": "quy ước của {name}",
    "hours_help_swahili": ("giờ Swahili: saa 1 asubuhi lúc bảy giờ sáng, saa 1 usiku lúc bảy giờ "
                           "tối"),
    "hours_help_none": "không dùng hệ giờ nào, bất kể ngôn ngữ",
    "hours_help_auto": "xóa hệ giờ đã lưu và theo ngôn ngữ",
    "hours_natural": "swahili với --lang sw, còn lại none",
    "hours_run_to_choose": "Chạy {commands} để đọc ngày theo một hệ giờ.",
    "hours_run_auto": "Chạy '{command}' để xóa cài đặt.",
    "hours_set_none": "Đã tắt hệ giờ; sunshine giữ đồng hồ dân dụng",
    "hours_set_halachic": ("Đã đặt hệ giờ thành {choice}: sunshine đọc ngày theo zmanim của Gr\"a: "
                           "mười hai giờ từ lúc mặt trời mọc đến lúc lặn, và các mốc trong ngày từ "
                           "alot đến tzeit"),
    "hours_set_halachic_mga": ("Đã đặt hệ giờ thành {choice}: sunshine đọc ngày theo zmanim của "
                               "Magen Avraham: mười hai giờ từ alot đến tzeit, bảy mươi hai phút "
                               "mỗi bên của Mặt Trời"),
    "hours_set_roman": ("Đã đặt hệ giờ thành {choice}: sunshine đọc ngày theo mười hai horae ban "
                        "ngày và bốn vigiliae ban đêm"),
    "hours_set_japanese": ("Đã đặt hệ giờ thành {choice}: sunshine đọc ngày theo sáu koku ban ngày "
                           "và sáu koku ban đêm, từ 明六つ đến 暮六つ, như chuông thời Edo điểm"),
    "hours_set_islamic": ("Đã đặt hệ giờ thành {choice}: sunshine đọc ngày theo giờ cầu nguyện, từ "
                          "Fajr đến Isha, theo quy ước của quốc gia, và giờ nhịn chay trong tháng "
                          "Ramadan"),
    "hours_set_swahili": ("Đã đặt hệ giờ thành {choice}: sunshine đọc ngày theo giờ Swahili: mười "
                          "hai giờ tính từ sáu giờ sáng và mười hai giờ tính từ sáu giờ tối, saa 1 "
                          "asubuhi lúc bảy giờ"),
    "hours_set_islamic_hanafi": ("Đã đặt hệ giờ thành {choice}: sunshine đọc ngày theo giờ cầu "
                                 "nguyện với giờ Asr muộn hơn của trường phái Hanafi"),
    "hours_set_islamic_shafii": ("Đã đặt hệ giờ thành {choice}: sunshine đọc ngày theo giờ cầu "
                                 "nguyện với giờ Asr của trường phái Shafi'i, bất kể quốc gia"),
    "hours_set_method": ("Đã đặt hệ giờ thành {choice}: sunshine đọc ngày theo giờ cầu nguyện theo "
                         "quy ước của {name}, bất kể quốc gia"),
    "hours_auto": "Đã đặt hệ giờ thành auto (swahili với --lang sw, còn lại none)",

    "culture_description": ("Hiện hoặc đặt truyền thống bầu trời mà lệnh sky vẽ: dùng chòm sao và "
                            "tên sao của truyền thống nào"),
    "culture_help_none": "bầu trời IAU, bất kể ngôn ngữ",
    "culture_help_auto": "xóa truyền thống đã lưu và theo ngôn ngữ",
    "culture_natural": "chinese với --lang zh; còn lại bầu trời IAU",
    "culture_run_to_fix": ("Chạy 'linecast culture NAME' để cố định một truyền thống; 'linecast "
                           "culture --help' liệt kê chúng."),
    "culture_set_none": "Đã tắt truyền thống bầu trời; sky giữ các chòm sao và tên của IAU",
    "culture_set": ("Đã đặt truyền thống bầu trời thành {choice}: sky vẽ chòm sao và tên sao theo "
                    "truyền thống {title} ở mọi ngôn ngữ"),
    "culture_auto": ("Đã đặt truyền thống bầu trời thành auto (chinese với --lang zh; còn lại bầu "
                     "trời IAU)"),
}


DOCTOR = {
    "paths": "đường dẫn",
    "terminal": "terminal",
    "preferences": "thiết lập",
    "environment": "môi trường",
    "providers": "nhà cung cấp",
    "version": "phiên bản",
    "platform": "nền tảng",
    "install": "bản cài",
    "settings": "tệp cài đặt",
    "cache": "bộ đệm",
    "map_tiles": "ô bản đồ",
    "color": "màu",
    "size": "kích thước",
    "icons": "biểu tượng",
    "glyph_check": "thử glyph",
    "glyph_width": "độ rộng glyph",
    "theme": "chủ đề",
    "right_to_left": "phải sang trái",
    "script_check": "thử chữ viết",
    "units": "đơn vị",
    "wind": "gió",
    "clock": "đồng hồ",
    "dewpoint": "điểm sương",
    "week": "tuần",
    "dates": "ngày tháng",
    "digits": "chữ số",
    "location": "địa điểm",
    "language": "ngôn ngữ",
    "calendar": "lịch",
    "culture": "truyền thống",
    "hours": "hệ giờ",
    "install_temporary": "tạm thời (get.sh); `pip install linecast` để giữ lại",
    "settings_exists": "có; {keys}",
    "settings_ignored": "{name} (bỏ qua)",
    "settings_no_keys": "không có khóa",
    "not_created": "chưa tạo",
    "cache_exists": "có; {count} tệp, {size}",
    "more_than": "hơn {count}",
    "cache_writable": "ghi được",
    "cache_not_writable": "KHÔNG ghi được ({reason})",
    "map_tiles_size": "{size} trong số đó (tối đa {cap}, dọn bớt khi maps khởi động)",
    "cache_legacy": "vị trí cũ; ~/Library/Caches/linecast sẽ thay thế khi thư mục này bị xóa",
    "size_unknown": "không rõ (không phải terminal)",
    "unset": "chưa đặt",
    "set": "đã đặt",
    "not_tty": "stdout không phải tty",
    "theme_classic": "bảng màu cố định (--classic-colors)",
    "theme_probed": "bảng màu của terminal (đã thăm dò)",
    "theme_not_tty": "bảng màu cố định (không thăm dò: stdout không phải tty)",
    "theme_no_answer": "bảng màu cố định (terminal không trả lời thăm dò)",
    "theme_tmux": "bên trong {name}; chuyển tiếp bảng màu terminal cần tmux 3.6 trở lên",
    "icons_nerd": "nerd font (terminal này có sẵn các glyph)",
    "icons_emoji": ("emoji (terminal tương tác; chạy 'linecast icons nerd' nếu phông chữ của bạn "
                    "là Nerd Font)"),
    "icons_plain_not_tty": "plain (stdout không phải tty)",
    "icons_plain_console": ("plain (không rõ console này có vẽ được emoji không; 'linecast icons' "
                            "chọn một bộ)"),
    "glyphs_measured": "câu trả lời của chính terminal này",
    "glyphs_assumed": "giả định; terminal không trả lời thăm dò",
    "bidi_off": "không sắp xếp (LINECAST_BIDI=off)",
    "bidi_terminal_set": ("terminal (LINECAST_BIDI=terminal) sắp xếp từng đoạn và nối các chữ, tại "
                          "chỗ linecast bố trí"),
    "bidi_terminal_known": "{terminal} sắp xếp từng đoạn và nối các chữ, tại chỗ linecast bố trí",
    "bidi_misplaces": ("{terminal} vẽ phần đứng sau chữ viết từ phải sang trái lệch quá xa về bên "
                       "phải, điều linecast không sửa được: với tiếng Ba Tư, tiếng Ả Rập hoặc "
                       "tiếng Hebrew, hãy dùng terminal khác"),
    "bidi_reads_backwards": ("nếu tiếng Ba Tư, tiếng Ả Rập hoặc tiếng Hebrew hiện ngược, tính năng "
                             "bidi của terminal đang tắt: hãy đặt LINECAST_BIDI=linecast"),
    "bidi_linecast": "linecast sắp xếp và nối các chữ, rồi yêu cầu terminal vẽ đúng như đã gửi",
    "bidi_tmux": ("trong tmux, yêu cầu này chỉ đến được terminal bên ngoài khi có 'set -g "
                  "allow-passthrough on'"),
    "tides_units": "thủy triều {units} ({source})",
    "location_auto": "auto (định vị theo IP)",
    "nothing_set": "chưa đặt gì",
    "providers_skipped": "bỏ qua (--offline)",
}
