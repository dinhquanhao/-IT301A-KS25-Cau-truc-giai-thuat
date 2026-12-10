# Bài 04 — VnExpress Back Forward CLI

## 1. Thiết kế dữ liệu

- `current`: mã bài đang đọc, ban đầu `A100`.
- `back`: `deque(maxlen=5)`, đầu trái là bài cũ nhất, đầu phải là bài gần nhất.
- `forward`: list làm stack, đỉnh ở cuối list.
- `check_code(text)`: chuẩn hóa bằng `strip().upper()`, kiểm tra mã theo hàm có sẵn.
- Nghiệp vụ trả về dữ liệu hoặc ném `ValueError`; chỉ `main.py` thực hiện nhập/xuất.

## 2. Input/Output

| Chức năng | Input | Output bình thường | Lỗi / trường hợp đặc biệt |
|---|---|---|---|
| 1. Xem bài | `1` | `Đang đọc: A100` (hoặc mã hiện tại) | Không đổi dữ liệu |
| 2. Mở bài | `2`, mã bài (vd `a201`) | `Đang đọc: A201` | `Lỗi: Mã bài phải có dạng A và 3 chữ số`; `Lỗi: Bạn đang đọc bài A201` nếu trùng. Mở thành công xóa forward, khi back đầy tự bỏ bài cũ nhất. |
| 3. Quay lại | `3` | `Đang đọc: <mã>` | `Lỗi: Không có bài để quay lại` |
| 4. Tiến tới | `4` | `Đang đọc: <mã>` | `Lỗi: Không có bài để tiến tới` |
| 5. Xem lịch sử | `5`, rồi `1` (back) hoặc `2` (forward) | Các mã ngăn cách bằng `, `, gần nhất trước | `(trống)` nếu rỗng; `Lựa chọn không hợp lệ.` nếu sai menu phụ. Không thay đổi dữ liệu. |
| 6. Thoát | `6` | `Cảm ơn bạn đã đọc VnExpress!` | Kết thúc vòng lặp |
| Menu chính sai | vd `x`, `0`, `7`, rỗng | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

Lỗi nghiệp vụ không thay đổi `current`, `back`, `forward`. Mã chữ thường hoặc có khoảng trắng ở hai đầu được chuẩn hóa trước khi kiểm tra.

## 3. Luồng xử lý (mã giả)

```text
Khởi tạo Reader(current=A100, back=deque(maxlen=5), forward=[])
Lặp:
    In menu, đọc lựa chọn
    1: in current
    2: đọc mã, gọi visit, in mã trả về
    3: gọi go_back, in mã trả về
    4: gọi go_forward, in mã trả về
    5: đọc hướng, kiểm tra lựa chọn, in history hoặc (trống)
    6: in lời cảm ơn, thoát
    Khác: in lỗi lựa chọn chính
    Nếu ValueError: in "Lỗi: " + thông báo; quay lại menu
```

- `visit`: chuẩn hóa và kiểm tra mã; nếu trùng thì báo lỗi; append current vào back; clear forward; cập nhật current.
- `go_back`: nếu back rỗng báo lỗi; append current vào forward; pop back và gán current.
- `go_forward`: nếu forward rỗng báo lỗi; append current vào back; pop forward và gán current.
- `history`: tạo list mới từ `reversed(back)` hoặc `reversed(forward)`; không pop hay đảo tại chỗ.

## 4. Sơ đồ trạng thái sau các thao tác mẫu

Quy ước: bên phải là đỉnh, tức bài sẽ tới trước. `[]` là rỗng.

