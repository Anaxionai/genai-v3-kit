# DocAnswer live: the Guided add-on (P11)

You built DocAnswer Pro in P5. This fortnight it gets users, a cache, fallbacks and an evaluation gate,
then goes live on Cloud Run with monitoring, a load test and an incident drill. This folder is an
**add-on**: only the new files P11 needs, at their paths inside your `docanswer/`. It never replaces one
of your files. **It holds no solutions**: every query, check, threshold, test and the deploy commands stop
at a `TODO(task NN)` marker (Python: `raise NotImplementedError("TODO(task NN): ...")`; SQL, YAML,
JavaScript and Markdown: a `TODO(task NN)` comment or line).

## What is included

| File | Task | What it is |
|---|---|---|
| `auth.sql` | 7, 8, 19 | the four tables and the `history` columns, as TODO comments |
| `auth.py`, `add_user.py`, `tests/test_auth.py` | 7 | `ALGORITHM`, `TOKEN_MINUTES` and the argument parser are given; four test names |
| `config.py` | 8, 9, 10 | the seven price names (if you already have a `config.py`, add them to yours) |
| `cache.py`, `replay.py`, `evalset/traffic.example.csv`, `tests/test_cache.py` | 8 | `read_traffic()` is given; five test names |
| `batch_embed.py` | 9 | `read_chunks()` is given |
| `tests/test_fallback.py` | 10 | the fakes (`FakeCloud` by model name, `FakeLocal`, `StatusError`, `timeout_error()`); four test names |
| `eval_gate.py`, `.github/workflows/eval-gate.yml` | 11 | the paths, `--freeze` and `--retrieval`, `SEARCH_FILES`, `tested_target()` (the model and API address a run tests); a workflow outline that fails until you write its steps |
| `Dockerfile`, `.dockerignore`, `deploy/README.md` | 18 | the kit's `cloud/cloud-run.md` part 2 `Dockerfile` word for word; the `.dockerignore` (see below); the deploy notes' headings |
| `tracing.py`, `monitor/report.py`, `monitor/README.md` | 19 | the shape of RefundDesk's `tracing.py`; the report's functions and headings |
| `load/k6.js`, `load/questions.example.json` | 20 | the k6 script's outline; two example questions |
| `POSTMORTEM.md`, `deploy/cost.md` | 21 | the eight sections; the cost tables |
| `tests/test_live_starter.py` | | checks the add-on's set-up |

The `.dockerignore` is the kit's `cloud-run.md` part 2 list word for word: `**/.env` and `**/.venv/`
also keep a `.env` (your key) or a `.venv/` in any subfolder out of the image. Keep the `**/`.
pyjwt, pwdlib, psycopg and OpenTelemetry are imported inside the functions, so the tests pass first.

## Add it (task 7, after the copy-forward)

In Git Bash, in task 7's folder, after you have copied `docanswer/` forward and run `uv sync`:

```bash
cp -rn ~/genai-kit/starters/p11-docanswer-live/. docanswer/
cp ~/genai-kit/starters/p11-docanswer-live/STARTER.md docanswer/STARTER-p11.md
```

`-n` never overwrites a file you already have (a P2 or P5 `STARTER.md` stays, so this note comes in as
**`STARTER-p11.md`**). Copy the add-on once; from task 8 on, the files travel with your copy-forward.
Then `uv run python -m pytest -q`: your P5 tests pass as before, the add-on adds 11 passing set-up tests
and 13 skipped ones.

## Lines you add to your own files

