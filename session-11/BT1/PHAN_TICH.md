# PHÂN TÍCH VÀ THIẾT KẾ — ZALO DRAFT UNDO CLI

## 1. Cấu trúc dữ liệu

- `Draft.words`: danh sách từ theo thứ tự xuất hiện.
- `ArrayStack._items`: list, đỉnh ở cuối; tuân theo LIFO (vào sau, ra trước).
- `undo_stack`: các thao tác đã thực hiện, có thể hoàn tác.
- `redo_stack`: các thao tác đã hoàn tác, có thể làm lại.
- Mỗi thao tác là tuple `(loai, tu)`, với loại `"gõ"` hoặc `"xóa"`. Cần lưu từ đã xóa để phục hồi chính xác.
- Khi khởi động, gọi `type_word` lần lượt với `Chào`, `anh`, `Hùng` để cả ba từ nằm trong lịch sử.

## 2. Input/Output và dữ liệu lỗi

| Chức năng | Input | Output bình thường | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem | `1` | `Tin nhắn: Chào anh Hùng` (hoặc `Tin nhắn: (trống)`) | Không có |
| 2. Gõ | `2`, sau đó một từ | `Tin nhắn: ...` | `Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự` |
| 3. Xóa | `3` | `Đã xóa "Hùng". Tin nhắn: Chào anh` | `Lỗi: Tin nhắn đang trống` |
| 4. Hoàn tác | `4` | `Đã hoàn tác (gõ "Lan"). Tin nhắn: Chào anh` hoặc thông báo hoàn tác xóa | `Lỗi: Không có thao tác để hoàn tác` |
| 5. Làm lại | `5` | `Đã làm lại (xóa "Hùng"). Tin nhắn: Chào anh` | `Lỗi: Không có thao tác để làm lại` |
| 6. Thoát | `6` | `Đã lưu bản nháp. Tạm biệt!` | Không có |
| Menu sai | `x`, `0`, `7`, rỗng... | Không đổi dữ liệu | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

Lớp nghiệp vụ trả dữ liệu hoặc phát sinh ngoại lệ, không trực tiếp nhập/xuất. Menu bắt `ValueError` và in tiền tố `Lỗi: `. Thông báo lưu khi thoát theo đề; không yêu cầu lưu xuống tệp nên dữ liệu chỉ nằm trong bộ nhớ.

## 3. Luồng xử lý (mã giả)

```text
Khởi tạo Draft
Gõ lần lượt Chào, anh, Hùng qua type_word
Lặp:
    In menu và đọc lựa chọn
    1: in nội dung
    2: đọc từ; kiểm tra; thêm từ; push (gõ, từ) vào Undo; xóa Redo
    3: nếu trống báo lỗi; nếu không pop từ cuối;
       push (xóa, từ) vào Undo; xóa Redo
    4: nếu Undo rỗng báo lỗi;
       pop thao tác từ Undo; thực hiện thao tác nghịch đảo; push vào Redo
    5: nếu Redo rỗng báo lỗi;
       pop thao tác từ Redo; thực hiện lại thao tác; push vào Undo
    6: in lời chào và kết thúc
    Khác: báo lựa chọn sai
    Nếu gặp ValueError: in thông báo lỗi rồi tiếp tục menu
```

| Thao tác gốc | Undo (nghịch đảo) | Redo (thực hiện lại) |
|---|---|---|
| Gõ từ X | Bỏ từ cuối X | Thêm X vào cuối |
| Xóa từ X | Thêm lại X vào cuối | Bỏ từ cuối X |

Undo/Redo không gọi trực tiếp các hàm gõ/xóa vì các hàm ấy xóa Redo. Chỉ thao tác gõ/xóa mới thành công mới xóa Redo; thao tác lỗi không làm thay đổi tin nhắn hoặc lịch sử.

## 4. Sơ đồ hai ngăn xếp theo màn hình mẫu

