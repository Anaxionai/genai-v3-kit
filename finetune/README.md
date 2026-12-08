# Fine-tuning TicketSort Small (P9)

This folder holds the course's fine-tuning notebook and what goes with it:

| File | What it is |
|---|---|
| `ticketsort_lora.ipynb` | The notebook: trains a LoRA adapter for the small base model on your `train.jsonl`, measures it on `val.jsonl`, exports two GGUF files. Runs on a free Kaggle GPU (Colab as the fallback), never on your laptop |
| `make_reference_data.py` | Builds the reference adapter's training data from the ticket generator's true labels (no key needed) |
| `reference/README.md` | The reference adapter (release `ticketsort-adapter-2026-12`): use it when your GPU session fails |

The base model is the fine-tuning base model in the kit's `models.md` (about 2B parameters); the notebook's settings
cell names it in `BASE_MODEL`. You need **no Gemini key** and no Hugging Face token in the notebook.

## The data contract

The notebook, P9's tasks and the P9 starter all use this format. Two files, `train.jsonl` and `val.jsonl`, one JSON
object per line, three messages each:

```json
{"messages": [{"role": "system", "content": "<your best P1 system instruction>"}, {"role": "user", "content": "<the ticket text>"}, {"role": "assistant", "content": "{\"category\":\"refund\",\"urgency\":\"medium\",\"summary\":\"Refund for order 412345 has not arrived after 10 days; customer asks where it is.\"}"}]}
```

- `system`: the same instruction on every line, your best P1 prompt (the reference data uses its own).
- `user`: the ticket's `text` only, never its labels.
- `assistant`: the label as **compact JSON** (`json.dumps(label, separators=(",", ":"))`), keys in the order
  `category`, `urgency`, `summary`; category from the 8 and urgency from the 3 in `data/tickets/README.md`.
- P1's 200 labelled tickets are the **test set**: they never go in either file. The notebook stops if a ticket is in
  two files.
- Optional: `test.jsonl` in the same format. If you attach it, the notebook *measures* it (never trains on it).

The notebook checks every line before it trains, so a bad line costs seconds, not GPU minutes.

## Before you start

- A Kaggle account with a **verified phone number** (Launchpad, week 2). Without it there is no GPU and no internet in
  notebooks. Check: Kaggle, your profile picture, **Settings**, **Phone verification**.
- Your weekly GPU quota: Kaggle shows the hours left in the notebook editor's right-hand panel (the measured quota is in
  `setup/kaggle.md`). One run uses about 1 hour of it.
- `ticketsort/data/train.jsonl` and `val.jsonl` from P9's clean-and-split task. They stay out of Git.

## The Kaggle route (default)

1. **Upload your data as a private dataset.** Kaggle, **Create**, **New Dataset**. Drag in `train.jsonl` and
   `val.jsonl`, name it `ticketsort-train`, leave it **Private**, **Create**.
2. **Import the notebook.** **Create**, **New Notebook**. In the notebook, **File**, **Import Notebook**, choose
   `~/genai-kit/finetune/ticketsort_lora.ipynb` from your laptop.
3. **Turn on the GPU and the internet.** Right-hand panel, **Session options**: **Accelerator** = **GPU T4 x2**
   (the notebook uses one of the two; older GPUs such as the P100 are too old for the training library),
   **Internet** = on.
4. **Attach your data.** Right-hand panel, **Add Input**, **Your Work** (or **Datasets**), pick `ticketsort-train`.
   It appears under `/kaggle/input/`; the notebook finds the files itself.
5. **Check the GPU.** Run only the first cell. It prints the GPU name (for example `Tesla T4`) and its memory.
6. **Set your settings** in the settings cell (step 3 of the notebook) from your `finetune/PLAN.md`. Change nothing else.
7. **Run it in the background.** **Save Version** (top right), version type **Save & Run All (Commit)**, **Save**.
   The run continues on Kaggle's side when you close the browser. Follow it under **View Active Events** (bottom left)
   or in the notebook's **Versions** list.
8. **Turn the interactive GPU off** while the version runs: **Session options**, **Accelerator**, **None** (or the
   power button). An idle interactive session still uses your quota.
9. **Download the output** when the version shows **Succeeded**: open the version, **Output** tab. Put the two files
   from `gguf/` (`ticketsort-small.q4_k_m.gguf` and `ticketsort-small.q8_0.gguf`, roughly 1.3 and 2.1 GB) straight
   into `~/genai-models/ticketsort/`, the `adapter/` folder as `~/genai-models/ticketsort/adapter/`, and
   `run_summary.md` and `loss_table.md` beside them. Never into your repository.
