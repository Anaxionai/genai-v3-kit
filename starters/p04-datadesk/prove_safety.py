"""Prove each safety layer of run_readonly with a query it must stop or cut.

    uv run --env-file .env python prove_safety.py
"""

PROOFS = [
    "SELECT pg_sleep(20)",
    "SELECT * FROM order_lines",
    "DELETE FROM returns",
]


def main() -> None:
    """Run each query in PROOFS through run_readonly and print the query, the row count,
    `truncated` and `error`: the sleep is cancelled, order_lines is cut to 200 rows, the delete fails."""
    raise NotImplementedError("TODO(task 14): run the three proofs and print what stopped each")


if __name__ == "__main__":
    main()
