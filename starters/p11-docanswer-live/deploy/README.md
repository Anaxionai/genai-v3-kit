# DocAnswer on Cloud Run: the exact deploy

TODO(task 18): every command you ran, in order, from `~/genai-kit/cloud/cloud-run.md`. Write
`<placeholders>` for ids and passwords: no secret value, key, token or password in this file.

## Before you start

TODO(task 18): the `PROJECT`, `REGION`, `SA` and `IMAGE` lines (with `<your id>`).

## Part 1. The Cloud SQL instance

TODO(task 18): the `gcloud sql instances create docanswer-db ...` command.

## Part 2. The Dockerfile and .dockerignore

TODO(task 18): the `uv remove docling` and `uv add --group index docling` lines, the
`[tool.uv] default-groups` lines, and the two `grep` checks with what they printed.

## Part 3. Artifact Registry, build and push

TODO(task 18): the repository, `configure-docker`, build, `docker images`, `ls -a /app`, push.

## Part 4. Load your data into Cloud SQL

TODO(task 18): database, user (password from a shell variable only), authorised network, the
`pg_dump | psql` line, `--clear-authorized-networks`.

## Part 5. The database-url secret and the Cloud SQL Client role

TODO(task 18): the secret from stdin, `secretAccessor`, `roles/cloudsql.client`.

## Part 6. Deploy

TODO(task 18): `gcloud run deploy docanswer ...` with `--max-instances 1`, the three
`--set-secrets`, `LOCAL_ENABLED=0`; the `URL=` line and the `curl` checks. Task 19 adds `api:v2`.

## Part 7. Reach the live database from your laptop

TODO(task 19): the route you used for `monitor/report.py` and the `ALTER TABLE`, and how you closed it.
