"""Causal next-step anomaly scoring on synthetic network telemetry."""
import json
import time
import resource
import numpy as np
import torch
from torch import nn
from sklearn.metrics import average_precision_score, precision_recall_fscore_support


def telemetry(seed: int = 42) -> tuple[np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    t = np.arange(2400)
    load = np.sin(t * 2 * np.pi / 96)
    x = np.column_stack((30 + 8*load, 5 + 2*load, 1 + .3*load))
    x += rng.normal(0, [.8, .3, .1], x.shape)
    y = np.zeros(len(t), dtype=int)
    for start in [1510, 1640, 1810, 1990, 2190, 2310]:
        x[start:start+12] += [5, 2, .5]
        y[start:start+12] = 1
    return x.astype(np.float32), y


def windows(x: np.ndarray, width: int = 24) -> tuple[torch.Tensor, torch.Tensor]:
    return torch.tensor(np.stack([x[i-width:i] for i in range(width,len(x))])), torch.tensor(x[width:])


class Predictor(nn.Module):
    def __init__(self, kind: str) -> None:
        super().__init__()
        self.rnn = {'GRU': nn.GRU, 'LSTM': nn.LSTM}[kind](3, 16, batch_first=True)
        self.head = nn.Linear(16, 3)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.head(self.rnn(x)[0][:,-1])


def evaluate(scores: np.ndarray, labels: np.ndarray, threshold: float) -> dict:
    pred = scores > threshold
    p,r,f,_ = precision_recall_fscore_support(labels,pred,average='binary',zero_division=0)
    return dict(precision=float(p), recall=float(r), f1=float(f), ap=float(average_precision_score(labels,scores)), false_positive_rate=float(pred[labels==0].mean()))


def run() -> dict:
    torch.manual_seed(42)
    torch.set_num_threads(1)
    x,y = telemetry()
    z = (x-x[:1440].mean(0))/x[:1440].std(0)
    a,b = windows(z)
    train, val = 1440-24, 1920-24
    labels = y[24:]
    results = {}
    for kind in ['persistence','GRU','LSTM']:
        start = time.perf_counter()
        if kind == 'persistence':
            pred = a[:,-1]
        else:
            model = Predictor(kind)
            opt = torch.optim.Adam(model.parameters(),lr=.005)
            for _ in range(12):
                for i in range(0,train,64):
                    opt.zero_grad()
                    loss = (model(a[i:min(i+64,train)])-b[i:min(i+64,train)]).square().mean()
                    loss.backward(); opt.step()
            with torch.no_grad():
                pred = model(a)
        scores = (pred-b).square().mean(1).detach().numpy()
        threshold = float(np.quantile(scores[train:val][labels[train:val]==0],.99))
        results[kind] = evaluate(scores[val:],labels[val:],threshold)
        results[kind]['elapsed_seconds'] = time.perf_counter()-start
        results[kind]['threshold'] = threshold
    return {'models':results,'process_peak_rss_kib_linux':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'torch':torch.__version__}


if __name__ == '__main__':
    print(json.dumps(run(),indent=2))
