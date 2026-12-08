"""Label a ticket with the local model through Ollama's OpenAI-compatible API (task 6).

Run: uv run python openai_local.py      (after `uv add openai`; Ollama running)

The same code reaches Ollama, vLLM or a cloud provider by changing OLLAMA_BASE_URL. Temperature
is allowed here: it is a local model, not Gemini.
"""

import os  # noqa: F401

import config
from labels import TicketLabel


def best_prompt() -> str:
    """Your best P1 system instruction: prompts/<PROMPT_VERSION>.txt. Given."""
    return (config.PROMPTS_DIR / f"{config.PROMPT_VERSION}.txt").read_text(
        encoding="utf-8"
    )


def make_client(base_url: str | None = None):
    """Return openai.OpenAI(base_url=..., api_key="ollama"): base_url, or OLLAMA_BASE_URL from
    .env when it is None. Ollama ignores the key, but the SDK needs one. Import openai inside
    this function (`from openai import OpenAI`), so the tests run before you add it."""
    raise NotImplementedError(
        "TODO(task 6): an OpenAI client pointed at OLLAMA_BASE_URL"
    )


def label_ticket_openai(
    client, text: str, model: str, schema: bool = True
) -> tuple[TicketLabel, dict]:
    """Label one ticket with client.chat.completions.create.

    Messages: best_prompt() as "system", the ticket text as "user"; temperature=0 and
    reasoning_effort="none" (thinking off, as in the kit's models.md: with thinking on, the 0.8b
    model wrote about 400 tokens for one label on a CPU). With schema=True also send
    response_format={"type": "json_schema", "json_schema": {"name": "ticket_label", "schema":
    TicketLabel.model_json_schema()}}.
    Validate reply.choices[0].message.content with TicketLabel.model_validate_json (a
    ValidationError goes up to the caller). Return the label and
    {"prompt_tokens": ..., "completion_tokens": ...} from reply.usage.
    """
    raise NotImplementedError(
        "TODO(task 6): the chat completion, validated with TicketLabel"
    )


def main() -> None:
    """Label the first 10 tickets with label_ticket_local (P1) and with label_ticket_openai,
    timing each, and write results/openai_vs_native.md: both labels, seconds per ticket and how
    many agree."""
    raise NotImplementedError("TODO(task 6): compare the two libraries on 10 tickets")


if __name__ == "__main__":
    main()
