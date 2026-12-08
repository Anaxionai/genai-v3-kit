"""Tests for speak.py (task 13, step 7): what gets read aloud. No test calls the speech model.
Write each test, then remove its skip."""

import pytest

from speak import speech_text, spell_digits  # noqa: F401


@pytest.mark.skip(reason="TODO(task 13)")
def test_long_numbers_are_spelled_digit_by_digit():
    """spell_digits("order 47291") == "order 4 7 2 9 1", and "the 14th" stays as it is."""
    raise NotImplementedError("TODO(task 13)")


@pytest.mark.skip(reason="TODO(task 13)")
def test_speech_text_reads_kept_actions_and_no_flagged_claim(checked_notes):
    """Every kept action's text is in the speech text; the flagged claim ("refund the kettle") is not;
    58302 is read as "5 8 3 0 2"."""
    raise NotImplementedError("TODO(task 13)")
