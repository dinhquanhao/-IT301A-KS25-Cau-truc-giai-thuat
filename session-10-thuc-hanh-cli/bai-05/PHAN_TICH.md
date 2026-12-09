# PHÂN TÍCH LỖI – CHỒNG PHIẾU XUẤT KHO TIKI

## 1. Chạy tay mã hiện tại

Ngăn xếp hoạt động theo LIFO (Last In, First Out): phiếu vào sau được lấy ra trước. Đỉnh ngăn xếp là `head`.

Sau ba lần `push`:

```text
head
  |
  v
[PX03 | next] --> [PX02 | next] --> [PX01 | None]
_size = 3
```

| Thao tác | Kết quả trả về | Chuỗi từ head | _size |
|---|---|---|---:|
| Khởi tạo | — | None | 0 |
| push("PX01") | — | PX01 → None | 1 |
| push("PX02") | — | PX02 → PX01 → None | 2 |
| push("PX03") | — | PX03 → PX02 → PX01 → None | 3 |
| pop() lần 1 | PX03 | PX03 → PX02 → PX01 → None | 3 |
| pop() lần 2 | PX03 | PX03 → PX02 → PX01 → None | 3 |
| peek() | PX03 | PX03 → PX02 → PX01 → None | 3 |
| pop() lần 3 | PX03 | PX03 → PX02 → PX01 → None | 3 |
| is_empty() | False | PX03 → PX02 → PX01 → None | 3 |
| peek() cuối | PX03 | PX03 → PX02 → PX01 → None | 3 |

Sau lần pop đầu tiên, `head` vẫn trỏ tới PX03. Mã cũ chỉ đọc `self.head.value` rồi trả về, không chuyển `head` và không giảm `_size`. Vì thế mọi lần pop tiếp theo vẫn đọc PX03, các phiếu cũ không tới lượt và số phiếu luôn là 3.

## 2. Sửa phương thức pop

```python
def pop(self):
    if self.head is None:
        raise IndexError("ngăn xếp rỗng")
    value = self.head.value
    self.head = self.head.next
    self._size -= 1
    return value
```

Thứ tự thực hiện:

1. Kiểm tra ngăn xếp rỗng trước khi truy cập nút.
2. Lưu giá trị của nút đầu vào `value`.
3. Chuyển `head` sang nút kế tiếp (`self.head = self.head.next`).
4. Giảm `_size` đi 1 (`self._size -= 1`).
5. Trả về giá trị đã lưu.

Hai dòng cần thêm là dòng chuyển `head` và dòng giảm `_size`, đặt sau khi đọc giá trị và trước `return`.

Nếu chuyển `head` trước khi đọc `self.head.value`, chương trình sẽ trả PX02 thay vì PX03. Nếu chỉ có một nút, `head` trở thành `None`, việc đọc `self.head.value` sẽ gây `AttributeError`. Vì vậy cần lưu giá trị của nút cũ trước khi chuyển `head` (hoặc giữ riêng tham chiếu tới nút cũ).

Sau pop đầu tiên đã sửa:

```text
head
  |
  v
[PX02 | next] --> [PX01 | None]
_size = 2
Giá trị trả về: PX03
```

## 3. Vòng đời nút PX03

Sau khi chuyển `head` sang PX02, ngăn xếp không còn tham chiếu đến nút PX03. Trong kịch bản này không có tham chiếu bên ngoài giữ nút đó; biến `value` chỉ giữ mã phiếu, không giữ đối tượng Node. Nút PX03 trở thành đối tượng không còn được tham chiếu và đủ điều kiện được thu hồi bộ nhớ. Trong CPython, cơ chế đếm tham chiếu thường giải phóng nút ngay khi số tham chiếu về 0; các triển khai Python khác không nhất thiết thu hồi ngay. Nếu bên ngoài còn giữ tham chiếu đến nút, nó chưa được giải phóng.

## 4. Sửa phương thức peek

```python
def peek(self):
    if self.head is None:
        raise IndexError("ngăn xếp rỗng")
    return self.head.value
```

