"""Tests for the tools' error messages (task 10). Remove the skip when you write it."""

import pytest

from tools import list_meetings  # noqa: F401


@pytest.mark.skip(reason="TODO(task 10)")
def test_bad_date_gives_a_clear_error():
    """list_meetings("Tuesday") returns "Error: date must be YYYY-MM-DD, for example 2027-01-12"
    instead of raising."""
    raise NotImplementedError("TODO(task 10): assert the error message for a bad date")
