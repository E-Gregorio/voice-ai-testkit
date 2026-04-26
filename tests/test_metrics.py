"""Unit tests for metrics."""

from voice_ai_testkit.metrics import build_report, percentile


def test_percentile_single_value():
    assert percentile([100], 0.5) == 100


def test_percentile_basic():
    values = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    assert percentile(values, 0.5) == 55.0


def test_build_report_empty():
    r = build_report([])
    assert r.count == 0
    assert r.p50 == 0


def test_build_report_basic():
    r = build_report([100, 200, 300, 400, 500])
    assert r.count == 5
    assert r.min_ms == 100
    assert r.max_ms == 500
    assert r.avg == 300
