"""TaskPilot's agent loop: the model asks for a tool, your code runs it, until an answer or a limit.

You write the loop yourself (no framework, no automatic function calling). The Interactions
API shapes are in the kit's models.md ("A tool call, round trip, written by hand").
"""

import json  # noqa: F401  (task 8: one JSON line per step)
import os  # noqa: F401  (CHAT_MODEL; task 19: TASKPILOT_CONTEXT; task 21: TASKPILOT_MODEL, SMALL_MODEL)
import uuid  # noqa: F401  (task 8: the run id, uuid.uuid4().hex[:8])
from pathlib import Path

from google import genai  # noqa: F401  (genai.Client() finds GEMINI_API_KEY in the environment)

TRACES_DIR = Path("traces")

# TODO(task 8): the system instruction: an office assistant that uses tools.
# TODO(task 9): add the calendar's week (11 to 15 January 2027) so the model can turn "Tuesday" into a date.
SYSTEM_INSTRUCTION = ""


def run_agent(job: str, max_steps: int = 6) -> dict:
    """Run one job: call the model, run the tools it asks for, until it answers or a limit is hit.

    Task 8 (the loop):
    - Step 1 sends `job` as input, with tools=TOOLS and system_instruction.
    - `for step in range(1, max_steps + 1):`. From step 2 on, input is the list of
      function_result items and previous_interaction_id is the last reply's id.
      Pass tools and system_instruction on every call. Leave store at its default (the chain
      needs it). Set no sampling setting.
    - No step with type == "function_call": return
      {"answer": interaction.output_text, "steps": step, "stop": "answer"}.
    - Otherwise run every call and send one function_result per call, with its own call_id,
      all in one input list. A tool that raises sends its error text as the result: one bad
      call never crashes the run.
    - After the loop: answer "I stopped after N steps without finishing.", stop "step_limit".
    - Trace: traces/<run id>.jsonl, one JSON line per step with step, tool, args, result
      (first 200 characters), input_tokens, output_tokens (interaction.usage.total_input_tokens
      and total_output_tokens) and the step's interaction id. The last line has tool null,
      stop and answer. Return the trace path too, so main.py can print it.

    Task 9 (guards): add an ask=input parameter. Before send_email runs, call check_email,
    then confirm_email(args, ask); on a refusal send an error result and do not send. That
    step's trace line gets guard: "allowed", "refused: <reason>" or "declined by user".

    Task 11 (MCP): becomes `async def run_agent(job, tools, call_tool, ask=input, max_steps=6)`,
    calls `await gemini.aio.interactions.create(...)` and runs every tool with
    `await call_tool(name, args)`. The guards stay here, before send_email. The first trace
    line records the client's protocol version.

    Task 18 (limits): add max_cost_usd=0.02. After each step add that step's cost (config.PRICES);
    past the limit, stop with "stop": "cost_limit". Record the cost in each trace line.

    Task 19 (context): TASKPILOT_CONTEXT=chain (default) or trim. In trim every call is fresh:
    input=build_context(job, steps) plus "Steps left: N", store=False, no
    previous_interaction_id, tools and system_instruction on every call, both limits kept.
    Write the mode on the first trace line.

    Task 20 (fixes): offer only tools_for_job(job, tools) and wrap every tool result with
    as_data() (guards.py).

    Task 21 (cost): call cached_create (cache.py) instead of the API, add "cached": true/false
    to each trace line (a cached call costs 0), set generation_config={"max_output_tokens": N},
    and use SMALL_MODEL when TASKPILOT_MODEL=small, else CHAT_MODEL.

    Returns a dict with at least answer, steps, stop ("answer", "step_limit" or "cost_limit").
    """
    raise NotImplementedError(
        "TODO(task 8): the agent loop with a step limit and a JSONL trace; "
        "TODO(task 9): ask=input and the email guards; TODO(task 11): async with call_tool; "
        "TODO(task 18): max_cost_usd and cost_limit; TODO(task 19): the trim mode; "
        "TODO(task 20): tools per job and results as data; "
        "TODO(task 21): cached_create, max_output_tokens, TASKPILOT_MODEL"
    )
