# PHÂN TÍCH LỖI — PRODUCT BROWSER (TIKI)

## 1. Chạy tay mã nguồn hiện tại (Legacy Code)

Quy ước: `H` = Trang chủ, `D` = Điện thoại, `I` = iPhone 15, `O` = Ốp lưng, `S` = Sạc dự phòng. Trong mỗi stack, phần tử bên phải là đỉnh (phần tử được `pop()` trước).

| Bước | Thao tác | Trang hiện tại | `_back` | `_forward` |
|---|---|---|---|---|
| 0 | Khởi tạo | H | [] | [] |
| 1 | visit(D) | D | [H] | [] |
| 2 | visit(I) | I | [H, D] | [] |
| 3 | visit(O) | O | [H, D, I] | [] |
| 4 | back() lần 1 | I | [H, D] | [O] |
| 5 | back() lần 2 | D | [H] | [O, I] |
| 6 | forward() | I | [H] | [O] |
| 7 | back() | H | [] | [O, I] |
| 8 | visit(S) | S | [H] | [O, I] |
| 9 | forward() | I | [H] | [O] |
| 10 | back() trong vòng lặp, lần 1 | H | [] | [O, I] |
| 11 | back() trong vòng lặp, lần 2 | H (không đổi do lỗi) | [] | [O, I, H] |
| 12–13 | back() lần 3 và 4 | Không thực hiện | — | — |

Bước 11 phát sinh `IndexError: pop from empty list`. Mã cũ đã thêm H vào `_forward` trước khi lỗi xảy ra, nên không chỉ làm chương trình dừng mà còn thay đổi stack không hợp lệ.

Dòng `Quay lại: Trang chủ` sai vì tại bước 6, `forward()` lấy I ra khỏi `_forward` nhưng không lưu D vào `_back`. Do đó, lần `back()` kế tiếp chỉ còn H để lấy, thay vì D.

## 2. Sửa forward() và chạy tay lại dòng sai

```python
def forward(self):
    if self._forward:
        self._back.append(self._current)
        self._current = self._forward.pop()
    return self._current
```

Chạy tay từ trạng thái sau hai lần quay lại:

| Thao tác | Trang hiện tại | `_back` | `_forward` |
|---|---|---|---|
| Sau hai lần back() | D | [H] | [O, I] |
| forward() đã sửa | I | [H, D] | [O] |
| back() | D | [H] | [O, I] |

Dòng sai trước đó nay in đúng `Quay lại: Điện thoại`.

## 3. Sửa visit()

Khi mở trang mới sau khi quay lại, nhánh lịch sử tiến tới cũ không còn hợp lệ. Mã cũ không xóa `_forward`, nên vẫn có thể mở lại iPhone 15 sau khi đã chuyển sang Sạc dự phòng.

```python
def visit(self, page):
    self._back.append(self._current)
    self._current = page
    self._forward.clear()
```

Từ D với `_back = [H]`, `_forward = [O, I]`, gọi `visit(S)` sẽ tạo trạng thái S, `_back = [H, D]`, `_forward = []`. Gọi `forward()` sau đó giữ nguyên S.

## 4. Sửa back()

Ở Trang chủ khi không còn lịch sử quay lại, `_back` rỗng. Gọi `pop()` trên list rỗng gây `IndexError`. Cần kiểm tra stack trước khi thực hiện cả hai thao tác thay đổi trạng thái.

```python
def back(self):
    if self._back:
        self._forward.append(self._current)
        self._current = self._back.pop()
    return self._current
```

Sau khi đã sửa cả ba phương thức, từ S với `_back = [H, D]` và `_forward = []`:

| Thao tác | Trang hiện tại | `_back` | `_forward` |
|---|---|---|---|
| back() lần 1 | D | [H] | [S] |
| back() lần 2 | H | [] | [S, D] |
| back() lần 3 | H | [] | [S, D] |
| back() lần 4 | H | [] | [S, D] |

Không có ngoại lệ; khi stack rỗng, cả hai stack và trang hiện tại đều giữ nguyên.

