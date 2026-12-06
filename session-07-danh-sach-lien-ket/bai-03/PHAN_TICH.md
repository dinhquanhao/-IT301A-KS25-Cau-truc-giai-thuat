# PHÂN TÍCH VÀ THIẾT KẾ — PHARMACITY ORDER CLEANUP CLI

## 1. Dữ liệu và yêu cầu

Danh sách orders chứa các đơn theo thứ tự nhận, mỗi đơn có dạng [mã đơn, trạng thái, số tiền].
- Mã đơn: PC và đúng 4 chữ số ASCII; chuẩn hóa thành chữ hoa, bỏ khoảng trắng ở hai đầu.
- Trạng thái: MOI (đang chờ) hoặc HUY (đã hủy).
- Số tiền: số nguyên dương (đồng).
- make_orders tạo bản sao riêng của 9 đơn mẫu. money định dạng số tiền bằng dấu chấm và hậu tố đ.
- Các thao tác dọn sửa chính đối tượng list, không thay thế bằng list mới; không xóa từng phần tử bằng pop/remove/insert.

## 2. Input/Output của từng chức năng

| Chức năng | Input | Output bình thường | Trường hợp đặc biệt/sai |
|---|---|---|---|
| 1. Xem danh sách | Chọn 1 | Mỗi dòng: i. mã \| trạng thái \| số tiền; cuối in Tổng: n đơn | Rỗng: Chưa có đơn nào. |
| 2. Nhận đơn | Chọn 2, mã, số tiền | Đã nhận đơn PC1007: 75.000đ. (ví dụ); thêm cuối với trạng thái MOI | Lỗi: Mã đơn phải có dạng PC và 4 chữ số; Lỗi: Số tiền phải là số nguyên dương |
| 3. Hủy đơn | Chọn 3, mã | Đã hủy k đơn. Mọi đơn MOI cùng mã được chuyển thành HUY | Không có đơn hoặc tất cả đơn cùng mã đã hủy: Lỗi: Không có đơn <MÃ> đang chờ |
| 4.1 Bỏ đơn hủy | Chọn 4 rồi 1 | Đã bỏ k đơn hủy. Còn n đơn. | Giữ nguyên thứ tự các đơn MOI. Rỗng hoặc không có đơn HUY: k = 0 |
| 4.2 Gộp trùng liền nhau | Chọn 4 rồi 2 | Đã gộp k đơn trùng. Còn n đơn. | A,B,A không gộp; rỗng hoặc chỉ một đơn: k = 0. Giữ nguyên đơn đầu nhóm dù trạng thái/số tiền các bản sau khác |
| 4.3 Đảo thứ tự | Chọn 4 rồi 3 | Đã đảo thứ tự danh sách. | Rỗng hoặc một đơn không thay đổi |
| 5. Thoát | Chọn 5 | Đã chốt danh sách đơn. Tạm biệt! | Kết thúc vòng lặp |
| Menu chính sai | Ví dụ x, 0, 6, rỗng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. | Trở về menu chính |
| Menu phụ sai | Ví dụ 9 | Lựa chọn không hợp lệ. | Trở về menu chính |

Input sai không sửa nội dung danh sách. Chương trình bắt ValueError do hàm nghiệp vụ báo và in tiền tố Lỗi:. Hàm nghiệp vụ không gọi input hoặc print. Danh sách có thể chứa mã trùng vì hệ thống đôi khi gửi trùng đơn.

## 3. Luồng chương trình

1. Khởi tạo orders bằng make_orders().
2. Lặp: in menu, đọc lựa chọn đã bỏ khoảng trắng.
3. Xem: duyệt đơn theo thứ tự hiện tại, in STT từ 1 và tiền đã định dạng.
4. Nhận: chuẩn hóa mã, kiểm tra định dạng mã và số nguyên dương, thêm đơn MOI vào cuối khi hợp lệ.
5. Hủy: chuẩn hóa mã, duyệt toàn danh sách, cập nhật mọi đơn MOI khớp mã và đếm; không có đơn phù hợp thì báo lỗi.
6. Dọn: in menu phụ, thực hiện đúng một thao tác.
   - Bỏ hủy: compact rồi cắt phần đuôi đúng một lần.
   - Gộp: giữ phần tử đầu mỗi nhóm mã liên tiếp, dồn lên đầu rồi cắt đuôi một lần.
   - Đảo: hoán đổi hai đầu, tiến dần vào giữa.
