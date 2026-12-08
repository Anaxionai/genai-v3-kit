"""Tests for the retry limit with a fake client and a fake runner. Task 23.

Replace run_readonly in answer.py with a FakeRunner (pytest's monkeypatch) so no database is used,
and the model with the fake client, so no key is needed.
"""

import pytest


class FakeRunner:
    """A stand-in for run_readonly that fails the first `failures` calls with a database error,
    then returns one row. `calls` counts the queries it was asked to run."""

    def __init__(self, failures: int) -> None:
        self.failures = failures
        self.calls = 0

    def __call__(self, sql: str) -> dict:
        self.calls += 1
        if self.calls <= self.failures:
            return {"columns": [], "rows": [], "truncated": False,
                    "error": 'column "revenu" does not exist'}
        return {"columns": ["n"], "rows": [(1,)], "truncated": False, "error": None}


@pytest.mark.skip(reason="TODO(task 23)")
def test_stops_after_max_retries(monkeypatch, fake_client):
    """A query that keeps failing runs 1 + MAX_RETRIES times, then ask returns the last error."""
    raise NotImplementedError("TODO(task 23)")


@pytest.mark.skip(reason="TODO(task 23)")
def test_refused_query_is_not_retried(monkeypatch, fake_client):
    """A query check_sql refuses never reaches the runner and is never repaired."""
    raise NotImplementedError("TODO(task 23)")
