import pytest

from chong_phieu import SlipStack


def test_chong_mot_phieu():
    s = SlipStack()
    s.push("PX01")
    assert s.size() == 1
    assert not s.is_empty()
    assert s.peek() == "PX01"
    assert s.pop() == "PX01"
    assert s.head is None
    assert s.size() == 0
    assert s.is_empty()


def test_pop_va_peek_tren_chong_rong():
    s = SlipStack()
    for operation in (s.pop, s.peek):
        with pytest.raises(IndexError) as error:
            operation()
        assert str(error.value) == "ngăn xếp rỗng"
    assert s.size() == 0
    assert s.head is None
    assert s.is_empty()


def test_push_sau_khi_pop_het():
    s = SlipStack()
    s.push("PX01")
    s.push("PX02")
    s.push("PX03")
    assert s.pop() == "PX03"
    assert s.size() == 2
    assert s.peek() == "PX02"
    assert s.pop() == "PX02"
    assert s.pop() == "PX01"
    assert s.is_empty() and s.size() == 0
    s.push("PX04")
    assert s.head.next is None
    assert s.size() == 1
    assert s.peek() == "PX04"
    assert s.pop() == "PX04"
    assert s.is_empty() and s.size() == 0


def test_peek_hai_lan_lien_tiep():
    s = SlipStack()
    s.push("PX01")
    s.push("PX02")
    top = s.head
    assert s.peek() == "PX02"
    assert s.peek() == "PX02"
    assert s.head is top
    assert s.head.next.value == "PX01"
    assert s.size() == 2
    assert s.pop() == "PX02"
    assert s.pop() == "PX01"
    assert s.is_empty() and s.size() == 0
