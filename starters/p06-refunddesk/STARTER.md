# RefundDesk: the Guided starter (P6)

This folder is the start of your `refunddesk/` project. It gives you the set-up: the uv project, the
file and function names the briefs use, docstrings that say what each function takes and returns, the
state, the two Pydantic models, a fake model client for tests, and empty tests. **It holds no
solutions.** Every prompt, node, routing rule, query, check and report a task asks for stops at a
`TODO(task NN)` marker: in Python a `raise NotImplementedError("TODO(task NN): ...")`, in SQL or
Markdown a `TODO(task NN)` comment.

## What is included

| File | Task | What it is |
|---|---|---|
| `pyproject.toml`, `uv.lock`, `.python-version` | 6 | Python 3.12 (pinned) with `langgraph`, `google-genai`, `pydantic`, `mcp[cli]`, `langgraph-checkpoint-postgres`, `psycopg[binary]`, `arize-phoenix-otel` and `arize-phoenix-client`; `pytest` and `ruff` for development; versions from the kit's `VERSIONS.md` |
| `.env.example`, `.gitignore` | 6 | the setting names (no values); P1's ignore list (`.env`, `.venv/`, `data/`, `cache/`, ...) |
| `config.py` | 6, 17, 18 | `REFUND_LIMIT`, `WINDOW_DAYS`, `REVIEW_AFTER_REFUNDS`, `PRICES`: empty until you copy them from the refund policy and the pricing page |
| `state.py` | 6 | `RefundState`, given (with `overrides` for task 18) |
| `graph.py`, `run_case.py`, `docs/graph.md` | 6 | `RefundRequest` and `PolicyCheck` are given; the instructions, the seven nodes, the four routing functions and `build_graph()` are yours |
| `tools.py`, `policy_query.py` | 7 | the order cache helpers are given; `fetch_order()`, `lookup_order()`, `search_policy()` and the search call are yours |
| `checkpoints.py`, `crash_test.py` | 8, 10, 17 | `open_saver()`, `setup_tables()`, `open_store()`, the crash and the resume |
| `approve.py` | 9 | the argparse commands are given; `waiting_threads()`, `check_amount()`, `resume()` are yours |
| `payments.py`, `replay_test.py` | 10 | `CREATE_SQL`, `ensure_table()`, `refund_key()`, `pay_refund()`, `refunded()`, `reset()`; the two replays |
| `memory.py` | 17 | `namespace()` is given (it uses `str(customer_id)`); the store functions are yours |
| `supervisor.py`, `compare_supervisor.py` | 18 | `Route` is given; the two specialists, `run_specialist()`, `guard()`, `supervisor()` and the graph are yours |
| `tracing.py`, `trace_report.py` | 19 | `get_spans()` and `milliseconds()` are given; `setup_tracing()`, `span()` and the grouping are yours |
| `run_cases.py` | 20 | `CSV_FIELDS` and the arguments are given; `run_case(case)` (P10 reuses it), `score_case()` and the report are yours |
| `COMPARE.md`, `README.md` | 21, 22 | the table rows and the section headings |
| `tests/` | 6-20 | `conftest.py` with a working `fake_client` and two fixtures (`cases`, `order`, from `tests/fixtures/`), one test file per task, every test skipped until you write it, and `test_starter.py` |

## Copy it in (task 6, instead of step 1)

In Git Bash, in task 6's folder, before a `refunddesk/` folder exists:

```bash
cp -r ~/genai-kit/starters/p06-refunddesk/. refunddesk/
cd refunddesk && uv sync
```

The `/.` copies the hidden files too. `.python-version` already pins Python 3.12, so you skip the
`uv init` and `uv python pin 3.12` of step 1; every `uv add` in tasks 6, 7, 8 and 19 is already in
`pyproject.toml` (running one again is harmless). Then go on with step 2 (`.env` and the cases). From
task 7 on, copy the folder forward with the `tar` line from P1, as every brief says.

## Run it

```bash
uv run python -m pytest -q     # 24 passed, 20 skipped
uv run ruff check              # All checks passed!
```

