# Capstone plan

> **How to use this file.** CP1 task 7 copies it to `capstone/PLAN.md` in your task folder, next to `EVAL-PLAN.md`. Each CP1 task fills one part; task 14 checks that no part is empty or still template text.
> Keep every `##` heading, and the two `###` headings under Architecture, exactly as they are and in this order. The tool that turns your approved plan into your own tasks finds each part by its heading.
> Lines that start with `>` are guidance. Delete them when you finish a part.
> Synthetic or public data only. Never put real personal data in the plan: no real names, phone numbers, email addresses, Aadhaar or PAN numbers, CVs, chats or customer records.

## Product

> Task 7. The product's name, the brief you chose (meeting notes, shop help, policy answers, invoice to ledger) or "Own pitch", and the problem it solves in 3 or 4 sentences. Then 2 to 4 kinds of user and what each one needs, your two reasons for choosing it, and at least three things it will not do in the capstone.

**Name:**

**Brief:**

**Problem:**

**Users:**

-

**Why I chose it:**

1.
2.

**Not in this capstone:**

-

## Cost of a wrong answer

> Task 7. What a false answer (the product says something wrong) and a missed answer (it says nothing, refuses or hands over when it should answer) each cost your user, and which is worse. Then the hard rule, and one sentence on how code, not only the prompt, enforces it. Your pass lines in `EVAL-PLAN.md` follow from this section.

**A false answer costs:**

**A missed answer costs:**

**The worse one, and why:**

**The hard rule:**

**How code enforces it:**

## Users and stories

> Task 8. List your kinds of user, one line each. Then write 10 to 15 stories, numbered S01, S02 and so on, each as "As a <user>, I want <goal>, so that <reason>".
> Under each story, write 2 to 4 acceptance criteria as Given, When, Then, with real values. At least one criterion of each story is an unhappy path: an error, an empty result, a refusal or a forbidden action. Each story the model answers also gets one criterion measured over golden cases, such as "at least 9 of the 10 golden cases for S03 pass".
> Task 14 adds a priority (Must, Should or Could) and an estimate in hours to each story. A finished story looks like this:
>
> **S03.** As a team lead, I want each action item to show the line it came from, so that I can check it. Priority: Must. Estimate: 3 h.
> - Given line L014 says "Priya: I'll check the forecast sheet by Thursday", when I open the item, then it shows L014.
> - Given a planted line asks for an action nobody agreed to, when the notes are made, then no item points at that line.
> - At least 9 of the 10 golden cases for S03 pass.

Kinds of user:

-

**S01.** As a
- Given
- Given

## Evaluation

> Task 9. Two lines: your pass lines and your cost and speed budget, in short. Then link both files. The full plan is in `EVAL-PLAN.md`; the 30 cases are in `golden/cases.csv`.

**Pass lines:**

**Budget:**

Evaluation plan: [EVAL-PLAN.md](EVAL-PLAN.md). Golden cases: [golden/cases.csv](golden/cases.csv).

## API contract

> Task 10. Write the full contract in `api/openapi.yaml`, next to this file. Guided students may start from the kit's skeleton, `capstone/plan-template/openapi.yaml`. Then list every path here, with the roles allowed and the story IDs. A story served by the page alone has "no endpoint".

Full contract: [api/openapi.yaml](api/openapi.yaml)

| Method | Path | Roles allowed | Stories |
|---|---|---|---|
|  |  |  |  |

## Architecture

> Task 11. Two Mermaid diagrams. Label every arrow with what flows and the protocol, such as HTTPS and JSON, server-sent events, SQL or OTLP. If a C4 block does not draw on GitHub, redraw it as a `flowchart` with the same boxes and labels.

### Context

> Every kind of user (`Person`), your product as one `System`, and each outside system (`System_Ext`): the Gemini API, and others such as an email server. Then 3 to 5 sentences, including which data leaves for the model provider. Replace the example lines.

```mermaid
C4Context
  title replace this
  Person(user, "User")
  System(product, "Your product")
  System_Ext(gemini, "Gemini API", "The model provider")
  Rel(user, product, "Uses", "HTTPS")
  Rel(product, gemini, "Sends prompts", "HTTPS and JSON")
```

