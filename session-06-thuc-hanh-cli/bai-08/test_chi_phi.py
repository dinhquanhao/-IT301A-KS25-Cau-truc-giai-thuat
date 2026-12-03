import io
import contextlib

import pytest

with contextlib.redirect_stdout(io.StringIO()):
    from chi_phi import shift_cost, queue_cost


def test_list_rong():
    assert shift_cost("insert", 0, 0) == 0
    assert shift_cost("append", 0) == 0
    with pytest.raises(ValueError, match="chỉ số không hợp lệ"):
        shift_cost("pop", 0, 0)
    assert queue_cost(0, 5) == 0


def test_chi_so_am_n():
    assert shift_cost("pop", 6, -6) == 5
    assert shift_cost("pop", 6, -1) == 0
    with pytest.raises(ValueError, match="chỉ số không hợp lệ"):
        shift_cost("pop", 6, -7)


def test_insert_rat_am():
    assert shift_cost("insert", 6, -99) == 6
    assert shift_cost("insert", 6, 99) == 0
    assert shift_cost("insert", 6, -2) == 2


def test_k_lon_hon_n():
    assert queue_cost(5, 10) == 10
    assert queue_cost(5, 3) == 9
    assert queue_cost(200000, 200000) == 19999900000
