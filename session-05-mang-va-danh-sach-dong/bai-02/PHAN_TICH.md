# PHÂN TÍCH – TECHCOMBANK SAVINGS CLI

## 1. Dữ liệu và Input/Output

Tiền lưu dưới dạng số nguyên đồng, lãi suất lưu dưới dạng điểm cơ bản (6,5%/năm = 650). Lãi mỗi tháng = số dư * rate_bp // 120000, nhập vào gốc để tính tháng tiếp theo.

| Chức năng | Input | Output và trường hợp đặc biệt |
|---|---|---|
| 1. Nhập tiền gửi, lãi suất | Tiền nguyên 1.000.000–10.000.000.000; lãi suất 0–20%, tối đa 2 chữ số thập phân | Đã lưu: gửi <tiền>, lãi <rate>%/năm. Sai: Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000 hoặc Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân. Không ghi đè thông tin cũ nếu nhập sai. |
| 2. Số dư sau n tháng | Số tháng nguyên 1–600 | Sau <n> tháng: <tiền>. Nếu lãi bằng 0 thì giữ nguyên số dư. Sai: Lỗi: Số tháng phải là số nguyên từ 1 đến 600 |
| 3. Đạt mục tiêu | Mục tiêu hợp lệ theo parse_money | Cần <k> tháng để đạt <tiền>. Đã đạt: 0 tháng. Nếu lãi tháng bằng 0: Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu. Nếu sau 600 tháng chưa đạt: Lỗi: Cần hơn 600 tháng để đạt mục tiêu. |
| 4. Bảng cuối năm | Số năm nguyên 1–50 | Mỗi dòng Năm <i>: <tiền>. Nếu lãi bằng 0, các số dư bằng nhau. Sai: Lỗi: Số năm phải là số nguyên từ 1 đến 50 |
| 5. Thoát | Chọn 5 | Cảm ơn quý khách đã sử dụng dịch vụ Techcombank! |

Chức năng 2–4 nếu chưa nhập thông tin: Chưa nhập tiền gửi và lãi suất (chức năng 1).
Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

## 2. Luồng chương trình

1. Khởi tạo principal và rate_bp là None.
2. In menu, đọc lựa chọn.
3. Chức năng 1: dùng parse_money, parse_rate, kiểm tra cả hai rồi mới lưu.
4. Chức năng 2–4: nếu chưa có dữ liệu, báo lỗi và quay lại menu. Nếu có, kiểm tra dữ liệu nhập và gọi hàm nghiệp vụ tương ứng.
5. Chức năng 5: in lời chào và thoát.
6. Lựa chọn không hợp lệ: in thông báo rồi quay lại menu.
7. Nếu gặp ValueError, in Lỗi: kèm nội dung ngoại lệ, sau đó tiếp tục menu.

## 3. Thiết kế các hàm đệ quy

### balance_after(principal, rate_bp, months)

- Cơ sở: months <= 0, trả principal.
- Bước đệ quy: tính interest = principal * rate_bp // 120000; gọi balance_after(principal + interest, rate_bp, months - 1).
- Chắc chắn dừng vì months giảm 1 mỗi lần, kể cả khi lãi bằng 0.
- Ví dụ 100.000.000 đồng, 650 điểm cơ bản, 12 tháng: 106.697.178 đồng.

### months_to_reach(principal, rate_bp, target, months=0)

- Cơ sở 1: principal >= target, trả months.
- Cơ sở 2: interest == 0, ném ValueError vì số dư không thể tăng thêm.
- Cơ sở 3: months >= 600 mà chưa đạt mục tiêu, ném ValueError.
- Bước đệ quy: tính số dư tháng tiếp theo, gọi chính hàm với months + 1.
- Chắc chắn dừng vì hoặc đã đạt mục tiêu, hoặc lãi không tăng, hoặc bộ đếm tháng chạm 600.
- Kiểm tra đã đạt trước giới hạn để mục tiêu đạt đúng tháng 600 vẫn hợp lệ.

### yearly_table(principal, rate_bp, years)

- Cơ sở: years <= 0, trả list rỗng.
- Bước đệ quy: dùng balance_after để tính số dư sau 12 tháng, ghép [balance] với yearly_table(balance, rate_bp, years - 1).
- Chắc chắn dừng vì years giảm 1 mỗi lần, dù số dư giữ nguyên khi lãi bằng 0.
- Không sử dụng vòng lặp trong bất kỳ hàm tính toán nào; vòng lặp in bảng thuộc phần giao diện.

## 4. Giới hạn độ sâu đệ quy

months_to_reach bắt đầu ở months=0 và kết thúc muộn nhất ở months=600. Tính cả lời gọi ban đầu, tối đa 601 tầng gọi của riêng hàm này. Python thường có giới hạn đệ quy mặc định khoảng 1.000, nên 601 tầng cộng số tầng nhỏ của CLI nằm dưới giới hạn thông thường. Giới hạn này không bảo đảm trên mọi môi trường nếu giới hạn Python bị thay đổi hoặc stack đã chứa nhiều lời gọi khác.

balance_after với 600 tháng cũng cần tối đa 601 tầng. yearly_table với 50 năm chỉ gọi lồng tối đa 50 tầng năm đang xử lý và 13 tầng tính lãi một năm, tức tối đa 63 tầng hàm nghiệp vụ. Không cần tăng giới hạn đệ quy.

## 5. Kiểm thử

Chạy python kiem_tra.py. Giữ nguyên tệp kiểm thử gốc của giảng viên. Kiểm tra số dư, số tháng, lãi 0, quá 600 tháng, bảng năm và toàn bộ CLI.
