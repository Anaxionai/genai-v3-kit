"""Shared test set-up: a fake model client, so no test calls the real API (as in P1).

fake_client("...") returns an object with interactions.create(**kwargs), like genai.Client.
Every create call returns a reply with that output_text and a usage, and keeps its kwargs in
`calls`, so a test can check what was sent and how many calls were made.
"""

import json
import types
from pathlib import Path

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


def fake_reply(output_text: str, input_tokens: int = 100, output_tokens: int = 20):
    """An object shaped like an interaction: output_text and usage.total_*_tokens."""
    usage = types.SimpleNamespace(total_input_tokens=input_tokens, total_output_tokens=output_tokens,
                                  total_tokens=input_tokens + output_tokens)
    return types.SimpleNamespace(id="fake-interaction", output_text=output_text, usage=usage)


@pytest.fixture(autouse=True)
def test_settings(monkeypatch):
    """Every test runs with made-up model settings and no Phoenix endpoint, whatever your shell has,
    so code that reads os.environ["CHAT_MODEL"] works with the fake client and no span is sent."""
    monkeypatch.setenv("CHAT_MODEL", "test-chat-model")
    monkeypatch.setenv("SMALL_MODEL", "test-small-model")
    monkeypatch.delenv("PHOENIX_COLLECTOR_ENDPOINT", raising=False)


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


@pytest.fixture
def cases() -> list[dict]:
    """Three made-up cases in the kit's format: a small refund, one above the limit, an unknown invoice."""
    return json.loads((FIXTURES / "cases.json").read_text(encoding="utf-8"))


@pytest.fixture
def order() -> dict:
    """A made-up order shaped like DataDesk's get_order answer (your P4 keys may differ)."""
    return json.loads((FIXTURES / "order.json").read_text(encoding="utf-8"))
