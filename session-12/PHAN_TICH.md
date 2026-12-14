# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Đinh Quang Hào (kiểm tra lại trước khi nộp)
- **Lớp:** [Sinh viên điền]
- **Link repository:** [Sinh viên điền sau khi tạo repository]
- **Máy đo tham khảo:** AMD EPYC 9V74, Linux x86_64, Python 3.13.5 (môi trường chạy kiểm thử của ChatGPT, không phải máy sinh viên).
- **Máy đo chính thức:** [Sinh viên chạy chức năng 10 trên máy mình và thay bảng dưới đây trước khi nộp].

## 1. Lựa chọn cấu trúc dữ liệu

Quy ước: n là số phần tử của cấu trúc đang xét; với trạm sạc, n là tổng số xe chờ. b là số bậc giá đi qua, h là số thao tác lịch được lưu.

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue với head, tail, _size | enqueue/dequeue O(1); tìm trùng O(n) | FIFO; không dịch dữ liệu, cập nhật kích thước trực tiếp | list.pop(0) phải dịch O(n); deque không đáp ứng yêu cầu tự cài node |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và bộ đếm liên tiếp | Gọi xe O(1) | Giữ FIFO trong từng hàng, nhường xe thường sau 3 xe ưu tiên khi có xe thường | Một hàng duy nhất cần tìm xe theo ưu tiên; ưu tiên tuyệt đối có thể gây bỏ đói xe thường |
| Xe rời hàng chờ (FR-07) | Duyệt node với current và prev | Tìm O(n), nối lại O(1) | Xóa được ở mọi vị trí, không dịch phần tử | dict/set tra cứu nhanh bị cấm; list phải dịch phần tử khi xóa |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list và hai LinkedStack | Đặt/hủy O(n); undo/redo tùy thao tác | list biểu diễn thứ tự lượt, stack LIFO lưu thao tác và vị trí hủy | Sao chép toàn bộ lịch mỗi lần tốn O(n) bộ nhớ mỗi thao tác; một stack không đủ lưu hai chiều lịch sử |
| Danh sách 5 xe vừa gọi (FR-06) | deque(maxlen=5) | append O(1) | Tự bỏ xe cũ nhất khi đầy, giữ thứ tự cũ trước | list tự kiểm tra kích thước và pop(0); tuy giới hạn 5 khiến chi phí bị chặn, code dài hơn |
| Tính tiền theo bậc (FR-08) | list các tuple và đệ quy theo chỉ số | O(b) | Bảng giá linh hoạt, không hard-code số bậc, đúng FR-08 | for/while trái yêu cầu; hard-code ba bậc không dùng được bảng giá khác |
| Đo hiệu năng (FR-09) | list, LinkedQueue, deque | Lấy hết lần lượt O(n²), O(n), O(n) | So sánh cùng số phần tử, bỏ chi phí khởi tạo khỏi thời gian đo | Đo cả khởi tạo làm sai phạm vi yêu cầu |
| Menu (FR-10) | Vòng lặp và if/elif | Điều hướng O(1); nghiệp vụ tùy chức năng | Điều phối lời gọi module, tách giao diện khỏi nghiệp vụ | Nhúng nghiệp vụ trực tiếp vào menu gây lặp và khó test |
| Báo cáo (FR-11) | list, duyệt tuần tự | Lọc phiên O(n) | Giữ thứ tự, không sửa dữ liệu đầu vào | Xóa trong khi duyệt có thể bỏ sót phiên, tạo chi phí dịch phần tử |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O thời gian (xấu nhất, theo mô hình thuật toán) | Lý do |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Thêm node tại tail, cập nhật head khi rỗng |
| LinkedQueue.dequeue | O(1) | Chuyển head sang node kế, đặt tail None khi rỗng |
| LinkedQueue.peek / size / is_empty | O(1) | Đọc thuộc tính |
| LinkedQueue.to_list | O(n) | Duyệt toàn bộ node, tạo list kết quả |
| LinkedQueue.roi_hang | O(n) | Tìm tuyến tính, nối lại node tại vị trí tìm được |
| LinkedStack.push / pop / peek / size / is_empty | O(1) | Chỉ thao tác tại head hoặc đọc thuộc tính |
| LinkedStack.clear | O(1) theo số phép gán của thuật toán | Đặt head = None, _size = 0; CPython có thể thu hồi chuỗi node với chi phí O(h) |
| LichSac.dat_lich | O(n) | Kiểm tra trùng bằng list; append trung bình O(1) |
| LichSac.huy_lich | O(n) | Tìm vị trí và dịch các phần tử sau nó |
| LichSac.hoan_tac (thao tác đặt) | O(1) | pop cuối list, chuyển thao tác giữa hai stack |
| LichSac.hoan_tac (thao tác hủy) | O(n) | insert lại vị trí đã lưu |
| LichSac.lam_lai | O(n) | Hủy ở vị trí bất kỳ có thể dịch O(n); làm lại đặt là O(1) trung bình |
| TramSac.xe_den | O(n) | Duyệt tối đa cả hai hàng để chống trùng |
| TramSac.goi_xe | O(1) | Kiểm tra hai đầu hàng, bộ đếm và append vào deque |
| TramSac.roi_hang | O(n) | Tìm lần lượt trong hai hàng |
| TramSac.so_xe_cho | O(1) | Đọc kích thước của hai hàng |
| tien_sac | O(b) | Mỗi lời gọi xử lý một bậc giá |
| do_goi_het (mỗi n) | O(n²) | list.pop(0) phải dịch nhiều phần tử khi lấy hết; hai cách còn lại O(n) |
| bo_phien_xong | O(n) | Kiểm tra trạng thái mỗi phiên đúng một lần |

