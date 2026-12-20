# BT8 — Chọn thuật toán sắp xếp giá (Lazada)

## 1. Chạy tay hàm count_out_of_order của mã cũ

Dữ liệu: `[75, 99, 99, 129, 149]`, n = 5. Chỉ số hợp lệ là 0 đến 4. Mã cũ dùng `range(len(prices))`, nên k chạy từ 0 đến 4, trong khi điều kiện cũ là `prices[k] >= prices[k + 1]`.

| k | Cặp được so | Kết quả điều kiện >= | count sau bước |
|---:|---|---|---:|
| 0 | 75, 99 | Sai | 0 |
| 1 | 99, 99 | Đúng (đếm sai vì hai giá bằng nhau) | 1 |
| 2 | 99, 129 | Sai | 1 |
| 3 | 129, 149 | Sai | 1 |
| 4 | 149, prices[5] | Không thể so sánh | Lỗi IndexError |

Lỗi xảy ra tại **k = 4** vì chương trình cố truy cập `prices[5]`, nằm ngoài phạm vi. Hàm chưa trả về kết quả, chương trình dừng trước khi in dòng đầu tiên.

Với n phần tử, chỉ được duyệt n−1 cặp kề, từ k = 0 đến k = n−2. Sửa thành `range(len(prices) - 1)`. Với list rỗng hoặc một phần tử, vòng lặp tự động không chạy.

## 2. Nếu chỉ sửa phạm vi vòng lặp

Sau khi sửa phạm vi nhưng giữ nguyên điều kiện:

```python
if prices[k] >= prices[k + 1]:
```

List `[75, 99, 99, 129, 149]` đếm được **1 cặp lệch** tại k = 1 (99 và 99), mặc dù thực tế có 0 cặp lệch.

Hàm `choose_algorithm` nhận bad = 1:
- 1 không bằng n−1 = 4.
- 1 không bằng 0.
- 1 nhỏ hơn hoặc bằng 2.

Vì vậy kết quả sai là **Gần xếp xong: Insertion sort**.

Nguyên nhân: toán tử `>=` tính cả trường hợp hai giá bằng nhau. Theo đặc tả, sai thứ tự chỉ khi phần tử bên trái lớn hơn phần tử bên phải, nên phải dùng toán tử `>`.

## 3. Lỗi list một phần tử

Sau khi đã sửa lỗi phạm vi, với list `[120]`:

- `len(prices) = 1`.
- `bad = 0` vì không có cặp kề nào.
- `len(prices) - 1 = 0`.

Trong mã cũ, nhánh `if bad == len(prices) - 1` được xét trước. Vì 0 == 0, hàm trả về **Xếp ngược: đảo list**, dù list đã xếp.

Không cần viết trường hợp riêng cho list một phần tử. Chỉ cần kiểm tra **bad == 0 trước**, rồi mới kiểm tra bad == n−1, bad <= 2 và trường hợp còn lại. List rỗng và list một phần tử đều tự động được phân loại là đã xếp.

Nhánh xếp ngược phải được kiểm tra trước nhánh gần xếp xong, vì list giảm dần có hai hoặc ba phần tử cũng có thể chỉ có một hoặc hai cặp lệch.

## 4. Tổng số lỗi và dữ liệu nhỏ nhất làm lộ lỗi

Có **3 lỗi độc lập**.

| Lỗi | Dữ liệu nhỏ nhất | Biểu hiện | Cách sửa |
|---|---|---|---|
| Duyệt quá phạm vi | `[120]` | Tại k = 0, truy cập prices[1] gây IndexError. | Dùng range(len(prices) - 1). |
| Tính giá bằng nhau là lệch | `[99, 99]` | Sau khi sửa phạm vi, trả số cặp lệch là 1 thay vì 0. | Thay >= bằng >. |
| Sai thứ tự kiểm tra nhánh | `[120]` | Sau khi sửa phép đếm, bad = 0 = n−1 nên gợi ý đảo list. | Kiểm tra bad == 0 trước bad == n−1. |

