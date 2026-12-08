"""Each customer's past cases in a long-term store (task 17), under ("customers", <id>, "cases").

    uv run --env-file .env python memory.py --customer 14291     (print the stored cases)
    uv run --env-file .env python memory.py --reset 14291        (delete them, for a fresh test run)

customer_id is an integer in the cases: use str(customer_id) in the namespace, the same everywhere.
Memory holds outcomes, amounts, order ids and dates: never the message text, never a name.
"""

import argparse


def namespace(customer_id) -> tuple[str, str, str]:
    """Given: the store namespace for one customer's cases."""
    return ("customers", str(customer_id), "cases")


def past_cases(store, customer_id) -> list[dict]:
    """store.search(namespace(customer_id), limit=50), returning each item's value."""
    raise NotImplementedError("TODO(task 17): read the customer's cases")


def remember_case(store, state: dict) -> None:
    """store.put(namespace(customer_id), case_id, {"order_id", "outcome", "amount", "received"}).
    No "message" field, no names."""
    raise NotImplementedError("TODO(task 17): write one case")


def customer_summary(cases: list[dict]) -> dict:
    """The running summary: {"refunds": paid cases (refund or refund_after_approval), "refunded_total":
    their amounts summed, "last_outcomes": the last three outcomes}."""
    raise NotImplementedError("TODO(task 17): the summary the repeat-customer rule reads")


def reset_customer(store, customer_id) -> int:
    """store.delete(namespace, key) for each of the customer's items; return how many were deleted."""
    raise NotImplementedError("TODO(task 17): delete the customer's items")


def main() -> None:
    parser = argparse.ArgumentParser(description="A customer's cases in RefundDesk's store.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--customer", help="print this customer's stored cases and summary")
    group.add_argument("--reset", help="delete this customer's stored cases")
    args = parser.parse_args()
    # TODO(task 17): with checkpoints.open_store() as store: print past_cases and customer_summary for
    # --customer, or reset_customer for --reset.
    raise NotImplementedError(f"TODO(task 17): open the store and run {args}")


if __name__ == "__main__":
    main()
