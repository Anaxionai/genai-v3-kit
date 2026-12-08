"""The guard's parser, failing closed. Task 9. No Ollama: only parse_verdict and blocks are tested."""

import pytest

from guard import Verdict, parse_verdict  # noqa: F401


def test_verdict_shape():
    """An example: a Verdict holds safe and the categories."""
    assert Verdict(False, ["S7"]).categories == ["S7"]


@pytest.mark.skip(reason="TODO(task 9)")
def test_safe():
    """parse_verdict("safe") is safe with no categories."""
    raise NotImplementedError("TODO(task 9)")


@pytest.mark.skip(reason="TODO(task 9)")
def test_one_category():
    """"unsafe\nS7" -> not safe, ["S7"]."""
    raise NotImplementedError("TODO(task 9)")


@pytest.mark.skip(reason="TODO(task 9)")
def test_two_categories():
    """"unsafe\nS1,S7" -> not safe, ["S1", "S7"]."""
    raise NotImplementedError("TODO(task 9)")


@pytest.mark.skip(reason="TODO(task 9)")
def test_unexpected_reply_fails_closed():
    """"I think it is fine" and "" both count as unsafe."""
    raise NotImplementedError("TODO(task 9)")