## 5. So sánh với DescriptionEditor (hoàn tác và làm lại)

| ProductBrowser | DescriptionEditor (theo chức năng) | Ý nghĩa |
|---|---|---|
| visit(page) | Thao tác chỉnh sửa mới | Lưu trạng thái hiện tại vào stack lịch sử và xóa stack làm lại |
| back() | undo() | Lưu trạng thái hiện tại vào stack làm lại và lấy trạng thái trước đó |
| forward() | redo() | Lưu trạng thái hiện tại vào stack hoàn tác và lấy trạng thái tiếp theo |
| current() | Đọc nội dung hiện tại | Trả về trạng thái đang sử dụng |
| `_back` | Stack undo | Lưu trạng thái trước đó |
| `_forward` | Stack redo | Lưu trạng thái có thể khôi phục |

Cả hai sử dụng hai stack theo nguyên tắc LIFO (vào sau, ra trước). Khác biệt là ProductBrowser lưu trang đang xem, còn DescriptionEditor lưu trạng thái nội dung mô tả. Tên phương thức chỉnh sửa và đọc nội dung của DescriptionEditor không được cung cấp trong đề, nên bảng đối chiếu theo chức năng, không giả định tên cụ thể.

## 6. Bốn bộ dữ liệu kiểm thử

Mỗi bộ tạo một `ProductBrowser("Trang chủ")` mới. H là Trang chủ.

| STT | Trường hợp | Dữ liệu/thao tác | Kết quả mong đợi |
|---|---|---|---|
| 1 | Quay lại khi chưa mở trang | back(), back(), forward() | H, H, H; hai stack vẫn rỗng |
| 2 | Tiến tới khi chưa quay lại | visit(A), forward(), forward(), back(), forward(), back() | Trang A sau visit; các lần điều hướng trả A, A, H, A, H |
| 3 | Quay lại hết rồi tiến tới hết | visit(A), visit(B), visit(C); back() 4 lần; forward() 4 lần | Back: B, A, H, H. Forward: A, B, C, C |
| 4 | Mở trang mới xen giữa | visit(D), visit(I), visit(O), back(), back(), forward(), back(), visit(S), forward(), back() 4 lần | Back: I, D; forward: I; back: D; sau visit(S), forward vẫn S; back: D, H, H, H. Lịch sử tiến tới cũ bị xóa |

Các trường hợp trên được hiện thực trong `test_xem_san_pham.py`.

## 7. Độ phức tạp Big-O

Gọi k là số phần tử trong `_forward` trước khi `visit()`; n là tổng số mục lịch sử đang lưu.

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---|---|
| visit(page) | O(k + 1) khấu hao, tức O(k) nếu k tăng; O(1) khấu hao nếu stack tiến tới rỗng | O(1) theo thuật toán, ngoài dung lượng stack |
| back() | O(1) khấu hao | O(1) |
| forward() | O(1) khấu hao | O(1) |
| current() | O(1) | O(1) |

`append()` trên list Python là O(1) khấu hao; `pop()` ở cuối list cũng là O(1) khấu hao. Một lần thay đổi kích thước vùng nhớ list có thể tốn O(n). `clear()` phải giải phóng các tham chiếu đến k phần tử nên có chi phí O(k), không phải luôn O(1). Tổng bộ nhớ lưu lịch sử là O(n), không tính bộ nhớ bên trong các đối tượng trang.

## 8. Cách chạy

```bash
python xem_san_pham.py
pytest -q
```

Kết quả Console mong đợi:

```text
Quay lại 2 lần: iPhone 15 -> Điện thoại
Tiến tới: iPhone 15
Quay lại: Điện thoại
Mở trang mới rồi tiến tới: Sạc dự phòng
Quay lại 4 lần: Trang chủ
```

Kịch bản chạy thử được đặt trong `if __name__ == "__main__":` để không tự in khi pytest import lớp. Tên lớp và các phương thức được giữ nguyên. Bốn test đi kèm là test tự viết theo đề bài; không phải bộ test gốc của LMS (chưa được cung cấp).
