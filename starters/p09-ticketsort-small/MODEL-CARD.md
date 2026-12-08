# Model card: TicketSort Small

TODO(task 24): one page. Every number names the committed results file it comes from.

## Model

TODO(task 24): the base model setting in the kit's `models.md`, the LoRA settings from
`finetune/RUN-LOG.md`, and the quantisation you serve (`results/quant_compare.md`).

## Intended use

TODO(task 24): labelling the shop's English support tickets into the 8 categories and 3 urgencies;
two uses it is not for.

## Data

TODO(task 24): the teacher setting, the counts, the leakage check, that all tickets are synthetic,
and what the terms you read in task 9 allow.

## Results

TODO(task 24): one table, each row with its source file.

| Model | Category | Urgency | Label | Valid JSON | Seconds per ticket | ₹ per 1,000 | Source |
|---|---|---|---|---|---|---|---|
| base | | | | | | | |
| tuned | | | | | | | |
| cloud | | | | | | | |
| TF-IDF | | | | | | | |

## Limits

TODO(task 24): the tuned model's two main confusions, ambiguous tickets, and the teacher mistakes
from `results/distill_report.md`.

## Decision

TODO(task 24): apply the line in `finetune/PLAN.md`: ship, ship behind the router, or do not ship.
Weigh the TF-IDF row openly: if it matches the tuned model, say what the tuned model still gives
and whether that is worth its cost and speed.

## What would change my mind

TODO(task 24): two measured results that would reverse your decision.
