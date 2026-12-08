# DocAnswer Pro: the Guided add-on (P5)

You built DocAnswer on Chroma in P2. This week it moves into PostgreSQL with pgvector, gains keyword
search, re-ranking and a team filter, and re-indexes only what changed. This folder is an **add-on**:
only the new files P5 needs, at their paths inside your `docanswer/`. It never replaces one of your
files. **It holds no solutions**: every search, query, test and the leak check stops at a
`TODO(task NN)` marker (Python: `raise NotImplementedError("TODO(task NN): ...")`, SQL: a comment).

## What is included

| File | Task | What it is |
|---|---|---|
| `parse_pdf.py`, `tests/test_parse_pdf.py` | 7 | PDF to sections; `make_converter()` (OCR off) is given |
| `schema.sql`, `pg.py`, `index_pg.py`, `search_pg.py`, `eval_search.py`, `tests/test_index_pg.py` | 8 | the index; `connect()`, `read_questions()` and `hits()` are given |
| `tests/test_search_pg.py` | 9 | `keyword_search()`, `fuse()`, `hybrid_search()` are stubs in `search_pg.py` |
| `rerank.py`, `tests/test_rerank.py` | 10 | `load_model()` is given (`@functools.cache`, lazy import) |
| `acl.py`, `leak_test.py`, `evalset/leak.example.csv`, `tests/test_acl.py` | 11 | `ALL_TEAMS` and the report writer are given |
| `reindex.py`, `tests/test_reindex.py` | 12 | `file_sha256()` is given |
| `tests/test_pro_starter.py` | | checks the add-on's set-up |

docling, psycopg, pgvector and sentence-transformers are imported **inside** the functions that need
them, so the tests run before you have added every library.

## Add it (task 7, after the copy-forward)

In Git Bash, in task 7's folder, after you have copied `docanswer/` forward and run `uv sync`:

```bash
cp -rn ~/genai-kit/starters/p05-docanswer-pro/. docanswer/
```

`-n` never overwrites a file you already have (so a P2 `STARTER.md` stays; read this one in
`~/genai-kit/starters/p05-docanswer-pro/`). Then go on with task 7's step 1. Copy the add-on
once: from task 8 on, the files travel with your copy-forward.

## Run it

```bash
cd docanswer
uv run python -m pytest -q
```

Your own P2 tests pass as before; the add-on adds 10 passing set-up tests and 15 skipped ones.

## Lines you add to your own files

| Task | File | Add |
|---|---|---|
| 7 | `.env`, `.env.example` | `PDF_DIR`, `PARSED_DIR` (step 3) |
| 7 | `pyproject.toml` | the "CPU-only PyTorch" lines from the kit's `VERSIONS.md` (the `[[tool.uv.index]]` block and `[tool.uv.sources]` for `torch` and `torchvision`), **then** `uv add torch torchvision docling` (step 1) |
| 8 | `.env`, `.env.example` | `DATABASE_URL` for the `docanswer` database |
| 8 | `pyproject.toml` | `uv add "psycopg[binary]" pgvector` (step 1) |
| 10 | `pyproject.toml` | `uv add sentence-transformers` (step 1): it uses the CPU-only `torch` from task 7 |
| 10 | `.env`, `.env.example` | `RERANK_MODEL` (value in the kit's `models.md`) |
| 11 | `api.py` | `username: str` in `AskRequest`; in `/ask`, `teams = allowed_teams(body.username)` (403 on `PermissionError`) and `search=functools.partial(search, teams=teams)` in the answer call. **TODO(task 11)** |
| 11 | `api.py` | your stream route (`GET /ask/stream`, if you have one) searches too: give it a `username` query parameter and pass the same `partial` to `stream_answer()`, or it still answers from every team |
| 11 | `tests/test_app.py` | add `"username"` to each `/ask` request, let your fake answer take `**kwargs` (it now gets `search=`), and add a 403 test |
| 11 | `answer.py` | only if your refusal reads `passages[0]["distance"]`: read `min(p["distance"] for p in passages)` |

## Your TODOs

`grep -rn "TODO(task" .` lists them all. Remove a test's `@pytest.mark.skip` line when you write it.

| Task | File | What you write |
|---|---|---|
| 7 | `parse_pdf.py`, `tests/test_parse_pdf.py` | `group_sections()`, `parse_pdf()`, `main()`; three tests |
| 8 | `schema.sql` | `documents`, `chunks`, the team index and the HNSW index |
| 8 | `index_pg.py`, `tests/test_index_pg.py` | `make_chunks()`, `index_all()`, `main()`; three tests |
| 8 | `search_pg.py`, `eval_search.py` | `vector_search()`, `search()` (vector mode); `main()` |
| 9 | `schema.sql`, `search_pg.py`, `tests/test_search_pg.py` | the `tsv` column and GIN index; `keyword_search()`, `fuse()`, `hybrid_search()`, the two modes; two tests |
| 10 | `rerank.py`, `search_pg.py`, `tests/test_rerank.py` | `rerank()`, `main()`; mode `"rerank"` as the default; two tests |
| 11 | `acl.py`, `search_pg.py`, `eval_search.py`, `rerank.py` | `allowed_teams()`; `teams` in every query and in `search()`; `teams=ALL_TEAMS` |
| 11 | `leak_test.py`, `tests/test_acl.py` | `check()`, `filter_after()`, `main()`; three tests |
| 12 | `reindex.py`, `tests/test_reindex.py` | `plan()`, `skip_unmapped()`, `reindex()`, the `__main__` block; three tests |

## What you still write yourself

- `evalset/leak.csv`: your 10 questions (`leak.example.csv` shows the header and one row; the
  kit's `data/handbook/README.md` lists more). Copy `teams.csv` and `users.csv` from the kit (tasks 8, 11).
- Your runs and evidence: `results/parse_report.md`, `results/search-<mode>.csv`, `results/rerank.md`,
  `results/leak_test.md`, `evidence.md`, `AI_LOG.md`, and task 13's README sections and `EXPLAIN.md`.
- Task 13 writes no code, so it has no TODO.

## Keep these names

RefundDesk (P6) and DocAnswer live (P11) call `search(question, k=3, *, teams, mode="rerank",
query_vec=None)` from `search_pg.py`, and each passage keeps P2's keys (`chunk_id`, `doc_id`,
`title`, `section`, `text`, `distance`) plus `page`, `team`, `found_by` and `rerank_score`.
