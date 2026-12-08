"""Check every summary sentence and action item against the transcript with a judge: one JUDGE_MODEL call per
call, never one per claim. Keep only what the call supports.

Run: uv run --env-file .env python judge_actions.py      (30 calls of JUDGE_MODEL)
Writes results/action_check.md and results/notes_checked.json. results/hand_check.csv is yours, by hand.
"""

import json  # noqa: F401
import os  # noqa: F401
import random  # noqa: F401  (random.seed(7) and random.sample for the hand check)
import re  # noqa: F401
from typing import Literal  # noqa: F401

from pydantic import BaseModel

import config

CHECK_PATH = config.RESULTS_DIR / "action_check.md"
CHECKED_PATH = config.RESULTS_DIR / "notes_checked.json"
HAND_CHECK_PATH = config.RESULTS_DIR / "hand_check.csv"


class Verdict(BaseModel):
    """The judge's verdict on one claim (task 10, step 2). Fields: claim_no; verdict as
    Literal["supported", "contradicted", "not_in_call"]; time (MM:SS of the line it used, or empty); reason."""

    # TODO(task 10): write the four fields.


class Verdicts(BaseModel):
    """All verdicts for one call: verdicts, a list of Verdict."""

    # TODO(task 10): write the field.


def claims(notes: dict) -> list[str]:
    """The claims of one call's notes, in order: each summary sentence (re.split(r"(?<=[.!?])\\s+", summary),
    empty pieces dropped), then each action as "<owner> will <text> [MM:SS]"."""
    raise NotImplementedError("TODO(task 10): turn the notes into claims")


def judge_call(client, transcript: dict, call_claims: list[str]) -> Verdicts:
    """One JUDGE_MODEL call with the transcript's [MM:SS] lines and the numbered claims, store=False and the
    Verdicts schema in response_format; validate. If the number of verdicts is not the number of claims, retry
    once, then raise."""
    raise NotImplementedError("TODO(task 10): judge one call's claims in one call")


def main() -> None:
    """Judge all 30 calls through call_with_backoff (skip calls already judged), then write CHECK_PATH (verdict
    counts for summary sentences and for actions; every claim not supported, with its call and reason; the
    hand-check agreement from HAND_CHECK_PATH; true actions found and missed by timestamp, 5 seconds either side
    of their turn) and CHECKED_PATH (the notes with every claim that is not supported moved under "flagged")."""
    raise NotImplementedError("TODO(task 10): judge, measure and write the checked notes")


if __name__ == "__main__":
    main()
