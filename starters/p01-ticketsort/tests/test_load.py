"""Tests for load.py. Remove each skip when you have written the code it names."""

import pytest

from load import Ticket, load_tickets, summary

HEADER = "id,text,category,urgency,summary,channel,created_at,order_id,alt_category\n"
ROWS = (
    'T0001,"Subject: Late | Where is order 412345, please?",delivery,medium,s,email,2026-11-02 10:00,412345,\n'
    "T0002,the blender sparked,damaged_or_wrong,high,s,chat,2026-11-02 11:00,,\n"
    "T0003,Does the kettle come in red?,product_question,low,s,web_form,2026-11-02 12:00,,return\n"
)


@pytest.fixture
def tickets_csv(tmp_path):
    path = tmp_path / "tickets.csv"
    path.write_text(HEADER + ROWS, encoding="utf-8", newline="")
    return path


def ticket(text: str, category: str = "return", urgency: str = "low") -> Ticket:
    return Ticket(
        id="T9999",
        text=text,
        category=category,
        urgency=urgency,
        summary="s",
        channel="chat",
        alt_category="",
    )


@pytest.mark.skip(reason="TODO(task 6)")
def test_load_tickets_reads_every_row_into_tickets(tickets_csv):
    tickets = load_tickets(tickets_csv)
    assert len(tickets) == 3
    assert isinstance(tickets[0], Ticket)
    assert tickets[0].id == "T0001"
    assert (
        tickets[0].text == "Subject: Late | Where is order 412345, please?"
    )  # comma inside quotes
    assert tickets[1].category == "damaged_or_wrong"
    assert tickets[2].alt_category == "return"


@pytest.mark.skip(reason="TODO(task 6)")
def test_summary_counts_add_up(tickets_csv):
    result = summary(load_tickets(tickets_csv))
    assert result["count"] == 3
    assert sum(result["by_category"].values()) == 3
    assert sum(result["by_urgency"].values()) == 3
    assert result["by_urgency"]["high"] == 1


@pytest.mark.skip(reason="TODO(task 6)")
def test_summary_average_length():
    assert summary([ticket("ab"), ticket("abcd")])["average_length"] == 3
