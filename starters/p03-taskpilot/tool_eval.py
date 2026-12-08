"""Measure the wrong-tool rate on 20 fixed requests, for TOOLS_V1 and TOOLS (task 10).

    uv run --env-file .env python tool_eval.py

It never runs a tool: it only reads which tool the model asks for first, so no email can
leave. About 40 to 60 calls to CHAT_MODEL; pause between calls as in P1.
"""

import csv  # noqa: F401  (results/tool_choice.csv)
import json  # noqa: F401  (requests/tool_requests.json)
from pathlib import Path

REQUESTS_FILE = Path("requests/tool_requests.json")
RESULTS_CSV = Path("results/tool_choice.csv")  # id, expected, v1, v2
RESULTS_MD = Path("results/tool_choice.md")


def first_tool(client, request: str, tools: list[dict]) -> str:
    """Ask the model once and return the name of the first tool it calls, or "none".

    One client.interactions.create call with the request as input, tools,
    system_instruction=SYSTEM_INSTRUCTION (agent.py) and store=False. Return the name of the
    first step with type == "function_call", or "none" if there is none. Never run the tool.
    """
    raise NotImplementedError(
        "TODO(task 10): one store=False call; return the first tool name or none"
    )


def main() -> None:
    """Run every request in REQUESTS_FILE with TOOLS_V1, then with TOOLS (v2).

    Write RESULTS_CSV (id, expected, v1, v2) and RESULTS_MD: the wrong choices out of 20 and
    the rate for each version. You add ## Remaining mistakes by hand.
    """
    raise NotImplementedError("TODO(task 10): run both versions and write the results")


if __name__ == "__main__":
    main()