7. Nếu sai dữ liệu, in thông báo và quay về menu chính.
8. Chọn 5 thì thoát; EOF hoặc Ctrl+C cũng đóng quầy gọn gàng.

## 4. Thuật toán compact

Dùng chỉ số read quét lần lượt từng đơn, write đánh dấu vị trí tiếp theo dành cho đơn MOI.

```
write = 0
assigns = 0
với read từ 0 đến n - 1:
    nếu orders[read] có trạng thái MOI:
        nếu read != write:
            hoán đổi orders[write] và orders[read]
            assigns += 2
        write += 1
trả về (write, assigns)
```

Bất biến: ngay trước khi xử lý read, vùng [0, write) là toàn bộ đơn MOI đã gặp, theo đúng thứ tự ban đầu; vùng [write, read) chỉ chứa HUY. Khi gặp MOI mới, đưa vào vị trí write và chuyển HUY từ đó sang read bằng hoán đổi. Không tạo bản sao danh sách, không làm mất đơn. Tại cuối vòng, [0, write) là MOI và [write, n) là HUY. Thứ tự HUY không cần giữ.

Mỗi lần hoán đổi gán vào hai vị trí list nên đếm 2; không tính phép gán biến read, write, assigns và không hoán đổi một vị trí với chính nó.

### 4.1 Chạy tay trên 9 đơn mẫu

Ký hiệu các đơn (phân biệt từng bản gửi trùng):

| Ký hiệu | Mã | Trạng thái | Số tiền |
|---|---|---|---:|
| A | PC1001 | MOI | 120000 |
| B | PC1002 | HUY | 45000 |
| C | PC1003 | MOI | 89000 |
| D | PC1003 | MOI | 89000 |
| E | PC1004 | HUY | 230000 |
| F | PC1005 | MOI | 56000 |
| G | PC1005 | MOI | 56000 |
| H | PC1005 | MOI | 56000 |
| I | PC1006 | MOI | 310000 |

Các chỉ số read và write bắt đầu từ 0; cột write thể hiện trước → sau xử lý. Mỗi dòng thể hiện toàn bộ list sau bước tương ứng.

| read | Đơn đọc | write trước → sau | Hành động | List sau bước | Gán bước này | Gán tích lũy |
|---:|---|---|---|---|---:|---:|
| — | — | 0 | Khởi tạo | A B C D E F G H I | 0 | 0 |
| 0 | A/MOI | 0 → 1 | Không cần đổi | A B C D E F G H I | 0 | 0 |
| 1 | B/HUY | 1 → 1 | Bỏ qua | A B C D E F G H I | 0 | 0 |
| 2 | C/MOI | 1 → 2 | Đổi ô 1 và 2 | A C B D E F G H I | 2 | 2 |
| 3 | D/MOI | 2 → 3 | Đổi ô 2 và 3 | A C D B E F G H I | 2 | 4 |
| 4 | E/HUY | 3 → 3 | Bỏ qua | A C D B E F G H I | 0 | 4 |
| 5 | F/MOI | 3 → 4 | Đổi ô 3 và 5 | A C D F E B G H I | 2 | 6 |
| 6 | G/MOI | 4 → 5 | Đổi ô 4 và 6 | A C D F G B E H I | 2 | 8 |
| 7 | H/MOI | 5 → 6 | Đổi ô 5 và 7 | A C D F G H E B I | 2 | 10 |
| 8 | I/MOI | 6 → 7 | Đổi ô 6 và 8 | A C D F G H I B E | 2 | 12 |

Kết quả compact = (7, 12), độ dài vẫn là 9. Sau đó drop_cancelled thực hiện del orders[7:] một lần, còn A C D F G H I, trả về 2.

## 5. Các thuật toán còn lại

### Gộp đơn trùng liền nhau

```
write = 0
n = len(orders)
với read từ 0 đến n - 1:
    nếu write == 0 hoặc mã tại read khác mã tại write - 1:
        nếu read != write:
            orders[write] = orders[read]
        write += 1
del orders[write:]
trả về n - write
```

Chỉ so sánh với đơn cuối cùng được giữ. Một mã xuất hiện lại sau mã khác không bị gộp. Trên mẫu ban đầu: giữ A B C E F I, bỏ D G H, trả về 3. Không dùng set vì sẽ làm mất những lần xuất hiện không liền nhau.

### Đảo thứ tự

```
left = 0
right = len(orders) - 1
trong khi left < right:
    hoán đổi orders[left] và orders[right]
    left += 1
    right -= 1
```

