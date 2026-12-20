import itertools
import subprocess
import sys
from pathlib import Path

from dem_so_sanh import bubble_sort_dem, insertion_sort_dem, selection_sort_dem


ALGORITHMS = (selection_sort_dem, bubble_sort_dem, insertion_sort_dem)


def check_case(data, expected):
    for sort, count in zip(ALGORITHMS, expected):
        a = list(data)
        actual = sort(a)
        assert type(actual) is int
        assert actual == count, (sort.__name__, data, actual, count)
        assert a == sorted(data)


def test_four_sample_cases():
    check_case([12, 18, 25, 31, 40], (10, 4, 4))
    check_case([12, 25, 18, 31, 40], (10, 7, 5))
    check_case([31, 12, 40, 18, 25], (10, 9, 8))
    check_case([40, 31, 25, 18, 12], (10, 10, 10))


def test_empty_and_single():
    check_case([], (0, 0, 0))
    check_case([42], (0, 0, 0))


def test_hundred_elements():
    check_case(list(range(1, 101)), (4950, 99, 99))
    check_case(list(range(100, 0, -1)), (4950, 4950, 4950))


def test_actual_comparison_count():
    class Tracked:
        comparisons = 0

        def __init__(self, value):
            self.value = value

        def __lt__(self, other):
            Tracked.comparisons += 1
            return self.value < other.value

        def __gt__(self, other):
            Tracked.comparisons += 1
            return self.value > other.value

    # Kiểm tra mọi list độ dài 0–5 từ ba giá trị, có cả số âm và giá trị trùng.
    for n in range(6):
        for values in itertools.product((-1, 0, 1), repeat=n):
            for sort in ALGORITHMS:
                a = [Tracked(value) for value in values]
                Tracked.comparisons = 0
                reported = sort(a)
                assert reported == Tracked.comparisons, (sort.__name__, values)
                assert [item.value for item in a] == sorted(values)


def test_console_output():
    script = Path(__file__).with_name("dem_so_sanh.py")
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(script)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    expected = "Dữ liệu        Selection Bubble Insertion\n"
    for name, counts in (
        ("đã xếp", (10, 4, 4)),
        ("gần xếp xong", (10, 7, 5)),
        ("xáo trộn", (10, 9, 8)),
        ("xếp ngược", (10, 10, 10)),
    ):
        expected += "%-14s %9d %6d %9d\n" % (name, *counts)
    assert result.stdout == expected
