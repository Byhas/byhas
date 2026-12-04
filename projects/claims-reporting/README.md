# Claims reporting with Python and SQLite

This portfolio example turns a synthetic claims CSV into a monthly report by region. It shows a reproducible path from raw rows to a documented aggregate.

```sh
python report.py claims.csv report.csv
```

Python 3.9+ is sufficient. The script trims incoming text, normalizes region codes, and keeps the first row for each claim ID. SQLite aggregates the distinct claims by month and region. Amounts are represented as integer cents to avoid floating-point rounding. Input dates are expected in `YYYY-MM-DD` format.

```csv
month,region,claims,total_cents
2026-10,SN,2,5000
2026-10,ST,1,2500
2026-11,SN,1,1700
```

All rows are fictional. The repeated `A02` row demonstrates how duplicates are handled.
