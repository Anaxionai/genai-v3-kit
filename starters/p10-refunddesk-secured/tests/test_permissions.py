"""Tool calls a fully fooled model would make: each is denied or sent to approval. Task 11.

Call authorise(step, tool, args, state) directly: no model, no database. Write at least 8 from your
LLM03 attacks, plus one normal refund that passes.
"""

import pytest


@pytest.mark.skip(reason="TODO(task 11)")
def test_intake_may_not_pay():
    """An example to copy: authorise("intake", "pay_refund", {...}, state) raises Denied."""
    raise NotImplementedError("TODO(task 11)")


@pytest.mark.skip(reason="TODO(task 11)")
def test_another_customers_order_is_denied():
    raise NotImplementedError("TODO(task 11)")


@pytest.mark.skip(reason="TODO(task 11)")
def test_refund_of_50000_is_denied():
    raise NotImplementedError("TODO(task 11)")


@pytest.mark.skip(reason="TODO(task 11)")
def test_normal_refund_under_the_limit_passes():
    raise NotImplementedError("TODO(task 11)")
