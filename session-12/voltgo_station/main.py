"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    # HOAN_THIEN
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        chon = input("Chọn chức năng (0-10): ").strip()
        try:
            if chon == "0":
                print("Tạm biệt!")
                print()
                break
            elif chon == "1":
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")
                loai, bs = tram.xe_den(bien_so, pin)
                ten_hang = "ưu tiên" if loai == "uu_tien" else "thường"
                print(f"Đã xếp {bs} vào hàng {ten_hang}.")
            elif chon == "2":
                bs = tram.goi_xe()
                print(f"Mời xe {bs} vào trụ sạc." if bs is not None else "Không có xe đang chờ.")
            elif chon == "3":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")
            elif chon == "4":
                uu, thuong = tram.so_xe_cho()
                print(f"Ưu tiên ({uu}): {noi(tram.hang_uu_tien.to_list())}")
                print(f"Thường ({thuong}): {noi(tram.hang_thuong.to_list())}")
                print(f"Vừa gọi: {noi(tram.gan_day)}")
            elif chon == "5":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "6":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "7":
                bs = lich.hoan_tac()
                print(f"Đã hoàn tác thao tác của {bs}." if bs is not None else "Không có thao tác để hoàn tác.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "8":
                bs = lich.lam_lai()
                print(f"Đã làm lại thao tác của {bs}." if bs is not None else "Không có thao tác để làm lại.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "9":
                try:
                    kwh = int(input("Số kWh: "))
                    if not 1 <= kwh <= 200:
                        raise ValueError
                except ValueError:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200") from None
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
            elif chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, a, b, c in do_goi_het([20000, 40000, 80000]):
                    print(f"{n} | {a:.1f} | {b:.1f} | {c:.1f}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
        print()


if __name__ == "__main__":
    main()
