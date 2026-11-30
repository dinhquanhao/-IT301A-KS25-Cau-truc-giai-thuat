"""main.py - Chương trình menu "Vietjet Check-in CLI"."""

import check_in as ci

MENU = (
    "===== VIETJET VJ123 - QUẦY CHECK-IN =====\n"
    "1. Xem danh sách hành khách\n"
    "2. Check-in hành khách\n"
    "3. Tra cứu mã đặt chỗ\n"
    "4. Thống kê hành lý\n"
    "5. Thoát"
)


def read_line(prompt):
    """Đọc một dòng; hết dữ liệu vào (EOF) thì trả về None."""
    try:
        return input(prompt)
    except EOFError:
        return None


def print_passengers(start_number, passengers):
    """In từng hành khách kèm số thứ tự bắt đầu từ start_number."""
    for number, passenger in enumerate(passengers, start=start_number):
        print(f"{number}. {ci.format_passenger(passenger)}")


def view_list(passengers):
    """Chức năng 1: xem danh sách (menu phụ)."""
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    choice = (read_line("Chọn cách xem: ") or "").strip()
    if choice == "1":
        print_passengers(1, passengers)
        print(f"Tổng: {len(passengers)} hành khách")
    elif choice in ("2", "3"):
        k = ci.parse_positive_int(read_line("Số hành khách: ") or "")
        if k is None:
            print(ci.MSG_BAD_K)
            return
        start, shown = ci.first_k(passengers, k) if choice == "2" else ci.last_k(passengers, k)
        print_passengers(start, shown)
    else:
        print(ci.MSG_BAD_CHOICE)


def do_check_in(passengers):
    """Chức năng 2: check-in hành khách."""
    code = read_line("Mã đặt chỗ: ") or ""
    name = read_line("Họ tên: ") or ""
    baggage = ci.parse_baggage(read_line("Hành lý ký gửi (kg): ") or "")
    print(ci.check_in(passengers, code, name, baggage)[1])


def do_search(passengers):
    """Chức năng 3: tra cứu mã (menu phụ)."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    choice = (read_line("Chọn cách tìm: ") or "").strip()
    if choice not in ("1", "2"):
        print(ci.MSG_BAD_CHOICE)
        return
    code = read_line("Mã đặt chỗ: ") or ""
    print(ci.search_message(passengers, code, early_stop=(choice == "2")))


def do_stats(passengers):
    """Chức năng 4: thống kê hành lý."""
    total_kg, overweight = ci.baggage_stats(passengers)
    print(f"Tổng hành lý: {total_kg} kg")
    print(f"Số hành khách vượt {ci.OVERWEIGHT_LIMIT} kg: {overweight}")


def main():
    passengers = ci.make_passengers()
    while True:
        print(MENU)
        choice = read_line("Chọn chức năng (1-5): ")
        if choice is None or choice.strip() == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        choice = choice.strip()
        if choice == "1":
            view_list(passengers)
        elif choice == "2":
            do_check_in(passengers)
        elif choice == "3":
            do_search(passengers)
        elif choice == "4":
            do_stats(passengers)
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        print()  # dòng trống rồi in lại menu chính


if __name__ == "__main__":
    main()
