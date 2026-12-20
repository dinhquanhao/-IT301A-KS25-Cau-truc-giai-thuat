# BT4 — Sửa bộ đếm phép so sánh (Lazada)

## 1. Phân tích lỗi

Theo đặc tả, chỉ đếm các phép so sánh giữa hai giá trị dữ liệu; không đếm điều kiện kiểm tra chỉ số hoặc cờ. Một phép so sánh phải được đếm dù kết quả là đúng hay sai.

| Hàm | Vị trí bộ đếm cũ | Thực tế đang đếm | Cách sửa |
|---|---|---|---|
| `selection_sort_dem` | Sau vòng `for j`, trong vòng `for i` | Số lượt vòng ngoài (và số lần thực hiện lệnh hoán đổi, kể cả tự hoán đổi) | Đưa `dem += 1` vào vòng trong, ngay trước `if a[j] < a[min_index]`. |
| `bubble_sort_dem` | Trong khối `if a[j] > a[j + 1]` | Số lần đổi chỗ | Đưa bộ đếm ngay trước câu `if` để cả trường hợp không đổi chỗ cũng được tính. |
| `insertion_sort_dem` | Trong thân `while j >= 0 and a[j] > key` | Số lần dịch phần tử sang phải | Tách điều kiện thành `while j >= 0` và `if a[j] > key`; tăng bộ đếm ngay trước `if`, nếu sai thì `break`. |

Selection với 5 phần tử luôn đi qua 4 lượt vòng ngoài nên mã cũ luôn trả 4. Bubble và Insertion trên list đã xếp không cần đổi chỗ hoặc dịch phần tử nào, nên mã cũ trả 0; chúng vẫn cần so sánh để xác nhận thứ tự.

## 2. Chạy tay Selection sort trên list đã xếp

Dữ liệu: `[12, 18, 25, 31, 40]`. Chỉ số bắt đầu từ 0. Không tìm được phần tử nhỏ hơn ở bất kỳ lượt nào, nhưng vòng trong vẫn chạy đầy đủ.

| Lượt | i | Các chỉ số j | Số so sánh thật | Số tăng bộ đếm cũ |
|---:|---:|---|---:|---:|
| 1 | 0 | 1, 2, 3, 4 | 4 | 1 |
| 2 | 1 | 2, 3, 4 | 3 | 1 |
| 3 | 2 | 3, 4 | 2 | 1 |
| 4 | 3 | 4 | 1 | 1 |
| **Tổng** | | | **10** | **4** |

Với n phần tử, tổng số phép so sánh là (n−1) + (n−2) + … + 1 = n(n−1)/2, không phụ thuộc thứ tự dữ liệu.

## 3. Chạy tay Bubble sort trên list gần xếp xong

Dữ liệu ban đầu: `[12, 25, 18, 31, 40]`.

| Lượt | j | Cặp được so | Kết quả điều kiện trái > phải | Đổi chỗ? |
|---:|---:|---|---|---|
| 1 | 0 | 12 và 25 | Sai | Không |
| 1 | 1 | 25 và 18 | Đúng | Có |
| 1 | 2 | 25 và 31 | Sai | Không |
| 1 | 3 | 31 và 40 | Sai | Không |
| 2 | 0 | 12 và 18 | Sai | Không |
| 2 | 1 | 18 và 25 | Sai | Không |
| 2 | 2 | 25 và 31 | Sai | Không |

- Sau lượt 1, list là `[12, 18, 25, 31, 40]`, cờ `swapped = True`, nên chạy tiếp.
- Lượt 2 có 3 phép so sánh nhưng không đổi chỗ, cờ `swapped = False`, nên dừng sớm.
- Tổng phép so sánh thật: 4 + 3 = **7**.
- Mã cũ chỉ đếm lần đổi chỗ 25 và 18, trả **1**.

## 4. Chạy tay Insertion sort trên list gần xếp xong

Dữ liệu ban đầu: `[12, 25, 18, 31, 40]`.

| i | key | Diễn biến vòng dịch | Lý do dừng | So sánh thật | Mã cũ |
|---:|---:|---|---|---:|---:|
| 1 | 25 | 12 > 25: sai, không dịch | `a[j] > key` sai tại j = 0 | 1 | 0 |
| 2 | 18 | 25 > 18: đúng, dịch 25; 12 > 18: sai | `a[j] > key` sai tại j = 0 | 2 | 1 |
| 3 | 31 | 25 > 31: sai, không dịch | `a[j] > key` sai tại j = 2 | 1 | 0 |
| 4 | 40 | 31 > 40: sai, không dịch | `a[j] > key` sai tại j = 3 | 1 | 0 |
| **Tổng** | | | | **5** | **1** |

Sau i = 2, list trở thành `[12, 18, 25, 31, 40]`.

Cả bốn lượt trên đều dừng do phép so sánh dữ liệu cho kết quả sai. Mã cũ không tăng đếm tại các lần so sánh này vì không vào thân vòng `while`.

Vòng dịch có hai lối ra:

- `j < 0`: hết các phần tử bên trái, không có phép so sánh dữ liệu mới; không tăng `dem`.
- `j >= 0` nhưng `a[j] > key` sai: đã thực hiện một phép so sánh dữ liệu; phải tăng `dem` trước khi dừng.

Mã sửa kiểm tra riêng `j >= 0`, đếm ngay trước phép so dữ liệu và dùng `break` khi phép so sai; không truy cập phần tử có chỉ số âm trong vòng dịch.

## 5. Vì sao xếp ngược che giấu lỗi?

Với dữ liệu giảm dần nghiêm ngặt (không có giá trị trùng):

