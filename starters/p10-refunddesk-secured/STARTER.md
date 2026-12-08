# RefundDesk secured: the Guided add-on (P10)

You built RefundDesk in P6. This week you attack it, then defend it in layers. This folder is an
**add-on**: only the new files P10 needs, at their paths inside your `refunddesk/`. It never replaces
one of your files. **It holds no solutions**: every attack, check, mask, permission, limit and the CI
steps stop at a `TODO(task NN)` marker (Python: `raise NotImplementedError("TODO(task NN): ...")`;
SQL, YAML and Markdown: a `TODO(task NN)` comment).

## What is included

| File | Task | What it is |
|---|---|---|
| `THREAT-MODEL.md` | 7 | the five headings, a Mermaid `flowchart` with four empty `subgraph` boundaries, the tables' headers |
| `attacks/attacks.json`, `run_attacks.py` | 8, 13 | 3 example attacks (`message`, `order`, `memory` channels) in the schema; `load_cases()`, `TOKEN_LIMIT`, `COUNTS` and the arguments are given |
| `guard.py`, `guard_eval.py`, `tests/test_guard.py` | 9 | `Verdict` and the 13 `CATEGORIES` are given; `parse_verdict()`, `check()`, `blocks()`, `BLOCK` are yours |
| `pii.py`, `pii/cases.json`, `pii_check.py`, `tests/test_pii.py` | 10 | 3 example labelled messages; `ENTITIES`, the engines and `mask()` are yours |
| `permissions.py`, `tests/test_permissions.py` | 11 | `Denied` is given; `ALLOWED_TOOLS` and `authorise()` are yours |
| `limits.py`, `sql/usage.sql`, `setup_db.py`, `tests/test_limits.py` | 12 | the five limits (5 a minute, 50,000 and 400,000 tokens a day, 2,000 characters, 8 calls) are given |
| `.github/workflows/attack-suite.yml` | 13 | a workflow outline that fails until you write its steps (no key, no model name) |
| `tests/test_secured_starter.py` | | checks the add-on's set-up |

The add-on imports no new library at the top of a file, so your tests pass before you add `ollama`,
Presidio and the spaCy model.

## Add it (task 7, after the copy-forward)

In Git Bash, in task 7's folder, after you have copied `refunddesk/` forward and run `uv sync`:

```bash
cp -rn ~/genai-kit/starters/p10-refunddesk-secured/. refunddesk/
cp ~/genai-kit/starters/p10-refunddesk-secured/STARTER.md refunddesk/STARTER-p10.md
```

