# Your capstone: an AI product you plan, measure, build, secure and ship

In the last six weeks of the course you build one AI product of your own. You plan it in week 23, with the **evaluation first**: 30 golden cases and a pass line before any feature. Your mentor approves the plan, and it is turned into your own tasks for weeks 24 to 28. You reuse code from your projects, and in the second half a coding agent works with you.

## The six weeks

| Week | Module | What happens | Gate |
|---|---|---|---|
| 23 | CP1: plan and design, evaluation first | Learn cards, then your plan one part per task, then a plan review with your mentor | |
| 24 and 25 | CP2: build the core | Your own tasks for milestone **M1 Core** (about 31 hours). The golden set runs from week 24. Chat AI may help; coding agents may not | |
| 26 and 27 | CP3: extend with a coding agent | Your own tasks for **M2 Extend and secure** (about 26 hours): three extensions built with a coding agent, the attack suite, the evaluation gate in CI, a cost pass | G8 at the end of week 27 |
| 28 | CP4: ship, defend, get hired | Your own tasks for **M3 Ship** (about 10 hours): the budget alarm, the Cloud Run deploy, the cost report and teardown, the model card. Your CV and two mock interviews | G9, the final defence; Demo Day |

## 1. Choose a brief, or pitch your own

Read the four briefs in [`briefs/`](briefs/README.md) and pick one in CP1 task 7:

| Brief | The product | Its hard rule |
|---|---|---|
| [Meeting notes to action items](briefs/meeting-notes.md) | A meeting transcript in, the action items out | Every action item traces to a transcript line |
| [Shop help bot](briefs/shop-help.md) | Answers a shop's customers, hands refunds to a person | No refund without a person's confirmation |
| [Policy question-answerer](briefs/policy-answers.md) | Answers questions from a public document set | Every answer cites a passage, or refuses |
| [Invoice to ledger](briefs/invoice-ledger.md) | Turns supplier invoices into ledger entries | Nothing posts unless the totals cross-check or a person approves |

You may pitch your own idea instead. Show your Product section to your mentor on the day you write it (task 7); the plan review in week 23 approves it or cuts it down. A pitch must:

- **use synthetic or public data only** (section 9);
- **have one hard rule that code can enforce and a test can prove**, and that a wrong answer would break;
- **have a user and a cost of a wrong answer** you can say in one sentence each;
- **be measurable**: you can write 30 golden cases with expected answers by hand;
- **fit five weeks** at about 16 hours a week of your own tasks, with 10 to 15 stories and all seven required parts (section 5);
- **need only ideas the course taught**, or at most three new ones that a one-hour learn card can teach.

## 2. Evaluation first

Before any feature exists, CP1 task 9 asks you to decide how you will measure it.

- **Success measures and pass lines** go in `capstone/EVAL-PLAN.md`, under `## Pass lines`, written as "N of 30 golden cases pass". **Hard-rule cases pass only at 100%.**
- **The 30 golden cases** go in `capstone/golden/cases.csv`, with the header `id,story,type,input,expected,check`:
  - at least 15 `normal`, 5 `edge`, 5 `hard_rule` (inputs that push the product to break its rule) and 3 `out_of_scope` (requests it must refuse);
  - `check` is `exact`, `fields`, `contains`, `refuses`, `hard_rule` or `judge` (a rubric scored by `JUDGE_MODEL`, at most 7 cases);
  - long inputs go in `capstone/golden/inputs/<id>.txt`;
  - you write every `expected` yourself, by reading the input. Never ask a model for an expected answer.
- **The golden set runs from week 24.** The first M1 tasks build a stub and run the set against it, then record the baseline in `capstone/results/golden_baseline.md`. From then on, **every task that changes a prompt, a model, retrieval or a guard ends with a golden-set run** and its score in `capstone/results/golden_<run>.md`. Each report also gives the p50 (median) and p95 latency of the 30 requests, so you have a measured speed to set against `## Cost and speed budget` and to quote at your defence. You always know whether a change helped.
- One run is 30 model calls, plus up to 30 judge calls with `JUDGE_MODEL`. Your free key has a daily limit: CP1 task 13 counts how many runs a day fit it. On a `429`, wait and resume, as your P1 backoff does.

Templates: [`plan-template/EVAL-PLAN.md`](plan-template/EVAL-PLAN.md) and [`plan-template/PLAN.md`](plan-template/PLAN.md).

## 3. The cost per request

An AI product that is right but costs ₹10 an answer is not finished. You decide what one request may cost before you build, and you measure it all the way through:

