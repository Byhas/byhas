"""PRB utilization across comparable scheduling intervals.

Run: python -m pytest -q test_prb_utilization.py
Synthetic example: prb_utilization([(20, 100), (90, 300)]) == 27.5.
Counts must use the same direction and resource-time definition; this is
not a standardized vendor counter mapping. Zero capacity is undefined.
"""
from collections.abc import Iterable


def prb_utilization(samples: Iterable[tuple[int, int]]) -> float:
    """Return used resource opportunities as a percentage of capacity."""
    used = capacity = 0
    for occupied, available in samples:
        if type(occupied) is not int or type(available) is not int:
            raise ValueError('Counts must be integers')
        if not 0 <= occupied <= available:
            raise ValueError('Require 0 <= occupied <= available')
        used += occupied
        capacity += available
    if capacity == 0:
        raise ValueError('Total capacity must be positive')
    return 100 * (used / capacity)


def test_weighted() -> None:
    assert abs(prb_utilization([(20, 100), (90, 300)]) - 27.5) < 1e-10


def test_boundaries() -> None:
    assert prb_utilization([(0, 100)]) == 0
    assert prb_utilization([(100, 100), (0, 0)]) == 100


def test_invalid() -> None:
    import pytest
    for samples in ([], [(0, 0)], [(2, 1)], [(-1, 2)], [(1.5, 2)], [(True, 2)]):
        with pytest.raises(ValueError):
            prb_utilization(samples)