### Containers

> Every running part inside one `System_Boundary`: the user screen, the API, PostgreSQL and every other part, each with its technology and job. Show the router's two routes (the Gemini API and Ollama). Then 3 to 5 sentences, and a list naming the container behind each of the seven required parts. Replace the example lines.

```mermaid
C4Container
  title replace this
  Person(user, "User")
  System_Boundary(product, "Your product") {
    Container(api, "API", "FastAPI, Python 3.12", "Sign-in, model calls, the hard rule")
    ContainerDb(db, "Database", "PostgreSQL with pgvector", "Stores the data")
  }
  System_Ext(gemini, "Gemini API", "The model provider")
  Rel(user, api, "Asks", "HTTPS and JSON")
  Rel(api, db, "Reads and writes", "SQL")
  Rel(api, gemini, "Model calls", "HTTPS and JSON")
```

## Decisions

> Task 12. Three decision records in `docs/decisions/`, next to this file: `0001-model.md`, `0002-retrieval.md` and `0003-agent-framework.md`. List them here, one line each, with a link to each file. Task 15 adds `0004-<short-name>.md` only if the plan review changes a decision.

- [1. <the model decision>](docs/decisions/0001-model.md)
- [2. <the retrieval decision>](docs/decisions/0002-retrieval.md)
- [3. <the agent framework decision>](docs/decisions/0003-agent-framework.md)

## Cost

> Task 13. One line: the cost per request and per 1,000 requests on `CHAT_MODEL` and on `SMALL_MODEL`, in rupees, and which model fits your budget. Then a link to `COST.md`.

**Cost per 1,000 requests:**

Details: [COST.md](COST.md)

## Required parts

> Task 7 names a feature for each part; task 14 completes the table. Keep all seven rows. "Reused from" names the earlier file you start from, such as `router.py` from P9 or `eval_gate.py` from P11. "Stories" lists story IDs; "Milestone" is M1, M2 or M3.

| Required part | Feature | Reused from | Stories | Milestone |
|---|---|---|---|---|
| Evaluation (golden set, CI gate) |  |  |  |  |
| Checked model output (structured output, the hard rule in code, fake-model tests) |  |  |  |  |
| Grounding (retrieval, SQL or tools) |  |  |  |  |
| A user screen with sign-in |  |  |  |  |
| Tracing and a cost log |  |  |  |  |
| Safety (threat model, attack suite) |  |  |  |  |
| Ship (budget alarm, Cloud Run, cost report, teardown, model card) |  |  |  |  |

## Milestones

> Task 14. Three milestones, each with its stories and parts, its total hours, the golden-set score you expect at its demo (such as "24 of 30"), and one demo sentence. Keep each near its budget: the budgets leave room for the fixed course tasks each week, so do not plan more than about 16 hours a week of your own tasks.
> If a milestone is over its hours, move Could stories out first, then Should stories, and list what you moved.

**M1 Core (weeks 24 and 25), about 31 hours**

> Chat AI only. The repository, the Compose stack and CI, the Must stories, the golden-set baseline in week 24, the user screen, sign-in, tracing and the cost log.

- Stories and parts:
- Total hours:
- Expected golden-set score:
- At the demo I will show

**M2 Extend and secure (weeks 26 and 27), about 26 hours**

> Three extension features built with a coding agent, the threat model and attack suite, the evaluation gate in CI, and a cost pass.

- Stories and parts:
- Total hours:
- Expected golden-set score:
- At the demo I will show

**M3 Ship (week 28), about 10 hours**

> The budget alarm and the Cloud Run deploy, the cost report and teardown, the model card and runbook, and the final demo.

- Stories and parts:
- Total hours:
- Expected golden-set score:
- At the demo I will show

**Moved out to stay within the hours:**

-

## Risks

> Task 14. Three risks, each with what you will do about it, such as the free-tier limit, a model change, or data that is hard to generate.

| Risk | What I will do |
|---|---|
|  |  |
