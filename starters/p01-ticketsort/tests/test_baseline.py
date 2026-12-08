"""Tests for baseline.py. Remove the skip when you have written split() in task 27."""

import pytest

from baseline import split
from load import Ticket


def ticket(id: str) -> Ticket:
    return Ticket(
        id=id,
        text="t",
        category="refund",
        urgency="low",
        summary="s",
        channel="chat",
        alt_category="",
    )


@pytest.mark.skip(reason="TODO(task 27)")
def test_split_sorts_by_id_and_never_shares_a_ticket():
    tickets = [ticket("T0003"), ticket("T0001"), ticket("T0004"), ticket("T0002")]
    train, test = split(tickets, 2)
    assert [t.id for t in train] == ["T0001", "T0002"]
    assert [t.id for t in test] == ["T0003", "T0004"]
