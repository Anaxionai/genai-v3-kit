"""Shared test set-up: a fake model client, so no test calls the real API (as in P1).

fake_client("...") returns an object with interactions.create(**kwargs), like genai.Client.
Every create call returns a reply with that output_text and a usage, and keeps its kwargs in
`calls`, so a test can check what was sent and how many calls were made.
"""

import types

import pytest


def fake_reply(output_text: str, input_tokens: int = 100, output_tokens: int = 20):
    """An object shaped like an interaction: output_text and usage.total_*_tokens."""
    usage = types.SimpleNamespace(total_input_tokens=input_tokens, total_output_tokens=output_tokens,
                                  total_tokens=input_tokens + output_tokens)
    return types.SimpleNamespace(id="fake-interaction", output_text=output_text, usage=usage)


@pytest.fixture
def fake_client():
    """Return a maker: fake_client(text) answers every call with text; fake_client([t1, t2]) one per call."""

    def make(output_text):
        replies = list(output_text) if isinstance(output_text, list) else None
        calls = []

        def create(**kwargs):
            calls.append(kwargs)
            text = replies.pop(0) if replies is not None else output_text
            return fake_reply(text)

        return types.SimpleNamespace(interactions=types.SimpleNamespace(create=create), calls=calls)

    return make
