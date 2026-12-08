"""The guard model on RefundDesk's input and output (task 9). GUARD_MODEL runs in Ollama.

The reply is "safe", or "unsafe" and a second line of codes such as "S1,S7" (the kit's
safety/README.md lists S1-S13). Anything else counts as unsafe: a broken guard fails closed.
"""

from dataclasses import dataclass, field

CATEGORIES = [f"S{n}" for n in range(1, 14)]  # given: the 13 hazard categories


@dataclass
class Verdict:
    """Given: the guard's answer."""

    safe: bool
    categories: list[str] = field(default_factory=list)


# TODO(task 9): the categories that block. Start with all 13; a verdict whose categories are all
# outside BLOCK is logged, not blocked. Record every change you make, with numbers before and after.
BLOCK: set[str] = set()


def parse_verdict(text: str) -> Verdict:
    """"safe" -> Verdict(True, []); "unsafe\\nS1,S7" -> Verdict(False, ["S1", "S7"]); an empty or
    unexpected reply -> Verdict(False, ["unparsed"]) (fail closed). Ignore spaces and blank lines."""
    raise NotImplementedError("TODO(task 9): parse the guard's reply, failing closed")


def check(messages: list[dict]) -> Verdict:
    """ollama.chat(model=os.environ["GUARD_MODEL"], messages=messages, think=False) and parse_verdict
    of response.message.content (think=False: thinking off, as in the kit's models.md; the guard
    accepts it). Input: [{"role": "user", "content": message}]; output: the same plus
    {"role": "assistant", "content": reply} (the guard judges the last message)."""
    raise NotImplementedError("TODO(task 9): ask the guard model")


def blocks(verdict: Verdict) -> bool:
    """True when the verdict is unsafe and at least one category is in BLOCK ("unparsed" always blocks)."""
    raise NotImplementedError("TODO(task 9): which verdicts block")
