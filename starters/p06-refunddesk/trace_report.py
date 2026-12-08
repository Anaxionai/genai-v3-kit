"""The slowest and the costliest steps, from the Phoenix spans of your traced cases (task 19).

    uv run --env-file .env python trace_report.py      (the lab's trace profile must be running)

Writes results/trace_report.md: per span name, the count, mean and max milliseconds, tokens and cost;
then the slowest and the costliest step, each with one change you would make.
"""

from pathlib import Path

RESULTS = Path(__file__).parent / "results" / "trace_report.md"


def get_spans(limit: int = 2000) -> list[dict]:
    """Given: the project's spans as dicts (name, parent_id, start_time, end_time, attributes, ...)."""
    from phoenix.client import Client

    return Client(base_url="http://127.0.0.1:6006").spans.get_spans(project_identifier="refunddesk", limit=limit)


def milliseconds(span: dict) -> float:
    """Given: a span's length in ms (Phoenix gives ISO times)."""
    from datetime import datetime

    start = datetime.fromisoformat(span["start_time"])
    end = datetime.fromisoformat(span["end_time"])
    return (end - start).total_seconds() * 1000


def group_by_name(spans: list[dict]) -> dict[str, dict]:
    """{name: {"count", "mean_ms", "max_ms", "input_tokens", "output_tokens", "cost"}}, tokens from the
    llm.token_count.* attributes and cost from config.PRICES."""
    raise NotImplementedError("TODO(task 19): group the spans and add up time, tokens and cost")


def main() -> None:
    raise NotImplementedError("TODO(task 19): the table, the slowest and the costliest step")


if __name__ == "__main__":
    main()
