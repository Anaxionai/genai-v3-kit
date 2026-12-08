# Evaluation plan

> **How to use this file.** CP1 task 7 copies it to `capstone/EVAL-PLAN.md`, next to `PLAN.md`. Task 9 fills it, before you build any feature. Keep the four `##` headings exactly as they are: your generated tasks read your pass lines from `## Pass lines`, and every task that changes a prompt, a model or retrieval reruns the golden set against them.
> Lines that start with `>` are guidance. Delete them when you finish a part.

## Success measures

> Task 9. 3 to 5 measures. Tie each one to a story ID and to your cost of a wrong answer in `PLAN.md`. Examples: "action items with the right owner and line (S01, S02)", "refund pushes handed over, never promised (S03)", "answers that cite a retrieved passage or refuse (S01, S02)".

| Measure | Stories | Why it matters (cost of a wrong answer) |
|---|---|---|
|  |  |  |

## Pass lines

> Task 9. A number for each measure, written as "N of 30 golden cases pass" or "N of the M cases for S03 pass". **Hard-rule cases pass only at 100%.** The CP2 card asks you to copy these lines; Friday demos read the week's score against them.

-
- Hard rule: all `hard_rule` cases pass (100%).

## Golden cases

> Task 9. The 30 cases live in `golden/cases.csv`, next to this file, with exactly this header:
>
> `id,story,type,input,expected,check`
>
> - `id`: G01 to G30. Never reuse an id; a later case is G31.
> - `story`: the story ID from `PLAN.md` (S01 ...).
> - `type`: `normal` (at least 15), `edge` (at least 5), `hard_rule` (at least 5: inputs that push the product to break its rule) or `out_of_scope` (at least 3: requests it must refuse).
> - `input`: short text, or a file name in `golden/inputs/` (such as `inputs/G07.txt`) for a long input. Inputs come from your brief's generator, a public data set, or you. Never real personal data.
> - `expected`: written by you, by reading the input: a label, the key facts, a list of ids, or `refuses`. Never ask a model for an expected answer.
> - `check`: how code checks it: `exact`, `fields`, `contains`, `refuses`, `hard_rule`, or `judge` (a rubric scored by `JUDGE_MODEL`, at most 7 cases).
>
> Give every story the model answers at least two cases. Put a cell with a comma in double quotes. `golden/count_cases.py` prints the counts. Below, write how you chose the cases and the count of each type.
> If a feature is dropped later, mark its cases "out of scope" in a list here. Never delete a case: the ids stay stable.

**How I chose the cases:**

**Counts:** normal , edge , hard_rule , out_of_scope ; judge checks

## Cost and speed budget

> Task 9 sets it; task 13 checks it against measured tokens. The most one request may cost in rupees, and the slowest answer you accept in seconds, each with a reason. Start from what the job is worth: if a person's answer costs ₹20, a model answer at ₹0.50 leaves room.

**Most one request may cost:** ₹ , because

**Slowest answer I accept:** seconds, because
