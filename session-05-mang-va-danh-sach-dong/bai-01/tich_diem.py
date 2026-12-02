"""Các hàm nghiệp vụ tích điểm Highlands Coffee."""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def money(amount):
    """Định dạng tiền Việt Nam."""
    return f"{amount:,}".replace(",", ".") + "đ"


def tier(points):
    """Xác định hạng thẻ theo tổng điểm."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"


def total_points(bills):
    """Tính tổng điểm bằng đệ quy."""
    if not bills:
        return 0
    return bills[0] // 10000 + total_points(bills[1:])


def count_big(bills, threshold):
    """Đếm hóa đơn có số tiền lớn hơn hoặc bằng ngưỡng."""
    if not bills:
        return 0
    count = 1 if bills[0] >= threshold else 0
    return count + count_big(bills[1:], threshold)


def largest(bills):
    """Tìm hóa đơn lớn nhất bằng đệ quy, không dùng max()."""
    if not bills:
        return None
    if len(bills) == 1:
        return bills[0]
    largest_rest = largest(bills[1:])
    if bills[0] >= largest_rest:
        return bills[0]
    return largest_rest


def add_bill(bills, amount):
    """Kiểm tra tiền và thêm hóa đơn vào cuối lịch sử."""
    if type(amount) is not int or not 1000 <= amount <= 5000000:
        raise ValueError("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
    bills.append(amount)
