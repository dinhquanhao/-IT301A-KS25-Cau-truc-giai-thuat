# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | [Sinh viên tạo link chia sẻ cuộc trò chuyện hiện tại và điền] | Hỗ trợ triển khai FR-01–FR-11, test, rà soát mã, đo thử và soạn tài liệu |

**Lưu ý phạm vi AI:** Bản SRS và starter-kit ghi AI-0 cho FR-01–FR-04. Bản triển khai này được AI hỗ trợ cả nhóm A; không được khai báo là sinh viên tự viết không dùng AI. Nếu giảng viên chưa có thay đổi cho phép dùng AI ở nhóm A, cần tự thực hiện lại nhóm A theo quy định trước khi nộp. Không có link chia sẻ thực tế được tạo tự động trong môi trường này.

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | Ba phiên có kwh lần lượt 2, 3, 4 → 9; [] → 0 | Đúng tổng của mọi phiên, O(n) |
| ai_bo_phien_xong | Sửa bằng bo_phien_xong; không dùng bản cũ | Hai phiên xong liên tiếp A, B, sau đó phiên đang sạc C → bản cũ còn B, C; bản sửa chỉ còn C, đầu vào giữ A, B, C | Xóa trong khi duyệt gây bỏ sót và sửa đầu vào; bản sửa O(n) |
| ai_dem_luot | Giữ có điều kiện (dữ liệu nhỏ) | ['B','A','B','C','A'] → [('B',2),('A',2),('C',1)] | Kết quả đúng thứ tự xuất hiện đầu tiên, nhưng O(n²); không phù hợp dữ liệu lớn; không dùng dict/set để tối ưu trái C-03 |

Ba hàm ai_* gốc được giữ nguyên theo starter-kit.

## 3. Mã AI viết sai hoặc chưa đủ và cách phát hiện

Bản AI có sẵn dùng `for phien in ds_phien:` kết hợp `ds_phien.remove(phien)` ngay trong vòng lặp. Khi xóa phần tử đầu, phần tử thứ hai dịch sang vị trí đầu; bộ lặp tiếp tục ở vị trí thứ hai và bỏ qua phần tử vừa dịch. Thử nghiệm dưới đây làm lộ lỗi:

```python
from ai_thong_ke import ai_bo_phien_xong, bo_phien_xong

a = {"bien_so": "51K-111.11", "kwh": 2, "trang_thai": "xong"}
b = {"bien_so": "51K-222.22", "kwh": 3, "trang_thai": "xong"}
c = {"bien_so": "51K-333.33", "kwh": 4, "trang_thai": "dang_sac"}
ds = [a, b, c]
ban_thu = ds.copy()
assert ai_bo_phien_xong(ban_thu) == [b, c]  # Sai yêu cầu; xác nhận lỗi
assert ban_thu == [b, c]                 # Bản cũ sửa list đầu vào
assert bo_phien_xong(ds) == [c]
assert ds == [a, b, c]
assert bo_phien_xong(ds) is not ds
```

Bản sửa: `return [phien for phien in ds_phien if phien["trang_thai"] != "xong"]`.

Các trường hợp biên đã kiểm tra thêm: hàng chờ rỗng, xóa node cuối/duy nhất, thêm lại sau khi lấy hết, redo sau thao tác mới thành công hoặc thất bại; pin 19 và 20, pin sai, trùng biển số, giới hạn 3 xe ưu tiên, deque 5 phần tử, các mốc 10/30 kWh và bảng giá tùy chỉnh. 20 test pytest đạt trong môi trường ChatGPT. Số đo hiệu năng tham khảo không thay thế phép đo trên máy sinh viên.

## 4. Lỗi tài liệu đầu vào

File ZIP ban đầu không giải nén được `test_cua_toi.py`. AI đã khôi phục file này theo FR-04, không thể xác nhận nguyên văn template ban đầu.
