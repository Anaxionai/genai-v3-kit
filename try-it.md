# Try it: free sites where you practise in the browser

Learn cards ask you to **try** each new idea for 15 to 20 minutes. These free sites let you do that with nothing to install, except the tools in the last two tables, which run on your laptop.
Every address was opened on 25 November 2026 and answered with status 200, except where a row says otherwise.
A site that needs an account says so in its row.

**Privacy rule for every AI site below:** type only made-up text or the kit's synthetic data. Never paste personal data, real messages, your resume or an API key.

## Language models and prompts

| Site | Address | Use it for |
|---|---|---|
| Google AI Studio | https://aistudio.google.com/ | Chat with the Gemini models from [`models.md`](models.md), change the system instruction and the output format, and see the token count of your prompt. Select **Get code** to see the call in Python (it may show the older `generate_content`: the course uses the calls in `models.md`). Needs your Google account; free |
| AI Studio: speech generation | https://aistudio.google.com/generate-speech | Type a short synthetic line, pick a voice and a style, and listen: text to speech before you write the P8 code |
| AI Studio: live mode | https://aistudio.google.com/live | Talk to (or type to) a model that answers by voice, with interruptions: the Live API idea in P8. A microphone is optional; typing works |
| Tokenizer Playground (Hugging Face) | https://huggingface.co/spaces/Xenova/the-tokenizer-playground | Type a sentence and see how it splits into tokens. Try a long word, a number, an emoji and a sentence in Hindi or Tamil |
| Tiktokenizer | https://tiktokenizer.vercel.app/ | The same idea with other models' tokenizers. Each model family splits text differently, so Gemini's counts (`hello/ask.py --count`) will not match exactly |
| Transformer Explainer | https://poloclub.github.io/transformer-explainer/ | Type your own text into a small GPT-2 model running in the browser and watch attention, the next-token probabilities and the effect of temperature and sampling |
| LLM Visualization | https://bbycroft.net/llm | A 3D walk through every step of a small transformer, layer by layer |
| Text Arena leaderboard | https://arena.ai/leaderboard/chat/text | People's blind votes between models, as a ranking. (Our automatic check on 25 Nov 2026 was refused with 403 by the site's bot filter; it opens in a browser) |
| Gandalf (Lakera) | https://gandalf.lakera.ai/ | A game: trick a chatbot into telling you a password, level by level. The best way to feel why prompt injection is hard to stop |
| TensorFlow Embedding Projector | https://projector.tensorflow.org/ | Explore word embeddings in 3D: search a word and see its nearest neighbours by meaning. Use a laptop; it loads 10,000 points |
| TensorFlow Playground | https://playground.tensorflow.org/ | Train a tiny neural network in the browser: change the layers, the noise and the training/test split, and watch the loss |

## Python and data

| Site | Address | Use it for |
|---|---|---|
| Python Tutor | https://pythontutor.com/visualize.html | Run Python one line at a time and watch the variables, lists, dictionaries and function calls change |
| futurecoder | https://futurecoder.io/ | A free Python course for beginners, with exercises and hints, in the browser |
| regex101 | https://regex101.com/ | Build and test a regular expression (choose the Python flavour) with an explanation of each part |
| Kaggle notebooks | https://www.kaggle.com/code | Python notebooks in the browser, with a free GPU after phone verification ([`setup/kaggle.md`](setup/kaggle.md)). Needs a Kaggle account |
| Gradio Playground | https://www.gradio.app/playground | Edit a small Gradio app in the browser and see the page change: practice before the P7 demo page |

## SQL and vectors

| Site | Address | Use it for |
|---|---|---|
| SQLBolt | https://sqlbolt.com/ | Short interactive SQL lessons, `SELECT` to `GROUP BY` and joins, each with an exercise |
| DB Fiddle | https://www.db-fiddle.com/ | Run SQL on a real PostgreSQL in the browser: paste a `CREATE TABLE`, some `INSERT`s and your query |
| `psql` in the lab | [`lab/README.md`](lab/README.md) | The pgvector "playground" of the course: `docker exec -it genai-lab-postgres-1 psql -U genai -d docanswer`, then try `SELECT '[1,2,3]'::vector <=> '[1,2,4]'::vector;` (the cosine distance, about 0.0085). pgvector's own guide: https://github.com/pgvector/pgvector |

## JSON and APIs

| Site | Address | Use it for |
|---|---|---|
| JSONLint | https://jsonlint.com/ | Paste a model's answer and see at once whether it is valid JSON, and where it breaks |
| JSON Schema Validator | https://www.jsonschemavalidator.net/ | Paste a JSON Schema (from `YourModel.model_json_schema()`) on the left and an answer on the right, and see every rule it breaks |
| jq play | https://play.jqlang.org/ | Pick fields out of JSON with `jq` filters, such as `.[] \| .category` |
| httpbin | https://httpbin.org/ | Send requests and see exactly what a server received. `https://httpbin.org/status/429` always answers `429`, so you can test your retry code without using your quota |
| Hoppscotch | https://hoppscotch.io/ | Send GET and POST requests from the browser and read the status code, headers and body |

## Diagrams, Git and security

| Site | Address | Use it for |
|---|---|---|
| Mermaid Live Editor | https://mermaid.live/ | Draw diagrams from text: `flowchart` for a pipeline or an agent graph, `sequenceDiagram` for a tool call, subgraphs for trust boundaries, `xychart-beta` for a small chart. If it renders here, it renders on GitHub too |
| Learn Git Branching | https://learngitbranching.js.org/ | Type real Git commands and watch commits and branches move in a picture. Do the "Main" levels first |
| OWASP Top 10 for LLM Applications 2026 | https://genai.owasp.org/top-10-for-llm-applications-2026/ | Not interactive: the ten biggest risks in LLM apps, 2026 edition (`LLM01:2026` Prompt Injection, `LLM02:2026` Sensitive Information Disclosure, `LLM03:2026` Excessive Agency and the rest). The older 2025 list is at https://genai.owasp.org/llm-top-10/ |

## On your laptop

| Tool | How to start it | Use it for |
|---|---|---|
| MCP Inspector | `npx @modelcontextprotocol/inspector@2.16.0 uv run server.py` in the folder of your MCP server | A web page that connects to your MCP server, lists its tools and lets you call them by hand, with the JSON messages on show. Needs Node.js ([`setup/windows.md`](setup/windows.md)). Full steps in [`mcp/README.md`](mcp/README.md) |
| Phoenix | `docker compose --profile trace up -d` in `~/genai-kit/lab`, then http://localhost:6006 | Your app's traces as a tree of spans: [`lab/phoenix.md`](lab/phoenix.md) |
| Mailpit | `docker compose --profile mail up -d` in `~/genai-kit/lab`, then http://localhost:8025 | The inbox of the pretend mail server: [`lab/README.md`](lab/README.md) |
| Ollama | `ollama run <LOCAL_MODEL> --verbose` | Chat with a local model; `--verbose` adds the timing lines (`eval rate` is tokens per second) |
