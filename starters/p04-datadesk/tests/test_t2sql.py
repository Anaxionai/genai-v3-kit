"""Tests for to_sql with the fake client. Write them in task 13, then remove the skips."""

import pytest

from t2sql import SqlAnswer, to_sql  # noqa: F401


@pytest.mark.skip(reason="TODO(task 13)")
def test_returns_the_validated_answer(fake_client):
    """A fake reply of SqlAnswer JSON comes back as a SqlAnswer with the same sql."""
    raise NotImplementedError("TODO(task 13): call to_sql with a fake client and check the SqlAnswer")


@pytest.mark.skip(reason="TODO(task 13)")
def test_sends_schema_and_no_sampling(fake_client):
    """The call has store=False, a response_format with SqlAnswer's schema, the schema text in the
    input, and no temperature, top_p or top_k anywhere in the kwargs."""
    raise NotImplementedError("TODO(task 13): check what to_sql sent")


@pytest.mark.skip(reason="TODO(task 13)")
def test_bad_json_raises(fake_client):
    """A reply that is not JSON raises pydantic.ValidationError (use pytest.raises)."""
    raise NotImplementedError("TODO(task 13): check a bad reply is refused")
