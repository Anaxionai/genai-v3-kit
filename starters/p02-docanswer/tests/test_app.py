"""Tests for api.py (task 24). Replace api.answer_async with an async fake
(monkeypatch.setattr(api, "answer_async", fake)) and use
fastapi.testclient.TestClient(api.app), so no test calls a model. TestClient runs async
routes for you, so the test functions stay plain def. Remove each skip when you write the test."""

import pytest


@pytest.mark.skip(reason="TODO(task 24)")
def test_health():
    raise NotImplementedError("TODO(task 24): write this test")


@pytest.mark.skip(reason="TODO(task 24)")
def test_good_question_returns_sources():
    raise NotImplementedError("TODO(task 24): write this test")


@pytest.mark.skip(reason="TODO(task 24)")
def test_too_short_question_is_422():
    raise NotImplementedError("TODO(task 24): write this test")


@pytest.mark.skip(reason="TODO(task 24)")
def test_rate_limit_is_503():
    """The fake raises conftest.FakeRateLimit."""
    raise NotImplementedError("TODO(task 24): write this test")
