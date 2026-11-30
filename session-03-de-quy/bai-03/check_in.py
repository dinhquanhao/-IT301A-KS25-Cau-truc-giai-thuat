"""check_in.py - Nghiệp vụ quầy check-in Vietjet VJ123.

Danh sách hành khách luôn xếp TĂNG DẦN theo mã đặt chỗ; mỗi hành khách là list:
[mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Các hàm ở đây KHÔNG gọi input() / print().
"""

import re

# ----- Dữ liệu mẫu (có sẵn - giữ nguyên theo tệp gốc của đề) -----
SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Vũ Thanh Hà", 30],
    ["QT609", "Đặng Quốc Tuấn", 18],
]

IDX_CODE, IDX_NAME, IDX_BAGGAGE = 0, 1, 2
MAX_BAGGAGE = 40       # hành lý tối đa hợp lệ (kg)
OVERWEIGHT_LIMIT = 20  # vượt mức này (kg) thì tính là quá cân

# ----- Thông báo lỗi dùng chung -----
MSG_BAD_CODE = "Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số."
MSG_BAD_K = "Lỗi: Số hành khách phải là số nguyên dương."
MSG_BAD_CHOICE = "Lựa chọn không hợp lệ."
MSG_EMPTY_NAME = "Lỗi: Họ tên không được để trống."
MSG_BAD_BAGGAGE = "Lỗi: Hành lý phải là số nguyên từ 0 đến 40."


def make_passengers():
    """Có sẵn: trả về bản sao dữ liệu mẫu (sửa bản sao không ảnh hưởng dữ liệu gốc)."""
    return [list(p) for p in SAMPLE_PASSENGERS]


def normalize_code(code):
    """Bỏ khoảng trắng hai đầu và viết hoa mã (ab123 -> AB123)."""
    return str(code).strip().upper()


def is_valid_code(code):
    """Mã hợp lệ: đúng 2 chữ cái rồi 3 chữ số (gõ thường vẫn được)."""
    return re.fullmatch(r"[A-Za-z]{2}[0-9]{3}", str(code).strip()) is not None


def parse_positive_int(text):
    """Chuỗi -> số nguyên dương; sai (0, -1, 2.5, abc, rỗng) trả về None."""
    text = str(text).strip()
    if not (text.isascii() and text.isdigit()):
        return None
    value = int(text)
    return value if value > 0 else None


def parse_baggage(text):
    """Chuỗi -> số nguyên từ 0 đến 40; sai trả về None."""
    text = str(text).strip()
    if not (text.isascii() and text.isdigit()):
        return None
    value = int(text)
    return value if 0 <= value <= MAX_BAGGAGE else None


def format_passenger(passenger):
    """'DN452 | Phạm Ngọc Dung | 20 kg'."""
    return f"{passenger[IDX_CODE]} | {passenger[IDX_NAME]} | {passenger[IDX_BAGGAGE]} kg"


def first_k(passengers, k):
    """k hành khách đầu (k lớn hơn số người thì trả về tất cả). Trả về (vị_trí_bắt_đầu, list)."""
    return 1, passengers[:k]


def last_k(passengers, k):
    """k hành khách cuối (k lớn hơn số người thì trả về tất cả). Trả về (vị_trí_bắt_đầu, list)."""
    start = max(len(passengers) - k, 0)
    return start + 1, passengers[start:]


def check_in(passengers, code, name, baggage):
    """Check-in hành khách, chèn đúng vị trí để danh sách vẫn tăng dần theo mã.

    Trả về (ok, thông_báo). Thông báo (danh sách giữ nguyên nếu có lỗi):
      - Mã sai định dạng: "Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số."
      - Mã đã check-in:   "Lỗi: Mã đặt chỗ <MÃ> đã check-in."
      - Họ tên trống:     "Lỗi: Họ tên không được để trống."
      - Hành lý sai:      "Lỗi: Hành lý phải là số nguyên từ 0 đến 40."
      - Thành công:       "Đã check-in <MÃ> ở vị trí <i>/<n>."
    """
    if not is_valid_code(code):
        return False, MSG_BAD_CODE
    code = normalize_code(code)
    name = str(name).strip()

    # Một lượt duyệt: vừa phát hiện trùng mã, vừa tìm vị trí chèn (mã đầu tiên lớn hơn mã mới)
    position = len(passengers)
    for index, passenger in enumerate(passengers):
        if passenger[IDX_CODE] == code:
            return False, f"Lỗi: Mã đặt chỗ {code} đã check-in."
        if passenger[IDX_CODE] > code:
            position = index
            break

    if name == "":
        return False, MSG_EMPTY_NAME
    if (not isinstance(baggage, int) or isinstance(baggage, bool)
            or baggage < 0 or baggage > MAX_BAGGAGE):
        return False, MSG_BAD_BAGGAGE

    passengers.insert(position, [code, name, baggage])  # dồn các phần tử phía sau: O(n)
    return True, f"Đã check-in {code} ở vị trí {position + 1}/{len(passengers)}."


def sequential_search(passengers, code):
    """Tìm tuần tự. Trả về (chỉ_số hoặc -1, số_lần_so_sánh_mã)."""
    code = normalize_code(code)
    comparisons = 0
    for index, passenger in enumerate(passengers):
        comparisons += 1
        if passenger[IDX_CODE] == code:
            return index, comparisons
    return -1, comparisons


def early_stop_search(passengers, code):
    """Tìm có dừng sớm (danh sách đã tăng dần): gặp mã lớn hơn mã cần tìm thì dừng.

    Mỗi phần tử được so sánh mã đúng 1 lần. Trả về (chỉ_số hoặc -1, số_lần_so_sánh_mã).
    """
    code = normalize_code(code)
    comparisons = 0
    for index, passenger in enumerate(passengers):
        comparisons += 1
        if passenger[IDX_CODE] == code:
            return index, comparisons
        if passenger[IDX_CODE] > code:  # phía sau chỉ có mã lớn hơn nữa
            break
    return -1, comparisons


def search_message(passengers, code, early_stop):
    """Câu kết quả tra cứu, ví dụ: 'Tìm tuần tự: DN452 | ... | 20 kg (so sánh 4 mã).'"""
    if not is_valid_code(code):
        return MSG_BAD_CODE
    label = "Tìm có dừng sớm" if early_stop else "Tìm tuần tự"
    finder = early_stop_search if early_stop else sequential_search
    index, comparisons = finder(passengers, code)
    if index == -1:
        return f"{label}: không có {normalize_code(code)} (so sánh {comparisons} mã)."
    return f"{label}: {format_passenger(passengers[index])} (so sánh {comparisons} mã)."


def baggage_stats(passengers):
    """Trả về (tổng kg, số hành khách vượt 20 kg) bằng các biến đếm - bộ nhớ phụ O(1)."""
    total_kg = 0
    overweight_count = 0
    for passenger in passengers:
        total_kg += passenger[IDX_BAGGAGE]
        if passenger[IDX_BAGGAGE] > OVERWEIGHT_LIMIT:
            overweight_count += 1
    return total_kg, overweight_count
