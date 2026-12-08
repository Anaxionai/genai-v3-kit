# Google Cloud for P11 and CP4

In P11 (weeks 21 and 22) you put DocAnswer on the internet with Google Cloud Run. In CP4 (week 28) you do the same with your capstone. These guides hold every command. The briefs name the guide and the part to run.

This is the only place in the course where you can spend real money. Read this page once before P11 task 17, then follow the guides in this order:

| Order | Guide | What you do | Tasks |
|---|---|---|---|
| 1 | [`budget.md`](budget.md) | Install the Google Cloud CLI and turn on 2-Step Verification. Create the project and set the budget alarm **first**. Turn on four APIs, then make the service account and the secrets | P11 task 17; the first CP4 deploy task |
| 2 | [`cloud-run.md`](cloud-run.md) | Parts 1 to 7: the Cloud SQL database, the image, Artifact Registry, the data load, the database secret, the deploy, and reaching the live database from your laptop | P11 tasks 18 to 20; the CP4 deploy task |
| 3 | [`teardown.md`](teardown.md) | Delete everything, paste the empty listings, read the bill | P11 task 21; the CP4 cost and teardown task |

**Do P11 tasks 18 to 21 in one week.** The database costs money every hour it exists. You create it at the start of the week and delete it at the end.

## The rules (STANDARD §15.7)

