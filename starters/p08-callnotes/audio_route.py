"""Send call-07 straight to VISION_MODEL as audio and get CallNotes back: 1 call.

Run: uv run --env-file .env python audio_route.py      (writes results/audio_notes_call-07.json)
"""

import base64  # noqa: F401
import json  # noqa: F401
import os  # noqa: F401
from pathlib import Path

import config
from summarise import CallNotes

OUT_PATH = config.RESULTS_DIR / "audio_notes_call-07.json"
MIME_TYPES = {".mp3": "audio/mpeg", ".wav": "audio/wav"}


def notes_from_audio(client, path: Path) -> tuple[CallNotes, object]:
    """Return (the validated CallNotes, interaction.usage) for one audio file.

    Encode the file with base64.b64encode(path.read_bytes()).decode(); input is a list of a text part (your
    instruction: every time as MM:SS from the start of the audio) and {"type": "audio", "data": <base64>,
    "mime_type": MIME_TYPES[path.suffix]}. VISION_MODEL, prompts/notes_v1.txt as system_instruction,
    store=False, the CallNotes schema in response_format."""
    raise NotImplementedError("TODO(task 12): send the audio as an input part and validate the notes")


def main() -> None:
    """Run call-07 from CALLS_DIR once, save OUT_PATH, and print usage.total_input_tokens beside the audio
    length times 32 tokens per second."""
    raise NotImplementedError("TODO(task 12): run call-07 through the audio route")


if __name__ == "__main__":
    main()
