# PHÂN TÍCH LỖI — GHN: Gom đơn theo tuyến

## 1. Chạy tay mã cũ khi tìm TD-11 (giới hạn 5 vòng)

Danh sách tuyến đã sắp xếp tăng dần:

| Chỉ số | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Mã tuyến | BT-02 | Q1-01 | Q1-07 | Q3-02 | TD-05 | TD-11 |

Khởi tạo lo = 0, hi = 5. Mỗi vòng tính mid = (lo + hi) // 2.
Độ dài đoạn tìm kiếm là L = hi - lo + 1 khi lo <= hi.

| Vòng | lo | hi | mid | routes[mid] | Quyết định của mã cũ | lo, hi sau cập nhật | Độ dài trước → sau |
|---:|---:|---:|---:|---|---|---|---|
| 1 | 0 | 5 | 2 | Q1-07 | Nhỏ hơn TD-11, lo = mid | 2, 5 | 6 → 4 |
| 2 | 2 | 5 | 3 | Q3-02 | Nhỏ hơn TD-11, lo = mid | 3, 5 | 4 → 3 |
| 3 | 3 | 5 | 4 | TD-05 | Nhỏ hơn TD-11, lo = mid | 4, 5 | 3 → 2 |
| 4 | 4 | 5 | 4 | TD-05 | Nhỏ hơn TD-11, lo = mid | 4, 5 | 2 → 2 |
| 5 | 4 | 5 | 4 | TD-05 | Nhỏ hơn TD-11, lo = mid | 4, 5 | 2 → 2 |

Từ vòng 4, đoạn [4, 5] không đổi. mid = 4 và lo = 4 lặp lại mãi.
Điều kiện while vẫn đúng, nên hàm treo và không trả kết quả.
Bảng trên cũng được đối chiếu bằng mô phỏng có giới hạn 5 vòng,
không chạy mã lỗi vô hạn.

## 2. Câu hỏi soát lỗi và nguyên nhân

Câu hỏi 3 của Lesson 03: “Đoạn có ngắn đi ít nhất một phần tử sau mỗi vòng không?”
Đáp án là **không**, từ vòng 4. Không có IndexError vì các chỉ số vẫn hợp lệ,
nhưng đoạn tìm kiếm không tiến triển.

Dòng gây lỗi thứ nhất ở dòng 10 của mã đề bài:

```python
lo = mid
```

Khi còn hai phần tử, mid = lo. Gán lại lo = mid khiến lo không đổi.
Vì routes[mid] đã được kiểm tra và nhỏ hơn mã cần tìm, phải loại bỏ mid:

```python
lo = mid + 1
```

## 3. Chỉ sửa lo, chạy tay tìm AA-00

Giữ nguyên hi = mid; chỉ thay lo = mid bằng lo = mid + 1.
Mã AA-00 nhỏ hơn tất cả các mã trong danh sách, nên mọi lần so sánh
đều đi vào nhánh cập nhật hi.

| Vòng | lo | hi | mid | routes[mid] | Quyết định | lo, hi sau cập nhật | Độ dài trước → sau |
|---:|---:|---:|---:|---|---|---|---|
| 1 | 0 | 5 | 2 | Q1-07 | Lớn hơn AA-00, hi = mid | 0, 2 | 6 → 3 |
| 2 | 0 | 2 | 1 | Q1-01 | Lớn hơn AA-00, hi = mid | 0, 1 | 3 → 2 |
| 3 | 0 | 1 | 0 | BT-02 | Lớn hơn AA-00, hi = mid | 0, 0 | 2 → 1 |
| 4 | 0 | 0 | 0 | BT-02 | Lớn hơn AA-00, hi = mid | 0, 0 | 1 → 1 |
| 5 | 0 | 0 | 0 | BT-02 | Lớn hơn AA-00, hi = mid | 0, 0 | 1 → 1 |

Hàm vẫn **không dừng**. Từ vòng 4, lo = hi = mid = 0,
đoạn dài 1 cứ lặp lại dù đã xác định BT-02 không phải AA-00.
Mô phỏng giới hạn 5 vòng cho kết quả đúng như bảng.

Dòng lỗi thứ hai là dòng 12 của mã đề bài:

```python
hi = mid
```

Cần đổi thành `hi = mid - 1` để loại bỏ mid.
Sau khi cả hai dòng được sửa, AA-00 kết thúc với lo = 0, hi = -1
và hàm trả None.

## 4. Vì sao ba tuyến đầu không bị treo?

Trong mã cũ, khi tìm thấy mã tại mid, hàm trả về ngay,
không thực hiện hai nhánh cập nhật sai nữa.

- Q1-07: tìm thấy ở mid = 2 ngay vòng 1, trả 2.
- BT-02: các mid lần lượt là 2, 1, 0.
  Sau các lần hi = 2 rồi hi = 1, tình cờ tìm thấy ở mid = 0 và trả 0.
- Q1-01: các mid lần lượt là 2, 1. Tìm thấy ở vòng 2, trả 1.

Do đó, chỉ kiểm thử các tuyến tìm được tình cờ không đủ để phát hiện
lỗi không thu hẹp đoạn. Cần kiểm thử đầu, cuối, đoạn hai phần tử,
đoạn một phần tử và mã không có.

