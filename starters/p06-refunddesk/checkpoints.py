"""Where RefundDesk keeps its state: checkpoints (task 8), the refunds table (task 10) and the
long-term store (task 17), all in the lab's `refunddesk` database (DATABASE_URL in .env).

    with open_saver() as saver, open_store() as store:
        graph = build_graph(client, checkpointer=saver, store=store)
        graph.invoke(state, config, durability="sync")

`from_conn_string` returns a context manager: use `with`, so the connection closes at the end.
"""


def open_saver():
    """PostgresSaver.from_conn_string(os.environ["DATABASE_URL"]) (from langgraph.checkpoint.postgres)."""
    raise NotImplementedError("TODO(task 8): the PostgreSQL checkpointer")


def open_store():
    """PostgresStore.from_conn_string(os.environ["DATABASE_URL"]) (from langgraph.store.postgres)."""
    raise NotImplementedError("TODO(task 17): the PostgreSQL store")


def setup_tables() -> None:
    """Create every table RefundDesk needs; safe to run again.

    Task 8: saver.setup(). Task 10: payments.ensure_table(). Task 17: store.setup().
    P10's setup_db.py calls this function.
    """
    raise NotImplementedError("TODO(task 8): saver.setup(); TODO(task 10) and TODO(task 17) add theirs")


if __name__ == "__main__":
    setup_tables()