| Bước | Thao tác | current | back (cũ → mới) | forward (đáy → đỉnh) |
|---|---|---|---|---|
| 0 | Khởi tạo | A100 | [] | [] |
| 1 | Quay lại (lỗi) | A100 | [] | [] |
| 2 | Mở a201 | A201 | [A100] | [] |
| 3 | Mở A202 | A202 | [A100, A201] | [] |
| 4 | Mở A202 (lỗi) | A202 | [A100, A201] | [] |
| 5 | Mở B12 (lỗi) | A202 | [A100, A201] | [] |
| 6 | Quay lại | A201 | [A100] | [A202] |
| 7 | Quay lại | A100 | [] | [A202, A201] |
| 8 | Xem tiến tới | A100 | [] | [A202, A201] |
| 9 | Tiến tới | A201 | [A100] | [A202] |
| 10 | Mở A305 | A305 | [A100, A201] | [] |
| 11 | Tiến tới (lỗi) | A305 | [A100, A201] | [] |
| 12 | Xem quay lại | A305 | [A100, A201] | [] |
| 13 | Mở A306 | A306 | [A100, A201, A305] | [] |
| 14 | Mở A307 | A307 | [A100, A201, A305, A306] | [] |
| 15 | Mở A308 | A308 | [A100, A201, A305, A306, A307] | [] |
| 16 | Mở A309 | A309 | [A201, A305, A306, A307, A308] | [] |
| 17 | Xem quay lại | A309 | [A201, A305, A306, A307, A308] | [] |
| 18 | Xem tiến tới | A309 | [A201, A305, A306, A307, A308] | [] |
| 19 | Menu phụ sai | A309 | [A201, A305, A306, A307, A308] | [] |
| 20 | Menu chính sai | A309 | [A201, A305, A306, A307, A308] | [] |
| 21 | Thoát | A309 | [A201, A305, A306, A307, A308] | [] |

Tại bước 7: `back: [] | current: A100 | forward: [A202, A201 ← đỉnh]`.
Kết quả xem tiến tới: `A201, A202`.

Tại bước 16:

```text
Bài bị loại: A100
back: [A201 | A305 | A306 | A307 | A308 ← đỉnh]
current: A309
forward: []
```

Kết quả xem quay lại: `A308, A307, A306, A305, A201`.

## 5. Big-O và lựa chọn deque

Gọi b là số bài trong back, f là số bài trong forward, m là độ dài chuỗi nhập.

| Thao tác | Thời gian | Ghi chú |
|---|---|---|
| `list.pop(0)` | O(n) | Phải dịch các phần tử còn lại; nếu xóa nhầm cuối list sẽ mất bài gần nhất. |
| `deque.append`, `deque.pop` | O(1) | Append khi đầy tự bỏ đầu trái, không dịch cả danh sách. |
| `forward.append` | O(1) khấu hao | List có thể cấp phát lại đôi lúc. |
| `forward.pop()` | O(1) thông thường / khấu hao | Lấy ở cuối. |
| `forward.clear()` | O(f) | Xóa tham chiếu tới các phần tử. |
| `check_code` | O(m) | Chuẩn hóa chuỗi nhập. |
| `visit` | O(m + f + 1) | Kiểm tra mã, append, clear. |
| `go_back`, `go_forward` | O(1) khấu hao | Thao tác ở cuối. |
| `history(back)` / `history(forward)` | O(b) / O(f) | Tạo list mới theo thứ tự ngược; bộ nhớ phụ tương ứng. |
| Xem current | O(1) | Mã hợp lệ có độ dài cố định. |

Với giới hạn 5, b ≤ 5 và f ≤ 5 trong luồng điều hướng hợp lệ bắt đầu từ Reader mới. Vì vậy bộ nhớ trạng thái O(1) với giới hạn cố định. Nếu tổng quát giới hạn K, bộ nhớ là O(K). Không dùng list.pop(0) dù giới hạn nhỏ, vì deque thể hiện đúng ý đồ giới hạn lịch sử và tránh quản lý loại bỏ thủ công.

## 6. Kiểm thử bẫy dữ liệu

1. Mở A201, A202, quay lại A201, mở A305: forward rỗng.
2. Mở liên tiếp A201 đến A208: back chỉ gồm A203–A207; quay lại được đúng 5 lần.
3. Quay lại hai lần rồi tiến tới: thứ tự LIFO đúng.
4. Gọi history nhiều lần, so sánh current/back/forward trước và sau: không đổi; sửa list kết quả không ảnh hưởng Reader.
5. Thử mã sai, mã thường, mã trùng, lịch sử rỗng và menu sai: báo đúng lỗi, CLI vẫn tiếp tục.
