import io
import contextlib

import pytest

with contextlib.redirect_stdout(io.StringIO()):
    from bang_gia import FareTable


def test_mot_muc():
    t = FareTable([5000])
    assert t.last() == 5000
    assert t.size() == 1


def test_chi_so_bang_size():
    t = FareTable([12000, 10000, 9000, 8000])
    with pytest.raises(IndexError, match="Chỉ số ngoài phạm vi bảng giá"):
        t.get(4)
    with pytest.raises(IndexError, match="Chỉ số ngoài phạm vi bảng giá"):
        t.set(4, 1)


def test_chi_so_am():
    t = FareTable([12000, 10000, 9000, 8000])
    with pytest.raises(IndexError, match="Chỉ số ngoài phạm vi bảng giá"):
        t.get(-1)


def test_sua_gia_muc_cuoi():
    t = FareTable([12000, 10000, 9000, 8000])
    t.set(3, 7000)
    assert [t.get(i) for i in range(t.size())] == [12000, 10000, 9000, 7000]
    assert t.size() == 4
    assert t.last() == 7000
