"""Latency metrics aggregation."""

from dataclasses import dataclass
from statistics import median


@dataclass
class LatencyReport:
    p50: float
    p90: float
    p99: float
    max_ms: float
    min_ms: float
    avg: float
    count: int


def percentile(values: list[float], pct: float) -> float:
    """Linear-interpolation percentile (matches numpy default)."""
    if not values:
        return 0.0
    s = sorted(values)
    if len(s) == 1:
        return s[0]
    k = (len(s) - 1) * pct
    f = int(k)
    c = min(f + 1, len(s) - 1)
    if f == c:
        return s[f]
    return s[f] + (s[c] - s[f]) * (k - f)


def build_report(latencies_ms: list[float]) -> LatencyReport:
    if not latencies_ms:
        return LatencyReport(0, 0, 0, 0, 0, 0, 0)
    return LatencyReport(
        p50=percentile(latencies_ms, 0.50),
        p90=percentile(latencies_ms, 0.90),
        p99=percentile(latencies_ms, 0.99),
        max_ms=max(latencies_ms),
        min_ms=min(latencies_ms),
        avg=sum(latencies_ms) / len(latencies_ms),
        count=len(latencies_ms),
    )
