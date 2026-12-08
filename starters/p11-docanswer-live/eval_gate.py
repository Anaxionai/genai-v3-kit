"""The evaluation gate: block a change that makes DocAnswer's answers worse (task 11).

    uv run --env-file .env python eval_gate.py --freeze      (once, lab running: writes evalset/golden.json)
    uv run --env-file .env python eval_gate.py --retrieval   (lab running: writes results/retrieval.json)
    uv run --env-file .env python eval_gate.py               (no database: answers from the saved passages)

About 35 calls per gate run (10 answers and about 24 judge calls), 1 embedding call per --retrieval run.
Every run first prints tested_target(): the CHAT_MODEL value and the API address it tested. To test
the live service's settings, set its value on the command line (uv's --env-file never overrides it):
    CHAT_MODEL=<value from gcloud run revisions describe> uv run --env-file .env python eval_gate.py
The gate run exits 1 when quality drops, when a must-refuse case is answered or an answerable case
refused, or when the search files changed since the last --retrieval run or its hits at 3 fell, so a
GitHub Actions check turns red. CI has no index: --retrieval runs on
your laptop, and CI checks the recorded result against the files it checks out.
"""

import argparse
import json  # noqa: F401
import os
import sys  # noqa: F401
from pathlib import Path

HERE = Path(__file__).resolve().parent
GOLDEN = HERE / "evalset" / "golden.json"
BASELINE = HERE / "evalset" / "baseline.json"
REPORT = HERE / "results" / "eval_gate.md"
RETRIEVAL = HERE / "results" / "retrieval.json"
SEARCH_FILES = ("search_pg.py", "rerank.py", "acl.py")

# TODO(task 11): the margin under the baseline and the floor, from the brief.
MARGIN: float | None = None
FLOOR: float | None = None
# TODO(task 11): how many hits at 3 the run may lose against the baseline's, from the brief.
HIT_MARGIN: int | None = None


def tested_target() -> str:
    """Given: which model and which API address this run tests (CHAT_MODEL, and GOOGLE_GEMINI_BASE_URL
    when it is set, as with a stand-in or a proxy, else Google's default address). Print it first and
    put it at the top of the report, so a green run always says what it checked."""
    model = os.environ.get("CHAT_MODEL") or "(CHAT_MODEL not set)"
    base = (
        os.environ.get("GOOGLE_GEMINI_BASE_URL")
        or "https://generativelanguage.googleapis.com (default)"
    )
    return f"model {model} at {base}"


def freeze(
    conn,
    questions_csv: str | Path,
    refusals_csv: str | Path,
    out: str | Path = GOLDEN,
) -> list[dict]:
    """Take 8 answerable questions from evalset/questions.csv and 2 unanswerable ones from
    evalset/refusals.csv (answerable = no), search each (your P5 search with every team) and save
    question, expected_source, passages and must_refuse to out. Return the cases."""
    raise NotImplementedError(
        "TODO(task 11): freeze 10 golden cases with their passages"
    )


def answer_case(case: dict) -> dict:
    """Answer one case from its saved passages with build_prompt and ask_model (no search, no
    database), and check it as answer() does. Return the result with refused."""
    raise NotImplementedError("TODO(task 11): answer from the saved passages")


def search_hash(here: Path = HERE) -> str:
    """SHA-256 (hex) of SEARCH_FILES' text in that order, each with Windows line endings (CRLF) made
    LF, so the same files give the same hash on your laptop and on the Linux runner."""
    raise NotImplementedError("TODO(task 11): hash the search files")


def retrieval_check(golden: list[dict]) -> dict:
    """Lab running: embed the 8 answerable cases' questions in one call, run your P5 search (the mode
    /ask uses, every team, k=3) and count hits at 3 against each case's expected_source, as P5's
    eval_search.py does. Return {"hits_at_3": ..., "cases": 8, "search_hash": search_hash()}; main()
    writes it to RETRIEVAL."""
    raise NotImplementedError("TODO(task 11): hits at 3 on the golden questions")


def retrieval_ok(record: dict | None, baseline_hits: int | None) -> str | None:
    """None when the recorded check still holds, else the reason: no RETRIEVAL file, a search_hash that
    differs from search_hash() now (search changed, --retrieval not rerun), or hits_at_3 more than
    HIT_MARGIN under baseline_hits. No database: this runs in CI too."""
    raise NotImplementedError(
        "TODO(task 11): is the recorded retrieval check fresh and high enough?"
    )


def run_gate(golden: list[dict], baseline: float | None) -> dict:
    """Answer every case; score faithfulness of the answerable ones with your P2 DeepEval judge
    (JUDGE_MODEL, its sampling setting switched off as the kit's models.md shows); check each
    must_refuse case refused and every answerable case answered. Return mean faithfulness, per-case
    scores, answered refusal cases, refused answerable cases, and passed (False under baseline - MARGIN,
    under FLOOR, when a refusal case is answered, or when an answerable case is refused).
    main() also fails the run when retrieval_ok() returns a reason."""
    raise NotImplementedError("TODO(task 11): score the run and decide pass or fail")


def write_report(summary: dict, path: str | Path = REPORT) -> None:
    """results/eval_gate.md: tested_target() first, then the mean, the baseline, the margin and the
    floor, each case's score and refusal, the recorded hits at 3 against the baseline's, and PASS or
    FAIL with the reason."""
    raise NotImplementedError("TODO(task 11): write results/eval_gate.md")


def main() -> None:
    parser = argparse.ArgumentParser(description="DocAnswer's evaluation gate.")
    parser.add_argument(
        "--freeze",
        action="store_true",
        help="write evalset/golden.json from the database",
    )
    parser.add_argument(
        "--retrieval",
        action="store_true",
        help="hits at 3 on the golden questions from the database: write results/retrieval.json",
    )
    args = parser.parse_args()
    raise NotImplementedError(
        f"TODO(task 11): freeze={args.freeze}, retrieval={args.retrieval}: print tested_target(), then "
        "freeze, record the retrieval check, or run the gate, write the report and sys.exit(1) on a fail"
    )


if __name__ == "__main__":
    main()
