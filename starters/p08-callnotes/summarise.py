"""Summarise each call and list its action items, each with the timestamp and the exact words that support it.

Run: uv run --env-file .env python summarise.py      (30 calls of CHAT_MODEL; writes results/notes.json)

Rules from the course (the kit's models.md): the client is passed in and created inside main(), so the tests
run without a key; every call uses client.interactions.create with store=False and no temperature, top_p or top_k.
"""

import json  # noqa: F401
import os  # noqa: F401
from typing import Literal  # noqa: F401  (owner is "agent" or "caller")

from pydantic import BaseModel, Field  # noqa: F401

import config
from backoff import call_with_backoff  # noqa: F401
from transcribe import mmss  # noqa: F401

PROMPT_PATH = config.PROMPTS_DIR / "notes_v1.txt"
NOTES_PATH = config.RESULTS_DIR / "notes.json"


class ActionItem(BaseModel):
    """One promise or request made in the call (task 9, step 2).

    Fields: text; owner as Literal["agent", "caller"]; timestamp as "MM:SS" (the start of the line it comes
    from); quote, the exact words of that line.
    """

    # TODO(task 9): write the four fields.


class CallNotes(BaseModel):
    """The notes for one call (task 9, step 2). Fields: call_id; summary (at most 3 sentences);
    actions: list[ActionItem] (an empty list is correct for a call with no action)."""

    # TODO(task 9): write the three fields.


def format_transcript(transcript: dict) -> str:
    """One line per segment of a transcript from transcripts/<call_id>.json: "[MM:SS] text", with mmss()."""
    raise NotImplementedError("TODO(task 9): number the transcript's lines with their times")


def summarise_call(client, transcript: dict) -> CallNotes:
    """One CHAT_MODEL call: the text of PROMPT_PATH as system_instruction, format_transcript(transcript) as
    input, store=False, response_format with CallNotes.model_json_schema(); return
    CallNotes.model_validate_json(interaction.output_text). On a ValidationError send the error back once
    (as your P1 retry did) and raise if it fails again."""
    raise NotImplementedError("TODO(task 9): call the chat model with the notes schema and validate")


def check_action(action, segments: list[dict]) -> bool:
    """True when a segment starts at the action's timestamp (mmss(segment["start"]) == action.timestamp) and
    the normalised quote is in that segment's text or the next one's (normalise from wer.py on both sides).
    A made-up quote, or a real quote at the wrong time, is False."""
    raise NotImplementedError("TODO(task 9): check the quote at the timestamp")


def main() -> None:
    """Summarise every transcript in transcripts/ through call_with_backoff and write NOTES_PATH: per call the
    notes, with every action that fails check_action moved to a "rejected" list with a reason (never dropped).
    Skip calls already in the file, so a run stopped by your daily limit can resume."""
    raise NotImplementedError("TODO(task 9): summarise all 30 and write notes.json")


if __name__ == "__main__":
    main()
