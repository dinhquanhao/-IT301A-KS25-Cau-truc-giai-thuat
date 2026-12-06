# PHÂN TÍCH VÀ THIẾT KẾ — LONG CHAU COUNTER CLI

## 1. Dữ liệu và cấu trúc

Mỗi thuốc là list [mã thuốc, tên thuốc, số hộp]. DrugArray quản lý:
- _size: số thuốc thực tế, ban đầu 0.
- _capacity: số ô đã cấp phát, ban đầu 1.
- _data: vùng nhớ list có đúng capacity ô. Chỉ đọc/gán theo chỉ số.
- copies: tổng số phần tử đã chép khi đổi vùng.
- checks: tổng số lần so sánh mã; giao diện tính chênh lệch trước/sau một lần tìm.

Quầy mẫu chứa LC101 (24 hộp), LC102 (15 hộp), LC103 (40 hộp); size = 3, capacity = 4, copies = checks = 0 vì make_shelf đặt lại bộ đếm.

## 2. Input/Output và trường hợp đặc biệt

| Chức năng | Input | Output bình thường | Trường hợp sai hoặc đặc biệt |
|---|---|---|---|
| Xem quầy | Chọn 1 | Mỗi dòng: i. mã \| tên \| n hộp; Đang lưu size/capacity ô, đã chép copies lần | Chỉ duyệt size phần tử, không in ô None. Quầy trống chỉ in thống kê. |
| Nhập thuốc | Chọn 2, mã, tên, số hộp | Đã thêm mới LC104: còn 30 hộp. hoặc Đã cộng thêm LC102: còn 25 hộp. | Mã sai: Lỗi: Mã thuốc phải có dạng LC và 3 chữ số; số hộp sai: Lỗi: Số hộp phải là số nguyên dương; mã mới tên trống: Lỗi: Tên thuốc không được để trống |
| Tra cứu | Chọn 3, mã | Vị trí 3: Vitamin C 500mg, còn 40 hộp (so sánh 3 mã). | Không có thuốc này (so sánh k mã). Mảng trống k = 0. Không phân biệt hoa thường, bỏ khoảng trắng đầu/cuối. |
| Bán thuốc | Chọn 4, mã, số hộp | Đã bán LC101: còn 0 hộp. (nếu bán hết 24 hộp) | Lỗi: Không có thuốc LC999; Lỗi: Số hộp phải là số nguyên dương; Lỗi: Không đủ hàng: còn n hộp. Bán hết giữ thuốc với số hộp 0. |
| Thoát | Chọn 5 | Đã đóng quầy. Chúc sức khỏe! | Kết thúc vòng lặp |
| Menu sai | Ví dụ x, 0, 6 hoặc rỗng | Không thay đổi quầy | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

Mọi lỗi dữ liệu đều giữ nguyên mã, tên, số hộp, size, capacity và copies; checks vẫn có thể tăng nếu đã thực hiện tìm kiếm. Tên trống được chấp nhận khi mã đã tồn tại vì tên cũ được giữ nguyên.

## 3. Luồng chương trình

1. Khởi tạo quầy bằng make_shelf().
2. Lặp: in menu, nhận lựa chọn, gọi chức năng tương ứng.
3. Nhập: chuẩn hóa mã -> kiểm tra LC + đúng 3 chữ số -> kiểm tra số nguyên dương -> tìm mã -> nếu có cộng dồn; nếu không, kiểm tra tên rồi append.
4. Tìm: duyệt từ 0 đến size - 1; tăng checks mỗi lần so sánh; gặp mã thì trả chỉ số, hết vòng thì trả None. Chỉ số nội bộ bắt đầu từ 0, vị trí hiển thị bắt đầu từ 1.
5. Bán: chuẩn hóa và tìm mã -> kiểm tra tồn tại -> kiểm tra số hộp -> kiểm tra đủ hàng -> trừ số hộp.
6. Nếu ValueError, menu in Lỗi: kèm thông báo rồi tiếp tục.
7. Chọn 5 thì thoát. Hàm nghiệp vụ không dùng input/print.

Mã giả append:
```
nếu size == capacity:
    new_capacity = capacity * 2
    new_data = [None] * new_capacity
    với i từ 0 đến size - 1:
        new_data[i] = data[i]
        copies += 1
    data = new_data
    capacity = new_capacity
data[size] = item
size += 1
```

## 4. Bảng tăng trưởng mảng rỗng

| Lần thêm | size | capacity | Số phần tử chép trong lần này | copies tích lũy |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 | 0 |
| 2 | 2 | 2 | 1 | 1 |
| 3 | 3 | 4 | 2 | 3 |
| 4 | 4 | 4 | 0 | 3 |
| 5 | 5 | 8 | 4 | 7 |
| 6 | 6 | 8 | 0 | 7 |
| 7 | 7 | 8 | 0 | 7 |
| 8 | 8 | 8 | 0 | 7 |
| 9 | 9 | 16 | 8 | 15 |

Sau n lần thêm (n >= 1), capacity cuối C = 2^ceil(log2(n)). Tổng copies = C - 1 = 1 + 2 + 4 + ... + C/2 (với C = 1 thì tổng bằng 0). Vì n <= C < 2n khi n > 0, số lần chép nhỏ hơn 2n, tức O(n). Cộng n thao tác ghi phần tử mới, tổng công việc vẫn O(n). Do đó chi phí thêm trung bình khấu hao là O(1), dù riêng lần đổi vùng là O(n). Đây là phân tích khấu hao, không phải xác suất.

## 5. Số lần so sánh và Big-O

Với n thuốc:
- Mã đầu: 1 lần, tốt nhất O(1).
- Mã ở chỉ số i: i + 1 lần.
- Mã cuối: n lần, O(n).
- Không có mã: n lần, O(n).
- Quầy rỗng: 0 lần.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| append không đổi vùng | O(1) | O(1) |
| append đổi vùng | O(n) | O(n) |
| append khấu hao | O(1) | — |
| find | O(1) tốt nhất, O(n) xấu nhất | O(1) |
| items | O(n) | O(n) cho list kết quả |
| receive | O(n) xấu nhất do tìm mã, có thể đổi vùng | O(n) nếu đổi vùng |
| sell | O(n) xấu nhất do tìm mã | O(1) |

Giả sử so sánh mã thuốc có chiều dài cố định. Mảng dùng O(n) bộ nhớ; items tạo list mới chứa tham chiếu tới các thuốc, không sao chép sâu.

## 6. Kết quả kiểm thử

Chạy python kiem_tra.py với bộ kiểm thử gốc không chỉnh sửa:
- ĐẠT: append gấp đôi capacity, đếm copies.
- ĐẠT: vùng lưu trữ có số ô cố định.
- ĐẠT: tìm theo mã, đếm checks.
- ĐẠT: nhập, bán thuốc và dữ liệu sai.
- ĐẠT: 100.000 lần append (copies = 131071, capacity = 131072).
- ĐẠT: chạy thử main.py với các thao tác mẫu.

Kết quả: 6/6 mục đạt.
