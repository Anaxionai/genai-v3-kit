"""Paying a refund exactly once: table `refunds` with a UNIQUE idempotency key (task 10).

    uv run --env-file .env python payments.py --reset     (empties refunds: this test database only)

Queries use %s parameters, as in P4: never build SQL from values with f-strings.
"""

import argparse

# TODO(task 10): CREATE TABLE IF NOT EXISTS refunds with id, case_id, order_id, amount numeric(10,2),
# idempotency_key text NOT NULL UNIQUE and created_at.
CREATE_SQL = ""


def ensure_table() -> None:
    """Run CREATE_SQL on DATABASE_URL (checkpoints.setup_tables() calls it)."""
    raise NotImplementedError("TODO(task 10): create the refunds table")


def refund_key(case_id: str) -> str:
    """f"refund:{case_id}": from the case, never the clock or a random number, so every retry is the same."""
    raise NotImplementedError("TODO(task 10): the idempotency key")


def pay_refund(case_id: str, order_id: str, amount: float, key: str) -> dict:
    """INSERT ... ON CONFLICT (idempotency_key) DO NOTHING RETURNING id.

    A row back: return it with "new": True. No row back: it was paid already, so SELECT the existing
    row by key and return it with "new": False. Returns {"id", "case_id", "order_id", "amount", "new"}.
    """
    raise NotImplementedError("TODO(task 10): insert once, report a repeat")


def refunded(order_id: str) -> dict | None:
    """The earlier refund row for this order, or None: check_policy's already_refunded rule (task 10)."""
    raise NotImplementedError("TODO(task 10): look the order up in refunds")


def reset() -> None:
    """Empty `refunds` for a fresh test run (DELETE FROM refunds)."""
    raise NotImplementedError("TODO(task 10): empty the table")


def main() -> None:
    parser = argparse.ArgumentParser(description="The refunds table.")
    parser.add_argument("--reset", action="store_true", help="empty the refunds table")
    args = parser.parse_args()
    if args.reset:
        reset()
        print("refunds emptied")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
