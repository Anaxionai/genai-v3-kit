"""Label P1's 200 test tickets with a local model and compare base, tuned and cloud (tasks 21, 22).

Run: uv run python evaluate_models.py BASE_MODEL results/labels_base.csv
     uv run python evaluate_models.py TUNED_MODEL results/labels_tuned.csv
     uv run python evaluate_models.py ticketsort-small-q8 results/labels_tuned_q8.csv   (task 22)
     uv run evaluate.py results/labels_base.csv      (P1's evaluate.py writes results/eval_base.md)

The same prompt, the same tickets and the same evaluate.py for every model. No schema: this tests
whether tuning taught the format, so an answer that is not a valid label counts as wrong.
"""

import csv  # noqa: F401
import os  # noqa: F401
import sys  # noqa: F401
import time  # noqa: F401
from pathlib import Path

import config  # noqa: F401  (loads .env)
from labels import TicketLabel  # noqa: F401
from load import Ticket, load_tickets  # noqa: F401

BASE_DIR = Path(__file__).resolve().parent
TEST_TICKETS = BASE_DIR / "data" / "tickets.csv"
COMPARE_PATH = BASE_DIR / "results" / "compare_models.md"
ROW_FIELDS = ["id", "category", "urgency", "summary", "valid", "seconds"]


def label_with(client, model: str, text: str) -> tuple[dict, float]:
    """Label one ticket with an Ollama model through the OpenAI-compatible client (openai_local).

    Messages: your best P1 prompt as "system", the ticket as "user". Send temperature=0 and
    reasoning_effort="none" (thinking off: Ollama serves the GGUF's own template with thinking on,
    and with it off the prompt matches the text you trained on). Send no response_format.
    Validate the answer with TicketLabel. Return (row, seconds): row has category, urgency,
    summary and valid=True; for an invalid answer category, urgency and summary are "" and
    valid=False, so evaluate.py counts it wrong.
    """
    raise NotImplementedError(
        "TODO(task 21): one ticket, thinking off, no schema, timed"
    )


def run_model(model: str, tickets: list[Ticket], out_csv: str | Path) -> dict:
    """label_with() every ticket and write out_csv (ROW_FIELDS, one row per ticket, id first).
    Return valid-JSON rate (percent) and mean seconds per ticket."""
    raise NotImplementedError("TODO(task 21): label all 200 tickets with one model")


def write_compare(path: str | Path = COMPARE_PATH) -> None:
    """Write results/compare_models.md: rows base, tuned and cloud (your best P1
    results/eval_vN.md, no new calls); columns category, urgency and label accuracy, valid-JSON
    rate, seconds per ticket and the source file. Then `## Gap` (tuned minus cloud label accuracy
    in points, against the line in finetune/PLAN.md) and `## Where tuned is wrong` (its two most
    common confusions beside the cloud's). Task 24 adds a TF-IDF row."""
    raise NotImplementedError(
        "TODO(task 21): the comparison table, the gap and the confusions"
    )


def main() -> None:
    """argv: a model (a .env setting such as BASE_MODEL or TUNED_MODEL, or an Ollama name) and the
    output CSV. Make the client with make_client() from openai_local.py, run_model() on the 200
    tickets in TEST_TICKETS, print the valid-JSON rate and seconds per ticket."""
    raise NotImplementedError("TODO(task 21): label the test tickets with one model")


if __name__ == "__main__":
    main()