Theo đặc tả, peek trên chồng rỗng phải báo `IndexError` với đúng thông báo, không được trả `None`. Ví dụ màn hình gọi `stack.peek().upper()` để hiển thị mã phiếu: nếu peek trả `None`, thao tác gây `AttributeError` thay vì đi vào nhánh xử lý `IndexError` để hiển thị thông báo hết phiếu. Ngoài ra `None` có thể gây nhập nhằng nếu được lưu như một giá trị phiếu. Peek không thay đổi `head` hay `_size`.

## 5. Độ phức tạp Big-O

| Phương thức | Thời gian | Bộ nhớ phụ mỗi lần gọi |
|---|---|---|
| push | O(1) | O(1), tạo một Node |
| pop | O(1) | O(1) |
| peek | O(1) | O(1) |
| size | O(1) | O(1) |
| is_empty | O(1) | O(1) |

Mỗi thao tác chỉ truy cập hoặc cập nhật một số lượng cố định thuộc tính. `_size` giúp đọc số phiếu ngay lập tức thay vì duyệt toàn bộ n nút với thời gian O(n). Cần duy trì bất biến `_size` bằng đúng số nút có thể đi tới từ `head`, và `head is None` khi và chỉ khi `_size == 0`. Tổng bộ nhớ lưu n phiếu là O(n).

## 6. Bốn bộ dữ liệu thử

| STT | Trường hợp | Thao tác | Kết quả mong đợi |
|---|---|---|---|
| 1 | Chồng một phiếu | push(PX01), peek(), pop() | peek và pop đều trả PX01; size = 0, is_empty = True, head = None sau pop. |
| 2 | Pop trên chồng rỗng | Khởi tạo, pop(), peek() | Cả pop và peek đều báo IndexError("ngăn xếp rỗng"); trạng thái vẫn rỗng, size = 0. |
| 3 | Push sau khi pop hết | push(PX01), push(PX02), push(PX03), pop() ba lần, push(PX04), peek(), pop() | Ba pop đầu lần lượt PX03, PX02, PX01; sau push mới size = 1; peek và pop trả PX04; cuối cùng rỗng, size = 0. |
| 4 | Peek hai lần liên tiếp | push(PX01), push(PX02), peek(), peek() | Cả hai lần trả PX02; head không đổi, size vẫn 2; pop sau đó lần lượt PX02, PX01. |

## 7. So sánh SlipStack và ArrayStack

ArrayStack sử dụng list Python, đỉnh ở cuối, với append(), pop() và truy cập phần tử cuối.

| Tiêu chí | SlipStack (chuỗi nút) | ArrayStack (list Python) |
|---|---|---|
| Push | O(1) | O(1) khấu hao; O(n) trường hợp phải cấp phát lại và sao chép |
| Pop | O(1) | O(1) khấu hao ở cuối; có thể O(n) khi thu nhỏ vùng cấp phát |
| Peek | O(1) | O(1) |
| Size | O(1) với _size | O(1) với len(list) |
| Tổng bộ nhớ | O(n) | O(n) |
| Bộ nhớ thêm | Mỗi phiếu có một đối tượng Node và tham chiếu next; stack lưu head và _size | Mảng tham chiếu liên tiếp, có thể cấp phát dư capacity; không cần Node hay next cho từng phiếu |

SlipStack không cần dịch chuyển hoặc sao chép cả dãy khi thêm/xóa nút đầu. ArrayStack thường tiết kiệm bộ nhớ và có tính cục bộ bộ nhớ tốt hơn trong CPython, nhưng có thể phải cấp phát lại. Trong bài này phải chọn SlipStack vì yêu cầu cài bằng chuỗi nút, không dùng list để lưu phiếu.

## 8. Kết quả mong đợi của kịch bản đề bài

```text
Xử lý: PX03 PX02 | còn 1 phiếu, trên cùng: PX01
Xử lý: PX01 | rỗng: True | còn 0 phiếu
Xem chồng rỗng: ngăn xếp rỗng
```

Kịch bản minh họa được đặt trong `if __name__ == "__main__"` để không tự chạy khi pytest import lớp. Tên lớp, phương thức, thuộc tính và thông báo lỗi được giữ nguyên. Bộ kiểm thử đi kèm được viết theo bốn trường hợp đề bài, không phải bộ test gốc của LMS.
