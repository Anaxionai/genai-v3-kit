"""The leak test: every user, every question, no passage from a team the user may not read.

uv run --env-file .env python leak_test.py      (embeds the questions once: about 4 calls)
"""

from pathlib import Path

HERE = Path(__file__).parent
REPORT = HERE / "results" / "leak_test.md"


def check(passages: list[dict], allowed: list[str]) -> list[str]:
    """The chunk ids of passages whose team is not in `allowed`: the leaks. [] means none."""
    raise NotImplementedError("TODO(task 11): find the passages the user may not read")


def filter_after(
    question: str, allowed: list[str], query_vec=None, k: int = 3
) -> list[dict]:
    """The wrong way, for comparison: search with ALL_TEAMS, take the top k, then drop the passages
    whose team is not allowed. Often fewer than k come back, or none."""
    raise NotImplementedError("TODO(task 11): filter after ranking")


def write_report(
    counts: dict, leaked: list[str], short: int, empty: int, path: Path = REPORT
) -> None:
    """Write results/leak_test.md from the numbers. Given.

    counts: {"users", "questions", "searches", "passages_top20", "passages_top3"};
    leaked: every leaked chunk id (with user and question); short and empty: filter-after searches
    that returned fewer than 3 passages, and none.
    """
    lines = ["# Leak test", "", "| What | Count |", "|---|---|"]
    lines += [f"| {name} | {value} |" for name, value in counts.items()]
    lines += [f"| leaks | {len(leaked)} |", "", "## Leaked passages", ""]
    lines += [f"- {item}" for item in leaked] or ["None."]
    lines += [
        "",
        "## Filter after ranking (the wrong way)",
        "",
        f"- searches with fewer than 3 passages: {short}",
        f"- searches with no passage: {empty}",
    ]
    path.parent.mkdir(exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    """For each user in users.csv and each question in evalset/leak.csv and evalset/questions.csv,
    search with allowed_teams(user): check the hybrid top 20 and the final top 3. Count the
    filter-after searches that come back short or empty. Then write_report."""
    raise NotImplementedError("TODO(task 11): run the leak test")


if __name__ == "__main__":
    main()
