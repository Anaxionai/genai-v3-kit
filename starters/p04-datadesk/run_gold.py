"""Run every gold query once: the id, the row count and the first row of each.

    uv run --env-file .env python run_gold.py
"""

from pathlib import Path

GOLD = Path(__file__).parent / "gold" / "questions.csv"


def load_questions(path: Path = GOLD) -> list[dict]:
    """Read gold/questions.csv with csv.DictReader and return its rows as dicts with the keys
    id, question, gold_sql and notes, in file order. A field with a comma is in double quotes."""
    raise NotImplementedError("TODO(task 9): read the gold questions")


def main() -> None:
    """Run each question's gold_sql with psycopg (DATABASE_URL) and print the id, the row count
    and the first row. Every gold answer must have at most 200 rows."""
    raise NotImplementedError("TODO(task 9): run every gold query and print what it returned")


if __name__ == "__main__":
    main()
