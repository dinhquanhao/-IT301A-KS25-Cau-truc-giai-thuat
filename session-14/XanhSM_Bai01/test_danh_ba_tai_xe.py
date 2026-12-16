from danh_ba_tai_xe import DriverTable


def test_hoan_vi():
    table = DriverTable(16)
    assert table._index('TX1001') == 4
    assert table._index('TX1010') == 2
    assert table._index('TX2100') == 3


def test_capacity():
    for capacity in (8, 16, 32, 32768):
        table = DriverTable(capacity)
        for code in ('TX1006', 'TX1001', 'TX12345', 'TX99999'):
            h = 0
            for ch in code:
                h = h * 31 + ord(ch)
            assert table._index(code) == h % capacity
    assert DriverTable(16)._index('TX1006') == 9


def test_get_default():
    table = DriverTable(16)
    table.put('TX1001', 'A')
    assert table.get('TX1001') == 'A'
    assert table.get('TX9999') is None
    assert table.get('TX9999', 'không có') == 'không có'


def test_update_and_collision():
    table = DriverTable(16)
    table.put('TX1001', 'A')
    table.put('TX1100', 'B')
    table.put('TX1001', 'C')
    assert table._size == 2
    assert table.get('TX1001') == 'C'
    assert table.get('TX1100') == 'B'
    assert table.longest_bucket() == 2


def test_distribution():
    table = DriverTable(16)
    codes = ['TX1001', 'TX1002', 'TX1003', 'TX1004', 'TX1005', 'TX1006',
             'TX1010', 'TX1100', 'TX2001', 'TX1020', 'TX1200', 'TX2100']
    for i, code in enumerate(codes, 1):
        table.put(code, f'Tài xế {i}')
    assert table._size == 12
    assert table.used_buckets() == 9
    assert table.longest_bucket() == 2
    assert table.get('TX2100') == 'Tài xế 12'
