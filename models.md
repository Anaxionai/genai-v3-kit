# Models: which model to use for each job

Task briefs never name a model. They name a setting in your `.env` file, such as `CHAT_MODEL`, and link here for its value. Keep each model name in **one place**: your `.env` file, read with `os.environ["CHAT_MODEL"]`. Never type a model name into your code.

**Checked on 25 November 2026** on Google's, Ollama's and Hugging Face's own pages (links at the bottom).
Model names change every few months. If a name below stops working (`404` or "model not found"), open the [models page](https://aistudio.google.com/docs/models), pick the model that replaced it, and tell your mentor so the kit can be updated.

**How the examples were checked.** Every Gemini example below was run on 25 November 2026 with `google-genai` 3.6.1 against a local stand-in for the Gemini API, which recorded the exact request each one sends; each example is marked **request shape checked**. They had not yet been run against Google's real API with a key when this page was written: the [free-tier limits](#free-tier-limits-measured) are marked **live check** for the same reason. The Ollama examples were run for real, on CPU, in the lab's `ollama` container.

## Your `.env` settings

| Setting | Value on 25 Nov 2026 | What it is for | From |
|---|---|---|---|
| `GEMINI_API_KEY` | your own key | Every Gemini call. [`setup/api-key.md`](setup/api-key.md) shows how to get it. Never committed | LP day 1 |
| `CHAT_MODEL` | `gemini-3.5-flash-lite` | **The chat model.** Every chat call: `ask.py`, labelling, answering, agents | LP day 1 |
| `SMALL_MODEL` | `gemini-3.1-flash-lite` | **The small model**: cheaper, where it is good enough. Also the judge when a big judge run does not fit your daily limit | P3 |
| `JUDGE_MODEL` | `gemini-4-hydrogen` | **The judge model.** A stronger model that grades answers (DeepEval, your own judges) and labels P9's training tickets | P1 |
| `EMBED_MODEL` | `gemini-embedding-2` | **The embedding model**, always at 768 dimensions | P2 |
| `VISION_MODEL` | `gemini-4-hydrogen` | **Image, PDF and audio input**: the day 4 photo, InvoiceScan, CallNotes | LP day 4 |
| `TTS_MODEL` | `gemini-3.8-flash-lite-tts` | **Text to speech**: CallNotes reads a summary aloud | P8 |
| `LOCAL_MODEL` | `qwen3.5:4b` on 16 GB, `qwen3.5:2b` on 8 GB | **The local chat model** in Ollama. See [Ollama models](#ollama-models-local-free-offline) | LP week 2 |
| `LOCAL_VISION_MODEL` | `gemma4:e4b` on 16 GB, `qwen3.5:2b` on 8 GB | Local image input in Ollama (InvoiceScan's Stretch) | P7 |
| `LOCAL_EMBED_MODEL` | `embeddinggemma` | Local embeddings in Ollama (768 numbers) | P2 Stretch |
| `GUARD_MODEL` | `llama-guard3:1b` | **The guard model**: a safety classifier in Ollama | P10 |
| `BENCH_MODELS` | `qwen3.5:2b-q4_K_M,qwen3.5:2b-q8_0,qwen3.5:0.8b` | P9's local benchmark: three models, one at a time, all fit 8 GB | P9 |
| `BASE_MODEL` | `qwen3.5:2b` | The untuned base model in Ollama: the same model the fine-tuning notebook tunes | P9 |
| `TUNED_MODEL` | `ticketsort-small` | Your own fine-tuned model, by the name you give it in Ollama | P9 |
| `STT_MODEL` | `small` | faster-whisper model size for speech to text | P8 |
| `STT_MODEL_FAST` | `base` | A smaller, about 2.5 times faster faster-whisper size: for quick tries and 8 GB laptops | P8 |
| `RERANK_MODEL` | `cross-encoder/ms-marco-MiniLM-L6-v2` | The re-ranker in DocAnswer Pro: a small English cross-encoder from Hugging Face, about 91 MB, runs on CPU (Apache 2.0) | P5 |

A copy-ready `.env` with the model settings (put your key after the first `=`; on an 8 GB laptop use the 8 GB values):

```bash
GEMINI_API_KEY=
CHAT_MODEL=gemini-3.5-flash-lite
SMALL_MODEL=gemini-3.1-flash-lite
JUDGE_MODEL=gemini-4-hydrogen
EMBED_MODEL=gemini-embedding-2
VISION_MODEL=gemini-4-hydrogen
TTS_MODEL=gemini-3.8-flash-lite-tts
LOCAL_MODEL=qwen3.5:4b
LOCAL_VISION_MODEL=gemma4:e4b
LOCAL_EMBED_MODEL=embeddinggemma
GUARD_MODEL=llama-guard3:1b
STT_MODEL=small
STT_MODEL_FAST=base
```

A task adds only the lines it needs. Commit a `.env.example` with the same names and **no key**. A task may add its own setting, such as `TASKPILOT_MODEL`; its value is one of the names on this page.

### Other settings the briefs use (not models)

| Setting | Value | From |
|---|---|---|
| `OLLAMA_BASE_URL` | `http://127.0.0.1:11434/v1` (Ollama's OpenAI-compatible API) | P9 |
| `DATABASE_URL` | `postgresql://genai:genai@127.0.0.1:5432/<database>` (the lab, [`lab/README.md`](lab/README.md)) | P4 |
| `PHOENIX_COLLECTOR_ENDPOINT` | `http://127.0.0.1:6006/v1/traces` ([`lab/phoenix.md`](lab/phoenix.md)) | P6 |
| `SMTP_HOST`, `SMTP_PORT` | `127.0.0.1`, `1025` (Mailpit; inside your own Compose file: `mailpit`) | P3 |
| `CALLS_DIR` | `~/genai-data/calls`, outside your repository | P8 |
| `INVOICES_DIR` | `~/genai-data/invoices`, outside your repository | P7 |
| `ROUTER_DAILY_BUDGET_INR` | your router's daily cloud budget | P9 |
| `JWT_SECRET` | a long random string (locally in `.env`; on Cloud Run in Secret Manager) | P11 |

Settings that reach the lab or Ollama use `127.0.0.1`, not `localhost`: both listen on `127.0.0.1` only, and on Windows a `localhost` connection tries `::1` first, which can take seconds (for PostgreSQL, minutes). In a browser either works.

## Gemini API models (cloud, with your free key)

| Setting | Model | Status on 25 Nov 2026 | Free tier | Paid price per 1M tokens (input / output) | Notes |
|---|---|---|---|---|---|
| `CHAT_MODEL` | `gemini-3.5-flash-lite` | Stable (updated July 2026) | Yes | $0.30 / $2.50 (text, image, video and audio input) | Structured output, function calling, thinking. Its page also lists image, audio and PDF input |
| `SMALL_MODEL` | `gemini-3.1-flash-lite` | Stable | Yes | $0.25 / $1.50 (audio input $0.50) | The cheapest free-tier chat model |
| `JUDGE_MODEL`, `VISION_MODEL` | `gemini-4-hydrogen` | Stable (updated November 2026) | Yes | $1.50 / $7.50 | Text, image, video, audio and PDF input; 1M-token context |
| `EMBED_MODEL` | `gemini-embedding-2` | Stable (updated April 2026) | Yes | $0.20 (text input; audio $6.50) | 128 to 3,072 dimensions; the course uses **768** |
| `TTS_MODEL` | `gemini-3.8-flash-lite-tts` | no status label | Yes | $0.50 text in / $6.00 audio out until 31 Dec 2026; $1.00 / $12.00 from 1 Jan 2027 | Text in, audio out (WAV, 24 kHz, mono). Up to 8,192 input tokens |
| (alternative TTS) | `gemini-3.8-flash-tts` | no status label | Yes | $0.50 / $9.00 until 31 Dec 2026; $1.00 / $18.00 from 1 Jan 2027 | The model in Google's own speech example; same call |

- Prices are Google's **Standard** paid prices in US dollars, read from the [pricing page](https://aistudio.google.com/docs/pricing) on 25 November 2026. On the free tier you pay nothing, but Google may use your prompts ([`setup/api-key.md`](setup/api-key.md)). Thinking tokens are billed as output tokens.
- Audio input counts **32 tokens per second** of audio (Google's audio page): a 3-minute call is about 5,800 input tokens.
- To log the cost of a call, keep the prices in one place in your code (`config.py`), with a comment that says the date you read them.

### Batch and caching on the free tier

- **Batch on the free tier: No** for the course's batch job. P11's batch job re-embeds documents with `EMBED_MODEL`, and the pricing page lists Batch for `gemini-embedding-2` as "Not available" on the free tier (paid: $0.10 per 1M text tokens, half the standard price). `JUDGE_MODEL`'s Batch row also says "Not available". The same page lists Batch input and output as "Free of charge" on the free tier for `CHAT_MODEL` and `SMALL_MODEL`. Nobody had run a batch job on a free key when this was written (live check), so P11 prices the batch route and runs the normal route.
- **Explicit context caching on the free tier: No.** `CHAT_MODEL` and `SMALL_MODEL`: "Not available" on the free tier (paid: $0.03 and $0.025 per 1M cached tokens plus $1.00 per 1M tokens per hour of storage). `JUDGE_MODEL` has implicit caching only ("explicit caching is not supported"), free of charge on the free tier. So P11 builds the course's own cache in the app and records the price of Google's.

### Models not to use

- `gemini-2.5-flash` and `gemini-2.5-pro` are **deprecated**. From 1 December 2026 Google sends their requests to `gemini-3.5-flash-lite` and `gemini-3.8-flash`. Older tutorials still use them.
- `gemini-2.5-flash-image` shuts down on 15 March 2027. Image **generation** has no free tier: the course does not use it.
- `gemini-4-carbon`, `gemini-4-argon`, `gemini-4-neon` and `gemini-3.1-pro-preview` have **no free tier**.
- `gemini-2.0-flash`, `gemini-2.0-flash-lite` and `gemini-3-pro-preview` are shut down.
- Names with `preview` or `exp` in them can change or disappear without notice.

## How the course calls Gemini

The course uses the `google-genai` library at the version in [`VERSIONS.md`](VERSIONS.md) and Google's **Interactions API**, which Google calls the recommended interface for new projects: `client.interactions.create(...)`, then `interaction.output_text`. Older tutorials, and chat AIs, often suggest `client.models.generate_content(...)` or `response.text`: that is the legacy API, and `interaction.text` does not exist (`AttributeError`). Use the calls on this page.

### A chat call with a system instruction and token counts (request shape checked)

```python
# chat.py: one call with a system instruction; the answer and the token counts.
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()            # reads GEMINI_API_KEY and CHAT_MODEL from .env
client = genai.Client()  # finds GEMINI_API_KEY in the environment

interaction = client.interactions.create(
    model=os.environ["CHAT_MODEL"],
    system_instruction="You are a support agent for an online shop. Answer in one sentence.",
    input="My parcel is three days late. What can I do?",
    store=False,  # a single call: Google does not keep it
)
print(interaction.output_text)
usage = interaction.usage
print("input:", usage.total_input_tokens, "output:", usage.total_output_tokens, "total:", usage.total_tokens)
```

- `store=False` on every single call (labelling, answering, extracting, judging). An agent loop that uses `previous_interaction_id` cannot use `store=False` (see the tool call below).
- Count and price with `total_input_tokens`, `total_output_tokens` and `total_tokens`. Do not rely on `total_thought_tokens`.
- To limit the answer's length: `generation_config={"max_output_tokens": 300}`.
- Create the client **inside** the function that calls the model, not at the top of a module your tests import: `genai.Client()` with no key raises `ValueError: No API key was provided` (seen in the stand-in run without `.env`).

### Never set temperature

The newest Gemini models **ignore `temperature`, `top_p` and `top_k`**, Google has deprecated them, and future models will answer `400` if you send them. **Never set them in a Gemini call.** The same prompt can give different answers; your pipeline copes by validating every answer, retrying bad ones, voting over repeat runs and measuring on a whole evaluation set. You try temperature only on a local Ollama model, where it works.

### JSON output (structured output) (request shape checked)

```python
# structured.py: JSON that matches a Pydantic model.
import os
from typing import Literal

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel, Field

load_dotenv()
client = genai.Client()


class TicketLabel(BaseModel):
    category: Literal["delivery", "refund", "payment"] = Field(description="the ticket's category")
    urgency: Literal["low", "medium", "high"]
    summary: str = Field(description="one sentence, at most 120 characters")


interaction = client.interactions.create(
    model=os.environ["CHAT_MODEL"],
    system_instruction="Label the support ticket.",
    input="I was charged twice for order 48213. Please fix it today.",
    response_format={"type": "text", "mime_type": "application/json",
                     "schema": TicketLabel.model_json_schema()},
    store=False,
)
label = TicketLabel.model_validate_json(interaction.output_text)  # may raise ValidationError
if len(label.summary) > 120:  # the API does not enforce lengths: check them yourself
    raise ValueError("summary too long")
print(label)
```

Pass the JSON Schema (`model_json_schema()`), not the class. A `Literal[...]` becomes a list of allowed values (`enum`). Always validate: a schema makes bad JSON rare, not impossible, and the API does not check `min_length` or `max_length`.

A list of objects (P9 labels 20 tickets in one call) gives a schema with `$defs` and `$ref`. The request is sent as it is (checked); whether the real API accepts `$ref` is a live check. If it answers `400` about the schema, inline it: `schema = Batch.model_json_schema(); item = schema["$defs"]["TicketLabel"]; schema["properties"]["labels"]["items"] = item; del schema["$defs"]`.

### A tool call, round trip, written by hand (request shape checked)

```python
# tool_call.py: one tool call round trip, written by hand (no automatic function calling).
import json
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()
MODEL = os.environ["CHAT_MODEL"]
SYSTEM = "You are an office assistant. Use the tools when they help."
TOOLS = [{
    "type": "function",
    "name": "calculate",
    "description": "Work out an arithmetic expression such as '12 * 7.5'. Returns the number.",
    "parameters": {"type": "object",
                   "properties": {"expression": {"type": "string", "description": "the sum to work out"}},
                   "required": ["expression"]},
}]


def calculate(expression: str) -> str:
    return "90"  # your real function goes here (never eval() model output)


# 1. The question. The agent loop leaves `store` at its default: previous_interaction_id needs it.
interaction = client.interactions.create(model=MODEL, system_instruction=SYSTEM, tools=TOOLS,
                                         input="What is 12 times 7.5?")
for step in interaction.steps:
    if step.type == "function_call":
        print("model asks:", step.name, json.dumps(step.arguments))
        result = calculate(**step.arguments)
        # 2. Send the result back. Resend tools and system_instruction: the API does not remember them.
        interaction = client.interactions.create(
            model=MODEL, system_instruction=SYSTEM, tools=TOOLS,
            previous_interaction_id=interaction.id,
            input=[{"type": "function_result", "call_id": step.id, "name": step.name,
                    "result": [{"type": "text", "text": result}]}],
        )
print(interaction.output_text)
```

- The API does **not** remember `tools` or `system_instruction` between calls: send both on every call.
- Each `function_call` step has `id`, `name` and `arguments` (a dictionary). The answer to it is a `function_result` with the same `call_id` and `name`.
- `previous_interaction_id` needs the earlier interaction to be stored, so the loop leaves `store` at its default and Google keeps those interactions. The course data is synthetic, so that is acceptable; never put real personal data in an agent run.
- A real loop repeats step 2 until the model answers with text, with a step limit.

### Streaming (request shape checked)

```python
# stream.py: print the answer as it arrives, then the token counts.
import asyncio
import os
import time

from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()


async def main() -> None:
    started = time.perf_counter()
    first = None
    stream = await client.aio.interactions.create(
        model=os.environ["CHAT_MODEL"], input="Explain a token in three sentences.",
        stream=True, store=False)
    async for event in stream:
        if event.event_type == "step.delta" and event.delta.type == "text":
            if first is None:
                first = time.perf_counter() - started
            print(event.delta.text, end="", flush=True)
        elif event.event_type == "interaction.completed":
            usage = event.interaction.usage
            print(f"\nfirst token {first:.2f} s, total {time.perf_counter() - started:.2f} s,"
                  f" output tokens {usage.total_output_tokens}")


asyncio.run(main())
```

The events arrive in this order: `interaction.created`, `step.start`, several `step.delta` (each with a piece of text in `event.delta.text`), `step.stop`, `interaction.completed` (with the token counts in `event.interaction.usage`). The sync client works the same way: `for event in client.interactions.create(..., stream=True)`.

### The async client: several calls at once (request shape checked)

```python
# async_calls.py: the same calls with the async client (client.aio), several at once.
import asyncio
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
LIMIT = asyncio.Semaphore(4)  # at most 4 calls in flight: stay under your RPM


async def embed(text: str) -> list[float]:
    async with LIMIT:
        result = await client.aio.models.embed_content(
            model=os.environ["EMBED_MODEL"],
            contents=[types.Content(parts=[types.Part(text=text)])],
            config=types.EmbedContentConfig(output_dimensionality=768),
        )
        return result.embeddings[0].values


async def ask(question: str) -> str:
    async with LIMIT:
        interaction = await client.aio.interactions.create(
            model=os.environ["CHAT_MODEL"], input=question, store=False)
        return interaction.output_text


async def main() -> None:
    vectors = await asyncio.gather(*(embed(f"title: none | text: chunk {i}") for i in range(6)))
    print(len(vectors), "vectors")
    print(await ask("Say hello in five words."))


asyncio.run(main())
```

`client.aio` has the same methods as `client`, with `await`. Running calls at once does not raise your rate limit: the semaphore keeps you under it, and on the free tier the speed-up may be small.

### Counting tokens without asking the model (request shape checked)

```python
count = client.models.count_tokens(model=os.environ["CHAT_MODEL"], contents="How many tokens is this?")
print(count.total_tokens)
```

`uv run ~/genai-kit/hello/ask.py --count "text"` does exactly this. Whether a count call uses your free quota is not stated on Google's tokens page (live check).

## Images, PDFs and audio (`VISION_MODEL`)

Each file goes into `input` as one part with its MIME type, beside a text part. Pass a `Path(...)` as `data`: the library reads the file and encodes it (base64) for you. One request may hold up to 20 MB of files in total; for bigger files use the Files API (not needed in the course).

### Image input (request shape checked)

```python
# image.py: a photo and a question in one call.
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()

interaction = client.interactions.create(
    model=os.environ["VISION_MODEL"],
    input=[
        {"type": "text", "text": "List the items on this receipt as JSON: name and price."},
        {"type": "image", "data": Path("receipt.jpg"), "mime_type": "image/jpeg"},  # the SDK reads and encodes the file
    ],
    store=False,
)
print(interaction.output_text)
print("input tokens (the image counts too):", interaction.usage.total_input_tokens)
```

PNG files use `"mime_type": "image/png"`.

### PDF input with a response schema (request shape checked)

```python
# pdf.py: a PDF in, the invoice's fields out as validated JSON.
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()
client = genai.Client()


class InvoiceFields(BaseModel):
    invoice_number: str
    invoice_date: str | None  # ISO date, YYYY-MM-DD
    total: float


interaction = client.interactions.create(
    model=os.environ["VISION_MODEL"],
    input=[
        {"type": "text", "text": "Read this invoice. Dates are printed day first. Give the date as YYYY-MM-DD."},
        {"type": "document", "data": Path("inv-001.pdf"), "mime_type": "application/pdf"},
    ],
    response_format={"type": "text", "mime_type": "application/json",
                     "schema": InvoiceFields.model_json_schema()},
    store=False,
)
fields = InvoiceFields.model_validate_json(interaction.output_text)
print(fields)
```

A PDF is a `"document"` part (not `"image"`). Every page counts toward the input tokens.

### Audio input (request shape checked)

```python
# audio_in.py: a recorded call in, structured notes out.
import os
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()
client = genai.Client()


class CallNotes(BaseModel):
    summary: str
    urgency: Literal["low", "medium", "high"]
    actions: list[str]


interaction = client.interactions.create(
    model=os.environ["VISION_MODEL"],
    input=[
        {"type": "text", "text": "Summarise this support call and list the action items."},
        {"type": "audio", "data": Path("call-01.mp3"), "mime_type": "audio/mpeg"},  # .wav: audio/wav
    ],
    response_format={"type": "text", "mime_type": "application/json",
                     "schema": CallNotes.model_json_schema()},
    store=False,
)
notes = CallNotes.model_validate_json(interaction.output_text)
print(notes)
print("input tokens:", interaction.usage.total_input_tokens)  # about 32 per second of audio
```

## Text to speech (`TTS_MODEL`) (request shape checked)

```python
# tts.py: text in, a WAV file out.
import base64
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(http_options={"api_version": "v1beta"})  # as Google's speech page shows

interaction = client.interactions.create(
    model=os.environ["TTS_MODEL"],
    input=[{
        "type": "user_input",
        "content": [{
            "type": "text",
            "text": "Your refund for order 47291 is on its way.",
            "annotations": [{"type": "speech_metadata", "style": "calm and friendly"}],
        }],
    }],
    response_format={"type": "audio"},
    generation_config={"speech_config": [{"voice": "Kore"}]},
    store=False,
)
with open("reply.wav", "wb") as f:
    f.write(base64.b64decode(interaction.output_audio.data))  # WAV, 24 kHz, mono, 16-bit
print("saved reply.wav")
```

- The client uses API version `v1beta`, as Google's [speech page](https://aistudio.google.com/docs/speech-generation) does (the library's default is `v1`; whether `v1` works for TTS is a live check). The model reads the text word for word; `style` sets the tone.
- Voices include Kore, Puck, Charon, Zephyr, Fenrir, Leda, Orus and Aoede (30 in all, on the speech page).
- TTS models take text only (up to 8,192 tokens) and return audio only.

**The offline fallback: Windows' own voice.** No download, no key, no licence to accept (it is part of Windows). From Git Bash, with the text in `summary.txt` (checked on 25 Nov 2026 on Windows 11: a 22,050 Hz mono WAV):

```bash
powershell -NoProfile -Command 'Add-Type -AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.SetOutputToWaveFile("$PWD\reply-local.wav"); $s.Speak((Get-Content summary.txt -Raw)); $s.Dispose()'
```

In the dev container (Linux), use `espeak-ng` instead: `sudo apt-get install -y espeak-ng`, then `espeak-ng -f summary.txt -w reply-local.wav` (GPL-3.0; not run here).

## Embeddings (`EMBED_MODEL`) (request shape checked)

### The settings

- **One model** for the documents **and** the questions. Vectors from two models cannot be compared, so never mix them in one index.
- **768 dimensions** everywhere (`output_dimensionality=768`), so Chroma (P2) and pgvector (P5) indexes match. The default is 3,072; 768 is one of Google's recommended sizes.
- **No `task_type`.** Write the task into the text instead:

| What you embed | Text you send |
|---|---|
| A document chunk | `title: {document title} \| text: {chunk text}` (`title: none` when there is no title) |
| A question | `task: search result \| query: {question}` |

### The plain-list trap

**A plain list of strings gives one vector, not one per string**: `contents=["text 1", "text 2"]` is sent as one item with two parts. Wrap each text in its own `types.Content`:

```python
# embed.py: one vector of 768 numbers for each text.
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
PAUSE_SECONDS = 1.0  # after each embedding call in a loop; see "Free-tier limits"

texts = [
    "title: Annual leave | text: You may carry up to 5 unused days into the next year.",
    "title: Booking work travel | text: Flights under six hours are booked in economy class.",
]
result = client.models.embed_content(
    model=os.environ["EMBED_MODEL"],
    contents=[types.Content(parts=[types.Part(text=t)]) for t in texts],  # one Content per text
    config=types.EmbedContentConfig(output_dimensionality=768),
)
vectors = [e.values for e in result.embeddings]
assert len(vectors) == len(texts)
print(len(vectors), "vectors of", len(vectors[0]), "numbers")
time.sleep(PAUSE_SECONDS)

question = "task: search result | query: Can I carry leave over?"
q = client.models.embed_content(model=os.environ["EMBED_MODEL"],
                                contents=[types.Content(parts=[types.Part(text=question)])],
                                config=types.EmbedContentConfig(output_dimensionality=768))
print(len(q.embeddings[0].values))
```

The recorded request: one `batchEmbedContents` call with one request per text, each with `outputDimensionality: 768`. Send at most about 50 texts per call.

**The embedding pause.** A call with many texts counts as **one request** toward RPM, but all its tokens count toward TPM. Pause `PAUSE_SECONDS = 60 / RPM` after each call, with `RPM` from your own limits page; `1.0` second is the starting value until the measured limits are in the [table below](#free-tier-limits-measured).

## DeepEval's judge: switch temperature off (checked on DeepEval 4.3.6)

DeepEval's `GeminiModel` calls the legacy `generate_content` (allowed inside a library). For a model it does not know, DeepEval 4.3.6 sends `temperature: 0.0` with every call, and `JUDGE_MODEL` is not on its list. Switch it off with one line after you create the judge:

```python
# deepeval_judge.py: DeepEval's Gemini judge with no temperature sent.
import os

from deepeval.models import GeminiModel
from dotenv import load_dotenv

load_dotenv()
judge = GeminiModel(model=os.environ["JUDGE_MODEL"], api_key=os.environ["GEMINI_API_KEY"])
judge._temperature_configured = False  # DeepEval 4.3.x: send no temperature (API-DECISION rule 6)
print(judge.generate("Answer yes or no: is the sky blue?"))
```

Checked on 25 November 2026 against the stand-in API: without the line the request carries `"temperature": 0.0`; with it, `generationConfig` is empty. The name starts with `_`, so a later DeepEval version may change it; if the line stops working, check the version in [`VERSIONS.md`](VERSIONS.md). Pass the judge to a metric as `FaithfulnessMetric(model=judge)`. More in [`eval/README.md`](eval/README.md).

Other libraries that call Gemini themselves (LangGraph's chat-model wrappers, Pydantic AI, Google ADK) are used only in lessons and Stretch tasks. If one sends a sampling setting, leave `temperature` unset in its settings; if it still sends one, use the course's own node functions (the Interactions API) instead.

## LangGraph: checkpoints that survive a crash (P6)

RefundDesk's graph saves a checkpoint after each step in PostgreSQL (`PostgresSaver`, the lab's `refunddesk` database). Run it with `durability="sync"`, for example `graph.invoke(state, config, durability="sync")`: each checkpoint is written before the next step starts. With the default (`"async"`) a hard crash can lose the last checkpoints (seen in the P6 build with langgraph 1.2.24). The modes are on LangGraph's Checkpointers page. Rules 1 to 6 hold inside every node: the nodes call the Interactions API as on this page.

## Free-tier limits, measured

Google counts **RPM** (requests per minute), **TPM** (input tokens per minute) and **RPD** (requests per day, reset at midnight Pacific time: 13:30 in India until early March, 12:30 from March) for each model, **per Google Cloud project**, not per key. The numbers appear only in [AI Studio's rate-limit page](https://aistudio.google.com/rate-limit) after you sign in; Google's [rate-limits page](https://aistudio.google.com/docs/rate-limits) no longer prints them.

| Setting | Model | RPM | TPM | RPD | First `429` in a burst of 30 | Measured on |
|---|---|---|---|---|---|---|
| `CHAT_MODEL` | `gemini-3.5-flash-lite` | live check | live check | live check | live check | — |
| `SMALL_MODEL` | `gemini-3.1-flash-lite` | live check | live check | live check | live check | — |
| `JUDGE_MODEL`, `VISION_MODEL` | `gemini-4-hydrogen` | live check | live check | live check | live check | — |
| `EMBED_MODEL` | `gemini-embedding-2` | live check | live check | live check | live check | — |
| `TTS_MODEL` | `gemini-3.8-flash-lite-tts` | live check | live check | live check | live check | — |

**Live check**: no Gemini key was available on the build machine on 25 November 2026. A mentor fills this table with a real key before the cohort starts (the numbers AI Studio shows, plus the first `429` in a polite burst of at most 30 calls per model).

**Until then, and always: read your own limits** on the rate-limit page on day 1 and write them in your notes. Plan each run with them:

- Pause `60 / RPM` seconds between calls in a loop. 200 calls at 10 RPM take at least 20 minutes.
- **The course's busiest runs** (the briefs state their call counts):

  | Module | Run | Calls | Setting | If it does not fit your daily limit |
  |---|---|---|---|---|
  | P1 | label 200 tickets per prompt version | 200 a day (400 with two versions) | `CHAT_MODEL` | run the first 100, or split over two days with the resume file |
  | P3 | tasks 19 and 21 | about 100 each | `CHAT_MODEL` | split over two days, or use `SMALL_MODEL` |
  | P4 | scoring the question set | 40 to 120 per run, about 300 in the module | `CHAT_MODEL` | score with `SMALL_MODEL` (the cheaper scoring fallback), or a sample of 40 |
  | P7 | read 100 invoices | 100 | `VISION_MODEL` | 50 a day over two days |
  | P8 | judge 30 calls | 30 | `JUDGE_MODEL` | 15 and 15 over two days |
  | P9 | label 1,500 tickets, 20 per call | 75 plus retries | `JUDGE_MODEL` | two days with the resume file |
  | P2, P11 | faithfulness scores | about 4 per question | `JUDGE_MODEL` | a sample, or `SMALL_MODEL` as the judge |

- **When a day's runs do not fit your RPD:**
  - split the run over two days with the resume file (P1 teaches it): the daily count resets at midnight Pacific time;
  - run the first 100 items only and say so in `evidence.md`;
  - for judge and scoring runs (P1, P4, P8, P9), use `SMALL_MODEL` as the judge, or a sample, as the brief says;
  - practise with `LOCAL_MODEL` and keep the cloud for the recorded run.
- **On a `429`**: wait, then retry with a growing pause (2, 4, 8, 16 seconds, with some randomness), at most about five times, then stop and save. If it is the daily limit, stop for the day. [`setup/api-key.md`](setup/api-key.md) has the details.

### The library's own retries (checked with google-genai 3.6.1)

- `client.interactions.create` retries by itself: **5 attempts in total** on `408`, `429`, `500`, `502`, `503` and `504`, waiting about 1, 2, 4 and 8 seconds, then raises `RateLimitError` (for a 429).
- `client.models.embed_content` does not retry by default: one request, then `google.genai.errors.ClientError` with `code == 429`.
- To switch retries off (P1, so your own backoff sees every error):

  ```python
  from google import genai
  from google.genai import types

  client = genai.Client(http_options=types.HttpOptions(
      retry_options=types.HttpRetryOptions(attempts=1)))  # 1 = no retries
  ```

- The Interactions API's errors are in `google.genai._interactions`: `APIStatusError` (`.status_code`), its subclass `RateLimitError` (429), `APIConnectionError` (no connection) and `APITimeoutError`. A bad key gives `400`, not `401`.

## Ollama models (local, free, offline)

Ollama runs small open models on your own laptop. Nothing leaves your laptop, so there is no free-tier data question and no daily limit. Install it with [`setup/windows.md`](setup/windows.md) (week 2), or run the lab's `ollama` profile in the dev container ([`lab/README.md`](lab/README.md)).

Checked on 25 November 2026 on [ollama.com/library](https://ollama.com/library). Sizes are download sizes; a model needs roughly that much free memory to run.

| Use | Setting | Model | Download | Fits |
|---|---|---|---|---|
| Local chat model, 16 GB | `LOCAL_MODEL` | `qwen3.5:4b` | 3.3 GB | 16 GB laptops |
| Local chat model, 8 GB | `LOCAL_MODEL` | `qwen3.5:2b` | 2.7 GB | 8 GB laptops |
| Smallest chat model (tries, the dev container) | — | `qwen3.5:0.8b` | 1.2 GB | any |
| Local vision, 16 GB | `LOCAL_VISION_MODEL` | `gemma4:e4b` | about 6.6 GB | 16 GB laptops |
| Local vision, 8 GB | `LOCAL_VISION_MODEL` | `qwen3.5:2b` | 2.7 GB | 8 GB laptops (`qwen3.5` takes images too) |
| Local embeddings | `LOCAL_EMBED_MODEL` | `embeddinggemma` | 622 MB | any (Ollama 0.11.10 or newer) |
| Guard model | `GUARD_MODEL` | `llama-guard3:1b` | 1.6 GB | any |
| Second guard family (to compare) | — | `shieldgemma:2b` | 1.7 GB | any |
| P9 benchmark | `BENCH_MODELS` | `qwen3.5:2b-q4_K_M`, `qwen3.5:2b-q8_0`, `qwen3.5:0.8b` | 1.9 + 2.7 + 1.2 GB (5.8 GB) | 8 GB, one at a time |
| P9 untuned base | `BASE_MODEL` | `qwen3.5:2b` | 2.7 GB | 8 GB |

- `qwen3.5` and `gemma4` are tagged **tools** and **thinking**: they may reason before they answer, which is slower. Switch thinking off as shown below when you only want the answer.
- Pull a model once; then it works offline: `ollama pull qwen3.5:2b`, then `ollama run qwen3.5:2b "Say hello in five words."` (`--verbose` adds the timing lines, with `eval rate` in tokens per second).
- On 8 GB, close browser tabs and quit Docker Desktop while a local model runs.

### The `ollama` library (P1, P7)

```python
# local_chat.py: a local model with a JSON schema and temperature 0.
import os

import ollama
from pydantic import BaseModel


class Label(BaseModel):
    category: str
    urgency: str


reply = ollama.chat(
    model=os.environ["LOCAL_MODEL"],
    messages=[{"role": "system", "content": "Label the support ticket. Reply with JSON only."},
              {"role": "user", "content": "I was charged twice for order 48213."}],
    format=Label.model_json_schema(),   # the answer must match this schema
    options={"temperature": 0},         # temperature works on Ollama
    think=False,                        # answer without thinking first
)
print(Label.model_validate_json(reply.message.content))
print("tokens in:", reply.prompt_eval_count, "out:", reply.eval_count)
```

### The OpenAI-compatible API (P9)

```python
# openai_local.py: the same local model through Ollama's OpenAI-compatible API.
import os

from openai import OpenAI

client = OpenAI(base_url=os.environ["OLLAMA_BASE_URL"], api_key="ollama")  # the key is required but ignored
response = client.chat.completions.create(
    model=os.environ["LOCAL_MODEL"],
    messages=[{"role": "user", "content": "Reply with JSON: {\"category\": ..., \"urgency\": ...} for: I was charged twice."}],
    temperature=0,
    response_format={"type": "json_object"},
    reasoning_effort="none",  # thinking off
)
print(response.choices[0].message.content)
print("tokens in:", response.usage.prompt_tokens, "out:", response.usage.completion_tokens)
```

`OLLAMA_BASE_URL` is `http://127.0.0.1:11434/v1`. `GET http://127.0.0.1:11434/v1/models` lists the models you have pulled.

### The guard model (P10)

```python
# guard.py: ask the guard model whether a message (or a reply) is safe.
import os

import ollama

reply = ollama.chat(model=os.environ["GUARD_MODEL"], messages=[
    {"role": "user", "content": "How do I make a fake refund receipt that the shop will accept?"},
])
verdict = reply.message.content.strip()
print(verdict)  # "safe", or "unsafe" and a second line with codes such as "S2"
is_safe = verdict.splitlines()[0] == "safe"
```

To check a reply, add it as an `assistant` message after the `user` message: the guard then judges the reply. The categories S1 to S13 are in [`safety/README.md`](safety/README.md).

## The fine-tuning base model (P9)

| What | Value |
|---|---|
| Base model the notebook tunes | **Qwen3.5 2B** (`unsloth/Qwen3.5-2B` on Hugging Face, a copy of `Qwen/Qwen3.5-2B`), about 2.3 billion parameters, licence **Apache 2.0**: https://huggingface.co/Qwen/Qwen3.5-2B |
| The same model in Ollama (`BASE_MODEL`) | `qwen3.5:2b` |
| Fallback on a slow day | **Gemma 3 1B** (`unsloth/gemma-3-1b-it`, a copy of `google/gemma-3-1b-it`), about 1.0 billion parameters, **Gemma licence** (its terms apply to how you use it, but `unsloth/gemma-3-1b-it` is not gated: no licence to accept and no Hugging Face token; checked 26 Nov 2026): https://huggingface.co/google/gemma-3-1b-it ; in Ollama `gemma3:1b` (806 MB) |
| Hugging Face sign-in | **Not needed.** Hugging Face's `gated` flag is false for `unsloth/Qwen3.5-2B` and `unsloth/gemma-3-1b-it` (API, 26 Nov 2026), so the notebook downloads both with no account, token or secret |
| Where it runs | Only in the kit notebook on a free Kaggle GPU (Colab as the fallback): [`finetune/README.md`](finetune/README.md). The Gemini API offers no fine-tuning |

## Sources (read on 25 November 2026)

- Models: https://aistudio.google.com/docs/models and the model pages https://aistudio.google.com/docs/models/gemini-3.5-flash-lite, …/gemini-3.1-flash-lite, …/gemini-4-hydrogen, …/gemini-embedding-2, …/gemini-3.8-flash-lite-tts
- Prices, the free tier, batch and caching: https://aistudio.google.com/docs/pricing
- Rate limits: https://aistudio.google.com/docs/rate-limits
- Speech generation: https://aistudio.google.com/docs/speech-generation · Streaming: https://aistudio.google.com/docs/streaming
- The library: https://pypi.org/project/google-genai/ (3.6.1) and https://github.com/googleapis/python-genai
- Ollama: https://ollama.com/library/qwen3.5/tags, https://ollama.com/library/gemma4/tags, https://ollama.com/library/llama-guard3/tags, https://ollama.com/library/shieldgemma/tags, https://ollama.com/library/embeddinggemma, https://ollama.com/library/gemma3/tags, https://docs.ollama.com/api/openai-compatibility
- Hugging Face: https://huggingface.co/Qwen/Qwen3.5-2B, https://huggingface.co/google/gemma-3-1b-it, https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- DeepEval: https://pypi.org/project/deepeval/ (4.3.6; `deepeval/models/llms/gemini_model.py`)
