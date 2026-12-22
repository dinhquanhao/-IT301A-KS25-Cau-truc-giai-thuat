# BT1 – Bách Hóa Xanh Price Board CLI

## Input/Output
| Chức năng | Input | Output / lỗi |
|---|---|---|
| Xem | Danh sách | Bản chép tăng theo giá, rồi tên không phân biệt hoa thường |
| Thêm | Tên, giá | Thêm cuối danh sách; lỗi nếu tên rỗng, trùng hoặc giá sai |
| Đổi | Tên, giá mới | Đổi đúng mặt hàng; lỗi nếu tên rỗng, không tồn tại hoặc giá sai |
| K món | Số nguyên k | k phần tử đầu của bản xếp; lỗi nếu ngoài 1..n hoặc không nguyên |
| Thoát | 5 | In tổng số mặt hàng |

Tên được strip và so sánh casefold. Giá âm, rỗng, chữ, thập phân hoặc ngoài 1000..500000 bị từ chối trước khi thay đổi dữ liệu. Menu sai in lỗi rồi quay lại menu. Cùng giá so sánh tên; bảng gốc không bị đảo thứ tự.

## Giải thuật
B1. Chép từng cặp và tạo khóa (giá, tên.casefold()).
B2. Với i từ 0 đến n-2, đặt minimum = i.
B3. Duyệt j từ i+1 đến n-1, cập nhật minimum nếu khóa nhỏ hơn.
B4. Đổi vị trí i và minimum trong bản chép và khóa.
B5. Lặp đến hết rồi trả bản chép.

```mermaid
flowchart TD
 A[Bắt đầu] --> B[Chép từng cặp và tạo khóa]
 B --> C[i = 0]
 C --> D{i < n-1?}
 D -- Có --> E[Tìm vị trí nhỏ nhất trong đoạn còn lại]
 E --> F[Hoán đổi và tăng i]
 F --> D
 D -- Không --> G[Trả bản chép]
```

Luồng CLI: khởi tạo → in menu → đọc lựa chọn → đọc dữ liệu nếu cần → gọi hàm nghiệp vụ → in kết quả hoặc lỗi → quay lại menu; lựa chọn 5 in số lượng rồi kết thúc.

## Chạy tay
Thứ tự mẫu giả định (đề không cung cấp code make_items gốc): Cà chua 25, Khoai tây 32, Hành lá 8, Cà rốt 22, Cải ngọt 18 (nghìn đồng).

| Lượt | Danh sách giá sau lượt |
|---|---|
| Ban đầu | 25, 32, 8, 22, 18 |
| 1 | 8, 32, 25, 22, 18 |
| 2 | 8, 18, 25, 22, 32 |
| 3 | 8, 18, 22, 25, 32 |
| 4 | 8, 18, 22, 25, 32 |

## Độ phức tạp
Số so sánh (n-1)+(n-2)+...+1 = n(n-1)/2. Với 2000 phần tử là 1.999.000. Selection sort luôn duyệt hết đoạn chưa xếp nên tốt nhất, trung bình và xấu nhất đều O(n²). Tối đa n-1 hoán đổi. Bộ nhớ O(n) do bản chép và khóa.

Chép list ngoài vẫn chia sẻ các list con: đổi giá ở bảng gốc sẽ làm giá trong kết quả cũ thay đổi. Chép từng cặp tránh hiện tượng này vì tên và giá là kiểu bất biến.
