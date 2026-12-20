"""Availability from non-overlapping observation windows (seconds).

Run: python -m pytest -q test_availability.py
Synthetic example: availability([(3600, 36)]) == 99.0.
Unobserved time is excluded; this is not a live network SLA report.
"""
from collections.abc import Iterable
from math import isfinite, fsum

import pytest


def availability(windows: Iterable[tuple[float, float]]) -> float:
    """Return time-weighted availability percent from (duration, downtime)."""
    durations, outages = [], []
    for duration, downtime in windows:
        if not (isfinite(duration) and isfinite(downtime) and 0 <= downtime <= duration and duration > 0):
            raise ValueError("Invalid observation window")
        durations.append(duration)
        outages.append(downtime)
    if not durations:
        raise ValueError("No observation windows")
    return 100 * (1 - fsum(outages) / fsum(durations))


def test_weighted() -> None:
    assert availability([(100, 10), (900, 0)]) == pytest.approx(99)


def test_boundaries() -> None:
    assert availability([(60, 0)]) == 100
    assert availability([(60, 60)]) == 0


@pytest.mark.parametrize("windows", [[], [(0, 0)], [(10, 11)], [(10, -1)], [(float('nan'), 0)]])
def test_invalid(windows: list[tuple[float, float]]) -> None:
    with pytest.raises(ValueError):
        availability(windows)
