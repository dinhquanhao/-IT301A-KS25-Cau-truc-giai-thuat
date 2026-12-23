"""Lịch giao đơn thuốc trong ngày của Long Châu: hai kho đã xếp theo giờ, trộn thành một lịch giao chung."""


def make_sources():
    """Có sẵn. Dữ liệu mẫu: hai kho, mỗi kho là list các cặp (giờ giao, mã đơn) đã xếp theo giờ."""
    store_a = [("08:00", "LC1001"), ("09:30", "LC1003"), ("11:15", "LC1006")]
    store_b = [("07:45", "LC1002"), ("09:30", "LC1004"), ("10:00", "LC1005"), ("13:20", "LC1007")]
    return store_a, store_b


def check_time(text):
    """Có sẵn. Giờ giao dạng HH:MM từ 06:00 đến 22:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "22:00":
        raise ValueError("Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00")
    return t


def check_code(code):
    """Mã đơn dạng LC và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    code = code.strip().upper()
    if len(code) != 6 or not code.startswith("LC") or not code[2:].isascii() or not code[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng LC và 4 chữ số")
    return code


def add_order(store, other, code, time_text):
    """Thêm đơn vào cuối kho store (other là kho còn lại, để kiểm tra trùng mã); trả mã đã chuẩn hóa.

    Kho phải luôn đã xếp theo giờ: giờ mới không được sớm hơn đơn cuối của kho.
    """
    normalized = check_code(code)

    # Mã đơn phải duy nhất trong cả hai kho.
    for source in (store, other):
        for _, existing_code in source:
            if existing_code.strip().upper() == normalized:
                raise ValueError(f"Mã đơn đã có: {normalized}")

    # Kiểm tra chữ số ASCII trước khi gọi hàm kiểm tra giờ có sẵn.
    if not time_text.strip().isascii():
        raise ValueError("Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00")
    delivery_time = check_time(time_text)

    # Giữ kho đã xếp và chỉ ghi dữ liệu sau khi mọi kiểm tra đạt.
    if store and delivery_time < store[-1][0]:
        raise ValueError(f"Giờ giao không được sớm hơn đơn cuối của kho ({store[-1][0]})")

    store.append((delivery_time, normalized))
    return normalized


def merge_orders(store_a, store_b):
    """Trộn hai kho thành list MỚI theo giờ; cùng giờ thì đơn của kho A trước; trả (list, số phép so sánh).

    Tự viết phép trộn bằng hai chỉ số, không dùng hàm sắp xếp có sẵn; không sửa hai kho.
    Mỗi lần so giờ của hai đơn tính 1 phép so sánh; phần nối đuôi không tính.
    """
    rows = []
    i = j = count = 0

    # Hai chỉ số trỏ tới đơn đầu tiên chưa lấy của mỗi kho.
    while i < len(store_a) and j < len(store_b):
        count += 1
        if store_a[i][0] <= store_b[j][0]:
            rows.append(store_a[i])
            i += 1
        else:
            rows.append(store_b[j])
            j += 1

    # Một kho đã hết. Nối phần đuôi mà không cần so giờ nữa.
    rows.extend(store_a[i:])
    rows.extend(store_b[j:])
    return rows, count


def earliest(store_a, store_b, k_text):
    """k đơn giao sớm nhất của lịch chung (k từ 1 đến tổng số đơn)."""
    total = len(store_a) + len(store_b)
    message = f"Số đơn phải từ 1 đến {total}"
    digits = k_text.strip()
    if not digits.isascii() or not digits.isdigit():
        raise ValueError(message)
    try:
        k = int(digits)
    except ValueError:
        raise ValueError(message) from None
    if not 1 <= k <= total:
        raise ValueError(message)

    rows, _ = merge_orders(store_a, store_b)
    return rows[:k]
