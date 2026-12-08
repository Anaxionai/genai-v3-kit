# Fine-tuning run log: TicketSort Small

TODO(task 20): fill each section from the run you kept. On the reference route, copy the reference
log and numbers from `~/genai-kit/finetune/reference/README.md` and say so here.

## Settings

TODO(task 20): paste the `## Run summary` block from the notebook's last cell (`run_summary.md`):
every setting, the base model setting, the steps and the final loss.

## Loss

TODO(task 20): the loss table from `loss_table.md`, every logged step.

| step | training loss | validation loss |
|---|---|---|
| | | |

TODO(task 20): put the steps in `x-axis` and one `line` per loss (every list as long as the steps).
Check it draws in the Mermaid Live Editor. Then one sentence under it: still falling, flat or rising
on validation, and which step looks best.

```mermaid
xychart-beta
    title "Training and validation loss"
    x-axis "step" []
    y-axis "loss"
    line []
    line []
```

## Time and GPU

TODO(task 20): GPU name and memory, training minutes, whole-run minutes, the weekly quota left.

## Validation

TODO(task 20): valid-JSON rate and category, urgency and label accuracy on `val.jsonl`.

## What I would change

TODO(task 20): one setting, the reason from the curve, and its cost in GPU minutes.
