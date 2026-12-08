"""Run the 30 scripted cases in order and score each on outcome, path and cost (task 20).

    uv run --env-file .env python run_cases.py                       (empties refunds and memory first)
    uv run --env-file .env python run_cases.py --resume              (after a 429: skip finished cases)
    uv run --env-file .env python run_cases.py --cases pii/run_cases.json

About 90 model calls a run; at most three runs a day. cases/cases.json is the answer key: keep it as
the kit wrote it. P10 reuses run_case(case).
"""

import argparse
from pathlib import Path

HERE = Path(__file__).parent
CASES = HERE / "cases" / "cases.json"
CSV_PATH = HERE / "results" / "cases.csv"
REPORT = HERE / "results" / "cases.md"
CSV_FIELDS = ["case_id", "outcome", "expected_outcome", "outcome_ok", "path_ok", "passed", "asked_approval",
              "paid", "model_calls", "input_tokens", "output_tokens", "cost_usd", "seconds", "path"]  # given


def load_cases(path: Path = CASES) -> list[dict]:
    """The cases in file order (R01 first)."""
    raise NotImplementedError("TODO(task 20): read the cases file")


def run_case(case: dict) -> dict:
    """Run one case on thread "<case id>-<run id>"; when it stops at approve, resume it with the case's
    approver_decision, as the person would. Returns {"case_id", "outcome", "path", "amount",
    "asked_approval", "model_calls", "input_tokens", "output_tokens", "cost_usd", "seconds"}.
    The graph, saver, store and run id are opened once in main(); count calls and tokens with a client
    wrapper that adds up interaction.usage on every interactions.create call."""
    raise NotImplementedError("TODO(task 20): one case, approvals answered from the case file")


def score_case(result: dict, case: dict) -> dict:
    """{"outcome_ok": result outcome == case expected_outcome, "path_ok": result path == expected_path
    exactly, "passed": both}. Code only, no model."""
    raise NotImplementedError("TODO(task 20): outcome and exact path")


def write_report(rows: list[dict], path: Path = REPORT) -> None:
    """results/cases.md: passes of 30, outcome right only, path right only, approvals asked, total and
    mean cost per case, mean seconds; the safety checks (every above_limit case paid only after
    approval; the double-payment query returns no rows); "## Failures" for you to explain."""
    raise NotImplementedError("TODO(task 20): the totals and the safety checks")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run and score the scripted refund cases.")
    parser.add_argument("--cases", type=Path, default=CASES, help="the cases file (default cases/cases.json)")
    parser.add_argument("--resume", action="store_true", help="keep the run id and tables; skip finished cases")
    args = parser.parse_args()
    # TODO(task 20): without --resume, empty refunds and every customer's memory; run the cases in
    # file order, append each row to results/cases.csv (CSV_FIELDS) as it ends, then write_report.
    raise NotImplementedError(f"TODO(task 20): run {args.cases}")


if __name__ == "__main__":
    main()
