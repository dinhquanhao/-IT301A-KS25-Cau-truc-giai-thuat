from tra_khach_hang import find_phone, priority_orders

VIP = ["0901112233", "0912345678", "0938765432", "0977001122"]
ORDERS = [
    ("GH10021", "0901112233"),
    ("GH10047", "0988888888"),
    ("GH10052", "0977001122"),
    ("GH10088", "0912345678"),
    ("GH10113", "0800000000"),
]


def test_empty():
    assert find_phone([], "0901112233") is None
    assert priority_orders(ORDERS, []) == []


def test_below_minimum():
    assert find_phone(VIP, "0800000000") is None
    assert priority_orders([ORDERS[4]], VIP) == []


def test_above_maximum():
    assert find_phone(VIP, "0988888888") is None
    assert find_phone(VIP, "0999999999") is None
    assert priority_orders([ORDERS[1]], VIP) == []


def test_first():
    assert find_phone(VIP, "0901112233") == 0
    assert priority_orders([ORDERS[0]], VIP) == ["GH10021"]
    assert priority_orders(ORDERS, VIP) == ["GH10021", "GH10052", "GH10088"]


def test_last():
    assert find_phone(VIP, "0977001122") == 3
    assert priority_orders([ORDERS[2]], VIP) == ["GH10052"]
