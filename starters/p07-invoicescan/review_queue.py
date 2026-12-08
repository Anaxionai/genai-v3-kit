"""Decide which invoices InvoiceScan accepts alone and which go to a person, and measure the result.

Run: uv run python review_queue.py      (writes results/review_queue.json and results/auto_accept.md)

The hard problem: tune the rule on inv-001 to inv-050, then measure inv-051 to inv-100 once, with the rule as it
is. At least 95% of the fields of accepted invoices must be correct there. No model calls.
A signal never reads truth.json or the look tags: only measure() reads the truth, to score the decisions.
"""

from datetime import date  # noqa: F401

import config

TUNE_IDS = [f"inv-{n:03d}" for n in range(1, 51)]  # inv-001 .. inv-050: tune your signals here
TEST_IDS = [f"inv-{n:03d}" for n in range(51, 101)]  # inv-051 .. inv-100: measure once, never tune
REQUIRED = ["invoice_number", "invoice_date", "total"]  # null here gives a "missing:<field>" signal
QUEUE_PATH = config.RESULTS_DIR / "review_queue.json"
REPORT_PATH = config.RESULTS_DIR / "auto_accept.md"


def signals(inv: dict, problems: list[str]) -> list[str]:
    """The reasons to send one invoice to a person.

    Inputs: the invoice's entry in extracted.json (fields, or {"error": ...}) and check_invoice's problems
    (an empty list for a failed extraction).
    Output: "extract_failed" for an error entry; "missing:<field>" for each null field in REQUIRED;
    "unsure:<field>" for each name in unsure_fields; and each cross-check problem. An empty list means none.
    """
    raise NotImplementedError("TODO(task 10): build the signals")


def route(sigs: list[str]) -> str:
    """"accept" when there is no signal, otherwise "review"."""
    raise NotImplementedError("TODO(task 10): route on the signals")


def measure(ids: list[str]) -> dict:
    """Route the given invoices and score the decisions with same() from score_fields.py.

    Output: {"invoices", "accepted", "auto_accept_accuracy" (correct fields of accepted invoices divided by
    11 x accepted), "review_rate" (share sent to review), "catch_rate" (share of the invoices with a wrong
    field that went to review), "wrong_accepted": [(id, field, truth, got), ...]}.
    With no accepted invoice, auto_accept_accuracy is None (say so in the report), never a division by zero.
    """
    raise NotImplementedError("TODO(task 10): measure accuracy, review rate and catch rate")


def main() -> None:
    """Write QUEUE_PATH (every queued invoice with its id and reasons) and REPORT_PATH (both halves:
    accepted, auto-accept accuracy, review rate, catch rate, and each wrong accepted field of TEST_IDS)."""
    raise NotImplementedError("TODO(task 10): write review_queue.json and auto_accept.md")


if __name__ == "__main__":
    main()
