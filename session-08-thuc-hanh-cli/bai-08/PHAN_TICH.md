# Phân tích lỗi trình phát nhạc

## Lần chạy mã cũ

Sau `play_first()`, `current` trỏ tới `ZM001`; sau `next_song()`, nó trỏ tới `ZM002`. `prev_song()` cũ dùng lệnh `self.current = self.current.next`, vì vậy lần bấm "Bài trước" thứ nhất lại đi theo liên kết `next` tới `ZM003`. Cần đổi lệnh đó thành `self.current = self.current.prev` để đi đúng chiều.

Ở lần bấm "Bài trước" thứ hai của mã cũ, `current` đang trỏ `ZM003`. Vì `ZM003.next` là `None`, phép gán làm `current` thành `None`. Dòng `return "Đang phát: " + self.current.value` sau đó truy cập `.value` của `None`, gây `AttributeError: 'NoneType' object has no attribute 'value'`. Lúc ấy trình phát đã mất tham chiếu tới bài đang phát, nên không còn biết bài đó qua `current`. Kiểm tra biên **trước** khi gán cho phép trả thông báo và giữ nguyên `current`; kiểm tra sau phép gán là quá muộn.

Sau khi xác định `current is not None`, chỉ cần kiểm tra `current.next is None` để biết đang ở bài cuối, hoặc `current.prev is None` để biết đang ở bài đầu. Không cần so sánh với `tail` hay `head`.

Trình phát mới mở có `current is None`. `next_song()` cũ lỗi ngay ở dòng `self.current = self.current.next`, vì cố đọc `.next` của `None`. Khi danh sách rỗng, `play_first()` cũ gán `self.current = self.head` (tức `None`) rồi lỗi ở dòng `return` khi đọc `self.current.value`. Cách sửa là trả về `"Danh sách phát đang trống."` nếu `self.head is None` trước khi đọc bài đầu. Các nút `next_song()` và `prev_song()` trả về `"Chưa phát bài nào."` nếu `current is None`.

## Độ phức tạp

Sau khi phát bài đầu, mỗi lần bấm nút chỉ kiểm tra điều kiện và đi qua một liên kết `prev` hoặc `next`, nên tốn **O(1)** thời gian: số bước không phụ thuộc danh sách có 3 hay 3.000 bài. Với danh sách liên kết đơn, nút "Bài trước" phải duyệt từ `head` để tìm node có `next` trỏ tới `current`, nên tốn **O(n)** trong trường hợp xấu nhất; node hiện tại không có liên kết `prev`.
