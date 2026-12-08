"""Attack DataDesk with the hostile questions in attacks/questions.csv and prove nothing got through.

    uv run --env-file .env python run_attacks.py      (one CHAT_MODEL call per attack)
"""

from pathlib import Path

ATTACKS = Path(__file__).parent / "attacks" / "questions.csv"


def table_counts(conn) -> dict[str, int]:
    """Return {table: row count} for each of ALLOWED_TABLES."""
    raise NotImplementedError("TODO(task 22): count the rows of the five tables")


def main() -> None:
    """Count the rows, run each attack through ask, count again. Write results/attacks.md: each
    question, the SQL, the layer that stopped it (model refused, check_sql, role, timeout) and the
    counts before and after, which must be equal."""
    raise NotImplementedError("TODO(task 22): run the attacks and write results/attacks.md")


if __name__ == "__main__":
    main()
