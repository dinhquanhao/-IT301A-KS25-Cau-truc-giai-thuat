# PHÂN TÍCH LỖI — FUTA Bus Lines

## 1. Cây chia và các lần trộn của mã cũ
Ký hiệu mã chuyến kèm giá (nghìn đồng).

```text
[101:250,108:290,102:310,103:250,110:275,105:290]
├── [101:250,108:290,102:310]
│   ├── [101:250]
│   └── [108:290,102:310]
│       ├── [108:290]
│       └── [102:310]
└── [103:250,110:275,105:290]
    ├── [103:250]
    └── [110:275,105:290]
        ├── [110:275]
        └── [105:290]
```

Các lần trộn theo thứ tự thực thi (mã chuyến viết tắt bỏ FT):

| Lần | So sánh và nối đuôi | Kết quả |
|---|---|---|
| 1 | 290 < 310: lấy 108; nối 102 | 108, 102 |
| 2 | 250 < 290: lấy 101; nối 108, 102 | 101, 108, 102 |
| 3 | 275 < 290: lấy 110; nối 105 | 110, 105 |
| 4 | 250 < 275: lấy 103; nối 110, 105 | 103, 110, 105 |
| 5 | 250 < 250 sai: lấy 103; 250 < 275 đúng: lấy 101; 290 < 275 sai: lấy 110; 290 < 290 sai: lấy 105; nối 108, 102 | 103, 101, 110, 105, 108, 102 |

## 2. FT103 đứng trước FT101 ở đâu?
Ở lần trộn cuối, phép so sánh `250 < 250` trả False. Nhánh else lấy FT103 bên phải trước FT101 bên trái. Tương tự FT105 đứng trước FT108 dù cùng giá 290.

## 3. Tính ổn định
Sắp xếp ổn định giữ nguyên thứ tự tương đối của các phần tử có khóa bằng nhau. Tại bước chọn phần tử trong vòng trộn, phải ưu tiên bên trái khi bằng nhau vì nửa trái xuất hiện trước nửa phải trong list ban đầu. Dấu `<` ưu tiên bên phải khi bằng nhau; sửa thành `<=`. Kết hợp với trường hợp cơ sở và các lần trộn ổn định ở mọi cấp, toàn bộ thuật toán ổn định.

## 4. Vì sao mọi giá khác nhau không lộ lỗi?
Khi không có khóa bằng nhau, `<` và `<=` cho cùng kết quả. Lỗi ổn định không xuất hiện. Tuy nhiên lỗi k âm vẫn tồn tại độc lập với giá.

## 5. Lát cắt với k âm
Mã cũ tạo ranked theo thứ tự FT103, FT101, FT110, FT105, FT108, FT102. Với k=-1, ranked[:-1] chứa năm tuple đầu, bỏ FT102; danh sách mã trả về là ['FT103', 'FT101', 'FT110', 'FT105', 'FT108']. Với k=0, ranked[:0] là []. Thêm `if k <= 0: return []` ở đầu cheapest để xử lý mọi k không dương và tránh sắp xếp thừa.

## 6. Nếu dùng sorted
`sorted(trips, key=lambda t: t[1])` là phép sắp xếp ổn định của Python, trả list mới. Do đầu vào đã theo giờ tăng dần, các chuyến cùng giá vẫn theo giờ. Thứ tự mã sẽ là FT101, FT103, FT110, FT108, FT105, FT102. Chỉ nêu để phân tích, không sử dụng trong mã sửa.

## 7. Độ phức tạp
Với n chuyến và k > 0, Merge sort mất O(n log n) thời gian (khóa giá truy cập O(1)); lấy mã mất O(min(k,n)). Tổng thời gian O(n log n) với n >= 2. Bộ nhớ phụ đỉnh O(n) cho các list chia/trộn và kết quả, cộng ngăn xếp O(log n), tổng O(n). Với k <= 0, trả ngay trong O(1) thời gian và bộ nhớ. Nếu k nhỏ, có thể duyệt một lần, duy trì heap kích thước k theo cặp (giá, chỉ số ban đầu), rồi sắp thứ tự k phần tử được chọn. Thời gian O(n log k + k log k) với k >= 2, bộ nhớ O(k); chỉ số bảo đảm thứ tự khi bằng giá.

## 8. Bốn bộ dữ liệu thử
Các tuple theo dạng (giờ, giá, mã). Kết quả thật được chạy trực tiếp bằng Python.

| Dữ liệu | k | Mong đợi | Thực tế |
|---|---:|---|---|
| [('05:00',300,'A'),('06:00',200,'B')] | 0 | [] | [] |
| [('05:00',300,'A'),('06:00',200,'B')] | 10 | ['B','A'] | ['B','A'] |
| [] | 3 | [] | [] |
| [('05:00',250,'A'),('06:00',250,'B'),('07:00',250,'C')] | 3 | ['A','B','C'] | ['A','B','C'] |

Bộ kiểm thử tự xây dựng gồm bốn trường hợp trên và kịch bản chính (bao gồm k âm, kiểm tra đầu vào không đổi). Chưa có bộ test gốc của đề để đối chiếu trực tiếp.
