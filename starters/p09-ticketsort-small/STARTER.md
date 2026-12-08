# TicketSort Small: the Guided add-on (P9)

You built TicketSort in P1. Now a small open model learns its job: you benchmark local models, put
a router in front of cloud and local, distil 1,500 labels from the cloud, fine-tune, evaluate and
serve the tuned model. This folder is an **add-on**: only the new files P9 needs, at their paths
inside your `ticketsort/`. It never replaces one of your files. **It holds no solutions**: every
call, metric, check and document stops at a `TODO(task NN)` marker (Python:
`raise NotImplementedError("TODO(task NN): ...")`; Markdown and the `Modelfile`: a `TODO(task NN)` line).

## What is included

| File | Task | What it is |
|---|---|---|
| `bench_local.py` | 5 | `load_bench_models()` is given; `bench_model()`, `accuracy_50()`, `write_bench()` are yours |
| `openai_local.py` | 6 | `best_prompt()` is given; `make_client()`, `label_ticket_openai()` are yours |
| `router.py`, `tests/test_router.py` | 7, 23 | `Router.__init__`, `LOG_FIELDS` and the fakes (`FakeCloud`, `FakeLocal`, `StatusError`, `no_connection()`) are given; five test names |
| `distill/label_cloud.py` | 12 | `BatchLabel`, `BatchAnswer`, `read_rows()` and the paths are given |
| `distill/clean_split.py`, `tests/test_distill.py` | 12, 13 | the paths, the 0.8 threshold, the 10% share and seed 42 are given |
| `finetune/PLAN.md`, `finetune/RUN-LOG.md` | 14, 20 | the six and five headings, the loss table and an empty `xychart-beta` |
| `evaluate_models.py`, `tests/test_evaluate_models.py` | 21, 22 | `ROW_FIELDS` and the paths are given |
| `Modelfile.example` | 21, 22 | the kit's `TEMPLATE` and stop line, a placeholder `FROM` |
| `route_run.py`, `cost_per_1000.py` | 23 | the paths are given |
| `baseline_1500.py`, `MODEL-CARD.md` | 24 | the TF-IDF row's script; the seven headings and the results table |
| `tests/test_small_starter.py` | | checks the add-on's set-up |

Every library (`ollama`, `openai`, scikit-learn) is imported inside the functions that need it, so the
tests pass before you add them. No data, model file or weight is included.

## Add it (task 5, after the copy-forward)

In Git Bash, in task 5's folder, after you have copied `ticketsort/` (and `ticketsort/data/`) forward
and run `uv sync`:

```bash
cp -rn ~/genai-kit/starters/p09-ticketsort-small/. ticketsort/
cp ~/genai-kit/starters/p09-ticketsort-small/STARTER.md ticketsort/STARTER-p09.md
```

`-n` never overwrites a file you already have. A Guided P1 `ticketsort/` already has a `STARTER.md`
(P1's), so the first line keeps it and the second copies this note in as **`STARTER-p09.md`**. Copy
the add-on once; from task 6 on, the files travel with your copy-forward. Then go on with step 1.

## Run it

```bash
cd ticketsort
uv run python -m pytest -q
```

Your P1 tests pass as before; the add-on adds 12 passing set-up tests and 14 skipped ones.
Scripts in `distill/` run from `ticketsort/` as modules: `uv run python -m distill.clean_split`.

## Lines you add to your own files

| Task | File | Add |
|---|---|---|
| 5 | `.env`, `.env.example` | `BENCH_MODELS=` (three names from the kit's `models.md`; no value in `.env.example`) |
| 5 | `label.py` | `label_ticket_local(text, model: str = LOCAL_MODEL)`: send `model`, not the setting; keep the reply for the speed numbers (`label_ticket_local.last_reply = response`), so `bench_local` can read `eval_count` and `eval_duration` |
| 6 | `pyproject.toml`, `.env`, `.env.example` | `uv add openai`; `OLLAMA_BASE_URL=http://127.0.0.1:11434/v1` (`127.0.0.1`, not `localhost`: it skips a slow name lookup on some Windows laptops) |
| 7 | `.env`, `.env.example` | `ROUTER_DAILY_BUDGET_INR=` |
| 19 | `.gitignore` | `models/`, `*.gguf`, `*.safetensors` (a V3 P1 `.gitignore` has them; remove the skip in `tests/test_small_starter.py`) |
| 21 | `.env`, `.env.example` | `BASE_MODEL=` and `TUNED_MODEL=ticketsort-small` |
| 21 | `Modelfile` | copy `Modelfile.example` to `Modelfile` and set `FROM`; task 22 makes `Modelfile.q8` the same way |
| 24 | `pyproject.toml` | `uv add scikit-learn` if your P1 has no `baseline.py` |

`curl` examples: add `"reasoning_effort": "none"` to the JSON body for `TUNED_MODEL` and `BASE_MODEL`
(task 22), so the tuned model gets the prompt it was trained on (`~/genai-kit/finetune/README.md`,
"Thinking off on every request").

## Your TODOs

`grep -rn "TODO(task" .` lists them all. Remove a test's `@pytest.mark.skip` line when you write it.

| Task | File | What you write |
|---|---|---|
| 5 | `bench_local.py` | `bench_model()`, `accuracy_50()`, `write_bench()`, `main()` |
| 6 | `openai_local.py` | `make_client()`, `label_ticket_openai()`, `main()` (the 10-ticket comparison) |
| 7 | `router.py`, `tests/test_router.py` | `Router.complete()`, `spent_today()`, `_log()`, `main()`; the five tests |
| 12 | `distill/label_cloud.py`, `tests/test_distill.py` | `label_batch()`, `label_all_batches()`, `pick_check_sample()`, `agreement()`, `main()`; two tests |
| 13 | `distill/clean_split.py`, `tests/test_distill.py` | `normalise()` to `self_check()`, `main()`; four tests |
| 14 | `finetune/PLAN.md` | the six sections |
| 19 | `tests/test_small_starter.py` | the `.gitignore` check (task 19 runs the kit notebook: no code here) |
| 20 | `finetune/RUN-LOG.md` | the five sections and the chart |
| 21 | `evaluate_models.py`, `tests/test_evaluate_models.py`, `Modelfile.example` | `label_with()`, `run_model()`, `write_compare()`, `main()`; two tests; `FROM` |
| 22 | `Modelfile.example` | `SYSTEM` and `PARAMETER temperature 0` (`results/quant_compare.md` is yours) |
| 23 | `router.py`, `route_run.py`, `cost_per_1000.py` | `LOCAL_SETTING` to `TUNED_MODEL` with thinking off; `run()`; `per_1000()`, `write_costs()` |
| 24 | `baseline_1500.py`, `MODEL-CARD.md` | `read_training()`, `main()`; the seven sections |

## What you still write yourself

- Your runs and evidence: `results/` (bench, `openai_vs_native.md`, `router_log.csv`, the distil
  report and check sheet, `split_report.md`, the evaluations, `compare_models.md`,
  `quant_compare.md`, `router_costs.md`), `evidence.md` and `AI_LOG.md`.
- Task 19's `finetune/train.py` is the kit notebook you ran, exported (File, Download, Python script):
  nothing to write in it. Task 25 (README section, `EXPLAIN.md`) has no code, so no TODO.

## Keep these names

DocAnswer live (P11) copies your `router.py`: keep `Router(cloud_client, local_client, budget_inr,
log_path)` and `Router.complete(system, text, schema) -> (answer_text, route)`. Your adapter and GGUF
files stay in `~/genai-models/ticketsort/`, never in the repository.
