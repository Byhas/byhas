"""Offline latency SLA summary for synthetic or authorized telemetry.

Run: python latency_sla.py --threshold 20 10 20 30
Tests: python -m pytest -q latency_sla.py
A breach is strictly greater than the threshold; p95 uses nearest rank.
"""
import argparse
import json
import math
from typing import Iterable


def summarize_latency(samples: Iterable[float], threshold: float) -> dict[str, float | int]:
    """Return count, nearest-rank p95 and breach percentage in milliseconds."""
    values = sorted(samples)
    if not values or not math.isfinite(threshold) or threshold < 0:
        raise ValueError("Nonempty samples and a finite nonnegative threshold required")
    if any(not math.isfinite(v) or v < 0 for v in values):
        raise ValueError("Latency must be finite and nonnegative")
    count = len(values)
    breaches = sum(v > threshold for v in values)
    return {"count": count, "p95_ms": values[math.ceil(.95 * count) - 1],
            "breaches": breaches, "breach_pct": 100 * breaches / count}


def test_boundary():
    assert summarize_latency([10, 20, 30], 20) == {
        "count": 3, "p95_ms": 30, "breaches": 1, "breach_pct": 100 / 3}


def test_nearest_rank():
    assert summarize_latency(range(1, 21), 20)["p95_ms"] == 19


def test_invalid():
    import pytest
    for samples, threshold in [([], 20), ([float("nan")], 20), ([-1], 20), ([1], -1)]:
        with pytest.raises(ValueError):
            summarize_latency(samples, threshold)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threshold", type=float, required=True)
    parser.add_argument("samples", type=float, nargs="+")
    args = parser.parse_args()
    print(json.dumps(summarize_latency(args.samples, args.threshold), indent=2))
