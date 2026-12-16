from danh_ba_tai_xe import DriverTable


class LegacyDriverTable(DriverTable):
    def _index(self, code):
        h = 0
        for ch in code:
            h = h + ord(ch)
        return h % 8


codes = [f'TX{i:05d}' for i in range(10000, 30000)]
for label, cls in [('Trước sửa', LegacyDriverTable), ('Sau sửa', DriverTable)]:
    table = cls(32768)
    for code in codes:
        table.put(code, code)
    comparisons = 0
    for code in codes:
        for pair in table._buckets[table._index(code)]:
            comparisons += 1
            if pair[0] == code:
                assert pair[1] == code
                break
        else:
            raise AssertionError(code)
    print(f'{label}: {table._size} tài xế, {table.used_buckets()} ô dùng, '
          f'ô dài nhất {table.longest_bucket()}, {comparisons / len(codes):.4f} so sánh/get thành công')
