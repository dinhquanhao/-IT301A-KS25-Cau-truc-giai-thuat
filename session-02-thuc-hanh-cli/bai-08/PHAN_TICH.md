# PHÂN TÍCH LỖI – Phân trang lịch sử đơn (Session 01 – Ex 08)

## 1. Số trang

Với 7 đơn, 3 đơn mỗi trang: `7 // 3 = 2`. Phép chia nguyên bỏ phần dư nên trang cuối thiếu đơn (chỉ có DH8001) bị mất, ứng dụng báo 2 trang thay vì 3.

Công thức làm tròn lên chỉ dùng số nguyên:

```python
(n_orders + size - 1) // size
```

| n_orders | Tính | Kết quả |
|---|---|---|
| 6 | (6 + 2) // 3 | 2 |
| 7 | (7 + 2) // 3 | 3 |
| 0 | (0 + 2) // 3 | 0 |

## 2. Vị trí bắt đầu của trang 1

Mã hiện tại: `start = page * size` → với trang 1, `start = 1 * 3 = 3`. Đơn mới nhất nằm ở vị trí **0** trong `newest_first`, nên bị bỏ qua 3 đơn đầu (DH8007, DH8006, DH8005) và trang 1 bắt đầu từ DH8004.

Trang tính từ 1 nên số đơn đã đi qua là `(page - 1) * size`. Sửa thành:

```python
start = (page - 1) * size
```

## 3. Trang 0

Với `page = 0`, `start = 0 * 3 = 0`, lát cắt `newest_first[0:3]` trả về ba đơn mới nhất. Phải kiểm tra điều kiện **trước** khi lấy đơn:

```python
if page < 1 or page > total_pages(len(orders), size):
    return []
```

Điều kiện này cũng xử lý trang âm và trang vượt quá số trang (trang 4).

## 4. Bộ nhớ của lát cắt `orders[::-1]`

Với khách có 50.000 đơn, `orders[::-1]` tạo thêm **50.000 phần tử** (list mới chứa toàn bộ tham chiếu), dù trang chỉ cần 3 đơn. Bộ nhớ phụ của `get_page` hiện tại là **O(n)**.

## 5. Viết lại get_page chỉ tạo size phần tử

`orders` xếp từ cũ đến mới nên đơn mới nhất của trang `page` nằm ở vị trí:

```
first = n - 1 - (page - 1) * size
```

Các đơn của trang nằm từ `first` lùi dần đến `last = max(first - size + 1, 0)` (trang cuối có thể thiếu đơn). Duyệt `for i in range(first, last - 1, -1)` và append `orders[i]`, không dùng lát cắt đảo ngược, `reverse()`, `reversed()` hay bản sao cả danh sách, và không sửa `orders`.

**Chạy tay trang 2 (n = 7, size = 3):**

- `total_pages(7, 3) = 3`, trang 2 hợp lệ.
- `first = 7 - 1 - (2 - 1) * 3 = 3` → `orders[3] = DH8004`
- `last = max(3 - 3 + 1, 0) = 1` → `orders[1] = DH8002`
- Duyệt i = 3, 2, 1 → `['DH8004', 'DH8003', 'DH8002']`

**Trang 3:** `first = 7 - 1 - 6 = 0`, `last = max(-2, 0) = 0` → `['DH8001']`.

## 6. Bảng so sánh get_page

| | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Trước khi sửa | O(n) (tạo bản sao đảo ngược cả danh sách) | O(n) |
| Sau khi sửa | O(size) | O(size) |

Sau khi sửa, chi phí chỉ phụ thuộc kích thước trang, không phụ thuộc số đơn của khách.

## 7. Kết quả sau khi sửa

```
Số trang (3 đơn mỗi trang): 3
Trang 1: ['DH8007', 'DH8006', 'DH8005']
Trang 2: ['DH8004', 'DH8003', 'DH8002']
Trang 3: ['DH8001']
Trang 0: []
Trang 4: []
Số trang của 6 đơn: 2 | của 0 đơn: 0
```
