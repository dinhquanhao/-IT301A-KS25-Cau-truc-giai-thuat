"""Bộ kiểm thử độc lập, tái tạo năm nhóm yêu cầu của đề bài."""
from collections import deque
from pathlib import Path
import subprocess
import sys
from doc_bao import Reader, visit, go_back, go_forward, history


def state(r):
    return r.current, list(r.back), r.forward.copy()


def error(r, action, expected):
    before = state(r)
    try:
        action()
    except ValueError as exc:
        assert str(exc) == expected, str(exc)
    else:
        raise AssertionError('Thiếu ValueError')
    assert state(r) == before


def test_visit():
    r = Reader()
    assert visit(r, ' a201 ') == 'A201'
    assert visit(r, 'A202') == 'A202'
    assert state(r) == ('A202', ['A100', 'A201'], [])
    error(r, lambda: visit(r, 'a202'), 'Bạn đang đọc bài A202')
    for bad in ('B12', 'A12', 'A1234', '', 'Aabc'):
        error(r, lambda: visit(r, bad), 'Mã bài phải có dạng A và 3 chữ số')


def test_navigation():
    r = Reader()
    error(r, lambda: go_back(r), 'Không có bài để quay lại')
    error(r, lambda: go_forward(r), 'Không có bài để tiến tới')
    for code in ('A201', 'A202'):
        visit(r, code)
    assert [go_back(r) for _ in range(2)] == ['A201', 'A100']
    assert r.forward == ['A202', 'A201']
    error(r, lambda: go_back(r), 'Không có bài để quay lại')
    assert go_forward(r) == 'A201'
    assert r.forward == ['A202']
    error(r, lambda: visit(r, 'A201'), 'Bạn đang đọc bài A201')
    assert visit(r, 'A305') == 'A305'
    assert state(r) == ('A305', ['A100', 'A201'], [])
    error(r, lambda: go_forward(r), 'Không có bài để tiến tới')


def test_limit():
    r = Reader()
    for i in range(201, 209):
        visit(r, f'A{i}')
    assert isinstance(r.back, deque) and r.back.maxlen == 5
    assert list(r.back) == [f'A{i}' for i in range(203, 208)]
    assert [go_back(r) for _ in range(5)] == [f'A{i}' for i in range(207, 202, -1)]
    error(r, lambda: go_back(r), 'Không có bài để quay lại')
    assert r.forward == [f'A{i}' for i in range(208, 203, -1)]
    assert r.current == 'A203'
    assert [go_forward(r) for _ in range(5)] == [f'A{i}' for i in range(204, 209)]


def test_history():
    r = Reader()
    assert history(r, 'back') == history(r, 'forward') == []
    for i in range(201, 204):
        visit(r, f'A{i}')
    go_back(r)
    go_back(r)
    before = state(r)
    assert history(r, 'back') == ['A100']
    assert history(r, 'forward') == ['A202', 'A203']
    history(r, 'forward').clear()
    assert state(r) == before


def test_cli():
    keys = '3 2 a201 2 A202 2 A202 2 B12 3 3 5 2 4 2 A305 4 5 1 2 A306 2 A307 2 A308 2 A309 5 1 5 2 5 x x 6'.split()
    result = subprocess.run([sys.executable, '-X', 'utf8', 'main.py'], cwd=Path(__file__).parent,
                            input='\n'.join(keys)+'\n', capture_output=True, text=True, encoding='utf-8', timeout=10)
    assert result.returncode == 0 and not result.stderr, result.stderr
    expected = [
        'Lỗi: Không có bài để quay lại', 'Đang đọc: A201', 'Đang đọc: A202',
        'Lỗi: Bạn đang đọc bài A202', 'Lỗi: Mã bài phải có dạng A và 3 chữ số',
        'Đang đọc: A201', 'Đang đọc: A100', 'A201, A202', 'Đang đọc: A201',
        'Đang đọc: A305', 'Lỗi: Không có bài để tiến tới', 'A201, A100',
        'Đang đọc: A309', 'A308, A307, A306, A305, A201', '(trống)',
        'Lựa chọn không hợp lệ.', 'Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.',
        'Cảm ơn bạn đã đọc VnExpress!']
    position = 0
    for message in expected:
        index = result.stdout.find(message, position)
        assert index >= 0, f'Thiếu hoặc sai thứ tự: {message}'
        position = index + len(message)


if __name__ == '__main__':
    tests = [test_visit, test_navigation, test_limit, test_history, test_cli]
    for test in tests:
        test()
        print('ĐẠT |', test.__name__)
    print(f'Kết quả: {len(tests)}/{len(tests)} mục đạt')
