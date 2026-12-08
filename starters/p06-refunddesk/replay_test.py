"""Prove a refund is paid once, whatever is retried (task 10).

    uv run --env-file .env python replay_test.py R01

Part 1: call pay_refund twice with the same key, print both results and the row count for the key.
Part 2: run the case with CRASH_AT=after_pay (pay calls os._exit(1) right after pay_refund returns),
resume it with invoke(None, config, durability="sync") and print the count again. Both counts are 1.
"""

import sys

COUNT_SQL = "SELECT count(*) FROM refunds WHERE idempotency_key = %s"  # given


def count_rows(key: str) -> int:
    """Run COUNT_SQL on DATABASE_URL with the key as a parameter."""
    raise NotImplementedError("TODO(task 10): count the rows for the key")


def direct_replay(case_id: str) -> None:
    """payments.reset(), then pay_refund twice with refund_key(case_id); print both results and count_rows."""
    raise NotImplementedError("TODO(task 10): two calls, one row")


def crash_after_pay(case_id: str) -> None:
    """Run the case in a subprocess with CRASH_AT=after_pay (as crash_test.py does), check it exited
    with code 1, resume the thread, and print count_rows."""
    raise NotImplementedError("TODO(task 10): crash after paying, resume, one row")


if __name__ == "__main__":
    case = sys.argv[1] if len(sys.argv) > 1 else "R01"
    direct_replay(case)
    crash_after_pay(case)
