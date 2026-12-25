from lich_kham import *
from time import perf_counter
import subprocess, sys

v = make_visits()
for code, expected in [('BS104',(2,5)),('BS101',(0,2)),('BS112',(6,8)),('BS105',(5,5)),('BS100',(0,0)),('BS120',(8,8))]:
    assert lookup_visits(v, code) == expected
assert lookup_visits([], 'BS104') == (0,0)
print('1. Tra cứu: PASS')
assert add_visit(v,'bs104','09:00','bn1234') == 3
for args in [('BS104','09:00','BN1234'),('X','09:00','BN1234'),('BS104','18:00','BN1234'),('BS104','11:00','X')]:
    old = v.copy()
    try:
        add_visit(v,*args)
    except ValueError:
        assert v == old
    else:
        raise AssertionError(args)
assert v == sorted(v)
print('2. Thêm và kiểm tra lỗi: PASS')
big = [(f'BS{i//200:03d}','08:00','BN2001') for i in range(200000)]
t = perf_counter()
for i in range(20000):
    d = i % 1000
    assert lookup_visits(big,f'BS{d:03d}') == (d*200,(d+1)*200)
elapsed = perf_counter()-t
assert elapsed < 2, elapsed
print(f'3. Hiệu năng: PASS ({elapsed:.3f}s)')
p = subprocess.run([sys.executable,'main.py'],input='1\n2\nbs104\n2\nBS105\n3\nBS104\n09:00\nBN1234\n3\nBS104\n09:00\nBN1234\n9\n4\n',text=True,capture_output=True,check=True)
for msg in ['BS104: 3 lượt khám, từ vị trí 2 đến 4','BS105: chưa có lượt khám (vị trí chèn 5)','Đã thêm BS104 lúc 09:00 ở vị trí 3','Lỗi: Bác sĩ BS104 đã có lịch lúc 09:00','Lịch có 9 lượt khám. Tạm biệt!']:
    assert msg in p.stdout, msg
print('4. CLI: PASS')