- 2-Step Verification on your Google account, and the budget alarm, come **before** anything that can cost money.
- The Gemini key, the sign-in secret and the database address live in **Secret Manager** (Google's store for secrets). They never go into the image, the repository or a command you paste.
- One Cloud Run instance at most (`--max-instances 1`), the smallest sizes, and scale to zero (no instance runs while nobody asks).
- The proof is `gcloud` output pasted as text into `evidence.md`. You may look at the console (Google Cloud's web pages), but a screenshot is not the evidence.
- Teardown the same week, with the empty listings pasted.
- No password, key, token or other secret in any committed file.

## Whose card: the billing account

A **billing account** is the Google Cloud account that pays. Every project you make is linked to one. Google needs a billing account even for the free tier: "A Google Cloud billing account is required to access the Google Cloud Free Tier" ([free features page](https://docs.cloud.google.com/free/docs/free-cloud-features), read 26 Nov 2026). A billing account needs a card or another payment method.

Your mentor tells you which route you take before week 21:

| Route | Who pays | Who sets the budget | What you need |
|---|---|---|---|
| **Your own card** | you | you, in [`budget.md`](budget.md) step 6 | a card that Google accepts for Google Cloud |
| **The centre's account** | the centre | your mentor, who sends you the budget listing to paste | your mentor gives your Google account the **Billing Account User** role (`roles/billing.user`) on the centre's billing account. Then you can link your project to it |

**Google Cloud Free Trial.** A new Google Cloud customer can start a Free Trial: "a $300 Welcome credit to spend over 90 days". You still "must provide a credit card or other payment method". "You will not be billed for any Google Cloud usage" during the trial ([free features page](https://docs.cloud.google.com/free/docs/free-cloud-features), read 26 Nov 2026). Everything in these guides works on a Free Trial account. The Cloud SQL hours then come out of the credit. When the trial ends without an upgrade, Google stops the projects, and deletes them after 30 more days.

**Not confirmed** (no real account was used to write these guides): which Indian cards (debit, credit, RuPay) Google accepts for Google Cloud, and whether signing up from India asks for a prepayment. If Google refuses your card, tell your mentor and use the centre's account.

## What it costs

Prices below are Google's published US dollar prices, read on **26 Nov 2026**. In rupees we use **₹93.35 per US dollar** (the FBIL reference rate of 19 Nov 2026). A billing account in rupees pays Google's own rupee price for each item (the Cloud Platform SKUs page). So your bill can differ by a few paise.

### Cloud SQL: the only part with no free tier

Cloud SQL (Google's managed PostgreSQL) has no free tier: the free features page does not list it. DocAnswer uses the smallest machine type, `db-f1-micro` (a shared CPU, 0.6 GiB of memory), in Enterprise edition. It runs in Mumbai (`asia-south1`) with 10 GiB of SSD storage and no backups.

| Item (Mumbai, `asia-south1`) | Price (USD) | Per hour, USD | Per hour, ₹ |
|---|---|---|---|
| `db-f1-micro` instance, while it runs | $0.0126 / hour | $0.0126 | ₹1.18 |
| SSD storage, 10 GiB, running or stopped | $0.000279452 / GiB hour | $0.0028 | ₹0.26 |
| **Running instance with its storage** | | **$0.0154** | **₹1.44** |
| Public IPv4 address while the instance is stopped ("IPv4 addresses while idle") | $0.012 / hour | $0.012 | ₹1.12 |
| **Stopped instance: storage and its address** | | **$0.0148** | **₹1.38** |

Source: [Cloud SQL pricing](https://cloud.google.com/sql/pricing), region set to Mumbai (asia-south1), read 26 Nov 2026. The same page shows `db-f1-micro` at $0.0105 an hour in Iowa (`us-central1`), so Mumbai costs 20% more for the instance.

**One P11 week.** The longest the database lives is one week, 168 hours: 168 × $0.0154 = **$2.59, about ₹241**. If you create it on Monday morning and delete it on Friday evening (about 105 hours), it costs about $1.62, about ₹151.

**Stopping saves almost nothing in Mumbai.** A stopped instance still pays for its storage and its public address. An hour stopped costs $0.0148; an hour running costs $0.0154. The saving is about ₹0.06 an hour. The money is saved by **deleting** the instance at the end of the week ([`teardown.md`](teardown.md)).

Shared-core machine types are "not covered by the Cloud SQL SLA" (the service promise) (same pricing page). That is fine for a course week, and it is a fair answer in an interview about cost and risk.

### What the free tier covers each month

The free tier is per billing account, and resets every month. These limits come from the [free features page](https://docs.cloud.google.com/free/docs/free-cloud-features) and the product pricing pages, read on 26 Nov 2026.

| Product | Free each month | What DocAnswer uses in P11 | Price above the free tier (USD) |
|---|---|---|---|
| Cloud Run (request-based billing, the default) | 180,000 vCPU-seconds, 360,000 GiB-seconds, 2 million requests | a few hundred requests and a few thousand vCPU-seconds, so inside the free tier | Mumbai is a Tier 1 region: $0.000024 per vCPU-second, $0.0000025 per GiB-second, $0.40 per million requests ([Cloud Run pricing](https://cloud.google.com/run/pricing)) |
| Artifact Registry storage | 0.5 GB | one image of about 1 GB packed (two tags share most of it) | $0.000136986 per GiB hour, about $0.10 per GiB a month: about $0.01 (₹1) for one week ([Artifact Registry pricing](https://cloud.google.com/artifact-registry/pricing)) |
| Secret Manager | 6 active secret versions, 10,000 access operations, 3 rotation notifications | 3 secret versions, a few dozen accesses | $0.000082192 per version hour, $0.03 per 10,000 accesses ([Secret Manager pricing](https://cloud.google.com/secret-manager/pricing)) |
| Cloud Build | 2,500 build-minutes on `e2-standard-2` | **not used**: you build the image on your laptop with Docker | $0.006 a minute ([Cloud Build pricing](https://cloud.google.com/build/pricing)) |
| Cloud SQL | **none** | `db-f1-micro`, at most 168 hours | see the table above |

Cloud Run says: "The free tier usage is aggregated across projects by billing account and resets every month". On the centre's account, every student's project shares one free tier. So in a busy week the centre's bill can show a few rupees of Cloud Run. Your `deploy/cost.md` (P11 task 21) uses your own project's line in the billing report.

The Gemini API key is not billed by Google Cloud: it stays on the free tier of the Gemini API, as in every other module.

## The region: Mumbai, `asia-south1`

Every resource in these guides is in **`asia-south1`** (Mumbai):

- It is close to you, so answers arrive faster than from the US or Europe.
- Cloud Run prices Mumbai as **Tier 1**, its cheapest tier. Delhi (`asia-south2`) is Tier 2, which costs more ([Cloud Run pricing](https://cloud.google.com/run/pricing), read 26 Nov 2026).
- Cloud SQL's `db-f1-micro` costs the same in Mumbai and Delhi ($0.0126 an hour).
- The image, the database and the service in one region means no charge for data moving between them.

In Git Bash you keep it in a variable: `REGION=asia-south1`. Every guide uses `$REGION`.

## What the course never turns on

These cost money, or open your account to others, and no task needs them. If a tutorial or a chat AI suggests one, do not do it:

- Cloud SQL **Enterprise Plus**, high availability (`--availability-type=regional`), automatic backups, read replicas. Google's default edition for PostgreSQL 16 and later is Enterprise Plus, so part 1 names `--edition=ENTERPRISE` on purpose.
- Cloud Run **minimum instances** (`--min-instances` or `--min` above 0), GPUs, more than one instance, more than 1 vCPU.
- Compute Engine virtual machines, Google Kubernetes Engine, load balancers, custom domains, VPC connectors, Cloud NAT.
- Vertex AI or other paid AI services in Google Cloud: DocAnswer keeps calling the Gemini API with your own free key.
- **Service account keys** (JSON key files). Nothing in this course downloads a key. GitHub Actions never deploys to Google Cloud: you deploy from your laptop.
- Phoenix in the cloud. Phoenix stays in the lab on your laptop; the live service sends no traces ([`../lab/phoenix.md`](../lab/phoenix.md)).
- Cloud Build triggers and source deploys (`gcloud run deploy --source`): you build the image yourself, so you see its size and contents.

## GitHub and the cloud

The P11 evaluation gate (`docanswer-eval-gate.yml`) runs in GitHub Actions with the Actions secret `GEMINI_API_KEY` and the repository variables `CHAT_MODEL` and `JUDGE_MODEL`. **Your mentor adds them**, because students may not have admin rights on their repository. GitHub never gets a Google Cloud credential.

## CP4: the same guides for your capstone

In CP4 you run the same three guides for your capstone. Change only the names, and keep everything else:

| P11 name | CP4 name |
|---|---|
| project `docanswer-<id>` | `capstone-<id>` (or the short product name from your `PLAN.md`, 6 to 30 characters) |
| budget `docanswer-live` | `capstone-live` |
| service account `docanswer-run` | `capstone-run` |
| Cloud SQL instance `docanswer-db`, database and user `docanswer` | `capstone-db`, database and user `capstone` (from the lab database `capstone`) |
| Artifact Registry repository `docanswer`, images `api:v1`, `api:v2` | repository `capstone`, same image tags |
| Cloud Run service `docanswer` | `capstone` |
| secrets `gemini-api-key`, `jwt-secret`, `database-url` | the same three names, in the new project |

Your capstone may not need PostgreSQL in the cloud. Then skip parts 1, 4, 5 and 7 of [`cloud-run.md`](cloud-run.md). Leave `sqladmin.googleapis.com` out of the APIs and `--add-cloudsql-instances` out of the deploy. Then the week costs close to ₹0. Agree this with your mentor at the plan review.

A new project needs a new budget: run [`budget.md`](budget.md) again from step 4.
