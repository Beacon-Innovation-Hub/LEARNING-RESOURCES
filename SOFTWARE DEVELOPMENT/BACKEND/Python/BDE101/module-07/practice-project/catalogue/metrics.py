import math
import statistics
import time

from django.db import connection
from django.test.utils import CaptureQueriesContext


def nearest_rank(values, percentile):
    if not values or not 0 < percentile <= 100 or any(
        not math.isfinite(value) or value < 0 for value in values
    ):
        raise ValueError("non-empty nonnegative finite samples and percentile in (0,100] required")
    return sorted(values)[math.ceil(len(values) * percentile / 100) - 1]


def measure(fn, runs=5):
    if not 1 <= runs <= 20:
        raise ValueError("runs must be 1–20")
    counts, durations = [], []
    for _ in range(runs):
        with CaptureQueriesContext(connection) as captured:
            start = time.perf_counter()
            fn()
            durations.append((time.perf_counter() - start) * 1000)
        counts.append(len(captured))
    return {
        "runs": runs,
        "sql_queries": counts,
        "median_ms": round(statistics.median(durations), 3),
        "p95_ms": round(nearest_rank(durations, 95), 3),
    }
