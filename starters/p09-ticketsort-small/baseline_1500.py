"""The classic row: TF-IDF and logistic regression trained on your training lines (task 24).

Run: uv run python baseline_1500.py      (no model calls; `uv add scikit-learn` if needed)
     uv run evaluate.py results/labels_tfidf.csv      (writes results/eval_tfidf.md)

Train on data/train.jsonl only (about 1,350 lines: validation is in val.jsonl; never on P1's test
tickets), then label P1's 200 test tickets.
"""

import json  # noqa: F401
import time  # noqa: F401
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
TRAIN_PATH = BASE_DIR / "data" / "train.jsonl"
TEST_TICKETS = BASE_DIR / "data" / "tickets.csv"
OUT_PATH = BASE_DIR / "results" / "labels_tfidf.csv"


def read_training(
    path: str | Path = TRAIN_PATH,
) -> tuple[list[str], list[str], list[str]]:
    """From each line of train.jsonl: the user message's text and the category and urgency in the
    assistant message's JSON label. Return (texts, categories, urgencies)."""
    raise NotImplementedError("TODO(task 24): texts and labels from train.jsonl")


def main() -> None:
    """Fit one pipeline for category and one for urgency on the training texts with P1's
    train_pipeline from baseline.py (an Essentials TicketSort has none: use
    make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000)) from scikit-learn).
    Label the 200 test tickets, time it, and write OUT_PATH with P1's LABEL_FIELDS (id, category,
    urgency, summary) and an empty summary. Print the training and labelling seconds."""
    raise NotImplementedError(
        "TODO(task 24): train on train.jsonl, label the 200 test tickets"
    )


if __name__ == "__main__":
    main()
