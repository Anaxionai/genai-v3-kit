"""Tests for stream_answer() (task 25). Collect its events with fakes and asyncio.run, so no
test calls a model. Remove each skip when you write the test."""

import pytest


@pytest.mark.skip(reason="TODO(task 25)")
def test_events_come_in_order():
    """sources first, then one or more delta, then done last."""
    raise NotImplementedError("TODO(task 25): write this test")


@pytest.mark.skip(reason="TODO(task 25)")
def test_bad_citation_is_refused_in_done():
    """A fake model whose text cites an id that was never sent ends in a refusal in done."""
    raise NotImplementedError("TODO(task 25): write this test")
