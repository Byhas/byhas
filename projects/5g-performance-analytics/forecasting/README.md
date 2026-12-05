# Cell load forecasting benchmark

A one-hour-ahead load forecast can help network operations teams anticipate capacity pressure. This educational extension uses 1,200 synthetic hourly observations with daily/weekly seasonality, drift and noise; no operator data or calibrated 5G simulator is used.

## Reproduce

From this directory, with Python 3.11+:

```sh
python -m pip install numpy torch pytest
python -m pytest -q
python forecast.py
```

Seed 7; CPU; 48-hour lookback. Targets are split chronologically at 720 and 960. Normalization uses training data only. Validation MSE selects the checkpoint; test targets are not used for fitting. Rolling one-step evaluation assumes actual observations up to the preceding hour are available. This is not a multi-step forecast.

## Observed local run (2026-12-05)

PyTorch 2.10.0+cpu; two pytest tests passed.

| Model | MAE | RMSE | Training seconds | Python peak bytes |
|---|---:|---:|---:|---:|
| Persistence | 3.994 | 4.909 | — | — |
| Daily naive | 4.229 | 5.172 | — | — |
| GRU | 3.044 | 3.740 | 1.534 | 28812 |
| LSTM | 2.984 | 3.773 | 0.539 | 15965 |

Errors are in synthetic load units. Timing is one run, not a controlled speed comparison. tracemalloc measures Python allocations only, not native tensor memory or process RSS. Single seed, single synthetic series: no evidence of real-world superiority. Next steps: multiple seeds, regime shifts, native memory profiling and operator-data validation.
