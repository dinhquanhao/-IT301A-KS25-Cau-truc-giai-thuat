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

from ban_hang import make_menu, sell, shift_report, best_sellers


def check_sell():
    menu, sales = make_menu(), {}
    assert sell(menu, sales, " ts01 ", "2") == ("Trà sữa Phúc Long", 2)
    assert sell(menu, sales, "TS01", "3") == ("Trà sữa Phúc Long", 5)
    raises(ValueError, "Không có món XX99", lambda: sell(menu, sales, "xx99", "1"))
    for bad in ("0", "21", "-1", "2.5", "", "hai"):
        raises(ValueError, "Số ly phải từ 1 đến 20", lambda: sell(menu, sales, "TD02", bad))
    assert sales == {"TS01": 5}


def check_report():
    menu, sales = make_menu(), {}
    assert shift_report(menu, sales) == ["Tổng doanh thu: 0đ"]
    for code, qty in [("MT05", "1"), ("TD02", "4"), ("TS01", "4")]:
        sell(menu, sales, code, qty)
    assert shift_report(menu, sales) == ["Trà sữa Phúc Long: 4 ly, 220.000đ", "Trà đào: 4 ly, 200.000đ", "Matcha đá xay: 1 ly, 65.000đ", "Tổng doanh thu: 485.000đ"]
    assert best_sellers(menu, sales) == (["Trà sữa Phúc Long", "Trà đào"], 4)
    raises(ValueError, "Ca này chưa bán món nào", lambda: best_sellers(menu, {}))


def check_speed():
    menu, sales = make_menu(), {}
    codes = list(menu)
    run_limited(lambda: [sell(menu, sales, codes[i % 5], "1") for i in range(100000)], 2, "100.000 lần bán phải xong trong 2 giây")
    assert sum(sales.values()) == 100000
    assert "for " not in body_of(sell)


def check_cli():
    keys = ['1','4','2','td02','3','2','XX99','1','2','CF03','25','2','CF03','3','2','TD02','1','3','4','9','5']
    appear_in_order(run_cli(keys), [
        "TS01 | Trà sữa Phúc Long | 55.000đ", "Lỗi: Ca này chưa bán món nào", "Đã bán Trà đào. Trong ca: 3 ly",
        "Lỗi: Không có món XX99", "Lỗi: Số ly phải từ 1 đến 20", "Đã bán Cà phê sữa. Trong ca: 3 ly",
        "Đã bán Trà đào. Trong ca: 4 ly", "Trà đào: 4 ly, 200.000đ", "Cà phê sữa: 3 ly, 135.000đ", "Tổng doanh thu: 335.000đ",
        "Bán chạy nhất: Trà đào (4 ly)", "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", "Đã chốt ca. Tạm biệt!"])


if __name__ == "__main__":
    sys.exit(not run_checks([
        ("Bán món, mã và số ly sai", check_sell),
        ("Thống kê ca, món bán chạy nhất", check_report),
        ("100.000 lần bán không duyệt danh sách", check_speed),
        ("Chạy thử main.py theo kịch bản phím", check_cli)]))
