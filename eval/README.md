# Evaluation tools: DeepEval and promptfoo

You measure every model-backed feature on a fixed set of cases before you change it, and again after. The course writes its own evaluation scripts first (TicketSort's accuracy, DocAnswer's hit rate), then uses two tools:

| Tool | What it is | Use it for | Where |
|---|---|---|---|
| **DeepEval** (Python) | Ready-made metrics, several of them graded by a judge model: faithfulness, answer relevancy, your own criteria (`GEval`) | Scores that need judgement: "is every claim in this answer supported by the sources?" | P2 faithfulness, P8 call summaries, P11 the eval gate |
| **promptfoo** (Node, run with `npx`) | A test runner for prompts and apps: a YAML file of cases, each with assertions, run against one or more "providers" | Many cases with plain checks (contains, regex, JSON valid, cost, latency), comparing prompt versions side by side, and a pass/fail gate in CI | P2 (choice), P11 eval gate |

Use DeepEval when the check needs a judge; use promptfoo when most checks are plain rules and you want a table of cases. Both can call the same Python function: your app's own `answer()` or `label_ticket()`.

The versions are in [`../VERSIONS.md`](../VERSIONS.md). Checked on 25 November 2026: the DeepEval judge's request (with and without the temperature switch-off) against a local stand-in for the Gemini API, and the promptfoo Python provider below, run for real.

## DeepEval with the judge model

```bash
uv add deepeval
```

DeepEval calls Gemini itself, through its own `GeminiModel` (it uses the legacy `generate_content` inside the library, which the course allows). Two settings matter:

1. **The judge is `JUDGE_MODEL`**, never your app's `CHAT_MODEL`: a model grading its own answers is too kind.
2. **Switch temperature off.** DeepEval sends `temperature: 0.0` with every call to a model it does not know, and the course never sends a sampling setting to Gemini (API-DECISION rule 6). One line after you create the judge removes it (checked on DeepEval 4.3.6: with the line, the request's `generationConfig` is empty):

```python
# faithfulness.py: is every claim in the answer supported by the retrieved chunks?
import os

from deepeval.metrics import FaithfulnessMetric
from deepeval.models import GeminiModel
from deepeval.test_case import LLMTestCase
from dotenv import load_dotenv

load_dotenv()
judge = GeminiModel(model=os.environ["JUDGE_MODEL"], api_key=os.environ["GEMINI_API_KEY"])
judge._temperature_configured = False  # DeepEval 4.3.x: send no temperature (models.md)

metric = FaithfulnessMetric(model=judge, threshold=0.8, include_reason=True)
case = LLMTestCase(
    input="Can I carry leave over?",
    actual_output="Yes, you may carry up to 5 unused days into the next year.",
    retrieval_context=["title: Annual leave | text: You may carry up to 5 unused days into the next year."],
)
metric.measure(case)
print(metric.score, metric.reason)
```

- **Calls per score:** a faithfulness score with a reason makes about 4 judge calls (3 without `include_reason`). 25 questions are about 100 calls to `JUDGE_MODEL`: check your daily limit in [`../models.md`](../models.md) first, run on a sample, or use `SMALL_MODEL` as the judge when the brief allows.
- Turn off DeepEval's telemetry with `DEEPEVAL_TELEMETRY_OPT_OUT=1` in `.env`.
- The name `_temperature_configured` starts with `_`: a later DeepEval may change it. If your judge's requests carry a temperature again, check the version in `VERSIONS.md` and tell your mentor.

## promptfoo with your own code as the provider

promptfoo runs from Node.js with `npx` (install Node.js first: [`../setup/windows.md`](../setup/windows.md), "Before P3: Node.js"). A **Python provider** lets promptfoo call your own app, so the test runs the real code path, not a copy of the prompt.

`provider.py`, beside your app:

```python
# provider.py: promptfoo calls call_api for every test; it runs your own app's code.
def answer(question: str) -> str:  # stands in for: from answer import answer
    if "carry" in question.lower():
        return "You may carry up to 5 unused days into the next year [leave-annual#2]."
    return "I could not find this in the handbook."


def call_api(prompt, options, context):
    return {"output": answer(prompt)}
```

In your project, replace the stand-in `answer` with `from answer import answer`. `promptfooconfig.yaml`:

```yaml
# promptfooconfig.yaml: DocAnswer's answers, checked with plain assertions (no model call needed).
description: DocAnswer smoke tests
prompts:
  - "{{question}}"
providers:
  - id: file://provider.py
    label: docanswer
tests:
  - vars: { question: "Can I carry leave over?" }
    assert:
      - type: contains
        value: "[leave-annual"
  - vars: { question: "What is on the canteen menu?" }
    assert:
      - type: icontains
        value: "could not find"
```

Run it in Git Bash, in the same folder (your uv project, after `uv sync`):

```bash
PROMPTFOO_PYTHON=.venv/Scripts/python.exe npx promptfoo@0.126.0 eval --no-cache
npx promptfoo@0.126.0 view       # the results as a table in your browser
```

- **`PROMPTFOO_PYTHON` is needed on your laptop.** promptfoo looks for a `python` command, and a uv-only laptop has none: without the setting every case ends as an error ("Python 3 not found"). Point it at your project's own Python, which has your libraries: `.venv/Scripts/python.exe` on Windows, `.venv/bin/python` on Linux and in GitHub Actions. (`uv run npx ...` does not work on Windows: "Failed to spawn: npx".) Your provider loads `.env` itself (`load_dotenv()`).
- **The result and the exit status**, run on 25 November 2026: both cases above passed (`✓ 2 passed (100%)`, exit status 0); with one assertion broken, `✓ 1 passed`, `✗ 1 failed` and exit status **100**, which fails a CI step: that is the P11 gate. A run where every case ended in an **error** (no Python found) printed `✗ 2 errors` but exited with status **0**: a gate must also check that the errors line says `0 errors`.
- **Model-graded assertions** (`llm-rubric` and similar) call a model of promptfoo's choice by default. If you use one, set its grader to your judge through your own Python provider, never with a temperature; the course's gate uses plain assertions plus your own DeepEval or judge scores.
- Never put your key in `promptfooconfig.yaml`: it is committed. Providers read `.env` through your code.

## Sources (read on 25 November 2026)

- DeepEval: https://deepeval.com/docs/metrics-faithfulness and https://deepeval.com/integrations/models/gemini ; PyPI https://pypi.org/project/deepeval/
- promptfoo: https://www.promptfoo.dev/docs/providers/python/ and https://www.promptfoo.dev/docs/configuration/expected-outputs/ ; npm https://www.npmjs.com/package/promptfoo