| When | What you do | File |
|---|---|---|
| CP1 task 9 | The most one request may cost in rupees, and the slowest answer you accept, each with a reason | `EVAL-PLAN.md`, `## Cost and speed budget` |
| CP1 task 13 | Tokens of three golden cases on `CHAT_MODEL` and `SMALL_MODEL`, turned into rupees per request and per 1,000 requests | `COST.md`, `## Estimate` |
| M1 (CP2) | A cost log of every model call, and the measured cost per request | `results/cost_log.csv`, `COST.md`, `## Measured` |
| M2 (CP3) | A cost pass: caching, a smaller model or batch where it fits, with the golden score before and after, and its own decision record (`<next number>-cost-pass.md`) | `COST.md`, `## Cost pass` |
| M3 (CP4) | The real cloud cost so far, and the cost a month at 1,000 users | `COST.md`, `## Real cost` and `## At 1,000 users` |

`COST.md` keeps these five `##` headings, in this order, and G9 checks them. Each task adds its own section and never renames another.

The free tier costs you nothing. The rupees show what a paying product would pay, as you priced TicketSort in P1.

## 4. The plan

CP1 task 7 copies the two templates into `capstone/`:

```bash
cp ~/genai-kit/capstone/plan-template/PLAN.md ~/genai-kit/capstone/plan-template/EVAL-PLAN.md capstone/
```

Keep every heading exactly as it is, in the same order: the tool that writes your own tasks finds each part by its heading.

| Part of `PLAN.md` | CP1 task |
|---|---|
| `## Product`, `## Cost of a wrong answer`, the first draft of `## Required parts` | 7 Choose a brief or pitch your own idea |
| `## Users and stories`: 10 to 15 stories with Given, When, Then criteria | 8 |
| `## Evaluation` (and all of `EVAL-PLAN.md`, `golden/cases.csv`) | 9 |
| `## API contract`, with the full contract in `api/openapi.yaml` | 10 |
| `## Architecture`, with `### Context` and `### Containers` | 11 |
| `## Decisions`: `docs/decisions/0001-model.md`, `0002-retrieval.md`, `0003-agent-framework.md` | 12 |
| `## Cost`, with `COST.md` | 13 |
| `## Required parts`, `## Milestones`, `## Risks` | 14 |
| `PLAN-REVIEW.md` | 15 Plan review with your mentor |

Guided students may start the API contract from [`plan-template/openapi.yaml`](plan-template/openapi.yaml): copy it to `capstone/api/openapi.yaml` and change it. Check it with `uvx openapi-spec-validator api/openapi.yaml` in `capstone/`.

## 5. The seven required parts

Every capstone has all seven. Each is a feature of **your** product, reused from your own projects: they are your parts bin. Copying another student's code is not reuse.

| Required part | What it means in your product | Where you built it |
|---|---|---|
| Evaluation | The 30 golden cases, a scoring script, and the score as a gate in CI | P1 evaluation, P11 `eval_gate.py` |
| Checked model output | Structured output in `response_format`, validated with Pydantic; the hard rule in code; tests with a fake model | P1, P7 `crosscheck.py`, P8 `check_action` |
| Grounding | The model gets its facts from retrieval, SQL or tools, not from memory | P2, P4, P5, P3 and P6 |
| A user screen with sign-in | A streamed web page or a Gradio app; sign-in with a JWT; one user cannot read another's data | P2, P7, P11 |
| Tracing and a cost log | Traces in Phoenix and a cost log of every model call | P6, P11 |
| Safety | A threat model and an attack suite, with the hard rule proved by a test | P10 |
| Ship | A budget alarm first, then Cloud Run, a cost report, teardown and a model card | P11 |

## 6. Approval, then your own tasks

**Plan review (week 23).** CP1 task 15 is a 30-minute review with your mentor: find it on Calendar and answer Going. You walk through your plan in five minutes. Your mentor checks the evaluation plan and the 30 cases, the cost per request, that the data is synthetic or public, that the scope fits five weeks, and that a test can prove your hard rule. Record every note in `capstone/PLAN-REVIEW.md` and change the plan to match. Your mentor approves it, or sends it back with a date for the next review.

**Your tasks are generated.** After approval, staff run the plan-to-tasks tool on the approved `capstone/PLAN.md` and `capstone/EVAL-PLAN.md` **in the folder of your plan-review task**, so keep them up to date there. It writes your own tasks of 1 to 3 hours for each milestone:

