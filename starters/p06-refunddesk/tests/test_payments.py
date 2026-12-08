"""The idempotency key and the "already made" reply, with no database. Task 10."""

import pytest


@pytest.mark.skip(reason="TODO(task 10)")
def test_refund_key_is_stable():
    """refund_key("R07") is the same every call and holds no time or random part."""
    raise NotImplementedError("TODO(task 10)")


@pytest.mark.skip(reason="TODO(task 10)")
def test_pay_says_already_made(monkeypatch):
    """With payments.pay_refund monkeypatched to return {"new": False, ...}, pay's reply says the
    refund was already made."""
    raise NotImplementedError("TODO(task 10)")
