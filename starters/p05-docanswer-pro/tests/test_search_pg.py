"""Tests for fuse(): pure, no database. Task 9."""

import pytest

from search_pg import fuse  # noqa: F401


@pytest.mark.skip(reason="TODO(task 9)")
def test_fused_order():
    """[["a", "b", "c"], ["c", "a", "d"]] gives a, c, b, d."""
    raise NotImplementedError("TODO(task 9)")


@pytest.mark.skip(reason="TODO(task 9)")
def test_second_in_both_beats_first_in_one():
    """An id second in both lists scores more than an id first in one list only."""
    raise NotImplementedError("TODO(task 9)")
