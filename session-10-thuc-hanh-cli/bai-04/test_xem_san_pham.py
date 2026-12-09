from xem_san_pham import ProductBrowser


def test_back_at_home():
    b = ProductBrowser("Trang chủ")
    assert b.back() == "Trang chủ"
    assert b.back() == "Trang chủ"
    assert b.forward() == "Trang chủ"
    assert b.current() == "Trang chủ"
    assert b._back == [] and b._forward == []


def test_forward_without_back():
    b = ProductBrowser("Trang chủ")
    b.visit("A")
    assert b.forward() == "A"
    assert b.forward() == "A"
    assert b.back() == "Trang chủ"
    assert b.forward() == "A"
    assert b.back() == "Trang chủ"


def test_back_all_then_forward_all():
    b = ProductBrowser("Trang chủ")
    for page in ("A", "B", "C"):
        b.visit(page)
    assert [b.back() for _ in range(4)] == ["B", "A", "Trang chủ", "Trang chủ"]
    assert [b.forward() for _ in range(4)] == ["A", "B", "C", "C"]
    assert b.back() == "B"
    assert b.forward() == "C"


def test_visit_clears_forward():
    b = ProductBrowser("Trang chủ")
    for page in ("Điện thoại", "iPhone 15", "Ốp lưng"):
        b.visit(page)
    assert b.back() == "iPhone 15"
    assert b.back() == "Điện thoại"
    assert b.forward() == "iPhone 15"
    assert b.back() == "Điện thoại"
    b.visit("Sạc dự phòng")
    assert b._forward == []
    assert b.forward() == "Sạc dự phòng"
    assert [b.back() for _ in range(4)] == ["Điện thoại", "Trang chủ", "Trang chủ", "Trang chủ"]
    assert b.current() == "Trang chủ"
    assert [b.forward() for _ in range(3)] == ["Điện thoại", "Sạc dự phòng", "Sạc dự phòng"]
