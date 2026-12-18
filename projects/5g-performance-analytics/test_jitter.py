"""Synthetic packet-delay variation demo; not an RFC 3550 estimator.
Run: python -m pytest -q test_jitter.py
"""
from math import isfinite
from statistics import mean
from typing import Sequence


def mean_delay_variation(delays_ms: Sequence[float]) -> float:
    """Mean absolute difference between consecutive one-way delays in ms."""
    if len(delays_ms) < 2 or any(not isfinite(x) or x < 0 for x in delays_ms):
        raise ValueError('Provide at least two finite nonnegative delays')
    return mean(abs(b-a) for a,b in zip(delays_ms, delays_ms[1:]))


def test_constant() -> None:
    assert mean_delay_variation([10, 10, 10]) == 0


def test_variable() -> None:
    assert mean_delay_variation([10, 14, 12]) == 3


def test_invalid() -> None:
    import pytest
    for values in ([], [1], [1, -1], [1, float('nan')], [1, float('inf')]):
        with pytest.raises(ValueError):
            mean_delay_variation(values)


if __name__ == '__main__':
    print(mean_delay_variation([10, 14, 12]))