Có floor(n/2) lần hoán đổi, 2 lần gán list mỗi lần. Danh sách rỗng hoặc một đơn không vào vòng lặp. Đảo hai lần khôi phục đúng thứ tự.

## 6. So sánh remove từng đơn với dồn tại chỗ

### Dùng remove trong vòng lặp

- remove phải tìm phần tử, sau đó dịch tất cả phần tử phía sau vị trí bị xóa sang trái một ô.
- Xóa trong lúc duyệt trực tiếp còn có thể bỏ sót phần tử liên tiếp. Kể cả đã tránh lỗi bỏ sót và duyệt đúng, chi phí xóa vẫn cao.
- Xóa một đơn ở giữa/đầu tốn O(n) trong trường hợp xấu; xóa k đơn có thể tốn O(kn), và nếu k tỷ lệ với n, tổng O(n²).
- Ví dụ trên 9 đơn mẫu, xóa B tại chỉ số 1 cần dịch 7 phần tử. Sau đó E ở chỉ số 3 trong danh sách còn 8 đơn, cần dịch 4 phần tử. Tổng 11 phần tử bị dịch; chưa tính tìm kiếm của remove.
- Với 200.000 đơn xen kẽ MOI/HUY, MOI đứng đầu, xóa 100.000 đơn HUY theo thứ tự từ trái sang phải làm dịch 199998 + 199996 + ... + 0 = 9.999.900.000 vị trí.

### Dùng compact + del

- Quét n đơn đúng một lượt; mỗi đơn MOI cần tối đa 2 phép gán vào list. Khi không phải di chuyển thì 0 phép gán.
- 9 đơn mẫu cần 6 lần hoán đổi, tức 12 lần gán. Không có phép dịch hàng loạt phần sau.
- Với 200.000 đơn xen kẽ MOI/HUY, có 99.999 lần hoán đổi, tức 199.998 lần gán, sau đó xóa đuôi 100.000 đơn một lần.
- del orders[k:] chỉ xóa đoạn cuối; Python phải giải phóng các tham chiếu bị xóa (chi phí tuyến tính theo số phần tử bị xóa), nhưng không dịch các phần tử MOI ở đầu vì không có phần tử nào phía sau đoạn xóa.
- Do đó tổng thời gian O(n). Bộ nhớ phụ của thuật toán là O(1) ngoài bộ nhớ nội bộ mà Python có thể dùng cho việc xóa lát cắt.
- Số lần gán ở n nhỏ không nhất thiết thấp hơn số lần dịch: ưu điểm là chi phí tăng tuyến tính thay vì bậc hai khi n lớn.

## 7. Big-O

| Thao tác | Thời gian | Bộ nhớ phụ thuật toán |
|---|---|---|
| Xem | O(n) | O(1) (không tính output) |
| Nhận | O(1) khấu hao (append list) | O(1) ngoài vùng list được cấp phát |
| Hủy | O(n) | O(1) |
| compact | O(n) | O(1) |
| drop_cancelled | O(n) | O(1) ngoài nội bộ del |
| merge_duplicates | O(n) | O(1) ngoài nội bộ del |
| reverse_in_place | O(n) | O(1) |
| remove từng đơn hủy trong trường hợp xấu | O(n²) | tùy cách duyệt |

Giả sử mã đơn có độ dài cố định và dữ liệu mỗi đơn có kích thước cố định.

## 8. Kiểm thử

Bộ kiem_tra.py lấy từ repository bài 03, giữ nguyên không sửa:
1. ĐẠT — compact giữ thứ tự MOI, HUY về cuối.
2. ĐẠT — bỏ đơn hủy tại chỗ.
3. ĐẠT — gộp đơn trùng liền nhau.
4. ĐẠT — đảo bằng hai chỉ số.
5. ĐẠT — nhận, hủy và dữ liệu sai.
6. ĐẠT — 200.000 đơn trong giới hạn 2 giây (bỏ 100.000 đơn HUY; thêm kiểm tra gộp 30.000 đơn).
7. ĐẠT — tự chạy main.py với dữ liệu đúng/sai.

Kiểm tra bổ sung 1.020 bộ dữ liệu với n từ 0 đến 50, gồm danh sách rỗng, một phần tử và dữ liệu ngẫu nhiên; xác minh kết quả, thứ tự, danh tính của list và đối tượng đơn khi compact. Tất cả đạt.

Kết quả chính thức: 7/7 mục đạt.
