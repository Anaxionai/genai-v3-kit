"""Routing and one full run with the fake client. Task 6.

No model, no database: the fake client answers intake (and, from task 7, check_policy); the stub
orders (task 6) or a monkeypatched tools.lookup_order (task 7) give the order.
"""

import pytest


@pytest.mark.skip(reason="TODO(task 6)")
def test_after_propose_sends_above_the_limit_to_approve():
    """after_propose: an amount above config.REFUND_LIMIT goes to "approve"; exactly the limit goes to "pay"."""
    raise NotImplementedError("TODO(task 6)")


@pytest.mark.skip(reason="TODO(task 6)")
def test_after_lookup_sends_a_missing_order_to_reply():
    """after_lookup: no order -> "reply"; an order -> "check_policy"."""
    raise NotImplementedError("TODO(task 6)")


@pytest.mark.skip(reason="TODO(task 6)")
def test_full_run_with_the_fake_client(fake_client, cases):
    """build_graph(fake_client(<RefundRequest JSON>)).invoke(...) on a small refund: the path is
    intake, lookup_order, check_policy, propose, pay, reply; intake sent store=False and response_format,
    and no temperature."""
    raise NotImplementedError("TODO(task 6)")
