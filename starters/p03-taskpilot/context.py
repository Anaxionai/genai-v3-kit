"""Trim the context: the job, one summary line per old step and the latest results (task 19).

Your code writes the summaries: no model call.
"""


def summarise_step(step: dict) -> str:
    """One line for one finished step: the tool, its arguments and the first 120 characters of
    its result.

    Input: a step as your agent keeps it (for example the trace line: tool, args, result).
    Output: one line with no line break in it.
    """
    raise NotImplementedError("TODO(task 19): one summary line per step")


def build_context(job: str, steps: list[dict], keep_last: int = 2) -> str:
    """The input of a fresh call in trim mode.

    Output: the job, then "Earlier steps:" with summarise_step() of every step except the last
    keep_last, then "Latest results:" with the full results of the last keep_last steps.
    Edge cases: with keep_last or fewer steps there are no summary lines; with no steps the
    context is the job alone.
    """
    raise NotImplementedError(
        "TODO(task 19): the job, the summaries and the latest results"
    )
