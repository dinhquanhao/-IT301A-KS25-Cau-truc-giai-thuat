# Co.opmart | Bảng giá khuyến mãi cuối tuần

Chạy `python main.py` để dùng menu và `python kiem_tra.py` để kiểm tra trong thư mục đã giải nén. Chương trình dùng thư viện chuẩn Python 3.

## 1. Input và Output

`make_items()` tạo danh sách các cặp `(tên, giá)` theo thứ tự ngành hàng gửi. Tên là chuỗi, giá lưu bằng số nguyên đồng. Khi so tên, chương trình bỏ khoảng trắng hai đầu và dùng `casefold()`. Khi hiển thị, chương trình giữ cách viết hoa thường đã lưu.

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Trường hợp đặc biệt |
|---|---|---|---|
| 1. Xem bảng | Danh sách hiện tại | In từng dòng như `1. Sữa tươi 1L - 32000 đ` | Đồng giá thì so tên. Bảng rỗng không in dòng nào. Bảng một món vẫn được sao chép. |
| 2. Thêm | Tên và giá dạng chuỗi | Thêm cuối danh sách, in `Đã thêm Trứng gà 10 quả` | Từ chối tên trống, tên trùng hoặc giá sai. Số lượng giữ nguyên khi lỗi. |
| 3. Đổi giá | Tên và giá mới dạng chuỗi | Thay cặp tại vị trí cũ, in `Đã đổi giá Gạo ST25 5kg: 165000 -> 29000` | Từ chối tên trống, tên chưa có hoặc giá sai. Giữ nguyên giá cũ khi lỗi. |
| 4. Xem k món | Chuỗi biểu diễn số nguyên k | In k dòng đầu của bảng tăng dần | k = 1 lấy món rẻ nhất, k = n lấy cả bảng. Từ chối k ngoài khoảng, rỗng hoặc sai kiểu. |
| 5. Thoát | Không nhập thêm | Ví dụ sau một lần thêm thành công, in `Đang có 7 sản phẩm. Tạm biệt!` | Đếm số món thực tế, kể cả sau nhiều lượt nhập sai. |

### Thông báo và các bẫy dữ liệu

- Tên chỉ có khoảng trắng gây lỗi `Lỗi: Tên sản phẩm không được để trống`.
- Thêm ` bánh quy ` khi đã có Bánh quy gây lỗi `Lỗi: Sản phẩm đã có: bánh quy`.
- Đổi giá món chưa có gây lỗi `Lỗi: Không có sản phẩm Bột giặt`.
- Giá 1000 và 5000000 hợp lệ. Các giá 999, 5000001, 12.5, -2000, chữ hoặc chuỗi rỗng đều gây lỗi `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000`.
- Khi có 6 món, nhập k bằng 0, 7, số âm, số thập phân, chữ hoặc chuỗi rỗng gây lỗi `Lỗi: Số sản phẩm phải từ 1 đến 6`. Sau khi thêm một món, giới hạn trên đổi thành 7.
- Xem bảng hoặc lấy k món luôn dùng danh sách mới. Với 50.000 món, kết quả phải đủ 50.000 cặp theo đúng thứ tự trong 3 giây.

## 2. Luồng chương trình

1. Gọi `make_items()` một lần trước vòng lặp.
2. In menu và đọc lựa chọn. Nếu không thuộc 1–5, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại bước 2.
3. Với lựa chọn 1 hoặc 4, kiểm tra k nếu cần, xếp bảng và in các dòng được chọn. Với 2 hoặc 3, đọc cả tên và giá, kiểm tra tên trước rồi kiểm tra giá. Chỉ ghi dữ liệu khi mọi điều kiện đều đạt.
4. Nếu hàm nghiệp vụ phát sinh `ValueError`, menu in tiền tố `Lỗi: ` kèm thông báo. Sau mỗi lượt thành công hoặc lỗi, quay lại bước 2.
5. Khi chọn 5 hoặc hết dữ liệu nhập, in số sản phẩm và kết thúc.

## 3. Merge sort

### Năm bước

1. **B1 – Cơ sở.** Nếu độ dài không quá 1, trả `items.copy()`. Các cặp là tuple chứa chuỗi và số nguyên nên chỉ cần sao chép danh sách ngoài.
2. **B2 – Chia.** Đặt `mid = len(items) // 2`. Với 3 phần tử, nửa trái có 1 và nửa phải có 2.
3. **B3 – Xếp trái.** Gọi `merge_sort_items(items[:mid])`.
4. **B4 – Xếp phải.** Gọi `merge_sort_items(items[mid:])`.
5. **B5 – Trộn.** Dùng hai chỉ số i, j bắt đầu từ 0. So giá trước rồi so tên nếu giá bằng nhau. Chép món đi trước vào kết quả và tăng chỉ số phía vừa lấy. Khi hai khóa bằng nhau, lấy bên trái để giữ thứ tự tương đối. Khi một nửa hết, nối phần còn lại của nửa kia.

