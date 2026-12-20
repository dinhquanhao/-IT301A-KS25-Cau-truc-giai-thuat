# Bài 03 — An Khang Prescription CLI

## 1. Thiết kế dữ liệu

Sử dụng sổ `book` chứa hai dict và bộ đếm mã:

```python
book = {
    'orders': {  # mã đơn -> thông tin đơn
        'DT0001': {'phone': '0912345678', 'items': [('PARA', 2), ('VITC', 1)]},
        'DT0002': {'phone': '0987654321', 'items': [('AMOX', 1)]},
        'DT0003': {'phone': '0912345678', 'items': [('VITC', 3)]}
    },
    'by_phone': {  # số điện thoại -> list mã đơn theo thứ tự tạo
        '0912345678': ['DT0001', 'DT0003'],
        '0987654321': ['DT0002']
    },
    'next': 4
}
```

`set` tạm thời trong `parse_items` ghi nhận mã thuốc đã gặp (sau uppercase), tránh thuốc lặp. Hai dict phải đồng bộ: mỗi mã trong `orders` có đúng một tham chiếu trong list của khách tương ứng; không giữ list khách rỗng. Bộ đếm `next` không giảm khi hủy.

## 2. Input/Output và bẫy dữ liệu

| Chức năng | Input | Output hợp lệ | Lỗi / trường hợp biên |
|---|---|---|---|
| Tạo đơn | SĐT, chuỗi thuốc | `add_order` trả mã `DTxxxx`; CLI in `Đã tạo đơn DTxxxx.` | SĐT không đúng 10 số, không bắt đầu 0; thuốc sai dạng; lặp mã; không cấp mã nếu lỗi |
| Tra danh sách | SĐT, menu phụ 1 | `orders_of` trả list mã đơn theo thứ tự tạo | SĐT sai hoặc khách không có đơn, kể cả đã hủy hết |
| Tra thuốc mua nhiều | SĐT, menu phụ 2 | `top_medicine` trả `(mã thuốc, tổng SL)` | Đồng hạng lấy thuốc xuất hiện trước trong các đơn còn lưu; khách không có đơn báo lỗi |
| Hủy đơn | Mã đơn | `cancel_order` trả SĐT; CLI in xác nhận | Mã không tồn tại (hoặc đã hủy) báo lỗi; chuẩn hóa hoa và khoảng trắng hai đầu |
| Thoát | Lựa chọn 4 | Thông báo số đơn hiện lưu rồi kết thúc | Không thay đổi sổ |

Thông báo lỗi nghiệp vụ:

- `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`: bỏ mọi khoảng trắng trước khi kiểm tra; không bỏ các ký tự khác.
- `Dòng thuốc sai dạng: <phần sai>`: thiếu x, SL 0/11/âm/thập phân/chữ, mã dài ngoài 2–8 ký tự ASCII chữ/số, mã có ký tự lạ, phần rỗng. Chấp nhận x/X, khoảng trắng giữa mã và x (bắt buộc để phân biệt `AMOX 2` sai dạng), khoảng trắng sau x tùy chọn.
- `Thuốc lặp trong đơn: <MÃ>`: `PARA x1, VITC x2, para x3` bị từ chối.
- `Khách <số> chưa có đơn`: số hợp lệ nhưng không có đơn đang lưu.
- `Không có đơn <MÃ>`: mã không tìm thấy sau chuẩn hóa.

Menu chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`; menu phụ sai in `Lựa chọn không hợp lệ.`. Lỗi nghiệp vụ có tiền tố `Lỗi: `; chương trình tiếp tục.

## 3. Luồng xử lý

```text
make_book(): tạo sổ rỗng rồi add_order ba đơn mẫu
add_order:
    chuẩn hóa/kiểm tra SĐT
    parse_items: tách dấu phẩy, kiểm tra từng dòng và set mã đã gặp
    chỉ khi tất cả hợp lệ mới tạo mã từ next
    orders[mã] = {phone, items}
    by_phone.setdefault(phone, []).append(mã)
    next += 1; trả mã
orders_of:
    kiểm tra SĐT; tra by_phone.get(phone)
    nếu rỗng/không tồn tại: báo lỗi; nếu có: trả bản sao list
top_medicine:
    lấy mã đơn của khách qua orders_of
    duyệt các đơn của riêng khách, cộng SL theo mã thuốc bằng dict
    max(counts, key=counts.get) chọn khóa đầu khi đồng hạng
cancel_order:
    chuẩn hóa mã, kiểm tra trong orders
    lấy SĐT, xóa mã khỏi list của khách, xóa khóa khách nếu list rỗng
    xóa đơn trong orders; trả SĐT
main:
    lặp menu 1–4, đọc input, gọi hàm tương ứng và in kết quả
    bắt ValueError, in lỗi và quay về menu; chọn 4 để thoát
