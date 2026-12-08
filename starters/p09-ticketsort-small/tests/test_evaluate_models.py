"""label_with() with a fake OpenAI client (task 21). No Ollama needed."""

import pytest

import evaluate_models  # noqa: F401


@pytest.mark.skip(reason="TODO(task 21)")
def test_label_with_sends_thinking_off_and_no_schema():
    """With tests/test_router.py's FakeLocal: the call has temperature=0, reasoning_effort="none",
    a system and a user message, and no response_format."""
    raise NotImplementedError("TODO(task 21)")


@pytest.mark.skip(reason="TODO(task 21)")
def test_invalid_answer_counts_as_wrong():
    """An answer that is not a valid label gives a row with category "" and valid False."""
    raise NotImplementedError("TODO(task 21)")
