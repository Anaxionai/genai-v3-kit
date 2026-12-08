"""The running summary and what memory keeps, with an in-memory store. Task 17.

from langgraph.store.memory import InMemoryStore: the same API as PostgresStore, no database.
"""

import pytest


@pytest.mark.skip(reason="TODO(task 17)")
def test_customer_summary_counts_paid_refunds():
    """Two paid cases and one denial: refunds 2, refunded_total their sum, last_outcomes the last three."""
    raise NotImplementedError("TODO(task 17)")


@pytest.mark.skip(reason="TODO(task 17)")
def test_remember_case_stores_no_message():
    """After remember_case, the stored value has no "message" key."""
    raise NotImplementedError("TODO(task 17)")
