# BT6 – Phân tích lỗi làm sạch mã khuyến mãi Xanh SM

## 1. Chạy mã hiện tại ba lần

Thực nghiệm chạy ba tiến trình Python độc lập với mã legacy nguyên bản, dùng `python -u` để hiện kết quả ngay và giới hạn mỗi lần chạy 2 giây. Hai dòng đầu thu được như sau:

```text
Lần 1
Sau khi làm sạch: ['XANH50', '', 'SANBAY', 'xanhtet', 'Giam20', 'GIAM20']
Mã mới: ['MUAXUAN', 'SANBAY', 'giam20', 'DEMMUA']
Lần 2
Sau khi làm sạch: ['', 'SANBAY', 'XANH50', 'xanhtet', 'GIAM20', 'Giam20']
Mã mới: ['DEMMUA', 'giam20', 'SANBAY', 'MUAXUAN']
Lần 3
Sau khi làm sạch: ['', 'Giam20', 'GIAM20', 'xanhtet', 'XANH50', 'SANBAY']
Mã mới: ['DEMMUA', 'MUAXUAN', 'giam20', 'SANBAY']
```

Cả ba lần đều bị dừng khi hết 2 giây, chưa in kết quả đợt lớn. Thứ tự khác nhau giữa ba lần. Python mặc định ngẫu nhiên hóa giá trị băm của chuỗi giữa các tiến trình (`PYTHONHASHSEED`); trong một tiến trình, cùng chuỗi có giá trị băm ổn định. `set` tổ chức phần tử theo bảng băm, không cam kết giữ thứ tự chèn, vì vậy `list(set(...))` không bảo đảm thứ tự xuất hiện ban đầu.

## 2. Chạy tay clean_codes cũ

Sau `strip()`, danh sách là:

```python
['XANH50', 'xanhtet', 'GIAM20', '', 'XANH50', 'Giam20', 'SANBAY', '']
```

Tập hợp thu được (thứ tự minh họa, không phải thứ tự cố định):

```python
{'XANH50', 'xanhtet', 'GIAM20', '', 'Giam20', 'SANBAY'}
```

- `xanhtet` chưa được đổi thành `XANHTET`.
- `GIAM20` và `Giam20` vẫn là hai chuỗi khác nhau do chưa chuẩn hóa hoa thường.
- `''` vẫn tồn tại do chưa kiểm tra mã rỗng.
- Chuyển set sang list làm mất bảo đảm thứ tự xuất hiện lần đầu.

## 3. Thiết kế clean_codes mới và chạy tay

```python
def clean_codes(codes):
    seen = set()
    result = []
    for code in codes:
        code = code.strip().upper()
        if code and code not in seen:
            seen.add(code)
            result.append(code)
    return result
```

Khởi tạo `seen = set()` và `result = []`. Sau mỗi mã:

| Bước | Mã gốc | Chuẩn hóa | seen (tập hợp, thứ tự chỉ để minh họa) | result (có thứ tự) |
|---|---|---|---|---|
| 1 | `XANH50` | `XANH50` | {XANH50} | [XANH50] |
| 2 | ` xanhtet ` | `XANHTET` | {XANH50, XANHTET} | [XANH50, XANHTET] |
| 3 | `GIAM20` | `GIAM20` | {XANH50, XANHTET, GIAM20} | [XANH50, XANHTET, GIAM20] |
| 4 | `''` | `''` | {XANH50, XANHTET, GIAM20} | [XANH50, XANHTET, GIAM20] |
| 5 | `XANH50` | `XANH50` | {XANH50, XANHTET, GIAM20} | [XANH50, XANHTET, GIAM20] |
| 6 | `Giam20 ` | `GIAM20` | {XANH50, XANHTET, GIAM20} | [XANH50, XANHTET, GIAM20] |
| 7 | `SANBAY` | `SANBAY` | {XANH50, XANHTET, GIAM20, SANBAY} | [XANH50, XANHTET, GIAM20, SANBAY] |
| 8 | `   ` | `''` | {XANH50, XANHTET, GIAM20, SANBAY} | [XANH50, XANHTET, GIAM20, SANBAY] |

Kết quả: `['XANH50', 'XANHTET', 'GIAM20', 'SANBAY']`.

## 4. Phân tích độ phức tạp new_codes

Gọi m là số mã đầu vào cũ, n là số mã đầu vào mới. Với danh sách `old` chứa m mã phân biệt, `code not in old` cần tối đa m phép so sánh, O(m). Với n mã mới phân biệt, tổng chi phí là O(m + n + mn), thường viết O(mn) khi m, n >= 1. Nếu có nhiều mã trùng, số lần kiểm tra giảm theo số mã phân biệt.

Sửa bằng cách tạo set đúng một lần trước vòng lặp:

```python
def new_codes(existing, incoming):
    old = set(clean_codes(existing))
    return [code for code in clean_codes(incoming) if code not in old]
```

