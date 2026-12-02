"""Chương trình Highlands Membership CLI. Chạy: python main.py."""

from tich_diem import SAMPLE_BILLS, money, tier, total_points, count_big, largest, add_bill


def show_menu():
    print("\n===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    if not bills:
        print("Chưa có hóa đơn nào.")
        return
    for index, amount in enumerate(bills, start=1):
        print(f"{index}. {money(amount)}")
    points = total_points(bills)
    print(f"Điểm: {points} - Hạng: {tier(points)}")


def add_bill_menu(bills):
    try:
        amount = int(input("Số tiền hóa đơn (đồng): "))
        add_bill(bills, amount)
    except ValueError:
        print("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000")
        return
    print(f"Đã thêm hóa đơn {money(amount)}. Điểm mới: {total_points(bills)}.")


def count_big_menu(bills):
    try:
        threshold = int(input("Ngưỡng (đồng): "))
        if threshold <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
        return
    count = count_big(bills, threshold)
    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")


def show_largest(bills):
    amount = largest(bills)
    if amount is None:
        print("Chưa có hóa đơn nào.")
    else:
        print(f"Hóa đơn lớn nhất: {money(amount)}")


def main():
    # Tạo bản sao để không thay đổi dữ liệu mẫu.
    bills = SAMPLE_BILLS.copy()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_history(bills)
            elif choice == "2":
                add_bill_menu(bills)
            elif choice == "3":
                count_big_menu(bills)
            elif choice == "4":
                show_largest(bills)
            elif choice == "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except RecursionError:
            print("Lỗi: Lịch sử quá dài để xử lý bằng đệ quy.")
        except (EOFError, KeyboardInterrupt):
            print("\nCảm ơn quý khách. Hẹn gặp lại!")
            break


if __name__ == "__main__":
    main()
