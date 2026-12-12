import pytest
from link_budget import free_space_loss_db, link_margin_db


def test_reference():
    assert free_space_loss_db(1000, 3.5e9) == pytest.approx(103.33, abs=0.02)


def test_distance_doubling():
    assert free_space_loss_db(200, 3.5e9) - free_space_loss_db(100, 3.5e9) == pytest.approx(6.0206, abs=0.0001)


@pytest.mark.parametrize('distance,frequency', [(0, 1), (1, -1), (float('nan'), 1)])
def test_invalid(distance, frequency):
    with pytest.raises(ValueError):
        free_space_loss_db(distance, frequency)


def test_margin():
    assert link_margin_db(30, 10, 0, 100, 2, -90) == 28
