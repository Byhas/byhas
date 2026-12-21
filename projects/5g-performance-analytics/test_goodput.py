"""Synthetic application goodput in decimal Mbps over disjoint windows.

Run: python -m pytest -q test_goodput.py
Payload bytes exclude retransmissions and protocol overhead. Idle observed
windows count toward elapsed time; unobserved gaps do not.
"""
from collections.abc import Iterable
from math import fsum, isfinite

import pytest


def goodput_mbps(windows: Iterable[tuple[int, float]]) -> float:
    """Aggregate (unique delivered payload bytes, observed seconds)."""
    total_bytes = 0
    durations = []
    for payload, seconds in windows:
        if type(payload) is not int or payload < 0:
            raise ValueError("Payload must be a nonnegative integer")
        if not isfinite(seconds) or seconds <= 0:
            raise ValueError("Duration must be finite and positive")
        total_bytes += payload
        durations.append(seconds)
    if not durations:
        raise ValueError("No observation windows")
    return total_bytes * 8 / fsum(durations) / 1_000_000


def test_weighted() -> None:
    assert goodput_mbps([(1_000_000, 1), (0, 3)]) == 2


def test_zero() -> None:
    assert goodput_mbps([(0, 1)]) == 0


@pytest.mark.parametrize("windows", [[], [(-1, 1)], [(1, 0)], [(1, float('nan'))], [(1, float('inf'))], [(1.5, 1)]])
def test_invalid(windows: list[tuple[int, float]]) -> None:
    with pytest.raises(ValueError):
        goodput_mbps(windows)
