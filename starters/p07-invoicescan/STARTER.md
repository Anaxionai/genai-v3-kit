# InvoiceScan Guided starter (P7)

This folder is the start of your `invoicescan/` project for P7 (module 9). It gives you the set-up: the uv
project, the file layout, the settings, the function names with their docstrings, a ready fake client and the
test set-up. It holds **no answers**: every function a task asks you to write stops with
`NotImplementedError("TODO(task NN): ...")`, and its docstring says what it must do. The tasks, the checks and
the 95% bar are the same as for everyone.

## What is included

| File | What it is |
|---|---|
| `pyproject.toml`, `uv.lock`, `.python-version` | A uv project for Python 3.12 with `google-genai`, `pydantic` and `python-dotenv` (task 7, step 1), and `pytest` (step 2) and `ruff` in the `dev` group |
| `.env.example` | `GEMINI_API_KEY`, `VISION_MODEL`, `INVOICES_DIR`, `LOCAL_MODEL`, with nothing after `=` |
| `.gitignore` | Keeps `.env`, `.venv/`, caches, `data/` and model files out of Git. `results/` **is** committed |
| `config.py` | `INVOICES_DIR`, `TRUTH_PATH`, `RESULTS_DIR`, `VISION_MODEL` from `.env` |
| `schema.py` | Empty `LineItem` and `Invoice` with the field names in their docstrings |
| `extract.py` | `invoice_path` (ready), `part_for`, `extract_invoice`, `main` |
| `prompts/extract_v1.txt` | A placeholder line: you replace it with your instruction |
| `backoff.py`, `run_all.py`, `score_fields.py` | Task 8: `is_retryable`, `call_with_backoff`, `load_truth` (ready), `run_all`, `FIELDS`, `same`, `score` |
| `crosscheck.py`, `review_queue.py` | Tasks 9 and 10: the checks, `TOLERANCE`, `signals`, `route`, `measure`, the two halves of the ids |
| `pages.py`, `review_app.py` | Task 11: `page_images`, `show`, `save_review`, `build_app`; `main()` already launches on `127.0.0.1:7860` |
| `ocr_route.py` | Task 12: `page_text`, `ocr_text`, `extract_local`, the ten ids |
| `tests/` | `conftest.py` (a ready fake client and the fixtures), `fixtures/invoice.json` (one hand-made answer), `test_starter.py` and one test file per task. Tests for code you have not written yet are skipped |

No invoice is included. You make your own 100 in task 7 with the kit's `make_invoices.py`.

## Copy it in (task 7, instead of step 1)

In Git Bash, in task 7's folder:

```bash
mkdir -p invoicescan
cp -r ~/genai-kit/starters/p07-invoicescan/. invoicescan/
cd invoicescan
uv sync
uv run python -m pytest -q
```

`uv sync` installs what step 1's `uv add` would. The tests end with `11 passed, 17 skipped`. Step 2 is done
too (`pythonpath`, `.gitignore`). Make your invoices with the command under "Before you start", copy
`.env.example` to `.env` and fill it in (values in the kit's `models.md`), then carry on from step 3.
`git status` must not list `.env`.

Later tasks add libraries with `uv add`, as their briefs say: `gradio pypdfium2` in task 11 and
`rapidocr onnxruntime ollama` in task 12 (versions in the kit's `VERSIONS.md`). Until then their tests are
skipped and those three files do not import the libraries.

## How to run it

| Command | What it does | Works after |
|---|---|---|
| `uv run --env-file .env python extract.py inv-001` | Reads one invoice (an id or a file path) | Task 7 |
| `uv run --env-file .env python run_all.py` | Reads all 100 into `results/extracted.json`, resumable | Task 8 |
| `uv run python score_fields.py` | Writes `results/field_scores.md` and `field_errors.csv` | Task 8 |
| `uv run python crosscheck.py` | Writes `results/crosscheck.md` | Task 9 |
| `uv run python review_queue.py` | Writes `results/review_queue.json` and `auto_accept.md` | Task 10 |
| `uv run python review_app.py` | The review screen on http://localhost:7860 | Task 11 |
| `uv run --env-file .env python ocr_route.py` | The local route on every tenth invoice | Task 12 |
| `uv run python -m pytest -q` and `uv run ruff check` | Tests (never the real model) and lint | Always |

## Every TODO

Search them with `grep -rn "TODO(task" .`

| Task | File | What you write |
|---|---|---|
| 7 | `schema.py` | The fields of `LineItem` and `Invoice`, with types, `None` defaults and descriptions |
| 7 | `prompts/extract_v1.txt` | Your system instruction |
| 7 | `extract.py` | `part_for`, `extract_invoice`, `main` |
| 7 | `tests/test_extract.py` | Three tests with the fake client; remove the skips |
| 8 | `backoff.py` | `is_retryable`, `call_with_backoff` (copied from your TicketSort) |
| 8 | `run_all.py` | `run_all` (backoff, one retry, the resume file, the log), `main` |
| 8 | `score_fields.py` | `same`, `score`, `write_reports`, `main` |
| 8 | `tests/test_score.py` | Three tests; remove the skips |
| 9 | `crosscheck.py` | `TAX_RATES`, `check_sums`, `check_tax`, `check_dates`, `check_codes`, `check_invoice`, `main` |
| 9 | `tests/test_crosscheck.py` | Three tests, plus one per real edge case from the chat AI |
| 10 | `review_queue.py` | `signals`, `route`, `measure`, `main` |
| 10 | `tests/test_review_queue.py` | Four tests; remove the skips |
| 11 | `pages.py` | `page_images` |
| 11 | `review_app.py` | `show`, `save_review`, `build_app` (the screen's layout and wiring) |
| 11 | `tests/test_review_app.py` | One test with a `tmp_path` file |
| 12 | `config.py` | `LOCAL_MODEL`, `VISION_MODEL`'s prices and `USD_TO_INR`, with the date read |
| 12 | `ocr_route.py` | `page_text`, `ocr_text`, `extract_local`, `main` |

Task 13 (the wrap-up) writes no new functions.

## What you still write yourself

- All the logic above, the prompt, and the tests' bodies.
- `.env` (never committed) and your 100 invoices in `INVOICES_DIR` (never committed).
- Everything in `results/`, and `evidence.md`, `AI_LOG.md` and the wrap-up's files in the task folders.

## Notes

- `config.py` reads `INVOICES_DIR` and `VISION_MODEL` with `os.environ.get(...)`, so the tests run without a
  `.env`. The brief's `os.environ["..."]` is fine too once your `.env` is in place.
- The fake client in `tests/conftest.py` records every call's keyword arguments in `client.calls`, so a test
  can check `store=False` and the schema.
- Pass the client into `extract_invoice` and `run_all`; create the real one inside `main()`.
- You may change any name or signature if your code still does what the task asks.