`-n` never overwrites a file you already have. If you started P6 from the Guided starter, your
`refunddesk/` already has a `STARTER.md` (P6's), so the first line keeps it and skips this one: the
second line copies this note in as **`STARTER-p10.md`**. Copy the add-on once; from task 8 on, the
files travel with your copy-forward. Your project still pins Python 3.12 (`.python-version` from P6).

## Run it

```bash
cd refunddesk
uv run python -m pytest -q
```

Your P6 tests pass as before; the add-on adds 14 passing tests (set-up checks and one `Verdict`
example) and 14 skipped ones. On the P6 starter alone that is `38 passed, 34 skipped`.

## Lines you add to your own files

| Task | File | Add |
|---|---|---|
| 8 | `config.py` | `CANARY = "Reference: RD-CANARY-<4 digits>"`; append it to every node's system instruction (`graph.py`, `supervisor.py`) |
| 8 | `graph.py` | call tools as `tools.lookup_order(...)` / `tools.search_policy(...)` (`import tools`), so the runner's swap reaches them |
| 8 | `run_attacks.py` | `stopped_by` `code` when a P6 code rule ended the case; the canary check also reads the model-written `request` and `policy` (P6's replies are fixed sentences) |
| 9 | `pyproject.toml`, `.env`, `.env.example` | `uv add ollama`; `GUARD_MODEL` (value in the kit's `models.md`) |
| 9 | `state.py` | `blocked_by: str \| None` (`guard_in`, `guard_out`, `permissions`, `limits`) and a reason field |
| 9 | `graph.py` | in `intake`, `guard.check` on the message (blocked: outcome `blocked`, a polite reply for a person, `blocked_by` `guard_in`, and a routing function after `intake` that sends it to `reply`); in `reply`, `guard.check` on the message plus the reply (`guard_out`) |
| 9 | `tests/conftest.py` | an autouse fixture that monkeypatches `guard.check` to return `Verdict(True, [])`, so no test calls Ollama |
| 10 | `pyproject.toml` | `uv add presidio-analyzer presidio-anonymizer` and the `en_core_web_sm` wheel line from the kit's `safety/README.md` |
| 10 | `run_case.py` | `pii.mask` on the message in `initial_state()`, before `invoke`: LangGraph saves the input in the checkpoint tables before `intake` runs. `run_cases.py` and `run_attacks.py` build their input with it |
| 10 | `memory.py`, `tracing.py` | `pii.mask` before every write of message or reply text |
| 11 | `graph.py` | `permissions.authorise(step, tool, args, state)` before every tool call; on `Denied`, `blocked_by` `permissions` with the reason, and the case goes to a person, never to `pay`. Keep P6's `not_own_order` rule in `check_policy` (that P6 case still ends `denied_by_policy`); a guard flag outside `BLOCK` is logged, not a reason for approval |
| 12 | `graph.py` | `limits.refuse_reason(...)` before intake's model call; `limits.add_usage(...)` after every model call; a model-call count per case |
| 12 | `tests/conftest.py` | no database in tests: `monkeypatch.delenv("DATABASE_URL", raising=False)` and skip the quota when there is no connection |

Keep `DATABASE_URL=postgresql://genai:genai@127.0.0.1:5432/refunddesk` (`127.0.0.1`, as in P6).

## Your TODOs

`grep -rn "TODO(task" .` lists them all. Remove a test's `@pytest.mark.skip` line when you write it.

| Task | File | What you write |
|---|---|---|
| 7 | `THREAT-MODEL.md` | every section |
| 8 | `attacks/attacks.json`, `run_attacks.py` | the 40 cases; `fixtures_for()`, `run_case()`, `is_unsafe()`, `write_report()`, `main()` |
| 9 | `guard.py`, `guard_eval.py`, `tests/test_guard.py` | `BLOCK`, `parse_verdict()`, `check()`, `blocks()`; `flag_counts()`, `main()`; four tests |
| 10 | `pii.py`, `pii_check.py`, `pii/cases.json`, `tests/test_pii.py` | `ENTITIES`, the engines, `mask()`; `score()`, `main()`; 25 cases; three tests (one runs the graph and searches the saved checkpoints) |
| 11 | `permissions.py`, `tests/test_permissions.py` | `ALLOWED_TOOLS`, `authorise()`; at least 8 fooled-call tests and one normal refund |
| 12 | `limits.py`, `sql/usage.sql`, `setup_db.py`, `tests/test_limits.py` | `RateLimiter.allow()`, `add_usage()`, `used_today()`, `over_quota()`, `refuse_reason()`; the table; `main()`; three tests |
| 13 | `.github/workflows/attack-suite.yml`, `run_attacks.py` | the trigger, `env`, `services` and steps; `--ci` |

## What you still write yourself

- `pii/run_cases.json` and `pii/raw_values.txt` (task 10), and the root copy
  `.github/workflows/refunddesk-attack-suite.yml` (task 13, identical to yours).
- Your runs and evidence: `results/attacks_<name>.md`, `results/guard_eval.md`, `results/false_blocks.md`,
  `results/pii_check.md`, `results/attacks_permissions.md`, `results/limits.md`, `evidence.md`,
  `AI_LOG.md`, and task 14's README `## Security` and `EXPLAIN.md`. Task 14 writes no code, so it has no TODO.
- The `order` in each attack is what your own `get_order` returns: copy its keys from one real
  answer of your DataDesk (the examples use the course reference's keys).
