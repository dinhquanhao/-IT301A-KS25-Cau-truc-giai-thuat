"""Bán hàng và thống kê món trong ca của quầy Phúc Long."""


def make_menu():
    """Có sẵn. Mã món -> (tên món, giá đồng)."""
    return {"TS01": ("Trà sữa Phúc Long", 55000), "TD02": ("Trà đào", 50000),
            "CF03": ("Cà phê sữa", 45000), "TV04": ("Trà vải", 50000), "MT05": ("Matcha đá xay", 65000)}


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def sell(menu, sales, code_text, qty_text):
    """Ghi một lần bán; trả (tên món, tổng số ly của món trong ca)."""
    code = code_text.strip().upper()
    if code not in menu:
        raise ValueError(f"Không có món {code}")

    try:
        qty_string = str(qty_text).strip()
        if not qty_string.isascii() or not qty_string.isdecimal():
            raise ValueError
        qty = int(qty_string)
    except (ValueError, TypeError):
        raise ValueError("Số ly phải từ 1 đến 20") from None
    if not 1 <= qty <= 20:
        raise ValueError("Số ly phải từ 1 đến 20")

    # Chỉ cập nhật sau khi dữ liệu hợp lệ; không duyệt danh sách.
    sales[code] = sales.get(code, 0) + qty
    return menu[code][0], sales[code]


def shift_report(menu, sales):
    """Các dòng thống kê: mỗi món đã bán (theo thứ tự thực đơn) và dòng tổng doanh thu."""
    lines = []
    total = 0
    for code, (name, price) in menu.items():
        qty = sales.get(code, 0)
        if qty > 0:
            revenue = qty * price
            total += revenue
            lines.append(f"{name}: {qty} ly, {money(revenue)}đ")
    lines.append(f"Tổng doanh thu: {money(total)}đ")
    return lines


def best_sellers(menu, sales):
    """Tên các món bán nhiều ly nhất (bằng nhau thì liệt kê hết, theo thứ tự thực đơn) và số ly."""
    if not sales:
        raise ValueError("Ca này chưa bán món nào")
    max_qty = max(sales.values())
    names = [name for code, (name, _) in menu.items()
             if sales.get(code, 0) == max_qty]
    return names, max_qty
