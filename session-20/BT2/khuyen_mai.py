"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def _read_number(text, minimum, maximum, message):
    """Đọc số nguyên dương và thống nhất thông báo khi nhập sai."""
    digits = text.strip()
    if not digits.isdecimal():
        raise ValueError(message)
    try:
        number = int(digits)
    except ValueError:
        # Python có thể giới hạn độ dài chuỗi số.
        raise ValueError(message) from None
    if not minimum <= number <= maximum:
        raise ValueError(message)
    return number


def check_price(text):
    """Kiểm tra giá và trả về số đồng."""
    message = "Giá phải là số nguyên từ 1000 đến 5000000"
    return _read_number(text, 1000, 5000000, message)


def find_index(items, name):
    """Tìm tên không phân biệt hoa thường, trả -1 nếu không có."""
    target = name.strip().casefold()
    for index, (item_name, _) in enumerate(items):
        if item_name.strip().casefold() == target:
            return index
    return -1


def add_item(items, name, price_text):
    """Chỉ thêm vào cuối sau khi đã kiểm tra đủ tên và giá."""
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, name) != -1:
        raise ValueError(f"Sản phẩm đã có: {name}")
    price = check_price(price_text)
    items.append((name, price))
    return name


def update_price(items, name, price_text):
    """Thay đúng một cặp, giữ vị trí và cách viết tên ban đầu."""
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    index = find_index(items, name)
    if index == -1:
        raise ValueError(f"Không có sản phẩm {name}")
    old_name, old_price = items[index]
    new_price = check_price(price_text)
    items[index] = (old_name, new_price)
    return old_name, old_price, new_price


def comes_first(x, y):
    """Ưu tiên giá thấp, chỉ so tên khi giá bằng nhau."""
    if x[1] != y[1]:
        return x[1] < y[1]
    return x[0].strip().casefold() <= y[0].strip().casefold()


def merge_sort_items(items):
    """Trả bảng giá mới, giữ nguyên thứ tự gửi trong items."""
    # B1. Sao chép cả khi danh sách rỗng hoặc chỉ có một phần tử.
    if len(items) <= 1:
        return items.copy()

    # B2–B4. Chia đôi rồi xếp từng nửa bằng đệ quy.
    mid = len(items) // 2
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])

    # B5. Mỗi lượt lấy phần tử nhỏ hơn ở đầu hai phần chưa trộn.
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Chỉ một trong hai nửa còn có thể chứa sản phẩm.
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def cheapest(items, k_text):
    """Lấy k dòng đầu của bảng đã xếp."""
    n = len(items)
    k = _read_number(k_text, 1, n, f"Số sản phẩm phải từ 1 đến {n}")
    return merge_sort_items(items)[:k]
