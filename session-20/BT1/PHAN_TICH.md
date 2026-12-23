# Phân tích và thiết kế | Long Châu Delivery Merge CLI

## 1. Input và Output

Hai kho là hai list chứa các tuple `(giờ giao, mã đơn)`. Mỗi kho có giờ không giảm. Giờ hợp lệ có dạng HH:MM, từ 06:00 đến 22:00. Vì giờ có độ dài cố định 5 ký tự và có số 0 đứng đầu, so sánh chuỗi cho kết quả đúng thứ tự thời gian. Mã đơn có tiền tố LC và đúng 4 chữ số ASCII. Mã được bỏ khoảng trắng hai đầu và chuyển thành chữ hoa trước khi kiểm tra.

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Xử lý bẫy và lỗi |
|---|---|---|---|
| 1. Xem đơn hai kho | Hai kho hiện tại | In danh sách kho A, sau đó kho B. Đánh số riêng từng kho. | Kho rỗng chỉ in tiêu đề. Không thay đổi kho. |
| 2. Thêm đơn | Kho, mã đơn, giờ giao (chuỗi) | Thêm cuối kho và in `Đã thêm LC1008 vào kho A` | Kiểm tra kho, định dạng và trùng mã trên cả hai kho, tính hợp lệ của giờ, giờ không sớm hơn đơn cuối. Kho rỗng không cần so với đơn cuối. |
| 3. Lịch giao chung | Hai kho đã xếp | In lịch theo giờ và `Tổng 7 đơn, 6 phép so sánh` trên mẫu ban đầu. | Giờ bằng nhau ưu tiên A. Kho rỗng cho 0 phép so sánh. Hai kho không đổi. Trộn 200.000 đơn trong 2 giây. |
| 4. k đơn sớm nhất | k dạng chuỗi số nguyên | In k đơn đầu của lịch chung | k = 1 lấy đơn đầu, k bằng tổng số lấy mọi đơn. Nếu ngoài khoảng hoặc sai định dạng thì báo lỗi. Giờ bằng nhau ưu tiên A. |
| 5. Thoát | Không cần nhập thêm | In `Đang có 7 đơn. Tạm biệt!` với dữ liệu mẫu chưa thêm đơn | Số đơn lấy theo tổng độ dài hiện tại của hai kho. |

### Thông báo lỗi

| Điều kiện | Thông báo chính xác |
|---|---|
| Kho khác A hoặc B | `Lỗi: Kho phải là A hoặc B` |
| Mã LC101, LX1010, LC10a0 hoặc rỗng | `Lỗi: Mã đơn phải có dạng LC và 4 chữ số` |
| Nhập lại lc1004 | `Lỗi: Mã đơn đã có: LC1004` |
| Giờ 05:59, 22:01, 08:60, 8:00 hoặc rỗng | `Lỗi: Giờ giao phải có dạng HH:MM từ 06:00 đến 22:00` |
| Thêm đơn lúc 12:30 vào kho B có đơn cuối 13:20 | `Lỗi: Giờ giao không được sớm hơn đơn cuối của kho (13:20)` |
| k = 0, 8, -1, 2.5, chữ hoặc rỗng khi có 7 đơn | `Lỗi: Số đơn phải từ 1 đến 7` |
| Chọn menu khác 1–5 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Nếu thêm đơn thất bại, cả hai kho vẫn giữ nguyên. Giờ bằng đơn cuối hợp lệ vì chỉ cấm giờ sớm hơn.

## 2. Luồng chương trình

1. Gọi `make_sources()` một lần để tạo hai kho.
2. Lặp in menu và đọc lựa chọn.
3. Chọn 1 thì in hai kho riêng. Chọn 2 thì đọc kho trước. Nếu kho sai, báo lỗi ngay và quay lại menu. Nếu kho đúng, đọc mã và giờ rồi gọi `add_order()` với kho đích và kho còn lại.
4. Chọn 3 thì gọi `merge_orders()` và in cả lịch lẫn số phép so sánh. Chọn 4 thì đọc k, gọi `earliest()` rồi in kết quả.
5. Khối `except ValueError` bắt lỗi nghiệp vụ, in tiền tố `Lỗi:` và tiếp tục vòng lặp.
6. Chọn 5 thì thoát vòng lặp và in tổng số đơn.

## 3. Phép trộn

### Giải thuật từng bước

- B1. Khởi tạo list mới `rows = []`, hai chỉ số i = j = 0 và bộ đếm count = 0.
- B2. Nếu i nhỏ hơn độ dài kho A và j nhỏ hơn độ dài kho B thì cả hai kho còn đơn chưa lấy.
- B3. Tăng count một lần. So giờ tại `store_a[i][0]` và `store_b[j][0]`.
- B4. Nếu giờ A nhỏ hơn hoặc bằng giờ B, đưa đơn A vào kết quả và tăng i. Ngược lại, đưa đơn B vào kết quả và tăng j.
- B5. Quay lại B2. Khi một kho hết, nối tất cả đơn chưa lấy từ kho còn lại. Không tăng count ở bước này.
- B6. Trả tuple `(rows, count)`.

Mỗi lượt chỉ thay đổi một chỉ số và list kết quả. Hai kho gốc và các tuple đơn hàng vẫn nguyên vẹn.

### Lưu đồ

```mermaid
flowchart TD
    A["Nhận kho A, B"] --> B["rows rỗng, i = j = count = 0"]
    B --> C{"Cả hai kho còn đơn?"}
    C -->|Có| D["Tăng count"]
    D --> E{"Giờ A ≤ giờ B?"}
    E -->|Có| F["Thêm đơn A, tăng i"]
    E -->|Không| G["Thêm đơn B, tăng j"]
    F --> C
    G --> C
    C -->|Không| H["Nối đuôi hai kho"]
    H --> I["Trả rows, count"]
```

