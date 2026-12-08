"""Check the refusals on 10 questions: 5 the handbook cannot answer and 5 it can (task 12).

Run it from inside docanswer/:
    uv run --env-file .env python check_refusals.py

You write evalset/refusals.csv yourself (question,answerable): the questions are the task.
"""

import csv  # noqa: F401
from pathlib import Path

REFUSALS_FILE = Path("evalset/refusals.csv")


def main() -> None:
    """Answer each question in REFUSALS_FILE with answer() and print a table: question,
    refused, best distance. A right outcome is a refusal for an unanswerable question and an
    answer for an answerable one. End with the count of right outcomes, such as "9 of 10"."""
    raise NotImplementedError(
        "TODO(task 12): answer the 10 questions and count the right outcomes"
    )


if __name__ == "__main__":
    main()
