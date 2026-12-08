# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""make_reference_data.py: the training data of the kit's reference adapter, from the generator's true labels.

    uv run make_reference_data.py
    uv run make_reference_data.py --out reference-data --count 1500

It runs the kit's ticket generator twice:
  - `--student kit --count 1500 --batch train`: the training tickets (ids R0001...),
  - `--student kit`: the kit's own 200 test tickets (ids T0001...), which never enter training,
then removes exact repeats and any training ticket too close to a test ticket (word-set similarity 0.8 or
more, the same rule as P9's `clean_split.py`), splits 10% of each category into validation with
`random.Random(42)`, and writes three files in the fine-tuning data contract (see README.md):

    <out>/train.jsonl   about 1,350 examples, for training
    <out>/val.jsonl     about 150 examples, for validation loss and the notebook's validation numbers
    <out>/test.jsonl    the 200 test tickets, for the notebook's optional test numbers (never trained on)
    <out>/REPORT.md     counts, drops, the 10 closest train/test pairs, one example line

No model and no key: the labels are the generator's own true labels. Standard library only.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import re
import string
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

CATEGORIES = ["delivery", "damaged_or_wrong", "return", "refund", "payment",
              "account", "order_change", "product_question"]
URGENCIES = ["low", "medium", "high"]
COLUMNS = ["id", "text", "category", "urgency", "summary", "channel", "created_at", "order_id", "alt_category"]
LEAK_THRESHOLD = 0.8
VAL_SHARE = 0.1
SEED = 42

# The system instruction the reference adapter is trained with. A student's own run uses their best P1
# prompt instead; it goes in the Modelfile's SYSTEM line either way.
REFERENCE_SYSTEM = """You label support tickets for an online shop.
For each ticket, answer with one JSON object and nothing else:
{"category": "...", "urgency": "...", "summary": "..."}

category is exactly one of: delivery, damaged_or_wrong, return, refund, payment, account, order_change, product_question.
- delivery: where an order is (late, lost, tracking not moving, marked delivered but not received)
- damaged_or_wrong: damaged, broken, unsafe, wrong item, colour or size, or a part missing
- return: wants to send back or swap an item that is fine (does not fit, changed their mind)
- refund: money back (when it comes, how much, a refund not received)
- payment: a problem paying or charged wrongly (declined card, charged twice, discount code)
- account: sign-in, password, a possible break-in, email change, deleting the account, saved cards
- order_change: change or cancel an order that has not shipped, or move its delivery
- product_question: a question about a product (size, fit, use, care, stock, warranty, compatibility)
When two fit: money taken wrongly is payment; a damaged or wrong item is damaged_or_wrong; an order that
has not arrived is delivery unless they ask for their money back instead (refund); an unwanted item that
is fine is return.

urgency is low, medium or high, by impact on the customer, not tone of voice:
- high: money taken wrongly, a possible break-in, a safety problem, an order needed within two days
- medium: something went wrong and needs action, but nothing is at risk today
- low: questions and requests with no harm yet
summary is one sentence of at most 120 characters: what happened and what the customer wants, using only
facts from the ticket."""


def normalise(text: str) -> str:
    """Lower case, punctuation removed, spaces collapsed (as P9's clean_split.py)."""
    text = text.lower().translate(str.maketrans(string.punctuation, " " * len(string.punctuation)))
    return re.sub(r"\s+", " ", text).strip()


def word_set(text: str) -> set[str]:
    return set(normalise(text).split())


def jaccard(a: set[str], b: set[str]) -> float:
    return len(a & b) / len(a | b) if a or b else 1.0


def label_json(row: dict[str, str]) -> str:
    """The assistant answer: the label as compact JSON, keys in the contract's order."""
    label = {"category": row["category"], "urgency": row["urgency"], "summary": row["summary"]}
    return json.dumps(label, ensure_ascii=False, separators=(",", ":"))


def to_example(system: str, row: dict[str, str]) -> dict:
    return {"messages": [
        {"role": "system", "content": system},
        {"role": "user", "content": row["text"]},
        {"role": "assistant", "content": label_json(row)},
    ]}


def run_generator(generator: Path, out: Path, student: str, count: int | None, batch: str | None) -> list[dict]:
    cmd = [sys.executable, str(generator), "--student", student, "--out", str(out)]
    if count is not None:
        cmd += ["--count", str(count)]
    if batch:
        cmd += ["--batch", batch]
    done = subprocess.run(cmd, capture_output=True, text=True)
    if done.returncode != 0:
        sys.exit(f"The generator failed:\n{' '.join(cmd)}\n{done.stdout}\n{done.stderr}")
    with out.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    missing = [c for c in COLUMNS if rows and c not in rows[0]]
    if missing:
        sys.exit(f"{out.name}: the generator's CSV lacks the columns {missing}")
    return rows


def split(rows: list[dict], val_share: float = VAL_SHARE, seed: int = SEED) -> tuple[list[dict], list[dict]]:
    """Per category: shuffle with a fixed seed, put val_share of the rows in validation."""
    rng = random.Random(seed)
    train, val = [], []
    for category in CATEGORIES:
        group = [r for r in rows if r["category"] == category]
        rng.shuffle(group)
        n_val = round(len(group) * val_share)
        val += group[:n_val]
        train += group[n_val:]
    rng.shuffle(train)
    rng.shuffle(val)
    return train, val


def write_jsonl(examples: list[dict], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as f:
        for example in examples:
            f.write(json.dumps(example, ensure_ascii=False) + "\n")


def check_file(path: Path) -> list[dict]:
    """Every line is one example in the contract, and its answer is a valid label."""
    examples = []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        example = json.loads(line)
        roles = [m["role"] for m in example["messages"]]
        assert roles == ["system", "user", "assistant"], f"{path.name}:{n}: roles {roles}"
        label = json.loads(example["messages"][2]["content"])
        assert list(label) == ["category", "urgency", "summary"], f"{path.name}:{n}: keys {list(label)}"
        assert label["category"] in CATEGORIES, f"{path.name}:{n}: category {label['category']}"
        assert label["urgency"] in URGENCIES, f"{path.name}:{n}: urgency {label['urgency']}"
        assert 0 < len(label["summary"]) <= 120, f"{path.name}:{n}: summary length {len(label['summary'])}"
        examples.append(example)
    return examples


def table(rows: list[dict], key: str, values: list[str]) -> str:
    counts = Counter(r[key] for r in rows)
    return ", ".join(f"{v} {counts[v]}" for v in values)


def main() -> int:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description="Build the reference adapter's training data (no key needed).")
    parser.add_argument("--student", default="kit", help="generator id (default: kit)")
    parser.add_argument("--count", type=int, default=1500, help="training tickets to generate (default: 1500)")
    parser.add_argument("--out", default="reference-data", help="output folder (default: reference-data)")
    parser.add_argument("--generator", default=str(here.parent / "data" / "tickets" / "make_tickets.py"),
                        help="path to make_tickets.py (default: the kit's data/tickets/make_tickets.py)")
    parser.add_argument("--system-file", help="a text file with the system instruction (default: the built-in one)")
    args = parser.parse_args()

    generator = Path(args.generator)
    if not generator.exists():
        sys.exit(f"Cannot find the ticket generator at {generator}; pass --generator <path to make_tickets.py>")
    system = Path(args.system_file).read_text(encoding="utf-8").strip() if args.system_file else REFERENCE_SYSTEM
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        raw = run_generator(generator, Path(tmp) / "train_raw.csv", args.student, args.count, "train")
        test = run_generator(generator, Path(tmp) / "tickets.csv", args.student, None, None)

    start = len(raw)
    shared_ids = {r["id"] for r in raw} & {t["id"] for t in test}
    if shared_ids:
        sys.exit(f"Train and test ids overlap ({len(shared_ids)}, e.g. {sorted(shared_ids)[:3]}): fix the generator")
    test_norm = {normalise(t["text"]) for t in test}

    seen: set[str] = set()
    unique, repeats, exact_test = [], 0, 0
    for row in raw:
        key = normalise(row["text"])
        if key in test_norm:
            exact_test += 1
            continue
        if key in seen:
            repeats += 1
            continue
        seen.add(key)
        unique.append(row)

    test_sets = [(t, word_set(t["text"])) for t in test]
    kept, leaks, closest = [], [], []
    for row in unique:
        words = word_set(row["text"])
        score, nearest = max(((jaccard(words, s), t) for t, s in test_sets), key=lambda x: x[0])
        closest.append((score, row, nearest))
        (leaks if score >= LEAK_THRESHOLD else kept).append(row)
    closest.sort(key=lambda x: x[0], reverse=True)

    train, val = split(kept)
    write_jsonl([to_example(system, r) for r in train], out / "train.jsonl")
    write_jsonl([to_example(system, r) for r in val], out / "val.jsonl")
    write_jsonl([to_example(system, t) for t in test], out / "test.jsonl")

    # Self-check: read everything back.
    checked = {name: check_file(out / name) for name in ("train.jsonl", "val.jsonl", "test.jsonl")}
    user_texts = {name: {e["messages"][1]["content"] for e in ex} for name, ex in checked.items()}
    assert not user_texts["train.jsonl"] & user_texts["val.jsonl"], "a ticket is in both train and val"
    assert not user_texts["test.jsonl"] & (user_texts["train.jsonl"] | user_texts["val.jsonl"]), "a test ticket leaked"

    lines = [
        "# Reference data report",
        "",
        f"Generator: `{generator.name} --student {args.student} --count {args.count} --batch train`; "
        f"test set: `--student {args.student}` (200 tickets).",
        "",
        "| Step | Count |",
        "|---|---|",
        f"| Generated | {start} |",
        f"| Same text as a test ticket (dropped) | {exact_test} |",
        f"| Repeated text (dropped) | {repeats} |",
        f"| Similarity to a test ticket >= {LEAK_THRESHOLD} (dropped) | {len(leaks)} |",
        f"| Kept | {len(kept)} |",
        f"| train.jsonl | {len(train)} |",
        f"| val.jsonl | {len(val)} |",
        f"| test.jsonl (never trained on) | {len(test)} |",
        "",
        "| Split | Categories | Urgency |",
        "|---|---|---|",
        f"| train | {table(train, 'category', CATEGORIES)} | {table(train, 'urgency', URGENCIES)} |",
        f"| val | {table(val, 'category', CATEGORIES)} | {table(val, 'urgency', URGENCIES)} |",
        f"| test | {table(test, 'category', CATEGORIES)} | {table(test, 'urgency', URGENCIES)} |",
        "",
        "## The 10 closest train/test pairs (word-set similarity)",
        "",
        "| Similarity | Training ticket | Test ticket |",
        "|---|---|---|",
    ]
    for score, row, nearest in closest[:10]:
        lines.append(f"| {score:.2f} | {row['id']}: {row['text'][:70]} | {nearest['id']}: {nearest['text'][:70]} |")
    lines += ["", "## One example line (train.jsonl)", "", "```json",
              (out / "train.jsonl").read_text(encoding="utf-8").splitlines()[0], "```", ""]
    (out / "REPORT.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")

    print(f"Generated {start}; dropped {exact_test} same-as-test, {repeats} repeats, {len(leaks)} near test tickets.")
    print(f"Wrote {out / 'train.jsonl'} ({len(train)}), {out / 'val.jsonl'} ({len(val)}), "
          f"{out / 'test.jsonl'} ({len(test)}) and {out / 'REPORT.md'}.")
    print(f"Closest train/test similarity: {closest[0][0]:.2f}" if closest else "No training tickets kept.")
    print("Self-check passed: every line is valid, no ticket in two files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