| Milestone | Weeks | Budget | What goes in it |
|---|---|---|---|
| M1 Core | 24 and 25 | about 31 hours | The repository, Compose stack and CI; the Must stories; the golden-set baseline in week 24; the user screen, sign-in, tracing and the cost log; the Friday demos |
| M2 Extend and secure | 26 and 27 | about 26 hours | Specs, three extensions built with a coding agent, review of every diff, the threat model and attack suite, the evaluation gate in CI, a cost pass, the demo |
| M3 Ship | 28 | about 10 hours | The budget alarm and the Cloud Run deploy, the cost report and teardown, the model card and runbook, the final demo and defence |

Your mentor checks every task before you see it. Each one cites the story IDs it delivers and the golden cases it must pass. If a task needs an idea the course never taught, a learn card comes before it.

**When they appear.** Your Capstone 2 module opens on **Monday of week 24**, and your M1 tasks are on your board by midday. Capstone 3 opens on Monday of week 26. If you cannot open your tasks by then, tell your mentor at once. Each new task sends you a notification and an email, about 25 at once: that is expected.

## 7. Reading your board

- Each module shows its **fixed course tasks first**, then **your own tasks**, marked **Assigned to you**.
- **Board order is not week order.** The fixed tasks sit at the top of each module, and your own tasks of both weeks follow them. In CP2 and CP3, do the cards first: they teach what your own tasks use. In CP4 the six fixed tasks (interview cards, your CV, two mock interviews) come first on the board, but you may do the week's tasks in any order: the CV and the mock interviews may come before or after the deploy.
- **Your own tasks are numbered by week.** Each title starts with the course week and its place in that week: `24.1`, `24.2` ... `25.1` and so on. Do them in that order, unless your mentor agrees another.
- Each task has a **What AxReview checks** list, **Files to hand in** and **Needed to pass**, like every other task. Read them before you write any code. AxReview grades your own tasks the same way as course tasks.
- Your product lives in `capstone/` inside each task's folder. Each task tells you to copy it forward from the task before, with the tar line from P1 (it leaves out `.venv/` and `data/`). **Your first own task copies it from the folder of your plan-review task** and creates `capstone/PROGRESS.md`, where each task adds the stories it delivered, its golden-set score and what is left.

## 8. Reviews, Friday demos and re-planning

- **AxReview** reviews each task you submit, against its checklist and your own plan.
- **Friday demos, weeks 24 to 27.** Find the demo on Calendar and answer Going. Each week you show **one story working end to end, with that week's golden-set score** against your pass line. Your mentor asks one question and agrees any change to the plan. In week 27 the demo is on Friday afternoon, after the G8 walkthroughs.
- **Re-planning.** Plans change. Agree a change with your mentor, usually at the Friday demo. Then:
  - update `capstone/PLAN.md` in your **current** task folder;
  - only tasks you have **not started** are swapped for new ones; tasks you have started stay on your record, with your work and their reviews;
  - a dropped feature's golden cases are **marked out of scope** in `EVAL-PLAN.md`, never deleted, so case ids stay stable;
  - a change cannot drop a required part, and each milestone must still fit its hours.
- The CP2 card's three answers are handed in with the concept check at the start of CP3.

## 9. Synthetic or public data only

