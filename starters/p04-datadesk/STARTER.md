# DataDesk: the Guided starter (P4)

This folder is the start of your `datadesk/` project. It gives you the set-up: the uv project, the
folder layout, the file and function names the briefs use, docstrings that say what each function
takes and returns, a fake model client for tests, and empty tests. **It holds no solutions.** Every
query, prompt, guard and metric a task asks for stops at a `TODO(task NN)` marker: in Python a
`raise NotImplementedError("TODO(task NN): ...")`, in SQL a `-- TODO(task NN)` comment.

## What is included

| File | What it is |
|---|---|
| `pyproject.toml`, `uv.lock`, `.python-version` | A uv project for Python 3.12 with `psycopg[binary]`, `google-genai`, `pydantic`, `sqlglot`, `matplotlib` and `mcp[cli]`, and for development `pytest` and `ruff`, at the versions in the kit's `VERSIONS.md` |
| `.env.example`, `.gitignore` | The setting names (no values), and the ignore list from P1 (`.env`, `.venv/`, `data/`, caches) |
| `sql/schema.sql`, `sql/load.sql`, `sql/roles.sql` | `raw_sales` is written for you; the five tables, the indexes, the load rules and the role are TODOs |
| `load_shop.py`, `docs/schema.md` | The load script and the ER diagram (task 8) |
| `gold/questions.csv`, `gold/CHECKS.md`, `run_gold.py`, `make_expected.py` | The gold set: the header only, and the scripts (tasks 9, 20) |
| `schema_prompt.py`, `t2sql.py`, `safe_run.py`, `answer.py`, `prove_safety.py` | Text to SQL and the safe run (tasks 13, 14, 24) |
| `score.py`, `check_sql.py`, `attacks/questions.csv`, `run_attacks.py`, `repair.py` | Scoring, the SQL check, the attacks and the retry (tasks 21-23) |
| `mcp_server.py` | `MCPServer("datadesk")` with the two tool names (task 25) |
| `tests/` | `conftest.py` with a working `fake_client`, one test file per task, every test skipped until you write it, and `test_starter.py` |

Given, so you do not write them: `raw_sales` in `schema.sql`, `SqlAnswer`'s two fields, `ROW_LIMIT = 200`,
`MAX_RETRIES = 2`, the `fake_client` fixture, `FakeRunner` in `tests/test_repair.py`, and the
`MCPServer("datadesk")` line with `mcp.run()`.

## Copy it in (task 8, instead of step 1)

In Git Bash, in task 8's folder, before a `datadesk/` folder exists:

```bash
cp -r ~/genai-kit/starters/p04-datadesk/. datadesk/
cd datadesk && uv sync
```

Then go on with task 8's step 2 (get the data). The libraries of tasks 8, 13, 22, 24 and 25 are
already in `pyproject.toml`: their `uv add` steps are done, and running them again is harmless.
From task 9 on, copy the folder forward with the `tar` line from P1, as every brief says.

## Run it

```bash
uv run python -m pytest -q     # 16 passed, 13 skipped
uv run ruff check              # All checks passed!
```

Scripts that reach the database or Gemini run with `uv run --env-file .env python <file>.py`. Copy
`.env.example` to `.env` and fill it in from the kit's `models.md` and `lab/README.md`. Never commit `.env`.

## Your TODOs

`grep -rn "TODO(task" .` lists them all. Remove a test's `@pytest.mark.skip` line when you write it.

| Task | File | What you write |
|---|---|---|
| 8 | `sql/schema.sql` | the `DROP`s, the five tables with keys and `NOT NULL`, the five indexes |
| 8 | `sql/load.sql` | the `DELETE` with the three rules, the four `INSERT ... SELECT` |
| 8 | `load_shop.py` | `run_sql_file()`, `copy_csv()`, `main()` |
| 8 | `docs/schema.md` | the Mermaid `erDiagram` |
| 9 | `run_gold.py`, `gold/CHECKS.md` | `load_questions()`, `main()`; three checks |
| 13 | `schema_prompt.py` | `ALLOWED_TABLES`, `NOTES`, `schema_text()` |
| 13 | `t2sql.py`, `tests/test_t2sql.py` | `SYSTEM_INSTRUCTION`, `EXAMPLES`, `to_sql()`; three tests |
| 14 | `sql/roles.sql` | the role, the grant, the two settings |
| 14 | `safe_run.py`, `answer.py`, `prove_safety.py` | `run_readonly()`, `ask()`, `main()` |
| 20 | `make_expected.py` | `write_expected()`, `main()` |
| 21 | `score.py`, `tests/test_score.py` | the six functions; four tests |
| 22 | `check_sql.py`, `tests/test_check_sql.py` | `WRITES`, `check_sql()`; the cases |
| 22 | `run_attacks.py`, `answer.py` | `table_counts()`, `main()`; `check_sql` in `ask()` |
| 23 | `repair.py`, `answer.py`, `tests/test_repair.py` | `repair()`; the retry loop in `ask()`; two tests |
| 24 | `answer.py`, `tests/test_answer.py` | `summarise()`, `numbers_in()`, `check_numbers()`, `plain_sentence()`, `make_chart()`, `answer()`, `main()`; two tests |
| 25 | `mcp_server.py` | the two tools, their decorators and docstrings |

## What you still write yourself

- Task 7 (practice) has no starter file: its `practice/` folder is in the task folder, not in
  `datadesk/`, and the starter is copied in task 8.
- Every gold question and its SQL (`gold/questions.csv`, tasks 9 and 20), the 15 attacks
  (`attacks/questions.csv`, task 22), `gold/expected/` (written by your `make_expected.py`).
- Task 25's TaskPilot change: the second MCP `Client` and the routing in your own `taskpilot/main.py`.
- Your runs: `results/`, `evidence.md`, `AI_LOG.md`, and task 26's `README.md` and `EXPLAIN.md`.

## Two things to keep

- `ask(question)` is what `score.py` calls; `answer(question)` is what the MCP server calls. Keep both names.
- `get_order(invoice_no)` is the tool RefundDesk (P6) calls: keep its name and its JSON reply
  (an unknown invoice answers JSON too, with the order as `null`).
