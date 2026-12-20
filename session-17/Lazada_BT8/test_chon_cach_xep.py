import itertools
import subprocess
import sys
from pathlib import Path

from chon_cach_xep import choose_algorithm, count_out_of_order


SORTED = "Đã xếp: không cần xếp"
REVERSED = "Xếp ngược: đảo list"
NEARLY = "Gần xếp xong: Insertion sort"
SHUFFLED = "Xáo trộn: sorted()"


def check(prices, expected_bad, expected_choice):
    before = prices[:]
    result = count_out_of_order(prices)
    assert type(result) is int
    assert result == expected_bad
    assert prices == before
    assert choose_algorithm(prices) == expected_choice
    assert prices == before


def test_empty_and_single():
    check([], 0, SORTED)
    check([120], 0, SORTED)


def test_sorted_duplicates_and_short_lists():
    check([99, 99], 0, SORTED)
    check([99, 129], 0, SORTED)
    check([75, 99, 99, 129, 149], 0, SORTED)
    check([99, 75], 1, REVERSED)
    check([129, 99, 75], 2, REVERSED)
    check([459, 389, 259, 149, 99], 4, REVERSED)


def test_nearly_and_shuffled():
    check([75, 129, 99, 149, 199], 1, NEARLY)
    check([129, 75, 149, 99], 2, NEARLY)
    check([259, 99, 389, 149, 459, 129], 3, SHUFFLED)
    check([5, 5, 4, 3], 2, NEARLY)


def test_exhaustive_small_lists():
    for n in range(7):
        for values in itertools.product((75, 99, 129), repeat=n):
            prices = list(values)
            bad = sum(left > right for left, right in zip(prices, prices[1:]))
            if bad == 0:
                expected = SORTED
            elif bad == len(prices) - 1:
                expected = REVERSED
            elif bad in (1, 2):
                expected = NEARLY
            else:
                expected = SHUFFLED
            check(prices, bad, expected)


def test_console_output():
    script = Path(__file__).with_name("chon_cach_xep.py")
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(script)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    expected = (
        "[75, 99, 99, 129, 149] -> 0 | Đã xếp: không cần xếp\n"
        "[75, 129, 99, 149, 199] -> 1 | Gần xếp xong: Insertion sort\n"
        "[459, 389, 259, 149, 99] -> 4 | Xếp ngược: đảo list\n"
        "[259, 99, 389, 149, 459, 129] -> 3 | Xáo trộn: sorted()\n"
        "[120] -> 0 | Đã xếp: không cần xếp\n"
        "[] -> 0 | Đã xếp: không cần xếp\n"
    )
    assert result.stdout == expected