10. **Export the notebook as Python** (the evidence AxReview reads): in the notebook editor, **File**, **Download**,
    **Python script** (or open the version's ... menu, **Download code**), and save it as `ticketsort/finetune/train.py`.

For run B, edit the settings cell (set `RUN_NAME = "run-b"`) and make a second **Save Version** after run A finishes.
Run one version at a time.

## The Colab route (fallback)

Use it when your Kaggle quota is gone or Kaggle gives no GPU.

1. Open <https://colab.research.google.com>, **File**, **Upload notebook**, choose `ticketsort_lora.ipynb`.
2. **Runtime**, **Change runtime type**, **T4 GPU**, **Save**.
3. **Runtime**, **Run all**. At step 4 the notebook shows an **upload** button: choose `train.jsonl` and `val.jsonl`.
4. Keep the tab open: a free Colab session stops when the browser is idle or after some hours, and its files go with it.
5. At the end, the output is in `/content/ticketsort-output/` (Files panel on the left). Right-click each file,
   **Download** (for the big GGUF files, zip first in a new cell: `!cd /content && zip -r out.zip ticketsort-output`).
6. **File**, **Download**, **Download .py**, saved as `ticketsort/finetune/train.py`.

## Export the notebook as `ticketsort/finetune/train.py`

AxReview cannot read `.ipynb`. The Python export holds every cell (markdown as comments) with your settings, so your
mentor can see exactly what ran. Export the version **you kept**, from the same platform it ran on, and commit only
`train.py`, never the outputs.

## When a session dies

- **You closed the browser during "Save & Run All"**: nothing is lost; the version keeps running on Kaggle.
- **The version failed** (red in **Versions**): open its log and read the last error.
  - `CUDA out of memory`: lower `BATCH_SIZE` to 2 and raise `GRAD_ACCUM` to 4 (still 8 examples per step), or lower
    `MAX_LENGTH`. Save a new version.
  - The loss is `nan` or exactly `0.0`: the default base model trains in 16-bit on a T4; switch to the fallback model
    named in the settings cell's comment with `LOAD_IN_4BIT = True`, and say so in `RUN-LOG.md`.
  - `train.jsonl or val.jsonl not found`: **Add Input** was not done for this version.
  - A download or install error: **Internet** is off, or the phone is not verified.
- **It stopped part-way, but the output has `checkpoints/checkpoint-<N>/`**: click **Add Input**, **Your Work**,
  **Notebooks**, and add this notebook's failed version as an input. Set `RESUME_FROM` to the checkpoint path under
  `/kaggle/input/` (the step-4 cell prints the folders it can see) and save a new version. Training continues from step N.
- **The time budget stopped training early** (the summary says "stopped by the time budget"): that is fine. The steps
  done are kept, measured and exported. Note it in `RUN-LOG.md`.
- **Two failed sessions**: stop spending quota. Take the reference adapter (`reference/README.md`) and continue.

## Serve it with Ollama

Ollama (installed in Launchpad week 2, or the lab's `ollama` profile) runs GGUF files from a `Modelfile`.
Ollama does not quantise during import: each GGUF stays the quantisation it was exported as.

### The `Modelfile` template

Save this as `Modelfile` in `ticketsort/` (it is committed; the GGUF is not). Replace the `FROM` path with the full
path of **your** q4_k_m file (Git Bash: `ls ~/genai-models/ticketsort/`; Ollama on Windows wants a Windows path
such as `C:/Users/<you>/genai-models/ticketsort/ticketsort-small.q4_k_m.gguf`).

```
FROM C:/Users/<you>/genai-models/ticketsort/ticketsort-small.q4_k_m.gguf

TEMPLATE """{{ if .System }}<|im_start|>system
{{ .System }}<|im_end|>
{{ end }}<|im_start|>user
{{ .Prompt }}<|im_end|>
<|im_start|>assistant
<think>

</think>

"""

PARAMETER stop "<|im_end|>"
```

The `TEMPLATE` writes exactly the text the notebook trained on (step 7 of the notebook prints it): the system
instruction and the ticket, each between `<|im_start|>` and `<|im_end|>`, then the start of the answer with the empty
thinking block that `ENABLE_THINKING = False` puts there. TicketSort sends one ticket per request, so the template has
one user turn. Copy it exactly, blank lines included.

Then, in Git Bash in `ticketsort/`:

```bash
ollama create ticketsort-small -f Modelfile
ollama show ticketsort-small --modelfile     # the Modelfile Ollama keeps, with your TEMPLATE
ollama show ticketsort-small                 # architecture, quantisation, "template source"
```

### Thinking off on every request (important)

The GGUF file also carries the base model's own chat template, and for **chat** requests (`/v1/chat/completions`,
`ollama.chat`) Ollama uses that one: `ollama show ticketsort-small` says `template source gguf_chat_template`. That
template writes the same text as the `TEMPLATE` above **only when thinking is off**; with thinking on (its default) the
answer starts inside an open thinking block, which your model never saw in training. So switch thinking off in every
request to your tuned model, exactly as `models.md` shows for local models:

```python
client.chat.completions.create(model=TUNED_MODEL, messages=messages, temperature=0,
                               reasoning_effort="none")      # OpenAI-compatible API
ollama.chat(model=TUNED_MODEL, messages=messages, think=False, options={"temperature": 0})
```

With `curl`, add `"reasoning_effort": "none"` to the JSON body; with `ollama run`, add `--think=false`. Use the same
switch for `BASE_MODEL`, so the comparison is fair.

### Finishing the `Modelfile` (P9's export-and-serve task)

Add two lines under `FROM`, then run `ollama create ticketsort-small -f Modelfile` again:

```
SYSTEM """<your best P1 system instruction, the same text as in train.jsonl>"""
PARAMETER temperature 0
```

`SYSTEM` is used when a request sends no system message, so the served model needs only the ticket. For the q8_0 file,
copy `Modelfile` to `Modelfile.q8`, change `FROM` to the `q8_0` file and run `ollama create ticketsort-small-q8 -f Modelfile.q8`.

### If you used the fallback base model

The fallback base model (in the notebook's settings-cell comment) writes turns differently. Use this `TEMPLATE`
and stop line instead, and keep the rest:

```
TEMPLATE """<start_of_turn>user
{{ if .System }}{{ .System }}

{{ end }}{{ .Prompt }}<end_of_turn>
<start_of_turn>model
"""

PARAMETER stop "<end_of_turn>"
```

This model has no system turn: its template puts the system instruction at the top of the user turn, followed by a
blank line, which is what this `TEMPLATE` does.
