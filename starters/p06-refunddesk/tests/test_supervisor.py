"""The supervisor's code guard. Task 18."""

import pytest


@pytest.mark.skip(reason="TODO(task 18)")
def test_guard_sends_a_new_case_to_the_policy_specialist(fake_client):
    """A fake client that always answers payments_specialist: for a case with no order looked up yet,
    the guard sends it to policy_specialist and counts one override."""
    raise NotImplementedError("TODO(task 18)")