- Bubble sort: mọi phép so sánh trong các lượt đều cho kết quả đúng và dẫn đến đổi chỗ. Số lần đổi chỗ tình cờ bằng số lần so sánh: 4 + 3 + 2 + 1 = **10**.
- Insertion sort: mọi phép so sánh đều dẫn đến dịch phần tử; vòng dịch mỗi lượt kết thúc vì j = −1. Python không thực hiện phép so dữ liệu sau khi điều kiện `j >= 0` sai. Số dịch bằng số so sánh: 1 + 2 + 3 + 4 = **10**.
- Selection sort cũ vẫn đếm 4 lượt ngoài, không phải 10. Vì vậy chỉ Bubble và Insertion tình cờ khớp kết quả đúng, không phải cả ba thuật toán.

Chỉ kiểm thử list xếp ngược không đủ để phát hiện lỗi bộ đếm của Bubble và Insertion.

## 6. Bảng kết quả sau khi sửa và lựa chọn thuật toán

| Dữ liệu | Selection | Bubble | Insertion | Lựa chọn theo số phép so sánh |
|---|---:|---:|---:|---|
| Đã xếp | 10 | 4 | 4 | Bubble hoặc Insertion (đồng hạng). |
| Gần xếp xong | 10 | 7 | 5 | Insertion. |
| Xáo trộn | 10 | 9 | 8 | Insertion với bộ dữ liệu mẫu. |
| Xếp ngược | 10 | 10 | 10 | Đồng hạng về phép so; có thể chọn Selection nếu ưu tiên ít hoán đổi. |

Selection luôn có độ phức tạp so sánh O(n²). Bubble có cờ dừng sớm và Insertion đều có best case O(n), worst case O(n²). Với n ≥ 1, số so sánh ở best case của Bubble/Insertion là n−1; trường hợp giảm dần nghiêm ngặt là n(n−1)/2. List rỗng trả 0.

Lựa chọn trong bảng dựa trên số so sánh cụ thể của bốn list mẫu, không khẳng định thời gian chạy thực tế của Insertion luôn tốt nhất trên mọi list xáo trộn. Selection có tối đa n−1 lần thực hiện hoán đổi ở bản này, ít thao tác ghi dữ liệu hơn trong trường hợp giảm dần; Bubble và Insertion ổn định với điều kiện so sánh nghiêm ngặt, Selection thông thường không ổn định. Cần cân nhắc thêm chi phí ghi, độ ổn định và dữ liệu thực tế.

## 7. Nếu đếm cả điều kiện j >= 0

Giả sử chỉ mở rộng phép đo của Insertion sort để đếm cả từng lần đánh giá điều kiện `j >= 0`, không đếm các điều kiện vòng lặp khác. Gọi C là số so sánh dữ liệu đúng theo đặc tả và t là số lượt chèn kết thúc vì j = −1.

- Mỗi lần so sánh dữ liệu tương ứng với một lần kiểm tra `j >= 0` cho kết quả đúng.
- Mỗi lượt kết thúc vì j = −1 có thêm một lần kiểm tra `j >= 0` cho kết quả sai.
- Tổng số kiểm tra chỉ số: C + t. Tổng số đếm mới: **2C + t**.

| Dữ liệu mẫu | C | t | Số kiểm tra j >= 0 | Tổng mới |
|---|---:|---:|---:|---:|
| Đã xếp | 4 | 0 | 4 | 8 |
| Gần xếp xong | 5 | 0 | 5 | 10 |
| Xáo trộn | 8 | 1 | 9 | 17 |
| Xếp ngược | 10 | 4 | 14 | 24 |

Khi n ≥ 1:

- Đã xếp: C = n−1, t = 0, tổng mới = 2(n−1), vẫn O(n); tăng gấp đôi n thì số đếm xấp xỉ gấp 2 lần khi n lớn.
- Xếp ngược: C = n(n−1)/2, t = n−1, tổng mới = n²−1, vẫn O(n²); tăng gấp đôi n thì số đếm xấp xỉ gấp 4 lần khi n lớn.
- Selection và Bubble không có điều kiện `j >= 0` như vòng dịch Insertion, nên số đếm hai hàm này không đổi nếu chỉ mở rộng phép đo đúng điều kiện đó.

Như vậy hệ số và số đếm cụ thể thay đổi, nhưng quy luật tăng trưởng tiệm cận không thay đổi. Các tỷ lệ 2 và 4 chỉ là xấp xỉ, không phải bằng đúng với mọi n. Code nộp vẫn chỉ đếm phép so sánh dữ liệu theo đề bài.

## 8. Bốn bộ dữ liệu kiểm thử biên

| Bộ dữ liệu đầu vào | Selection | Bubble | Insertion | Kết quả sắp xếp |
|---|---:|---:|---:|---|
| `[]` | 0 | 0 | 0 | `[]` |
| `[42]` | 0 | 0 | 0 | `[42]` |
| `list(range(1, 101))` | 4950 | 99 | 99 | Từ 1 đến 100 tăng dần |
| `list(range(100, 0, -1))` | 4950 | 4950 | 4950 | Từ 1 đến 100 tăng dần |

Với n = 100, n(n−1)/2 = 100 × 99 / 2 = 4950 và n−1 = 99.

## 9. Kiểm thử

Chạy từ thư mục bài làm:

```bash
python dem_so_sanh.py
pytest -q
```

Bộ test đi kèm kiểm tra bốn dữ liệu mẫu, bốn trường hợp biên, phần tử trùng, số âm, việc sắp xếp tại chỗ, bảng Console và đối chiếu bộ đếm thực tế khi so sánh phần tử. Đây là 5 test tự xây dựng từ đặc tả vì chưa có bộ test gốc trong đề được cung cấp.