```

Cấp mã sau kiểm tra bảo đảm không mất số mã khi người dùng nhập sai; không ghi đơn nửa chừng, không cập nhật `by_phone` hoặc `next` nếu lỗi. Hủy đơn không tái sử dụng mã đã cấp.

## 4. Chạy tay hai dict

Ký hiệu A = 0912345678; B = 0987654321; C = 0900000000. O1 = `{'phone': A, 'items': [('PARA',2),('VITC',1)]}`; O2 = `{'phone': B, 'items': [('AMOX',1)]}`; O3 = `{'phone': A, 'items': [('VITC',3)]}`; O4 = `{'phone': B, 'items': [('AMOX',2)]}`. Trong bảng, 1–4 là mã DT0001–DT0004.

| Thao tác | orders | by_phone | next | Output |
|---|---|---|---:|---|
| Khởi tạo | `{1: O1, 2: O2, 3: O3}` | `{A: [1,3], B: [2]}` | 4 | 3 đơn mẫu |
| Tra danh sách A | `{1: O1, 2: O2, 3: O3}` | `{A: [1,3], B: [2]}` | 4 | DT0001, DT0003 |
| Tra top A | `{1: O1, 2: O2, 3: O3}` | `{A: [1,3], B: [2]}` | 4 | VITC (4) |
| Tạo B, thuốc lặp | `{1: O1, 2: O2, 3: O3}` | `{A: [1,3], B: [2]}` | 4 | Lỗi thuốc lặp PARA |
| Tạo B, AMOX 2 | `{1: O1, 2: O2, 3: O3}` | `{A: [1,3], B: [2]}` | 4 | Lỗi sai dạng |
| Tạo B, AMOX x2 | `{1: O1, 2: O2, 3: O3, 4: O4}` | `{A: [1,3], B: [2,4]}` | 5 | Đã tạo DT0004 |
| Tra C | `{1: O1, 2: O2, 3: O3, 4: O4}` | `{A: [1,3], B: [2,4]}` | 5 | Lỗi chưa có đơn |
| Menu phụ 3 | `{1: O1, 2: O2, 3: O3, 4: O4}` | `{A: [1,3], B: [2,4]}` | 5 | Lựa chọn sai |
| Hủy dt0001 | `{2: O2, 3: O3, 4: O4}` | `{A: [3], B: [2,4]}` | 5 | Đã hủy của A |
| Hủy DT0009 | `{2: O2, 3: O3, 4: O4}` | `{A: [3], B: [2,4]}` | 5 | Lỗi không có đơn |
| Tra A | `{2: O2, 3: O3, 4: O4}` | `{A: [3], B: [2,4]}` | 5 | DT0003 |
| Menu 5, rồi 4 | `{2: O2, 3: O3, 4: O4}` | `{A: [3], B: [2,4]}` | 5 | Báo sai rồi thoát, 3 đơn |

Nếu hủy tiếp DT0003, `orders = {2: O2, 4: O4}`, `by_phone = {B: [2,4]}`, `next = 5`. Tra A hoặc hủy lại DT0003 đều báo lỗi tương ứng.

## 5. Big-O

Gọi N là tổng số đơn đang lưu, k là số đơn của khách cần tra, t là tổng số dòng thuốc trong các đơn của khách, u là số mã thuốc khác nhau trong các đơn này, p là số dòng thuốc của đơn mới, L là độ dài chuỗi nhập thuốc.

| Thao tác | List cũ | Hai dict mới |
|---|---|---|
| Tìm danh sách đơn khách | O(N) | O(1) trung bình để tìm list; O(k) sao chép/hiển thị |
| Thuốc mua nhiều nhất | O(N + t) | O(k + t + u) = O(k + t) |
| Tạo đơn | O(L + p) nếu append và kiểm tra bằng set | O(L + p) trung bình, cập nhật dict/list O(1) trung bình |
| Hủy đơn theo mã | O(N) | O(k) do xóa khỏi list của khách; tra mã O(1) trung bình |

Bộ nhớ bổ sung cho chỉ mục `by_phone` là O(N + số khách), mỗi đơn có một tham chiếu mã. Không duyệt `orders` trong `orders_of`. Với 30.000 đơn chia đều 3.000 khách, mỗi khách có 10 đơn: 3.000 lần tra list cũ cần khoảng 90 triệu lần xét đơn, còn chỉ mục mới chỉ cần 3.000 lần tra dict và sao chép tổng cộng 30.000 mã. Các độ phức tạp hash là trung bình, chưa tính độ dài số điện thoại (cố định 10 chữ số sau chuẩn hóa).

Dữ liệu chỉ lưu trong RAM trong phiên CLI, đúng phạm vi bài (không có yêu cầu ghi file hay cơ sở dữ liệu).
