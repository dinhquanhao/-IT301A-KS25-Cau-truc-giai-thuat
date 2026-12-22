import pytest
from gop_lich import merge

@pytest.mark.parametrize('left,right,expected', [
    (['05:30','07:00','09:15','13:00'], ['06:00','07:00','10:30','22:00'], ['05:30','06:00','07:00','07:00','09:15','10:30','13:00','22:00']),
    ([], ['06:00'], ['06:00']),
    ([], [], []),
    (['05:30'], ['06:00','10:30','22:00'], ['05:30','06:00','10:30','22:00']),
    (['07:00','09:15'], ['07:00'], ['07:00','07:00','09:15']),
])
def test_merge(left, right, expected):
    a, b = left.copy(), right.copy()
    result = merge(left, right)
    assert result == expected
    assert left == a and right == b
    assert result is not left and result is not right