## 5. Chứng minh hàm sau khi sửa luôn dừng

Trước mỗi lần lặp, lo <= hi và mid nằm giữa lo và hi.
Do routes đã sắp xếp, nếu còn mã cần tìm thì nó nằm trong [lo, hi].

Nếu routes[mid] bằng route thì hàm return mid và kết thúc.

Nếu routes[mid] nhỏ hơn route, tất cả các phần tử từ lo cũ đến mid
đều nhỏ hơn route. Vì vậy, cập nhật lo = mid + 1 không bỏ sót mã cần tìm.
Độ dài mới là hi - mid. So với độ dài cũ hi - lo_cũ + 1,
đoạn giảm mid - lo_cũ + 1 phần tử, ít nhất 1.

Nếu routes[mid] lớn hơn route, tất cả các phần tử từ mid đến hi cũ
đều lớn hơn route. Vì vậy, cập nhật hi = mid - 1 cũng không bỏ sót.
Độ dài mới là mid - lo. So với độ dài cũ hi_cũ - lo + 1,
đoạn giảm hi_cũ - mid + 1 phần tử, ít nhất 1.

Độ dài đoạn ban đầu hữu hạn và không âm, mỗi vòng không tìm thấy
đều giảm ít nhất 1. Do đó, cuối cùng hoặc tìm được mã, hoặc độ dài bằng 0
(lo > hi) và vòng while kết thúc để trả None.
List rỗng có lo = 0, hi = -1 ngay ban đầu nên trả None mà không lặp.

## 6. List 500 tuyến: tối đa bao nhiêu vòng?

Mỗi vòng chưa tìm thấy chỉ giữ lại nhiều nhất floor(L/2) phần tử.
Với 500 tuyến, dãy độ dài lớn nhất còn lại qua các vòng là:

| Số vòng đã hoàn thành | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Độ dài tối đa | 500 | 250 | 125 | 62 | 31 | 15 | 7 | 3 | 1 | 0 |

Vì 2^8 = 256 <= 500 < 512 = 2^9, số vòng tối đa
là floor(log2(500)) + 1 = **9 vòng**.
Đây là số vòng xét mid, không tính lần kiểm tra điều kiện while cuối.

## 7. Độ phức tạp

Gọi n là số mã tuyến, coi mỗi phép so sánh mã là O(1)
với độ dài mã tuyến hữu hạn, cố định theo nghiệp vụ.

- Tốt nhất: O(1), khi mã cần tìm nằm ở mid đầu tiên hoặc list rỗng.
- Trung bình (với vị trí tìm kiếm thông thường): O(log n).
- Xấu nhất: O(log n) với n >= 2 (dạng bao quát: O(1 + log(n + 1))).
- Bộ nhớ phụ: O(1), vì dùng một số biến lo, hi, mid,
  không tạo list mới và không sử dụng đệ quy.

## 8. Sáu bộ dữ liệu thử và kết quả thực tế

R là danh sách 6 tuyến trong mục 1. Các kết quả thực tế sau
được lấy trực tiếp khi gọi find_route đã sửa bằng Python.

| Bộ | Danh sách | Mã cần tìm (theo thứ tự) | Mong đợi | Thực tế | Đánh giá |
|---:|---|---|---|---|---|
| 1. Rỗng | [] | Q1-07 | None | None | PASS |
| 2. Một tuyến | ["Q1-07"] | Q1-01; Q3-02; Q1-07 | None; None; 0 | None; None; 0 | PASS |
| 3. Hai tuyến | ["BT-02", "Q1-07"] | BT-02; Q1-07 | 0; 1 | 0; 1 | PASS |
| 4. Tuyến đầu | R | BT-02 | 0 | 0 | PASS |
| 5. Tuyến cuối | R | TD-11 | 5 | 5 | PASS |
| 6. Mã không có | R | Q2-04; AA-00; ZZ-99 | None; None; None | None; None; None | PASS |

Tổng 11 lượt tra trong sáu bộ dữ liệu đều khớp kết quả mong đợi.
Tệp test_gom_tuyen.py chứa 4 hàm kiểm thử tự viết, bao phủ sáu bộ
dữ liệu trên và bổ sung các vị trí ở giữa list.
Cả 4 hàm test đã được gọi trực tiếp với giới hạn thời gian 5 giây;
mọi assert đều đạt và quá trình không bị treo.

Không có tệp kiểm thử gốc trong dữ liệu được cung cấp.
Môi trường hiện tại không cài pytest (lệnh pytest -q báo command not found),
nên chưa xác nhận được kết quả bằng pytest. Khi có pytest, chạy
`pytest -q` trong thư mục bài làm để chạy bốn test này.

## 9. Kết quả chạy chương trình đã sửa

Chạy `python gom_tuyen.py`, kết quả thực tế:

```text
Tuyến Q1-07 -> 2
Tuyến BT-02 -> 0
Tuyến Q1-01 -> 1
Tuyến TD-11 -> 5
Tuyến Q2-04 -> None
Tuyến AA-00 -> None
```

Chỉ sửa hai dòng cập nhật biên trong find_route; giữ nguyên tên hàm,
tham số và đoạn chạy thử. Không dùng toán tử thành viên in, index()
hay bisect để tìm tuyến.
