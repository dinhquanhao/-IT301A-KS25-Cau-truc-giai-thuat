from suat_chieu import *
import subprocess, sys, os
from copy import deepcopy


def reject(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError('Phải báo lỗi')


s = make_shows(); original = deepcopy(s)
a, p = bubble_sort(s, 1); b, q = bubble_sort(s, 2)
assert [x[0] for x in a] == ['S2','S4','S3','S1','S5'] and p == 3
assert [x[0] for x in b] == ['S2','S1','S5','S3','S4'] and q == 3
assert s == original and bubble_sort(a,1)[1] == 1
a[0], a[1] = a[1], a[0]
assert bubble_sort(a,1)[1] == 2
print('PASS 1: Bubble sort và dừng sớm')
for time in ['07:59','24:00','9:15','09:60','09-15','abc']:
    reject(add_show,s,'S6','Phim',time,10)
for seats in [-1,201,'1.5','']:
    reject(add_show,s,'S6','Phim','08:00',seats)
reject(add_show,s,'s1','Phim','08:00',10)
reject(add_show,s,'S6','','08:00',10)
assert s == original
assert add_show(s,'s6','Phim','08:00',0) == 'S6'
print('PASS 2: Thêm suất')
old = deepcopy(s)
for code, qty in [('S4',1),('S3',6),('S1',0),('S1',11),('S99',1)]:
    reject(book_tickets,s,code,qty)
assert s == old
assert book_tickets(s,'s1',2) == 40
assert b[1][3] == 42
print('PASS 3: Đặt vé và bản chép')
commands = '1\n1\n1\n2\n1\n3\n2\ns6\nThám tử Kiên\n16:20\n80\n2\ns7\nPhim\n9:15\n5\n3\nS4\n1\n3\nS1\n11\n3\nS99\n1\n9\n4\n'
result = subprocess.run([sys.executable,'main.py'],input=commands,text=True,encoding='utf-8',capture_output=True,cwd=os.path.dirname(os.path.abspath(__file__)),env={**os.environ,'PYTHONIOENCODING':'utf-8'},timeout=10)
assert result.returncode == 0, result.stderr
for expected in ['(xếp xong sau 3 lượt)','Hết vé','Đã thêm suất S6','Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.','Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59','Lỗi: Suất S4 chỉ còn 0 ghế','Lỗi: Số vé phải từ 1 đến 10','Lỗi: Không có suất S99','Tạm biệt!']:
    assert expected in result.stdout, expected
print('PASS 4: CLI')
