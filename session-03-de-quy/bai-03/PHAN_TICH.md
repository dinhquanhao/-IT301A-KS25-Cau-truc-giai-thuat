# PHÂN TÍCH VÀ THIẾT KẾ - Vietjet Check-in CLI

Danh sách `passengers` luôn tăng dần theo mã; mỗi phần tử là `[mã, họ tên, hành lý kg]`. Gọi **n** là số hành khách.

## 1. Input / Output từng chức năng

### Chức năng 1 - Xem danh sách (menu phụ)
| Trường hợp | Input | Output |
|---|---|---|
| Toàn bộ | chọn `1` | Mỗi người một dòng `STT. mã \| tên \| x kg`, rồi `Tổng: <n> hành khách` |
| k người đầu / cuối | chọn `2` hoặc `3`, rồi k | k dòng đầu / cuối; k > n thì in tất cả |
| Bẫy 4: k không phải số nguyên dương (0, -1, 2.5, abc, rỗng) | | `Lỗi: Số hành khách phải là số nguyên dương.` |
| Bẫy 4: menu phụ sai | | `Lựa chọn không hợp lệ.` rồi về menu chính |

### Chức năng 2 - Check-in hành khách
| Trường hợp | Input | Output / Kết quả |
|---|---|---|
| Thường | mã hợp lệ chưa có, họ tên, hành lý 0-40 | `Đã check-in <MÃ> ở vị trí <i>/<n>.`; danh sách vẫn tăng dần |
| Bẫy 3: mã nhỏ hơn mọi mã | | Vào vị trí 1 |
| Bẫy 3: mã lớn hơn mọi mã | | Vào cuối (vị trí n/n) |
| Bẫy 1: mã sai định dạng (`A1234`, `AB12`...) | | `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.` |
| Bẫy 2: mã đã check-in | | `Lỗi: Mã đặt chỗ <MÃ> đã check-in.` |
| Bẫy 2: họ tên trống | | `Lỗi: Họ tên không được để trống.` |
| Bẫy 2: hành lý không phải số nguyên 0-40 | | `Lỗi: Hành lý phải là số nguyên từ 0 đến 40.` |

Mọi lỗi đều giữ nguyên danh sách. Mã gõ thường được đổi thành chữ hoa.

### Chức năng 3 - Tra cứu mã (menu phụ)
| Trường hợp | Input | Output |
|---|---|---|
| Tìm thấy | cách tìm `1`/`2`, mã | `Tìm tuần tự: DN452 \| Phạm Ngọc Dung \| 20 kg (so sánh 4 mã).` |
| Không thấy | | `Tìm có dừng sớm: không có CA000 (so sánh 3 mã).` |
| Bẫy 1: mã sai định dạng | | `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số.` |
| Bẫy 4: menu phụ sai | | `Lựa chọn không hợp lệ.` |

### Chức năng 4 - Thống kê hành lý
Input: không. Output: tổng kg và số hành khách vượt 20 kg (hành lý > 20). Danh sách rỗng cho 0 và 0.

### Chức năng 5 - Thoát
In `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` rồi kết thúc.

### Menu chính sai
Giá trị ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi in lại menu.

## 2. Luồng chương trình (mã giả)

```
passengers <- make_passengers()
lặp mãi:
    in menu chính; đọc lựa chọn
    5: in lời chào; dừng
    1: in menu phụ; 1 -> in tất cả + Tổng; 2/3 -> đọc k, kiểm tra, in k đầu/cuối
    2: đọc mã, tên, hành lý -> check_in(...) -> in thông báo
         check_in: sai định dạng? -> lỗi
                   duyệt từ đầu: trùng mã -> lỗi; gặp mã lớn hơn -> ghi nhớ vị trí, dừng
                   tên trống? hành lý ngoài 0-40? -> lỗi
                   insert vào vị trí đã nhớ (mặc định: cuối)
    3: in menu phụ; đọc mã; kiểm tra định dạng; gọi tìm tuần tự / tìm dừng sớm; in kết quả + số so sánh
    4: duyệt một lượt, cộng dồn tổng kg và đếm hành lý > 20
    khác: in thông báo lựa chọn sai
    in dòng trống
```

Mọi lỗi chỉ in thông báo rồi quay lại menu, chương trình không dừng.

## 3. Số lần so sánh của hai cách tìm (6 hành khách mẫu)

Danh sách mẫu: AB123, BK207, CK310, DN452, HV518, QT609. Mỗi phần tử được so sánh mã 1 lần.

| Mã tìm | Tuần tự | Dừng sớm | Giải thích |
|---|---|---|---|
| DN452 | 4 | 4 | Có ở vị trí 4: cả hai đều phải đi tới đó |
| CA000 | 6 | 3 | Không có; dừng sớm dừng tại CK310 (> CA000) |
| AA000 | 6 | 1 | Nhỏ hơn mọi mã; dừng ngay ở AB123 |
| ZZ999 | 6 | 6 | Lớn hơn mọi mã; không có điểm dừng nên đi hết |

**Khi nào dừng sớm có lợi?** Khi mã cần tìm *không có* và nằm ở nửa đầu/giữa danh sách (CA000, AA000): tiết kiệm từ 3 đến 5 bước ở ví dụ trên. **Khi nào không?** Khi mã *có* trong danh sách (hai cách bằng nhau, vì cùng dừng tại vị trí đó) hoặc mã không có mà lớn hơn mọi mã (ZZ999): vẫn phải duyệt hết n phần tử và còn tốn thêm phép so sánh "lớn hơn".

**Big-O xấu nhất:** cả hai đều **O(n)** (n lần so sánh). Dừng sớm chỉ cải thiện hằng số/trường hợp trung bình, không đổi bậc.

## 4. Chi phí check-in giữ thứ tự

- **Tìm vị trí:** duyệt từ đầu đến mã đầu tiên lớn hơn mã mới: tối đa n so sánh, tức **O(n)**.
- **Chèn:** `list.insert` dồn các phần tử phía sau sang phải: tối đa n phép dịch, tức **O(n)** (chèn vào đầu tệ nhất; chèn vào cuối chỉ O(1)).
- **Tổng:** O(n) + O(n) = **O(n)**, khoảng 2n bước ở trường hợp xấu nhất. Bộ nhớ phụ O(1).

(Có thể dùng tìm nhị phân để tìm vị trí trong O(log n), nhưng bước dịch phần tử vẫn O(n) nên tổng vẫn O(n).)

## 5. Vì sao chức năng 4 chỉ cần bộ nhớ phụ O(1)?

Chỉ cần duyệt danh sách một lần và cập nhật hai biến đếm: `total_kg` (tổng) và `overweight_count` (số người vượt 20 kg). Số biến không phụ thuộc n, không sao chép hay tạo list phụ. Thời gian O(n), bộ nhớ phụ **O(1)**.
