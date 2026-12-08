# Capstone briefs

Pick one of these four briefs in CP1, or pitch your own idea (rules in [`../README.md`](../README.md#1-choose-a-brief-or-pitch-your-own)). Each brief is a small AI product for one kind of user, with one **hard rule** the product must never break. Each one reuses parts you built in the projects, so you start from your own code, not from zero.

| Brief | The product | Its hard rule | Main parts you reuse | Data |
|---|---|---|---|---|
| [Meeting notes to action items](meeting-notes.md) | ActionNotes: a meeting transcript in, the action items out, each with an owner, a due day and its source line | Every action item traces to a transcript line | CallNotes (P8), InvoiceScan's checked extraction (P7), DocAnswer live (P11) | `make_meetings.py`, synthetic |
| [Shop help bot](shop-help.md) | ShopHelp: answers a shop's customers from its help pages and order data, and hands refunds to a person | No refund without a person's confirmation | RefundDesk (P6, P10), DataDesk's tools (P4), DocAnswer (P5) | `make_shop.py`, synthetic |
| [Policy question-answerer](policy-answers.md) | PolicyAnswer: answers staff questions about workplace rights from a public document set | Every answer cites a passage, or refuses | DocAnswer Pro (P5), DocAnswer live (P11) | `make_policies.py`, public (GOV.UK, Open Government Licence) |
| [Invoice to ledger](invoice-ledger.md) | LedgerPost: reads supplier invoices and proposes ledger entries | Nothing posts to the ledger unless the totals cross-check or a person approves | InvoiceScan (P7), DataDesk (P4), RefundDesk's approval step (P6) | `make_ledger.py`, synthetic |

## What every brief gives you

- **The user and the job**: who uses the product, and what they want done.
- **The cost of a wrong answer**: what a false answer costs, what a missed answer costs, and which is worse. This decides your pass lines.
- **The hard rule** and how code (not only the prompt) enforces it. A test must be able to prove it.
- **A suggested architecture**, part by part, mapped to the seven required parts. It is a suggestion: your decision records in CP1 task 12 may choose differently.
- **The data and the exact command** that makes it with your student code.
- **Golden-case ideas** of each type: `normal`, `edge`, `hard_rule` and `out_of_scope`.
- **Example stories** to start from, and stretch ideas for after M3.

## Which one to choose

- Choose the job you can judge yourself. You write every expected answer by hand, so you must be able to say what a right answer is.
- Look at the hard rule. You will write at least 5 golden cases that try to break it, and an attack suite in CP3. Choose a rule you find interesting to defend.
- Check the reuse column. A brief that grows a product you liked, and that worked, saves you hours in week 24.
- If you built MeetingNotes or ShopHelp in GENAI-ESS, you may grow it into this brief if your plan review agrees. It must grow to five weeks of work and all seven required parts, and the counts and columns of this track's golden set apply.

All four products use **synthetic or public data only**. Never add real customers, real staff, real invoices or real meetings, and never your own personal data.
