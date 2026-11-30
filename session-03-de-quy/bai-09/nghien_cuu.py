"""Nghiên cứu cách đo thời gian đáng tin trong Python với report_fast trên 50.000 đơn."""
import statistics
import time
import timeit

from bao_cao_ca import make_big_orders, report_fast


def measure_perf_counter(orders, runs=20):
    """Đo runs lần riêng lẻ bằng time.perf_counter(), trả về (min, max, median) theo ms."""
    times_ms = []
    for _ in range(runs):
        start = time.perf_counter()
        report_fast(orders, 3)
        end = time.perf_counter()
        times_ms.append((end - start) * 1000)
    return min(times_ms), max(times_ms), statistics.median(times_ms)


def measure_timeit_repeat(orders, repeat=5, number=10):
    """Đo bằng timeit.repeat, quy đổi về ms cho 1 lần chạy, trả về (min, max, median)."""
    raw_seconds = timeit.repeat(lambda: report_fast(orders, 3), repeat=repeat, number=number)
    times_ms = [(t / number) * 1000 for t in raw_seconds]
    return min(times_ms), max(times_ms), statistics.median(times_ms)


if __name__ == "__main__":
    sample_orders = make_big_orders(50000)
    p_min, p_max, p_med = measure_perf_counter(sample_orders, runs=20)
    t_min, t_max, t_med = measure_timeit_repeat(sample_orders, repeat=5, number=10)

    print(f"20 lần perf_counter (ms): nhỏ nhất={p_min:.2f}, lớn nhất={p_max:.2f}, trung vị={p_med:.2f}")
    print(f"timeit.repeat(5, 10) (ms): nhỏ nhất={t_min:.2f}, lớn nhất={t_max:.2f}, trung vị={t_med:.2f}")