### Lưu đồ

```mermaid
flowchart TD
    A["Nhận items"] --> B{"Độ dài ≤ 1?"}
    B -->|Có| C["Trả bản sao"]
    B -->|Không| D["Chia tại len(items) // 2"]
    D --> E["Đệ quy xếp nửa trái"]
    E --> F["Đệ quy xếp nửa phải"]
    F --> G["Tạo kết quả rỗng, i = j = 0"]
    G --> H{"Cả hai nửa còn món?"}
    H -->|Có| I{"Món trái đứng trước hoặc ngang món phải?"}
    I -->|Có| J["Lấy trái, tăng i"]
    I -->|Không| K["Lấy phải, tăng j"]
    J --> H
    K --> H
    H -->|Không| L["Nối phần còn lại và trả kết quả"]
```

### Cây chia trên dữ liệu mẫu

Mỗi chữ dưới đây đại diện cho một cặp sản phẩm và giá. Đọc hàng đầu theo đúng thứ tự gửi.

| Ký hiệu | S | G | N | D | M | B |
|---|---|---|---|---|---|---|
| Tên | Sữa tươi 1L | Gạo ST25 5kg | Nước mắm 500ml | Dầu ăn 1L | Mì gói thùng | Bánh quy |
| Giá (đồng) | 32000 | 165000 | 39000 | 52000 | 105000 | 39000 |

```mermaid
flowchart TD
    A["S G N D M B"] --> L["S G N"]
    A --> R["D M B"]
    L --> S["S"]
    L --> GN["G N"]
    GN --> G["G"]
    GN --> N["N"]
    R --> D["D"]
    R --> MB["M B"]
    MB --> M["M"]
    MB --> B["B"]
```

### Năm lần trộn theo thứ tự thực thi

```mermaid
flowchart BT
    G["G"] --> T1["1. N G"]
    N["N"] --> T1
    S["S"] --> T2["2. S N G"]
    T1 --> T2
    M["M"] --> T3["3. B M"]
    B["B"] --> T3
    D["D"] --> T4["4. B D M"]
    T3 --> T4
    T2 --> T5["5. S B N D M G"]
    T4 --> T5
```

Ở lần 5, lấy S vì 32000 nhỏ hơn 39000. N và B cùng giá 39000 nên lấy B trước N. Tiếp theo lấy D, M rồi nối G. Nếu thêm Trứng gà 10 quả và đổi giá Gạo ST25 5kg cùng về 29000, lần xem tiếp theo sẽ xếp Gạo trước Trứng.

## 4. Ba câu hỏi kiểm tra đệ quy

1. **Khi nào dừng?** Danh sách rỗng hoặc có một món đã có thứ tự. Hàm trả một bản sao ngay.
2. **Mỗi lời gọi có tiến gần điểm dừng không?** Với n ≥ 2, cả hai nửa đều có ít nhất 1 và nhiều nhất n − 1 phần tử. Vì vậy kích thước giảm sau mỗi lần chia.
3. **Nếu hai lời gọi con đều đúng, làm sao giải được bài toán lớn?** Món nhỏ nhất còn lại nằm ở đầu một trong hai nửa đã xếp. Mỗi lượt lấy đúng một món nhỏ nhất. Phần đã lấy luôn có thứ tự và phần còn lại được nối một lần, nên kết quả đủ món và đúng thứ tự.

Nếu chỉ dừng khi `len(items) == 1`, đầu vào rỗng cho `mid = 0`. Nửa trái vẫn rỗng, hàm tự gọi mãi cho đến khi Python báo `RecursionError`. Dữ liệu mẫu không rỗng nên có thể che khuất lỗi này.

## 5. Thời gian và bộ nhớ

Giả sử độ dài tên bị giới hạn, mỗi lần so sánh có chi phí O(1).

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Tìm tên, thêm có kiểm tra trùng, đổi giá | O(n) | O(1) |
| Xếp và xem bảng | O(n log n) | O(n) |
| Lấy k món | O(n log n + k) | O(n + k) |
| Đếm khi thoát | O(1) | O(1) |

Merge sort có khoảng log₂ n tầng chia. Mỗi tầng cắt và trộn tổng cộng O(n) phần tử. Các danh sách tạm cùng tồn tại trên một nhánh có kích thước giảm theo cấp số nhân, nên bộ nhớ cực đại là O(n), cộng ngăn xếp O(log n). Nếu tên dài tối đa L ký tự, so tên khi đồng giá có thể tốn O(L).

Với 50.000 món, Merge sort có tối đa 16 tầng trộn, mỗi tầng dưới 50.000 phép so sánh, tổng dưới 800.000. Selection sort lần lượt quét 49.999, 49.998, …, 1 phần tử, tổng cộng 50.000 × 49.999 / 2 = **1.249.975.000** phép so sánh. Chi phí O(n²) khiến Selection sort khó đáp ứng giới hạn 3 giây dù chỉ cần O(1) bộ nhớ phụ khi xếp tại chỗ.
