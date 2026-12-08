# TicketSort Guided starter (P1)

This folder is the start of your `ticketsort/` product for P1 (module 3). It gives you the
set-up: the uv project, the file layout, the settings file, the `Ticket` record, the function
names and the test set-up. It holds **no answers**. Every function a task asks you to write
stops with `NotImplementedError("TODO(task NN): ...")`, and its docstring says what it must do.
The tasks, the checks and the 90% bar are the same as for everyone.

## What is included

| File | What it is |
|---|---|
| `pyproject.toml`, `uv.lock`, `.python-version` | A uv project for Python 3.12 with `google-genai`, `pydantic`, `python-dotenv`, and `pytest` and `ruff` for development |
| `.env.example` | `GEMINI_API_KEY=` and `CHAT_MODEL=`, with nothing after `=` |
| `.gitignore` | The product list: `.env`, `.venv/`, caches, `data/`, `cache/`, `chroma/`, `models/`, `*.gguf`, `*.safetensors`. `results/` **is** committed: it is your evidence |
| `config.py` | `BASE_DIR`, `DATA_DIR`, `RESULTS_DIR`, `PROMPTS_DIR`, `MODEL` from `.env`, `RPM`, `PROMPT_VERSION` |
| `load.py` | The `Ticket` dataclass (seven `str` fields), `load_tickets(path)`, `summary(tickets)` |
| `labels.py` | `CATEGORIES`, `URGENCIES` and an empty `TicketLabel` |
| `label.py` | `label_ticket`, `label_all`, `is_retryable`, `call_with_backoff`, `cost_rupees`, `label_ticket_local`; the CSV paths and columns |
| `prompts/v1.txt` | A placeholder: you replace it with your own system instruction |
| `check_validation.py`, `cost_report.py`, `evaluate.py`, `judge.py`, `baseline.py` | The scripts tasks 13, 15, 22, 24 and 27 ask for, as stubs |
| `tests/` | `conftest.py` (the fake client, as stubs) and tests. Tests for code you have not written yet are skipped |

No data is included. You make your own 200 tickets in task 6.

## Copy it in (task 6, instead of steps 1 and 2)

In Git Bash, in task 6's folder:

```bash
cp -r ~/genai-kit/starters/p01-ticketsort/. ticketsort/
cd ticketsort
uv sync
uv run python -m pytest -q
```

`uv sync` installs what step 1's `uv add` would, and the starter's `.gitignore` is step 2's.
The tests end with `12 passed, 21 skipped`. Then carry on with task 6 from step 3 (make
`data/tickets.csv`). Steps 4 (the three folders in `config.py`) and 5 (the `Ticket` dataclass)
are given; read them, then write steps 6 to 8. Step 10's `.env.example` is here: copy your
`.env` into `ticketsort/` and check `git status` lists neither `.env` nor `data/`.

Copy the starter **once**. From task 12 on, copy your own `ticketsort/` forward as the briefs
say. Never copy the starter on top of your work.

## How to run it

| Command | What it does | Works after |
|---|---|---|
| `uv run load.py` | Prints the summary of your tickets | Task 6 |
| `uv run label.py` | Labels the tickets into `results/labels_<version>.csv` | Task 12 |
| `uv run check_validation.py` | Shows bad answers rejected | Task 13 |
| `uv run cost_report.py` | Prints the cost report from `results/cost_log.csv` | Task 15 |
| `uv run evaluate.py results/labels_v1.csv` | Writes `results/eval_v1.md` | Task 22 |
| `uv run judge.py` | Scores 30 summaries with the judge model | Task 24 |
| `uv run baseline.py` | Trains the TF-IDF baseline and writes `results/baseline.md` | Task 27 |
| `uv run python -m pytest -q` | Runs the tests, never the real model | Always |

Before a TODO is done, its command stops with `NotImplementedError` and the task number.

## Every TODO

Search them with `grep -rn "TODO(task" .`