Bộ nhớ phụ của enqueue/dequeue, tìm/xóa node và gọi xe là O(1), không tính dữ liệu đang lưu. Hai hàng dùng tổng O(n) node. Lịch sạc cần O(n+h) bộ nhớ lưu lịch và lịch sử. Đệ quy tính tiền cần O(b) stack lời gọi; lọc phiên cần tối đa O(n) chỗ cho list kết quả. Chi phí giải phóng node khi clear và hủy redo phụ thuộc runtime; độ phức tạp các thao tác lịch ở bảng xét mô hình thao tác con trỏ theo đề.

## 3. Số đo hiệu năng

**Số đo tham khảo thực tế trong môi trường ChatGPT, chưa phải số đo trên máy sinh viên.** Chạy lại `python main.py`, chọn 10 và thay bảng, thông tin CPU/OS/Python cùng nhận xét bằng kết quả trên máy cá nhân.

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 20.7 | 2.9 | 0.7
40000 | 93.9 | 5.8 | 1.5
80000 | 322.1 | 11.2 | 1.9
```

Trong lần đo này, khi n gấp đôi, list tăng khoảng 4,54 rồi 3,43 lần; LinkedQueue tăng 2,00 rồi 1,93 lần; deque tăng 2,14 rồi 1,27 lần. List phải dời phần tử sau mỗi lần pop(0), nên tổng chi phí O(n²); LinkedQueue và deque lấy đầu O(1), tổng O(n). Thời gian deque nhỏ nên sai số đo và làm tròn 0,1 ms ảnh hưởng đáng kể đến tỷ lệ. VoltGo dùng LinkedQueue cho hai hàng theo yêu cầu tự cài và deque cho lịch sử giới hạn 5 xe.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O thời gian | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Cộng kwh của mọi phiên, kể cả chưa xong; danh sách rỗng trả 0. Bộ nhớ phụ O(1). Giả định dữ liệu đúng schema |
| ai_bo_phien_xong | Sai | O(n²) xấu nhất | remove khi đang duyệt làm đổi vị trí, có thể bỏ sót hai phiên xong liên tiếp; sửa đầu vào. Dùng bo_phien_xong thay thế |
| ai_dem_luot | Đúng về kết quả, kém hiệu năng | O(n²) | Mỗi lượt tạo list biển số đã có; với mỗi biển số mới lại count trên toàn bộ đầu vào. Bộ nhớ phụ tối đa O(n). Giữ cho dữ liệu nhỏ, không dùng cho báo cáo quy mô lớn nếu chưa tối ưu |

Bản sửa bo_phien_xong tạo list mới bằng cách lọc mỗi phiên một lần, giữ thứ tự và không sửa list đầu vào. Không deep-copy từng dict vì yêu cầu chỉ cần list mới.

## 5. Kiểm chứng

- Bộ test công khai gốc: 9/9 đạt, không sửa file.
- Bộ test biên khôi phục FR-04: 11/11 đạt; sử dụng assert và try/except.
- Kiểm tra bổ sung: pin 19/20, trùng biển số, chuỗi 3 ưu tiên – 1 thường, lịch sử 5 xe, xóa xe, các mốc giá và bảng giá tùy chỉnh, lọc phiên xong liên tiếp, menu có dữ liệu sai và chức năng 10 đều đạt trong môi trường kiểm thử.
- Chưa chạy bộ kiểm tra ẩn hoặc các bản mã cố ý sai chính thức của giảng viên.
- Starter-kit tải lên bị lỗi giải nén riêng test_cua_toi.py; file đó được viết lại dựa trên FR-04. Các file Python khác giữ nguyên phần có sẵn, chỉ thay pass sau HOAN_THIEN.
