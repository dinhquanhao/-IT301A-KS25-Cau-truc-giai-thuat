# PHÂN TÍCH – HIGHLANDS MEMBERSHIP CLI

## 1. Dữ liệu và Input/Output

Lịch sử là list số nguyên (đồng), thứ tự cũ đến mới. Mỗi hóa đơn được tính điểm riêng bằng phép chia nguyên `// 10000`.

| Chức năng | Input | Output bình thường | Trường hợp đặc biệt |
|---|---|---|---|
| 1. Xem lịch sử | List hóa đơn | Các dòng thứ tự, tiền; điểm và hạng | Rỗng: Chưa có hóa đơn nào. Một hóa đơn: in một dòng và điểm/hạng. |
| 2. Thêm | List và tiền nguyên từ 1.000 đến 5.000.000 | Thêm cuối list, in tiền và tổng điểm mới | Sai: Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000; không thay đổi list. |
| 3. Đếm | List và ngưỡng nguyên dương | Có k hóa đơn từ ngưỡng trở lên. | Rỗng: 0; bằng ngưỡng được tính; sai: Lỗi: Ngưỡng phải là số nguyên dương |
| 4. Lớn nhất | List | Hóa đơn lớn nhất: tiền | Rỗng: None từ hàm nghiệp vụ, CLI in Chưa có hóa đơn nào. |
| 5. Thoát | Lựa chọn 5 | Cảm ơn quý khách. Hẹn gặp lại! | Kết thúc vòng lặp. |

Lựa chọn menu ngoài 1–5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

Hóa đơn dưới 10.000 đồng được 0 điểm; đúng 10.000 đồng được 1 điểm. Hạng: Thành viên dưới 50, Bạc từ 50, Vàng từ 100, Kim cương từ 200.

## 2. Luồng chương trình

1. Sao chép SAMPLE_BILLS vào list làm việc.
2. In menu và nhận lựa chọn.
3. Nếu chọn 1, duyệt lịch sử để in, gọi total_points và tier.
4. Nếu chọn 2, chuyển tiền sang số nguyên, kiểm tra phạm vi, thêm cuối list và in điểm mới.
5. Nếu chọn 3, kiểm tra ngưỡng nguyên dương, gọi count_big và in kết quả.
6. Nếu chọn 4, gọi largest, in kết quả hoặc thông báo rỗng.
7. Nếu chọn 5, in lời chào rồi thoát.
8. Nếu dữ liệu hoặc lựa chọn sai, in đúng thông báo lỗi, quay về menu.

Vòng lặp dùng ở phần giao diện CLI, không dùng trong ba hàm đệ quy.

## 3. Thiết kế hàm đệ quy

### total_points(bills)

- Cơ sở: list rỗng trả 0.
- Bước đệ quy: lấy bills[0] // 10000 rồi cộng kết quả total_points(bills[1:]).
- Mỗi lần gọi bỏ một phần tử nên cuối cùng list rỗng.

### count_big(bills, threshold)

- Cơ sở: list rỗng trả 0.
- Bước đệ quy: nếu bills[0] >= threshold thì cộng 1, ngược lại cộng 0; sau đó cộng kết quả count_big(bills[1:], threshold).
- List ngắn đi một phần tử mỗi lần, nên chắc chắn tới cơ sở.

### largest(bills)

- Cơ sở: list rỗng trả None; list có một phần tử trả phần tử đó.
- Bước đệ quy: tìm lớn nhất của bills[1:] rồi so sánh với bills[0], trả số lớn hơn.
- List ngắn đi một phần tử, cuối cùng còn một phần tử.

Ba hàm không sửa list gốc: phép cắt bills[1:] tạo list mới.

## 4. Chuỗi lời gọi total_points([45000, 120000, 59000])

```text
total_points([45000, 120000, 59000])
  = 4 + total_points([120000, 59000])
        = 12 + total_points([59000])
               = 5 + total_points([])
                     = 0

Quay lui:
total_points([])                      = 0
total_points([59000])                 = 5 + 0 = 5
total_points([120000, 59000])          = 12 + 5 = 17
total_points([45000, 120000, 59000])   = 4 + 17 = 21
```

## 5. Hội viên có 5.000 hóa đơn

Với cách đệ quy tuyến tính, độ sâu lời gọi xấp xỉ số hóa đơn (total_points và count_big cần n+1 lần gọi, largest cần n lần với list không rỗng). Python thường có giới hạn đệ quy khoảng 1.000, tùy môi trường và stack đã dùng. Vì vậy 5.000 hóa đơn thông thường gây RecursionError trước khi tới trường hợp cơ sở. CLI bắt lỗi để không bị thoát đột ngột.

Cách cắt list bills[1:] còn làm phát sinh O(n²) thời gian và O(n²) bộ nhớ phụ trong trường hợp hoàn tất, vì giữ các list có độ dài giảm dần trên stack. Số khung gọi là O(n). Trong thực tế nên dùng vòng lặp hoặc đệ quy chia đôi theo chỉ số để giảm độ sâu; không tăng giới hạn đệ quy một cách tùy tiện. Bài tập này giữ đúng yêu cầu tách đầu và phần còn lại.

## 6. Kiểm thử

Chạy `python kiem_tra.py` để kiểm thử 7 nhóm độc lập: điểm, đếm, lớn nhất, list rỗng, dữ liệu không đổi/thêm, hạng và định dạng, toàn bộ CLI với nhiều dữ liệu sai.

Lưu ý: không có file khung và file kiểm thử gốc trong workspace; các file được triển khai lại theo đề, bộ kiểm thử đi kèm là bản độc lập.
