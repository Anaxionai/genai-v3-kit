"""Label each call with your TicketSort prompt and schema, and compare with the true labels: 60 calls of
CHAT_MODEL in two runs of 30.

Run: uv run --env-file .env python label_calls.py
First copy labels.py and your best prompt from your TicketSort folder (task 11, step 1): this starter has no
labels.py on purpose, because the schema is the one you built.
"""

import csv  # noqa: F401
import os  # noqa: F401

import config

# TODO(task 11): once labels.py is copied in, import TicketLabel from it here.

LABELS_V1_PATH = config.RESULTS_DIR / "call_labels_v1.csv"
LABELS_V2_PATH = config.RESULTS_DIR / "call_labels_v2.csv"
REPORT_PATH = config.RESULTS_DIR / "call_labels.md"
LABEL_FIELDS = ["call_id", "category", "urgency"]


def label_call(client, text: str, call_id: str):
    """Label one call's transcript text (all segments, joined) as label_ticket does in P1: CHAT_MODEL, the
    prompt file's text as system_instruction (not its file name), store=False, the TicketLabel schema from your
    labels.py; return the validated TicketLabel. call_id is for your logs."""
    raise NotImplementedError("TODO(task 11): label one call with your TicketSort prompt and schema")


def main() -> None:
    """Label all 30 through your backoff with prompts/ticketsort.txt into LABELS_V1_PATH, then with
    prompts/calls_v2.txt into LABELS_V2_PATH; compare both with labels.csv in CALLS_DIR (category accuracy,
    urgency accuracy, every wrong call) and write REPORT_PATH with your P1 ticket accuracy beside them."""
    raise NotImplementedError("TODO(task 11): label twice and compare with labels.csv")


if __name__ == "__main__":
    main()
