"""Synthetic handover KPI: aggregate successful and attempted handovers.

Run: python -m pytest -q test_handover_kpi.py
Example: handover_success_pct([(90, 100), (1, 10)]) -> 82.727...
Zero attempts yield None (undefined), not zero percent.
"""
from collections.abc import Iterable


def handover_success_pct(rows: Iterable[tuple[int, int]]) -> float | None:
    """Return attempt-weighted success percentage from (successes, attempts)."""
    successes = attempts = 0
    for s, a in rows:
        if type(s) is not int or type(a) is not int or not 0 <= s <= a:
            raise ValueError('Expected integer counts: 0 <= successes <= attempts')
        successes += s
        attempts += a
    return 100 * successes / attempts if attempts else None


def test_weighted():
    import pytest
    assert handover_success_pct([(90, 100), (1, 10)]) == pytest.approx(100 * 91 / 110)


def test_no_attempts():
    assert handover_success_pct([]) is None
    assert handover_success_pct([(0, 0)]) is None


def test_boundaries():
    assert handover_success_pct([(0, 5)]) == 0
    assert handover_success_pct([(5, 5)]) == 100


def test_invalid():
    import pytest
    for row in [(2, 1), (-1, 1), (0, -1), (True, 1), (0.5, 1)]:
        with pytest.raises(ValueError):
            handover_success_pct([row])
