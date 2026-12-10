"""Regression checks for the synthetic KPI generator."""
import pandas as pd
from analyze import generate, summarize

def test_grid_and_reproducibility() -> None:
    data = generate()
    assert len(data) == 96
    assert not data.duplicated(["cell", "hour"]).any()
    assert data.cell.nunique() == 4
    pd.testing.assert_frame_equal(data, generate())

def test_bounds() -> None:
    data = generate()
    assert data.load.between(0, 1).all()
    assert (data.throughput_mbps > 0).all()
    assert (data.latency_ms > 0).all()

def test_summary() -> None:
    data = generate()
    result = summarize(data)
    assert len(result) == 4
    for cell, group in data.groupby("cell"):
        assert result.loc[cell, "p95_latency"] == round(group.latency_ms.quantile(.95), 2)
