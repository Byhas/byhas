# RF link budget

A dependency-free Python module for free-space path loss and receiver link margin.

```python
from link_budget import free_space_loss_db, link_margin_db
loss = free_space_loss_db(1000, 3.5e9)
print(round(loss, 2))  # approximately 103.33 dB
print(round(link_margin_db(30, 10, 0, loss, 2, -90), 2))
```

Run from this directory: `python -m pip install pytest` then `python -m pytest -q test_link_budget.py`.

Inputs use meters, hertz, dBm, dBi and dB as indicated by parameter names. This is an idealized far-field free-space calculation, not a coverage prediction; terrain, buildings, fading, interference and antenna patterns are not modeled.
