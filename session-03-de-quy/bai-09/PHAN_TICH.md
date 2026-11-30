# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ghi đơn mới | Chọn `1` (`str`), số thứ tự món `1..5` (`str`), số ly `1..20` (`str`) | `Đã ghi TCH<xxxx>: <ly> ly <tên món>.` | - Món ngoài `1..5` hoặc ko phải số: `Lỗi: Món phải là số từ 1 đến 5`<br>- Số ly ngoài `1..20` hoặc ko phải số nguyên: `Lỗi: Số ly phải là số nguyên từ 1 đến 20`<br>*(Lỗi thì sổ giữ nguyên)* |
| 2. Báo cáo cuối ca | Chọn `2` (`str`) | `Tổng: <a> ly, <b> món.`<br>`Bán chạy nhất: <món> (<k> ly).`<br>`3 đơn gần nhất: <mã1>, <mã2>, <mã3>` | - Sổ rỗng: `Ca này chưa có đơn nào.`<br>- `top = 0`: `recent = []`; `top > n`: lấy hết `n` đơn (mới nhất trước)<br>- Món bằng số ly: lấy món xuất hiện trước trong sổ; ko làm đổi sổ gốc |
| 3. Tra cứu đơn | Chọn `3` (`str`), mã đơn (`str`, ko phân biệt hoa thường) | `<MÃ>: <số ly> ly <tên món>.` | - Ko tìm thấy mã: `Không tìm thấy đơn.` |
| 4. Đo so sánh bản cũ và bản mới | Chọn `4` (`str`) | Bảng gồm `n` (5000, 10000, 20000), `bản cũ (ms)` và `bản mới (ms)` kèm tỉ lệ `(x...)` so với n trước | Ko có input phụ, ko crash. |
| 5. Thoát | Chọn `5` (`str`) | `Đã chốt ca. Hẹn gặp lại!` và thoát vòng lặp | - |
| Menu chính nhập sai | Chuỗi bất kỳ khác `1`..`5` (`str`) | - | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại. |

## 2. Các đoạn của report_slow

| Đoạn | Việc làm | Thao tác list | Số bước theo n, d | Big-O |
|---|---|---|---|---|
| Đoạn 1 (dòng 27-30) | Gom danh sách các món khác nhau `drinks` | `not in drinks` + nối list `drinks = drinks + [order[1]]` trong vòng lặp | Kiểm tra `in` tối đa $d$ lần trên mỗi đơn; tạo list mới khi thêm | $O(n \cdot d)$ |
| Đoạn 2 (dòng 31-38) | Với mỗi món trong `drinks`, quét lại toàn bộ `orders` để tính tổng ly và tìm `best` | Duyệt lồng 2 vòng lặp `for drink in drinks: for order in orders:` | $d \times n$ phép lặp | $O(n \cdot d)$ |
| Đoạn 3 (dòng 39-41) | Tính tổng số ly `total` | Duyệt 1 vòng lặp `orders` | $n$ phép cộng | $O(n)$ |
| Đoạn 4 (dòng 42-46) | Lấy `top` mã đơn gần nhất (mới nhất trước) | `recent.insert(0, order[0])` trong vòng lặp `n` lần, rồi `pop()` | `insert(0, ...)` dời toàn bộ phần tử sang phải: $1 + 2 + \dots + n = \frac{n(n+1)}{2}$ | $O(n^2)$ |

**Đoạn làm bản cũ chậm nhất khi $n$ lớn**: **Đoạn 4** (`recent.insert(0, order[0])`) vì tốn $O(n^2)$ bước do mỗi lần chèn vào đầu list phải dịch chuyển toàn bộ các phần tử hiện có. Khi $n$ tăng gấp đôi (ví dụ từ 10.000 lên 20.000), thời gian đoạn này tăng ~4 lần.

## 3. Thiết kế report_fast

