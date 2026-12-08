"""Benchmark the three local models in BENCH_MODELS on the same 50 tickets (task 5).

Run: uv run python bench_local.py      (Ollama running, the three models pulled)

Each model labels the first 50 tickets of data/tickets.csv into results/bench_1.csv to
bench_3.csv; results/local_bench.md gets one row per model. Run one model at a time on 8 GB.
"""

import csv  # noqa: F401
import os
import time  # noqa: F401
from pathlib import Path

import config  # noqa: F401  (loads .env)
from load import Ticket, load_tickets  # noqa: F401

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"

BENCH_FIELDS = ["id", "category", "urgency", "ok", "seconds", "tokens_per_second"]
TICKETS = 50


def load_bench_models() -> list[str]:
    """The Ollama names in BENCH_MODELS (.env), comma-separated, spaces stripped, empty parts
    dropped. Given."""
    return [
        name.strip()
        for name in os.environ.get("BENCH_MODELS", "").split(",")
        if name.strip()
    ]


def bench_model(model: str, tickets: list[Ticket]) -> list[dict]:
    """Label each ticket with label_ticket_local(ticket.text, model=model) from label.py.

    Return one dict per ticket with the keys in BENCH_FIELDS: the label (empty category and
    urgency and ok=False when the answer failed validation), the seconds of the call (from
    time.perf_counter()) and output tokens per second from the Ollama reply that
    label_ticket_local kept (label_ticket_local.last_reply, the brief's step 2):
    eval_count / (eval_duration / 1e9) (Ollama gives the duration in nanoseconds).
    The first call of a model loads it into memory: keep its row, but mark it so
    write_bench() can leave it out of the averages.
    """
    raise NotImplementedError(
        "TODO(task 5): label the tickets with one model and time each call"
    )


def accuracy_50(rows: list[dict], truth: dict[str, Ticket]) -> float:
    """Label accuracy in percent with the rule in evaluate.py: correct category plus correct
    urgency, over 2 x the number of rows (100 labels for 50 tickets). A failed row counts as
    two wrong labels."""
    raise NotImplementedError("TODO(task 5): the evaluate.py rule on these rows")


def write_bench(
    results: dict[str, list[dict]], path: str | Path = "results/local_bench.md"
) -> None:
    """Write the table: one row per model with quantisation and file size (from `ollama show`
    and `ollama list`, typed in or read with the ollama library), memory (from your `ollama ps`
    listing), seconds per ticket and tokens per second (first call left out), accuracy and the
    number of failed answers. End with an empty `## My pick` heading for your two sentences."""
    raise NotImplementedError("TODO(task 5): write results/local_bench.md")


def main() -> None:
    """For each model in load_bench_models(): bench_model() on the first TICKETS tickets of
    DATA_DIR / "tickets.csv", write results/bench_<n>.csv (n = 1, 2, 3, BENCH_FIELDS),
    then write_bench()."""
    raise NotImplementedError("TODO(task 5): run the three models and write the files")


if __name__ == "__main__":
    main()
