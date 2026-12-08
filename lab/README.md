# The lab: PostgreSQL, Phoenix, Mailpit and Ollama in Docker

The lab is one Docker Compose file, [`compose.yaml`](compose.yaml), Compose project **`genai-lab`**. It runs the services your projects need on your own laptop. Each service has a **profile**; start only the one a task names, and stop it at the end of the task.

| Profile | Service | Address | What it is | From |
|---|---|---|---|---|
| `db` | `postgres` | `127.0.0.1:5432` | PostgreSQL 18 with the pgvector extension. User `genai`, password `genai`. Databases `map`, `datadesk`, `docanswer`, `refunddesk`, `capstone` | map week, P4 onwards |
| `trace` | `phoenix` | http://127.0.0.1:6006 (web page and OTLP over HTTP), `127.0.0.1:4317` (OTLP gRPC) | Arize Phoenix: see your traces. [`phoenix.md`](phoenix.md) | P6, P11 |
| `mail` | `mailpit` | SMTP `127.0.0.1:1025`, web http://127.0.0.1:8025 | Mailpit: a pretend mail server; emails never leave the laptop | P3 |
| `ollama` | `ollama` | http://127.0.0.1:11434 | Ollama in a container: **only** in the dev container or on a laptop without native Ollama | P1, P9 (fallback) |

Every port listens on `127.0.0.1` only: nobody else on your network can reach them. Write `127.0.0.1`, not `localhost`, in `.env` and in code: on Windows a `localhost` connection tries `::1` first, which can take seconds (for PostgreSQL, minutes). A browser copes with either. The image versions are pinned in `compose.yaml` and listed in [`../VERSIONS.md`](../VERSIONS.md).

Docker Desktop must be running ([`../setup/windows.md`](../setup/windows.md)). All commands below run in **Git Bash**, in the lab folder:

```bash
cd ~/genai-kit/lab
```

## Start and stop one profile

```bash
docker compose --profile db up -d      # start
docker compose --profile db ps         # check: STATUS says Up (healthy)
docker compose --profile db down       # stop; the data stays in the volume
```

Replace `db` with `trace`, `mail` or `ollama`. Two profiles at once, when a task says so (P6 and P11 run the database and Phoenix together):

```bash
docker compose --profile db --profile trace up -d
docker compose --profile db --profile trace down
```

The container names are `genai-lab-<service>-1`: `genai-lab-postgres-1`, `genai-lab-phoenix-1`, `genai-lab-mailpit-1`, `genai-lab-ollama-1`.

### What keeps your data, and what deletes it

| Command | Containers | Data |
|---|---|---|
| `docker compose --profile db stop`, then `start` | stopped, started again | kept |
| `docker compose --profile db down`, then `up -d` | deleted, made again | **kept**: it lives in a named volume (`volumes:` at the bottom of `compose.yaml`) |
| `docker compose --profile db down -v` | deleted | **deleted**: `-v` removes the volumes too. The next `up` starts empty and creates the databases again |

