"""Tests for plan() and skip_unmapped(): pure. Task 12."""

import pytest

from reindex import plan, skip_unmapped  # noqa: F401


@pytest.mark.skip(reason="TODO(task 12)")
def test_new_changed_removed_and_unchanged():
    """stored {"a": "1", "b": "2", "c": "3"}, current {"a": "1", "b": "9", "d": "4"}:
    changed is ["b", "d"], removed is ["c"], and "a" is in neither."""
    raise NotImplementedError("TODO(task 12)")


@pytest.mark.skip(reason="TODO(task 12)")
def test_no_change():
    """The same map twice gives ([], [])."""
    raise NotImplementedError("TODO(task 12)")


@pytest.mark.skip(reason="TODO(task 12)")
def test_unmapped_new_file_is_skipped():
    """teams {"a": "finance"} and changed ["a", "new-legal-doc"]: ready is ["a"], skipped is
    ["new-legal-doc"]. The new file is never given "all"."""
    raise NotImplementedError("TODO(task 12)")
