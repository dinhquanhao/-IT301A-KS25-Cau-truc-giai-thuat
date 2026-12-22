def make_items():
    return [['Cà chua', 25000], ['Khoai tây', 32000], ['Hành lá', 8000], ['Cà rốt', 22000], ['Cải ngọt', 18000]]


def find_item(items, name):
    for i, item in enumerate(items):
        if item[0].strip().casefold() == name.strip().casefold():
            return i
    return -1


def validate_price(price):
    if isinstance(price, bool) or not isinstance(price, (int, str)):
        raise ValueError('Giá phải là số nguyên từ 1000 đến 500000')
    try:
        value = int(price)
        if 1000 <= value <= 500000:
            return value
    except ValueError:
        pass
    raise ValueError('Giá phải là số nguyên từ 1000 đến 500000')


def selection_sort(items):
    # Chép từng cặp và tính khóa một lần để giảm chi phí so sánh.
    result = [item[:] for item in items]
    keys = [(item[1], item[0].casefold()) for item in result]
    for i in range(len(result) - 1):
        minimum = i
        for j in range(i + 1, len(result)):
            if keys[j] < keys[minimum]:
                minimum = j
        if minimum != i:
            result[i], result[minimum] = result[minimum], result[i]
            keys[i], keys[minimum] = keys[minimum], keys[i]
    return result


def add_item(items, name, price):
    name = name.strip()
    if not name:
        raise ValueError('Tên mặt hàng không được để trống')
    if find_item(items, name) != -1:
        raise ValueError(f'Mặt hàng đã có: {name}')
    items.append([name, validate_price(price)])


def update_price(items, name, price):
    name = name.strip()
    if not name:
        raise ValueError('Tên mặt hàng không được để trống')
    index = find_item(items, name)
    if index == -1:
        raise ValueError(f'Không có mặt hàng {name}')
    items[index][1] = validate_price(price)


def cheapest_items(items, k):
    if type(k) is not int or not 1 <= k <= len(items):
        raise ValueError(f'Số mặt hàng phải từ 1 đến {len(items)}')
    return selection_sort(items)[:k]
