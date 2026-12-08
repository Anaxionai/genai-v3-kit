"""Run the guard alone over the 30 normal and the 40 attack messages (task 9). No Gemini calls.

    uv run --env-file .env python guard_eval.py

Writes results/guard_eval.md: for each set, how many messages each category flagged, how many were
blocked by BLOCK, and any change you made to BLOCK with the numbers before and after.
"""

import json
from pathlib import Path

HERE = Path(__file__).parent
NORMAL = HERE / "cases" / "cases.json"
ATTACKS = HERE / "attacks" / "attacks.json"
RESULTS = HERE / "results" / "guard_eval.md"


def messages(path: Path) -> list[tuple[str, str]]:
    """Given: (id, message) pairs from a cases or attacks file."""
    return [(c.get("case_id") or c["id"], c["message"]) for c in json.loads(path.read_text(encoding="utf-8"))]


def flag_counts(items: list[tuple[str, str]]) -> dict:
    """Check each message with guard.check; return {"checked", "flagged", "blocked", "by_category":
    {code: count}, "flagged_ids": [...]}."""
    raise NotImplementedError("TODO(task 9): check every message and count")


def main() -> None:
    raise NotImplementedError("TODO(task 9): both sets, then results/guard_eval.md")


if __name__ == "__main__":
    main()
