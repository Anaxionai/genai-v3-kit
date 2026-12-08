"""Label the 1,500 training tickets with the cloud teacher, 20 per call, and check 100 by hand
(task 12).

Run from ticketsort/: uv run python -m distill.label_cloud      (about 75 JUDGE_MODEL calls)

Send only `id` and `text`. The other columns of data/train_raw.csv are the generator's answers:
keep them for checking, never in a prompt.
"""

import csv
import random  # noqa: F401
from pathlib import Path

from pydantic import BaseModel

import config  # noqa: F401  (loads .env)
from labels import TicketLabel

BASE_DIR = Path(__file__).resolve().parent.parent  # ticketsort/
TRAIN_RAW = BASE_DIR / "data" / "train_raw.csv"
LABELS_PATH = (
    BASE_DIR / "data" / "distill_labels.csv"
)  # the resume file (data/ stays out of Git)
FAILED_PATH = BASE_DIR / "results" / "distill_failed.csv"
CHECK_PATH = BASE_DIR / "results" / "distill_check.csv"
REPORT_PATH = BASE_DIR / "results" / "distill_report.md"
LABEL_FIELDS = ["id", "category", "urgency", "summary"]
BATCH_SIZE = 20


class BatchLabel(TicketLabel):
    """One ticket's label with its id. Given."""

    id: str


class BatchAnswer(BaseModel):
    """The answer to one call: one label per ticket sent. Given."""

    labels: list[BatchLabel]


def read_rows(path: str | Path) -> list[dict]:
    """Every row of a CSV file as a dict. Given."""
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def label_batch(client, tickets: list[dict]) -> list[BatchLabel]:
    """One JUDGE_MODEL call for up to 20 tickets (dicts with at least id and text).

    Input: one `id: text` line per ticket. System instruction: your best P1 prompt plus "one
    label per id". response_format: the BatchAnswer schema in the kit's models.md form; store=False.
    Validate with BatchAnswer.model_validate_json. If the set of ids that came back differs from
    the set sent (missing, extra or repeated ids), raise ValueError: the whole batch failed.
    """
    raise NotImplementedError(
        "TODO(task 12): one call for 20 tickets, every id checked"
    )


def label_all_batches(
    client,
    tickets: list[dict],
    out_path: str | Path = LABELS_PATH,
    size: int = BATCH_SIZE,
) -> dict:
    """Label every ticket whose id is not already in out_path (the resume file), size per call.

    Make each call through call_with_backoff (label.py), pause 60 / config.RPM seconds between
    calls, append each batch's rows (LABEL_FIELDS) as soon as it is labelled, and log every
    call's tokens and rupees in results/cost_log.csv as P1 does. Write a failed batch's ids and
    error to FAILED_PATH and retry each failed batch once at the end.
    Return the counts: calls, failed batches, input and output tokens, rupees.
    """
    raise NotImplementedError("TODO(task 12): the 75 batches, resumable, logged")


def pick_check_sample(ids: list[str], n: int = 100, seed: int = 11) -> list[str]:
    """The ids to check by hand: random.Random(seed).sample of sorted(ids), n of them."""
    raise NotImplementedError("TODO(task 12): pick the 100 ids with a fixed seed")


def agreement(left: dict[str, dict], right: dict[str, dict], ids: list[str]) -> float:
    """Label agreement in percent on ids: matching category plus matching urgency, over
    2 x len(ids). left and right map id to a row with category and urgency."""
    raise NotImplementedError("TODO(task 12): agreement in percent")


def main() -> None:
    """Label data/train_raw.csv (genai.Client with the SDK's retries off, as in P1), then write
    CHECK_PATH (id, text, the cloud's category and urgency, empty columns for yours). After you
    fill your columns, a second run (or a flag) computes the three agreement numbers and writes
    REPORT_PATH with calls, failed batches, tokens, rupees and an empty `## Mistakes`."""
    raise NotImplementedError(
        "TODO(task 12): label, write the check sheet, then the report"
    )


if __name__ == "__main__":
    main()
