from ma_khuyen_mai import clean_codes, new_codes


def test_empty_batch():
    assert clean_codes([]) == []
    assert new_codes([], []) == []


def test_blank_codes():
    assert clean_codes(["", "   ", "\t\n"]) == []


def test_normalization_and_order():
    assert clean_codes([" giam20 ", "GIAM20", "Giam20", "z", "a", "Z"]) == ["GIAM20", "Z", "A"]
    assert clean_codes(["XANH50", " xanhtet ", "GIAM20", "", "XANH50", "Giam20 ", "SANBAY", "   "]) == ["XANH50", "XANHTET", "GIAM20", "SANBAY"]


def test_new_codes_case_insensitive():
    assert new_codes([" giam20 ", "sanbay"], ["SANBAY", "DEMMUA", "giam20", " demmua ", "MUAXUAN"]) == ["DEMMUA", "MUAXUAN"]


def test_no_new_codes_and_large_batch():
    assert new_codes(["A", " b "], ["a", "B", "", "a"]) == []
    old = ["M%06d" % i for i in range(60000)]
    incoming = ["M%06d" % i for i in range(30000, 90000)]
    assert new_codes(old, incoming) == ["M%06d" % i for i in range(60000, 90000)]
