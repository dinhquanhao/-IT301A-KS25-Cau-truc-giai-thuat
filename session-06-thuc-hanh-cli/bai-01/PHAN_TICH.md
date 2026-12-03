# Phân tích lỗi `FareTable`

## 1. `last()` gọi `get` với chỉ số nào?

Với bảng 4 mức, `last()` gọi `get(self.size())` = `get(4)`. Theo đặc tả, chỉ số hợp lệ là 0 đến size() − 1 = 3, nên 4 **không hợp lệ**. Đây là lỗi dùng độ dài làm chỉ số phần tử cuối.

Sửa: `return self.get(self.size() - 1)`.

## 2. Lỗi trong `_check`

Điều kiện cũ `i < 0 or i > self.size()` cho qua các chỉ số 0 đến size() (bao gồm cả size()). Theo đặc tả chỉ 0 đến size() − 1 hợp lệ, nên **chỉ số i = size() bị cho qua sai**.

Vì `_check` cho qua i = size(), lệnh `self._data[i]` mới là nơi gặp chỉ số ngoài phạm vi và Python tự ném `IndexError: list index out of range`, không phải thông báo của đặc tả.

Sửa: `i < 0 or i >= self.size()`.

## 3. `set(1, 11000)` của mã cũ

`set` dùng `self._data.insert(i, value)` nên chèn thêm thay vì thay.

- Trước: `_data = [12000, 10000, 9000, 8000]`, `size() = 4`
- Sau: `_data = [12000, 11000, 10000, 9000, 8000]`, `size() = 5`

Thao tác gây ra: `insert`. Nó dịch n − i = 4 − 1 = 3 tham chiếu sang phải, độ phức tạp O(n − i), tức O(n).

Sửa: `self._data[i] = value` (gán thay tại chỗ).

## 4. Chi phí Big-O sau khi sửa

| Thao tác | Big-O |
|----------|-------|
| `get`    | O(1)  |
| `set`    | O(1)  |
| `size`   | O(1)  |
| `last`   | O(1)  |

## 5. Vì sao không đọc thẳng `table._data[-1]`

- `_data` là chi tiết triển khai; mã bên ngoài chỉ nên dựa vào đặc tả (`last()`).
- Nếu sau này đổi cấu trúc lưu trữ (ví dụ tuple, mảng khác, tải từ máy chủ), mọi nơi đọc `_data` đều hỏng.
- `_data[-1]` bỏ qua kiểm tra và thông báo lỗi của đặc tả (ví dụ bảng rỗng sẽ báo lỗi list thay vì lỗi đúng đặc tả).
- Một lỗi hay một thay đổi trong lớp sẽ không còn được kiểm soát tại một chỗ, mà lan ra mọi màn hình.

## 6. Bốn bộ dữ liệu thử

| # | Dữ liệu | Thao tác | Kết quả mong đợi |
|---|---------|----------|------------------|
| 1 | `FareTable([5000])` | `last()`, `size()` | `5000`, `1` |
| 2 | `FareTable([12000, 10000, 9000, 8000])` | `get(4)` | `IndexError("Chỉ số ngoài phạm vi bảng giá")` |
| 3 | `FareTable([12000, 10000, 9000, 8000])` | `get(-1)` | `IndexError("Chỉ số ngoài phạm vi bảng giá")` |
| 4 | `FareTable([12000, 10000, 9000, 8000])` | `set(3, 7000)` | `_data = [12000, 10000, 9000, 7000]`, `size() = 4`, `last() = 7000` |
