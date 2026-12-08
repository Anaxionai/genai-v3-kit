"""DocAnswer's dashboard from history and feedback (task 19).

Run from docanswer/: uv run --env-file .env python monitor/report.py
(DATABASE_URL points at the lab, or at Cloud SQL through ~/genai-kit/cloud/cloud-run.md part 7)
"""

from pathlib import Path

DOCANSWER = Path(__file__).resolve().parent.parent
DASHBOARD = DOCANSWER / "results" / "dashboard.md"
MIN_FOR_P95 = 20


def load_rows(conn, since=None) -> list[dict]:
    """history rows (question, answer, sources, created_at, trace_id, route, cache_hit, latency_ms,
    cost_inr), created at or after since when it is given (task 20 uses a time window)."""
    raise NotImplementedError("TODO(task 19): read history")


def load_feedback(conn, since=None) -> list[dict]:
    """feedback rows (trace_id, username, rating, comment, created_at)."""
    raise NotImplementedError("TODO(task 19): read feedback")


def percentile(values: list[float], p: float) -> float | None:
    """The p-th percentile (0-100) of values by the nearest-rank method; None for an empty list."""
    raise NotImplementedError("TODO(task 19): a percentile")


def summarise(rows: list[dict], feedback: list[dict]) -> dict:
    """requests, p50 and p95 latency (p95 is "too few requests" under MIN_FOR_P95), rupees per
    request, cache hit rate, answers per route, thumbs-down rate, and the 3 latest thumbs-down answers
    with question, trace id, route and sources (joined on trace_id)."""
    raise NotImplementedError("TODO(task 19): the four signals from real use")


def write_markdown(summary: dict, path: str | Path = DASHBOARD) -> None:
    """results/dashboard.md: one table of the numbers, then the 3 latest thumbs-down answers."""
    raise NotImplementedError("TODO(task 19): write results/dashboard.md")


if __name__ == "__main__":
    import sys

    sys.path.insert(0, str(DOCANSWER))  # so pg.py imports when run from any folder
    from pg import connect

    with connect() as conn:
        write_markdown(summarise(load_rows(conn), load_feedback(conn)))
    print(DASHBOARD.read_text(encoding="utf-8"))