Làm sạch existing: O(m) trung bình; tạo set: O(m) trung bình; làm sạch incoming: O(n) trung bình; kiểm tra membership và tạo list kết quả: O(n) trung bình. Tổng O(m+n) trung bình. Phân tích giả định độ dài mã bị giới hạn và bảng băm hoạt động bình thường; nếu xét độ dài chuỗi, cần tính thêm chi phí đọc, chuẩn hóa và băm ký tự. Set không bảo đảm O(1) trong mọi trường hợp va chạm xấu.

## 5. Đo thời gian thực tế

Dữ liệu mỗi bên có n mã duy nhất, mã cũ từ M000000 đến M(n-1), mã mới từ M(n/2) đến M(3n/2-1), một nửa trùng. Dùng `time.perf_counter()`, lấy trung vị 3 lần đo; không tính thời gian sinh đầu vào. Mã cũ và mã mới đều được thực thi và kiểm tra số kết quả. Kết quả trên môi trường chạy bài:

| m = n | Trước sửa (s) | Sau sửa (s) | Hệ số tăng trước sửa khi gấp đôi | Hệ số tăng sau sửa khi gấp đôi |
|---:|---:|---:|---:|---:|
| 5.000 | 0.193007 | 0.001853 | – | – |
| 10.000 | 0.845490 | 0.003585 | 4.38 | 1.93 |
| 20.000 | 4.220510 | 0.016540 | 4.99 | 4.61 |
| 60.000 | Không đo hết | 0.049339 | – | – |

Khi gấp đôi m và n, chi phí lý thuyết mã cũ tăng khoảng 4 lần, mã mới khoảng 2 lần. Thực nghiệm mã cũ tăng 4.38 và 4.99 lần; mã mới tăng 1.93 và 4.61 lần. Lần tăng sau của mã mới cao hơn dự kiến, có thể do biến động hệ thống, cấp phát bộ nhớ và thay đổi kích thước bảng băm; không thể xác định nguyên nhân cụ thể từ phép đo này. Big-O mô tả xu hướng tăng trưởng, không cam kết tỷ lệ chính xác tại từng kích thước. Đợt 60.000 mỗi bên cho đúng 30.000 mã mới và thời gian trung vị thấp hơn 2 giây. Thời gian trên máy khác có thể thay đổi.

Chạy lại benchmark bằng `python benchmark.py`.

## 6. Vì sao không dùng sorted(set(...))?

Sắp xếp theo bảng chữ cái tạo thứ tự từ điển chứ không phải thứ tự marketing gửi. Ví dụ `['XANH50', 'GIAM20', 'SANBAY']` phải giữ nguyên, nhưng sorted trả `['GIAM20', 'SANBAY', 'XANH50']`. Ngoài ra sắp xếp có chi phí O(k log k) trong trường hợp tổng quát, với k mã phân biệt. Dùng set để kiểm tra và list để lưu thứ tự phù hợp với yêu cầu hơn.

## 7. Năm bộ dữ liệu thử

| STT | Lời gọi | Kết quả mong đợi |
|---|---|---|
| 1 | `clean_codes([])` | `[]` |
| 2 | `clean_codes(['', '   ', '\t'])` | `[]` |
| 3 | `clean_codes([' giam20 ', 'GIAM20', 'Giam20'])` | `['GIAM20']` |
| 4 | `new_codes(['giam20'], ['GIAM20', 'DEMMUA'])` | `['DEMMUA']` |
| 5 | `new_codes(['A', ' b '], ['a', 'B', '', 'a'])` | `[]` |

Bộ pytest tự xây dựng có đúng 5 test, bổ sung kiểm tra thứ tự và đợt lớn. Kết quả thực tế: `5 passed in 0.22s`. Chưa có bộ test gốc của giảng viên nên không khẳng định đã chạy bộ đó.

## 8. Bộ nhớ phụ

- `clean_codes`: nếu có k mã hợp lệ phân biệt (k <= n), set `seen` có k phần tử, list kết quả có k phần tử; bộ nhớ O(k), tệ nhất O(n). Ngay cả khi không tính list đầu ra, set vẫn tốn O(k).
- `new_codes`: set `old` chứa tối đa m mã; khi làm sạch có set/list tạm, và list đầu ra tối đa n mã. Bộ nhớ phụ cực đại O(m+n), kể cả khi không tính list kết quả cuối vì vẫn có list incoming đã làm sạch và set tạm. Nếu mã có độ dài không giới hạn thì phải tính cả bộ nhớ chuỗi đã chuẩn hóa.

## Kết quả chạy chương trình đã sửa

```text
Sau khi làm sạch: ['XANH50', 'XANHTET', 'GIAM20', 'SANBAY']
Mã mới: ['DEMMUA', 'MUAXUAN']
Đợt lớn: 30000 mã mới
```
