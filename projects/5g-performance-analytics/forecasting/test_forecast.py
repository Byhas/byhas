import numpy as np
import torch
from forecast import series, windows, Forecaster


def test_temporal_boundaries():
    y = np.arange(1200)
    x, t = windows(y, 720, 960)
    assert t[0] == 720 and t[-1] == 959
    assert np.all(x[:, -1] == t-1)
    assert x[0, 0] == 672


def test_seed_and_shapes():
    assert np.array_equal(series(), series())
    for kind in ('GRU', 'LSTM'):
        assert Forecaster(kind)(torch.zeros(3, 48)).shape == (3,)
