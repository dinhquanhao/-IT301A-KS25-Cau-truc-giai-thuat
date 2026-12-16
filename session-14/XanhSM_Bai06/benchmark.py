from time import perf_counter
from statistics import median
from ma_khuyen_mai import new_codes


def legacy_clean_codes(codes):
    return list(set(code.strip() for code in codes))


def legacy_new_codes(existing, incoming):
    old = legacy_clean_codes(existing)
    return [code for code in legacy_clean_codes(incoming) if code not in old]


def measure(fn, old, incoming, repeats=3):
    times = []
    for _ in range(repeats):
        start = perf_counter()
        result = fn(old, incoming)
        times.append(perf_counter() - start)
        assert len(result) == len(incoming) // 2
    return median(times)


if __name__ == '__main__':
    print('n | legacy (s) | fixed (s)')
    for n in (5000, 10000, 20000):
        old = ['M%06d' % i for i in range(n)]
        incoming = ['M%06d' % i for i in range(n // 2, n + n // 2)]
        before = measure(legacy_new_codes, old, incoming)
        after = measure(new_codes, old, incoming)
        print(f'{n} | {before:.6f} | {after:.6f}', flush=True)
    n = 60000
    old = ['M%06d' % i for i in range(n)]
    incoming = ['M%06d' % i for i in range(n // 2, n + n // 2)]
    print(f'60000 | skipped | {measure(new_codes, old, incoming):.6f}')
