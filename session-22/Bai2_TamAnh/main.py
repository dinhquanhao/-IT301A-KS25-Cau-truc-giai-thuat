from lich_kham import make_visits, lookup_visits, add_visit


def show(visits, start, end):
    for i in range(start, end):
        print(f'{i}. ' + ' | '.join(visits[i]))


def main():
    visits = make_visits()
    while True:
        print('\n===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====')
        print('1. Xem lịch khám\n2. Tra lượt khám của bác sĩ\n3. Thêm lượt khám\n4. Thoát')
        try:
            choice = input('Chọn chức năng (1-4): ').strip()
            if choice == '1':
                show(visits, 0, len(visits))
            elif choice == '2':
                doctor = input('Mã bác sĩ: ').strip().upper()
                i, j = lookup_visits(visits, doctor)
                if i == j:
                    print(f'{doctor}: chưa có lượt khám (vị trí chèn {i})')
                else:
                    show(visits, i, j)
                    print(f'{doctor}: {j-i} lượt khám, từ vị trí {i} đến {j-1}')
            elif choice == '3':
                doctor = input('Mã bác sĩ: ').strip().upper()
                time = input('Giờ khám: ').strip()
                patient = input('Mã bệnh nhân: ')
                i = add_visit(visits, doctor, time, patient)
                print(f'Đã thêm {doctor} lúc {time} ở vị trí {i}')
            elif choice == '4':
                print(f'Lịch có {len(visits)} lượt khám. Tạm biệt!')
                break
            else:
                print('Lỗi: Chức năng không hợp lệ')
        except ValueError as exc:
            print(f'Lỗi: {exc}')
        except EOFError:
            break


if __name__ == '__main__':
    main()
