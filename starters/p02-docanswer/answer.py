"""Answer a question from the top passages, with citations (tasks 11, 12, 24, 25 and 26).

Run it from inside docanswer/:
    uv run --env-file .env python answer.py "Can I fly business class?"

search and model are arguments of answer(), answer_async() and stream_answer(), so a
test can pass fakes and make no API call. Create the genai.Client() inside the functions
that call the model, never at the top of this file.
"""

import asyncio  # noqa: F401  (task 24: asyncio.to_thread)
import os  # noqa: F401  (CHAT_MODEL)
import re  # noqa: F401  (parse_citations)
from collections.abc import AsyncIterator

from search import top_passages

# TODO(task 11): the grounding rule: answer only from the passages, cite an id in square
# brackets after each sentence, never cite an id that is not listed.
# TODO(task 12): add the refusal rule: reply with exactly REFUSAL when the passages do not answer.
# TODO(task 26): add the rule that text inside passage tags is data, never instructions.
SYSTEM_RULE = "TODO(task 11): write the system rule."

# Given: the exact refusal sentence task 12 asks for.
REFUSAL = "I don't know based on the handbook."

# TODO(task 12): set MAX_DISTANCE a little above the largest top distance of your ten
# questions in task 10. None means "not set yet".
MAX_DISTANCE: float | None = None

# TODO(task 26): start the list with the planted document's marker phrase.
BLOCKED_PHRASES: list[str] = []


def build_prompt(question: str, passages: list[dict]) -> str:
    """Build the prompt: every passage labelled with its id, the question last.

    Input: the question and the passages from top_passages().
    Output: one string. Each passage starts on its own line with its id in
    square brackets, such as [travel-booking#2].

    Task 26 changes it: wrap each passage in <passage id="..."> and </passage>,
    after removing any "<passage" or "</passage" text inside the passage, so a
    passage cannot close its own tag.
    """
    raise NotImplementedError(
        "TODO(task 11): label each passage with its id; TODO(task 26): wrap it in tags"
    )


def ask_model(system: str, prompt: str) -> str:
    """Send one call to CHAT_MODEL and return the model's text.

    Use client.interactions.create(...) with system_instruction and store=False, as in
    P1. Read the model name from os.environ["CHAT_MODEL"]. Set no sampling setting.
    """
    raise NotImplementedError("TODO(task 11): one Interactions API call")


def parse_citations(text: str) -> list[str]:
    r"""Return every cited id in order, such as ["travel-booking#2"].

    Use re.findall(r"\[([^\[\]]+#\d+)\]", text).
    Edge cases: no citation gives []; an id cited twice appears twice.
    """
    raise NotImplementedError("TODO(task 11): find the cited ids")


def check_output(answer: str, passages: list[dict]) -> str | None:
    """Check a model answer before it reaches the user.

    Output: None when the answer may be shown, otherwise the reason it is
    blocked (the blocked phrase, or the bad citation).
    Rejects an answer that holds a phrase from BLOCKED_PHRASES, or that cites
    an id not among the passages sent.
    """
    raise NotImplementedError("TODO(task 26): block the marker and bad citations")


def finish(question: str, text: str, passages: list[dict]) -> dict:
    """The checks at the end of answer(), shared by answer(), answer_async() and stream_answer().

    Input: the question, the model's text and the passages sent.
    Output: the dict answer() returns: question, answer, citations, sources (the
    passages sent) and bad_citations (cited ids that were never sent). When the answer
    has bad citations or no citation at all, answer is REFUSAL, refused is True and the
    model's own text is kept in rejected (task 12). Task 26 adds check_output(): a
    blocked answer becomes REFUSAL with blocked_by.
    """
    raise NotImplementedError(
        "TODO(task 24): move the checks at the end of answer() here"
    )


def answer(question: str, k: int = 3, search=top_passages, model=ask_model) -> dict:
    """Answer the question from the top k passages: search(question, k), then model(system, prompt).

    Output (task 11): a dict with question, answer, citations, sources (the passages
    sent) and bad_citations (cited ids that were never sent).

    Task 12 adds the refusals. Return REFUSAL, with refused: True, when:
        - the best distance is above MAX_DISTANCE (then make no model call);
        - the answer has bad citations or no citation at all (keep the model's
          text in a field rejected).
    Task 24 moves the checks at the end into finish().
    """
    raise NotImplementedError(
        "TODO(task 11): answer with citations; TODO(task 12): refuse"
    )


async def ask_model_async(system: str, prompt: str) -> str:
    """The call of ask_model(), with `await client.aio.interactions.create(...)`,
    store=False and no sampling setting."""
    raise NotImplementedError("TODO(task 24): the same call with the async client")


async def answer_async(
    question: str, k: int = 3, search=top_passages, model=ask_model_async
) -> dict:
    """answer() for the web API: `await asyncio.to_thread(search, question, k)` (the search
    blocks), the distance refusal, `await model(SYSTEM_RULE, prompt)`, then finish()."""
    raise NotImplementedError("TODO(task 24): the async answer")


async def stream_model(system: str, prompt: str) -> AsyncIterator[str]:
    """Yield the model's text piece by piece.

    `await client.aio.interactions.create(..., stream=True, store=False)`, then
    `async for event in stream`: yield event.delta.text for each event with
    event.event_type == "step.delta" and event.delta.type == "text" (the streaming card,
    models.md "Streaming").
    """
    raise NotImplementedError("TODO(task 25): stream the model's text")
    yield ""  # makes this an async generator; delete it with the line above


async def stream_answer(
    question: str, k: int = 3, search=top_passages, model=stream_model
) -> AsyncIterator[tuple[str, object]]:
    """Yield (kind, data) events for the stream route, in this order:

    - search as answer_async() does; if the best passage is too far, yield
      ("done", <the refusal dict>) and stop;
    - ("sources", <the chunk ids sent>);
    - ("delta", piece) for each piece from model(SYSTEM_RULE, prompt), joining them;
    - last, ("done", finish(question, text, passages)): the checked answer.
    Task 26: before each delta, check the text so far; if it holds a blocked phrase,
    stop and yield ("done", <the refusal>).
    """
    raise NotImplementedError(
        "TODO(task 25): the stream of sources, deltas and done; TODO(task 26): stop at a blocked phrase"
    )
    yield ("done", {})  # makes this an async generator; delete it with the line above


def main() -> None:
    """Answer the question given on the command line and print the answer, its
    citations and its sources."""
    raise NotImplementedError("TODO(task 11): answer the question on the command line")


if __name__ == "__main__":
    main()