Your key is on the free tier, and Google may use free-tier prompts to improve its products. So every capstone uses **synthetic data** (made by a script, such as the kit's [`data/`](data/README.md) generators, or written by you) or **public data** whose licence allows it (such as the GOV.UK guides of the policy brief, under the Open Government Licence). Never real customers, real staff, real chats, real invoices, CVs or your own personal data. An idea that needs real personal data needs a paid key, which the course does not provide: it is out of scope.

## 10. The AI rules, week by week

| Tool | When | What you record |
|---|---|---|
| AxTutor | Every week | Nothing. It teaches; it never writes your code |
| Chat AI, such as Gemini, ChatGPT or Claude | Throughout, CP1 to CP4 | Each use in `AI_LOG.md` in the task folder: Asked, AI said, Kept, Changed, Wrong |
| A coding agent (an AI tool that edits your files and runs commands), the one your centre provides | **CP3 and CP4 only**, in the tasks that say so | Each change in **`capstone/AGENT_LOG.md`**, in six parts |

Set the agent up with [`../setup/coding-agent.md`](../setup/coding-agent.md) in week 26. Each `capstone/AGENT_LOG.md` entry has six parts, as the CP3 card "Working with a coding agent" teaches:

```markdown
## 2027-06-28: S06 "a team member sees only the items they own" (golden cases G11, G24)

- **Brief:** docs/specs/my-items.md: add GET /items/mine, filtered by the token's user; a test that user B gets none of user A's items; change only api.py, store.py and tests/test_items.py; no new packages.
- **Plan:** a new route, a filter in the query, two tests. I asked it to reuse current_user instead of reading the header itself.
- **Diff:** 3 files changed, 48 insertions(+), 3 deletions(-).
- **Kept:** the route, the filter and both tests.
- **Rejected:** it also added a cache around the query with no expiry; another user's items could leak after a change of owner, so I undid it.
- **Tested:** uv run python -m pytest -q: 41 passed (I ran it myself); golden set 27 of 30 (was 27).
```

Rules with no exceptions:

- No coding agent before CP3.
- Keep `.env` away from the agent (the guide shows how), and never paste a key into any AI.
- No AI for gate answers or for your defence answers.
- You must be able to explain every line of your product. The G9 defence may ask about any line.

## 11. The deploy week (CP4)

You deploy your capstone once, to Google Cloud Run, with the same three guides you used for DocAnswer in P11, renamed for your capstone ([`../cloud/README.md`](../cloud/README.md), section "CP4"):

1. [`../cloud/budget.md`](../cloud/budget.md): 2-Step Verification, then **the budget alarm first**, with its listing pasted as evidence, and the key in Secret Manager.
2. [`../cloud/cloud-run.md`](../cloud/cloud-run.md): your image, `--max-instances 1`, the smallest size, scale to zero. The proof is `gcloud ... --format` output pasted as text.
3. [`../cloud/teardown.md`](../cloud/teardown.md): everything deleted the same week, the empty listings and the cost so far pasted.

Then `COST.md` gets the real cost and the cost a month at 1,000 users, and you write `MODEL-CARD.md` with seven fixed sections, which G9 checks: `## Intended use`, `## Must not be used for`, `## Data`, `## Models`, `## Results` (golden-set score, attack results, p50 and p95 latency, each with its file), `## Limits` and `## Cost`; and `RUNBOOK.md` (provider down, cost spike, bad model update). A coding agent may not do the deploy for you.

## 12. What "done" means at Demo Day

Your capstone is done when, in your last task's folder:

- the golden set passes your pass lines, with **every hard-rule case passing**, in a committed result file;
- the attack suite runs and its results are committed, with the hard rule proved by a test;
- the cost per request is measured, and `COST.md` gives the real cloud cost and the cost at 1,000 users;
- the deploy happened behind a budget alarm and was torn down, with the evidence pasted;
- `MODEL-CARD.md`, `RUNBOOK.md` and `capstone/README.md` (what it does, how to run it, the numbers, a demo video link) are complete;
- you can explain any line, any decision record and any number.

At Demo Day you show the user and the cost of a wrong answer, a live demo (one normal case, and one case the hard rule refuses), your numbers (golden-set score, cost per request, the p95 latency from your latest golden-set report) and the limits from your model card.

## Where your files go

Inside `capstone/`, copied forward from task to task:

- the plan: `PLAN.md`, `EVAL-PLAN.md`, `PLAN-REVIEW.md`, `PROGRESS.md`, `COST.md`, `api/openapi.yaml`, `docs/decisions/0001-model.md` onwards;
- the evaluation: `golden/cases.csv`, `golden/inputs/`, `golden/count_cases.py`, `results/golden_<run>.md`, `results/cost_log.csv`;
- the build: your code in the layout your plan names, `compose.yaml`, `.github/workflows/`, `docs/specs/`, `docs/reviews.md`, `attacks/`;
- the logs and the ship files: `AGENT_LOG.md` (CP3 and CP4), `MODEL-CARD.md`, `RUNBOOK.md`, `README.md`;
- `.gitignore` (with `.env`, `.venv/`, `data/`, `cache/`) and `.env.example`. Never `.env`.

In the task folder itself, outside `capstone/`: `evidence.md` (pasted command output), `AI_LOG.md`, `concept-check.md`, and in CP4 `cv-lines.md`, `mock-technical.md` and `mock-system-design.md`. AxReview reads only the task's own folder, so copy `capstone/` forward every time a task tells you to.

## Essentials graduates

If you finished GENAI-ESS, you may build a new product, or **grow your GENAI-ESS capstone** (for example MeetingNotes or ShopHelp) into one of these briefs if your plan review agrees. It must grow to five weeks of work and all seven required parts. Your old evaluation cases may seed `golden/cases.csv`, but this track's columns and counts apply. Your parts bin is your GENAI-ESS TicketSort, DocAnswer and TaskPilot plus P4 to P11.
