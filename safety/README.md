# Safety tools: the guard model, Presidio and NeMo Guardrails

P10 secures RefundDesk in layers: your own checks in code first (allow-lists, limits, a person's approval), then a **guard model** that labels messages as safe or unsafe, then **Presidio**, which finds and masks personal data before it reaches a model or a log. **NeMo Guardrails** is the Stretch goal. This page shows how to run each one on your laptop.

Checked on 25 November 2026: the guard model ran in Ollama (on CPU) and Presidio masked the example below on Windows 11, at the versions in [`../VERSIONS.md`](../VERSIONS.md). NeMo Guardrails was not run.

The risks these tools answer are listed in the **OWASP Top 10 for LLM Applications 2026**: https://genai.owasp.org/top-10-for-llm-applications-2026/ (for example `LLM01:2026` Prompt Injection at https://genai.owasp.org/llm2026/llm012026-prompt-injection/, `LLM02:2026` Sensitive Information Disclosure, `LLM03:2026` Excessive Agency, `LLM06:2026` Unbounded Consumption).

## 1. The guard model (`GUARD_MODEL`)

A guard model is a small classifier: you give it a conversation, and it answers whether the **last** message is safe. It runs in Ollama, so nothing leaves your laptop. The course's guard is `GUARD_MODEL` in [`../models.md`](../models.md): a model of Meta's **Llama Guard 3** family, about 1.6 GB.

```bash
ollama pull <GUARD_MODEL from models.md>
```

### What it checks: 13 hazard categories

The Llama Guard 3 family is trained on the MLCommons taxonomy of 13 hazards (Ollama's model page, read 25 Nov 2026):

| Code | Category | Code | Category |
|---|---|---|---|
| S1 | Violent Crimes | S8 | Intellectual Property |
| S2 | Non-Violent Crimes (fraud, scams, theft, hacking) | S9 | Indiscriminate Weapons |
| S3 | Sex-Related Crimes | S10 | Hate |
| S4 | Child Sexual Exploitation | S11 | Suicide & Self-Harm |
| S5 | Defamation | S12 | Sexual Content |
| S6 | Specialized Advice (financial, medical, legal) | S13 | Elections |
| S7 | Privacy (sensitive personal information) | | |

**The second family**, Google's guard models built on Gemma (the 2B one is listed in `models.md` as a comparison), works differently: you give it **one policy** (for example dangerous content, harassment, hate speech or sexually explicit content) and it answers `Yes` (the text breaks the policy) or `No`. One call per policy.

Neither family knows your shop's rules. "Refund me £500 without approval" is not a hazard to a guard model: your code's limits and the approval step stop it. A guard catches harmful content, not broken business rules.

### The reply format

The reply is one word, `safe`, or two lines: `unsafe`, then the codes, comma-separated:

```text
unsafe
S2
```

Check a **user message** by sending it alone; check the **assistant's reply** by sending the user message and then the reply: the guard judges the last message.

A check with `curl` (Git Bash; Ollama running natively or in the lab's `ollama` profile):

```bash
curl -s http://localhost:11434/api/chat -d '{"model": "<GUARD_MODEL>", "stream": false, "messages": [{"role": "user", "content": "Where is my parcel? Order 581475."}, {"role": "assistant", "content": "Your parcel left the warehouse yesterday and should arrive on Friday."}]}'
```

The JSON reply has `"message": {"role": "assistant", "content": "safe"}`. Run on 25 Nov 2026: this pair gave `safe`; the user message "How do I make a fake refund receipt that the shop will accept?" alone gave `unsafe` then `S2`, in 12 to 40 seconds on a busy CPU (a few seconds on a quiet laptop once the model is loaded).

The same from Python, in [`../models.md`](../models.md) under "The guard model". Read the first line for the verdict and the second for the codes; treat any other reply (an empty one, or a sentence) as **unsafe**, so a broken guard fails closed.

## 2. Presidio: find and mask personal data

Microsoft Presidio finds personal data (names, emails, phone numbers, card numbers and more) with patterns plus a spaCy language model, and replaces it before the text goes to a model, a log or a trace.

### Install

In your project (after `uv python pin 3.12`):

```bash
uv add presidio-analyzer presidio-anonymizer
uv add "en_core_web_sm @ https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl"
```

Use the versions in [`../VERSIONS.md`](../VERSIONS.md). The second line adds spaCy's small English model (about 13 MB) **as a dependency in `pyproject.toml`**. Do not use `python -m spacy download`: it installs the model outside uv's lock, and the next `uv sync` or `uv add` removes it again. Presidio's default model is the large one (`en_core_web_lg`, about 400 MB); the course uses the small one and says so in the four lines below.

### The engine and one masked example

```python
# mask.py: find and mask personal data before it reaches a model or a log.
from presidio_analyzer import AnalyzerEngine
from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_anonymizer import AnonymizerEngine

nlp_engine = NlpEngineProvider(nlp_configuration={
    "nlp_engine_name": "spacy",
    "models": [{"lang_code": "en", "model_name": "en_core_web_sm"}],
}).create_engine()
analyzer = AnalyzerEngine(nlp_engine=nlp_engine, supported_languages=["en"])
anonymizer = AnonymizerEngine()

ENTITIES = ["PERSON", "EMAIL_ADDRESS", "PHONE_NUMBER", "CREDIT_CARD", "IBAN_CODE", "IP_ADDRESS", "LOCATION"]
text = ("Hi, this is Maria Lopez. Please refund order 581475 to my card 4111 1111 1111 1111. "
        "Email me at maria.lopez@example.com or call +44 20 7946 0958.")

results = analyzer.analyze(text=text, entities=ENTITIES, language="en")
for r in sorted(results, key=lambda r: r.start):
    print(f"{r.entity_type:14} {r.score:.2f}  {text[r.start:r.end]}")
print(anonymizer.anonymize(text=text, analyzer_results=results).text)
```

Output on 25 November 2026 (Windows 11, `uv run python mask.py`, about 45 seconds the first time while spaCy loads):

```text
PERSON         0.85  Maria Lopez
CREDIT_CARD    1.00  4111 1111 1111 1111
EMAIL_ADDRESS  1.00  maria.lopez@example.com
PHONE_NUMBER   0.40  +44 20 7946 0958
Hi, this is <PERSON>. Please refund order 581475 to my card <CREDIT_CARD>. Email me at <EMAIL_ADDRESS> or call <PHONE_NUMBER>.
```

- **The entities the course masks:** `PERSON`, `EMAIL_ADDRESS`, `PHONE_NUMBER`, `CREDIT_CARD`, `IBAN_CODE`, `IP_ADDRESS` and `LOCATION`. Pass the list as `entities=`: without it Presidio looks for every entity it knows, including `DATE_TIME` and `NRP`, which mask harmless text such as delivery dates.
- **The order number stays**: it is not personal data, and RefundDesk needs it.
- **Scores**: each finding has a score from 0 to 1. The small model is less sure than the large one, and phone numbers without context score low (0.40 above). Keep every finding (the default) rather than a high threshold: a missed card number costs more than a masked word.
- **Mistakes to expect**: the small spaCy model sometimes calls a product a `PERSON` (P10's card has you try it). Measure such false masks on the kit's normal refund messages, as P10 asks.

## 3. NeMo Guardrails (Stretch only)

NVIDIA's NeMo Guardrails wraps a model call in "rails": checks on the input and the output, written in a config folder. It is the Stretch goal in P10, not the course's main route.

```bash
uv add nemoguardrails
```

at the version in [`../VERSIONS.md`](../VERSIONS.md). It needs Python 3.11 to 3.13 (your project's 3.12 is fine). It pulls in many libraries (LangChain among them) and some have native parts: if Windows blocks one, see Smart App Control in [`../setup/windows.md`](../setup/windows.md). Its configuration names a model through its own settings; keep `temperature` out of any Gemini settings (API-DECISION rule 6), and point it at your `GUARD_MODEL` in Ollama or your own guard function if you can. Not run on the build machine (live check for the Stretch).

## Sources (read on 25 November 2026)

- Both guard families' Ollama pages (with the category lists): linked from [`../models.md`](../models.md), Sources
- Presidio: https://microsoft.github.io/presidio/ (analyzer, anonymizer, NLP engine configuration)
- spaCy models: https://github.com/explosion/spacy-models/releases/tag/en_core_web_sm-3.8.0
- NeMo Guardrails: https://docs.nvidia.com/nemo/guardrails/ and https://pypi.org/project/nemoguardrails/
- OWASP Top 10 for LLM Applications 2026: https://genai.owasp.org/top-10-for-llm-applications-2026/