Lỗi thứ nhất che khuất hai lỗi còn lại đối với các list không rỗng trong mã ban đầu. Dữ liệu nhỏ nhất cho lỗi thứ hai và thứ ba được xét khi đã sửa lỗi phạm vi để chương trình có thể chạy tới vị trí cần kiểm tra.

## 5. List xếp ngược và chi phí Bubble sort

Với n ≥ 2 phần tử giảm dần nghiêm ngặt, mọi cặp kề đều sai thứ tự nên số cặp lệch là **n−1**. Đối với n = 1 hoặc n = 0, số cặp lệch bằng 0 và ưu tiên phân loại đã xếp theo đặc tả.

Nếu tất cả các cặp đều giảm nghiêm ngặt, đảo list là đủ để có thứ tự tăng dần. Có thể dùng `prices.reverse()` để đảo tại chỗ, cần khoảng ⌊n/2⌋ lần đổi chỗ và thời gian O(n); không cần phép so sánh giá giữa các phần tử trong thao tác đảo.

Bubble sort trên list giảm dần nghiêm ngặt không thể dừng sớm trước khi hoàn thành các lượt cần thiết. Số phép so sánh là:

```
(n−1) + (n−2) + … + 1 = n(n−1)/2
```

Với n = 1.000:
- Đo cặp kề: 999 phép so sánh.
- Bubble sort: 1.000 × 999 / 2 = **499.500 phép so sánh**.
- Đảo list: 500 lần đổi chỗ, không so sánh giá; nếu tính cả bước phát hiện dữ liệu xếp ngược thì có 999 phép so sánh giá.

Đảo list sau khi phát hiện giảm nghiêm ngặt giúp tránh việc dùng Bubble sort O(n²) vô ích. List giảm không nghiêm ngặt có giá trùng không nhất thiết thỏa điều kiện mọi cặp đều lệch của bộ chọn này; không thay đổi quy tắc đề bài.

## 6. Chi phí đo trước và khi nào đáng dùng

`count_out_of_order` thực hiện đúng **max(n−1, 0)** phép so sánh giá, thời gian O(n), bộ nhớ phụ O(1), và không thay đổi list.

Insertion sort cần n−1 phép so sánh khi list đã xếp (n ≥ 1), thường chỉ cỡ n khi số nghịch thế ít, nhưng có thể cần tới n(n−1)/2 trong trường hợp xấu.

Ví dụ, nếu list chỉ có một cặp liền kề bị đảo và các phần tử còn lại đã xếp, Insertion sort thường tốn khoảng n phép so sánh. Nếu đo trước rồi mới chạy Insertion sort, tổng công việc so sánh lúc đó cũng cỡ 2n; độ phức tạp vẫn O(n), nhưng có thêm một lượt duyệt. Do đó, việc đo trước không mặc nhiên nhanh hơn chạy Insertion sort luôn trên một list vốn gần xếp xong.

Việc đo trước có lợi khi:
- Có thể phát hiện list đã xếp để bỏ qua bước sắp xếp.
- Có thể nhận diện list giảm nghiêm ngặt để đảo trực tiếp.
- Có thể tránh lựa chọn thuật toán chậm trên nhiều dữ liệu xáo trộn.

Tuy nhiên, số cặp kề sai thứ tự không phải số nghịch thế của toàn list, nên bộ chọn theo ngưỡng 1–2 chỉ là heuristic (quy tắc kinh nghiệm), không đảm bảo Insertion sort nhanh với mọi list. Python `sorted()` cũng có khả năng tận dụng các đoạn đã có thứ tự. Cần đo thời gian thực tế trên dữ liệu nghiệp vụ nếu muốn biết bước kiểm tra có đáng hay không. Trong bài này vẫn giữ nguyên quy tắc phân loại của đề.

## 7. Phản ví dụ: chỉ một cặp lệch nhưng nhiều phép so sánh

Xét list sáu phần tử: `[2, 3, 4, 5, 6, 1]`.

Các cặp kề:
- 2 ≤ 3, 3 ≤ 4, 4 ≤ 5, 5 ≤ 6: đúng thứ tự.
- 6 > 1: sai thứ tự.

Chỉ có **1 cặp kề lệch**, bộ chọn gợi ý Insertion sort. Khi chạy Insertion sort, đếm cả phép so làm vòng dịch dừng như Lesson 04:

