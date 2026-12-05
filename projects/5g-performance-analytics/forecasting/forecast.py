"""Synthetic cell-load forecasting with chronological holdouts."""
import json
import time
import tracemalloc
import numpy as np
import torch
from torch import nn


def series(seed: int = 7) -> np.ndarray:
    rng = np.random.default_rng(seed)
    t = np.arange(1200)
    return (50 + 15*np.sin(2*np.pi*t/24) + 5*np.sin(2*np.pi*t/168)
            + 0.008*t + rng.normal(0, 3, len(t))).astype(np.float32)


def windows(y: np.ndarray, start: int, end: int, lookback: int = 48):
    idx = np.arange(max(start, lookback), end)
    return np.stack([y[i-lookback:i] for i in idx]), y[idx]


class Forecaster(nn.Module):
    def __init__(self, kind: str):
        super().__init__()
        self.rnn = {'GRU': nn.GRU, 'LSTM': nn.LSTM}[kind](1, 16, batch_first=True)
        self.head = nn.Linear(16, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h, _ = self.rnn(x.unsqueeze(-1))
        return self.head(h[:, -1]).squeeze(-1)


def run() -> dict:
    torch.manual_seed(7)
    torch.set_num_threads(1)
    y = series()
    mu, sd = y[:720].mean(), y[:720].std()
    z = (y-mu)/sd
    train, val, test = [tuple(torch.from_numpy(a) for a in windows(z, s, e))
                        for s, e in [(0,720),(720,960),(960,1200)]]
    x, target = test
    def metrics(p):
        err = (p-target)*sd
        return {'mae': float(err.abs().mean()), 'rmse': float(err.square().mean().sqrt())}
    out = {'persistence': metrics(x[:, -1]), 'daily_naive': metrics(x[:, -24])}
    for kind in ('GRU', 'LSTM'):
        model = Forecaster(kind)
        opt = torch.optim.Adam(model.parameters(), lr=0.01)
        best, state = float('inf'), None
        tracemalloc.start()
        start = time.perf_counter()
        for _ in range(20):
            model.train()
            for ids in torch.randperm(len(train[0])).split(64):
                opt.zero_grad()
                loss = (model(train[0][ids])-train[1][ids]).square().mean()
                loss.backward()
                opt.step()
            model.eval()
            with torch.no_grad():
                score = float((model(val[0])-val[1]).square().mean())
            if score < best:
                best, state = score, {k:v.clone() for k,v in model.state_dict().items()}
        model.load_state_dict(state)
        elapsed = time.perf_counter()-start
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        with torch.no_grad():
            out[kind] = dict(metrics(model(x)), train_seconds=elapsed,
                             python_peak_bytes=peak, validation_mse=best)
    return out


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
