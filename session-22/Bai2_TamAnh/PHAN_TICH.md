# Phân tích — Tâm Anh Visit Lookup CLI

## Input / Output
- Xem: không nhập thêm; in toàn bộ tuple với chỉ số từ 0; lịch rỗng không in dòng dữ liệu.
- Tra: nhập mã BS, chuẩn hóa hoa; trả đoạn [i,j), in các lượt và số j-i. Nếu i=j, in vị trí chèn. Mã sai báo lỗi.
- Thêm: nhập BS, giờ, BN; kiểm tra định dạng và trùng giờ cùng bác sĩ; trả chỉ số chèn, hoặc báo lỗi và giữ nguyên lịch.
- Thoát: in tổng số lượt và kết thúc. Menu sai báo lỗi rồi lặp lại.

## Giải thuật
Cả hai hàm khởi tạo lo=0, hi=n. Khi lo<hi, lấy mid=(lo+hi)//2. Nếu điều kiện đúng, hi=mid; nếu sai, lo=mid+1. Trả lo. Điểm khác duy nhất là first_position dùng mã tại mid >= mã cần tìm, after_last dùng >. Đoạn kết quả là [first_position, after_last).

### Chạy tay
Mỗi bộ ba là (lo,hi,mid) trước khi cập nhật.

| Mã | Hàm | Các bước | Kết quả |
|---|---|---|---|
| BS104 | first_position | (0,8,4) → (0,4,2) → (0,2,1) | 2 |
| BS104 | after_last | (0,8,4) → (5,8,6) → (5,6,5) | 5 |
| BS105 | first_position | (0,8,4) → (5,8,6) → (5,6,5) | 5 |
| BS105 | after_last | (0,8,4) → (5,8,6) → (5,6,5) | 5 |

BS104 có 3 lượt, BS105 có 0 lượt, vị trí chèn 5.

## Bẫy và độ phức tạp
BS101 có đoạn [0,2), BS112 có [6,8). BS100 trả [0,0), BS120 trả [8,8); lịch rỗng trả [0,0). Tìm một lượt rồi quét hai phía tốn O(log n+k), dễ sai biên hoặc bỏ sót lượt đầu nếu cập nhật chỉ số không đúng. Hai tìm kiếm nhị phân xác định biên và đếm trong O(log n), bộ nhớ phụ O(1); in k lượt vẫn cần O(k).

Thêm: tìm hai biên bác sĩ, rồi tìm nhị phân giờ đầu tiên >= giờ mới trong đoạn. Nếu giờ bằng nhau trong đoạn thì từ chối. Nếu không, insert tại vị trí tìm được, kể cả đầu/cuối nhóm hoặc nhóm rỗng. Tìm vị trí O(log n + log(k+1)), dịch phần tử của list O(n) trong trường hợp xấu nhất. Dữ liệu sai không thay đổi lịch. Xem toàn bộ O(n).

## Luồng
Khởi tạo lịch → in menu → đọc lựa chọn → kiểm tra và gọi hàm nghiệp vụ → in kết quả hoặc lỗi → quay lại menu; lựa chọn 4 kết thúc.