Scripts that reach the database, DataDesk, DocAnswer or Gemini run with
`uv run --env-file .env python <file>.py`. Copy `.env.example` to `.env` and fill it in from the
kit's `models.md`, `lab/README.md` and `lab/phoenix.md`. Write the database as
`DATABASE_URL=postgresql://genai:genai@127.0.0.1:5432/refunddesk` (`127.0.0.1`, not `localhost`: on
Windows a `localhost` connection to the lab can take minutes). `DATADESK_DIR` and `DOCANSWER_DIR` are
the `pwd -W` paths of your P4 `datadesk/` and P5 `docanswer/`. Never commit `.env`.

## Your TODOs

`grep -rn "TODO(task" .` lists them all. Remove a test's `@pytest.mark.skip` line when you write it.

| Task | File | What you write |
|---|---|---|
| 6 | `config.py` | `REFUND_LIMIT`, `WINDOW_DAYS` |
| 6 | `graph.py` | `INTAKE_INSTRUCTION`, `STUB_ORDERS`, `REPLIES`; the seven nodes; `after_lookup`, `after_policy`, `after_propose`, `after_approve`; `build_graph()` |
| 6 | `run_case.py`, `docs/graph.md`, `tests/test_graph.py` | the run; the Mermaid drawing; three tests |
| 7 | `graph.py` | `POLICY_INSTRUCTION`; real `lookup_order` with the total; the code rules and the model call in `check_policy` |
| 7 | `tools.py`, `policy_query.py`, `tests/test_tools.py` | `fetch_order()`, `lookup_order()`, `search_policy()`; the `search` call; four tests |
| 8 | `checkpoints.py`, `run_case.py`, `crash_test.py`, `tests/test_checkpoints.py` | `open_saver()`, `setup_tables()`; the thread and `durability="sync"`; the crash and resume; one test |
| 9 | `graph.py`, `approve.py`, `tests/test_approve.py` | `interrupt` in `approve`; `waiting_threads()`, `check_amount()`, `resume()`, `main()`; three tests |
| 10 | `payments.py`, `replay_test.py`, `graph.py`, `tests/test_payments.py` | the table and the four functions; both replays; `pay` and `already_refunded`; two tests |
| 17 | `config.py`, `checkpoints.py`, `memory.py`, `graph.py`, `tests/test_memory.py` | `REVIEW_AFTER_REFUNDS`; `open_store()`; the four functions and `main()`; `history` and the rule; two tests |
| 18 | `config.py`, `supervisor.py`, `compare_supervisor.py`, `tests/test_supervisor.py` | `PRICES`; the specialists, the guard, the supervisor graph; the comparison; one test |
| 19 | `tracing.py`, `trace_report.py`, `tests/test_tracing.py` | `setup_tracing()`, `span()`; the spans in your nodes and scripts; the report; one test |
| 20 | `run_cases.py`, `tests/test_run_cases.py` | `load_cases()`, `run_case()`, `score_case()`, `write_report()`, `main()`; three tests |
| 21 | `COMPARE.md` | every cell, the numbers and the two Mermaid drawings |
| 22 | `README.md` | every section |

## What you still write yourself

- `cases/cases.json` (task 6, step 2: the kit's `make_cases.py` writes it; keep it as written).
- Your runs and evidence: `results/`, `evidence.md`, `AI_LOG.md`, and task 22's `EXPLAIN.md`.
- Tests that need the lab, DataDesk or DocAnswer: none. Every test uses the fake client, an
  in-memory saver or store (`InMemorySaver`, `InMemoryStore`) and monkeypatched tools.

## Keep these names

P10 (RefundDesk secured) adds files beside yours and calls `tools.lookup_order`, `tools.search_policy`,
`payments.pay_refund`, `memory.remember_case`, `checkpoints.setup_tables()` and `run_cases.run_case(case)`.
Call tools through the module (`import tools`, then `tools.lookup_order(...)`) so P10's attack runner
can swap them.
