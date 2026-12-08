"""The limits with a fake clock and no database. Task 12."""

import pytest


@pytest.mark.skip(reason="TODO(task 12)")
def test_sixth_request_in_a_minute_is_refused():
    """Five allowed at t = 0..4 s, the sixth refused; one at t = 61 s allowed again."""
    raise NotImplementedError("TODO(task 12)")


@pytest.mark.skip(reason="TODO(task 12)")
def test_long_message_is_refused():
    """A 2,001-character message is refused before any model call."""
    raise NotImplementedError("TODO(task 12)")


@pytest.mark.skip(reason="TODO(task 12)")
def test_over_quota_at_the_limit():
    """over_quota(50_000, 50_000) is True; over_quota(49_999, 50_000) is False."""
    raise NotImplementedError("TODO(task 12)")
