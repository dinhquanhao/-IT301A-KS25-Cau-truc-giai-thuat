"""Bộ kiểm tra tái tạo theo các điều kiện công khai của kiem_tra.py gốc."""
import inspect
import os
import subprocess
import sys
import threading


def run_limited(task, seconds, message):
    results, errors = [], []
    def run():
        try:
            results.append(task())
        except BaseException as error:
            errors.append(error)
    worker = threading.Thread(target=run, daemon=True)
    worker.start()
    worker.join(seconds)
    if errors:
        raise errors[0]
    assert results, message
    return results[0]


def run_cli(keys, seconds=10):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    proc = subprocess.run([sys.executable, "main.py"], input="\n".join(keys)+"\n",
                          capture_output=True, encoding="utf-8", env=env, timeout=seconds)
    assert proc.returncode == 0, proc.stderr
    return proc.stdout


def appear_in_order(output, expected):
    pos = 0
    for line in expected:
        index = output.find(line, pos)
        assert index >= 0, f"Không thấy hoặc sai thứ tự: {line}"
        pos = index + len(line)


def raises(kind, message, task):
    try:
        task()
    except kind as error:
        assert str(error) == message, (str(error), message)
    else:
        raise AssertionError(f"Phải báo {kind.__name__}: {message}")


def body_of(func):
    return inspect.getsource(func).split('"""', 2)[-1]


def run_checks(checks):
    passed = 0
    for name, check in checks:
        try:
            check()
            print("ĐẠT      |", name)
            passed += 1
        except Exception as error:
            print("CHƯA ĐẠT |", name, "-", type(error).__name__, error)
    print(f"Kết quả: {passed}/{len(checks)} mục đạt")
    return passed == len(checks)

from don_thuoc import make_book, parse_items, add_order, orders_of, top_medicine, cancel_order


def check_parse():
    assert parse_items(" para x2,vitc X1 ") == [("PARA", 2), ("VITC", 1)]
    for bad in ("PARA", "PARA x0", "PARA x11", "P x1", "PARA x", "PA-RA x1", "PARA x2,,VITC x1"):
        try:
            parse_items(bad)
        except ValueError as error:
            assert str(error).startswith("Dòng thuốc sai dạng: ")
        else:
            raise AssertionError(bad)
    raises(ValueError, "Thuốc lặp trong đơn: PARA", lambda: parse_items("PARA x1, VITC x1, para x2"))


def check_orders():
    book = make_book()
    assert orders_of(book, "0912 345 678") == ["DT0001", "DT0003"]
    assert add_order(book, "0987654321", "PARA x1") == "DT0004"
    assert orders_of(book, "0987654321") == ["DT0002", "DT0004"]
    raises(ValueError, "Khách 0900000000 chưa có đơn", lambda: orders_of(book, "0900000000"))
    raises(ValueError, "Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0", lambda: add_order(book, "12345", "PARA x1"))
    before = book['next']
    try:
        add_order(book, "0912345678", "PARA x99")
    except ValueError:
        pass
    assert book['next'] == before


def check_top_cancel():
    book = make_book()
    assert top_medicine(book, "0912345678") == ("VITC", 4)
    add_order(book, "0911111111", "B1 x2, B2 x2")
    assert top_medicine(book, "0911111111") == ("B1", 2)
    assert cancel_order(book, " dt0003 ") == "0912345678"
    assert orders_of(book, "0912345678") == ["DT0001"]
    assert top_medicine(book, "0912345678") == ("PARA", 2)
    raises(ValueError, "Không có đơn DT0003", lambda: cancel_order(book, "DT0003"))
    cancel_order(book, "DT0001")
    raises(ValueError, "Khách 0912345678 chưa có đơn", lambda: orders_of(book, "0912345678"))


def check_speed():
    book = {"orders": {}, "by_phone": {}, "next": 1}
    def work():
        for i in range(30000):
            add_order(book, "09%08d" % (i % 3000), "PARA x1, VITC x2")
        return sum(len(orders_of(book, "09%08d" % i)) for i in range(3000))
    assert run_limited(work, 3, "30.000 đơn và 3.000 lần tra phải xong trong 3 giây") == 30000
    assert "for " not in body_of(orders_of)


def check_cli():
    keys = ['2','0912345678','1','2','0912345678','2','1','0987654321','PARA x1, VITC x2, para x3','1','0987654321','AMOX 2','1','0987 654 321','AMOX x2','2','0900000000','1','2','0912345678','3','3','dt0001','3','DT0009','2','0912345678','1','5','4']
    appear_in_order(run_cli(keys), [
        "Các đơn: DT0001, DT0003", "Mua nhiều nhất: VITC (4)", "Lỗi: Thuốc lặp trong đơn: PARA",
        "Lỗi: Dòng thuốc sai dạng: AMOX 2", "Đã tạo đơn DT0004.", "Lỗi: Khách 0900000000 chưa có đơn", "Lựa chọn không hợp lệ.",
        "Đã hủy đơn của khách 0912345678.", "Lỗi: Không có đơn DT0009", "Các đơn: DT0003",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.", "Đang lưu 3 đơn. Tạm biệt!"])


if __name__ == "__main__":
    sys.exit(not run_checks([
        ("Đọc dòng thuốc, lỗi dạng và thuốc lặp", check_parse),
        ("Tạo đơn, đơn của khách, mã đơn không nhảy khi lỗi", check_orders),
        ("Thuốc mua nhiều nhất, hủy đơn", check_top_cancel),
        ("30.000 đơn, tra theo khách không duyệt toàn bộ đơn", check_speed),
        ("Chạy thử main.py theo kịch bản phím", check_cli)]))
