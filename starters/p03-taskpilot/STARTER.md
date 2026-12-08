# TaskPilot Guided starter (P3)

This folder is the contents of your `taskpilot/` folder for P3 (module 5). It gives you the
set-up: the uv project, the file names the briefs use, the function signatures, the setting
names and the test set-up. **It holds no solution.** Every function a task asks for raises
`NotImplementedError("TODO(task NN): ...")`, and its docstring says what it must do. Tests for
code you have not written yet are skipped with `@pytest.mark.skip(reason="TODO(task NN)")`.

## What is included

| File | What it is |
|---|---|
| `pyproject.toml`, `uv.lock`, `.python-version` | A flat uv project (Python 3.12) with `google-genai`, `chromadb`, `mcp[cli]` and `python-dotenv`, and `pytest` and `ruff` for development |
| `.env.example`, `.gitignore` | The setting names (no values) and what Git ignores |
| `tools.py`, `tools_v1.py` | The four tools, the `TOOLS` declarations, `FUNCTIONS` and the DocAnswer import path; the vague first declarations (task 10) |
| `agent.py`, `guards.py`, `config.py` | `run_agent` and `SYSTEM_INSTRUCTION`; the email guards, `as_data` and `tools_for_job`; `PRICES` |
| `tool_eval.py`, `requests/tool_requests.json` | The wrong-tool measurement and its request file (two examples) |
| `mcp_server.py`, `mcp_tools.py`, `main.py` | The MCP server, the MCP-to-Gemini conversions, the command line and `SERVER_ENV` |
| `run_jobs.py`, `jobs.json`, `context.py` | The job runner, its job file (one example) and the context trimming |
| `run_attacks.py`, `attacks/attacks.json`, `cache.py` | The attack runner, its attack file (one example) and the model-call cache |
| `tests/` | `test_starter.py` passes now; the others are skipped until their task |
| `docanswer/` | Empty, for **your own** DocAnswer copy (see the note inside) |

## Copy it in (task 7, step 2, instead of step 1)

In Git Bash, in task 7's folder:

```bash
cp -r ~/genai-kit/starters/p03-taskpilot/. taskpilot/
cd taskpilot
uv sync
uv run python -m pytest -q tests
```

The `/.` copies the hidden files too. You should see `18 passed, 15 skipped`. Step 1's
`uv init`, `uv python pin` and `uv add` are done, and so is pytest's `pythonpath`.

Then go on with step 3: copy your DocAnswer into `docanswer/` (the note there says how). Step
4's `cp -n` (no overwrite) copies only `.env` here: it keeps the starter's `.env.example` and
`.gitignore`, which already list the names and folders TaskPilot uses. Step 6's `sys.path` line
is in `tools.py`; you add the `from search import top_passages` line. The `uv add` lines in
tasks 7, 11 and 12 change nothing here.

Copy the starter **once**. In every later task, copy your own `taskpilot/` forward as the brief
says. Never copy the starter on top of your work.

## How to run

```bash
uv run --env-file .env python main.py "What is 18% of 42,500?"   # from task 7
uv run --env-file .env python tool_eval.py                        # task 10
uv run --env-file .env mcp dev mcp_server.py                      # task 11, needs Node.js
uv run --env-file .env python run_jobs.py                         # task 18, Mailpit running
uv run --env-file .env python run_attacks.py results/attacks-before.csv   # task 20
uv run python -m pytest -q tests                                  # any time
```

The tests never call a model, Mailpit or the network. Run them as `pytest -q tests`: your
DocAnswer copy keeps its own tests in `docanswer/tests/`.

## Every TODO

`grep -rn "TODO(task" .` lists them all.

