"""Tests for the scorer. No model and no database. Write them in task 21, then remove the skips."""

import pytest

from score import normalise, same_rows  # noqa: F401


@pytest.mark.skip(reason="TODO(task 21)")
def test_reordered_rows_pass():
    """The same rows in another order are the same when ordered is False."""
    raise NotImplementedError("TODO(task 21)")


@pytest.mark.skip(reason="TODO(task 21)")
def test_extra_column_fails():
    """A result with one more column than expected is not the same."""
    raise NotImplementedError("TODO(task 21)")


@pytest.mark.skip(reason="TODO(task 21)")
def test_ordered_is_honoured():
    """Reordered rows fail when ordered is True."""
    raise NotImplementedError("TODO(task 21)")


@pytest.mark.skip(reason="TODO(task 21)")
def test_numbers_are_normalised():
    """Decimal("12.500") from the database equals "12.5" from the expected CSV."""
    raise NotImplementedError("TODO(task 21)")
