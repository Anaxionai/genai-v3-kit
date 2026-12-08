"""The router's fallbacks and the friendly 503, with fake routes (task 10). No model, no Ollama.

Your router.py comes from your P9 TicketSort (P9 task 23); keep its shape. The fakes below
are given: FakeCloud answers by model name (set CHAT_MODEL and SMALL_MODEL in the test with
monkeypatch.setenv), FakeLocal stands in for the OpenAI client pointed at Ollama.
"""

import types

import pytest
from google.genai import _interactions

ANSWER = "The monthly limit is 3,00,000 rupees [expenses-corporate-card#1]."


def cloud_reply(text: str = ANSWER):
    usage = types.SimpleNamespace(
        total_input_tokens=900, total_output_tokens=40, total_tokens=940
    )
    return types.SimpleNamespace(output_text=text, usage=usage)


def local_reply(text: str = ANSWER):
    usage = types.SimpleNamespace(prompt_tokens=900, completion_tokens=40)
    message = types.SimpleNamespace(content=text)
    return types.SimpleNamespace(
        choices=[types.SimpleNamespace(message=message)], usage=usage
    )


class StatusError(Exception):
    def __init__(self, status_code: int) -> None:
        super().__init__(f"HTTP {status_code}")
        self.status_code = status_code


def timeout_error() -> Exception:
    """The SDK's own timeout error (a kind of APIConnectionError)."""
    return _interactions.APITimeoutError(request=None)


class FakeCloud:
    """FakeCloud({"chat": [timeout_error(), timeout_error()], "small": [cloud_reply()]}): each call
    to interactions.create(model=...) takes the next item of that model's list."""

    def __init__(self, by_model: dict) -> None:
        self.by_model = {k: list(v) for k, v in by_model.items()}
        self.calls = []
        self.interactions = types.SimpleNamespace(create=self._create)

    def _create(self, **kwargs):
        self.calls.append(kwargs)
        item = self.by_model[kwargs["model"]].pop(0)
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
    monkeypatch.setattr("time.sleep", lambda seconds: None)


def test_fakes_work():
    cloud = FakeCloud({"chat": [timeout_error()], "small": [cloud_reply()]})
    with pytest.raises(_interactions.APITimeoutError):
        cloud.interactions.create(model="chat")
    assert cloud.interactions.create(model="small").output_text == ANSWER
    assert (
        FakeLocal([local_reply()])
        .chat.completions.create(model="m")
        .choices[0]
        .message.content
        == ANSWER
    )


@pytest.mark.skip(reason="TODO(task 10)")
def test_timeout_on_chat_answers_from_small(tmp_path, monkeypatch):
    """chat times out twice (one retry), small answers: the text comes back, every cloud call had
    timeout=MODEL_TIMEOUT_S (monkeypatch.setenv), and the returned route and the log's last row name
    the model ("cloud:small", the SMALL_MODEL value), not the setting. The fake
    raises the timeout itself, so nothing waits and only the route under test times out."""
    raise NotImplementedError("TODO(task 10)")


@pytest.mark.skip(reason="TODO(task 10)")
def test_400_is_not_retried(tmp_path, monkeypatch):
    """chat raises StatusError(400): complete() raises it after one call; small and local are never called."""
    raise NotImplementedError("TODO(task 10)")


@pytest.mark.skip(reason="TODO(task 10)")
def test_a_fallback_answer_is_never_cached(monkeypatch):
    """With TestClient(api.app), a signed-in user, cache.get, cache.put and cache.index_version faked by
    a dict, and the router's chat route timing out (FakeCloud: chat times out twice, small answers):
    /ask answers from "cloud:small" and the dict stays empty (cacheable(result, route) is False).
    Then chat answers: the same question again says "cached": false, so the small model's answer was
    never served as CHAT_MODEL's."""
    raise NotImplementedError("TODO(task 10)")


@pytest.mark.skip(reason="TODO(task 10)")
def test_all_routes_failing_gives_a_friendly_503(monkeypatch):
    """With TestClient(api.app), a signed-in user (app.dependency_overrides[current_user]) and an
    ask_model that raises AllRoutesFailed: 503, the body has "error" and "request_id", and no
    "Traceback" or exception name in it."""
    raise NotImplementedError("TODO(task 10)")