| Task | File | Add |
|---|---|---|
| 7 | `pyproject.toml`, `.env`, `.env.example` | `uv add pyjwt "pwdlib[argon2]"`; `JWT_SECRET` |
| 7 | `api.py` | the lines below; `/ask`, `/ask/stream` and `/history` take `user: dict = Depends(current_user)`; the team filter is `[user["team"], "all"]`, never from the request; drop `username` from `AskRequest` |
| 7 | `tests/test_app.py` | your P2/P5 API tests now get 401: give them a signed-in user with `app.dependency_overrides[api.current_user] = lambda: {...}` and monkeypatch the function that saves to `history`; from task 8 on, monkeypatch `cache.get`, `cache.put` and `cache.index_version` too (no database in tests) |
| 7 | `static/index.html` | a sign-in form; read the stream with `fetch` (`EventSource` cannot send a header) |
| 8 | `.env`, `.env.example`, `api.py` | `CACHE_TTL_HOURS`; look in the cache before search with `cache_key(question, team, index_version(), os.environ["CHAT_MODEL"])`, `put` on a miss only when `cacheable(result)` (never a refusal), `cached` in the answer |
| 10 | `router.py`, `backoff.py` | copy `router.py` from your P9 task 23 folder and `is_retryable`, `call_with_backoff`, `cost_rupees` into `backoff.py`; add `class AllRoutesFailed(Exception)` to `router.py`; `uv add openai` (the local route's client); `timeout=MODEL_TIMEOUT_S` on the cloud calls, `timeout=LOCAL_TIMEOUT_S` on the local call; return and log the route with the model's name (`cloud:<model>`, `local:<model>`), not the setting's; price a `SMALL_MODEL` answer with `SMALL_PRICE_IN` and `SMALL_PRICE_OUT` from `config.py`, not `CHAT_MODEL`'s prices |
| 10 | `api.py` | pass `answer_async` a `model` wrapper that calls the router and keeps its route; `put` on a miss only when `cacheable(result, route)`: the route must be `cloud:` plus the `CHAT_MODEL` value, so a fallback answer is never cached (its key names `CHAT_MODEL`) |
| 10 | `.env`, `.env.example` | `MODEL_TIMEOUT_S=20`, `LOCAL_TIMEOUT_S=60`, `LOCAL_ENABLED=1`, `ROUTER_DAILY_BUDGET_INR`, `SMALL_MODEL`, `LOCAL_MODEL`, `OLLAMA_BASE_URL=http://127.0.0.1:11434/v1` |
| 10 | `answer.py` | `ask_model` returns `router.complete(system, prompt, None)[0]`; P2's `/ask` calls `answer_async`, so `ask_model_async` must go through the router too (`return await asyncio.to_thread(ask_model, ...)`); `timeout=MODEL_TIMEOUT_S` in `stream_model` |
| 11 | repository root | the same workflow as `.github/workflows/docanswer-eval-gate.yml` |
| 18 | `pyproject.toml` | `uv remove docling`, `uv add --group index docling`, then `[tool.uv]` `default-groups = ["dev", "index"]` (cloud-run.md part 2) |
| 19 | `pyproject.toml`, `.env` | `uv add arize-phoenix-otel`; `PHOENIX_COLLECTOR_ENDPOINT` locally only |
| 19 | `api.py` | `trace_id` in each answer, the five `history` columns (`route` names the model, or `cache`), one JSON log line, `POST /feedback` |
| 20 | `load/questions.json` | 20 questions, the form of `questions.example.json` |

The `api.py` lines for task 7 (outline, as FastAPI's security tutorial):

```python
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")


@app.post("/token")
def token(form: OAuth2PasswordRequestForm = Depends()) -> dict:
    # TODO(task 7): check the password; {"access_token": ..., "token_type": "bearer"} or 401
    raise NotImplementedError


def current_user(token: str = Depends(oauth2_scheme)) -> dict:
    # TODO(task 7): read_token(); 401 on jwt.InvalidTokenError; return username and team
    raise NotImplementedError
```

## Run k6 (task 20)

k6 reads `questions.json` from its own folder, so mount `load/` into the container (from `docanswer/`):

```bash
MSYS_NO_PATHCONV=1 docker run --rm -v "$(pwd -W)/load:/load" -w /load \
  -e BASE_URL=http://host.docker.internal:8000 -e DA_USER=<user> -e DA_PASS=<password> \
  grafana/k6:<tag in VERSIONS.md> run --vus 5 --duration 30s k6.js
```

This is the brief's command (task 20 step 4). The `run - < load/k6.js` form found in k6's docs sends
only the script, so `open("./questions.json")` fails.

## Your TODOs

`grep -rn "TODO(task" .` lists them all. Remove a test's `@pytest.mark.skip` line when you write it.

| Task | File | What you write |
|---|---|---|
| 7 | `auth.sql`, `auth.py`, `add_user.py`, `tests/test_auth.py` | two tables; four functions; `add_user()`, `main()`; four tests (and `api.py`, above) |
| 8 | `auth.sql`, `config.py`, `cache.py`, `replay.py`, `tests/test_cache.py` | `answer_cache`; three prices; six functions; `replay()`, `write_report()`; five tests |
| 9 | `config.py`, `batch_embed.py` | two prices; six functions and `main()` |
| 10 | `config.py`, `cache.py`, `tests/test_fallback.py` | two prices; the route check in `cacheable()`; four tests (the router is your P9 code) |
| 11 | `eval_gate.py`, `.github/workflows/eval-gate.yml` | `MARGIN`, `FLOOR`, `HIT_MARGIN`, `freeze()`, `answer_case()`, `search_hash()`, `retrieval_check()`, `retrieval_ok()`, `run_gate()`, `write_report()`, `main()`; the trigger, env and steps |
| 18 | `deploy/README.md` | every command you ran (the `Dockerfile` is the kit's) |
| 19 | `auth.sql`, `tracing.py`, `monitor/report.py`, `monitor/README.md`, `deploy/README.md` | the columns and `feedback`; three functions; five functions; three sections; part 7 |
| 20 | `load/k6.js` | the thresholds, `setup()`, the default function |
| 21 | `POSTMORTEM.md`, `deploy/cost.md` | the eight sections; the tables and the billing report |

Task 17 (account, budget, secrets) runs `gcloud` commands only: its evidence is pasted into `evidence.md`,
so it has no TODO. Task 22 (README `## Live`, `EXPLAIN.md`) has no code either.

## Before you deploy

Cloud SQL is billed from creation to deletion, about ₹1.44 an hour, stopped or not (the kit's
`cloud/README.md`): do tasks 18 to 21 in one week and delete everything in task 21.
