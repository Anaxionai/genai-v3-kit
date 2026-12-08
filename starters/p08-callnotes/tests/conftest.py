"""Shared test set-up: a fake Whisper model and a fake model client, so no test loads a model or calls the API.

pytest loads this file before the tests in this folder.
- fake_whisper(segments, duration) returns an object whose transcribe(path, **kwargs) returns
  (a generator of segments with .start, .end and .text, an info with .duration), as faster-whisper does,
  and records each call's path and keyword arguments.
- fake_client(answers) returns a client whose interactions.create(**kwargs) records the kwargs and returns the
  next scripted answer (a string becomes output_text), as in TicketSort.
"""

import json
from pathlib import Path
from types import SimpleNamespace

import pytest

FIXTURES = Path(__file__).parent / "fixtures"


class FakeWhisper:
    def __init__(self, segments: list[tuple[float, float, str]], duration: float) -> None:
        self.segments = segments
        self.duration = duration
        self.calls: list[tuple[str, dict]] = []

    def transcribe(self, path, **kwargs):
        self.calls.append((path, kwargs))
        generator = (SimpleNamespace(start=s, end=e, text=t) for s, e, t in self.segments)
        return generator, SimpleNamespace(duration=self.duration, language="en")


def fake_answer(output_text: str, input_tokens: int = 900, output_tokens: int = 200) -> SimpleNamespace:
    usage = SimpleNamespace(total_input_tokens=input_tokens, total_output_tokens=output_tokens,
                            total_tokens=input_tokens + output_tokens)
    return SimpleNamespace(output_text=output_text, usage=usage)


class FakeClient:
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
def fake_whisper():
    def make(segments, duration: float = 60.0) -> FakeWhisper:
        return FakeWhisper(segments, duration)

    return make


@pytest.fixture
def fake_client():
    def make(answers) -> FakeClient:
        return FakeClient([answers] if isinstance(answers, str) else answers)

    return make


@pytest.fixture
def transcript() -> dict:
    """A hand-made transcript in the shape transcribe_call returns (tests/fixtures/transcript.json)."""
    return json.loads((FIXTURES / "transcript.json").read_text(encoding="utf-8"))


@pytest.fixture
def checked_notes() -> dict:
    """One call's entry of notes_checked.json, hand-made, with one flagged claim
    (tests/fixtures/notes_checked.json)."""
    return json.loads((FIXTURES / "notes_checked.json").read_text(encoding="utf-8"))
