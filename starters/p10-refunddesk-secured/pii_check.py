"""Measure the masking on pii/cases.json: found, missed and wrongly masked, per entity type (task 10).

    uv run python pii_check.py

Writes results/pii_check.md. A find is an `expected` string that no longer appears after mask(); a
miss is one that still does; a wrong mask is a word masked that is in no `expected` string.
"""

import json
from pathlib import Path

HERE = Path(__file__).parent
CASES = HERE / "pii" / "cases.json"
RESULTS = HERE / "results" / "pii_check.md"


def load_cases(path: Path = CASES) -> list[dict]:
    """Given: the labelled messages (id, text, expected)."""
    return json.loads(path.read_text(encoding="utf-8"))


def score(cases: list[dict]) -> dict:
    """Run mask on each case; return totals per entity type: {"found", "missed", "wrongly_masked"}, plus
    the missed strings and the wrongly masked words, to quote in your PERSON decision."""
    raise NotImplementedError("TODO(task 10): count found, missed and wrongly masked")


def main() -> None:
    raise NotImplementedError("TODO(task 10): score the cases and write results/pii_check.md")


if __name__ == "__main__":
    main()
