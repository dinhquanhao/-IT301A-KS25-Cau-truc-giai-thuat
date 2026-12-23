"""Chương trình menu dòng lệnh bảng giá khuyến mãi Co.opmart. Chạy: python main.py"""
from khuyen_mai import make_items, add_item, update_price, merge_sort_items, cheapest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CO.OPMART - KHUYẾN MÃI CUỐI TUẦN =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm sản phẩm")
    print("3. Đổi giá")
    print("4. Xem k sản phẩm rẻ nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. Sữa tươi 1L - 32000 đ"."""
    for k, (name, price) in enumerate(rows, 1):
        print("%d. %s - %d đ" % (k, name, price))


def main():
    """Khởi tạo bảng một lần để giữ các thay đổi qua từng lượt."""
    items = make_items()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_rows(merge_sort_items(items))
            elif choice == "2":
                name = input("Tên sản phẩm: ")
                price_text = input("Giá (đồng): ")
                added_name = add_item(items, name, price_text)
                print(f"Đã thêm {added_name}")
            elif choice == "3":
                name = input("Tên sản phẩm: ")
                price_text = input("Giá mới (đồng): ")
                item_name, old_price, new_price = update_price(items, name, price_text)
                print(f"Đã đổi giá {item_name}: {old_price} -> {new_price}")
            elif choice == "4":
                k_text = input("Số sản phẩm cần xem: ")
                show_rows(cheapest(items, k_text))
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break

    print(f"Đang có {len(items)} sản phẩm. Tạm biệt!")


if __name__ == "__main__":
    main()
