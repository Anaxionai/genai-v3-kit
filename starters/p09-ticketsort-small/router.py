"""TicketSort's model router: cloud first, the local model when the budget is spent or the cloud
is down, and one log row per attempt (task 7; task 23 swaps the local route to TUNED_MODEL).

Run (task 7, step 10): uv run python router.py      (labels 20 tickets through the router)

Later modules call the router, never a model. Clients come in from outside, so the tests can
pass fakes: never create a client at the top of this file.
"""

import csv  # noqa: F401
import os  # noqa: F401
import time  # noqa: F401
from datetime import datetime  # noqa: F401
from pathlib import Path

import config  # noqa: F401

LOG_FIELDS = [
    "time",
    "route",
    "setting",
    "input_tokens",
    "output_tokens",
    "rupees",
    "seconds",
    "error",
]

# The .env setting the local route reads; it is also the setting name written in the log.
# TODO(task 23): the local route uses TUNED_MODEL, with thinking off (reasoning_effort="none").
LOCAL_SETTING = "LOCAL_MODEL"


class Router:
    def __init__(
        self,
        cloud_client,
        local_client,
        budget_inr: float,
        log_path: str | Path = "results/router_log.csv",
    ):
        """cloud_client: a genai.Client (or a fake with interactions.create); local_client: an
        OpenAI client pointed at OLLAMA_BASE_URL (or a fake with chat.completions.create);
        budget_inr: today's cloud budget in rupees (ROUTER_DAILY_BUDGET_INR). Given."""
        self.cloud = cloud_client
        self.local = local_client
        self.budget_inr = float(budget_inr)
        self.log_path = Path(log_path)

    def complete(self, system: str, text: str, schema) -> tuple[str, str]:
        """Answer one request; return (answer_text, route), route "cloud" or "local".

        schema is a Pydantic model class (TicketLabel) or None. Order:
        1. If spent_today() >= budget_inr, go local without calling the cloud.
        2. Cloud: client.interactions.create with CHAT_MODEL, system_instruction, the schema as
           response_format (the kit's models.md form) and store=False, no sampling setting,
           wrapped in call_with_backoff from label.py. Price it with cost_rupees.
        3. If the cloud still fails with 429, any 5xx (status_code >= 500) or APIConnectionError,
           go local (P1's is_retryable retries only 429, 500 and 503; a 502 or 504 still goes
           local here). Any other 4xx (400, 401, 404) is a bug: raise it, never send it locally.
        4. Local: the chat.completions call from openai_local.py with the LOCAL_SETTING model,
           temperature=0 and the schema as a json_schema response_format; it costs 0 rupees.
        Log every attempt with _log(), failed ones too (with the error's class name).
        """
        raise NotImplementedError(
            "TODO(task 7): cloud first, local on temporary failures or a spent budget"
        )

    def spent_today(self) -> float:
        """The sum of today's rupees in the log (rows whose time starts with today's date).
        0.0 when the log does not exist yet."""
        raise NotImplementedError("TODO(task 7): today's rupees from the log")

    def _log(self, row: dict) -> None:
        """Append one row (keys in LOG_FIELDS) to log_path, with a header when the file is new.
        Write time with datetime.now().isoformat(timespec="seconds"), so spent_today() can
        compare dates."""
        raise NotImplementedError(
            "TODO(task 7): append a row to results/router_log.csv"
        )


def main() -> None:
    """Task 7's real run: make both clients here (genai.Client and make_client() from
    openai_local.py), a Router with ROUTER_DAILY_BUDGET_INR, and label the first 20 tickets
    through Router.complete with your best prompt and TicketLabel. Print each route."""
    raise NotImplementedError("TODO(task 7): label 20 tickets through the router")


if __name__ == "__main__":
    main()
