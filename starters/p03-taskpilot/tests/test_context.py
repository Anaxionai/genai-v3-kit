"""Tests for context.py (task 19). Remove the skip when you write build_context."""

import pytest

from context import build_context

# Given: five fake steps, shaped like trace lines.
STEPS = [
    {
        "step": n,
        "tool": "search_docs",
        "args": {"question": f"question {n}"},
        "result": f"result number {n} " * 20,
    }
    for n in range(1, 6)
]


@pytest.mark.skip(reason="TODO(task 19)")
def test_two_full_results_and_three_summaries():
    context = build_context(
        "Find the leave rules for each meeting.", STEPS, keep_last=2
    )
    assert context.startswith("Find the leave rules")
    earlier, latest = context.split("Latest results:")
    summary_lines = [
        line
        for line in earlier.splitlines()[1:]
        if line.strip() and "Earlier steps:" not in line
    ]
    assert len(summary_lines) == 3
    assert STEPS[3]["result"].strip() in latest and STEPS[4]["result"].strip() in latest
    assert STEPS[0]["result"].strip() not in context  # an old result is only summarised


@pytest.mark.skip(reason="TODO(task 19)")
def test_no_steps_gives_the_job_alone():
    assert build_context("Say hello.", []).strip().startswith("Say hello.")
