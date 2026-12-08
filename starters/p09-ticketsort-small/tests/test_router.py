"""The router's five cases with fake clients (task 7; task 23 updates the setting name).

The fakes are given: FakeCloud stands in for genai.Client, FakeLocal for the OpenAI client.
Each takes a list of scripted items; an exception in the list is raised instead of returned.
No test calls a model. Remove a test's skip line when you write it.
"""

import types

import pytest
from google.genai import _interactions

LABEL = '{"category": "refund", "urgency": "high", "summary": "Refund missing."}'


def cloud_reply(text: str = LABEL, input_tokens: int = 120, output_tokens: int = 30):
    """An object shaped like an interaction: output_text and usage."""
    usage = types.SimpleNamespace(
        total_input_tokens=input_tokens,
        total_output_tokens=output_tokens,
        total_tokens=input_tokens + output_tokens,
    )
    return types.SimpleNamespace(output_text=text, usage=usage)


def local_reply(
    text: str = LABEL, prompt_tokens: int = 110, completion_tokens: int = 25
):
    """An object shaped like an OpenAI chat completion: choices[0].message.content and usage."""
    message = types.SimpleNamespace(content=text)
    usage = types.SimpleNamespace(
        prompt_tokens=prompt_tokens, completion_tokens=completion_tokens
    )
    return types.SimpleNamespace(
        choices=[types.SimpleNamespace(message=message)], usage=usage
    )


class StatusError(Exception):
    """An HTTP error with a status code, as the SDK's errors have."""

    def __init__(self, status_code: int) -> None:
        super().__init__(f"HTTP {status_code}")
        self.status_code = status_code


def no_connection() -> Exception:
    """The SDK's own error when nothing answers."""
    return _interactions.APIConnectionError(request=None)


class FakeCloud:
    def __init__(self, items: list) -> None:
        self.items, self.calls = list(items), []
        self.interactions = types.SimpleNamespace(create=self._create)

    def _create(self, **kwargs):
        self.calls.append(kwargs)
        item = self.items.pop(0)
        if isinstance(item, Exception):
            raise item
        return item


class FakeLocal:
    def __init__(self, items: list) -> None:
        self.items, self.calls = list(items), []
        self.chat = types.SimpleNamespace(
            completions=types.SimpleNamespace(create=self._create)
        )

    def _create(self, **kwargs):
        self.calls.append(kwargs)
        item = self.items.pop(0)
        if isinstance(item, Exception):
            raise item
        return item


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    """call_with_backoff waits between tries; the tests do not."""
    monkeypatch.setattr("time.sleep", lambda seconds: None)


def test_fakes_work():
    cloud, local = FakeCloud([cloud_reply()]), FakeLocal([no_connection()])
    assert cloud.interactions.create(model="m").output_text == LABEL
    with pytest.raises(_interactions.APIConnectionError):
        local.chat.completions.create(model="m")


@pytest.mark.skip(reason="TODO(task 7)")
def test_cloud_works(tmp_path):
    """One cloud call with store=False and no temperature; route "cloud"; one log row."""
    raise NotImplementedError(
        "TODO(task 7): Router(FakeCloud([cloud_reply()]), FakeLocal([]), ...)"
    )


@pytest.mark.skip(reason="TODO(task 7)")
def test_429_goes_local(tmp_path):
    """The cloud keeps answering 429 (StatusError(429) for every try): route "local"."""
    raise NotImplementedError("TODO(task 7): the 429 case")


@pytest.mark.skip(reason="TODO(task 7)")
def test_no_connection_goes_local(tmp_path):
    """The cloud raises no_connection() every time: route "local"."""
    raise NotImplementedError("TODO(task 7): the no-connection case")


@pytest.mark.skip(reason="TODO(task 7)")
def test_budget_spent_makes_no_cloud_call(tmp_path):
    """A log whose rows today already reach the budget: route "local", FakeCloud.calls empty."""
    raise NotImplementedError("TODO(task 7): the spent-budget case")


@pytest.mark.skip(reason="TODO(task 7)")
def test_400_is_raised(tmp_path):
    """StatusError(400) is raised, and the local client is never called."""
    raise NotImplementedError("TODO(task 7): the 400 case")
