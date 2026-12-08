"""Tests for rerank() with a fake scorer: no model loads. Task 10."""

import pytest

from rerank import rerank  # noqa: F401


@pytest.mark.skip(reason="TODO(task 10)")
def test_order_follows_the_scores():
    """With score = a function returning fixed numbers, the best-scored passage comes first,
    each passage has rerank_score, and load_model is never called."""
    raise NotImplementedError("TODO(task 10)")


@pytest.mark.skip(reason="TODO(task 10)")
def test_top_passages_come_back():
    """top=2 on five passages returns two."""
    raise NotImplementedError("TODO(task 10)")
