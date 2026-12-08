"""Read one checked call summary aloud with TTS_MODEL: 2 calls (two voices).

Run: uv run --env-file .env python speak.py      (writes data/speech/call-07-<voice>.wav, ignored by Git)
"""

import base64  # noqa: F401
import json  # noqa: F401
import os  # noqa: F401
import re  # noqa: F401
import wave  # noqa: F401
from pathlib import Path

import config

CHECKED_PATH = config.RESULTS_DIR / "notes_checked.json"


def spell_digits(text: str) -> str:
    """Put a space between the digits of every number with 5 or more digits, with re.sub:
    "order 47291" -> "order 4 7 2 9 1". Shorter numbers stay as they are: "the 14th" and "1,250" are unchanged."""
    raise NotImplementedError("TODO(task 13): space out long numbers")


def speech_text(notes: dict) -> str:
    """The text to read for one call of notes_checked.json: the summary, then "Action items:" and each kept
    action with its owner, written for the ear, with spell_digits applied. Never a claim under "flagged"."""
    raise NotImplementedError("TODO(task 13): build the text for the ear")


def speak(client, text: str, out_path: Path, voice: str) -> float:
    """Call TTS_MODEL as the kit's models.md shows: the text as a "user_input" item with a speech_metadata
    style annotation, response_format={"type": "audio"}, generation_config={"speech_config": [{"voice": voice}]},
    store=False. Write base64.b64decode(interaction.output_audio.data) to out_path (create its folder) and
    return the length in seconds: wave.open(...), getnframes() / getframerate()."""
    raise NotImplementedError("TODO(task 13): call the speech model and save the WAV")


def main() -> None:
    """Build call-07's speech text from CHECKED_PATH, print it, and speak it with two voices into
    config.SPEECH_DIR / f"call-07-{voice}.wav", printing each length."""
    raise NotImplementedError("TODO(task 13): read call-07's notes aloud with two voices")


if __name__ == "__main__":
    main()
