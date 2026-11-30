# PHÂN TÍCH VÀ THIẾT KẾ - Fahasa Stock CLI

Kho là danh sách `books`, mỗi phần tử là `[mã, tên, tồn, giá]`. Gọi **n** là số đầu sách.

## 1. Input / Output từng chức năng

### Chức năng 1 - Xem kho sách
| Trường hợp | Input | Output |
|---|---|---|
| Thường | (không) | Mỗi đầu sách một dòng `STT. mã \| tên \| tồn x \| giá đ`, rồi `Tổng: <a> đầu sách, <b> cuốn, trị giá <c>` |
| Kho rỗng | (không) | Chỉ có dòng `Tổng: 0 đầu sách, 0 cuốn, trị giá 0đ` |

Không có bẫy; kho không bị thay đổi.

### Chức năng 2 - Nhập sách
| Trường hợp | Input | Output / Kết quả |
|---|---|---|
| Mã đã có | mã (không phân biệt hoa/thường), số lượng nhập thêm | `Mã đã có: <tên> (tồn <n>).` rồi `Đã cộng thêm sách. Tồn mới: <m>.`; tồn được cộng dồn, không thêm dòng mới |
| Mã mới | mã, tên, giá, số lượng | `Đã thêm sách mới <MÃ>. Kho có <k> đầu sách.`; thêm vào **cuối** kho |
| Bẫy 1: số lượng / giá sai (0, -2, 2.5, abc, rỗng) | | `Lỗi: Số lượng phải là số nguyên dương.` hoặc `Lỗi: Giá bán phải là số nguyên dương.`; kho giữ nguyên |
| Bẫy 3: mã trống | | `Lỗi: Mã sách không được để trống.` |
| Bẫy 3: tên trống (mã mới) | | `Lỗi: Tên sách không được để trống.` |
| Bẫy 3: mã đã có khi thêm mới (qua `add_book`) | | `Lỗi: Mã sách <MÃ> đã có trong kho.` |

### Chức năng 3 - Bán sách
| Trường hợp | Input | Output / Kết quả |
|---|---|---|
| Thường | mã, số lượng bán ≤ tồn | `Đã bán <q> cuốn. Còn lại: <n> cuốn.`; trừ tồn (bán đúng bằng tồn thì còn 0) |
| Bẫy 1: số lượng sai | | `Lỗi: Số lượng phải là số nguyên dương.` |
| Bẫy 2: mã không có | | `Lỗi: Mã sách <MÃ> không có trong kho.` |
| Bẫy 2: bán quá tồn | | `Lỗi: Không đủ sách: còn <n> cuốn.`; tồn giữ nguyên |

### Chức năng 4 - Top 3 tồn nhiều nhất
| Trường hợp | Input | Output |
|---|---|---|
| Thường | (không) | `Top 3 sách tồn nhiều nhất:` + tối đa 3 dòng, tồn giảm dần; bằng nhau thì giữ thứ tự trong kho |
| Kho < 3 đầu sách | | In số đầu sách hiện có |

Thứ tự của `books` không đổi sau khi xem top.

### Chức năng 5 - Thoát
In `Đã đóng sổ kho. Hẹn gặp lại!` và kết thúc.

### Bẫy 4 - Lựa chọn menu sai
Bất kỳ giá trị nào ngoài 1-5 (chữ, rỗng, 0, 6, 2.5...): in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu và hỏi lại.

## 2. Luồng chương trình (mã giả)

```
books <- make_books()
lặp mãi:
    in menu; đọc lựa chọn
    nếu lựa chọn = 5: in lời chào; dừng
    nếu = 1: in list_lines(books)
    nếu = 2:
        đọc mã; nếu trống -> báo lỗi, quay lại menu
        nếu mã có trong kho:
            in tên + tồn; đọc số lượng
            nếu không phải số nguyên dương -> báo lỗi, quay lại
            tồn += số lượng; in tồn mới
        ngược lại:
            đọc tên (trống -> lỗi); đọc giá (sai -> lỗi); đọc số lượng (sai -> lỗi)
            thêm [mã, tên, số lượng, giá] vào cuối kho
    nếu = 3:
        đọc mã, số lượng; kiểm tra số lượng -> kiểm tra mã -> kiểm tra đủ tồn
        hợp lệ thì trừ tồn, in số còn lại
    nếu = 4: bản_sao <- sorted(books, key = -tồn)   # ổn định
             in 3 phần tử đầu của bản_sao
    ngược lại: in thông báo lựa chọn không hợp lệ
    in dòng trống
```

Mọi lỗi chỉ in thông báo rồi quay lại menu, chương trình không dừng.

## 3. Vì sao top 3 không được sắp xếp thẳng trên danh sách kho?

`books.sort(...)` sắp xếp **tại chỗ** nên làm đổi thứ tự các đầu sách trong kho. Điều này sai vì:
- Chức năng 1 phải liệt kê theo thứ tự nhập kho (sách mới nằm cuối); sau khi xem top, số thứ tự sẽ xáo trộn so với sổ sách.
- Quy tắc "tồn bằng nhau thì giữ thứ tự trong kho" lấy chính thứ tự kho làm chuẩn; sắp xếp thẳng sẽ làm mất chuẩn này ở những lần xem top sau.

**Cách làm:** sắp xếp một **bản sao** `sorted(books, key=lambda b: -b[2])`. Hàm `sorted` là sắp xếp ổn định nên các sách tồn bằng nhau giữ nguyên thứ tự tương đối. Rồi lấy 3 phần tử đầu.

**Bộ nhớ phụ:** bản sao chứa n tham chiếu tới các list con (không sao chép nội dung sách) nên tốn thêm **O(n)** (cộng thêm bộ nhớ làm việc của Timsort, cũng O(n)).

## 4. Độ phức tạp thời gian (Big-O theo n)

| Chức năng | Thời gian | Giải thích |
|---|---|---|
| 1. Xem kho | O(n) | Duyệt mỗi sách một lần để in và cộng tổng |
| 2. Nhập sách | O(n) | Tìm mã tuyến tính O(n); cộng dồn hoặc `append` đều O(1) |
| 3. Bán sách | O(n) | Tìm mã tuyến tính O(n); kiểm tra và trừ tồn O(1) |
| 4. Top 3 | O(n log n) | `sorted` trên bản sao (sao chép O(n) + sắp xếp O(n log n)) |

Ghi chú: nếu dùng `heapq.nlargest(3, ...)` có thể giảm còn O(n log 3) = O(n); với quy mô một nhà sách, `sorted` đủ nhanh và dễ kiểm chứng tính ổn định.
