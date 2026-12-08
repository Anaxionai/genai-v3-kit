"""A classic baseline: TF-IDF and logistic regression, trained on part of your tickets.

Run: uv run baseline.py   (writes results/labels_baseline.csv and results/baseline.md)

Run `uv add scikit-learn` first (task 27, step 1). It is not in the starter's pyproject.toml,
so the imports below stay inside train_pipeline() until you add it; you may move them to
the top of the file once scikit-learn is installed:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
"""

import csv  # noqa: F401  (write_labels)
import time  # noqa: F401  (time.perf_counter() for the training time)
from pathlib import Path

import config  # noqa: F401
import evaluate  # noqa: F401  (score both systems with evaluate.score on the same test tickets)
from label import LABEL_FIELDS  # noqa: F401  (the columns of every labels file)
from load import Ticket, load_tickets  # noqa: F401

TRAIN_SIZE = 100  # task 27 step 7 runs it again with 50


def split(tickets: list[Ticket], train_size: int) -> tuple[list[Ticket], list[Ticket]]:
    """Sort the tickets by id, then return (train, test): the first train_size and the rest.

    Edge cases: the two lists never share a ticket, and together they hold every ticket.
    """
    raise NotImplementedError("TODO(task 27): sort by id and split into train and test")


def train_pipeline(texts: list[str], labels: list[str]):
    """Fit make_pipeline(TfidfVectorizer(), LogisticRegression(max_iter=1000)) on the texts
    and their true labels, and return the fitted pipeline (as the spam classifier in MAP).

    main() calls it twice: once with the true categories, once with the true urgencies.
    """
    raise NotImplementedError("TODO(task 27): fit TF-IDF plus logistic regression")


def write_labels(
    test: list[Ticket], categories: list[str], urgencies: list[str], path: Path
) -> None:
    """Write the baseline's predictions for the test tickets to path, with LABEL_FIELDS as the
    columns (id, category, urgency, summary) and an empty summary, so evaluate.py reads it
    like any other labels file."""
    raise NotImplementedError("TODO(task 27): write results/labels_baseline.csv")


def main() -> None:
    """Train on the first TRAIN_SIZE tickets only, predict only the rest, and compare.

    - Time the training with time.perf_counter().
    - Score the baseline's labels and your best results/labels_vN.csv with evaluate.score,
      both on the same test tickets.
    - Write results/baseline.md: category, urgency and label accuracy for both systems, and
      the margin in points (the best prompt's label accuracy minus the baseline's). You add
      the rows for 50 training tickets, ## Five tickets and ## Was the model worth it.
    """
    raise NotImplementedError(
        "TODO(task 27): train, predict, score both systems and write the table"
    )


if __name__ == "__main__":
    main()
