"""Measure one search mode on P2's 25 test questions.

    uv run --env-file .env python eval_search.py vector      (or keyword, hybrid, rerank)

Writes results/search-<mode>.csv with id, expected_source, doc_ids, hit_at_1, hit_at_3, ms.
"""

import csv
import sys  # noqa: F401  (the mode is sys.argv[1])
from pathlib import Path

HERE = Path(__file__).parent
QUESTIONS = HERE / "evalset" / "questions.csv"
FIELDS = ["id", "expected_source", "doc_ids", "hit_at_1", "hit_at_3", "ms"]


def read_questions(path: Path = QUESTIONS) -> list[dict]:
    """The test questions (id, question, expected_source) that have an expected source. Given."""
    with path.open(newline="", encoding="utf-8") as f:
        return [
            row
            for row in csv.DictReader(f)
            if row["expected_source"] not in ("", "none")
        ]


def hits(expected: str, doc_ids: list[str], k: int) -> bool:
    """True when the expected document is among the first k doc_ids. Given."""
    return expected in doc_ids[:k]


def main() -> None:
    """Embed all the questions in two calls (P2's embed_texts, kind "question"), search each with the
    mode from sys.argv[1] and query_vec, time each search, print hits at 1 and at 3 out of the
    questions and the mean ms, and save results/search-<mode>.csv."""
    raise NotImplementedError("TODO(task 8): measure one search mode")
    # TODO(task 11): pass teams=ALL_TEAMS (from acl.py) to every search.


if __name__ == "__main__":
    main()
