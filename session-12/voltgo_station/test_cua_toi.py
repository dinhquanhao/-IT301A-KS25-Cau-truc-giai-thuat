"""FR-04: kiểm thử biên của LinkedQueue, LinkedStack, LichSac.
Bản khôi phục do AI hỗ trợ vì file gốc trong ZIP bị lỗi giải nén.
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0
    assert q.head is None and q.tail is None
    assert q.roi_hang('A') is False
    for ham in (q.dequeue, q.peek):
        try:
            ham()
        except IndexError as e:
            assert str(e) == 'hàng đợi rỗng'
        else:
            assert False, 'Thiếu IndexError'


def test_queue_lay_het_them_lai():
    q = LinkedQueue()
    for x in (None, 'B', 'C'):
        q.enqueue(x)
    assert q.peek() is None and q.size() == 3
    assert q.head.value is None and q.tail.value == 'C'
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == [None, 'B', 'C']
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue('D')
    assert q.head is q.tail and q.peek() == 'D' and q.size() == 1
    assert q.dequeue() == 'D'
    assert q.is_empty() and q.tail is None


def test_queue_roi_dau_giua_cuoi_va_duy_nhat():
    q = LinkedQueue()
    for x in ('A', 'B', 'C', 'D'):
        q.enqueue(x)
    assert q.roi_hang('A') is True
    assert q.to_list() == ['B', 'C', 'D'] and q.size() == 3
    assert q.head.value == 'B'
    assert q.roi_hang('C') is True
    assert q.to_list() == ['B', 'D'] and q.size() == 2
    assert q.roi_hang('D') is True
    assert q.head is q.tail and q.tail.next is None and q.size() == 1
    assert q.roi_hang('B') is True
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue('E')
    assert q.to_list() == ['E'] and q.dequeue() == 'E'


def test_queue_roi_chi_lan_dau_va_khong_tim_thay():
    q = LinkedQueue()
    for x in ('A', 'B', 'A', 'C'):
        q.enqueue(x)
    assert q.roi_hang('A') is True
    assert q.to_list() == ['B', 'A', 'C'] and q.size() == 3
    head, tail = q.head, q.tail
    assert q.roi_hang('X') is False
    assert q.head is head and q.tail is tail
    assert q.to_list() == ['B', 'A', 'C'] and q.size() == 3


def test_stack_rong_va_peek_khong_xoa():
    s = LinkedStack()
    for ham in (s.pop, s.peek):
        try:
            ham()
        except IndexError as e:
            assert str(e) == 'ngăn xếp rỗng'
        else:
            assert False, 'Thiếu IndexError'
    s.push(None)
    s.push('B')
    assert s.peek() == 'B' and s.size() == 2
    assert s.pop() == 'B' and s.pop() is None
    assert s.head is None and s.is_empty() and s.size() == 0


def test_stack_clear_va_them_lai():
    s = LinkedStack()
    s.push(1)
    s.push(2)
    s.clear()
    assert s.head is None and s.is_empty() and s.size() == 0
    s.clear()
    s.push(3)
    assert s.peek() == 3 and s.pop() == 3 and s.size() == 0


def test_lich_rong_va_huy_khong_co():
    lich = LichSac()
    assert lich.hoan_tac() is None and lich.lam_lai() is None
    assert lich.huy_lich('A') is False
    assert lich.ds_lich == [] and lich._lich_su.size() == 0


def test_lich_khoi_phuc_dung_vi_tri():
    for bien_so in ('A', 'B', 'C'):
        lich = LichSac()
        for x in ('A', 'B', 'C'):
            lich.dat_lich(x)
        assert lich.huy_lich(bien_so) is True
        con_lai = [x for x in ('A', 'B', 'C') if x != bien_so]
        assert lich.ds_lich == con_lai
        assert lich.hoan_tac() == bien_so
        assert lich.ds_lich == ['A', 'B', 'C']
        assert lich.lam_lai() == bien_so and lich.ds_lich == con_lai
        assert lich.hoan_tac() == bien_so and lich.ds_lich == ['A', 'B', 'C']


def test_lich_undo_redo_nhieu_luot():
    lich = LichSac()
    lich.dat_lich('A')
    lich.dat_lich('B')
    lich.huy_lich('A')
    assert [lich.hoan_tac(), lich.hoan_tac(), lich.hoan_tac()] == ['A', 'B', 'A']
    assert lich.ds_lich == [] and lich.hoan_tac() is None
    assert [lich.lam_lai(), lich.lam_lai(), lich.lam_lai()] == ['A', 'B', 'A']
    assert lich.ds_lich == ['B'] and lich.lam_lai() is None


def test_lich_thao_tac_moi_xoa_redo():
    lich = LichSac()
    lich.dat_lich('A')
    lich.dat_lich('B')
    lich.hoan_tac()
    lich.dat_lich('C')
    assert lich.lam_lai() is None and lich.ds_lich == ['A', 'C']
    lich.hoan_tac()
    assert lich.huy_lich('A') is True
    assert lich.lam_lai() is None and lich.ds_lich == []
    assert lich.hoan_tac() == 'A' and lich.ds_lich == ['A']


def test_lich_loi_khong_xoa_redo():
    lich = LichSac()
    lich.dat_lich('A')
    lich.dat_lich('B')
    lich.hoan_tac()
    try:
        lich.dat_lich('A')
    except ValueError as e:
        assert str(e) == 'Xe đã có lịch sạc'
    else:
        assert False, 'Thiếu ValueError'
    assert lich.huy_lich('X') is False
    assert lich.ds_lich == ['A'] and lich._lich_su.size() == 1
    assert lich.lam_lai() == 'B' and lich.ds_lich == ['A', 'B']
