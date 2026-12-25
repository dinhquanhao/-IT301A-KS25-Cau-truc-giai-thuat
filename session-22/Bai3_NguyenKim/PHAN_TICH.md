# Bài 3 — Nguyễn Kim Price Filter CLI

## Input/Output và luồng

| Chức năng | Input | Output |
|---|---|---|
| Xem | Danh mục đã xếp | Các dòng đánh số từ 1, tổng số sản phẩm |
| Lọc khoảng | Hai giá nguyên hợp lệ | Lát cắt gồm cả hai đầu; khoảng ngược báo lỗi; khoảng rỗng có 0 sản phẩm |
| Lọc dưới | Giá p | Sản phẩm có giá < p |
| Lọc từ | Giá p | Sản phẩm có giá >= p |
| Gợi ý | Ngân sách b | Sản phẩm đắt nhất <= b và rẻ nhất > b; thiếu bên nào trả None, CLI in không có |
| Thêm | Giá, mã NK và 4 chữ số, tên 1–40 ký tự | Chèn theo giá và mã; trả vị trí từ 1; dữ liệu sai hoặc trùng mã báo lỗi, không sửa danh mục |
| Thoát | 5 | Tạm biệt |

Khởi tạo danh mục → in menu → đọc lựa chọn → gọi hàm nghiệp vụ → hiển thị kết quả hoặc bắt ValueError và in Lỗi → trở lại menu. Lựa chọn 5 kết thúc; menu lọc 4 quay lại.

## Mốc tìm kiếm

Gọi L(p) = bisect_left(catalog, (p,)). Python so tuple theo thứ tự từ trái sang phải; khi phần tử đầu bằng nhau, tuple ngắn hơn đứng trước tuple dài hơn. Vì vậy (p,) đứng trước mọi sản phẩm giá p.

- Khoảng [a,b]: catalog[L(a):L(b+1)].
- Dưới p: catalog[:L(p)].
- Từ p: catalog[L(p):].
- Ngân sách b: i=L(b+1), lấy i-1 nếu i>0 và i nếu i<len(catalog).

| Mốc | Vị trí 0-based |
|---|---:|
| 3.990.000 | 1 |
| 4.000.000 | 3 |
| 8.990.000 | 4 |
| 9.000.000 | 6 |

Giá nguyên nên mọi giá <= b đều < b+1. Mốc b+1 vẫn hợp lệ để tìm kiếm ngay cả khi b là giá tối đa. bisect_right(catalog, (b,)) không bao gồm nhóm giá b vì tuple (b,) vẫn nhỏ hơn mọi tuple sản phẩm giá b. Ví dụ khoảng 3.990.000–8.990.000 cho lát cắt [1:6], đủ 5 sản phẩm.

## Thêm sản phẩm và bẫy

Kiểm tra giá, chuẩn hóa mã, kiểm tra mã trùng toàn danh mục, kiểm tra tên. Tìm vị trí bisect_left(catalog, (price, code)), rồi insert. NK1009 giá 3.990.000 đứng sau NK1002 và NK1005 (vị trí 4 tính từ 1). Dữ liệu sai không thay đổi danh mục. Ngân sách thấp hơn mọi giá cho None ở bên vừa túi tiền; ngân sách cao hơn mọi giá cho None ở bên vượt; danh mục rỗng cho cả hai None. Khoảng ngược báo lỗi có giá định dạng; khoảng không có sản phẩm trả list rỗng.

## Độ phức tạp

Với n sản phẩm và k kết quả: tìm mốc O(log n), lát cắt O(k) thời gian và bộ nhớ; tổng lọc O(log n+k), gợi ý O(log n) thời gian và O(1) bộ nhớ. Không dùng vòng lặp trong lọc/gợi ý. Thêm: kiểm tra trùng mã O(n), tìm chỗ O(log n), insert dịch phần tử O(n), tổng O(n). Xem danh mục O(n). Kiểm tra danh mục lớn cần phân biệt chi phí tìm mốc với chi phí sao chép kết quả.

## Giả định

Không có mã khởi tạo chính thức, nên chữ ký hàm, kiểu trả về, lời nhắc nhập và thông báo thoát được tự thiết kế theo đề. Khi nhiều sản phẩm cùng giá, gợi ý lấy phần tử cuối nhóm vừa túi tiền và đầu nhóm vượt ngân sách theo thứ tự danh mục.
