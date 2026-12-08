# Guided starters

Each project has three levels. Your mentor tells you yours.

- **Core**: you start from an empty folder (or your own copy-forward).
- **Guided**: you start from a starter in this folder.
- **Stretch**: you do Core plus the module's Stretch goals.

A starter removes the set-up work that is not the point of the project: the uv project, the
folder layout, the settings, the test set-up, the names and signatures of the functions the
briefs ask for, and the fake model client. Your time then goes on the ideas the tasks teach.

**A starter never contains a solution.** Every prompt, model call, guard, metric and query a
task asks you to write is a stub that raises `NotImplementedError("TODO(task NN): ...")` (or a
`# TODO(task NN): ...` comment in SQL, YAML, TOML, a Dockerfile or a shell script), where NN is
the task's number in that module. Its docstring says what the code must do. Tests for code you
have not written yet are marked `@pytest.mark.skip(reason="TODO(task NN)")`: remove the skip
when you write that code. Every starter runs as shipped: `uv sync` works, and
`uv run python -m pytest -q` passes or skips every test without a key, a model or the network.

## The eleven starters

| Starter | Product | Module | Shape | Copy it in |
|---|---|---|---|---|
| [`p01-ticketsort/`](p01-ticketsort/) | P1 TicketSort | 3 | first module | task 6 |
| [`p02-docanswer/`](p02-docanswer/) | P2 DocAnswer | 4 | first module | task 8 |
| [`p03-taskpilot/`](p03-taskpilot/) | P3 TaskPilot | 5 | first module | task 7 |
| [`p04-datadesk/`](p04-datadesk/) | P4 DataDesk | 6 | first module | its first build task |
| [`p05-docanswer-pro/`](p05-docanswer-pro/) | P5 DocAnswer Pro | 7 | add-on to `docanswer/` | its first build task |
| [`p06-refunddesk/`](p06-refunddesk/) | P6 RefundDesk | 8 | first module | its first build task |
| [`p07-invoicescan/`](p07-invoicescan/) | P7 InvoiceScan | 9 | first module | its first build task |
| [`p08-callnotes/`](p08-callnotes/) | P8 CallNotes | 10 | first module | its first build task |
| [`p09-ticketsort-small/`](p09-ticketsort-small/) | P9 TicketSort Small | 11 | add-on to `ticketsort/` | its first build task |
| [`p10-refunddesk-secured/`](p10-refunddesk-secured/) | P10 RefundDesk secured | 12 | add-on to `refunddesk/` | its first build task |
| [`p11-docanswer-live/`](p11-docanswer-live/) | P11 DocAnswer live | 13 | add-on to `docanswer/` | its first build task |

The "Guided level" line under "Before you start" in each project's first build task names the
starter. Each starter's `STARTER.md` (not `README.md`: the product's README is yours to write)
says what is included, the exact copy command, how to run it, every TODO with its task, and what
you still write.

## How to copy one in

1. Update the kit first: `git -C ~/genai-kit pull`.
2. **A first-module starter** is the contents of the product folder. In Git Bash, in the task
   folder of the project's first build task:

   ```bash
   cp -r ~/genai-kit/starters/p01-ticketsort/. ticketsort/
   cd ticketsort
   uv sync
   uv run python -m pytest -q
   ```

   The `/.` copies the hidden files too (`.gitignore`, `.env.example`, `.python-version`).
   P2's brief gives its own form, `cp -r ~/genai-kit/starters/p02-docanswer docanswer`, which
   does the same when `docanswer/` does not exist yet.
3. **An add-on** (P5, P9, P10, P11) holds only the new files that part needs, at their paths
   inside your product folder. First copy your own product forward as the brief says, then copy
   the add-on's files in with the command in its `STARTER.md`. An add-on never replaces one of
   your files: where an existing file must change, its `STARTER.md` shows the lines to add and
   the task that adds them.
4. Make your `.env` from `.env.example` (values in [`../models.md`](../models.md)) and check
   `git check-ignore -v .env` prints a line.

## Rules

- Copy a starter **once**, in the task that says so. From the next task on, copy your own
  product folder forward as the briefs say. Never copy a starter on top of work you have done.
- Keep the starter's names (files, functions, settings): the briefs, the tests and AxReview all
  use them. You may change a signature if your code still does what the task asks.
- You still write and own the code. The course's AI rules apply as usual, and your `AI_LOG.md`
  covers starter projects too.
- If you fall behind, your mentor has complete catch-up copies of a product at the end of each
  module; they are not in this kit.
