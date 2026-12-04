import argparse
import csv
import sqlite3
from pathlib import Path

QUERY = """
SELECT substr(service_date, 1, 7) AS month, region,
       count(*) AS claims, sum(amount_cents) AS total_cents
FROM claims
GROUP BY month, region
ORDER BY month, region
"""


def report(source, destination):
    with sqlite3.connect(":memory:") as db:
        db.execute("""CREATE TABLE claims (
            claim_id TEXT PRIMARY KEY, service_date TEXT NOT NULL,
            region TEXT NOT NULL, amount_cents INTEGER NOT NULL
        )""")
        with source.open(newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                claim = (
                    row["claim_id"].strip(),
                    row["service_date"].strip(),
                    row["region"].strip().upper(),
                    int(row["amount_cents"]),
                )
                db.execute(
                    "INSERT INTO claims VALUES (?, ?, ?, ?) "
                    "ON CONFLICT(claim_id) DO NOTHING",
                    claim,
                )
        with destination.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(("month", "region", "claims", "total_cents"))
            writer.writerows(db.execute(QUERY))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Aggregate synthetic claims.")
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    report(args.source, args.destination)
