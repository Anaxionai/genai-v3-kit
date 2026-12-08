# Fine-tuning plan: TicketSort Small

TODO(task 14): write each section before you spend GPU time. Every number names the file it comes from.

## Why tune

TODO(task 14): the job; your best P1 cloud label accuracy (which `results/eval_vN.md`); your local
model's accuracy (`results/eval_local.md`, or `results/local_bench.md`); the gap in points; one reason
a prompt change alone is not enough.

## Base model

TODO(task 14): the fine-tuning base model in the kit's `models.md`, its size in parameters and its
licence (from the model page linked there), and why about 2B fits a free GPU.

## Data

TODO(task 14): train and validation counts from `results/split_report.md`, the teacher setting
(`JUDGE_MODEL`), and that the test set is P1's 200 tickets, never trained on.

## Settings

TODO(task 14): copy the names and default values from the settings cell of
`~/genai-kit/finetune/ticketsort_lora.ipynb`. You learn what each does in task 15.

| Setting | Default |
|---|---|
| | |

## The line to beat

TODO(task 14): tuned label accuracy at least the cloud's minus 3 points, as a number, with the file
it comes from; the valid-JSON rate you require; the stop rule (what result means "do not ship", and
what you will show with numbers then).

## Risks

TODO(task 14): a GPU session that dies, an empty weekly quota, teacher mistakes: what you will do
for each (one answer is the reference adapter in `~/genai-kit/finetune/reference/README.md`).
