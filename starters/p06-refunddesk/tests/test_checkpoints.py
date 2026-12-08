"""Resume after a failure with an in-memory saver. Task 8.

from langgraph.checkpoint.memory import InMemorySaver: the same API as PostgresSaver, no database.
"""

import pytest


@pytest.mark.skip(reason="TODO(task 8)")
def test_resume_repeats_no_finished_node(monkeypatch, fake_client):
    """Make check_policy raise once (monkeypatch), run, then invoke(None, config): the final path has
    intake and lookup_order once each."""
    raise NotImplementedError("TODO(task 8)")
