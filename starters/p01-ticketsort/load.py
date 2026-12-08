"""Load the support tickets into typed records and print a summary of what is in them.

Run: uv run load.py
"""

import csv  # noqa: F401  (task 6: csv.DictReader)
from dataclasses import dataclass
from pathlib import Path

import config  # noqa: F401  (main: config.DATA_DIR)


@dataclass
class Ticket:
    """One support ticket and its true labels: seven columns of the kit's tickets CSV.

    The generator writes two more columns (created_at, order_id) that TicketSort does not use.
    """

    id: str
    text: str
    category: str
    urgency: str
    summary: str
    channel: str
    alt_category: str


def load_tickets(path: Path) -> list[Ticket]:
    """Return every row of the tickets CSV file as a Ticket.

    Input: the path of a CSV file made by the kit's make_tickets.py, with the columns
    id, text, category, urgency, summary, channel, created_at, order_id and alt_category.
    Output: one Ticket per row, in file order, built from the seven columns above
    (alt_category is "" when the cell is empty).

    Edge cases the checks look at:
    - Use csv.DictReader.
    - Open the file with newline="" and encoding="utf-8", so a text with a comma, a quote or
      a line break stays one ticket, and 200 tickets give 200 Ticket records.
    """
    raise NotImplementedError(
        "TODO(task 6): read the rows with csv.DictReader into Ticket records"
    )


def summary(tickets: list[Ticket]) -> dict:
    """Summarise the tickets.

    Input: the list from load_tickets.
    Output: a dictionary with these keys:
    - "count": the number of tickets (int);
    - "by_category": the number of tickets per category, such as {"delivery": 26, ...};
    - "by_urgency": the number of tickets per urgency, such as {"low": 88, ...};
    - "average_length": the average length of the ticket text in characters (float).

    Edge cases: the category counts add up to "count", and so do the urgency counts.
    """
    raise NotImplementedError(
        "TODO(task 6): count the tickets, per category and per urgency"
    )


def main() -> None:
    """Print the summary of config.DATA_DIR / "tickets.csv".

    Print the count, the categories sorted by count (largest first), the urgencies and the
    average length. Then print the three shortest ticket texts and the longest one.
    """
    raise NotImplementedError(
        "TODO(task 6): load data/tickets.csv and print the summary"
    )


if __name__ == "__main__":
    main()