Ký hiệu `G(X)` = gõ X, `X(X)` = xóa X. Các ô được vẽ từ đáy (trái) đến đỉnh (phải); ô ngoài cùng bên phải là đỉnh.

```text
Khởi tạo: Chào anh Hùng
Undo: đáy [G(Chào)] [G(anh)] [G(Hùng)] <- đỉnh
Redo: rỗng

1. Xem: Chào anh Hùng
Undo: đáy [G(Chào)] [G(anh)] [G(Hùng)] <- đỉnh
Redo: rỗng

3. Xóa Hùng: Chào anh
Undo: đáy [G(Chào)] [G(anh)] [G(Hùng)] [X(Hùng)] <- đỉnh
Redo: rỗng

2. Gõ Lan: Chào anh Lan
Undo: đáy [G(Chào)] [G(anh)] [G(Hùng)] [X(Hùng)] [G(Lan)] <- đỉnh
Redo: rỗng

4. Hoàn tác gõ Lan: Chào anh
Undo: đáy [G(Chào)] [G(anh)] [G(Hùng)] [X(Hùng)] <- đỉnh
Redo: đáy [G(Lan)] <- đỉnh

4. Hoàn tác xóa Hùng: Chào anh Hùng
Undo: đáy [G(Chào)] [G(anh)] [G(Hùng)] <- đỉnh
Redo: đáy [G(Lan)] [X(Hùng)] <- đỉnh

5. Làm lại xóa Hùng: Chào anh
Undo: đáy [G(Chào)] [G(anh)] [G(Hùng)] [X(Hùng)] <- đỉnh
Redo: đáy [G(Lan)] <- đỉnh

2. Gõ ơi: Chào anh ơi
Undo: đáy [G(Chào)] [G(anh)] [G(Hùng)] [X(Hùng)] [G(ơi)] <- đỉnh
Redo: rỗng (G(Lan) bị loại)
```

## 5. Edge cases

1. Undo xóa: lưu chính từ đã xóa trong tuple, dùng append để phục hồi.
2. Gõ hoặc xóa mới sau Undo: xóa Redo; lần làm lại tiếp theo báo lỗi. Gõ sai hoặc xóa khi rỗng không xóa Redo.
3. Undo hết: `words` rỗng, `text()` trả `(trống)`. Undo tiếp báo lỗi; Redo vẫn dùng được.
4. Peek: trả `_items[-1]`, không lấy phần tử, gọi hai lần cho cùng kết quả và size không đổi; peek/pop khi rỗng báo `IndexError("ngăn xếp rỗng")`.
5. Nhập sai: strip hai đầu theo đặc tả mã khung; từ dài 1–20 ký tự và không chứa ký tự khoảng trắng bên trong (kể cả tab). Menu sai hoặc xóa khi trống không làm chương trình dừng.

## 6. Độ phức tạp Big-O

| Phép toán | Đỉnh cuối list | Đỉnh đầu list |
|---|---|---|
| Push | `append`: O(1) khấu hao | `insert(0, value)`: O(n) |
| Pop | `pop()`: O(1) khấu hao | `pop(0)`: O(n) |
| Peek | `[-1]`: O(1) | `[0]`: O(1) |
| Size / is_empty | O(1) | O(1) |

Đỉnh đầu buộc các phần tử phía sau phải dịch chuyển; đỉnh cuối tránh chi phí này. Append có thể phải cấp phát lại mảng, nên O(1) là chi phí khấu hao, không phải mọi lần đều O(1).

Undo và Redo thực hiện số hữu hạn thao tác cuối list nên O(1) khấu hao (không kể in nội dung). Gõ kiểm tra O(k) với k là chiều dài đầu vào, xóa/gõ mới có thể tốn O(r) khi giải phóng r thao tác Redo cũ; bản thân việc gán ngăn xếp mới là O(1). Hiển thị bằng join tốn O(L), L là tổng số ký tự của tin nhắn. Bộ nhớ O(n + h), với n là số từ và h là tổng số thao tác trong hai stack, tính theo số phần tử.
