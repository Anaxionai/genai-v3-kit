# The reference adapter (release `ticketsort-adapter-2026-12`)

Use this when your own fine-tuning run cannot happen: the GPU session failed twice, or Kaggle and Colab both have no
GPU quota left. It is a LoRA adapter for the kit's fine-tuning base model, trained with the kit's own notebook, plus
the two GGUF files Ollama serves. With it you still do P9's tasks from the run log onwards (log, evaluate, export and
serve, route, model card). Say at the top of `finetune/RUN-LOG.md` and in `evidence.md` that you used the reference
adapter.

> **Status (25 Nov 2026): not published yet.** The run on a real free GPU is a live check for the kit team (see
> "How it is made" below). Until the release exists, the numbers below say *pending*.

## What is in the release

| File | What it is |
|---|---|
| `ticketsort-small.q4_k_m.gguf` | The tuned model, merged and quantised to q4_k_m (about 4.5 bits per weight). Serve this one first |
| `ticketsort-small.q8_0.gguf` | The same model at q8_0 (8.5 bits per weight), for the quantisation comparison |
| `ticketsort-adapter.zip` | The LoRA adapter folder (`adapter/`: `adapter_config.json`, `adapter_model.safetensors`, tokenizer files) |
| `run_summary.md` | The notebook's last cell: every setting, steps, final losses, minutes, GPU, versions, and the loss table |
| `loss_table.md` | Training and validation loss at every logged step |
| `val_predictions.csv`, `test_predictions.csv` | Every answer the tuned model gave on the validation and test tickets |
| `REPORT.md` | The training data report from `make_reference_data.py` (counts, drops, closest pairs) |
| `SHA256SUMS.txt` | Checksums, to check a download |

## Download it into `~/genai-models/ticketsort/`

The files stay **outside your repository** (they are over 1 GB together and must never enter Git). In Git Bash:

```bash
mkdir -p ~/genai-models/ticketsort && cd ~/genai-models/ticketsort
BASE=https://github.com/Anaxionai/genai-v3-kit/releases/download/ticketsort-adapter-2026-12
for f in ticketsort-small.q4_k_m.gguf ticketsort-small.q8_0.gguf ticketsort-adapter.zip run_summary.md loss_table.md SHA256SUMS.txt; do
  curl -L -O "$BASE/$f"
done
sha256sum -c SHA256SUMS.txt --ignore-missing
ls -lh
```

Or open the kit's GitHub page, **Releases**, `ticketsort-adapter-2026-12`, and download the same files with the browser
into that folder. Then follow "Serve it with Ollama" in [`../README.md`](../README.md): the `Modelfile` is the same
as for your own run, with `FROM` set to the full path of `ticketsort-small.q4_k_m.gguf`.

## How it was trained

- **Data**: `uv run make_reference_data.py` in `~/genai-kit/finetune` (no key, no model). It asks the kit's ticket
  generator for 1,500 training tickets (`make_tickets.py --student kit --count 1500 --batch train`) and labels them
  with the **generator's own true labels**, drops repeats and any ticket within 0.8 word-set similarity of the kit's
  200 test tickets (`--student kit`), and splits 10% of each category into validation with seed 42. The test tickets
  are written to `test.jsonl` and only measured, never trained on. The system instruction is the built-in
  `REFERENCE_SYSTEM` in that script. Run on 26 Nov 2026: 1,500 generated, none dropped (closest train/test
  similarity 0.79), 1,351 in `train.jsonl`, 149 in `val.jsonl`, 200 in `test.jsonl`.
- **Training**: the kit notebook `ticketsort_lora.ipynb` with its default settings, unchanged (the settings table is in
  `run_summary.md`), on a free Kaggle GPU, with `train.jsonl`, `val.jsonl` and `test.jsonl` attached.

Your own run differs in one way that matters: your labels come from the cloud model (with its mistakes) and your
system instruction is your best P1 prompt. The reference model was trained with the built-in instruction; put your
own P1 prompt in the `Modelfile`'s `SYSTEM` line anyway, and compare on the same 200 tickets as everyone else.

## Its numbers

Measured by the notebook (greedy decoding, no schema, invalid JSON counts as wrong). Test = the kit's own 200 test
tickets (`--student kit`), not your P1 tickets: your evaluation task measures it again on **your** 200.

| Measure | Validation | Kit test tickets (200) |
|---|---|---|
| Examples | 149 | 200 |
| Valid-JSON rate | pending | pending |
| Category accuracy | pending | pending |
| Urgency accuracy | pending | pending |
| Label accuracy (category + urgency) | pending | pending |

| Run fact | Value |
|---|---|
| Base model setting | the notebook's `BASE_MODEL` (see the kit's `models.md`) |
| Steps done | pending |
| Final training loss / validation loss | pending |
| Training minutes / whole run | pending |
| GPU | pending |
| q4_k_m / q8_0 file size | pending |

## Copy into your run log

On the reference route, `finetune/RUN-LOG.md` takes its `## Settings`, `## Loss`, `## Time and GPU` and
`## Validation` from `run_summary.md` and `loss_table.md` in the release. Write at the top: "Reference adapter
`ticketsort-adapter-2026-12`, not my own run", and why your own run did not happen. `## What I would change` is still
yours: read the loss table and say what you would try first.

## How it is made (kit team)

1. Make the data: `uv run make_reference_data.py --out reference-data` (prints the counts; check `REPORT.md`).
2. On Kaggle: upload `reference-data/train.jsonl`, `val.jsonl` and `test.jsonl` as a private dataset; import
   `ticketsort_lora.ipynb`; Accelerator **GPU T4 x2**, Internet on; **Add Input** the dataset; set `RUN_NAME = "reference"`;
   **Save Version** with **Save & Run All**.
3. Download the version's output. Zip `adapter/` as `ticketsort-adapter.zip`; keep the two GGUF files, `run_summary.md`,
   `loss_table.md`, both prediction files and the data `REPORT.md`; write `SHA256SUMS.txt` (`sha256sum * > SHA256SUMS.txt`).
4. Put the files in `out/kit-release/ticketsort-adapter-2026-12/` of the course workspace (never in `kit/`), fill in the
   tables above from `run_summary.md`, and remove the status note.
5. Check the `Modelfile` route on a laptop: `ollama create ticketsort-small -f Modelfile`, then one curl answer to
   `/v1/chat/completions` with `"reasoning_effort": "none"` and no system message; it must be the JSON label.
