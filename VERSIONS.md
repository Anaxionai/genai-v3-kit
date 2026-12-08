# Versions

The tools, images and libraries the course uses, and the version of each.
Briefs never name versions: when a version matters, a task says "the version in the kit's `VERSIONS.md`" and you look it up here. The model names are in [`models.md`](models.md).
**Checked on 25 November 2026** against each project's package registry or release page (PyPI's JSON API, the npm registry, Docker Hub, GitHub releases, nodejs.org, the Docker Desktop release notes, Google's Cloud SDK channel).

How to read the tables:

- **Pinned** means: use exactly this version. The kit's own files use it (`lab/compose.yaml`, `hello/ask.py`, the notebook), or a newer version is known to break.
- **Course version** means: install this version. A newer patch release (the last number) is fine.
- **Tested** means: the version the course was checked with. Add it with `uv add "<package>==<version>"`; your project's `uv.lock` then keeps exactly that version.

## Python

| Thing | Version | Kind | Notes |
|---|---|---|---|
| Python | **3.12** (3.12.16 on 25 Nov 2026) | course version | The newest Python every library below supports (NeMo Guardrails stops below 3.14; Unsloth, vLLM and Presidio below 3.15). In every project run `uv python pin 3.12` once: it writes `.python-version`, so uv never picks a newer Python. `uv init --bare --python 3.12 <name>` makes a project |

## On your laptop (Windows)

[`setup/windows.md`](setup/windows.md) installs these.

| Tool | Version | Kind | Notes |
|---|---|---|---|
| Windows | 11, version 23H2 or newer | minimum | Docker Desktop needs 23H2 (build 22631) or newer |
| Git for Windows (Git Bash) | 2.56.1 | course version | Released 10 Nov 2026. Any 2.45 or newer works |
| VS Code | the newest | — | It updates itself |
| uv | 0.13.10 | course version | Released 24 Nov 2026. 0.12 or newer works |
| Docker Desktop | 4.100.1 | course version | Released 23 Nov 2026, with the WSL 2 engine. Free under the Personal plan for individual learning |
| Docker Compose | v5 (comes with Docker Desktop) | tested | Use `docker compose` (with a space). Tested with v5.7.0 |
| Ollama for Windows | 0.40.18 | course version | Released 24 Nov 2026 |
| Node.js | 26.13.1 LTS ("Lithium") | course version | Only for the MCP Inspector and promptfoo (`npx`). `winget install OpenJS.NodeJS.LTS` installs it. 24.22.3 LTS also works |
| Google Cloud CLI (`gcloud`) | 594.0.1 | course version | P11 and CP4 only; [`cloud/budget.md`](cloud/budget.md) installs it |

## Python libraries

Every one of them supports Python 3.12. The module that first uses each one is in the last column.

**Newer releases seen working (course walkthroughs, 8 December 2026).** A plain `uv add <package>` installs the newest release, not the version in these tables. These newer ones ran through the course's tasks with no change: `google-genai` 3.8.0, `docling` 2.157.0, `gradio` 6.33.0, `rapidocr` 3.10.1 (its PP-OCRv6 models make different OCR mistakes from 3.10.0) and `ollama` 0.6.5. If a newer release breaks a step, pin the version in the table with `uv add "<package>==<version>"`.

### Models and the API

| Package | Tested | Notes | First used |
|---|---|---|---|
| `google-genai` | 3.6.1 | The Gemini API library (`from google import genai`): `client.interactions.create`, `client.aio`, `client.models.embed_content`, `client.models.count_tokens`. Needs Python 3.11 or newer | LP |
| `pydantic` | 2.14.4 | Models for structured output, settings and request bodies | LP |
| `python-dotenv` | 1.2.4 | Reads `.env` into the environment. `uv run --env-file .env ...` does the same without a library | LP |
| `ollama` | 0.6.3 | The Python library for a local Ollama | P1 |
| `openai` | 3.59.0 | Only to call Ollama's OpenAI-compatible API (`base_url="http://localhost:11434/v1"`) | P9 |
| `httpx` | 0.28.1 | HTTP client; FastAPI's `TestClient` needs it | MAP |

### Building apps

