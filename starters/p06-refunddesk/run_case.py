"""Run one case from cases/cases.json and print its path, amount and reply.

    uv run --env-file .env python run_case.py R01
    uv run --env-file .env python run_case.py R07 --thread R07-a1b2c3     (task 8: continue a thread)

Task 8 runs it on the PostgreSQL checkpointer with durability="sync"; task 9 prints
"waiting for approval: <thread id>" and exits when the run stops at approve; task 19 wraps the case
in a root span "case".
"""

import argparse
import json
from pathlib import Path

CASES = Path(__file__).parent / "cases" / "cases.json"
CASE_FIELDS = ("case_id", "customer_id", "received", "message")  # given: what goes into the graph


def load_case(case_id: str, path: Path = CASES) -> dict:
    """Given: the case with this id from the cases file."""
    for case in json.loads(path.read_text(encoding="utf-8")):
        if case["case_id"] == case_id:
            return case
    raise SystemExit(f"no case {case_id} in {path}")


def initial_state(case: dict) -> dict:
    """Given: the graph's input: the four case fields only (never the answer key) and an empty path."""
    return {key: case[key] for key in CASE_FIELDS} | {"path": []}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("case_id", help="R01 to R30")
    parser.add_argument("--thread", help="task 8: continue this thread id instead of starting a new one")
    args = parser.parse_args()
    case = load_case(args.case_id)
    # TODO(task 6): create genai.Client() here (not at import), build_graph(client), invoke it with
    # initial_state(case), and print path, amount and reply.
    # TODO(task 8): open the saver, use a thread id "<case id>-<short run tag>" (or --thread), print it,
    # and invoke with config={"configurable": {"thread_id": ...}} and durability="sync".
    raise NotImplementedError(f"TODO(task 6): run case {case['case_id']}")


if __name__ == "__main__":
    main()
