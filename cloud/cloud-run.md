# DocAnswer on Cloud Run, with its database on Cloud SQL

This guide is P11 tasks 18 to 20 (and the CP4 deploy task). It has **seven numbered parts**, and the briefs name the part to run:

| Part | What | Task |
|---|---|---|
| [1](#part-1-the-cloud-sql-instance) | The Cloud SQL instance `docanswer-db` | 18 |
| [2](#part-2-the-dockerfile-and-dockerignore) | The `Dockerfile` and `.dockerignore` | 18 |
| [3](#part-3-artifact-registry-build-and-push) | Artifact Registry: build and push the image | 18, 19 |
| [4](#part-4-load-your-data-into-cloud-sql) | Load your P5 data into Cloud SQL | 18 |
| [5](#part-5-the-database-url-secret-and-the-cloud-sql-client-role) | The `database-url` secret and the Cloud SQL Client role | 18 |
| [6](#part-6-deploy) | Deploy, check it live, read the logs, deploy `api:v2` | 18, 19 |
| [7](#part-7-reach-the-live-database-from-your-laptop) | Reach the live database from your laptop | 19 |

Do [`budget.md`](budget.md) first: the budget, the four APIs, the service account and the two secrets must exist. Commands and flags were checked on 26 Nov 2026 with the Google Cloud CLI's own `--help` (version 594.0.1) and Google's pages, linked beside each part. Nothing here was run on a real Google Cloud project: a mentor walks the whole path once before each cohort.

## Before you start (every Git Bash window)

```bash
PROJECT=docanswer-<your id>
REGION=asia-south1
SA=docanswer-run@$PROJECT.iam.gserviceaccount.com
IMAGE=$REGION-docker.pkg.dev/$PROJECT/docanswer/api
gcloud config set project "$PROJECT"
```

Work in your `docanswer/` folder (the task folder's copy). Start the lab database, because parts 4 and 7 use its `psql`:

```bash
(cd ~/genai-kit/lab && docker compose --profile db up -d)
```

**The clock starts in part 1.** The database costs about ₹1.44 an hour from the moment it exists until you delete it ([`README.md`](README.md)). Do tasks 18 to 21 in one week, and run [`teardown.md`](teardown.md) at the end of it.

## Part 1. The Cloud SQL instance

Cloud SQL runs PostgreSQL for you. DocAnswer gets the smallest machine type in the cheaper edition, one zone, no backups:

```bash
gcloud sql instances create docanswer-db \
  --database-version=POSTGRES_18 \
  --edition=ENTERPRISE \
  --tier=db-f1-micro \
  --region="$REGION" \
  --availability-type=zonal \
  --storage-type=SSD \
  --storage-size=10 \
  --no-backup \
  --no-final-backup
```

| Flag | Why |
|---|---|
| `--database-version=POSTGRES_18` | PostgreSQL 18, the same major version as the lab. It is Cloud SQL's default version (18.6 on 26 Nov 2026, [Database versions](https://docs.cloud.google.com/sql/docs/postgres/db-versions)), but you name it so it never changes under you |
| `--edition=ENTERPRISE` | For PostgreSQL 16 and later, "the default Cloud SQL edition is Enterprise Plus" ([Editions](https://docs.cloud.google.com/sql/docs/postgres/editions-intro)). Only Enterprise has the small shared-core machines |
| `--tier=db-f1-micro` | The smallest machine: a shared CPU and 0.6 GiB of memory, $0.0126 an hour in Mumbai ([pricing](https://cloud.google.com/sql/pricing), 26 Nov 2026). The CLI's help: "Enterprise Edition: Use --tier for shared-core instances (e.g., db-f1-micro, db-g1-small)" |
| `--availability-type=zonal` | One zone. `regional` (high availability) doubles the price |
| `--storage-type=SSD --storage-size=10` | 10 GB, the smallest size and the CLI's default |
| `--no-backup` | No daily backups. Your data still lives in the lab on your laptop |
| `--no-final-backup` | No backup kept after you delete the instance |

It takes about 10 minutes. Write the `Dockerfile` (part 2) while you wait. Then check:

```bash
gcloud sql instances describe docanswer-db --format="value(state,databaseVersion,settings.tier,settings.edition)"
```

It prints `RUNNABLE`, `POSTGRES_18`, `db-f1-micro` and `ENTERPRISE`.

**Stop and start.** `NEVER` stops the instance; `ALWAYS` starts it again ([Start, stop, and restart instances](https://docs.cloud.google.com/sql/docs/postgres/start-stop-restart-instance)):

```bash
gcloud sql instances patch docanswer-db --activation-policy=NEVER    # stop
gcloud sql instances patch docanswer-db --activation-policy=ALWAYS   # start
```

While it is stopped, "charges for storage and IP addresses continue to apply" (same page). In Mumbai a stopped hour costs $0.0148 against $0.0154 running, so stopping saves about ₹0.06 an hour. Stop it if you leave it for a weekend by mistake, but the real saving is the teardown at the end of the week. A stopped database makes the live DocAnswer fail, so start it again before you test.

## Part 2. The Dockerfile and .dockerignore

The image holds Python, your code and the libraries DocAnswer needs **to answer**. It does not need docling, which only **parses** PDFs when you build the index on your laptop. docling and a CUDA PyTorch would make the image 5 GB or more.

### Move docling to an `index` group

A **dependency group** is a named list of extra packages that `uv sync` can leave out. In `docanswer/`:

```bash
uv remove docling
uv add --group index docling
```

Then add these lines to `pyproject.toml`, so that on your laptop `uv sync` and `uv run` still install docling as before:

```toml
[tool.uv]
default-groups = ["dev", "index"]
```

The `Dockerfile` leaves the group out with `--no-group index`, which "always takes precedence over default groups" (`uv help sync`). If `api.py` imports a file that imports docling, the container stops at start with `ModuleNotFoundError: No module named 'docling'`: move that import inside the function that parses.

### Keep the CPU-only PyTorch

P5 task 10 put the CPU-only PyTorch lines in `pyproject.toml` ([`../VERSIONS.md`](../VERSIONS.md), "CPU-only PyTorch"). Check they are still there and that the lock has no CUDA packages:

```bash
grep -A2 'pytorch-cpu' pyproject.toml
grep -c '^name = "nvidia' uv.lock
```

The second line must print `0`. If it prints more, add the VERSIONS.md lines again and run `uv add torch torchvision`: `torch` must be a direct dependency.

### `Dockerfile`

Save this as `docanswer/Dockerfile`:

```dockerfile
FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:0.13.10 /uv /uvx /bin/
WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never UV_HTTP_TIMEOUT=300 \
    HF_HOME=/app/.cache/huggingface

# 1. The libraries, without the dev and index groups (no pytest, no docling)
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev --no-group index

# 2. The re-ranker, downloaded once now, so the service never downloads it
ARG RERANK_MODEL
RUN test -n "$RERANK_MODEL" && \
    uv run --no-sync python -c "import os; from sentence_transformers import CrossEncoder; CrossEncoder(os.environ['RERANK_MODEL'], device='cpu')"

# 3. Your code
COPY . .
ENV PATH="/app/.venv/bin:$PATH" HF_HUB_OFFLINE=1 RERANK_MODEL=$RERANK_MODEL
CMD ["sh", "-c", "exec fastapi run api.py --host 0.0.0.0 --port ${PORT:-8080}"]
```

- `python:3.12-slim` and `ghcr.io/astral-sh/uv:0.13.10` are the images in [`../VERSIONS.md`](../VERSIONS.md).
- `--frozen` installs exactly `uv.lock`, so the image has the versions you tested.
- The libraries are copied before your code: when only your code changes, Docker reuses the slow layer.
- `RERANK_MODEL` comes from your `.env` at build time (part 3). `HF_HUB_OFFLINE=1` makes the running service use the copy inside the image.
- Cloud Run sets `PORT` (8080) and sends requests to it ([Container runtime contract](https://docs.cloud.google.com/run/docs/container-contract)). `exec` lets Cloud Run stop the server cleanly.

### `.dockerignore`

Save this as `docanswer/.dockerignore`. Everything listed stays out of the image:

```text
**/.env
**/.venv/
data/
chroma/
cache/
results/
.git/
__pycache__/
.pytest_cache/
```

`.env` holds your key: it must never enter an image. Write `**/.env` and `**/.venv/`, not `.env` and `.venv/`: a plain `.env` line keeps out only the `.env` next to the `Dockerfile`, and a `.env` in any subfolder would be copied into the image with your key (a test build in November 2026 showed it). `data/`, `chroma/`, `cache/` and `results/` are files your laptop made; the live data comes from Cloud SQL (part 4).

## Part 3. Artifact Registry, build and push

Artifact Registry stores your images in your project. Create one Docker repository in your region, and let Docker sign in to it with your `gcloud` account:

```bash
gcloud artifacts repositories create docanswer --repository-format=docker --location="$REGION" --description="DocAnswer images"
gcloud auth configure-docker "$REGION-docker.pkg.dev"
```

`configure-docker` asks to update Docker's config file: answer `y`. Docker Desktop must be running. Build, check and push `api:v1`:

```bash
RERANK=$(grep '^RERANK_MODEL=' .env | cut -d= -f2- | tr -d '\r\n')
docker build --platform linux/amd64 --build-arg RERANK_MODEL="$RERANK" -t "$IMAGE:v1" .
docker images "$IMAGE"
docker run --rm "$IMAGE:v1" ls -a /app
docker push "$IMAGE:v1"
gcloud artifacts docker images list "$REGION-docker.pkg.dev/$PROJECT/docanswer"
```

- `--platform linux/amd64`: Cloud Run runs 64-bit Linux containers.
- `docker images` shows the size. Read **CONTENT SIZE**: the packed size that you push and that Artifact Registry stores. Aim for **under 1.5 GB**. A stand-in DocAnswer with this `Dockerfile` measured 919 MB (26 Nov 2026). 3 GB or more means docling or a CUDA PyTorch came in: go back to part 2.
- **DISK USAGE** is larger (the stand-in showed 4.07 GB), because it counts the packed and the unpacked copy on your laptop. Older Docker versions show one **SIZE** column, the unpacked size: aim for under 2.5 GB there.
- `ls -a /app` must not show `.env`. Paste both outputs and `cat .dockerignore` into `evidence.md`.
- The first push uploads about 1 GB. On a slow line that takes a long time. Later pushes upload only the changed layers.

For `api:v2` (task 19), build and push with `:v2` in place of `:v1`.

## Part 4. Load your data into Cloud SQL

DocAnswer's tables (`documents`, `chunks` with their embeddings, `users`, `history`, `answer_cache`) are in the lab database `docanswer`. You copy them with `pg_dump` from the lab container straight into Cloud SQL. No file with your data is left on disk.

1. A database and a user, with a random password that lives only in this Git Bash window:

```bash
gcloud sql databases create docanswer --instance=docanswer-db
DB_PASS=$(uv run --no-project python -c "import secrets; print(secrets.token_hex(16))" | tr -d '\r\n')
gcloud sql users create docanswer --instance=docanswer-db --password="$DB_PASS"
```

A user made this way is a member of `cloudsqlsuperuser`, so it can create extensions such as `vector` ([Cloud SQL users](https://docs.cloud.google.com/sql/docs/postgres/users)). `token_hex` gives only letters and digits, so the password is safe inside a URL in part 5.

2. Let **only your address** reach the database's public IP, and find that IP:

```bash
MY_IP=$(curl -s https://checkip.amazonaws.com | tr -d '\r\n')
gcloud sql instances patch docanswer-db --authorized-networks="$MY_IP/32"
DB_IP=$(gcloud sql instances describe docanswer-db --format="value(ipAddresses[0].ipAddress)")
echo "$MY_IP $DB_IP"
```

`/32` means this one address. If `patch` asks to continue, answer `Y`. `gcloud sql instances list` shows the same IP under `PRIMARY_ADDRESS`.

3. Copy the data:

```bash
docker exec genai-lab-postgres-1 pg_dump -U genai -d docanswer --no-owner --no-privileges \
  | docker exec -i -e PGPASSWORD="$DB_PASS" genai-lab-postgres-1 \
    psql "host=$DB_IP user=docanswer dbname=docanswer sslmode=require"
```

- `--no-owner --no-privileges`: the lab's user `genai` does not exist in Cloud SQL, so the copy is owned by `docanswer`.
- The dump starts with `CREATE EXTENSION IF NOT EXISTS vector`. pgvector's name in SQL is `vector`: "Refer to pgvector as vector in SQL commands, including the CREATE EXTENSION command" ([Work with vector embeddings](https://docs.cloud.google.com/sql/docs/postgres/work-with-vectors), read 26 Nov 2026). Cloud SQL lists pgvector 0.8.5 for PostgreSQL 13 and later ([Extensions](https://docs.cloud.google.com/sql/docs/postgres/extensions)); the lab has 0.8.7, and the dump works on either.
- psql prints `CREATE TABLE`, `COPY <rows>` and `CREATE INDEX` lines. One line `ERROR: must be owner of extension vector` is harmless: it appears only when the extension existed before the copy.

4. Check the copy, and start the live history and cache empty:

```bash
docker exec -i -e PGPASSWORD="$DB_PASS" genai-lab-postgres-1 psql "host=$DB_IP user=docanswer dbname=docanswer sslmode=require" <<'SQL'
SELECT extversion FROM pg_extension WHERE extname = 'vector';
SELECT count(*) AS chunks FROM chunks;
SELECT count(*) AS users FROM users;
TRUNCATE history, answer_cache;
SQL
docker exec genai-lab-postgres-1 psql -U genai -d docanswer -c "SELECT count(*) AS chunks FROM chunks"
```

The two `chunks` counts must match. If `extversion` prints nothing, run `CREATE EXTENSION IF NOT EXISTS vector;` the same way and copy again. The `TRUNCATE` makes task 19's dashboard count only live answers. Skip it for a table you do not have yet.

5. Close the door again:

```bash
gcloud sql instances patch docanswer-db --clear-authorized-networks
```

Cloud Run does not need an authorised network: it connects through Cloud SQL's own connector (part 5).

## Part 5. The `database-url` secret and the Cloud SQL Client role

Cloud Run reaches the instance through a Unix socket (a file-like connection on the same machine) at `/cloudsql/<connection name>` ([Connect from Cloud Run](https://docs.cloud.google.com/sql/docs/postgres/connect-run)). The **connection name** is `project:region:instance`:

```bash
CONN=$(gcloud sql instances describe docanswer-db --format="value(connectionName)")
echo "$CONN"
```

It prints `docanswer-<your id>:asia-south1:docanswer-db`. Store the address in socket form, in the same way as the key in [`budget.md`](budget.md) step 9:

```bash
printf '%s' "postgresql://docanswer:$DB_PASS@/docanswer?host=/cloudsql/$CONN" | gcloud secrets create database-url --data-file=-
gcloud secrets add-iam-policy-binding database-url --member="serviceAccount:$SA" --role=roles/secretmanager.secretAccessor
gcloud projects add-iam-policy-binding "$PROJECT" --member="serviceAccount:$SA" --role=roles/cloudsql.client --condition=None
```

- The empty host (`@/docanswer`) and `host=/cloudsql/...` tell psycopg to use the socket. Checked with psycopg 3.3.9: the address parses to `host='/cloudsql/<connection name>'`, `dbname='docanswer'`, `user='docanswer'`.
- `roles/cloudsql.client` lets `docanswer-run` connect to the instance. It is the only project-level role the service account gets.

Keep `DB_PASS` in this window for part 7. If you lose it, set a new one and store a new version of the secret:

```bash
DB_PASS=$(uv run --no-project python -c "import secrets; print(secrets.token_hex(16))" | tr -d '\r\n')
gcloud sql users set-password docanswer --instance=docanswer-db --password="$DB_PASS"
printf '%s' "postgresql://docanswer:$DB_PASS@/docanswer?host=/cloudsql/$CONN" | gcloud secrets versions add database-url --data-file=-
```

A running service reads `:latest` when an instance starts, so deploy again (part 6) after a new version.

## Part 6. Deploy

The model names come from your `.env`. The secrets come from Secret Manager, so they are **not** in this list:

```bash
ENV_VARS=$(grep -E '^(CHAT_MODEL|SMALL_MODEL|EMBED_MODEL|JUDGE_MODEL|RERANK_MODEL|MODEL_TIMEOUT_S|LOCAL_TIMEOUT_S|CACHE_TTL_HOURS|ROUTER_DAILY_BUDGET_INR)=' .env | tr -d '\r' | paste -sd, -)
echo "$ENV_VARS"
```

Check the line shows names and values only, and no key. Add any other non-secret setting your `api.py` reads. Leave out `GEMINI_API_KEY`, `JWT_SECRET`, `DATABASE_URL` and `PHOENIX_COLLECTOR_ENDPOINT`. Then deploy:

```bash
gcloud run deploy docanswer \
  --image "$IMAGE:v1" \
  --region "$REGION" \
  --service-account "$SA" \
  --max-instances 1 \
  --memory 1Gi \
  --cpu 1 \
  --add-cloudsql-instances "$CONN" \
  --set-secrets GEMINI_API_KEY=gemini-api-key:latest,JWT_SECRET=jwt-secret:latest,DATABASE_URL=database-url:latest \
  --set-env-vars "$ENV_VARS,LOCAL_ENABLED=0" \
  --allow-unauthenticated
```

| Flag | Why |
|---|---|
| `--service-account` | the service runs as `docanswer-run`, with its three secrets and Cloud SQL Client only |
| `--max-instances 1` | at most one instance: a burst of users queues or gets 429, and the bill cannot run away |
| `--memory 1Gi --cpu 1` | the smallest size that holds PyTorch and the re-ranker. A stand-in measured about 535 MiB for the server process after loading the re-ranker (see "Stuck?" if 1 GiB is too small). Instances that pass their memory limit "are terminated" ([Memory limits](https://docs.cloud.google.com/run/docs/configuring/services/memory-limits)) |
| `--add-cloudsql-instances` | mounts the socket at `/cloudsql/$CONN` |
| `--set-secrets` | each secret arrives as an environment variable, read when an instance starts ([Configure secrets](https://docs.cloud.google.com/run/docs/configuring/services/secrets)) |
| `LOCAL_ENABLED=0` | no Ollama in the cloud: the router uses the cloud routes only |
| `--allow-unauthenticated` | anyone can reach the address; DocAnswer's own sign-in (task 7) protects every answer |

No `--min-instances`: the minimum stays 0, so the service scales to zero when nobody asks. The first request after a quiet spell waits while an instance starts and loads the re-ranker (a **cold start**).

Read the address and check the service from outside:

```bash
URL=$(gcloud run services describe docanswer --region "$REGION" --format="value(status.url)")
echo "$URL"
curl -s "$URL/health"
read -r -p "DocAnswer user: " DA_USER; read -r -s -p "Password: " DA_PASS; echo
TOKEN=$(curl -s -X POST "$URL/token" --data-urlencode "username=$DA_USER" --data-urlencode "password=$DA_PASS" \
  | uv run --no-project python -c "import sys, json; print(json.load(sys.stdin)['access_token'])")
curl -s -X POST "$URL/ask" -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d '{"question": "How many days do I have to ask for a refund?"}'
curl -N -G "$URL/ask/stream" -H "Authorization: Bearer $TOKEN" --data-urlencode "question=Who approves a hotel above the limit?"
```

- The users are the ones you made with `add_user.py` in task 7: part 4 copied them.
- Use the field names of your own `AskRequest` and your P2 stream route if they differ from `question`.
- `curl -N` prints the streamed answer as it arrives, piece by piece.
- `read -s` keeps the password off the screen. Never paste the token into `evidence.md`.

The proof for `evidence.md` (task 18 step 9):

```bash
gcloud run services describe docanswer --region "$REGION" --format=yaml
```

Find `autoscaling.knative.dev/maxScale: '1'`, the `run.googleapis.com/cloudsql-instances` line, the three `secretKeyRef` entries and the `run.app` address. Then paste it.

**Logs.** Every line your app prints to standard output reaches Cloud Logging:

```bash
gcloud run services logs read docanswer --region "$REGION" --limit 30
```

**Deploy `api:v2`** (task 19). Build and push `:v2` (part 3), then:

```bash
gcloud run deploy docanswer --image "$IMAGE:v2" --region "$REGION"
gcloud run revisions list --service docanswer --region "$REGION"
```

A deploy that names only the image keeps every other setting, including the cap and the secrets. Each deploy makes a new **revision** (a numbered version of the service), and all traffic moves to it. Task 21 uses the revision list to roll back.

## Part 7. Reach the live database from your laptop

Task 19 runs `monitor/report.py` against the live data and applies an `ALTER TABLE` to Cloud SQL. There are two routes. Use route A unless your network changes its address often.

### Route A: your address, for as long as the work takes

```bash
MY_IP=$(curl -s https://checkip.amazonaws.com | tr -d '\r\n')
gcloud sql instances patch docanswer-db --authorized-networks="$MY_IP/32"
DB_IP=$(gcloud sql instances describe docanswer-db --format="value(ipAddresses[0].ipAddress)")
```

Run SQL through the lab container's `psql`, with only the new statements of the task in a file (here `migrate.sql`):

```bash
docker exec -i -e PGPASSWORD="$DB_PASS" genai-lab-postgres-1 psql "host=$DB_IP user=docanswer dbname=docanswer sslmode=require" < migrate.sql
```

Run the report with the live address in `DATABASE_URL`. Leave out `--env-file .env` here: the address you type on the command line must be the one the script reads.

```bash
DATABASE_URL="postgresql://docanswer:$DB_PASS@$DB_IP:5432/docanswer?sslmode=require" uv run python monitor/report.py
```

If your script loads `.env` with python-dotenv, the variable you set on the command line still wins: `load_dotenv()` does not override it by default.

Close the door when you finish:

```bash
gcloud sql instances patch docanswer-db --clear-authorized-networks
```

### Route B: the Cloud SQL Auth Proxy in a container

The proxy opens an encrypted tunnel with your Google sign-in, so no address needs to be allowed. It needs Application Default Credentials (a sign-in file the Google libraries read), which you remove afterwards:

```bash
gcloud auth application-default login
MSYS_NO_PATHCONV=1 docker run --rm -d --name cloudsql-proxy -p 127.0.0.1:6543:5432 \
  -v "$APPDATA\\gcloud\\application_default_credentials.json:/creds.json:ro" \
  -e GOOGLE_APPLICATION_CREDENTIALS=/creds.json \
  gcr.io/cloud-sql-connectors/cloud-sql-proxy:2.28.1 --address 0.0.0.0 --port 5432 "$CONN"
DATABASE_URL="postgresql://docanswer:$DB_PASS@localhost:6543/docanswer" uv run python monitor/report.py
docker stop cloudsql-proxy
gcloud auth application-default revoke
```

- Port 6543 on your laptop, because the lab's PostgreSQL already uses 5432.
- `2.28.1` was the newest proxy release on 26 Nov 2026 ([releases](https://github.com/GoogleCloudPlatform/cloud-sql-proxy/releases)).
- `revoke` cancels that sign-in and deletes the credentials file, so no sign-in file is left behind.

## The cost so far

Task 20 adds infrastructure to the cost per request, and task 21 writes `deploy/cost.md`. Count the hours and multiply by the dated prices in [`README.md`](README.md):

```bash
gcloud sql instances describe docanswer-db --format="value(createTime)"
date -u +%Y-%m-%dT%H:%M:%SZ
```

The hours between the two times, times $0.0154, is the database so far. Cloud Run's use is in the console: **Cloud Run**, your service, **Metrics**, "Billable container instance time". Then open **Billing**, **Reports**, choose your project, set **Group by** to **SKU**, and copy the rows as text with the date you read them. Costs reach the report hours late; [`teardown.md`](teardown.md) reads it again after the teardown.

## Stuck?

- **`instances create` says the tier is not supported.** Check `--edition=ENTERPRISE` is there: Enterprise Plus has no shared-core machines.
- **The deploy fails with "The user-provided container failed to start and listen on the port".** Read the logs (part 6). Usual causes: a docling import in `api.py` (part 2), a missing environment variable, or the database secret.
- **Logs show `Memory limit of 1024 MiB exceeded`.** Deploy again with `--memory 2Gi` and write the reason in `deploy/README.md`. Do not raise `--max-instances`.
- **`connection to server on socket "/cloudsql/.../.s.PGSQL.5432" failed`.** Check `--add-cloudsql-instances` used `$CONN`, the instance is `RUNNABLE` (not stopped), and `docanswer-run` has `roles/cloudsql.client`.
- **`Permission denied on secret`.** The `secretAccessor` binding on that secret is missing (part 5, or [`budget.md`](budget.md) step 9).
- **`--allow-unauthenticated` fails with a policy error on a centre's organisation account.** The organisation blocks public services. Ask your mentor, who may tell you to deploy with `--no-invoker-iam-check` instead, which turns off Cloud Run's own access check for this service.
- **`psql` times out in part 4 or 7.** Your public address changed (mobile data and many home routers change it). Run the `MY_IP` and `patch` lines again, or use route B.
- **`docker push` says `denied` or `unauthorized`.** Run `gcloud auth configure-docker "$REGION-docker.pkg.dev"` again and check `gcloud auth list`.
- **The build times out downloading packages.** The `Dockerfile` already waits 300 seconds per download (`UV_HTTP_TIMEOUT=300`). Run the build again: Docker keeps the finished layers.
