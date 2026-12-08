"""Extract all 100 invoices, resumably: 100 calls of VISION_MODEL.

Run: uv run --env-file .env python run_all.py
Stopped by your daily limit? Run it again after the reset: ids already in results/extracted.json are skipped.
"""

import json
from pathlib import Path

from pydantic import ValidationError  # noqa: F401  (retry once with the error, as in TicketSort)

import config
from backoff import call_with_backoff  # noqa: F401
from extract import extract_invoice, invoice_path  # noqa: F401

EXTRACTED_PATH = config.RESULTS_DIR / "extracted.json"  # the resume file: {id: Invoice JSON or {"error": ...}}
LOG_PATH = config.RESULTS_DIR / "extract_log.csv"
LOG_FIELDS = ["id", "file_type", "pages", "input_tokens", "output_tokens", "seconds"]


def load_truth() -> list[dict]:
    """Return the invoices of truth.json in id order (inv-001 to inv-100).

    run_all.py reads only "id", "file" and "pages" from it, never the true fields: the model never sees them.
    """
    data = json.loads(config.TRUTH_PATH.read_text(encoding="utf-8"))
    return data["invoices"]


def run_all(client, out_path: Path = EXTRACTED_PATH) -> dict[str, int]:
    """Extract every invoice not yet in out_path and return the counts {"done": ..., "skipped": ..., "failed": ...}.

    - Read out_path if it exists (a dict keyed by id); skip those ids.
    - Call extract_invoice through call_with_backoff. On a ValidationError, call once more with the error
      added to the request (as in TicketSort); if that fails too, store {"error": "<the message>"} for the id.
    - Store each result as invoice.model_dump(mode="json") and write out_path after EVERY invoice.
    - Append a row of LOG_FIELDS to LOG_PATH per call (write the header when the file is new).
    """
    raise NotImplementedError("TODO(task 8): loop over load_truth() with backoff, a retry and the resume file")


def main() -> None:
    """Create the client with the SDK's retries off, run run_all and print the counts."""
    raise NotImplementedError("TODO(task 8): create the client and run run_all")


if __name__ == "__main__":
    main()
