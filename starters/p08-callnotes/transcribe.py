"""Transcribe the support calls on the laptop with faster-whisper, keeping segment timestamps. No API calls.

Run: uv run python transcribe.py 1      (one call; then without the number for all 30, 20 to 40 minutes)
"""

import csv  # noqa: F401
import json  # noqa: F401
import os  # noqa: F401
import sys
import time  # noqa: F401
from pathlib import Path

from faster_whisper import WhisperModel  # noqa: F401

import config

TIMES_PATH = config.RESULTS_DIR / "transcribe_times.csv"
TIMES_FIELDS = ["call_id", "setting", "audio_seconds", "seconds_taken"]


def mmss(seconds: float) -> str:
    """Seconds as MM:SS with two digits each: mmss(125) == "02:05", mmss(0) == "00:00", mmss(59.9) == "00:59"
    (whole seconds, rounded down)."""
    raise NotImplementedError("TODO(task 7): format seconds as MM:SS")


def transcribe_call(model, audio_path: Path) -> dict:
    """Transcribe one call and return {"call_id", "audio_seconds", "seconds_taken", "segments"}.

    Inputs: a loaded WhisperModel (or the fake in tests/conftest.py) and the path of call-NN.mp3.
    Call model.transcribe(str(audio_path), language="en", vad_filter=True): it returns (segments, info).
    segments is a generator: the work happens only while you loop over it, so time the loop too
    (time.perf_counter()). Each segment becomes {"start", "end", "text"} with times rounded to 2 decimals
    and the text stripped. call_id is the file name without ".mp3" ("call-07"); audio_seconds is info.duration.
    """
    raise NotImplementedError("TODO(task 7): transcribe one call into segments with times")


def transcribe_all(setting: str, out_dir: Path, limit: int | None = None) -> None:
    """Transcribe the calls in CALLS_DIR (call-*.mp3, sorted) into out_dir/<call_id>.json.

    Inputs: the .env setting that names the model size ("STT_MODEL" or "STT_MODEL_FAST"), the output folder,
    and how many calls at most (None: all).
    Load WhisperModel(os.environ[setting], device="cpu", compute_type="int8") ONCE, before the loop.
    Create out_dir and TIMES_PATH's folder first (mkdir(exist_ok=True)): a fresh project has neither.
    Skip a call whose JSON file already exists. After each call, write its JSON and append a row of
    TIMES_FIELDS to TIMES_PATH (header when the file is new), with the setting's name in "setting".
    """
    raise NotImplementedError("TODO(task 7): load the model once, transcribe, skip done calls, log the times")


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    transcribe_all("STT_MODEL", Path("transcripts"), limit)