### Chạy tay trên hai kho mẫu

- A = [(08:00, LC1001), (09:30, LC1003), (11:15, LC1006)]
- B = [(07:45, LC1002), (09:30, LC1004), (10:00, LC1005), (13:20, LC1007)]

Các chỉ số i, j bắt đầu từ 0.

| Bước | i, j trước | Giờ A | Giờ B | Đơn lấy | i, j sau | Số phép so sánh tích lũy |
|---|---|---|---|---|---|---|
| 1 | 0, 0 | 08:00 | 07:45 | B - LC1002 | 0, 1 | 1 |
| 2 | 0, 1 | 08:00 | 09:30 | A - LC1001 | 1, 1 | 2 |
| 3 | 1, 1 | 09:30 | 09:30 | A - LC1003 | 2, 1 | 3 |
| 4 | 2, 1 | 11:15 | 09:30 | B - LC1004 | 2, 2 | 4 |
| 5 | 2, 2 | 11:15 | 10:00 | B - LC1005 | 2, 3 | 5 |
| 6 | 2, 3 | 11:15 | 13:20 | A - LC1006 | 3, 3 | 6 |
| Nối đuôi | 3, 3 | Hết | 13:20 | B - LC1007 | Kết thúc | 6 |

Kết quả in trên màn hình

```text
1. 07:45 | LC1002
2. 08:00 | LC1001
3. 09:30 | LC1003
4. 09:30 | LC1004
5. 10:00 | LC1005
6. 11:15 | LC1006
7. 13:20 | LC1007
Tổng 7 đơn, 6 phép so sánh
```

Nếu thêm LC1008 tại 12:00 vào A, lịch có 8 đơn và 7 phép so sánh vì lúc đó A còn một đơn cần so với B trước khi nối LC1007.

## 4. Số phép so sánh và Big-O

Gọi n là số đơn kho A, m là số đơn kho B.

- Nếu n = 0 hoặc m = 0, số phép so sánh bằng 0.
- Nếu cả hai kho có đơn, ít nhất min(n, m) phép so sánh. Trường hợp này xảy ra khi kho ngắn hơn được lấy hết trước, ví dụ mọi giờ kho A đều sớm hơn kho B và A có ít đơn hơn.
- Nhiều nhất n + m - 1 phép so sánh khi hai kho đều còn đơn đến khi chỉ còn một đơn chưa lấy. Ví dụ mẫu có 3 + 4 - 1 = 6 phép.
- Mỗi đơn được đưa vào list kết quả đúng một lần. Các đơn còn lại được nối trong thời gian tuyến tính. Do đó thời gian là O(n + m) ngay cả khi một kho rỗng, vì vẫn phải tạo list mới.
- Bộ nhớ phụ là O(n + m), gồm list kết quả và các lát cắt ở bước nối đuôi. Hai chỉ số và bộ đếm chỉ dùng O(1) bộ nhớ.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| check_code | O(L), L là độ dài chuỗi nhập | O(L) |
| add_order | O(n + m) khi dò trùng mã (giả sử mã cố định 6 ký tự) | O(1) với kích thước mã và giờ cố định |
| merge_orders | O(n + m) | O(n + m) |
| earliest | O(n + m + k) = O(n + m) | O(n + m + k) = O(n + m) |

Với n = m = 100.000, số phép so sánh nằm trong khoảng 100.000 đến 199.999. Mỗi bước chỉ so hai giờ và lấy một đơn, nên không cần xếp lại danh sách. Lần chạy đo riêng với dữ liệu ngẫu nhiên đã xếp sẵn đạt 200.000 đơn, 199.881 phép so sánh, khoảng 0,107 giây trên môi trường kiểm tra. Thời gian thực tế phụ thuộc máy.

## 5. Vì sao dùng điều kiện <=

Khi cả hai đơn có cùng giờ 09:30, điều kiện `store_a[i][0] <= store_b[j][0]` đúng, nên lấy LC1003 của kho A trước LC1004 của kho B. Nếu sử dụng phép so sánh nhỏ hơn nghiêm ngặt, điều kiện sẽ sai khi giờ bằng nhau, dẫn đến lấy đơn B trước.

Tất cả các đơn cùng giờ của A được lấy trước các đơn cùng giờ của B, đồng thời thứ tự tương đối của mỗi kho được giữ. Đây là tính ổn định của phép trộn khi coi kho A đứng trước kho B.

Bất biến vòng lặp là list kết quả luôn có thứ tự, chứa đúng các đơn ở vị trí nhỏ hơn i của A và nhỏ hơn j của B. Hai đơn đầu chưa lấy là ứng viên nhỏ nhất của mỗi kho. Chọn ứng viên sớm hơn, hoặc chọn A khi bằng giờ, duy trì bất biến. Khi một kho hết, phần còn lại của kho kia đã có thứ tự nên nối trực tiếp là đúng.

## 6. Hướng dẫn chạy

Mở terminal trong thư mục đã giải nén và chạy

```bash
python main.py
python kiem_tra.py
```

Kết quả bộ kiểm tra gốc đạt 4/4 mục. Tệp kiểm tra và các hàm có sẵn được giữ nguyên. Các hàm xử lý nghiệp vụ không đọc bàn phím hoặc in màn hình. Chỉ `main.py` đảm nhiệm giao tiếp CLI.
