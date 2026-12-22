# BT3 – Galaxy Showtimes CLI

## 1. Phân tích Input/Output

| Chức năng | Input | Output / xử lý lỗi |
|---|---|---|
| Xem | 1 (giờ) hoặc 2 (ghế) | Danh sách đã xếp, số lượt; 0 ghế hiện Hết vé; lựa chọn khác báo lỗi menu phụ |
| Thêm | Mã, tên phim, giờ, ghế | Chuẩn hóa mã thành chữ hoa, thêm cuối lịch; mã trống/trùng, tên trống, giờ sai, ghế ngoài 0–200 hoặc không nguyên đều bị từ chối |
| Đặt | Mã, số vé | Trừ ghế nếu mã tồn tại, số vé nguyên 1–10 và đủ ghế; nếu không, báo lỗi và giữ nguyên lịch |
| Thoát | 4 | In Tạm biệt! và kết thúc |

Giờ hợp lệ có đúng hai chữ số giờ, dấu hai chấm và hai chữ số phút, từ 08:00 đến 23:59. Các chuỗi 07:59, 24:00, 9:15, 09:60, 09-15, chữ đều sai. Mã s1 và S1 được coi là một. Suất hết vé không thể đặt thêm. Hai suất cùng khóa được so theo mã tăng dần. Lịch đã xếp chạy một lượt với ít nhất hai suất; lịch lệch một cặp kề nhau chạy hai lượt với ít nhất ba suất. Xem không thay đổi thứ tự nhập hoặc dữ liệu gốc.

## 2. Luồng chương trình

Khởi tạo make_shows; lặp in menu, đọc lựa chọn. Với chức năng xem, đọc menu phụ rồi gọi bubble_sort và in kết quả. Với thêm/đặt, đọc dữ liệu, kiểm tra toàn bộ điều kiện trước khi thay đổi lịch. Bắt ValueError, in `Lỗi: ...` rồi quay lại menu. Chọn 4 thì thoát. Lựa chọn chính sai cũng quay lại menu. Hàm nghiệp vụ không nhập hoặc in dữ liệu.

## 3. Bubble sort có cờ

Khóa theo giờ: `(giờ, mã.upper())`; khóa theo ghế: `(-ghế, mã.upper())`. Suất a đứng trước b nếu khóa a nhỏ hơn khóa b theo thứ tự tuple. Dùng giờ dạng HH:MM cố định nên so chuỗi tương đương so thời gian.

- B1: Chép từng hàng của lịch gốc; đặt số lượt bằng 0.
- B2: Đặt end = n-1. Nếu end <= 0 thì trả kết quả.
- B3: Đặt swapped = False, tăng số lượt.
- B4: Duyệt i từ 0 đến end-1. Nếu suất i+1 đứng trước suất i, đổi chỗ và đặt swapped = True.
- B5: Nếu swapped = False, dừng; nếu không, giảm end và quay lại B2.
- B6: Trả bản chép đã xếp và số lượt.

```mermaid
flowchart TD
 A[Bắt đầu: chép lịch, end=n-1, lượt=0] --> B{end > 0?}
 B -- Không --> H[Trả lịch và số lượt]
 B -- Có --> C[swapped=False; tăng lượt; i=0]
 C --> D{i < end?}
 D -- Có --> E{Suất i+1 đứng trước i?}
 E -- Có --> F[Đổi chỗ; swapped=True]
 E -- Không --> G[Tăng i]
 F --> G
 G --> D
 D -- Không --> I{swapped?}
 I -- Không --> H
 I -- Có --> J[Giảm end]
 J --> B
```

## 4. Chạy tay theo giờ

| Lượt | Danh sách sau lượt (mã) | Cờ swapped |
|---|---|---|
| Ban đầu | S1 S2 S3 S4 S5 | — |
| 1 | S2 S3 S4 S1 S5 | True |
| 2 | S2 S4 S3 S1 S5 | True |
| 3 | S2 S4 S3 S1 S5 | False |

Lượt 1 đưa S1 qua S2, S3, S4. Lượt 2 đổi S3 và S4. Lượt 3 không đổi chỗ, xác nhận phần chưa cố định đã đúng thứ tự; cờ False cho phép dừng. Theo ghế cũng chạy 3 lượt trên dữ liệu mẫu.

## 5. Độ phức tạp và bảo toàn dữ liệu

Tốt nhất n-1 phép so sánh, O(n); xấu nhất n(n-1)/2, O(n²). Bộ nhớ O(n) cho bản chép. Chép từng hàng tránh chia sẻ list con: đặt vé trên lịch gốc sau khi lấy kết quả không làm đổi kết quả đã trả. Không dùng sort() hoặc sorted().

## 6. Kiểm thử

Chạy `python kiem_tra.py` và `python main.py`. Bộ kiểm thử tự xây dựng vì chưa có code khung hoặc trình chấm gốc; chữ ký hàm được chọn theo nghiệp vụ. Với danh sách 0 hoặc 1 suất, thuật toán không cần lượt so sánh nào.
