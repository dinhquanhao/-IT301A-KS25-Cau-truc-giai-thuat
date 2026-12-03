# Phân tích lỗi `shift_cost` và `queue_cost`

## 1. Các tham chiếu phải dịch trên `["A", "B", "C", "D", "E", "F"]` (n = 6)

```
pop(0):      [A B C D E F]  ->  [B C D E F]
              x <- <- <- <- <-          B, C, D, E, F dồn trái: 5 tham chiếu dịch

pop(5):      [A B C D E F]  ->  [A B C D E]
                          x             không phần tử nào sau F: 0 tham chiếu dịch

insert(0,x): [A B C D E F]  ->  [x A B C D E F]
                x -> -> -> -> -> ->     A..F đều dịch phải: 6 tham chiếu dịch

insert(6,x): [A B C D E F]  ->  [A B C D E F x]
                                        x thêm cuối: 0 tham chiếu dịch
```

So với công thức trong mã hiện tại:

| Thao tác | Thực tế | Mã cũ | Công thức mã cũ |
|----------|---------|-------|-----------------|
| `pop(0)` | 5 | 6 | `n - i` (thừa 1) |
| `pop(5)` | 0 | 1 | `n - i` (thừa 1) |
| `insert(0, x)` | 6 | 5 | `n - i - 1` (thiếu 1) |
| `insert(6, x)` | 0 | -1 | `n - i - 1` (thiếu 1) |

Công thức đúng: `pop(i)` dịch `n - i - 1`; `insert(i, x)` dịch `n - i`. Mã cũ đã đổi chỗ hai công thức (lệch 1 theo hai hướng ngược nhau).

## 2. `pop(-1)`

Mã cũ không đổi chỉ số âm, áp thẳng `n - i = 6 - (-1) = 7`. Chỉ số -1 phải được đổi thành `-1 + n = 5` trước khi áp công thức, rồi tính `n - i - 1 = 6 - 5 - 1 = 0` (lấy phần tử cuối không phải dịch gì). Ngoài ra `insert(-2, x)` cũng phải đổi thành `-2 + 6 = 4`, ra `6 - 4 = 2`.

## 3. `insert(99, x)` ra số âm

Mã cũ kẹp `i` về `n = 6` rồi áp công thức sai `n - i - 1 = 6 - 6 - 1 = -1`. Với công thức đúng `n - i`, kẹp `i = 6` cho `6 - 6 = 0`. Quy trình đúng: đổi chỉ số âm (cộng n), kẹp về khoảng 0 đến n, rồi mới áp `n - i`.

## 4. `queue_cost` lớn gần gấp đôi

Mã cũ tính `k * shift_cost("pop", n, 0)` = `k * n`: coi mỗi lần `pop(0)` đều dịch bằng nhau, trong khi hàng ngắn đi một người sau mỗi lần (và công thức pop còn thừa 1).

Lần thứ t (đếm từ 0) dịch `n - t - 1` tham chiếu, nên:

```
tổng = Σ_{t=0}^{k-1} (n - t - 1) = k(n - 1) - k(k - 1)/2
```

Khi k = n: `n(n - 1) - n(n - 1)/2 = n(n - 1)/2`.

Với n = 200.000: `200000 × 199999 / 2 = 19.999.900.000`. Mã cũ cho `n² = 40.000.000.000`, gấp gần đúng 2 lần.

Kiểm tra n = 5, k = 3: `3×4 - 3×2/2 = 12 - 3 = 9`.

## 5. Hai cách phục vụ hàng 200.000 người

| Cách | Tổng số tham chiếu dịch | Big-O |
|------|-------------------------|-------|
| `pop(0)` k = n lần | 19.999.900.000 | O(n²) |
| Đảo hàng một lần rồi `pop()` | khoảng 200.000 (đảo hoán đổi 100.000 cặp, mỗi cặp ghi hai tham chiếu); mỗi `pop()` dịch 0 | O(n) |

Đảo hàng một lần rồi `pop()` giảm chi phí khoảng 100.000 lần với n = 200.000. (Con số đảo là cách đếm ghi tham chiếu, không phải "dịch" theo nghĩa của Lesson 03; điểm chính là bậc O(n) so với O(n²).)

## 6. Bốn bộ dữ liệu thử

| # | Dữ liệu | Thao tác | Kết quả mong đợi |
|---|---------|----------|------------------|
| 1 | list rỗng, n = 0 | `insert` i = 0; `pop` i = 0; `queue_cost(0, 5)` | `0`; `ValueError("chỉ số không hợp lệ")`; `0` |
| 2 | n = 6, chỉ số -n | `pop` i = -6 | `5` (tương đương `pop(0)`) |
| 3 | n = 6, chỉ số rất âm | `insert` i = -99 | `6` (kẹp về 0, dịch cả 6) |
| 4 | n = 5, k lớn hơn n | `queue_cost(5, 10)` | `10` (chỉ phục vụ 5 người: 4+3+2+1+0) |
