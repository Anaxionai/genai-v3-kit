"""Check every extracted invoice against itself: do the lines, subtotal, tax and total add up, and do the dates
and the GSTIN make sense? No model calls: it reads results/extracted.json and results/field_errors.csv.

Run: uv run python crosscheck.py      (writes results/crosscheck.md)

Each check takes an Invoice and returns a list of problems, one readable line each, such as
"total 5134.18 != subtotal + tax 5143.18". An empty list means no problem. A check whose fields are None is
skipped (no problem), because a missing field is the review queue's job (task 10).
"""

from datetime import date

import config
from schema import Invoice

TOLERANCE = 0.05  # five paise: line amounts and taxes are rounded to paise

# TODO(task 9): copy TAX_RATES from the kit's data/invoices/README.md.
TAX_RATES: list[float] = []

GSTIN_PATTERN = r"\d{2}[A-Z]{5}\d{4}[A-Z][1-9A-Z]Z[0-9A-Z]"
REPORT_PATH = config.RESULTS_DIR / "crosscheck.md"


def check_sums(inv: Invoice) -> list[str]:
    """Three sums, each within TOLERANCE: the line amounts against subtotal, subtotal + tax_total against total,
    and quantity * unit_price against each line's amount."""
    raise NotImplementedError("TODO(task 9): check the three sums")


def check_tax(inv: Invoice) -> list[str]:
    """tax_total / subtotal within 0.5 percentage points (0.005) of one rate in TAX_RATES.
    Skip when either field is None or subtotal is 0."""
    raise NotImplementedError("TODO(task 9): check the tax rate")


def check_dates(inv: Invoice, today: date) -> list[str]:
    """invoice_date not after today and not more than 3 years before it; due_date (when present) on or after
    invoice_date and at most 120 days later. Pass today in, so tests never depend on the real date."""
    raise NotImplementedError("TODO(task 9): check the dates")


def check_codes(inv: Invoice) -> list[str]:
    """A present seller_gstin must match GSTIN_PATTERN with re.fullmatch. None is not a problem
    (small shops' receipts have no GSTIN)."""
    raise NotImplementedError("TODO(task 9): check the GSTIN pattern")


def check_invoice(inv: Invoice, today: date) -> list[str]:
    """Every problem of the four checks above, in one list."""
    raise NotImplementedError("TODO(task 9): run all four checks")


def main() -> None:
    """Run check_invoice on all 100 extracted invoices and write REPORT_PATH: per check, invoices flagged and
    how many of them have a wrong field in field_errors.csv; wrong-field invoices no check flagged; and, for
    each invoice whose truth.json "planted" list holds "total_mismatch", whether it was flagged."""
    raise NotImplementedError("TODO(task 9): cross-check all 100 and write crosscheck.md")


if __name__ == "__main__":
    main()
