# PHÂN TÍCH LỖI – GỘP LỊCH FUTA BUS LINES

## 1. Chạy tay mã cũ

Các chỉ số trong bảng được ghi trước khi so sánh.

| Vòng | i | j | Cặp so sánh | Nhánh | result sau vòng | (i,j) sau vòng |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 05:30 <= 06:00 | if | ['05:30'] | (1,0) |
| 2 | 1 | 0 | 07:00 <= 06:00 | else | ['05:30','06:00'] | (2,0) |
| 3 | 2 | 0 | 09:15 <= 06:00 | else | ['05:30','06:00','06:00'] | (3,0) |
| 4 | 3 | 0 | 13:00 <= 06:00 | else | ['05:30','06:00','06:00','06:00'] | (4,0) |

Vòng lặp dừng vì i = 4. `result.extend(left[4:])` nối list rỗng. Không nối right[0:], nên kết quả chỉ có 4 chuyến.

## 2. Lỗi di chuyển chỉ số

Dòng 12 của mã cũ (`i += 1` trong else) sai: lấy right[j] nhưng lại tăng i. j luôn bằng 0, khiến 06:00 lặp lại và bỏ qua 07:00, 09:15, 13:00 của Miền Đông. Trái bước B4. Sửa thành `j += 1`.

## 3. Lỗi nối đuôi

Dòng 13 chỉ có `result.extend(left[i:])`, thiếu `result.extend(right[j:])`, trái bước B5. Vì vậy 22:00 không được nối. Không thể biết trước bên nào hết trước; nếu Miền Đông hết trước thì chính phần còn lại của Quận 1 cần được nối. Hai lệnh extend xử lý cả hai trường hợp, một trong hai phần đuôi luôn rỗng.

## 4. Vì sao lỗi lọt qua kiểm thử?

Nếu right = [], while không chạy, i = j = 0, extend(left[0:]) sao chép toàn bộ left, cho kết quả đúng.

Ví dụ mọi chuyến Quận 1 muộn hơn: left = ['05:30','07:00'], right = ['10:30','22:00']. Mã cũ chỉ chạy nhánh if hai lần, sau đó nối left[2:] rỗng. Kết quả thực theo chạy tay: ['05:30','07:00']; mất cả hai chuyến Quận 1. Lỗi nối đuôi lộ ra ngay cả khi lỗi chỉ số không được kích hoạt.

## 5. Số phép so sánh

Sau sửa, các cặp so sánh lần lượt là:

1. 05:30 và 06:00 → trái
2. 07:00 và 06:00 → phải
3. 07:00 và 07:00 → trái
4. 09:15 và 07:00 → phải
5. 09:15 và 10:30 → trái
6. 13:00 và 10:30 → phải
7. 13:00 và 22:00 → trái

Nối 22:00 không cần so sánh giờ. Tổng cộng 7 phép so sánh phần tử. Tối đa n + m - 1 khi n,m > 0; nếu một bên rỗng thì 0. Mỗi phép so sánh lấy một phần tử, và khi vòng lặp kết thúc ít nhất một phần tử chưa được lấy.

## 6. Tính ổn định

Chuyến 07:00 Miền Đông đứng trước chuyến 07:00 Quận 1 nhờ dấu <=. Nếu dùng <, khi bằng nhau sẽ chạy else, ưu tiên Quận 1, trái đặc tả. Với chuỗi giống hệt nhau, thứ tự nguồn không thể phân biệt chỉ bằng giá trị in ra.

## 7. Độ phức tạp

- Thời gian: O(n+m), mỗi phần tử được đưa vào kết quả đúng một lần.
- Bộ nhớ: O(n+m) cho list kết quả. Hai phép cắt list cũng có thể tạo bộ nhớ tạm O(n+m) trong trường hợp xấu nhất; riêng các chỉ số dùng O(1).
- Không sửa list đầu vào, không dùng sort() hoặc sorted().

## 8. Kiểm thử thực tế

| Trường hợp | left | right | Mong đợi | Thực tế | Kết quả |
|---|---|---|---|---|---|
| Một list rỗng | [] | ['06:00'] | ['06:00'] | ['06:00'] | PASS |
| Cả hai rỗng | [] | [] | [] | [] | PASS |
| Phải còn nhiều phần tử | ['05:30'] | ['06:00','10:30','22:00'] | ['05:30','06:00','10:30','22:00'] | ['05:30','06:00','10:30','22:00'] | PASS |
| Giờ trùng | ['07:00','09:15'] | ['07:00'] | ['07:00','07:00','09:15'] | ['07:00','07:00','09:15'] | PASS |

Đã chạy python gop_lich.py: đúng 8 chuyến theo đề.
Đã chạy python -m pytest -q: 5 passed. Bộ test tự tạo gồm kịch bản đề và bốn trường hợp trên, kiểm tra thêm list mới và đầu vào không đổi. Chưa có bộ test gốc của đề để xác minh trực tiếp.
