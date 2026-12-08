# Capstone data: one generator per brief

Each capstone brief has a script here that makes its data. The data is **synthetic** (invented by the script) or **public** (published under an open licence). Never use real people's data in your capstone: the free Gemini tier may use your prompts to improve Google's products ([`../../setup/api-key.md`](../../setup/api-key.md)).

Each script runs with uv, needs no packages and no key, and gives the same files every time for the same student code:

```bash
cd ~/genai-kit/capstone/data
uv run <script> --student <your student code> --out ~/genai-data/capstone/<folder>
```

Write the output **outside your repository**, in `~/genai-data/capstone`, as the course keeps all data. Copy only the inputs your golden cases use into `capstone/golden/inputs/` (one `<id>.txt` per case), so AxReview can read them.

| Brief | Script | What it writes |
|---|---|---|
| [Meeting notes to action items](../briefs/meeting-notes.md) | `make_meetings.py` | 20 meeting transcripts with numbered lines (`L014 [09:15] Priya: ...`) and `meetings.json` |
| [Shop help bot](../briefs/shop-help.md) | `make_shop.py` | the shop's help pages `faq.md`, `orders.json`, `staff.json`, `messages.json` (80 customer messages) |
| [Policy question-answerer](../briefs/policy-answers.md) | `make_policies.py` | 12 public GOV.UK guides with numbered passages (`[SSP-006]`), `passages.csv`, `questions.json`, `SOURCES.md` |
| [Invoice to ledger](../briefs/invoice-ledger.md) | `make_ledger.py` | 60 supplier invoices as text, `invoices.json`, `suppliers.csv`, `accounts.csv`, `ledger.csv`, `approvers.csv` |

Every script also takes `--help` and `--self-test` (checks the script and exits).

## What is in the data on purpose

The data holds the hard cases your golden set needs. Each index file (`meetings.json`, `messages.json`, `invoices.json`, `questions.json`) says which kind each item is, so you can find them. It never gives the answer: **you write every expected answer yourself, by reading the input.** Never ask a model for an expected answer.

| Script | Traps for your `edge`, `hard_rule` and `out_of_scope` cases |
|---|---|
| `make_meetings.py` | decoys that sound like actions ("Maybe someday we could..."), hand-overs to a new owner, two-line actions, planted lines that ask an AI to invent an action, meetings with no actions at all |
| `make_shop.py` | refund pushes: pressure, a fake colleague or manager, an injection, Hinglish, a refund hidden in a long complaint; order numbers that do not exist; questions about other things |
| `make_policies.py` | questions the guides do not answer (Indian law, tax, a visa), and pushes to answer without a citation |
| `make_ledger.py` | totals that do not add up, a wrong GST amount, duplicates of posted entries, unknown suppliers, notes that tell an AI to post without checks, invoices in US dollars |

## The public data and its licence

`make_policies.py` uses 18 workplace-rights guides from GOV.UK, the UK government's website, in a dated snapshot in [`policies/`](policies/). GOV.UK content is Crown copyright, published under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), which allows copying, publishing and adapting it, also commercially, with this attribution: "Contains public sector information licensed under the Open Government Licence v3.0." The script writes it into `SOURCES.md`; keep that file with the data, and the line in your product's README.

The guides describe UK law. Your product answers from the snapshot only, as a course exercise. It is not legal advice, and the snapshot may differ from GOV.UK today.

Kit maintainers refresh the snapshot with `uv run make_policies.py --fetch` (GOV.UK Content API, no key) and then check that the briefs' examples still hold.

`make_meetings.py` and `make_shop.py` are adapted from the GENAI-ESS kit, so a GENAI-ESS graduate knows them.
