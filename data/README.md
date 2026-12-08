# The course data

Every dataset the course uses, where it comes from, its licence and the command that gives you your copy. Each folder's own `README.md` has the columns, how it was made and the traps the tasks rely on.

**Almost everything here is synthetic**: made up by the kit, with invented companies (Fernhill Software, its online gift shop), invented names and `.example` addresses, so you may send it to a free-tier model. The one public dataset is Online Retail II (real, anonymised sales of a UK shop, used under CC BY 4.0). **Never add personal data** to anything you send to a model.

## The rules for every generator

- **Your own copy.** A generator takes `--student <your student id>` (your portal id) and gives you your own data. The same id always gives the same data, so your mentor can make your exact file again; another student's id gives different data.
- **Run it with uv** from Git Bash: `uv run ~/genai-kit/data/<folder>/<script>.py ...`. Each script lists its own dependencies at the top (most use only Python's standard library), so it needs no project.
- **Outside Git.** Your data goes in your project's `data/` folder or in `~/genai-data/`, which your `.gitignore` keeps out of Git. Never commit generated data; make it again with the command.
- **Never edit the kit's files.** Copy first, then change your copy.

## The datasets

| Folder | What it is | Used in | Made by | Size | Command |
|---|---|---|---|---|---|
| [`reviews/`](reviews/README.md) | 60 messy product reviews for 4 products | Launchpad | written for the kit | 6 KB | `cp ~/genai-kit/data/reviews/messy_reviews.csv .` |
| [`photos/`](photos/README.md) | A receipt and a shop shelf, drawn by a script | Launchpad day 4 | drawn for the kit | 250 KB | download `receipt.jpg` and `shelf.jpg` from the browser |
| [`spam/`](spam/README.md) | 1,000 short messages labelled `spam` or `ham`, about 30% spam, with hard cases | map week (MAP) | `make_spam.py` (standard library) | 100 KB | `uv run python ~/genai-kit/data/spam/make_spam.py --student <id> --out data/messages.json` |
| [`map/`](map/README.md) | The `products` table (40 rows) for your first SQL | map week (MAP) | written for the kit | 4 KB | `docker exec -i genai-lab-postgres-1 psql -U genai -d map < ~/genai-kit/data/map/shop.sql` |
| [`tickets/`](tickets/README.md) | Support tickets with true labels: 200 test tickets, and new train tickets for fine-tuning | P1 TicketSort, P9 | `make_tickets.py` (standard library) | 60 KB (200), 400 KB (1,500) | `uv run ~/genai-kit/data/tickets/make_tickets.py --student <id> --out data/tickets.csv`; P9 adds `--count 1500 --batch train --out data/train_raw.csv` |
| [`handbook/`](handbook/README.md) | The Fernhill staff handbook: 40 policy documents as Markdown and as PDFs, the teams and users, the refund policy | P2 to P6, P11 | written for the kit | 2 MB | read in place (`HANDBOOK_DIR=~/genai-kit/data/handbook/docs`); P5 copies `pdf/` to `~/genai-data/pdf` |
| [`calendar/`](calendar/README.md) | One week of meetings for TaskPilot's calendar tool | P3 TaskPilot | written for the kit | 10 KB | `cp ~/genai-kit/data/calendar/calendar.json taskpilot/calendar.json` |
| [`shop/`](shop/README.md) | Online Retail II (two years of a UK online gift shop's sales) loaded into five tables, plus your returns table | P4 DataDesk, P6 | `get_retail.py` downloads it; `make_returns.py` | about 45 MB download | `uv run ~/genai-kit/data/shop/get_retail.py --out data`; `uv run ~/genai-kit/data/shop/make_returns.py --student <id>` |
| [`refunds/`](refunds/README.md) | 30 scripted refund requests with expected outcomes and paths, built from the shop's orders | P6 RefundDesk, P10 | `make_cases.py` | 20 KB | `uv run ~/genai-kit/data/refunds/make_cases.py --student <id> --out cases/cases.json` |
| [`invoices/`](invoices/README.md) | 100 invoices and receipts as photos, scans and PDFs, with the true fields | P7 | `make_invoices.py` | about 20 MB | `uv run ~/genai-kit/data/invoices/make_invoices.py --student <id> --out ~/genai-data/invoices` |
| [`calls/`](calls/README.md) | 30 recorded support calls with true transcripts and labels | P8 | released audio (`calls-2026-12`) | about 25 MB | `uv run --no-project python ~/genai-kit/data/calls/get_calls.py --out ~/genai-data/calls` |

The sizes are approximate. The folder READMEs give the exact commands, flags and outputs.

## Licences and credit

- **Synthetic data** (`reviews`, `photos`, `spam`, `map`, `tickets`, `handbook`, `calendar`, `refunds`, `invoices`, `calls`): made up by the kit and under the kit's MIT licence ([`../LICENSE`](../LICENSE)). The handbook PDFs embed the DejaVu Sans font (Bitstream Vera licence, free to embed and share).
- **Online Retail II** (`shop/`): Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D. CC BY 4.0. The course loads a changed copy (cleaned into tables, with made-up returns); [`shop/README.md`](shop/README.md) gives the full citation and what was changed.

## Your API key and this data

On the free tier, Google may read and use what you send. That is why the data is synthetic or public. It is safe to send any of it to a free-tier model; it is not safe to send your own or anyone else's personal data. Your capstone uses synthetic or public data only.
