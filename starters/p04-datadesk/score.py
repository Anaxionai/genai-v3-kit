"""Score DataDesk by execution accuracy: run the model's SQL and compare result rows, never SQL text.

    uv run --env-file .env python score.py        (40 CHAT_MODEL calls a run; more after task 23)
"""

from pathlib import Path

HERE = Path(__file__).parent
RESULTS = HERE / "results"
OUTCOMES = ["correct", "wrong rows", "wrong columns", "error", "truncated"]  # task 22 adds "refused"


def normalise(value) -> str:
    """None gives ""; anything else str(value).strip(), rounded to 2 decimals when float() accepts it.
    So Decimal("12.500"), 12.5 and "12.5" all give the same text."""
    raise NotImplementedError("TODO(task 21): normalise one value")


def read_expected(path: Path) -> tuple[list[str], list[tuple]]:
    """Read gold/expected/<id>.csv with csv.reader: the header, then the rows as tuples."""
    raise NotImplementedError("TODO(task 21): read one expected file")


def same_rows(expected: list[tuple], got: list[tuple], ordered: bool) -> bool:
    """True when the rows match after normalise: a different column count fails; if `ordered`,
    the lists must be equal; otherwise compare collections.Counter of the rows (a multiset)."""
    raise NotImplementedError("TODO(task 21): compare result rows")


def outcome(expected_columns: list[str], expected_rows: list[tuple], result: dict, ordered: bool) -> str:
    """One of OUTCOMES for `result` (from ask): error, truncated, wrong columns, wrong rows or correct."""
    raise NotImplementedError("TODO(task 21): decide one question's outcome")


def score() -> list[dict]:
    """For each gold question: ask it, compare with its expected file (`ordered` from notes) and keep
    the id, the outcome, the model's SQL, any error, both row counts and the tokens."""
    raise NotImplementedError("TODO(task 21): score every gold question")


def write_reports(rows: list[dict]) -> None:
    """Write results/exec_accuracy.md (correct out of 40, the percentage, each outcome's count, total
    input and output tokens) and results/failures.csv (every row that is not correct, with the reason)."""
    raise NotImplementedError("TODO(task 21): write the accuracy report and the failure log")


if __name__ == "__main__":
    write_reports(score())
