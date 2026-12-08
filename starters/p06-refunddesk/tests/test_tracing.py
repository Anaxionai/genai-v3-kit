"""Tracing never breaks a run. Task 19."""

import pytest


@pytest.mark.skip(reason="TODO(task 19)")
def test_span_without_an_endpoint_runs_the_block(monkeypatch):
    """With PHOENIX_COLLECTOR_ENDPOINT unset (monkeypatch.delenv), span(...) runs its block without error."""
    raise NotImplementedError("TODO(task 19)")
