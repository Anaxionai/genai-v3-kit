"""Score every extracted field against the generator's truth (1,100 fields: 100 invoices x 11).

Run: uv run python score_fields.py
Writes results/field_scores.md and results/field_errors.csv. No model calls.
Every later number (cross-checks, the review queue, the review screen, the local route) uses same() and score()
from here, so every number uses the same rules.
"""

from typing import Any

import config

# The ten single fields of truth.json's "fields", plus line_items.
FIELDS = [
    "doc_type",
    "seller_name",
    "seller_gstin",
    "invoice_number",
    "invoice_date",
    "due_date",
    "buyer_name",
    "subtotal",
    "tax_total",
    "total",
    "line_items",
]
SCORES_PATH = config.RESULTS_DIR / "field_scores.md"
ERRORS_PATH = config.RESULTS_DIR / "field_errors.csv"
ERROR_FIELDS = ["id", "field", "truth", "got"]
MAX_ERROR_ROWS = 200


def same(field: str, truth: Any, got: Any) -> bool:
    """True when the extracted value counts as correct for this field.

    Rules (task 8, step 7):
    - None against None is true; None against a value (either way round) is false.
    - names (seller_name, buyer_name, doc_type): lower case, no punctuation, single spaces
      (receipts print the seller in capitals; the truth is in normal case)
    - seller_gstin, invoice_number: upper case, no spaces
    - invoice_date, due_date: the same date. The truth is a "YYYY-MM-DD" string and the extraction may be a
      date or a string: compare str(value) on both sides. 2026-03-05 against 2026-05-03 is false.
    - subtotal, tax_total, total: within 0.01 (5134.18 against 5134.185 is true)
    - line_items: the same number of lines and the same amounts (within 0.01), in order
    """
    raise NotImplementedError("TODO(task 8): compare one field with the rules above")


def score(truth: list[dict], extracted: dict[str, dict], ids: list[str] | None = None) -> dict:
    """Compare the extraction with the truth and return the numbers for field_scores.md.

    Inputs: truth.json's "invoices" list, the extracted.json dict ({id: fields or {"error": ...}}), and
    optionally the ids to score (task 10 scores each half on its own; None means all).
    A missing id or an {"error": ...} entry counts every one of its 11 fields as wrong.
    Output (suggested): {"fields": {field: correct}, "by_look": {tag: (correct, total)},
    "correct": n, "total": 11 * invoices, "errors": [{"id", "field", "truth", "got"}, ...]}.
    """
    raise NotImplementedError("TODO(task 8): score every field of every invoice with same()")


def write_reports(result: dict) -> None:
    """Write SCORES_PATH (accuracy per field, per look tag and over all fields) and ERRORS_PATH
    (ERROR_FIELDS, at most MAX_ERROR_ROWS rows)."""
    raise NotImplementedError("TODO(task 8): write field_scores.md and field_errors.csv")


def main() -> None:
    """Load truth.json and results/extracted.json, score them and write both reports."""
    raise NotImplementedError("TODO(task 8): score the extraction and write the reports")


if __name__ == "__main__":
    main()
