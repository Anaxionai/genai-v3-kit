"""Send the first 100 test tickets through the router (task 23).

Run: uv run python route_run.py      (at most about 40 CHAT_MODEL calls; Ollama running)

Set ROUTER_DAILY_BUDGET_INR to the cost of about 40 cloud calls first (P1's rupees per ticket),
so both routes appear in results/router_log.csv.
"""

from pathlib import Path

import config  # noqa: F401  (loads .env)

BASE_DIR = Path(__file__).resolve().parent
TEST_TICKETS = BASE_DIR / "data" / "tickets.csv"
ROUTED_PATH = BASE_DIR / "results" / "labels_routed.csv"


def run(n: int = 100) -> dict:
    """Make both clients and a Router (budget from ROUTER_DAILY_BUDGET_INR), send the first n test
    tickets through Router.complete(best prompt, ticket text, TicketLabel), validate each answer
    and write ROUTED_PATH (id, category, urgency, summary, route).
    Score with the evaluate.py rule (correct labels over 2 x n) for each route and for all, and
    return those accuracies with the number of tickets each route answered."""
    raise NotImplementedError(
        "TODO(task 23): 100 tickets through the router, scored per route"
    )


if __name__ == "__main__":
    print(run())
