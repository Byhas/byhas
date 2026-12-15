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

## Latency SLA CLI

From the repository root, run the standalone analyzer with synthetic millisecond samples:

```sh
python projects/5g-performance-analytics/latency_sla.py --threshold 20 10 20 30
python -m pytest -q projects/5g-performance-analytics/latency_sla.py
```

Expected JSON: count 3, p95_ms 30, breaches 1, breach_pct approximately 33.33. Equality with the threshold is compliant; p95 uses nearest rank. The explicit pytest path is necessary because the embedded tests are not discovered by default filename patterns.

Verification on 2026-12-15: all three embedded tests passed locally against blob `4bac565fa87d61b3889e3af71ca077d40d2fae51` (also present in commit `4c92e96df60b3f44c912058fc83470ff18c0a1d7`). The synthetic CLI example produced the expected output. This does not validate live network performance.