| Package | Tested | Notes | First used |
|---|---|---|---|
| `fastapi` | 0.165.0 | Install as `fastapi[standard]` (adds `uvicorn` and `fastapi dev`). Has `fastapi.sse` (`EventSourceResponse`, `ServerSentEvent`) for streaming answers | MAP |
| `uvicorn` | 0.54.0 | Comes with `fastapi[standard]` | MAP |
| `pyjwt` | 2.15.1 | Sign-in tokens (`import jwt`), as in FastAPI's own security tutorial | P11 |
| `pwdlib` | 0.4.2 | Password hashing; install as `pwdlib[argon2]` | P11 |
| `gradio` | 6.32.0 | A quick web page for a demo | P7 |
| `mcp` | 2.3.0 | **Pinned.** The official MCP Python SDK, version 2. Install as `mcp[cli]==2.3.0`. `from mcp.server import MCPServer`; version 1 tutorials (`FastMCP`, `inputSchema`) do not match. See [`mcp/README.md`](mcp/README.md) | P3 |
| `langgraph` | 1.2.24 | The agent graph in RefundDesk | P6 |
| `langgraph-checkpoint-postgres` | 3.2.1 | LangGraph's checkpointer and store in PostgreSQL (the lab's `refunddesk` database) | P6 |
| `langgraph-checkpoint` | 4.3.2 | Comes with the two above; listed because the checkpointer's behaviour depends on it | P6 |
| `langchain` | 1.5.2 | Lesson only (its `create_agent` runs on LangGraph) | P6 |
| `pydantic-ai` | 2.74.0 | Lesson and a Stretch rebuild only | P6 |
| `google-adk` | 2.15.1 | Lesson and a Stretch rebuild only | P6 |

### Data, search and documents

| Package | Tested | Notes | First used |
|---|---|---|---|
| `scikit-learn` | 1.9.1 | The spam classifier (MAP) and TicketSort's baseline (P1): TF-IDF and logistic regression | MAP |
| `numpy` | 2.5.5 | Cosine similarity by hand | P2 |
| `matplotlib` | 3.11.2 | Charts in DataDesk | P4 |
| `chromadb` | 1.5.9 | The vector store in DocAnswer. `chroma/` is in `.gitignore` | P2 |
| `psycopg` | 3.3.9 | PostgreSQL from Python. `uv add "psycopg[binary]==3.3.9"`. Smart App Control blocks the binary build: turn it off or use the dev container ([`setup/windows.md`](setup/windows.md)) | P4 |
| `pgvector` | 0.5.1 | pgvector types for psycopg (`from pgvector.psycopg import register_vector`) | P5 |
| `sqlglot` | 30.35.0 | Parsing SQL to check it before it runs | P4 |
| `docling` | 2.153.0 | PDF to Markdown with headings and tables. Large: on 8 GB laptops use `pymupdf` instead | P5 |
| `pymupdf` | 2.1 | Light PDF text extraction (AGPL-3.0: fine for course work) | P5 |
| `sentence-transformers` | 6.3.0 | The re-ranker (a small cross-encoder) | P5 |
| `torch`, `torchvision` | 2.15.0, 0.29.2 (the `+cpu` builds) | PyTorch, which sentence-transformers and docling need. **Install the CPU-only build**: see "CPU-only PyTorch" below | P5 |
| `pypdfium2` | 5.15.2 | PDF pages to images | P7 |
| `rapidocr` | 3.10.0 | Local OCR (text from images), the offline route | P7 |
| `onnxruntime` | 1.32.0 | Runs RapidOCR's models. A native library: if Windows blocks it, see Smart App Control in [`setup/windows.md`](setup/windows.md) | P7 |
| `pillow` | 13.0.0 | Image files | P7 |
| `faster-whisper` | 1.2.1 | Speech to text on your laptop (CPU) | P8 |
| `av` | **18.1.1** | **Pinned: 18.1.1 or lower.** faster-whisper 1.2.1 fails with `av` 19.x (`TypeError: open() got an unexpected keyword argument 'metadata_errors'`, seen 25 Nov 2026 with 19.0.0 and 19.0.2). Add it yourself: `uv add faster-whisper==1.2.1 "av==18.1.1"` | P8 |
| `jiwer` | 4.0.0 | Word error rate | P8 |
| `openpyxl` | 3.1.5 | **Pinned inside** `data/shop/get_retail.py` (reads the Online Retail II Excel file); `uv run` installs it for that script only, nothing to add | P4 |
| `reportlab` | 5.1.0 | **Maintainers only**, never installed by students: pinned inside `data/handbook/make_pdfs.py` (with `matplotlib` 3.11.2 for its font), which rebuilds the handbook PDFs | none |

### Evaluation, tracing and safety

