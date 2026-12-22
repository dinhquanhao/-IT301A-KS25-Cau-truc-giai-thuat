from suat_chieu import make_shows, add_show, book_tickets, bubble_sort


def main():
    shows = make_shows()
    while True:
        print('\n===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====')
        print('1. Xem suất chiếu\n2. Thêm suất chiếu\n3. Đặt vé\n4. Thoát')
        try:
            choice = input('Chọn chức năng (1-4): ').strip()
            if choice == '1':
                print('1. Theo giờ chiếu\n2. Theo ghế trống')
                mode = input('Xếp theo (1-2): ').strip()
                if mode not in ('1', '2'):
                    print('Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.')
                    continue
                result, passes = bubble_sort(shows, mode)
                for code, movie, time, seats in result:
                    status = f'{seats} ghế trống' if seats else 'Hết vé'
                    print(f'{code} | {time} | {movie} | {status}')
                print(f'(xếp xong sau {passes} lượt)')
            elif choice == '2':
                code = input('Mã suất: ')
                movie = input('Tên phim: ')
                time = input('Giờ chiếu (HH:MM): ')
                seats = input('Số ghế trống: ')
                print(f'Đã thêm suất {add_show(shows, code, movie, time, seats)}')
            elif choice == '3':
                code = input('Mã suất: ').strip().upper()
                quantity = input('Số vé: ')
                remaining = book_tickets(shows, code, quantity)
                print(f'Đã đặt {int(quantity)} vé suất {code}. Còn {remaining} ghế trống')
            elif choice == '4':
                print('Tạm biệt!')
                break
            else:
                print('Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 4.')
        except ValueError as error:
            print(f'Lỗi: {error}')
        except (EOFError, KeyboardInterrupt):
            break


if __name__ == '__main__':
    main()
