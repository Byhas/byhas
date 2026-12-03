"""Generate and summarize synthetic 5G cell KPIs (not field measurements)."""
import numpy as np
import pandas as pd

def generate(seed=42):
    rng = np.random.default_rng(seed)
    rows = []
    for cell in range(1, 5):
        for hour in range(24):
            load = np.clip(0.45 + 0.3*np.sin((hour-8)*np.pi/12) + rng.normal(0,.06), .05,.98)
            rows.append((cell,hour,load, max(1, 500*(1-load)+rng.normal(0,15)),
                         max(1, 8+35*load+rng.normal(0,2))))
    return pd.DataFrame(rows,columns=["cell","hour","load","throughput_mbps","latency_ms"])

def summarize(df):
    return df.groupby("cell").agg(mean_throughput=("throughput_mbps","mean"),
        p95_latency=("latency_ms",lambda x:x.quantile(.95)),
        peak_load=("load","max")).round(2)

if __name__ == "__main__":
    df = generate()
    print(summarize(df).to_string())
    df.to_csv("synthetic_kpis.csv",index=False)
