from gom_tuyen import find_route

ROUTES = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]


def test_empty_and_single():
    assert find_route([], "Q1-07") is None
    assert find_route(["Q1-07"], "Q1-01") is None
    assert find_route(["Q1-07"], "Q3-02") is None
    assert find_route(["Q1-07"], "Q1-07") == 0


def test_two_routes():
    routes = ["BT-02", "Q1-07"]
    assert find_route(routes, "BT-02") == 0
    assert find_route(routes, "Q1-07") == 1


def test_first_last_and_middle():
    assert find_route(ROUTES, "BT-02") == 0
    assert find_route(ROUTES, "TD-11") == 5
    assert find_route(ROUTES, "Q1-01") == 1
    assert find_route(ROUTES, "Q1-07") == 2
    assert find_route(ROUTES, "Q3-02") == 3
    assert find_route(ROUTES, "TD-05") == 4


def test_missing():
    assert find_route(ROUTES, "Q2-04") is None
    assert find_route(ROUTES, "AA-00") is None
    assert find_route(ROUTES, "ZZ-99") is None
