# Phân tích lỗi danh sách phát

## 1. Chạy tay `count()` cũ

Danh sách ban đầu: `ZM001 -> ZM002 -> ZM003 -> ZM004 -> None`. `total` bắt đầu bằng 0. Điều kiện cũ là `current.next is not None`.

| Vòng | `current` lúc kiểm tra | Điều kiện | `total` sau thân vòng | `current` sau bước tiến |
|---:|---|---|---:|---|
| 1 | ZM001 | Đúng (next là ZM002) | 1 | ZM002 |
| 2 | ZM002 | Đúng (next là ZM003) | 2 | ZM003 |
| 3 | ZM003 | Đúng (next là ZM004) | 3 | ZM004 |
| — | ZM004 | Sai (next là `None`) | 3 | ZM004 |

Vòng lặp dừng khi `current` đang ở node `ZM004`, node cuối. Node cuối chưa được đếm vì thân vòng chỉ chạy khi `current.next` khác `None`.

Điều kiện đúng là `while current is not None:`. Như vậy mỗi node, bao gồm node cuối, được xử lý. Với danh sách rỗng, `current` là `None` ngay từ đầu nên thân vòng không chạy; `empty.count()` trả về 0 mà không truy cập thuộc tính `.next` của `None`. Lỗi cũ xảy ra vì vòng lặp đánh giá `current.next` ngay cả khi `current` là `None`.

## 2. Lỗi trong `find()` cũ

Biến `self.head` đang bị dời đi sau mỗi vòng lặp qua lệnh `self.head = self.head.next`. `head` phải luôn giữ node đầu danh sách để làm lối vào danh sách. Khi gọi `find("ZM003")`, sau khi kiểm tra `ZM001` rồi `ZM002`, `head` bị gán tới node `ZM003`; các node `ZM001` và `ZM002` vẫn tồn tại trong bộ nhớ khi còn tham chiếu, nhưng từ `Playlist` không còn đường đi tới chúng vì tham chiếu duy nhất từ `head` đã bị thay thế. Kết quả là danh sách hiển thị từ đó bắt đầu ở `ZM003`.

Khi tìm `ZM999`, vòng lặp cũ làm `head` đi qua cả hai node còn lại rồi kết thúc; `position` lúc ấy là 2 và mã trả về luôn trả con số đó. Giá trị này không chứng minh bài được tìm thấy. Khi không tìm thấy, phương thức phải trả `None`.

Vòng lặp đúng dùng con trỏ phụ `current`, không sửa `self.head`:

```python
position = 0
current = self.head
while current is not None:
    if current.value == code:
        return position
    current = current.next
    position += 1
return None
```

## 3. Độ phức tạp

Cả `count` và `find` có thời gian chạy **O(n)** với `n` là số bài: `count` đi qua từng node đúng một lần; `find` đi tuần tự qua tối đa `n` node (có thể dừng sớm nếu tìm thấy). `find` cần O(1) bộ nhớ phụ vì chỉ dùng `current` và `position`; `count` cũng dùng O(1) bộ nhớ phụ.
