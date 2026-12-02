"""Bộ kiểm thử độc lập gồm 7 mục, không phải file kiểm thử gốc."""
import subprocess
import sys
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO

from tich_diem import SAMPLE_BILLS, total_points, count_big, largest, tier, money, add_bill
from main import show_history, show_largest


def check(condition):
    assert condition


def test_1():
    check(total_points(SAMPLE_BILLS) == 51)
    check(total_points([9999, 10000]) == 1)


def test_2():
    check(count_big(SAMPLE_BILLS, 60000) == 3)
    check(count_big([59999, 60000, 60001], 60000) == 2)


def test_3():
    check(largest(SAMPLE_BILLS) == 210000)
    check(largest([1000]) == 1000)


def test_4():
    check(total_points([]) == 0 and count_big([], 1) == 0 and largest([]) is None)
    output = StringIO()
    with redirect_stdout(output):
        show_history([])
        show_largest([])
    check(output.getvalue() == "Chưa có hóa đơn nào.\n" * 2)


def test_5():
    bills = SAMPLE_BILLS.copy()
    total_points(bills)
    count_big(bills, 60000)
    largest(bills)
    check(bills == SAMPLE_BILLS)
    add_bill(bills, 95000)
    check(bills[-1] == 95000 and total_points(bills) == 60)
    for amount in (999, 5000001, 1.5, "abc", True):
        try:
            add_bill(bills, amount)
        except ValueError:
            pass
        else:
            raise AssertionError("Chấp nhận tiền không hợp lệ")
    check(len(bills) == 7)


def test_6():
    check([tier(p) for p in [0, 49, 50, 99, 100, 199, 200]] ==
          ["Thành viên", "Thành viên", "Bạc", "Bạc", "Vàng", "Vàng", "Kim cương"])
    check(money(5000000) == "5.000.000đ")


def test_7():
    inputs = "1\n2\n95000\n3\n60000\n4\n2\nabc\n2\n999\n2\n5000001\n3\n0\n3\nabc\n9\n5\n"
    result = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("main.py"))],
        input=inputs, capture_output=True, text=True, encoding="utf-8", timeout=10,
        env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"}
    )
    check(result.returncode == 0)
    for line in [
        "Điểm: 51 - Hạng: Bạc",
        "Đã thêm hóa đơn 95.000đ. Điểm mới: 60.",
        "Có 4 hóa đơn từ 60.000đ trở lên.",
        "Hóa đơn lớn nhất: 210.000đ",
        "Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000",
        "Lỗi: Ngưỡng phải là số nguyên dương",
        "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
        "Cảm ơn quý khách. Hẹn gặp lại!",
    ]:
        check(line in result.stdout)
    check(result.stdout.count("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000") == 3)
    check(result.stdout.count("Lỗi: Ngưỡng phải là số nguyên dương") == 2)


if __name__ == "__main__":
    tests = [test_1, test_2, test_3, test_4, test_5, test_6, test_7]
    for index, test in enumerate(tests, 1):
        test()
        print(f"PASS {index}/7")
    print("Đạt 7/7 mục kiểm thử.")
