# 5G Performance Analytics

Educational synthetic KPI generator for four cells over 24 hours. Demonstrates aggregation of throughput, 95th-percentile latency and peak load. The load/throughput relationship is deliberately simplified; this is not a calibrated 5G simulator or operator data.

## Run

```sh
python -m pip install numpy pandas
python analyze.py
```

Outputs a per-cell summary and `synthetic_kpis.csv`. Next: interactive dashboard, tests and more realistic traffic patterns. Initial script not yet execution-tested.
