from chuyen_re_nhat import cheapest, merge_sort_by

TRIPS = [("05:30",250,"FT101"),("06:30",290,"FT108"),("07:00",310,"FT102"),("09:15",250,"FT103"),("10:00",275,"FT110"),("13:00",290,"FT105")]
SMALL = [("05:00",300,"A"),("06:00",200,"B")]
TIES = [("05:00",250,"A"),("06:00",250,"B"),("07:00",250,"C")]

def test_main():
    original = TRIPS[:]
    assert cheapest(TRIPS,3) == ['FT101','FT103','FT110']
    assert cheapest(TRIPS,2) == ['FT101','FT103']
    assert cheapest(TRIPS,-1) == []
    assert cheapest(TRIPS,10) == ['FT101','FT103','FT110','FT108','FT105','FT102']
    assert TRIPS == original

def test_zero():
    assert cheapest(SMALL,0) == []

def test_large():
    assert cheapest(SMALL,10) == ['B','A']

def test_empty():
    assert cheapest([],3) == []

def test_stable():
    assert cheapest(TIES,3) == ['A','B','C']
    assert merge_sort_by(TIES,lambda t:t[1]) == TIES
    assert merge_sort_by(TIES,lambda t:t[1]) is not TIES