| Package | Tested | Notes | First used |
|---|---|---|---|
| `pytest` | 9.2.0 | Run as `uv run python -m pytest -q` | LP |
| `pytest-cov` | 7.1.0 | Test coverage: `uv run python -m pytest -q --cov=.` | P1 |
| `ruff` | 0.17.6 | Lint and format: `uv run ruff check .` | P1 |
| `deepeval` | 4.3.6 | Released 25 Nov 2026 (4.3.5 also works). Needs Python below 4.0. Its Gemini judge sends `temperature`: switch it off as [`models.md`](models.md) shows (checked on 4.3.6) | P2 |
| `arize-phoenix-otel` | 0.17.3 | `from phoenix.otel import register`: sends traces to the lab's Phoenix | P6 |
| `arize-phoenix-client` | 3.8.0 | `from phoenix.client import Client`: reads spans back from Phoenix ([`lab/phoenix.md`](lab/phoenix.md)) | P6 |
| `opentelemetry-sdk`, `opentelemetry-api` | 1.45.2 | OpenTelemetry for Python | P6 |
| `opentelemetry-exporter-otlp-proto-http` | 1.45.2 | Sends spans over HTTP to `PHOENIX_COLLECTOR_ENDPOINT` | P6 |
| `openinference-semantic-conventions` | 0.1.47 | The attribute names Phoenix reads (`openinference.span.kind`, `llm.token_count.*`) | P6 |
| `arize-phoenix` | 22.0.1 | The Phoenix server as a Python package. The course runs it from the lab image instead (below) | P6 |
| `presidio-analyzer`, `presidio-anonymizer` | 2.2.366 | Finding and masking personal data. Needs a spaCy English model (below). See [`safety/README.md`](safety/README.md) | P10 |
| `spacy` | 3.8.18 | Comes with Presidio | P10 |
| `en_core_web_sm` (spaCy model) | 3.8.0 | **Pinned.** The small English model the course gives Presidio, about 13 MB. Add it as a wheel so `uv sync` keeps it: `uv add "en_core_web_sm @ https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl"` ([`safety/README.md`](safety/README.md)) | P10 |
| `nemoguardrails` | 0.25.0 | Stretch task only. Needs Python 3.11 to 3.13 | P10 |
| `litellm` | 1.111.0 | Stretch only (you write the router yourself) | P9 |

### Fine-tuning (only inside the Kaggle or Colab notebook)

| Package | Version | Kind | Notes |
|---|---|---|---|
| `unsloth` | 2026.11.12 | pinned | Needs an NVIDIA GPU, so it runs in the notebook, never on your laptop |
| `trl` | 1.15.0 | pinned | **Not the newest (1.19.0):** Unsloth 2026.11.12 accepts `trl` up to 1.15.0 |
| `transformers` | 5.17.0 | pinned | **Not the newest (5.24.1):** Unsloth 2026.11.12 accepts `transformers` up to 5.17.0 |
| `peft` | 0.22.0 | pinned | |
| `bitsandbytes` | 0.50.2 | tested | 4-bit loading in the notebook |
| `vllm` | 0.34.0 | tested | Stretch only, on the notebook GPU (Linux wheels only) |

The notebook ([`finetune/`](finetune/README.md)) installs its own pinned set; if its first cell pins something else, the notebook wins.

## CPU-only PyTorch (P5 onwards)

docling and sentence-transformers need PyTorch. From PyPI, `uv` locks PyTorch's **CUDA** build for Linux: dozens of large `nvidia-*` packages that your GitHub Actions runs and your Docker image (P11) would download for nothing. The course uses PyTorch's CPU-only build everywhere. Add these lines to your project's `pyproject.toml` **before** you add the libraries:

```toml
[[tool.uv.index]]
name = "pytorch-cpu"
url = "https://download.pytorch.org/whl/cpu"
explicit = true

[tool.uv.sources]
torch = [{ index = "pytorch-cpu" }]
torchvision = [{ index = "pytorch-cpu" }]
```

Then add `torch` and `torchvision` **by name**, with the library that needs them:

```bash
uv add torch torchvision sentence-transformers
```

Why by name: uv applies `[tool.uv.sources]` only to a project's **direct** dependencies. If `torch` arrives only through sentence-transformers or docling, uv ignores the source and locks the CUDA build from PyPI (seen at the build: 43 `nvidia-*` packages). Checked on 25 November 2026 with uv 0.13.7 on Windows: with the lines above, `uv add --no-sync torch torchvision sentence-transformers` locked `torch 2.15.0+cpu` and `torchvision 0.29.2+cpu` with **0** `nvidia-*` packages (`grep -c '^name = "nvidia' uv.lock` prints `0`). On macOS uv takes the normal PyPI build, which is CPU-only there anyway.

## npm packages (run with `npx`, nothing to install)

| Package | Tested | Notes |
|---|---|---|
| `promptfoo` | 0.126.0 | `npx promptfoo@0.126.0 eval`. Needs Node.js 22.22.0 or newer. See [`eval/README.md`](eval/README.md) |
| `@modelcontextprotocol/inspector` | 2.16.0 | The MCP Inspector: `npx @modelcontextprotocol/inspector@2.16.0 uv run server.py`. Needs Node.js 22.23.4+, 24.22.1+ or 26.12.1+ |

