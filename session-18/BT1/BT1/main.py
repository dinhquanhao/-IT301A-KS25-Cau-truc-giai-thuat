from bang_gia import make_items, selection_sort, add_item, update_price, cheapest_items


def show_items(items):
    for i, (name, price) in enumerate(items, 1):
        print(f'{i}. {name} - {price} đ/kg')


def main():
    items = make_items()
    while True:
        print('\n===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====')
        print('1. Xem bảng giá (thấp đến cao)\n2. Thêm mặt hàng\n3. Đổi giá\n4. Xem k món rẻ nhất\n5. Thoát')
        try:
            choice = input('Chọn chức năng (1-5): ').strip()
            if choice == '1':
                show_items(selection_sort(items))
            elif choice in ('2', '3'):
                name = input('Tên mặt hàng: ').strip()
                price = input('Giá (đồng/kg): ')
                if choice == '2':
                    add_item(items, name, price)
                    print(f'Đã thêm {name}')
                else:
                    update_price(items, name, price)
                    print(f'Đã đổi giá {name}')
            elif choice == '4':
                try:
                    k = int(input('Số mặt hàng: '))
                except ValueError:
                    k = 0
                show_items(cheapest_items(items, k))
            elif choice == '5':
                print(f'Tổng số mặt hàng: {len(items)}')
                break
            else:
                print('Lỗi: Chọn chức năng từ 1 đến 5')
        except ValueError as error:
            print(f'Lỗi: {error}')
        except EOFError:
            break


if __name__ == '__main__':
    main()
