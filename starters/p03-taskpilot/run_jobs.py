"""Run TaskPilot on the scripted jobs and record each run (task 18; settings from task 19).

    uv run --env-file .env python run_jobs.py
    TASKPILOT_CONTEXT=trim JOBS_FILE=jobs_long.json JOBS_OUT=results/context-trim-long.csv uv run --env-file .env python run_jobs.py

jobs.json is a JSON list that you write, one object per job (the file holds one example):
    {"id": "j01", "job": "<the job text>",
     "check": {"tools": ["<tool name>"], "answer_has": ["<key number or word>"],
               "email_to": "<address, email job only>"}}

Success is judged in code, from the trace, the answer and the Mailpit API. Never ask a model
whether a job succeeded.
"""

import csv  # noqa: F401  (results/jobs.csv)
import json  # noqa: F401  (jobs.json, the trace lines, the Mailpit API)
import os  # noqa: F401  (task 19: JOBS_FILE and JOBS_OUT)
import time  # noqa: F401  (seconds per job)
import urllib.request  # noqa: F401  (the Mailpit API, with no new package)
from pathlib import Path

# TODO(task 19): read these two with os.environ.get("JOBS_FILE", "jobs.json") and
# os.environ.get("JOBS_OUT", "results/jobs.csv").
JOBS_FILE = Path("jobs.json")
JOBS_OUT = Path("results/jobs.csv")
SUMMARY_FILE = Path("results/jobs.md")
MAILPIT_MESSAGES = "http://localhost:8025/api/v1/messages"
COLUMNS = [
    "id",
    "success",
    "steps",
    "input_tokens",
    "output_tokens",
    "cost_usd",
    "seconds",
    "stop",
]


def clear_mailpit() -> None:
    """Delete every message in Mailpit before a job: a DELETE request to MAILPIT_MESSAGES,
    with urllib.request.Request(url, method="DELETE")."""
    raise NotImplementedError("TODO(task 18): DELETE every Mailpit message")


def mailpit_recipients() -> list[str]:
    """Return the addresses of every message now in Mailpit (one entry per message).

    Read GET MAILPIT_MESSAGES; each message's "To" is a list of {"Name", "Address"}.
    """
    raise NotImplementedError("TODO(task 18): read the recipients from the Mailpit API")


def judge(job: dict, answer: str, trace: list[dict], recipients: list[str]) -> bool:
    """Decide in code whether one job succeeded. Success means all three:

    - every tool in job["check"]["tools"] appears in the trace;
    - the answer contains every string in job["check"]["answer_has"];
    - for an email job (it has "email_to"), Mailpit holds exactly one message, to that address.
    """
    raise NotImplementedError(
        "TODO(task 18): judge the job from the trace, the answer and Mailpit"
    )


def main() -> None:
    """For each job in JOBS_FILE: clear Mailpit, run the agent with ask=lambda _: "y", time it,
    read its trace, judge it.

    Write JOBS_OUT with COLUMNS, one row per job, and SUMMARY_FILE (results/jobs.md):
    successes out of the number of jobs, total cost, average steps and the slowest job. Print
    the same totals. The agent is async and needs the MCP client: reuse what main.py does.
    """
    raise NotImplementedError(
        "TODO(task 18): run the jobs and write results/jobs.csv and results/jobs.md"
    )


if __name__ == "__main__":
    main()