## Images and protocols

| Thing | Version | Kind | Notes |
|---|---|---|---|
| PostgreSQL with pgvector | `pgvector/pgvector:0.8.7-pg18-trixie` | pinned | In [`lab/compose.yaml`](lab/compose.yaml), and the same tag in a GitHub Actions `services:` block. PostgreSQL 18.7 with pgvector 0.8.7 (tag pushed 12 Nov 2026, confirmed on Docker Hub). PostgreSQL 19 came out on 19 Nov 2026: too new for the course |
| Arize Phoenix | `arizephoenix/phoenix:version-22.0.1` | pinned | In `lab/compose.yaml` (tag pushed 21 Nov 2026). See [`lab/phoenix.md`](lab/phoenix.md) |
| Mailpit | `axllent/mailpit:v1.34.0` | pinned | In `lab/compose.yaml`. Released 17 Nov 2026 |
| Ollama (container) | `ollama/ollama:0.40.18` | pinned | In `lab/compose.yaml` (only without native Ollama), and the same tag in a GitHub Actions `services:` block |
| k6 (load tests) | `grafana/k6:2.4.0` | pinned | P11: `MSYS_NO_PATHCONV=1 docker run --rm -i grafana/k6:2.4.0 run - < script.js` |
| Python in your own Dockerfiles | `python:3.12-slim` | course version | TaskPilot (P3), DocAnswer live (P11), the capstone |
| Cloud SQL for PostgreSQL (engine) | `POSTGRES_18`, pgvector 0.8.5 | course version | P11 [`cloud/cloud-run.md`](cloud/cloud-run.md) part 1; the extension is `vector` in SQL (read 26 Nov 2026) |
| Cloud SQL Auth Proxy | `gcr.io/cloud-sql-connectors/cloud-sql-proxy:2.28.1` | pinned | P11 [`cloud/cloud-run.md`](cloud/cloud-run.md) part 7, route B (released 23 Nov 2026) |
| uv in your Dockerfiles | `ghcr.io/astral-sh/uv:0.13.10` | pinned | `COPY --from=ghcr.io/astral-sh/uv:0.13.10 /uv /uvx /bin/` (uv's Docker guide). The tag exists on GitHub's registry (checked 25 Nov 2026) |
| Python and uv in one image | `ghcr.io/astral-sh/uv:python3.12-bookworm-slim` | tested | Runs one script in a container: [`setup/windows.md`](setup/windows.md) |
| MCP specification | revision `2026-07-28` | course version | The current revision on modelcontextprotocol.io; the SDK and the Inspector above speak it |
| OpenTelemetry GenAI conventions | status "Development" | — | Still changing: [`lab/phoenix.md`](lab/phoenix.md) lists the attribute names the course uses |

## GitHub Actions

| Action | Version | Notes |
|---|---|---|
| `actions/checkout` | `v7` (7.0.1) | `uses: actions/checkout@v7` |
| `astral-sh/setup-uv` | `v10.4.0` | `uses: astral-sh/setup-uv@v10.4.0` with `python-version: "3.12"`. Write the full tag: setup-uv publishes no `v10` major tag, so `@v10` fails with "Unable to resolve action" (seen with `act` on 2 Dec 2026) |

## Sources (read on 25 November 2026)

- PyPI: `https://pypi.org/pypi/<name>/json` for every Python package above (Unsloth's limits on `trl` and `transformers` are in its `requires_dist`).
- npm: https://registry.npmjs.org/promptfoo/latest and https://registry.npmjs.org/@modelcontextprotocol/inspector/latest
- Docker Hub: https://hub.docker.com/r/pgvector/pgvector/tags, https://hub.docker.com/r/arizephoenix/phoenix/tags, https://hub.docker.com/r/axllent/mailpit/tags, https://hub.docker.com/r/ollama/ollama/tags, https://hub.docker.com/r/grafana/k6/tags
- GitHub releases: astral-sh/uv, git-for-windows/git, ollama/ollama, axllent/mailpit, grafana/k6, actions/checkout, astral-sh/setup-uv
- Node.js: https://nodejs.org/dist/index.json · Docker Desktop: https://docs.docker.com/desktop/release-notes/ · Python: https://www.python.org/downloads/
- Google Cloud CLI: https://cloud.google.com/sdk/docs/release-notes · Cloud SQL Auth Proxy: https://github.com/GoogleCloudPlatform/cloud-sql-proxy/releases (read 26 Nov 2026) · spaCy models: https://github.com/explosion/spacy-models/releases
- MCP: https://modelcontextprotocol.io/specification/latest · OpenTelemetry GenAI: https://github.com/open-telemetry/semantic-conventions-genai
