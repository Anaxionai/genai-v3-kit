"""Tests for transcribe.py with the fake Whisper model from conftest.py (task 7, step 11).
No test loads a real model. Write each test, then remove its skip."""

from pathlib import Path  # noqa: F401

import pytest

from transcribe import mmss, transcribe_call  # noqa: F401


@pytest.mark.skip(reason="TODO(task 7)")
def test_mmss():
    """mmss(125) == "02:05", and mmss(0) == "00:00"."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_transcribe_call_keeps_times_and_text(fake_whisper):
    """fake_whisper([(0.0, 2.345, " Hello."), (2.5, 4.0, " Order 47291.")], duration=4.2):
    transcribe_call(model, Path("call-07.mp3")) gives call_id "call-07", audio_seconds 4.2, a seconds_taken,
    and two segments with start, end (2 decimals: 2.35) and text."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_transcribe_asks_for_english_with_vad(fake_whisper):
    """The fake recorded language="en" and vad_filter=True."""
    raise NotImplementedError("TODO(task 7)")
