"""Tests for allowed_teams() and the required teams. No database. Task 11.

Write a small users.csv in tmp_path and pass its path, so the tests do not depend on the kit's file.
"""

import pytest

from acl import allowed_teams  # noqa: F401


@pytest.mark.skip(reason="TODO(task 11)")
def test_known_user(tmp_path):
    """A user in team finance gets ["finance", "all"]."""
    raise NotImplementedError("TODO(task 11)")


@pytest.mark.skip(reason="TODO(task 11)")
def test_unknown_user_is_refused(tmp_path):
    """An unknown username raises PermissionError."""
    raise NotImplementedError("TODO(task 11)")


@pytest.mark.skip(reason="TODO(task 11)")
def test_empty_teams_raise_before_any_connection():
    """search("q", teams=[], query_vec=...) raises ValueError without opening a connection."""
    raise NotImplementedError("TODO(task 11)")
