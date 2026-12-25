import subprocess, sys, time
from pathlib import Path
from loc_gia import *


def expect_error(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError('Thiếu ValueError')


def main():
    c = make_catalog()
    assert len(filter_range(c, 3990000, 8990000)) == 5
    assert len(filter_below(c, 3990000)) == 1
    assert len(filter_from(c, 8990000)) == 4
    assert filter_range(c, 0, 1) == []
    expect_error(lambda: filter_range(c, 9, 3))
    assert suggest_budget([], 0) == (None, None)
    assert suggest_budget(c, 0) == (None, c[0])
    assert suggest_budget(c, 200000000) == (c[-1], None)
    print('1. Lọc và gợi ý: PASS')
    assert add_product(c, '3.990.000', 'nk1009', 'Test') == 4
    before = c[:]
    for args in [(-1,'NK1111','X'),(1,'X','X'),(1,'NK1009','X'),(1,'NK1111','')]:
        expect_error(lambda: add_product(c, *args))
    assert c == before == sorted(c)
    print('2. Thêm và lỗi: PASS')
    big = [(i*100, f'NK{i:06}', 'X') for i in range(100000)]
    start = time.perf_counter()
    for i in range(20000):
        assert len(filter_range(big, i*100, i*100+200)) == 3
        assert suggest_budget(big, i*100)[0] == big[i]
    elapsed = time.perf_counter()-start
    assert elapsed < 2
    print(f'3. Hiệu năng: PASS ({elapsed:.3f}s)')
    data = '1\n2\n1\n3990000\n8990000\n2\n1\n9000000\n3000000\n2\n9\n3\n0\n4\n3990000\nnk1009\nTest\n4\n-1\nNK1111\nX\n9\n5\n'
    result = subprocess.run([sys.executable, str(Path(__file__).with_name('main.py'))], input=data, text=True, encoding='utf-8', capture_output=True, env={**__import__('os').environ,'PYTHONIOENCODING':'utf-8'}, timeout=10)
    assert result.returncode == 0, result.stderr
    for expected in ['Có 8 sản phẩm','Có 5 sản phẩm','Lỗi: Khoảng giá không hợp lệ: 9.000.000đ - 3.000.000đ','Lỗi: Lựa chọn lọc phải từ 1 đến 4','Vừa túi tiền nhất: không có','Đã thêm NK1009 ở vị trí 4','Lỗi: Giá phải là số nguyên từ 0 đến 200000000','Tạm biệt!']:
        assert expected in result.stdout, expected
    print('4. CLI: PASS')


if __name__ == '__main__':
    main()