Vì đề ràng buộc `report_fast` ko đc dùng `dict`, `set`, `{`, `insert(0, ...)`, `pop(0)`, hay nối list `+` trong vòng lặp:
- **Thay Đoạn 1 + Đoạn 2 + Đoạn 3 thành 1 vòng lặp duy nhất**: Dùng 2 list song song `drinks = []` và `cups_by_drink = []`. Khi duyệt mỗi đơn `(code, drink, cups)`:
  - Cộng `total += cups`.
  - Tìm `drink` trong `drinks`: nếu đã có ở vị trí `idx` thì cộng `cups_by_drink[idx] += cups`; nếu chưa có thì `append` vào cả 2 list.
  - Sau vòng lặp, duyệt `drinks` 1 lần với điều kiện `>` (ko phải `>=`) để tìm món bán nhiều ly nhất, đảm bảo nếu bằng số ly thì giữ món xuất hiện trước (giống hệt `report_slow`).
- **Thay Đoạn 4**: Thay vì `insert(0, ...)` $n$ lần, chỉ cần dùng list slicing lấy `top` phần tử cuối rồi đảo ngược: `orders[-top:][::-1]` (nếu `top > 0 and orders`, ngược lại `[]`). Cách này chỉ tốn $O(\min(n, \text{top}))$ thay vì $O(n^2)$.

## 4. Big-O và số đo

| Bản | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| report_slow | $O(n^2 + n \cdot d)$ (chủ đạo là $O(n^2)$ do `insert(0)`) | $O(n + d)$ (vì `recent` chứa tới $n$ mã trước khi `pop()`) |
| report_fast | $O(n \cdot d + \min(n, \text{top}))$ (với $d$ nhỏ như 5–30 món thì tuyến tính theo $n$, $O(n)$) | $O(d + \min(n, \text{top}))$ |

Phiên bản Python, máy đo: Python 3.11.9 (Windows)

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 5.000 | 13.6 | 4.8 |
| 10.000 | 33.9 (x2.5) | 12.4 (x2.6) |
| 20.000 | 122.7 (x3.6) | 12.9 (x1.0) |

*(Với 200.000 đơn, `report_fast` chạy dưới 2 giây, đạt kiểm tra tự động.)*

## Nghiên cứu mở rộng

Cách đo thời gian đáng tin:
- Dùng `time.perf_counter()` vì đây là đồng hồ có độ phân giải cao nhất để đo khoảng thời gian ngắn (tính cả thời gian ngủ nếu có, ko bị ảnh hưởng khi chỉnh giờ hệ thống).
- Dùng `timeit.repeat(repeat=5, number=10)` để chạy hàm nhiều lần trong mỗi đợt (`number=10`) giúp giảm sai số do độ phân giải đồng hồ, đồng thời tạm tắt Garbage Collector (`gc`) trong lúc đo để kết quả ổn định hơn.
- Thường lấy **giá trị nhỏ nhất (`min`)** hoặc **trung vị (`median`)** thay vì đo 1 lần hay lấy trung bình (`mean`): giá trị nhỏ nhất phản ánh tốc độ thực tế của thuật toán khi ít bị tiến trình nền của hệ điều hành làm nhiễu nhất; trung vị giúp loại bỏ các lần đo bị vọt lên bất thường (outliers).

Kết quả chạy `nghien_cuu.py` trên 50.000 đơn:

| Cách đo | Nhỏ nhất | Lớn nhất | Trung vị |
|---|---|---|---|
| 20 lần perf_counter | 37.64 ms | 70.70 ms | 41.44 ms |
| timeit.repeat | 41.41 ms | 45.43 ms | 43.62 ms |

Giải thích: Các lần đo `perf_counter` riêng lẻ chênh nhau khá nhiều (từ 37.64 ms lên tới 70.70 ms) là do CPU phải chia sẻ tài nguyên cho các tiến trình nền khác của Windows (OS context switching), bộ nhớ đệm CPU (cache) chưa nóng ở lần đầu, và bộ dọn rác (Garbage Collector) của Python có thể chạy chen vào giữa phép đo. Trong khi đó `timeit.repeat(5, 10)` chạy 10 lần liên tiếp rồi chia trung bình nên biên độ dao động hẹp hơn nhiều (41.41 ms – 45.43 ms).

