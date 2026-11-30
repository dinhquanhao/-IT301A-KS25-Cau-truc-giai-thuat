"""main.py - Chương trình menu "Fahasa Stock CLI"."""

import kho_sach as ks

MENU = (
    "===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====\n"
    "1. Xem kho sách\n"
    "2. Nhập sách\n"
    "3. Bán sách\n"
    "4. Top 3 sách tồn nhiều nhất\n"
    "5. Thoát"
)


def read_line(prompt):
    """Đọc một dòng; nếu hết dữ liệu vào (EOF) thì coi như chọn Thoát."""
    try:
        return input(prompt)
    except EOFError:
        return None


def show_books(books):
    """Chức năng 1: xem kho."""
    for line in ks.list_lines(books):
        print(line)


def import_books(books):
    """Chức năng 2: nhập sách (đã có -> cộng dồn; mới -> thêm cuối kho)."""
    code = read_line("Mã sách: ")
    if code is None:
        return
    code = ks.normalize_code(code)
    if code == "":
        print(ks.MSG_EMPTY_CODE + ".")
        return

    book = ks.find_book(books, code)
    if book is not None:  # mã đã có
        print(f"Mã đã có: {book[ks.IDX_NAME]} (tồn {book[ks.IDX_STOCK]}).")
        qty_text = read_line("Số lượng nhập thêm: ")
        quantity = ks.parse_positive_int(qty_text) if qty_text is not None else None
        if quantity is None:
            print(ks.MSG_BAD_QTY + ".")
            return
        print(ks.restock_book(books, code, quantity)[1])
        return

    # mã mới
    name = read_line("Tên sách: ")
    if name is None or name.strip() == "":
        print(ks.MSG_EMPTY_NAME + ".")
        return
    price_text = read_line("Giá bán (đồng): ")
    price = ks.parse_positive_int(price_text) if price_text is not None else None
    if price is None:
        print(ks.MSG_BAD_PRICE + ".")
        return
    qty_text = read_line("Số lượng nhập: ")
    quantity = ks.parse_positive_int(qty_text) if qty_text is not None else None
    if quantity is None:
        print(ks.MSG_BAD_QTY + ".")
        return
    print(ks.add_book(books, code, name, price, quantity)[1])


def sell_books(books):
    """Chức năng 3: bán sách."""
    code = read_line("Mã sách: ")
    qty_text = read_line("Số lượng bán: ") if code is not None else None
    quantity = ks.parse_positive_int(qty_text) if qty_text is not None else None
    if code is None or quantity is None:
        print(ks.MSG_BAD_QTY + ".")
        return
    print(ks.sell_book(books, code, quantity)[1])


def show_top(books):
    """Chức năng 4: top 3 tồn nhiều nhất (không đổi thứ tự kho)."""
    print("Top 3 sách tồn nhiều nhất:")
    for line in ks.top_lines(books, 3):
        print(line)


def main():
    books = ks.make_books()
    while True:
        print(MENU)
        choice = read_line("Chọn chức năng (1-5): ")
        if choice is None or choice.strip() == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break
        choice = choice.strip()
        if choice == "1":
            show_books(books)
        elif choice == "2":
            import_books(books)
        elif choice == "3":
            sell_books(books)
        elif choice == "4":
            show_top(books)
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        print()  # dòng trống rồi in lại menu chính


if __name__ == "__main__":
    main()