| Task | File | What you write |
|---|---|---|
| 6 | `load.py` | `load_tickets`, `summary`, `main` (the summary, the shortest and the longest tickets) |
| 6 | `tests/test_load.py` | Remove the skips when your code is written |
| 12 | `labels.py` | The three fields of `TicketLabel`, with `Literal` choices and descriptions |
| 12 | `config.py` | `RPM`: your own limit |
| 12 | `prompts/v1.txt` | Your system instruction |
| 12 | `label.py` | `label_ticket` (the call with the schema), `label_all` (CSV and pause), `main` |
| 12, 13 | `tests/test_labels.py` | Remove the skips when your code is written |
| 13 | `labels.py` | `max_length` on `summary` |
| 13 | `label.py` | Retries after a `ValidationError`, `failed.csv`, the three counts |
| 13 | `check_validation.py` | Three bad answers and their errors |
| 14 | `label.py` | `is_retryable`, `call_with_backoff`, the resume file in `label_all`, the client with the SDK's retries off |
| 15 | `config.py` | `PRICE_IN`, `PRICE_OUT`, `USD_TO_INR`, with the date |
| 15 | `label.py` | `cost_rupees` and a cost log row after every call |
| 15 | `cost_report.py` | `main`: the report |
| 22 | `evaluate.py` | The score's definition, `load_predictions`, `score`, `confusion`, `to_markdown`, `precision_recall`, `main` |
| 22 | `tests/test_evaluate.py` | Remove the skips when your code is written |
| 23 | `config.py` | `PROMPT_VERSION`: your best version |
| 24 | `config.py` | `JUDGE_MODEL` |
| 24 | `judge.py` | `JudgeScores`, `pick_sample`, `judge_summary`, `agreement`, `main` |
| 25 | `tests/conftest.py` | `fake_answer`, `FakeClient`, `FakeRateLimit` and a 400 error, the `fake_client` fixture |
| 25 | `tests/test_label.py` | The seven tests (their names and docstrings are there) |
| 26 | `config.py` | `LOCAL_MODEL` |
| 26 | `label.py` | `label_ticket_local` (run `uv add ollama` first) |
| 27 | `baseline.py` | `split`, `train_pipeline`, `write_labels`, `main` (run `uv add scikit-learn` first) |
| 27 | `tests/test_baseline.py` | Remove the skip when `split` is written |

Task 23 writes no new function, so its only TODO is `PROMPT_VERSION`: the task is new prompt
files, `PROMPTS.md` and evaluation runs. Task 28 is writing (`README.md` and `EXPLAIN.md`), so
it has no TODO: this file is `STARTER.md` so that the product's `README.md` stays yours.

## What you still write yourself

- All the logic above, and every prompt in `prompts/`.
- `data/tickets.csv` (made by the kit's generator, never edited by hand) and `.env`.
- Everything in `results/`: labels, `failed.csv`, `cost_log.csv`, evaluations, scores, the baseline.
- `PROMPTS.md`, `RUBRIC.md`, `COMPARE.md`, `README.md`, `EXPLAIN.md`, and each task's
  `evidence.md` and `AI_LOG.md` in the task folder.
- `JUDGE_MODEL=` (task 24) and `LOCAL_MODEL=` (task 26) in `.env.example`.

## Notes

- `config.py` reads `CHAT_MODEL` with `os.environ.get(...)`, so the tests run without a
  `.env`. The brief's `os.environ["CHAT_MODEL"]` is fine too once your `.env` is in place.
- `pyproject.toml` sets `pythonpath = ["."]` for pytest, so the tests can import `label.py` and
  the rest; run them with `uv run python -m pytest -q`.
- `ollama` (task 26) and `scikit-learn` (task 27) are not in `pyproject.toml`: the briefs add
  them with `uv add`. `ruff` is there so `uv run ruff check` works; P2 teaches it.
- You may change any name or signature if your code still does what the task asks. Keep the
  client as an argument of `label_ticket` and `label_all`: the tests in task 25 need that.
