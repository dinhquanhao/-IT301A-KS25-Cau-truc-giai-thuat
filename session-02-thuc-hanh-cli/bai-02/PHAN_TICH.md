# PHÂN TÍCH LỖI – Báo cáo doanh thu (Session 01 – Ex 02)

## 1. total_revenue: các dòng lệnh và số lần chạy với n đơn

| Dòng lệnh | Số lần chạy |
|---|---|
| `total = 0` | 1 |
| `total += order["amount"]` | n |
| `return total, steps` | 1 |

Tổng số bước: **n + 2**.

Mã hiện tại chỉ đếm được dòng `return` (1 bước), vì `steps += 1` nằm ngoài vòng lặp. Dòng khởi tạo `total = 0` và các lượt `total += ...` đều không được đếm.

## 2. Vị trí của `steps += 1`

Đặt ngoài vòng lặp thì lệnh này chỉ chạy **1 lần** dù n là 10 hay 1.000. Phải đặt:

- `steps = 1` ngay lúc khởi tạo (ứng với dòng `total = 0`);
- `steps += 1` **bên trong thân vòng lặp** (ứng với dòng `total += ...`, chạy n lần);
- `steps += 1` ngay trước `return`.

## 3. count_big_orders: số bước f(n, k)

- Dòng `if` chạy **n** lần (ở mọi lượt, dù điều kiện đúng hay sai).
- Dòng `count += 1` chạy **k** lần, với k là số đơn lớn.
- Cộng thêm 1 bước `count = 0` và 1 bước `return`.

**f(n, k) = 1 + n + k + 2 − 1 = n + k + 2**

Mã hiện tại không đếm dòng `if` nên số bước chỉ tăng theo k.

## 4. Với n = 1.000

- **Nhỏ nhất:** k = 0, tức toàn đơn nhỏ → 1.000 + 0 + 2 = **1.002 bước**.
- **Lớn nhất:** k = n, tức toàn đơn lớn → 1.000 + 1.000 + 2 = **2.002 bước**.

Số bước phụ thuộc vào dữ liệu, nên khi ghi số bước ta lấy trường hợp xấu nhất (2.002 bước, tức 2n + 2).

## 5. Đơn đúng 500.000đ

Đề định nghĩa đơn lớn là đơn có giá trị **từ 500.000đ trở lên**, nên đơn 500.000đ **là** đơn lớn. Điều kiện sai là:

```python
if order["amount"] > threshold:     # sai: bỏ sót đơn bằng threshold
```

Sửa thành:

```python
if order["amount"] >= threshold:    # đúng
```

## 6. Rút gọn Big-O

- `O(n + 2)` → **O(n)**
- `O(2n + 2)` → **O(n)**

Big-O chỉ giữ số hạng tăng nhanh nhất và bỏ hệ số, bỏ hằng số. Hai hàm có số bước khác nhau (n + 2 và 2n + 2) nhưng cùng tăng **tuyến tính** theo n, nên cùng là O(n).

## 7. Từ 1.000 lên 10.000 đơn

Số bước của `total_revenue` đi từ 1.002 lên 10.002, tức tăng khoảng **10 lần**, đúng với O(n): dữ liệu tăng 10 lần thì thời gian chạy tăng khoảng 10 lần.

## 8. Kết quả sau khi sửa

```
Tổng doanh thu: (2519000, 7)
Đơn từ 500.000đ: (3, 10)
1.000 đơn, tổng doanh thu: 1002 bước
1.000 đơn nhỏ, đếm đơn lớn: 1002 bước
1.000 đơn lớn, đếm đơn lớn: 2002 bước
Big-O: {'total_revenue': 'O(n)', 'count_big_orders': 'O(n)'}
```
