"""Shared test set-up: a fake model client, so no test calls the real API.

pytest loads this file before the tests in this folder. You wrote a fake client in TicketSort; this one is
ready to use: fake_client(answer_text) returns a client whose interactions.create(**kwargs) records the
keyword arguments it was called with and returns an object with output_text and usage, like an interaction.
"""

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


def fake_answer(output_text: str, input_tokens: int = 1200, output_tokens: int = 300) -> SimpleNamespace:
    """An object shaped like an interaction: output_text and usage.total_*_tokens."""
    usage = SimpleNamespace(total_input_tokens=input_tokens, total_output_tokens=output_tokens,
                            total_tokens=input_tokens + output_tokens)
    return SimpleNamespace(output_text=output_text, usage=usage)


class FakeClient:
    """A stand-in for genai.Client. Each interactions.create call returns the next scripted answer
    (or raises it, if it is an exception) and appends its kwargs to self.calls."""

    def __init__(self, answers: list) -> None:
        self.answers = list(answers)
        self.calls: list[dict] = []
        self.interactions = SimpleNamespace(create=self._create)

    def _create(self, **kwargs):
        self.calls.append(kwargs)
        item = self.answers.pop(0)
        if isinstance(item, Exception):
            raise item
        return fake_answer(item) if isinstance(item, str) else item


@pytest.fixture
def invoice_json() -> str:
    """A hand-made answer in the shape of the Invoice schema (tests/fixtures/invoice.json)."""
    return (FIXTURES / "invoice.json").read_text(encoding="utf-8")


@pytest.fixture
def invoice_dict(invoice_json) -> dict:
    return json.loads(invoice_json)


@pytest.fixture
def fake_client():
    """fake_client("...json...") or fake_client(["first", "second"]) returns a FakeClient."""

    def make(answers) -> FakeClient:
        return FakeClient([answers] if isinstance(answers, str) else answers)

    return make
