# 5G Performance Analytics

Educational synthetic KPI generator for four cells over 24 hours. Demonstrates aggregation of throughput, 95th-percentile latency and peak load. The load/throughput relationship is deliberately simplified; this is not a calibrated 5G simulator or operator data.

## Run

```sh
python -m pip install numpy pandas
python analyze.py
```

Outputs a per-cell summary and `synthetic_kpis.csv`. The dashboard provides cell and hour filters, KPI cards, trends, utilization and CSV export.

## Dashboard and tests

Run from this project directory:

```sh
python -m pip install -r requirements-dashboard.txt
python -m pytest -q
python -m streamlit run dashboard.py
```

The dashboard is a local demo, not a live network monitor. Thresholds are illustrative, not validated fault detection.