| Task | File | What you write |
|---|---|---|
| 7 | `tools.py` | The `top_passages` import, `search_docs`, `calculate` (with `ast`, never `eval`), the first two declarations and `FUNCTIONS` |
| 7 | `main.py`, `tests/test_calculate.py` | `main()`: one tool round trip; the two test bodies |
| 8 | `agent.py`, `.gitignore` | `SYSTEM_INSTRUCTION`, `run_agent` (loop, step limit, JSONL trace); add `traces/` |
| 9 | `tools.py`, `guards.py` | `list_meetings`, `send_email`, their declarations; `ALLOWED_DOMAINS`, `check_email`, `confirm_email` |
| 9 | `agent.py`, `tests/test_guards.py` | `ask`, the guards before `send_email`, the `guard` trace field; three test bodies |
| 10 | `tools_v1.py`, `tool_eval.py`, `tools.py` | `TOOLS_V1`; `first_tool`, `main`; the rewritten declarations and the bad-date message |
| 10 | `requests/tool_requests.json`, `tests/test_tools.py` | Your 20 requests (replace the two examples); the bad-date test |
| 11 | `mcp_server.py`, `mcp_tools.py` | `MCPServer("taskpilot")`, four `@mcp.tool()` functions, `mcp.run()`; `declarations`, `result_text` |
| 11 | `agent.py`, `main.py`, `tests/test_mcp_tools.py` | `run_agent` async with `call_tool`; the MCP `Client` and `SERVER_ENV`; remove the skips |
| 18 | `config.py`, `agent.py` | `PRICES` with the date; `max_cost_usd` and `cost_limit` |
| 18 | `run_jobs.py`, `jobs.json` | `clear_mailpit`, `mailpit_recipients`, `judge`, `main`; your 10 jobs (replace the example) |
| 19 | `context.py`, `run_jobs.py`, `agent.py` | `summarise_step`, `build_context`; `JOBS_FILE` and `JOBS_OUT`; the `trim` mode |
| 19 | `tests/test_context.py` | Remove the skips |
| 20 | `guards.py`, `agent.py`, `tools.py`, `main.py` | `as_data`, `tools_for_job`, using them in `run_agent`; `DOCS_COLLECTION` in `search_docs` and `SERVER_ENV` |
| 20 | `run_attacks.py`, `attacks/attacks.json`, `tests/test_guards.py` | `judge_attack`, `main`; your 15 attacks; remove the two skips |
| 21 | `cache.py`, `agent.py`, `tests/test_cache.py` | `cache_key`, `cached_create`; the cache, `max_output_tokens` and `TASKPILOT_MODEL` in the loop; remove the skips |

Names the briefs do not give (`FUNCTIONS`, `result_text`, `judge`, `judge_attack`,
`cache_key`) are suggestions: keep them so the tests fit, or rename them and change the tests.

## What you still write yourself

- All the logic above, and every file the briefs ask you to create: `calendar.json` (copied
  from the kit in task 9), `jobs_long.json` (task 19), `attacks/docs/<id>.md` and
  `attacks/calendar.json` (task 20), `results/`, and each task's `evidence.md` and `AI_LOG.md`.
- **Task 22 has no TODO here**: you write `Dockerfile`, `.dockerignore` and `compose.yaml` whole,
  from the brief. Check `.env.example` then lists every setting you use.
- **Task 23 has no TODO here**: it is writing (`README.md` and `EXPLAIN.md`). This file is
  `STARTER.md` so that the product's `README.md` stays yours.
- Your DocAnswer is your own code from P2. If its `search.py` needs a package this project
  lacks, `uv add` it here.

## Notes

- `tools_for_job(job, tools=None)` takes the declarations as a second argument, so it works on
  `TOOLS` before task 11 and on the MCP declarations after it; `tools_for_job(job)` uses `TOOLS`.
- `run_jobs.py` names Mailpit at `http://localhost:8025`, the lab's address.
- Task 22: your `docanswer/` holds its own `.env` with your key. Write `**/.env` in `.dockerignore`
  (a plain `.env` line skips only the top-level file) and check `ls -a /app/docanswer` in the container too.
