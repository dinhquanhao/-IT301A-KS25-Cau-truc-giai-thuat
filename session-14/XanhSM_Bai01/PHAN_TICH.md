# PHÂN TÍCH LỖI BẢNG BĂM – DANH BẠ TÀI XẾ XANH SM

## 1. Chạy tay hàm băm hiện tại

Hàm cũ khởi tạo `h = 0`, sau đó cộng `ord(ch)` cho từng ký tự và trả `h % 8`.

| Bước | Ký tự TX1001 | h | Ký tự TX1010 | h |
|---|---|---:|---|---:|
| 1 | T | 84 | T | 84 |
| 2 | X | 172 | X | 172 |
| 3 | 1 | 221 | 1 | 221 |
| 4 | 0 | 269 | 0 | 269 |
| 5 | 0 | 317 | 1 | 318 |
| 6 | 1 | 366 | 0 | 366 |

Hai mã đều có `h = 366`, chỉ số `366 % 8 = 6`. Phép cộng có tính giao hoán, nên đổi thứ tự ký tự mà giữ nguyên số lần xuất hiện của từng ký tự không làm thay đổi tổng mã Unicode. Vì vậy, các mã hoán vị luôn đụng độ với hàm cũ.

## 2. Khoảng giá trị h và số ô tối đa

Mã có dạng TX và 5 chữ số. `ord('T') = 84`, `ord('X') = 88`, mã các chữ số từ 48 đến 57.

- Nhỏ nhất: `h = 84 + 88 + 5 * 48 = 412` (TX00000).
- Lớn nhất: `h = 84 + 88 + 5 * 57 = 457` (TX99999).
- Có `457 - 412 + 1 = 46` giá trị h nguyên khả dĩ.

Nếu chỉ sửa phép modulo thành `% 32768` nhưng vẫn dùng phép cộng, tối đa 46 ô được sử dụng (từ 412 đến 457). Tuy nhiên, với **mã hiện tại nguyên trạng** trả `h % 8`, tối đa chỉ có **8 ô** được sử dụng (0 đến 7), dù bảng có 32.768 ô.

## 3. Lỗi chỉ số ô cố định

Dòng sai: `return h % 8`.

Số dư khi chia cho 8 luôn thuộc [0, 7], do đó các ô từ 8 trở đi không bao giờ được chọn. Với bảng nhỏ hơn 8 ô, dòng này còn có thể tạo chỉ số vượt phạm vi.

Sửa thành `return h % self._capacity` (với capacity nguyên dương). Vì `_capacity` là số ô của bảng hiện tại, kết quả luôn thuộc [0, capacity - 1].

Đồng thời sửa công thức tính h thành `h = h * 31 + ord(ch)` đúng đặc tả.

## 4. Chạy tay hàm băm đúng trên bảng 16 ô

Có thể tính số dư sau từng ký tự bằng `r = (r * 31 + ord(ch)) % 16`, bắt đầu từ r = 0. Kết quả cuối bằng h % 16.

| Bước | Ký tự TX1001 | h % 16 | Ký tự TX1010 | h % 16 |
|---|---|---:|---|---:|
| 1 | T | 4 | T | 4 |
| 2 | X | 4 | X | 4 |
| 3 | 1 | 13 | 1 | 13 |
| 4 | 0 | 3 | 0 | 3 |
| 5 | 0 | 13 | 1 | 14 |
| 6 | 1 | 4 | 0 | 2 |

TX1001 thuộc ô 4, TX1010 thuộc ô 2: hai mã không còn chung ô. Nhân 31 khiến vị trí của ký tự ảnh hưởng tới h. Tuy nhiên, hàm băm không đảm bảo mọi khóa khác nhau đều có chỉ số khác nhau; chẳng hạn TX1100 vẫn có chỉ số 4 trên bảng 16 ô. Chaining xử lý trường hợp đó.

## 5. Thực nghiệm với 20.000 tài xế

Đề không quy định danh sách mã hoặc tỉ lệ tra cứu thành công/thất bại, nên chọn 20.000 mã khác nhau, liên tiếp từ TX10000 đến TX29999, bảng 32.768 ô. Thêm theo thứ tự tăng dần và tra mỗi mã tồn tại đúng một lần. File `benchmark.py` tái hiện cả hàm cũ và hàm đã sửa, đếm thực tế số lần so sánh khóa theo vòng lặp của get.

| Tiêu chí | Trước sửa | Sau sửa |
|---|---:|---:|
| Số tài xế | 20000 | 20000 |
| Số ô | 32768 | 32768 |
| Số ô đang dùng | 8 | 7982 |
| Ô dài nhất (cặp) | 2506 | 7 |
| Số so sánh trung bình/get thành công | 1250.5031 | 2.2437 |

