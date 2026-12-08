# Tracing with OpenTelemetry and Arize Phoenix

A **trace** is the record of one request through your app: one **span** for each step (the whole request, the search, each model call, each tool), with its start, its length and its **attributes** (tokens, model, inputs and outputs). OpenTelemetry is the standard way to make spans in Python; **Arize Phoenix** collects them and shows them as a tree. P3 wrote its own JSON Lines trace; from P6 your apps send OpenTelemetry spans to Phoenix in the lab.

Checked on 25 November 2026 with the image `arizephoenix/phoenix:version-22.0.1` from [`compose.yaml`](compose.yaml) and the Python packages below: one trace sent with the OpenTelemetry packages, one with `phoenix.otel`, both read back from Phoenix's API.

## 1. Start Phoenix

In Git Bash:

```bash
cd ~/genai-kit/lab
docker compose --profile trace up -d                    # Phoenix alone
docker compose --profile db --profile trace up -d       # with the database (P6 RefundDesk, P11 DocAnswer)
curl -s http://localhost:6006/healthz                   # prints OK when Phoenix is ready (up to a minute the first time)
```

Open http://localhost:6006. You see the **Projects** page with a `default` project. Traces are kept in the `genai-lab_phoenix-data` volume until `docker compose --profile trace down -v`.

**Sign-in is off in the lab.** Phoenix 22 asks for a sign-in whenever it listens beyond `localhost`, which it does inside a container; without the lab's setting every span is refused with `401 Unauthorized` (`Failed to export spans batch code: 401`). The lab's `compose.yaml` sets `PHOENIX_ENABLE_AUTH: "false"`, which is safe because its ports are published on `127.0.0.1` only. If you see `401`, pull the kit (`git -C ~/genai-kit pull`) and start the profile again. Never switch sign-in off on a Phoenix that others can reach.

## 2. The packages and the setting

```bash
uv add arize-phoenix-otel arize-phoenix-client
```

at the versions in [`../VERSIONS.md`](../VERSIONS.md). `arize-phoenix-otel` brings the OpenTelemetry SDK and the HTTP exporter with it. Add one line to `.env`:

```bash
PHOENIX_COLLECTOR_ENDPOINT=http://127.0.0.1:6006/v1/traces
```

## 3. Send spans

The short way, with `phoenix.otel`:

```python
# tracing.py: send spans to the lab's Phoenix.
import os

from phoenix.otel import register

tracer_provider = register(
    project_name="refunddesk",                                  # one Phoenix project per product
    endpoint=os.environ.get("PHOENIX_COLLECTOR_ENDPOINT", "http://127.0.0.1:6006/v1/traces"),
    batch=True,
)
tracer = tracer_provider.get_tracer("refunddesk")

with tracer.start_as_current_span("case") as case:              # the parent span: one whole request
    case.set_attribute("openinference.span.kind", "CHAIN")
    case.set_attribute("input.value", "Order 581475 arrived broken")
    with tracer.start_as_current_span("check_policy") as llm:   # a child span: one model call
        llm.set_attribute("openinference.span.kind", "LLM")
        llm.set_attribute("llm.model_name", os.environ.get("CHAT_MODEL", ""))
        llm.set_attribute("llm.token_count.prompt", 812)        # from interaction.usage.total_input_tokens
        llm.set_attribute("llm.token_count.completion", 64)     # from interaction.usage.total_output_tokens
    with tracer.start_as_current_span("lookup_order") as tool:  # a second child: one tool
        tool.set_attribute("openinference.span.kind", "TOOL")
    case.set_attribute("output.value", "Refund proposed: 12.50")
    print("trace id:", format(case.get_span_context().trace_id, "032x"))

tracer_provider.shutdown()  # in a short script: send the last spans before the program ends
```

`register` also reads `PHOENIX_COLLECTOR_ENDPOINT` by itself when you leave `endpoint` out. It prints a short banner the first time.

The same with the plain OpenTelemetry packages (`opentelemetry-sdk` and `opentelemetry-exporter-otlp-proto-http`), when you want to see every piece:

```python
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

provider = TracerProvider(resource=Resource.create({"openinference.project.name": "docanswer"}))
provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint=os.environ["PHOENIX_COLLECTOR_ENDPOINT"])))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("docanswer")
```

In a FastAPI app, set up the tracer once when the app starts, and call `provider.shutdown()` only when it stops.

## 4. The attribute names the course uses

