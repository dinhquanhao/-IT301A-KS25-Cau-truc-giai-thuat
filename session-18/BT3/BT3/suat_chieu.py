import re


def make_shows():
    return [['S1','Mắt Biếc 2','19:30',42], ['S2','Lật Mặt 8','09:15',120], ['S3','Mắt Biếc 2','14:00',5], ['S4','Hoạt hình Tí Hon','10:45',0], ['S5','Lật Mặt 8','21:50',42]]


def find_show(shows, code):
    code = code.strip().upper()
    return next((show for show in shows if show[0].upper() == code), None)


def valid_time(time):
    return bool(re.fullmatch(r'(?:0[89]|1[0-9]|2[0-3]):[0-5][0-9]', time))


def integer(value, low, high, message):
    if isinstance(value, bool) or not re.fullmatch(r'[+-]?[0-9]+', str(value).strip()):
        raise ValueError(message)
    try:
        number = int(value)
    except ValueError:
        raise ValueError(message) from None
    if not low <= number <= high:
        raise ValueError(message)
    return number


def add_show(shows, code, movie, time, seats):
    code, movie = code.strip().upper(), movie.strip()
    if not code or find_show(shows, code) is not None:
        raise ValueError(f'Mã suất trống hoặc đã có: {code}')
    if not movie:
        raise ValueError('Tên phim không được để trống')
    if not valid_time(time):
        raise ValueError('Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59')
    seats = integer(seats, 0, 200, 'Số ghế phải là số nguyên từ 0 đến 200')
    shows.append([code, movie, time, seats])
    return code


def book_tickets(shows, code, quantity):
    code = code.strip().upper()
    show = find_show(shows, code)
    if show is None:
        raise ValueError(f'Không có suất {code}')
    quantity = integer(quantity, 1, 10, 'Số vé phải từ 1 đến 10')
    if quantity > show[3]:
        raise ValueError(f'Suất {code} chỉ còn {show[3]} ghế')
    show[3] -= quantity
    return show[3]


def show_key(show, mode):
    if mode in (1, '1', 'time'):
        return (show[2], show[0].upper())
    if mode in (2, '2', 'seats'):
        return (-show[3], show[0].upper())
    raise ValueError('Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.')


def comes_before(a, b, mode):
    return show_key(a, mode) < show_key(b, mode)


def bubble_sort(shows, mode):
    # Chép từng hàng để kết quả độc lập với lịch gốc.
    result = [show[:] for show in shows]
    passes = 0
    for end in range(len(result)-1, 0, -1):
        swapped = False
        passes += 1
        for i in range(end):
            if comes_before(result[i+1], result[i], mode):
                result[i], result[i+1] = result[i+1], result[i]
                swapped = True
        if not swapped:
            break
    return result, passes
