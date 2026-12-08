"""Tests for check_action in summarise.py (task 9, step 9), on the hand-made transcript in tests/fixtures.
Write each test, then remove its skip."""

import pytest

from summarise import ActionItem, check_action  # noqa: F401


@pytest.mark.skip(reason="TODO(task 9)")
def test_a_real_quote_at_its_time_passes(transcript):
    """An agent action at "00:12" quoting "I'll send you a new lid today" passes."""
    raise NotImplementedError("TODO(task 9)")


@pytest.mark.skip(reason="TODO(task 9)")
def test_a_made_up_quote_fails(transcript):
    """An action at "00:12" quoting "I'll refund you in full" fails."""
    raise NotImplementedError("TODO(task 9)")


@pytest.mark.skip(reason="TODO(task 9)")
def test_a_real_quote_at_the_wrong_time_fails(transcript):
    """The real quote with timestamp "00:35" fails."""
    raise NotImplementedError("TODO(task 9)")