The OpenTelemetry **GenAI semantic conventions** (the official names for model calls) are still marked **"Development"**: names may change. Phoenix reads the **OpenInference** names, so the course sets those, and may add the GenAI names beside them.

| Attribute | Value | On which span |
|---|---|---|
| `openinference.span.kind` | `CHAIN` (a whole request or a step of your own), `LLM` (a model call), `TOOL` (a tool call), `RETRIEVER` (a search), `AGENT` (an agent run) | every span |
| `input.value`, `output.value` | the text in and out (synthetic data only) | `CHAIN`, `TOOL` |
| `llm.model_name` | the model setting's value | `LLM` |
| `llm.token_count.prompt`, `llm.token_count.completion` | input and output tokens from `interaction.usage` | `LLM` |
| `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.request.model`, `gen_ai.operation.name` | the GenAI names for the same facts (optional) | `LLM` |
| your own, such as `refund.amount`, `docanswer.sources` | anything you want to search by later | any |

Checked: Phoenix 22.0.1 also fills `llm.model_name` and `llm.token_count.*` from the `gen_ai.*` names when those are set, and then adds `llm.token_count.total`; with only the `llm.*` names it stores what you set.

## 5. Find a trace, the slowest span and the costliest span

In the Phoenix page:

1. Open your project (`refunddesk`). The **Traces** tab lists one row per request, newest first, with its latency and total tokens.
2. Select a row to open the trace: a tree of spans with each one's length. The longest bar is the **slowest span**.
3. Sort the **Spans** tab by latency (slowest) or by total tokens (costliest: tokens times the price in your `config.py`).
4. To find one trace by its id (your app logs it, and P11 stores it beside each answer), paste the id into the search box above the list. (The filter box's exact syntax was not clicked through on 25 Nov 2026; reading spans back from Python, below, always works.)

## 6. Read spans back from Python, and export a trace as text

Evidence for AxReview is text, not a screenshot. Read the spans with the Phoenix client and print one trace as an indented list:

```python
# trace_report.py: print the newest trace of a project as text.
from phoenix.client import Client

client = Client(base_url="http://127.0.0.1:6006")
spans = client.spans.get_spans(project_identifier="refunddesk", limit=200)  # newest first
newest = spans[0]["context"]["trace_id"]
trace = [s for s in spans if s["context"]["trace_id"] == newest]
by_id = {s["context"]["span_id"]: s for s in trace}


def depth(span):
    n = 0
    while span["parent_id"] in by_id:
        span, n = by_id[span["parent_id"]], n + 1
    return n


print("trace", newest)
for s in sorted(trace, key=lambda s: s["start_time"]):
    a = s["attributes"]
    tokens = f"in {a['llm.token_count.prompt']} out {a['llm.token_count.completion']}" if "llm.token_count.prompt" in a else ""
    print("  " * depth(s) + f"{s['name']} [{s['span_kind']}] {s['start_time'][11:23]} -> {s['end_time'][11:23]} {tokens}")
```

Output on 25 November 2026, for the example in section 3:

```text
trace a230e925a30de5b76d76688aa6c40b4a
case [CHAIN] 18:30:46.573 -> 18:30:46.576
  lookup_order [TOOL] 18:30:46.575 -> 18:30:46.575
  check_policy [LLM] 18:30:46.575 -> 18:30:46.575 in 812 out 64
```

Without Python, the same spans come as JSON from the API: `curl -s "http://localhost:6006/v1/projects/refunddesk/spans?limit=20"`. Each span has `name`, `context.trace_id`, `context.span_id`, `parent_id`, `span_kind`, `start_time`, `end_time`, `status_code` and `attributes`.

## 7. Laptops with 8 GB of memory

Phoenix used 490 to 670 MB (measured 25 Nov 2026, idle and after a few traces), PostgreSQL 55 to 85 MB. Running both is fine on 8 GB if you close browser tabs you do not need, keep Docker's memory limit from [`../setup/windows.md`](../setup/windows.md), and do not run a local model at the same time. Stop both at the end of the task: `docker compose --profile db --profile trace down`.

## Sources (read on 25 November 2026)

- Phoenix: https://arize.com/docs/phoenix (tracing, `phoenix.otel`, the client, self-hosting); the image's own `phoenix/config.py` for the sign-in rule
- OpenInference semantic conventions: https://github.com/Arize-ai/openinference/tree/main/spec
- OpenTelemetry GenAI conventions (status Development): https://github.com/open-telemetry/semantic-conventions-genai