The named volumes are `genai-lab_pgdata` (PostgreSQL), `genai-lab_phoenix-data` (Phoenix's traces) and `genai-lab_ollama-models` (pulled models). See them with `docker volume ls`. Mailpit has **no** volume: it keeps emails in memory, so `down` deletes them (`stop` and `start` keep them).

## PostgreSQL (`db`)

On the first start with an empty volume, PostgreSQL runs [`init/01-databases.sql`](init/01-databases.sql). It creates five databases and turns on the `vector` extension (pgvector) in each:

| Database | Used by |
|---|---|
| `map` | the map week's shop table: load `~/genai-kit/data/map/shop.sql` into it |
| `datadesk` | P4 DataDesk |
| `docanswer` | P5 DocAnswer Pro, P11 DocAnswer live |
| `refunddesk` | P6 RefundDesk (LangGraph's checkpoints and store too), P10 |
| `capstone` | your capstone |

The `map` database already exists: you do not need `CREATE DATABASE map;`.

The first start takes about a minute: PostgreSQL runs these scripts, stops and starts again. Wait until `docker compose --profile db ps` says `(healthy)` before you run `psql`; before that you may see `the database system is shutting down` or `No such file or directory`.

### Open `psql`, the PostgreSQL prompt

```bash
docker exec -it genai-lab-postgres-1 psql -U genai -d docanswer
```

Change `docanswer` to the database you need. Useful commands at the `docanswer=#` prompt:

| Command | Does |
|---|---|
| `\l` | list the databases |
| `\dt` | list the tables in this database |
| `\d chunks` | show one table's columns, types and indexes |
| `\dx` | list the extensions (you see `vector`) |
| `\q` | quit |

Run one statement without opening the prompt: `docker exec genai-lab-postgres-1 psql -U genai -d docanswer -c "SELECT count(*) FROM chunks;"`.

If Git Bash says **"the input device is not a TTY"**, put `winpty` in front: `winpty docker exec -it genai-lab-postgres-1 psql -U genai -d docanswer`. Only `-it` (an interactive prompt) needs it.

**A role you created yourself** (P4 creates the read-only role `datadesk_reader`) signs in the same way, through the container's own connection, with no password: `docker exec -it genai-lab-postgres-1 psql -U datadesk_reader -d datadesk`. From Python on your laptop it needs the password you gave it.

### Send a SQL file

Use `-i` (not `-it`) and `<`: the file goes in through standard input, so you need no `docker cp` and no `MSYS_NO_PATHCONV`:

```bash
docker exec -i genai-lab-postgres-1 psql -U genai -d docanswer < schema.sql
docker exec -i genai-lab-postgres-1 psql -U genai -d map < ~/genai-kit/data/map/shop.sql
docker exec -i genai-lab-postgres-1 psql -U genai -d datadesk < ~/genai-kit/data/shop/sample.sql
```

Add `-v ON_ERROR_STOP=1` after `psql` to stop at the first error instead of running on.

### Connect from Python

The connection string for `.env` (`DATABASE_URL`):

```bash
DATABASE_URL=postgresql://genai:genai@127.0.0.1:5432/docanswer
```

```python
import os

import psycopg
from pgvector.psycopg import register_vector  # only when you store vectors

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    register_vector(conn)
    print(conn.execute("SELECT current_database(), version()").fetchone())
```

Install with `uv add "psycopg[binary]" pgvector` at the versions in [`../VERSIONS.md`](../VERSIONS.md). If Windows blocks psycopg's binary (`An Application Control policy has blocked this file`), see Smart App Control in [`../setup/windows.md`](../setup/windows.md).

Inside your own Compose file, a container reaches the lab's database at `host.docker.internal:5432`, not `localhost`.

## Phoenix (`trace`)

Start it, open http://localhost:6006, and send traces to `PHOENIX_COLLECTOR_ENDPOINT=http://127.0.0.1:6006/v1/traces`. Everything else is in [`phoenix.md`](phoenix.md). The first start takes a minute while Phoenix prepares its database; `curl -s http://localhost:6006/healthz` prints `OK` when it is ready.

## Mailpit (`mail`)

```bash
docker compose --profile mail up -d
```

Open http://localhost:8025: the inbox is empty. Your code sends to `SMTP_HOST=127.0.0.1`, `SMTP_PORT=1025`, with no user name, password or TLS:

```python
import os
import smtplib
from email.message import EmailMessage

msg = EmailMessage()
msg["From"] = "taskpilot@fernhill.example"
msg["To"] = "alex.chen@fernhill.example"
msg["Subject"] = "Meeting notes"
msg.set_content("Here are the notes from today.")
with smtplib.SMTP(os.environ.get("SMTP_HOST", "127.0.0.1"), int(os.environ.get("SMTP_PORT", "1025"))) as smtp:
    smtp.send_message(msg)
```

Your tests read and clear the inbox through Mailpit's API:

```bash
curl -s "http://localhost:8025/api/v1/messages?limit=10"    # the newest messages, as JSON
curl -s -X DELETE "http://localhost:8025/api/v1/messages"   # delete every message
```

Each message has `ID`, `From`, `To` (a list of `{"Name", "Address"}`), `Subject`, `Snippet` and `Created`. The full API is at https://mailpit.axllent.org/docs/api-v1/.

**Mailpit in your own Compose file** (TaskPilot, P3): copy the `mailpit` service from `compose.yaml` and delete its `profiles:` line. It has no volume, so you need nothing else. Inside Compose your app reaches it by its service name: `SMTP_HOST=mailpit`, `SMTP_PORT=1025`. Stop the lab's Mailpit first (`docker compose --profile mail down`), or ports 1025 and 8025 are taken.

## Ollama (`ollama`): only without native Ollama

On a normal Windows laptop you run Ollama for Windows ([`../setup/windows.md`](../setup/windows.md)), not this profile. Use the profile in the dev container, or if you cannot install Ollama. Both listen on port 11434, so never run both.

```bash
docker compose --profile ollama up -d
docker exec genai-lab-ollama-1 ollama pull <LOCAL_MODEL>        # the name from ../models.md
docker exec genai-lab-ollama-1 ollama run <LOCAL_MODEL> --think=false "Say hello in five words."
curl -s http://localhost:11434/api/tags                         # the models you have pulled
```

Your code uses it exactly like native Ollama: `http://127.0.0.1:11434` for the `ollama` library, `OLLAMA_BASE_URL=http://127.0.0.1:11434/v1` for the OpenAI-compatible API. It runs on the CPU only (no GPU in the container), so answers are slower than native Ollama on a laptop with a GPU. Pulled models stay in the `genai-lab_ollama-models` volume until `down -v`.

## Laptops with 8 GB of memory

- **One profile at a time.** Measured on 25 Nov 2026: PostgreSQL used 55 to 85 MB and Phoenix 490 to 670 MB (idle, and after a few traces); Mailpit is small. With `db` and `trace` together (P6, P11), close browser tabs you do not need and do not run a local model at the same time.
- Limit Docker's memory with `~/.wslconfig` ([`../setup/windows.md`](../setup/windows.md), Docker Desktop section), and quit Docker Desktop while a local model runs.
- Stop the lab at the end of every task: `docker compose --profile <name> down`.

## If something goes wrong

| What you see | What to do |
|---|---|
| `error during connect` or `Is the docker daemon running?` | Start Docker Desktop and wait for **Engine running**, then try again. |
| `no configuration file provided: not found` | You are not in the lab folder: `cd ~/genai-kit/lab`. |
| `Bind for 127.0.0.1:5432 failed: port is already allocated` | Another PostgreSQL uses port 5432 (another Compose project, or PostgreSQL installed on Windows). Run `docker ps` and stop the other container, or stop the PostgreSQL service in Windows Services. The same for 6006, 1025, 8025 and 11434. |
| `database "map" does not exist` (or another course database) | The volume was made before the init script had that database. Back up anything you need, then `docker compose --profile db down -v` and `up -d` again. |
| `password authentication failed for user "genai"` | The volume was made with another password. `down -v`, then `up -d`. |
| `the input device is not a TTY` | Put `winpty` in front of the `docker exec -it ...` command. |
| A path like `C:/Program Files/Git/...` appears in a `docker` error | Put `MSYS_NO_PATHCONV=1` in front of a `docker` command that names a path inside a container ([`../setup/windows.md`](../setup/windows.md)). |
| Phoenix answers `401 Unauthorized` | Your `compose.yaml` is older than the kit's: `git -C ~/genai-kit pull`, then `docker compose --profile trace up -d` again. [`phoenix.md`](phoenix.md) explains. |
| `curl http://localhost:6006` fails right after `up` | Phoenix needs up to a minute on its first start. Wait, then try again; `docker compose --profile trace logs phoenix` shows its progress. |
