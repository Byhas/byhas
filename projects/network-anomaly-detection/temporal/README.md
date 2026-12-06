# Temporal network anomaly detection

Experimental causal next-step prediction using GRU and LSTM versus persistence on synthetic latency, jitter and packet loss. 2400 observations, chronological 60/20/20 split; scaling fitted on training only. Threshold calibrated at the 99th percentile of known normal validation scores. Test labels used for evaluation only.

Local CPU experiment (PyTorch 2.10.0+cpu): persistence F1 0.1364, GRU 0.6441, LSTM 0.6207; GRU and LSTM false positive rate 0.0090. Three local pytest tests passed. Process peak RSS 400448 KiB (whole process, not per model). Single synthetic seed; no real-world claims. Code and tests are included. Three tests were rerun successfully (1.89 s).

## Reproduce (Linux, Python 3.12 or 3.13)

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install torch==2.10.0 --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
python -m pytest -q
python temporal.py
```

The validation threshold uses known normal labels; this is not fully unsupervised calibration. Elapsed time includes training and scoring. RSS is cumulative for the process. The `resource` module is Unix-specific. CI status must be checked separately.
