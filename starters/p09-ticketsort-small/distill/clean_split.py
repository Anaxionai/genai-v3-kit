"""Clean the labelled tickets and split them into the notebook's chat-format files (task 13).

Run from ticketsort/: uv run python -m distill.clean_split

In:  data/train_raw.csv (text), data/distill_labels.csv (cloud labels), results/distill_check.csv
     (your hand labels win where they differ), data/tickets.csv (P1's 200 test tickets).
Out: data/train.jsonl, data/val.jsonl (the data contract in ~/genai-kit/finetune/README.md),
     results/split_report.md.
"""

import json  # noqa: F401
import random  # noqa: F401
import re  # noqa: F401
from pathlib import Path

from labels import TicketLabel  # noqa: F401

BASE_DIR = Path(__file__).resolve().parent.parent  # ticketsort/
TRAIN_PATH = BASE_DIR / "data" / "train.jsonl"
VAL_PATH = BASE_DIR / "data" / "val.jsonl"
REPORT_PATH = BASE_DIR / "results" / "split_report.md"
LEAK_THRESHOLD = 0.8
VAL_SHARE = 0.1
SEED = 42


def normalise(text: str) -> str:
    """Lower case, punctuation removed, runs of spaces made one, ends trimmed.
    "Where is   my ORDER?!" becomes "where is my order"."""
    raise NotImplementedError("TODO(task 13): normalise a ticket's text")


def word_set(text: str) -> set[str]:
    """The set of words in normalise(text)."""
    raise NotImplementedError("TODO(task 13): the ticket's set of words")


def jaccard(a: set[str], b: set[str]) -> float:
    """Shared words over all words: len(a & b) / len(a | b); 0.0 when both are empty."""
    raise NotImplementedError("TODO(task 13): word-set similarity")


def drop_duplicates(rows: list[dict]) -> tuple[list[dict], int]:
    """Keep the first row of each normalised text. Return (kept rows, number dropped)."""
    raise NotImplementedError("TODO(task 13): drop exact repeats")


def drop_leaks(
    rows: list[dict], test_rows: list[dict], threshold: float = LEAK_THRESHOLD
) -> tuple[list, list]:
    """Drop every training row whose word set has similarity >= threshold with any test ticket.

    Make each word set once, before the loops (300,000 comparisons then take seconds).
    Return (kept rows, the 10 closest pairs as (similarity, train id, test id), closest first),
    whether or not they were dropped.
    """
    raise NotImplementedError(
        "TODO(task 13): the leakage check against P1's 200 test tickets"
    )


def split(
    rows: list[dict], val_share: float = VAL_SHARE, seed: int = SEED
) -> tuple[list[dict], list[dict]]:
    """For each category (sorted): shuffle its rows with one random.Random(seed) and put
    round(len * val_share) of them in validation, the rest in training. Return (train, val)."""
    raise NotImplementedError(
        "TODO(task 13): a 90/10 split per category with a fixed seed"
    )


def to_example(system: str, text: str, label: dict) -> dict:
    """One line of the data contract: {"messages": [system, user, assistant]}. The assistant
    content is the label as compact JSON (separators=(",", ":")), keys in the order category,
    urgency, summary."""
    raise NotImplementedError("TODO(task 13): one chat-format example")


def write_jsonl(examples: list[dict], path: str | Path) -> None:
    """One json.dumps(example, ensure_ascii=False) per line, UTF-8, "\\n" line endings."""
    raise NotImplementedError("TODO(task 13): write JSON Lines")


def self_check(
    train_path: str | Path = TRAIN_PATH, val_path: str | Path = VAL_PATH
) -> dict:
    """Read both files back: every line loads with json.loads, has three messages, its assistant
    text validates with TicketLabel, and no ticket text is in both files. Raise ValueError on the
    first problem; return the counts."""
    raise NotImplementedError("TODO(task 13): read the files back and check them")


def main() -> None:
    """Join labels to text by id (your hand label wins where it differs), drop_duplicates,
    drop_leaks against data/tickets.csv, count categories and urgencies (note any category under
    5%, never copy rows to balance), split, write both files with your best P1 prompt as the
    system message, self_check, then write REPORT_PATH: start count, duplicates, leakage drops,
    final counts, a category and urgency table per split, the 10 closest pairs, one example line."""
    raise NotImplementedError("TODO(task 13): clean, split, write and report")


if __name__ == "__main__":
    main()
