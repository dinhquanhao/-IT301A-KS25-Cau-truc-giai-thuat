import subprocess
import sys
import time
from bang_gia import *

items = make_items()
original = [x[:] for x in items]
result = selection_sort(items)
assert [x[1] for x in result] == [8000, 18000, 22000, 25000, 32000]
assert items == original
update_price(items, ' cà CHUA ', 20000)
assert result[3][1] == 25000
assert selection_sort([['Z', 20000], ['a', 20000], ['B', 20000]]) == [['a', 20000], ['B', 20000], ['Z', 20000]]
print('1/4: Sắp xếp và bản chép PASS')
for name, price in [('HÀNH LÁ', 9000), (' ', 9000), ('Mướp', 800), ('Mướp', '1.5'), ('Mướp', ''), ('Mướp', -1), ('Mướp', 'abc'), ('Mướp', 500001)]:
    before = [x[:] for x in items]
    try:
        add_item(items, name, price)
    except ValueError:
        assert items == before
    else:
        raise AssertionError('Dữ liệu sai được chấp nhận')
add_item(items, ' Bí đỏ ', 15000)
assert cheapest_items(items, 2) == [['Hành lá', 8000], ['Bí đỏ', 15000]]
print('2/4: Nghiệp vụ PASS')
start = time.perf_counter()
selection_sort([[str(i), 1000 + i] for i in range(2000, 0, -1)])
elapsed = time.perf_counter() - start
assert elapsed < 3
print(f'3/4: Hiệu năng PASS ({elapsed:.3f}s)')
output = subprocess.run([sys.executable, 'main.py'], input='1\n2\n Bí đỏ\n15000\n2\nhành lá\n9000\n2\nMướp\n800\n2\n \n1000\n3\nX\n1000\n4\n-1\n9\n5\n', text=True, capture_output=True, check=True).stdout
for message in ['Đã thêm Bí đỏ', 'Lỗi: Mặt hàng đã có: hành lá', 'Lỗi: Giá phải là số nguyên từ 1000 đến 500000', 'Lỗi: Tên mặt hàng không được để trống', 'Lỗi: Không có mặt hàng X', 'Lỗi: Số mặt hàng phải từ 1 đến 6', 'Tổng số mặt hàng: 6']:
    assert message in output, message
print('4/4: CLI PASS')
