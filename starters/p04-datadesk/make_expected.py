"""Save each gold question's expected rows to gold/expected/<id>.csv.

    uv run --env-file .env python make_expected.py
"""

from pathlib import Path

EXPECTED = Path(__file__).parent / "gold" / "expected"


def write_expected(question: dict, result: dict, folder: Path = EXPECTED) -> Path:
    """Write `result` (from run_readonly) to `folder/<question id>.csv`: the column names as the
    header, then the rows. Return the file's path.

    Stop with a clear message (raise SystemExit naming the id) if the result has an error, has
    0 rows or is truncated: an empty gold answer cannot tell right from wrong.
    """
    raise NotImplementedError("TODO(task 20): write one expected file, or stop")


def main() -> None:
    """For every gold question, run gold_sql with run_readonly and write_expected; print each id
    and its row count."""
    raise NotImplementedError("TODO(task 20): write all 40 expected files")


if __name__ == "__main__":
    main()
