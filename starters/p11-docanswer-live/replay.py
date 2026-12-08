"""Replay 50 questions through the cached answer path and measure the cache (task 8).

Run: uv run --env-file .env python replay.py      (lab running; about 35 model and 35 embedding calls,
     one more of each for every repeat of a refused question: refusals are never cached)

evalset/traffic.csv has the columns user and question (evalset/traffic.example.csv shows the form):
your 25 test questions, 15 repeats with other spacing or capitals, and 10 rewordings.
"""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRAFFIC = HERE / "evalset" / "traffic.csv"
REPORT = HERE / "results" / "cache.md"


def read_traffic(path: str | Path = TRAFFIC) -> list[dict]:
    """The traffic rows (user, question). Given."""
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def replay(rows: list[dict]) -> list[dict]:
    """Send every row through the same path /ask uses, as its user: for example a
    fastapi.testclient.TestClient(api.app) with app.dependency_overrides[current_user] set to that
    user, or the function your route calls. Return one result per row: cached (bool), tokens in,
    out and cached (usage.total_cached_tokens) for a miss, and the rupees of a miss."""
    raise NotImplementedError("TODO(task 8): replay the traffic through the cache")


def write_report(
    results: list[dict], rows: list[dict], path: str | Path = REPORT
) -> None:
    """results/cache.md: requests, hits, hit rate, model calls, tokens, ₹ spent, ₹ saved (hits x the
    mean cost of a miss), the rewordings that missed, and a line for Google's context-caching price
    for CHAT_MODEL, whether the free tier offers it, and how many calls had cached tokens."""
    raise NotImplementedError("TODO(task 8): write results/cache.md")


if __name__ == "__main__":
    traffic = read_traffic()
    write_report(replay(traffic), traffic)