| Lượt i | key | Các phần tử được so với key | Số so sánh |
|---:|---:|---|---:|
| 1 | 3 | 2 (sai) | 1 |
| 2 | 4 | 3 (sai) | 1 |
| 3 | 5 | 4 (sai) | 1 |
| 4 | 6 | 5 (sai) | 1 |
| 5 | 1 | 6, 5, 4, 3, 2 (đều đúng) | 5 |
| **Tổng** | | | **9** |

Ở lượt cuối, phần tử 1 phải được chuyển từ cuối list về đầu list, dịch cả năm phần tử còn lại. Kết quả: **9 phép so sánh**, thay vì 5 nếu list đã xếp. Khi tính cả bước đo trước, tổng là 5 + 9 = 14 phép so sánh.

Một phản ví dụ mạnh hơn là `[4, 5, 6, 1, 2, 3]`: cũng chỉ có một cặp kề lệch (6 > 1), nhưng Insertion sort thực hiện 1 + 1 + 3 + 4 + 4 = **13 phép so sánh** (đã kiểm tra bằng chương trình đếm). Với hai đoạn tăng dần, mọi giá của đoạn trước lớn hơn mọi giá của đoạn sau, số nghịch thế có thể cỡ n² dù chỉ có một cặp kề lệch. Do đó không thể suy ra độ phức tạp Insertion sort luôn O(n) chỉ từ số cặp kề lệch.

## 8. Sáu bộ dữ liệu thử và kết quả thực tế

Ký hiệu:
- A = Đã xếp: không cần xếp
- B = Xếp ngược: đảo list
- C = Gần xếp xong: Insertion sort
- D = Xáo trộn: sorted()

| Dữ liệu thử | Số cặp lệch mong đợi | Gợi ý mong đợi | Số cặp lệch thực tế | Gợi ý thực tế | Kết quả |
|---|---:|---|---:|---|---|
| `[]` | 0 | A | 0 | A | PASS |
| `[120]` | 0 | A | 0 | A | PASS |
| `[99, 99]` | 0 | A | 0 | A | PASS |
| `[129, 99]` | 1 | B | 1 | B | PASS |
| `[75, 99, 99, 129, 149]` | 0 | A | 0 | A | PASS |
| `[259, 99, 389, 149, 459, 129]` | 3 | D | 3 | D | PASS |

Kết quả thực tế khi chạy sáu dữ liệu này:

```text
[] -> 0 | Đã xếp: không cần xếp
[120] -> 0 | Đã xếp: không cần xếp
[99, 99] -> 0 | Đã xếp: không cần xếp
[129, 99] -> 1 | Xếp ngược: đảo list
[75, 99, 99, 129, 149] -> 0 | Đã xếp: không cần xếp
[259, 99, 389, 149, 459, 129] -> 3 | Xáo trộn: sorted()
```

## 9. Kiểm thử và kết luận

Chạy từ thư mục chứa mã nguồn:

```bash
python chon_cach_xep.py
pytest -q
```

Kết quả chạy đoạn demo giữ nguyên:

```text
[75, 99, 99, 129, 149] -> 0 | Đã xếp: không cần xếp
[75, 129, 99, 149, 199] -> 1 | Gần xếp xong: Insertion sort
[459, 389, 259, 149, 99] -> 4 | Xếp ngược: đảo list
[259, 99, 389, 149, 459, 129] -> 3 | Xáo trộn: sorted()
[120] -> 0 | Đã xếp: không cần xếp
[] -> 0 | Đã xếp: không cần xếp
```

Bộ kiểm thử đi kèm gồm 5 test tự xây dựng theo đặc tả vì đề được cung cấp không đính kèm bộ test gốc. Các test kiểm tra trường hợp biên, giá trùng, thứ tự ưu tiên, list không bị thay đổi, 1.093 list độ dài 0–6 tạo từ ba mức giá và kết quả Console. Đã chạy pytest thành công: **5 passed**.

Mã sửa giữ nguyên tên hàm, tham số, chuỗi gợi ý và toàn bộ đoạn chạy thử. Không bổ sung bước sắp xếp vào bộ chọn.
