# Bài 02 — Phúc Long Shift Sales CLI

## 1. Phân tích dữ liệu

- `menu`: dict mã món in hoa → tuple `(tên, giá đồng)`, giữ thứ tự thực đơn từ `make_menu()`.
- `sales`: dict mã món → tổng số ly đã bán trong ca, ban đầu `{}`. Không lưu từng giao dịch.
- Giá và số ly là số nguyên. Tiền hiển thị bằng `money()` với dấu chấm phân cách hàng nghìn.

## 2. Input/Output và các trường hợp biên

| Chức năng | Input | Output bình thường | Trường hợp biên |
|---|---|---|---|
| Xem thực đơn | Lựa chọn 1 | Mã, tên, giá từng món theo thứ tự | Không phụ thuộc sales; ca rỗng vẫn xem được |
| Bán món | Lựa chọn 2, mã, số ly dạng chuỗi | `sell` trả `(tên, tổng số ly)`; CLI in xác nhận | Mã chuẩn hóa bằng strip/upper; mã sai báo `Không có món <MÃ>`; số ly sai báo `Số ly phải từ 1 đến 20`; không thay đổi sales |
| Thống kê | Lựa chọn 3 | `shift_report` trả list dòng số ly, doanh thu và tổng | Ca rỗng chỉ trả `Tổng doanh thu: 0đ`; bỏ món chưa bán |
| Bán chạy | Lựa chọn 4 | `best_sellers` trả `(list tên, số ly cao nhất)` | Ca rỗng báo `Ca này chưa bán món nào`; đồng hạng lấy tất cả theo thứ tự menu |
| Thoát | Lựa chọn 5 | `Đã chốt ca. Tạm biệt!` | Kết thúc vòng lặp |

Lựa chọn ngoài 1–5 (kể cả chữ/rỗng) báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và trở lại menu. Số ly 0, 21, âm, số thập phân, chữ, chuỗi rỗng đều bị từ chối. Ca đông ghi 100.000 lượt mà không duyệt menu/list trong `sell`.

## 3. Luồng chương trình

```text
menu = make_menu(); sales = {}
Lặp:
    Hiện menu, đọc lựa chọn
    1: duyệt menu, in món
    2: đọc mã và số ly
       chuẩn hóa mã; kiểm tra mã tồn tại
       chuyển số ly thành int, kiểm tra 1 <= số ly <= 20
       sales[mã] = sales.get(mã, 0) + số ly
       in kết quả
    3: duyệt menu; nếu có bán, tính số ly * giá, cộng tổng
       in các dòng và tổng doanh thu
    4: nếu sales rỗng, báo lỗi
       tìm max(sales.values()); duyệt menu lấy tất cả món đạt max
    5: thông báo và thoát
    Khác: báo lựa chọn sai
    Nếu ValueError: in Lỗi: <thông báo> rồi tiếp tục
```

Hàm nghiệp vụ chỉ nhận tham số, trả dữ liệu hoặc ném `ValueError`. `main.py` chịu trách nhiệm nhập/xuất.

## 4. Chạy tay dict sales

Kịch bản màn hình mẫu và phần còn lại của kịch bản kiểm tra:

| Thao tác | sales sau thao tác | Kết quả |
|---|---|---|
| Bắt đầu | `{}` | Ca mới |
| Xem menu | `{}` | Không đổi |
| Món bán chạy | `{}` | Lỗi ca rỗng |
| Bán `td02`, 3 | `{'TD02': 3}` | Trà đào 3 ly |
| Bán `XX99`, 1 | `{'TD02': 3}` | Lỗi mã |
| Bán `CF03`, 25 | `{'TD02': 3}` | Lỗi số ly |
| Bán `CF03`, 3 | `{'TD02': 3, 'CF03': 3}` | Cà phê sữa 3 ly |
| Bán `TD02`, 1 | `{'TD02': 4, 'CF03': 3}` | Trà đào 4 ly |
| Thống kê | Không đổi | 200.000đ + 135.000đ = 335.000đ |
| Bán chạy | Không đổi | Trà đào (4 ly) |
| Chọn 9, rồi 5 | Không đổi | Báo lựa chọn sai, thoát |

Ví dụ đồng hạng: bán 2 ly TD02 trước, 2 ly TS01 sau. Kết quả vẫn là `(['Trà sữa Phúc Long', 'Trà đào'], 2)` theo menu.

## 5. Độ phức tạp

Gọi n là số lượt bán hợp lệ, m là số món trong menu, k là số món đã bán (k ≤ m).

| Công việc | Cũ: list lượt bán, đếm lồng nhau theo món | Mới: dict tổng số ly |
|---|---|---|
| Ghi một lượt | O(1) trung bình (append) | O(1) trung bình (tra cứu/cập nhật dict) |
| Ghi cả ca | O(n) | O(n) |
| Thống kê cuối ca | O(mn) nếu mỗi món quét list; O(n²) nếu quét lại list cho mỗi lượt | O(m) |
| Bán chạy | O(mn) nếu đếm lại rồi tìm max | O(k + m) = O(m) |
| Cả ca và một lần thống kê | O(n + mn) | O(n + m) |
| Bộ nhớ ghi bán | O(n) | O(k) |

Với thực đơn cố định 5 món, O(m) là hằng số theo n. Ngay cả nếu cách cũ đếm một lượt cuối ca bằng dict tạm (O(n)), cách mới vẫn tránh giữ O(n) dòng giao dịch và tránh duyệt lại toàn bộ giao dịch khi xem báo cáo. Độ phức tạp dict là trung bình; chi phí xử lý chuỗi phụ thuộc độ dài input.
