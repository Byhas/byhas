"""Synthetic network telemetry anomaly detection demo."""
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

def generate(seed=42, n=2000):
    rng = np.random.default_rng(seed)
    x = rng.normal([25, 4, 0.3], [5, 1, 0.1], (n, 3))
    y = np.zeros(n, dtype=int)
    idx = rng.choice(n, n // 20, replace=False)
    x[idx] += [35, 8, 3]
    y[idx] = 1
    return np.maximum(x, 0), y

def main():
    x, y = generate()
    train, test, yt, yv = train_test_split(x, y, test_size=0.3, random_state=42, stratify=y)
    model = IsolationForest(contamination=0.05, random_state=42)
    model.fit(train)
    pred = (model.predict(test) == -1).astype(int)
    print(classification_report(yv, pred, zero_division=0))

if __name__ == "__main__":
    main()
