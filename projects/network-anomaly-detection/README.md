# Network anomaly detection

Educational prototype using Isolation Forest on synthetic network telemetry: latency (ms), jitter (ms), and packet loss (%). Artificial anomalies shift all three features. A stratified holdout is used for evaluation; labels are not passed to model.fit. The contamination setting assumes a 5% anomaly rate.

## Run

```sh
python -m pip install numpy scikit-learn
python detect.py
```

The script prints precision, recall and F1 on held-out synthetic data. Results are not evidence of real-world network performance. Next steps: tests, realistic time-series telemetry, dashboard and independent evaluation. This initial version has not yet been execution-tested.
