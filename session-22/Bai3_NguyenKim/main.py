from loc_gia import (make_catalog, format_price, filter_range, filter_below,
                     filter_from, suggest_budget, add_product)


def describe(item):
    if item is None:
        return 'không có'
    price, code, name = item
    return f'{code} | {name} | {format_price(price)}'


def show(items):
    for index, item in enumerate(items, 1):
        print(f'{index}. {describe(item)}')
    print(f'Có {len(items)} sản phẩm')


def main():
    catalog = make_catalog()
    while True:
        print('\n===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====\n1. Xem danh mục\n2. Lọc theo giá\n3. Gợi ý theo ngân sách\n4. Thêm sản phẩm\n5. Thoát')
        try:
            choice = input('Chọn chức năng (1-5): ').strip()
            if choice == '1':
                show(catalog)
            elif choice == '2':
                print('1. Trong khoảng giá\n2. Dưới mức giá\n3. Từ mức giá trở lên\n4. Quay lại')
                mode = input('Chọn cách lọc (1-4): ').strip()
                if mode == '1':
                    show(filter_range(catalog, input('Giá từ: '), input('Giá đến: ')))
                elif mode == '2':
                    show(filter_below(catalog, input('Mức giá: ')))
                elif mode == '3':
                    show(filter_from(catalog, input('Mức giá: ')))
                elif mode != '4':
                    raise ValueError('Lựa chọn lọc phải từ 1 đến 4')
            elif choice == '3':
                affordable, above = suggest_budget(catalog, input('Ngân sách: '))
                print('Vừa túi tiền nhất: ' + describe(affordable))
                print('Rẻ nhất vượt ngân sách: ' + describe(above))
            elif choice == '4':
                price = input('Giá: ')
                code = input('Mã sản phẩm: ')
                name = input('Tên sản phẩm: ')
                index = add_product(catalog, price, code, name)
                print(f'Đã thêm {code.strip().upper()} ở vị trí {index}')
            elif choice == '5':
                print('Tạm biệt!')
                return
            else:
                raise ValueError('Lựa chọn phải từ 1 đến 5')
        except ValueError as error:
            print(f'Lỗi: {error}')
        except (EOFError, KeyboardInterrupt):
            print('\nTạm biệt!')
            return


if __name__ == '__main__':
    main()
