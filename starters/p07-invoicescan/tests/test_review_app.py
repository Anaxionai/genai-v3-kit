"""Tests for save_review in review_app.py (task 11, step 9): the screen's logic, without the screen.
Write each test, then remove its skip. Use a tmp_path file, never results/reviewed.json."""

import pytest


@pytest.mark.skip(reason="TODO(task 11)")
def test_blank_becomes_none_and_seconds_are_saved(tmp_path):
    """save_review("inv-001", rows with a blank due_date, "me", started, tmp_path / "reviewed.json"):
    the saved due_date is None, money fields are floats, and "seconds" is saved."""
    raise NotImplementedError("TODO(task 11)")
