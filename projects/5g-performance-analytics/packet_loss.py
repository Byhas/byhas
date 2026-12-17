"""Aggregate packet loss from synthetic or authorized interval counters.

Run: python packet_loss.py 100:99 900:891
Test: python -m pytest -q packet_loss.py
Counters are interval totals, not cumulative snapshots.
"""
import argparse
import json
from collections.abc import Iterable


def loss_report(intervals: Iterable[tuple[int, int]]) -> dict[str, int | float]:
    """Return traffic-weighted loss; reject invalid or empty traffic."""
    sent = received = 0
    for tx, rx in intervals:
        if type(tx) is not int or type(rx) is not int or not 0 <= rx <= tx:
            raise ValueError('Expected integer counters with 0 <= received <= sent')
        sent += tx
        received += rx
    if sent == 0:
        raise ValueError('Packet loss is undefined without transmitted packets')
    return {'sent': sent, 'received': received, 'lost': sent - received,
            'loss_pct': 100 * (sent - received) / sent}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('intervals', nargs='+', help='sent:received pairs')
    args = parser.parse_args()
    try:
        pairs = []
        for item in args.intervals:
            tx, rx = item.split(':')
            pairs.append((int(tx), int(rx)))
        print(json.dumps(loss_report(pairs)))
    except ValueError as exc:
        parser.error(str(exc))


def test_weighted_loss() -> None:
    assert loss_report([(100, 90), (900, 900)]) == {
        'sent': 1000, 'received': 990, 'lost': 10, 'loss_pct': 1.0}


def test_zero_and_total_loss() -> None:
    assert loss_report([(10, 10)])['loss_pct'] == 0
    assert loss_report([(10, 0)])['loss_pct'] == 100


def test_invalid_counters() -> None:
    import pytest
    for pairs in ([], [(0, 0)], [(1, 2)], [(-1, 0)], [(2, -1)], [(1.5, 1)]):
        with pytest.raises(ValueError):
            loss_report(pairs)


if __name__ == '__main__':
    main()
