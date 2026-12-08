"""Serve DocAnswer as an async web API (task 24) with a streaming route and its page (task 25).

Run it from inside docanswer/:
    uv run --env-file .env fastapi dev api.py

Tests import this module and replace answer_async with an async fake:
    monkeypatch.setattr(api, "answer_async", fake_answer_async)
so keep the import below as it is.
"""

from fastapi import FastAPI, HTTPException, Query  # noqa: F401
from fastapi.sse import EventSourceResponse, ServerSentEvent  # noqa: F401  (task 25)
from fastapi.staticfiles import StaticFiles  # noqa: F401  (task 25)
from pydantic import BaseModel, Field  # noqa: F401

from answer import answer_async, stream_answer  # noqa: F401

# TODO(task 24): create the app: app = FastAPI(title="DocAnswer"), and put
# @app.get("/health") on health() and @app.post("/ask") on ask().


class AskRequest(BaseModel):
    """The body of POST /ask.

    TODO(task 24): question: str = Field(min_length=3, max_length=500) and
    k: int = Field(default=3, ge=1, le=8).
    """


class Source(BaseModel):
    """One cited passage. TODO(task 24): chunk_id, doc_id, title, section."""


class AskResponse(BaseModel):
    """The reply of POST /ask. TODO(task 24): answer, refused: bool, sources: list[Source]."""


def health() -> dict:
    """GET /health returns {"status": "ok"}."""
    raise NotImplementedError("TODO(task 24): the health route")


async def ask(body: AskRequest) -> AskResponse:
    """POST /ask: `await answer_async(body.question, body.k)` and return an AskResponse.

    - sources holds only the cited passages;
    - an error whose status_code is 429 (as in P1) becomes
      HTTPException(503, "The model is busy. Try again in a minute.").
    """
    raise NotImplementedError("TODO(task 24): the async /ask route")


async def ask_stream(question: str):
    """GET /ask/stream?question=...: server-sent events.

    Decorate it with @app.get("/ask/stream", response_class=EventSourceResponse) and give it
    question: str = Query(min_length=3, max_length=500). For each (kind, data) from
    stream_answer(question), yield ServerSentEvent(event=kind, data=data): kinds sources,
    delta and done.
    """
    raise NotImplementedError("TODO(task 25): the streaming route")
    yield None  # makes this an async generator; delete it with the line above


# TODO(task 25): after every route, serve the page:
# app.mount("/", StaticFiles(directory="static", html=True), name="static")
