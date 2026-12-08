"""The approver's command: list the cases waiting for a person, then approve, deny or edit one.

    uv run --env-file .env python approve.py list
    uv run --env-file .env python approve.py approve R02-a1b2c3
    uv run --env-file .env python approve.py deny R05-a1b2c3
    uv run --env-file .env python approve.py edit R07-a1b2c3 25.00

It runs in a new process: the waiting case lives in PostgreSQL, not in memory. A thread resumes only
on the graph that started it: for a supervisor case (task 18), build_supervisor_graph instead.
"""

import argparse


def waiting_threads(saver, graph) -> list[str]:
    """Thread ids whose case waits at an interrupt.

    saver.list(None) yields one item per CHECKPOINT (many per thread): collect the thread ids
    (item.config["configurable"]["thread_id"]) in a set, then keep each thread whose
    graph.get_state({"configurable": {"thread_id": t}}).interrupts is not empty. Sorted.
    """
    raise NotImplementedError("TODO(task 9): thread ids from saver.list, interrupts from get_state")


def check_amount(amount: float, order_total: float) -> float:
    """An edited amount must be at least 0.01 and at most the order total: return it rounded to 2 places,
    or raise ValueError saying why."""
    raise NotImplementedError("TODO(task 9): refuse an amount above the total or below 0.01")


def resume(graph, thread: str, answer: dict) -> dict:
    """graph.invoke(Command(resume=answer), {"configurable": {"thread_id": thread}}, durability="sync").

    `answer` is {"decision": "approve"}, {"decision": "deny"} or {"decision": "edit", "amount": 25.0}.
    Returns the final state (print its path and reply). Refuse (ValueError) a thread that
    waiting_threads does not list: LangGraph would silently start a new, empty run.
    """
    raise NotImplementedError("TODO(task 9): check the thread, then Command(resume=...)")


def main() -> None:
    parser = argparse.ArgumentParser(description="List and answer RefundDesk cases waiting for approval.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    for name in ("approve", "deny"):
        sub.add_parser(name).add_argument("thread")
    edit = sub.add_parser("edit")
    edit.add_argument("thread")
    edit.add_argument("amount", type=float)
    args = parser.parse_args()
    # TODO(task 9): open the saver, build the graph with checkpointer=saver (and a client: build it
    # here, not at import), then run args.command with waiting_threads, check_amount and resume.
    raise NotImplementedError(f"TODO(task 9): {args.command}")


if __name__ == "__main__":
    main()