Cách tính: một ô chứa k cặp thì khi tra tất cả k mã một lần, số so sánh là 1 + 2 + ... + k = k(k+1)/2. Tổng số so sánh của mọi ô chia cho 20.000 là trung bình mỗi lần get thành công. Kết quả đếm trực tiếp cho ra đúng các giá trị trên.

Trung bình giảm khoảng 557 lần, tương đương 99,82% số phép so sánh. Đây là kết quả cho bộ dữ liệu đã chọn, không phải cam kết tốc độ thời gian thực hay kết quả cho mọi bộ mã. Khi tra mã không tồn tại, get duyệt hết ô tương ứng; trung bình phụ thuộc phân bố mã truy vấn không tồn tại.

Chạy lại thực nghiệm: `python benchmark.py`.

## 6. Vì sao put và get vẫn trả đúng tên?

Cả put và get đều sử dụng cùng hàm _index. Một mã luôn được đưa vào cùng ô trong bảng không thay đổi dung lượng. Trong ô đó, hai phương thức so sánh đầy đủ `pair[0] == code`, thay vì chỉ dựa vào chỉ số băm. Khi nhiều mã khác nhau cùng ô, chaining lưu tất cả các cặp, nên không ghi đè nhầm tên của mã khác.

Với bảng có ít nhất 8 ô như kịch bản đề bài, lỗi chủ yếu ảnh hưởng hiệu năng, không ảnh hưởng tính đúng của kết quả tra cứu. Với bảng nhỏ hơn 8 ô, modulo cố định còn có thể gây IndexError.

Với phân bố tốt, chi phí tra cứu kỳ vọng là O(L + 1 + n/m) (L là độ dài mã, n là số khóa, m là số ô), giả định băm phân bố tương đối đều. Với mã độ dài cố định và hệ số tải được kiểm soát, thường coi là O(1). Trường hợp xấu nhất có thể là O(n) phép so sánh khi mọi khóa dồn vào một ô. Hàm cũ chỉ dùng 8 ô nên khi n tăng, trung bình số cặp mỗi ô hoạt động tăng theo n.

## 7. Bốn bộ dữ liệu thử

Mỗi trường hợp bắt đầu với bảng mới có 16 ô.

| Bộ | Dữ liệu và thao tác | Kết quả mong đợi |
|---|---|---|
| 1. Mã hoán vị | put(TX1001, An); put(TX1010, Bình) | Chỉ số lần lượt 4, 2; get trả An và Bình; 2 ô dùng, ô dài nhất 1 |
| 2. Chỉ số lớn hơn 8 | put(TX1006, Cường) | _index(TX1006) = 9; get trả Cường; ô 9 có 1 cặp |
| 3. Mã không tồn tại | put(TX1001, An); get(TX9999); get(TX9999, "không có") | Lần lượt None và "không có"; số tài xế vẫn là 1 |
| 4. Cập nhật | put(TX1001, An); put(TX1001, An mới) | get(TX1001) trả "An mới"; _size vẫn bằng 1, không tạo cặp mới |

## 8. Tăng dung lượng từ 16 lên 32 nhưng quên sửa return

Nếu vẫn giữ `return h % 8` như mã gốc, các ô 8–31 đều rỗng; toàn bộ 16 ô mới (16–31) không được dùng. Nếu trước đó chỉ đổi thành `return h % 16` rồi quên cập nhật khi tăng capacity lên 32, cũng không dùng được 16 ô mới (16–31). Vì vậy cần lấy modulo theo `self._capacity` chứ không dùng hằng số.

Nếu triển khai mở rộng bảng đang chứa dữ liệu (resize động), ngoài đổi dung lượng còn phải băm lại toàn bộ cặp theo số ô mới. Việc triển khai resize không thuộc yêu cầu bài này.

## 9. Kết quả kiểm thử

Chỉ sửa hai dòng trong _index, không thay đổi tên lớp, tên phương thức, tham số, put, get, used_buckets, longest_bucket hoặc kịch bản chạy thử.

Chạy `python danh_ba_tai_xe.py`:

```text
Số tài xế: 12 | số ô: 16
Ô của TX1001, TX1010, TX2100: 4 2 3
Số ô đang dùng: 9 | ô dài nhất: 2 cặp
TX2100 -> Tài xế 12 | TX9999 -> không có
```

Chạy `pytest -q`:

```text
.....                                                                    [100%]
5 passed
```

Lưu ý: đề bài cung cấp mã nguồn nhưng không đính kèm bộ 5 test gốc. Kết quả trên là của bộ 5 test tự xây dựng trong `test_danh_ba_tai_xe.py`, bao phủ chỉ số băm, dung lượng, mã không tồn tại, cập nhật và đụng độ, thống kê phân bố. Chưa xác minh trực tiếp bộ test gốc của giảng viên.
