"""Chương trình menu dòng lệnh lịch giao đơn Long Châu. Chạy: python main.py"""
from don_giao import make_sources, add_order, merge_orders, earliest


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LONG CHÂU - LỊCH GIAO ĐƠN THUỐC =====")
    print("1. Xem đơn của hai kho")
    print("2. Thêm đơn vào một kho")
    print("3. Xem lịch giao chung")
    print("4. Xem k đơn sớm nhất")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. 07:45 | LC1002"."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    store_a, store_b = make_sources()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                print("Kho A (Quận 1):")
                show_rows(store_a)
                print("Kho B (Thủ Đức):")
                show_rows(store_b)
            elif choice == "2":
                warehouse = input("Kho (A/B): ").strip().upper()
                # Kiểm tra kho trước khi hỏi mã và giờ.
                if warehouse not in ("A", "B"):
                    raise ValueError("Kho phải là A hoặc B")
                code = input("Mã đơn: ")
                time_text = input("Giờ giao (HH:MM): ")
                if warehouse == "A":
                    added = add_order(store_a, store_b, code, time_text)
                else:
                    added = add_order(store_b, store_a, code, time_text)
                print(f"Đã thêm {added} vào kho {warehouse}")
            elif choice == "3":
                rows, count = merge_orders(store_a, store_b)
                show_rows(rows)
                print(f"Tổng {len(rows)} đơn, {count} phép so sánh")
            elif choice == "4":
                k_text = input("Số đơn cần xem: ")
                show_rows(earliest(store_a, store_b, k_text))
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break

    print(f"Đang có {len(store_a) + len(store_b)} đơn. Tạm biệt!")


if __name__ == "__main__":
    main()
