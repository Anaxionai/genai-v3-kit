# DocAnswer Guided starter (P2)

This folder is the start of your `docanswer/` product for P2 (module 4). It gives you the
set-up: the uv project, the file layout, the function names and signatures, the Chroma
plumbing and empty tests. **It holds no solutions.** Every function a task asks you to write
stops with `raise NotImplementedError("TODO(task NN): ...")`, and its docstring says what it
takes, what it returns and which edge cases the task checks.

## What is included

| File | What it is |
|---|---|
| `pyproject.toml`, `uv.lock`, `.python-version` | A uv project for Python 3.12 with `google-genai`, `chromadb`, `fastapi[standard]`, `pydantic`, `python-dotenv`, and `pytest` and `ruff` for development |
| `.env.example` | The setting names, with no values and no key |
| `.gitignore` | The product list: `.env`, `.venv/`, caches, `data/`, `cache/`, `chroma/`, `models/`, `*.gguf`, `*.safetensors` |
| `load.py`, `chunk.py`, `index.py`, `search.py`, `answer.py` | The pipeline: load, chunk, embed, search, answer, stream |
| `check_refusals.py`, `check_injection.py` | The refusal check and the planted-instruction check |
| `evaluate.py`, `faithfulness.py` | Measuring search and answers |
| `api.py`, `static/index.html` | The async web API, the streaming route and the question page |
| `.github/workflows/checks.yml` | The CI workflow, as a commented stub |
| `tests/` | `conftest.py` (given helpers), one test file per module, every test skipped until you write it, and `test_starter.py` |

Given, so you do not write them: `collection_name()`, `get_collection()` (Chroma in
`CHROMA_DIR`, cosine) and `main()` with `--limit`, `--concurrency` and `--collection` in
`index.py`; the Chroma plumbing of `GeminiEmbedding`; `read_questions()` in `evaluate.py`;
the exact `REFUSAL` sentence; `tests/conftest.py` (`FakeRateLimit` and `passage()`); and
`tests/test_starter.py`, which checks the set-up and makes no API call.

## Copy it in (task 8, step 1)

In Git Bash, in task 8's folder, before a `docanswer/` folder exists (the brief's Guided command):

```bash
cp -r ~/genai-kit/starters/p02-docanswer docanswer
cd docanswer && uv python pin 3.12
uv sync
uv run python -m pytest -q
```

You should see `14 passed, 20 skipped`. Then go on with step 2: put `HANDBOOK_DIR` in `.env`
and `.env.example`, and check `git check-ignore -v .env` prints a line (the starter's
`.gitignore` is step 3's). `pytest` and `pythonpath` are set already. Copy the starter
**once**; from task 9 on, copy your own `docanswer/` forward as the briefs say.

Some brief steps are already done here, and running them again changes nothing:
`uv add --dev pytest` (task 8), `uv add google-genai chromadb` (task 10),
`uv add --dev ruff` (task 14) and `uv add "fastapi[standard]"` (task 24). `deepeval` is
**not** included: add it in task 23, step 1.

## Run it

Fill `.env` from `.env.example` with your key and the values in the kit's `models.md`, then,
inside `docanswer/`: `uv run --env-file .env python load.py` (and `chunk.py`, `index.py`,
`search.py`, `answer.py "<question>"`, `evaluate.py`, `faithfulness.py`), and
`uv run --env-file .env fastapi dev api.py` for the API and the page. Never commit `.env`.

## Your TODOs

`grep -rn "TODO(task" .` lists them all.

| Task | File | What you write |
|---|---|---|
| 8 | `load.py`, `tests/test_load.py` | `read_document()`, `load_documents()`, `main()`; the field test and the no-title test |
| 9 | `chunk.py`, `tests/test_chunk.py` | `split_text()`, `split_sections()`, `chunk_documents()`, `main()`; the five chunking tests |
| 10 | `index.py` | `PAUSE`, `embed_texts()`, `embed_texts_async()`, `GeminiEmbedding.__call__()` and `embed_query()`, `build_index()` |
| 10 | `search.py` | `top_passages()`, `main()` with your ten questions |
| 11 | `answer.py`, `tests/test_answer.py` | `SYSTEM_RULE`, `build_prompt()`, `ask_model()`, `parse_citations()`, `answer()`, `main()`; two tests |
| 12 | `answer.py`, `check_refusals.py`, `tests/test_answer.py` | `MAX_DISTANCE`, the refusal rule and the refusals in `answer()`; the refusal check; two tests |
| 14 | `pyproject.toml`, `.github/workflows/checks.yml` | The `[tool.ruff.lint]` block; the workflow (and its root copy, `docanswer-checks.yml`) |
| 22 | `evaluate.py`, `tests/test_evaluate.py` | `hit_rate()`, `main()`; the `hit_rate()` test |
| 23 | `faithfulness.py` | `answer_all()`, `score_all()`, `summarise()`, `main()` |
| 24 | `answer.py` | `finish()`, `ask_model_async()`, `answer_async()` |
| 24 | `api.py`, `tests/test_app.py` | `app`, `AskRequest`, `Source`, `AskResponse`, `health()`, `ask()`; the four route tests |
| 25 | `answer.py` | `stream_model()`, `stream_answer()` |
| 25 | `api.py`, `static/index.html`, `tests/test_stream.py` | `ask_stream()` and the `app.mount(...)` line; the page; two stream tests |
| 26 | `answer.py`, `check_injection.py`, `tests/test_answer.py` | `BLOCKED_PHRASES`, `check_output()`, the passage tags, the data rule, the stream stop; the check; two tests |

## What you still write yourself

- Every body and test above. Remove a test's `@pytest.mark.skip` line when you write it.
- `evalset/refusals.csv` (task 12) and `evalset/questions.csv` (task 22): the questions are
  the task, so the starter has none.
- Files your runs make: `sources.csv`, `data/chunks.json` and `results/`. The index lives in
  `CHROMA_DIR`, outside your task folders.
- `README.md`, `EXPLAIN.md` and `docs/` (task 27, which writes no code, so it has no TODO:
  this file is `STARTER.md` so that the product's `README.md` stays yours), and each task's
  `evidence.md`, `checks-notes.md` and `AI_LOG.md` in the task folder.

## Notes

- The code is already `ruff format`-ted, so your CI (task 14) starts green on the starter.
- `stream_model()`, `stream_answer()` and `ask_stream()` end with a `yield` after the
  `raise`: it makes them async generators. Delete it with the `raise` line.
- `embed_texts_async()` takes a fourth argument, `concurrency`, for the pause
  `PAUSE * concurrency`; `build_index()` passes it.
- TaskPilot (P3) imports `top_passages` from `search.py`: keep its name and signature.
