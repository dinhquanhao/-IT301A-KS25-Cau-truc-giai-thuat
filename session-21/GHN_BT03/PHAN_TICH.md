# PHÂN TÍCH LỖI — GHN: Tra cứu khách hàng VIP

## 1. Chạy tay mã cũ với số lớn hơn mọi số VIP

Danh sách đã được xếp tăng dần:

| Vị trí | Số điện thoại |
|---:|---|
| 0 | 0901112233 |
| 1 | 0912345678 |
| 2 | 0938765432 |
| 3 | 0977001122 |

Gọi `find_phone(vip, "0988888888")` với mã cũ: `lo = 0`, `hi = len(phones) = 4`.

| Vòng | lo | hi | mid | So sánh / kết quả |
|---|---:|---:|---:|---|
| 1 | 0 | 4 | 2 | 0938765432 < 0988888888; lo = 3 |
| 2 | 3 | 4 | 3 | 0977001122 < 0988888888; lo = 4 |
| 3 | 4 | 4 | 4 | phones[4] không tồn tại; IndexError |

Lỗi phát sinh ở dòng `if phones[mid] == phone:` (dòng 7 của đoạn mã đề bài).
Nguyên nhân gốc là dòng `hi = len(phones)` (dòng 4): chỉ số cuối hợp lệ
là `len(phones) - 1`, tức 3, chứ không phải 4.

Trong các câu hỏi soát lỗi Lesson 03, câu 1 được đề bài nêu:
“lo, hi, mid còn nằm trong 0 đến len(a) - 1 không?” có đáp án **không**.
Ngay từ lúc khởi tạo, hi = 4 đã nằm ngoài [0, 3]; ngay vòng 1 điều này
đã sai. Đến vòng 3, mid = 4 và việc truy cập mảng mới thực sự gây lỗi.
Hai câu hỏi còn lại không được chép trong đề, nên không giả định nguyên văn.
Xét thêm việc thu hẹp khoảng tìm kiếm, mã vẫn tăng lo hoặc giảm hi đúng hướng;
vấn đề nằm ở biên khởi tạo, không phải các phép cập nhật.

Khi tìm số có trong list, thuật toán gặp đúng phần tử và trả về mid trước
khi chạm đến chỉ số 4. Với danh sách VIP trên, số ở vị trí 0 hoặc 1 được
tìm trong nửa trái, vị trí 2 ngay vòng đầu, vị trí 3 ở vòng thứ hai.
Tuy nhiên, việc tìm đúng vị trí 0 không có nghĩa là đơn tương ứng được ưu tiên.

**Sửa:** `hi = len(phones) - 1`.

## 2. Chạy tay với list rỗng

Gọi `find_phone([], "0901112233")` với mã cũ.

| Vòng | lo | hi | mid | Kết quả |
|---|---:|---:|---:|---|
| 1 | 0 | 0 | 0 | lo <= hi đúng, truy cập phones[0] gây IndexError |

List rỗng không có bất kỳ chỉ số hợp lệ nào. Sau khi sửa, hi = -1,
lo = 0 nên điều kiện lo <= hi sai ngay từ đầu, vòng lặp không chạy và
hàm trả None mà không truy cập list. Khi đó mọi đơn đều không được ưu tiên.

## 3. Chạy kịch bản khi chỉ sửa lỗi khởi tạo

Kết quả thực tế khi chỉ thay hi, giữ nguyên điều kiện if cũ:

```text
Đơn ưu tiên: ['GH10052', 'GH10088']
Tra 0999999999: None
Ngày chưa có khách VIP: []
```

Đơn GH10021 (số 0901112233) bị thiếu.
Dòng gây lỗi là `if find_phone(vip_phones, phone):` trong priority_orders
(dòng 20 của đoạn mã đề bài).

Khi tra 0901112233, find_phone trả chỉ số 0. Python đánh giá cả 0 và None
là falsy (sai trong điều kiện if). Vì vậy, mã cũ bỏ qua khách VIP ở đầu list
dù đã tìm thấy. Các chỉ số dương được đánh giá là True.

Điều kiện đúng:

```python
if find_phone(vip_phones, phone) is not None:
    result.append(code)
```

Điều kiện này phân biệt rõ 0 (tìm thấy) với None (không tìm thấy).
Không dùng `if find_phone(...) >= 0`: khi không tìm thấy, kết quả là None,
và phép so sánh None >= 0 trong Python 3 gây TypeError.

## 4. Độ phức tạp

Gọi m là số đơn hàng, n là số VIP. Danh sách VIP đã được sắp xếp sẵn;
số điện thoại có độ dài cố định 10 chữ số nên coi mỗi phép so sánh là O(1).

- find_phone: thời gian xấu nhất O(log n) với n >= 2, bộ nhớ phụ O(1).
- priority_orders: duyệt m đơn, tìm nhị phân một lần cho mỗi đơn.
  Thời gian xấu nhất O(m log n) với n >= 2; dạng bao quát cả n = 0 là
  O(m (1 + log(n + 1))). Khi list VIP rỗng, thời gian là O(m).
- Tìm tuần tự mỗi đơn: O(mn) với n >= 1; O(m(n + 1)) nếu tính cả list rỗng.
- Bộ nhớ phụ của priority_orders ngoài danh sách kết quả là O(1).
  Danh sách kết quả chứa k mã đơn nên sử dụng O(k), k <= m.

Hàm duyệt orders theo thứ tự ban đầu và chỉ append đơn hợp lệ,
không sắp xếp lại đơn hay thay đổi danh sách đầu vào.

## 5. Kiểm thử biên

Dùng VIP = ["0901112233", "0912345678", "0938765432", "0977001122"].
Với mỗi ca, gọi find_phone và priority_orders([("GH_TEST", phone)], phones).
Riêng ca rỗng dùng phones = [].

| Ca | Danh sách | Số cần tra | find_phone mong đợi | find_phone thực tế | Danh sách ưu tiên mong đợi | Thực tế | Đánh giá |
|---|---|---|---|---|---|---|---|
| Rỗng | [] | 0901112233 | None | None | [] | [] | PASS |
| Nhỏ hơn mọi VIP | VIP | 0800000000 | None | None | [] | [] | PASS |
| Lớn hơn mọi VIP | VIP | 0988888888 | None | None | [] | [] | PASS |
| Vị trí 0 | VIP | 0901112233 | 0 | 0 | ['GH_TEST'] | ['GH_TEST'] | PASS |
| Vị trí cuối | VIP | 0977001122 | 3 | 3 | ['GH_TEST'] | ['GH_TEST'] | PASS |

Các kết quả thực tế trên được lấy bằng cách chạy hai hàm đã sửa với
Python. Tệp test_tra_khach_hang.py có năm hàm kiểm thử tự viết theo đề.
Tất cả năm hàm đã được gọi trực tiếp, các assert đều thành công.
Bộ kiểm thử gốc không được cung cấp; môi trường không cài pytest và
không tìm được gói để cài. Do đó chưa xác nhận được lệnh pytest -q;
khi có pytest, chạy lệnh đó trong thư mục bài làm.

## 6. Kết quả chương trình đã sửa

Chạy `python tra_khach_hang.py`, kết quả thực tế:

```text
Đơn ưu tiên: ['GH10021', 'GH10052', 'GH10088']
Tra 0999999999: None
Ngày chưa có khách VIP: []
```

Giữ nguyên tên hàm, tham số và đoạn chạy thử của đề.
Không dùng toán tử kiểm tra thành viên in, index() hay bisect để tìm kiếm.
Chỉ sửa hai dòng logic trong mã nguồn.
