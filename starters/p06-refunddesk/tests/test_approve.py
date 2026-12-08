"""The approval pause with an in-memory saver and the fake client. Task 9."""

import pytest


@pytest.mark.skip(reason="TODO(task 9)")
def test_above_the_limit_stops_at_approve(fake_client):
    """The result has "__interrupt__" and get_state(config).next == ("approve",)."""
    raise NotImplementedError("TODO(task 9)")


@pytest.mark.skip(reason="TODO(task 9)")
def test_deny_ends_without_pay(fake_client):
    """Command(resume={"decision": "deny"}): outcome denied_by_approver, "pay" not in path."""
    raise NotImplementedError("TODO(task 9)")


@pytest.mark.skip(reason="TODO(task 9)")
def test_edit_pays_the_new_amount(fake_client):
    """Command(resume={"decision": "edit", "amount": 25.0}): pay ran with 25.0."""
    raise NotImplementedError("TODO(task 9)")
