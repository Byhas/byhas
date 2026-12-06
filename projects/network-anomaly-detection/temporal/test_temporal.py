import numpy as np
from temporal import telemetry, windows, evaluate


def test_causal_windows():
    x = np.arange(90,dtype=np.float32).reshape(30,3)
    a,b = windows(x)
    np.testing.assert_array_equal(a[0],x[:24])
    np.testing.assert_array_equal(b[0],x[24])


def test_clean_training_and_events():
    x,y = telemetry()
    assert x.shape == (2400,3)
    assert not y[:1440].any()
    assert y[1440:1920].any() and y[1920:].any()


def test_metrics():
    assert evaluate(np.array([0.,1.]),np.array([0,1]),.5)['f1'] == 1
