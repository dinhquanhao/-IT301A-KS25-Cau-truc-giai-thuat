from bisect import bisect_left
import re


def make_catalog():
    return [(2490000,'NK1007','Nồi chiên không dầu'), (3990000,'NK1002','Máy lọc không khí'), (3990000,'NK1005','Lò vi sóng'), (6490000,'NK1001','Máy giặt 8kg'), (8990000,'NK1004','Tủ lạnh 300L'), (8990000,'NK1008','Điều hòa 1HP'), (12990000,'NK1003','Tivi 55 inch'), (24990000,'NK1006','Laptop văn phòng')]


def format_price(price):
    return f'{price:,}'.replace(',', '.') + 'đ'


def check_price(value):
    raw = str(value).strip()
    if not re.fullmatch(r'(?:[0-9]+|[0-9]{1,3}(?:\.[0-9]{3})+)', raw):
        raise ValueError('Giá phải là số nguyên từ 0 đến 200000000')
    try:
        price = int(raw.replace('.', ''))
    except ValueError:
        raise ValueError('Giá phải là số nguyên từ 0 đến 200000000') from None
    if not 0 <= price <= 200000000:
        raise ValueError('Giá phải là số nguyên từ 0 đến 200000000')
    return price


def filter_range(catalog, low, high):
    low, high = check_price(low), check_price(high)
    if low > high:
        raise ValueError(f'Khoảng giá không hợp lệ: {format_price(low)} - {format_price(high)}')
    # Tuple một phần tử đứng trước mọi tuple sản phẩm cùng giá.
    return catalog[bisect_left(catalog, (low,)):bisect_left(catalog, (high + 1,))]


def filter_below(catalog, price):
    return catalog[:bisect_left(catalog, (check_price(price),))]


def filter_from(catalog, price):
    return catalog[bisect_left(catalog, (check_price(price),)):]


def suggest_budget(catalog, budget):
    index = bisect_left(catalog, (check_price(budget) + 1,))
    return (catalog[index-1] if index else None, catalog[index] if index < len(catalog) else None)


def add_product(catalog, price, code, name):
    price = check_price(price)
    code, name = code.strip().upper(), name.strip()
    if not re.fullmatch(r'NK[0-9]{4}', code):
        raise ValueError('Mã sản phẩm phải có dạng NK và 4 chữ số')
    if any(item[1] == code for item in catalog):
        raise ValueError(f'Mã sản phẩm đã có: {code}')
    if not 1 <= len(name) <= 40:
        raise ValueError('Tên sản phẩm phải có từ 1 đến 40 ký tự')
    index = bisect_left(catalog, (price, code))
    catalog.insert(index, (price, code, name))
    return index + 1
