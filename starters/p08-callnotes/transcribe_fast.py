"""The smaller Whisper size (STT_MODEL_FAST) on the first 10 calls, with the same transcribe_all.

Run: uv run python transcribe_fast.py      (writes transcripts_fast/ and adds rows to transcribe_times.csv)
"""

from pathlib import Path  # noqa: F401

from transcribe import transcribe_all  # noqa: F401

if __name__ == "__main__":
    raise NotImplementedError('TODO(task 8): call transcribe_all with "STT_MODEL_FAST", transcripts_fast, limit=10')
