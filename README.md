# GENAI-V3 course kit

This is the course kit for **GENAI-V3, the Gen AI engineering track** (28 weeks).
It holds what your tasks need beyond your own code: the laptop, API-key and Kaggle guides, the model list, a ready-made first script, the lab (PostgreSQL with pgvector, Phoenix, Mailpit and Ollama in Docker), the MCP, evaluation and safety guides, synthetic practice data, the fine-tuning notebook, the Guided starters, the cloud guides and the capstone briefs.
Your task briefs link to files in this kit.

## Get the kit

Run this once, in Git Bash, in Launchpad week 2:

```bash
git clone https://github.com/Anaxionai/genai-v3-kit.git ~/genai-kit
```

This makes the folder `~/genai-kit`, which is `C:\Users\<your name>\genai-kit` on Windows.
Keep it next to your course repository, never inside it.

Check it: `ls ~/genai-kit` lists `README.md`, `VERSIONS.md`, `models.md`, `setup`, `hello`, `lab` and the other folders below.

On day 1, before you have Git, you only need [`hello/`](hello/README.md): its README shows how to download the one script you run.

## Update the kit

When a task says "pull the kit", run:

```bash
git -C ~/genai-kit pull
```

Do not change the kit's files. Copy a file into your own repository first, then change your copy.
If `git pull` says your local changes would be overwritten, run `git -C ~/genai-kit restore .`. It undoes your changes to the kit's files. Then pull again.

Every command in the kit is written for **Git Bash**, unless it says PowerShell. [`setup/windows.md`](setup/windows.md) sets it up.

## What is in the kit

| Path | What it is | Used in |
|---|---|---|
| `README.md` | This file | the whole course |
| `VERSIONS.md` | The version of every tool, library and image the course uses, with the date it was checked | the whole course |
| `models.md` | **The model contract**: the value of every model setting in your `.env`, prices, free-tier limits, models not to use, and tested examples of every kind of call. Briefs never name a model: they link here | the whole course |
| `LICENSE` | The MIT licence for the kit's own code and text | — |
| `setup/windows.md` | Windows 11 laptop setup, day 1, day 2 and week 2: VS Code, uv, Git Bash, Python 3.12, Smart App Control, WSL 2, Docker Desktop, Ollama, Node.js; notes for 8 GB laptops | Launchpad, P1 onwards |
| `setup/api-key.md` | Your free Gemini API key: getting it, keeping it in `.env`, what the free tier does with your prompts, rate limits and `429` | Launchpad day 1 |
| `setup/kaggle.md` | A Kaggle account with phone verification, a GPU notebook, the weekly GPU quota; no Hugging Face account needed (both base models are ungated); Colab as the fallback | Launchpad week 2, P9 |
| `setup/coding-agent.md` | Using a coding agent safely in the capstone, and the `AGENT_LOG.md` entry | CP3, CP4 |
| `.devcontainer/` | The dev container: Linux with uv, Python 3.12 and Docker, for a laptop where Smart App Control blocks Python | Launchpad week 2, when needed |
| `try-it.md` | Free sites where you practise each new idea in the browser | learn cards |
| `hello/` | `ask.py`: the day 1 script that sends one prompt and prints the answer, the token counts and the time; `--count` counts tokens without asking the model | Launchpad onwards |
| `lab/` | The lab Compose file (project `genai-lab`): PostgreSQL 18 with pgvector, Arize Phoenix, Mailpit, Ollama, one profile at a time; `phoenix.md` for tracing | map week, P3 onwards |
| `mcp/` | Running an MCP server in Python, and connecting the MCP Inspector and a client to it | P3, P4, P6 |
| `eval/` | DeepEval (with the judge model) and promptfoo: when to use which | P2, P11 |
| `safety/` | The guard model in Ollama, Presidio for personal data, NeMo Guardrails | P10 |
| `data/` | Synthetic practice data and the generators: reviews, photos, spam, the map week's shop table, tickets, the company handbook, the calendar, the online shop, refunds, invoices and support calls | the whole course |
| `finetune/` | The fine-tuning notebook for Kaggle (and Colab) and the reference adapter | P9 |
| `cloud/` | Google Cloud: the budget alarm, Cloud Run and the teardown | P11, CP4 |
| `problem-sessions/` | The weekly Python problem sessions, weeks 5 to 27 | weekly sessions |
| `starters/` | The Guided starters: a starting point for each project, for students on the Guided level | P1 to P11 |
| `capstone/` | How the capstone works, the plan templates, four briefs and their data generators | CP1 to CP4 |

## Release assets: the large files

Two sets of files are too large for Git. They are attached to releases of this repository, at https://github.com/Anaxionai/genai-v3-kit/releases:

| Release tag | What it holds | Used in | How you get it |
|---|---|---|---|
| `calls-2026-12` | The 30 recorded support calls (audio), with their true transcripts and labels | P8 | `uv run --no-project python ~/genai-kit/data/calls/get_calls.py --out ~/genai-data/calls` (see [`data/calls/README.md`](data/calls/README.md)) |
| `ticketsort-adapter-2026-12` | The reference LoRA adapter and its GGUF files, with the training log | P9, when your own GPU run fails | [`finetune/reference/README.md`](finetune/reference/README.md) shows the download command |

You can also download any file by hand: open the release page, then select the file under **Assets**.
Never commit these files (or any model weights) to your own repository: `.gitignore` lists `*.gguf`, `*.safetensors` and `models/`.

## Running the kit's Python scripts

Most scripts in the kit start with a `# /// script` block that lists the Python version and libraries they need, so `uv run` sets everything up by itself. For example:

```bash
uv run ~/genai-kit/hello/ask.py "Explain a token in one sentence."
uv run ~/genai-kit/data/tickets/make_tickets.py --student <your student id> --out data/tickets.csv
```

The data generators use only Python's standard library, and the same `--student` id always gives the same data.

## Your API key and your data

- Your Gemini API key lives in a `.env` file and **never** in Git. The kit's `.gitignore` already ignores `.env`; your own repository's `.gitignore` must too. See [`setup/api-key.md`](setup/api-key.md).
- On the free tier, Google may read and use what you send. Every dataset in this kit is made up for that reason. **Never send personal data** to a model in this course: not your own resume, not anyone's real messages, not real customer records. Your capstone uses synthetic or public data only.

## Line endings

The kit's `.gitattributes` file makes Git check out every text file with LF line endings, on Windows too.
Scripts, SQL, Compose files and data files then work the same in Git Bash and inside Linux containers. Do not convert them to CRLF.

## Licence and attribution

- **The kit's own code and text** are under the MIT licence: see [`LICENSE`](LICENSE). That covers the scripts, data generators, notebooks, configuration files and guides written for the kit.
- **Datasets.** Each dataset's licence is in its own README under `data/`. Most are made up by the kit (the tickets, the online shop's returns, the company "Fernhill Software" and its handbook, the calendar, the refund cases, the invoices, the support calls): any likeness to a real company or person is chance, and you may use them freely. The online shop's orders come from the public **Online Retail II** dataset (UCI Machine Learning Repository, CC BY 4.0); [`data/shop/README.md`](data/shop/README.md) has the citation.
- **Tools, images and models** keep their own licences. Docker Desktop is free under the Personal plan for individual learning, and for small businesses with fewer than 250 employees and less than $10 million in yearly revenue. Gemini and Google AI Studio are Google products, used under Google's terms. Each open model has its own licence, linked from [`models.md`](models.md).
- Company and product names belong to their owners.
