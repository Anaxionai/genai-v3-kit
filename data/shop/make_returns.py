#!/usr/bin/env python3
# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Make your own returns table for DataDesk (P4): 2,000 made-up returns of real order lines.

Run it inside your datadesk/ folder in Git Bash, after get_retail.py (about 10 seconds):

    uv run ~/genai-kit/data/shop/make_returns.py --student <your student id>

It reads data/online_retail_II.csv and writes data/returns.csv with the header

    return_id,invoice_no,stock_code,quantity,returned_on,reason

Online Retail II has no returns table, so the kit makes one: each row returns part of a real
order line. The same --student id always gives the same file on any computer; capital letters
and spaces around the id do not matter. README.md in this folder gives the rules.
Standard library only.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import random
import sys
from pathlib import Path

IN_NAME = "online_retail_II.csv"
OUT_NAME = "returns.csv"
COUNT = 2000
HEADER = ["return_id", "invoice_no", "stock_code", "quantity", "returned_on", "reason"]
# (reason, weight): the reason column's values and how often each is drawn.
REASONS = [("damaged", 30), ("wrong item", 20), ("not as described", 20), ("arrived late", 15), ("changed mind", 15)]
MAX_UNITS = 6        # a return takes back 1 to min(line quantity, 6) units
MAX_DAYS_AFTER = 30  # returned_on is 1 to 30 days after the invoice date


def seed_for(student: str) -> str:
    """The random seed: the same id gives the same returns, whatever its case or spaces."""
    return "datadesk-returns:" + student.strip().lower()


def kept_by_load_rules(row: dict) -> bool:
    """The three load rules of DataDesk task 8, as the database applies them."""
    if row["Sheet"] == "Year 2009-2010" and row["InvoiceDate"] >= "2010-12-01":
        return False                      # rule 1: the first sheet's copy of 1-9 Dec 2010
    if row["Invoice"].startswith("A"):
        return False                      # rule 2: bad-debt adjustments
    if float(row["Price"]) == 0:
        return False                      # rule 3: stock adjustments and free lines
    return True


def candidates(rows) -> list[tuple[str, str, int, str]]:
    """Order lines a customer could return: (invoice, stock code, quantity, invoice date).

    Kept by the load rules, not cancelled, a known customer, a positive quantity, and only the
    first line for each (invoice, stock code) pair, so a return names one product of one order.
    """
    seen: set[tuple[str, str]] = set()
    found = []
    for row in rows:
        if not kept_by_load_rules(row):
            continue
        invoice = row["Invoice"]
        if invoice.startswith("C") or not row["Customer ID"]:
            continue
        quantity = int(row["Quantity"])
        if quantity <= 0:
            continue
        code = row["StockCode"].strip().upper()
        key = (invoice, code)
        if key in seen:
            continue
        seen.add(key)
        found.append((invoice, code, quantity, row["InvoiceDate"][:10]))
    return found


def make_returns(found: list[tuple[str, str, int, str]], student: str, count: int = COUNT) -> list[list]:
    """`count` returns drawn from the candidates with the student's seed, sorted by date."""
    rng = random.Random(seed_for(student))
    picks = rng.sample(found, count)
    picks.sort(key=lambda c: (c[3], c[0], c[1]))
    names = [name for name, _ in REASONS]
    weights = [weight for _, weight in REASONS]
    rows = []
    for return_id, (invoice, code, quantity, day) in enumerate(picks, start=1):
        returned_on = dt.date.fromisoformat(day) + dt.timedelta(days=rng.randint(1, MAX_DAYS_AFTER))
        rows.append([return_id, invoice, code, rng.randint(1, min(quantity, MAX_UNITS)),
                     returned_on.isoformat(), rng.choices(names, weights)[0]])
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write data/returns.csv: 2,000 made-up returns for DataDesk.")
    parser.add_argument("--student", required=True, help="your student id (your portal id)")
    parser.add_argument("--data", default="data",
                        help=f"folder that holds {IN_NAME}; returns.csv is written there too (default: data)")
    args = parser.parse_args(argv)
    if not args.student.strip():
        sys.exit("--student is empty: give your student id.")

    data = Path(args.data).expanduser()
    source = data / IN_NAME
    if not source.exists():
        sys.exit(f"{source.as_posix()} not found. Run get_retail.py first: "
                 "uv run ~/genai-kit/data/shop/get_retail.py --out data")
    with source.open(newline="", encoding="utf-8") as handle:
        found = candidates(csv.DictReader(handle))
    if len(found) < COUNT:
        sys.exit(f"Only {len(found):,} candidate lines in {source.as_posix()}: is the file complete?")

    rows = make_returns(found, args.student)
    out = data / OUT_NAME
    with out.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(rows)
    print(f"Wrote {out.as_posix()}: {len(rows)} rows (from {len(found):,} order lines that could be returned)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
