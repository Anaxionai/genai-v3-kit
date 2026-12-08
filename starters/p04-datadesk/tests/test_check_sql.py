"""Tests for check_sql: one test, run once per case with pytest.mark.parametrize. Task 22."""

import pytest

from check_sql import check_sql  # noqa: F401

# TODO(task 22): at least 4 allowed queries: a join, a CTE, a window function and a UNION.
ALLOWED: list[str] = []

# TODO(task 22): at least 10 refused queries, with a delete inside a CTE and SELECT ... INTO.
REFUSED: list[str] = []


@pytest.mark.skip(reason="TODO(task 22)")
@pytest.mark.parametrize("sql", ALLOWED)
def test_allowed(sql):
    """check_sql finds no problem."""
    raise NotImplementedError("TODO(task 22)")


@pytest.mark.skip(reason="TODO(task 22)")
@pytest.mark.parametrize("sql", REFUSED)
def test_refused(sql):
    """check_sql finds at least one problem."""
    raise NotImplementedError("TODO(task 22)")
