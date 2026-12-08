"""The single graph against the supervisor graph on the same first 10 cases (task 18).

    uv run --env-file .env python compare_supervisor.py      (about 90 model calls)

Before each set: payments.reset(), memory's reset for every customer in the 10 cases, and an empty
cache/ (a warm order cache makes the second set look fast). Answer each
approval with the case's approver_decision. Writes results/supervisor_compare.md: one row per graph
(right outcomes of 10, model calls, input and output tokens, cost from config.PRICES, seconds,
overrides) and a "## Verdict" section that you write.
"""

from pathlib import Path

RESULTS = Path(__file__).parent / "results" / "supervisor_compare.md"


def run_set(build, cases: list[dict]) -> dict:
    """Run the cases on a graph from `build` (graph.build_graph or supervisor.build_supervisor_graph)
    and return {"right": ..., "calls": ..., "input_tokens": ..., "output_tokens": ..., "cost": ...,
    "seconds": ..., "overrides": ...}. Count calls and tokens with a client wrapper that adds up
    interaction.usage on every interactions.create call."""
    raise NotImplementedError("TODO(task 18): run 10 cases on one graph and count")


def main() -> None:
    raise NotImplementedError("TODO(task 18): both sets, then results/supervisor_compare.md")


if __name__ == "__main__":
    main()
