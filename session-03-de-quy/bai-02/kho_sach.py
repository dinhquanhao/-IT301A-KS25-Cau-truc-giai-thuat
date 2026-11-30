"""kho_sach.py - Nghiệp vụ kho sách Fahasa Nguyễn Huệ.

Mỗi đầu sách là một list con: [mã sách, tên sách, số cuốn tồn, giá bán (đồng)].
Các hàm ở đây KHÔNG gọi input() / print(); việc nhập/xuất do main.py đảm nhiệm.
"""

# ----- Dữ liệu mẫu (có sẵn - giữ nguyên) -----
SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]

# Chỉ số các trường trong một đầu sách
IDX_CODE, IDX_NAME, IDX_STOCK, IDX_PRICE = 0, 1, 2, 3

# ----- Thông báo lỗi dùng chung -----
MSG_BAD_QTY = "Lỗi: Số lượng phải là số nguyên dương"
MSG_BAD_PRICE = "Lỗi: Giá bán phải là số nguyên dương"
MSG_EMPTY_CODE = "Lỗi: Mã sách không được để trống"
MSG_EMPTY_NAME = "Lỗi: Tên sách không được để trống"


def make_books():
    """Có sẵn: trả về bản sao của dữ liệu mẫu (sửa bản sao không ảnh hưởng SAMPLE_BOOKS)."""
    return [list(book) for book in SAMPLE_BOOKS]


def normalize_code(code):
    """Chuẩn hóa mã sách: bỏ khoảng trắng hai đầu, viết hoa (fb005 -> FB005)."""
    return str(code).strip().upper()


def parse_positive_int(text):
    """Đổi chuỗi sang số nguyên dương; không hợp lệ (0, -2, 2.5, abc, rỗng) trả về None."""
    text = str(text).strip()
    # Chỉ nhận chữ số ASCII: loại "-2", "2.5", "abc", "" và các ký tự số lạ
    if not (text.isascii() and text.isdigit()):
        return None
    value = int(text)
    return value if value > 0 else None


def format_money(amount):
    """Định dạng tiền kiểu Việt Nam: 86000 -> '86.000đ'."""
    return f"{amount:,}".replace(",", ".") + "đ"


def find_book(books, code):
    """Tìm đầu sách theo mã (không phân biệt hoa/thường). Trả về list sách hoặc None."""
    code = normalize_code(code)
    for book in books:  # duyệt tuyến tính O(n)
        if book[IDX_CODE] == code:
            return book
    return None


def inventory_totals(books):
    """Trả về (số đầu sách, tổng số cuốn, tổng giá trị tồn kho)."""
    total_copies = 0
    total_value = 0
    for book in books:
        total_copies += book[IDX_STOCK]
        total_value += book[IDX_STOCK] * book[IDX_PRICE]
    return len(books), total_copies, total_value


def list_lines(books):
    """Trả về danh sách dòng chữ để in: từng đầu sách có số thứ tự, rồi dòng Tổng."""
    lines = []
    for number, book in enumerate(books, start=1):
        lines.append(
            f"{number}. {book[IDX_CODE]} | {book[IDX_NAME]} | "
            f"tồn {book[IDX_STOCK]} | {format_money(book[IDX_PRICE])}"
        )
    titles, copies, value = inventory_totals(books)
    lines.append(f"Tổng: {titles} đầu sách, {copies} cuốn, trị giá {format_money(value)}")
    return lines


def add_book(books, code, name, price, quantity):
    """Thêm đầu sách MỚI vào cuối kho.

    Trả về (ok, thông_báo). Thông báo:
      - Mã trống:      "Lỗi: Mã sách không được để trống."
      - Mã đã có:      "Lỗi: Mã sách <MÃ> đã có trong kho."
      - Tên trống:     "Lỗi: Tên sách không được để trống."
      - Giá sai:       "Lỗi: Giá bán phải là số nguyên dương."
      - Số lượng sai:  "Lỗi: Số lượng phải là số nguyên dương."
      - Thành công:    "Đã thêm sách mới <MÃ>. Kho có <n> đầu sách."
    Kho giữ nguyên nếu có lỗi.
    """
    code = normalize_code(code)
    name = str(name).strip()
    if code == "":
        return False, MSG_EMPTY_CODE + "."
    if find_book(books, code) is not None:
        return False, f"Lỗi: Mã sách {code} đã có trong kho."
    if name == "":
        return False, MSG_EMPTY_NAME + "."
    if not isinstance(price, int) or isinstance(price, bool) or price <= 0:
        return False, MSG_BAD_PRICE + "."
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        return False, MSG_BAD_QTY + "."
    books.append([code, name, quantity, price])
    return True, f"Đã thêm sách mới {code}. Kho có {len(books)} đầu sách."


def restock_book(books, code, quantity):
    """Nhập thêm cho đầu sách ĐÃ CÓ (cộng dồn, không tạo dòng mới).

    Trả về (ok, thông_báo): "Đã cộng thêm sách. Tồn mới: <n>."
    """
    book = find_book(books, code)
    if book is None:
        return False, f"Lỗi: Mã sách {normalize_code(code)} không có trong kho."
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        return False, MSG_BAD_QTY + "."
    book[IDX_STOCK] += quantity
    return True, f"Đã cộng thêm sách. Tồn mới: {book[IDX_STOCK]}."


def sell_book(books, code, quantity):
    """Bán sách: trừ tồn. Trả về (ok, thông_báo).

    Lỗi (kho giữ nguyên):
      - Số lượng sai:  "Lỗi: Số lượng phải là số nguyên dương."
      - Mã không có:   "Lỗi: Mã sách <MÃ> không có trong kho."
      - Bán quá tồn:   "Lỗi: Không đủ sách: còn <n> cuốn."
    Thành công: "Đã bán <q> cuốn. Còn lại: <n> cuốn."
    """
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        return False, MSG_BAD_QTY + "."
    book = find_book(books, code)
    if book is None:
        return False, f"Lỗi: Mã sách {normalize_code(code)} không có trong kho."
    if quantity > book[IDX_STOCK]:
        return False, f"Lỗi: Không đủ sách: còn {book[IDX_STOCK]} cuốn."
    book[IDX_STOCK] -= quantity
    return True, f"Đã bán {quantity} cuốn. Còn lại: {book[IDX_STOCK]} cuốn."


def top_stock(books, k=3):
    """Trả về k đầu sách tồn nhiều nhất (nhiều trước; bằng nhau giữ thứ tự trong kho).

    Sắp xếp trên BẢN SAO danh sách nên thứ tự của kho không đổi.
    sorted() ổn định nên các sách tồn bằng nhau giữ nguyên thứ tự tương đối.
    """
    sorted_copy = sorted(books, key=lambda book: -book[IDX_STOCK])  # bản sao O(n)
    return sorted_copy[:k]


def top_lines(books, k=3):
    """Dòng chữ cho chức năng 4: '1. FB002 | Nhà Giả Kim | tồn 25 | 79.000đ'."""
    return [
        f"{number}. {book[IDX_CODE]} | {book[IDX_NAME]} | "
        f"tồn {book[IDX_STOCK]} | {format_money(book[IDX_PRICE])}"
        for number, book in enumerate(top_stock(books, k), start=1)
    ]
