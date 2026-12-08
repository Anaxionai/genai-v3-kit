# Lock down the account and set the budget alarm first

This guide is P11 task 17 (and the first deploy task of CP4). You install the Google Cloud CLI and secure your Google account. You create the project and set the budget alarm **before** anything can cost money. Then you turn on four APIs and put two secrets into Secret Manager.

Read [`README.md`](README.md) first: it says whose card you use and what the week costs. Run every command in **Git Bash**. Commands, flags and limits were checked on 26 Nov 2026 against Google's pages, linked beside each step. The flags were also checked with the CLI's own `--help` (Google Cloud CLI 594.0.1, the version in [`../VERSIONS.md`](../VERSIONS.md)).

## 1. Install the Google Cloud CLI

1. Download `GoogleCloudSDKInstaller.exe` from Google's page [Install the gcloud CLI](https://docs.cloud.google.com/sdk/docs/install-sdk) (the Windows tab) and run it.
2. Keep **Install Bundled Python** ticked. The CLI then brings its own Python and does not touch your uv Pythons.
3. On the last screen, untick **Start Google Cloud SDK Shell** and **Run 'gcloud init'**. You sign in from Git Bash in section 3 below.
4. Close Git Bash and open it again, so that it sees the new `PATH`. Then check:

```bash
gcloud --version
```

It prints `Google Cloud SDK 594.0.1` (or newer) and a few component lines.

**If Git Bash prints a Python error** (for example `Python was not found`), Git Bash found the Windows Store's Python shortcut instead of the CLI's bundled Python. Point the CLI at its own Python and try again:

```bash
ls "$LOCALAPPDATA/Google/Cloud SDK/google-cloud-sdk/platform/bundledpython/python.exe"
echo 'export CLOUDSDK_PYTHON="$LOCALAPPDATA/Google/Cloud SDK/google-cloud-sdk/platform/bundledpython/python.exe"' >> ~/.bashrc
source ~/.bashrc
gcloud --version
```

If the `ls` line says `No such file`, the installer put the CLI under `C:\Program Files (x86)\Google\Cloud SDK\` (an install for all users): use that folder in the `export` line instead.

## 2. Turn on 2-Step Verification

2-Step Verification (2SV: a second proof after your password, such as a passkey or a code from an app) protects the account that holds your card.

1. Open [Turn on 2-Step Verification](https://support.google.com/accounts/answer/185839) and follow it for the Google account you use for Google Cloud.
2. Choose a **passkey** or an **authenticator app**. Keep the backup codes on paper, never in the repository.
3. Under `## 2SV` in `evidence.md`, write the date and the method (passkey or app). Never write a code.

Google already requires 2SV to use the Google Cloud console with a personal Google account (from 12 May 2025). The `gcloud` CLI has no separate rule, but once 2SV is on it is part of every sign-in ([Mandatory multi-factor authentication](https://docs.cloud.google.com/docs/authentication/mfa-requirement), read 26 Nov 2026).

## 3. Sign in from Git Bash

```bash
gcloud auth login
```

A browser opens. Choose your account, pass 2SV, and allow the Google Cloud SDK. Back in Git Bash, check who is signed in:

```bash
gcloud auth list
```

The account with `*` is active. Use only `gcloud auth login` in this course. `gcloud auth application-default login` is needed only for the optional proxy in [`cloud-run.md`](cloud-run.md) part 7.

## 4. Create the project

A **project** holds every resource of one product, and its id is unique across all of Google Cloud. Use `docanswer-` and your portal id, in lowercase (6 to 30 characters: letters, digits and hyphens, starting with a letter).

```bash
PROJECT=docanswer-<your id>
REGION=asia-south1
gcloud projects create "$PROJECT" --name="DocAnswer live"
gcloud config set project "$PROJECT"
```

If `projects create` says the id is taken, add a digit (`docanswer-<your id>-2`) and use that id everywhere.

`PROJECT` and `REGION` live only in this Git Bash window. In every new window, set them again with the two lines above (the briefs say so in "Before you start"). `gcloud config set project` is remembered, so `gcloud` alone uses your project.

## 5. Link the billing account

Find the billing account's id (the form `0X0X0X-0X0X0X-0X0X0X`) and its currency:

```bash
gcloud billing accounts list
BILLING=<ACCOUNT_ID from the list>
gcloud billing accounts describe "$BILLING" --format="value(currencyCode)"
```

The last line prints the currency the account is charged in, for example `INR` or `USD`. Then link the project and check it:

```bash
gcloud billing projects link "$PROJECT" --billing-account="$BILLING"
gcloud billing projects describe "$PROJECT"
```

`billingEnabled: true` means the project can now spend money. **Go straight to step 6.**

On the centre's account, `billing accounts list` shows the centre's account once your mentor has given you the Billing Account User role. If it shows nothing, ask your mentor before you go on.

## 6. The budget alarm, first

A **budget** compares what the project costs with an amount you choose, and emails an alert at each threshold.

### Budgets alert. They do not stop spending

- Google's budgets page says: "Setting an alerts-only budget doesn't automatically cap Google Cloud or Google Maps Platform usage or spending". ([Create, edit, or delete budgets and budget alerts](https://docs.cloud.google.com/billing/docs/how-to/budgets), read 26 Nov 2026.) Cloud SQL keeps running, and costing money, after the 100% alert.
- Alerts come late. The same page says the first email can take hours after you create the budget. Costs also reach Cloud Billing hours after you use them.
- Google also offers **spend caps** on three services (the Gemini API, Cloud Run, Cloud Run functions). A spend cap pauses the service when a budget is reached. Cloud SQL, the part that costs money here, is not on the list ([Spend cap budgets](https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps), read 26 Nov 2026). The course uses an alerts-only budget and the teardown.
- The only way to stop the spending is to delete what you made: [`teardown.md`](teardown.md), the same week.

### Create it (your own card)

The budget is called `docanswer-live`: ₹500 a month, this project only, alerts at 50%, 90% and 100% of what you have spent.

```bash
gcloud billing budgets create \
  --billing-account="$BILLING" \
  --display-name=docanswer-live \
  --budget-amount=500INR \
  --calendar-period=month \
  --filter-projects="projects/$PROJECT" \
  --credit-types-treatment=exclude-all-credits \
  --threshold-rule=percent=0.5 \
  --threshold-rule=percent=0.9 \
  --threshold-rule=percent=1.0
```

- `--budget-amount`: the currency must be the billing account's currency from step 5. On a `USD` account, use `--budget-amount=6USD` (about ₹560).
- `--threshold-rule=percent=0.5`: the number is a fraction, so `0.5` is 50%. Without `basis=`, each rule compares money already spent.
- `--credit-types-treatment=exclude-all-credits`: the budget counts the cost **before** credits. On a Free Trial account every cost is paid by the credit, so a budget that counted credits would stay at ₹0 and never alert.
- By default the alert emails go to the billing account's administrators and users. On your own card, that is you.

Read it back:

```bash
gcloud billing budgets list --billing-account="$BILLING"
```

Paste the output under `## Budget` in `evidence.md`. Check that it shows `displayName: docanswer-live`, the amount, `projects/<your project number>` under the filter, and the three `thresholdPercent` values (`0.5`, `0.9`, `1.0`).

### On the centre's account

You cannot create budgets on the centre's billing account. Your mentor runs the same command with your project id, and sends you the text of `gcloud billing budgets list` for your budget. Paste that under `## Budget`. The alerts go to the centre's billing administrators, who tell your mentor.

## 7. Turn on four APIs

An **API** here is one Google Cloud product that your project may use. A new project can use only a short default list. Turn on exactly the four that DocAnswer needs:

```bash
gcloud services enable run.googleapis.com artifactregistry.googleapis.com secretmanager.googleapis.com sqladmin.googleapis.com
gcloud services list --enabled
```

| API | Why |
|---|---|
| `run.googleapis.com` | Cloud Run, which runs the container |
| `artifactregistry.googleapis.com` | Artifact Registry, which stores the image |
| `secretmanager.googleapis.com` | Secret Manager, which holds the three secrets |
| `sqladmin.googleapis.com` | the Cloud SQL Admin API: create the database, and let Cloud Run connect to it ([Connect from Cloud Run](https://docs.cloud.google.com/sql/docs/postgres/connect-run)) |

`services list --enabled` also shows APIs you did not turn on. New projects start with a default list: BigQuery, Cloud Logging, Cloud Monitoring, Cloud SQL, Cloud Storage, Service Usage and others ([Services enabled by default](https://docs.cloud.google.com/service-usage/docs/enabled-service), read 26 Nov 2026). Enabling Cloud Run can also turn on APIs it needs. Paste the list under `## APIs` and name the four that are yours.

## 8. The service account

A **service account** is an identity for a program, not a person. DocAnswer runs as `docanswer-run`, which gets only the roles it needs on each secret and, in [`cloud-run.md`](cloud-run.md) part 5, the Cloud SQL Client role. Give it **no** project roles now.

```bash
gcloud iam service-accounts create docanswer-run --display-name="DocAnswer on Cloud Run"
SA=docanswer-run@$PROJECT.iam.gserviceaccount.com
gcloud iam service-accounts list
```

If `gcloud` asks to enable `iam.googleapis.com` and retry, answer `y`, and add a line about it under `## APIs`.

## 9. The two secrets

Secret Manager keeps a value encrypted and gives it only to who you allow. You put each value in from a pipe (`--data-file=-` reads standard input), so it never appears on screen or in your shell history.

The Gemini key, read from your `.env` (change `<docanswer>` to the path of your `docanswer/` folder):

```bash
grep '^GEMINI_API_KEY=' <docanswer>/.env | cut -d= -f2- | tr -d '\r\n' | gcloud secrets create gemini-api-key --data-file=-
```

A new sign-in secret for the live service (not the one in your `.env`):

```bash
uv run --no-project python -c "import secrets; print(secrets.token_urlsafe(32))" | tr -d '\r\n' | gcloud secrets create jwt-secret --data-file=-
```

`tr -d '\r\n'` removes the line ending, so the secret holds the value only. Now let `docanswer-run`, and nobody else, read each secret:

```bash
for s in gemini-api-key jwt-secret; do
  gcloud secrets add-iam-policy-binding "$s" --member="serviceAccount:$SA" --role=roles/secretmanager.secretAccessor
done
gcloud secrets list
gcloud secrets get-iam-policy gemini-api-key
```

The policy shows one binding: `roles/secretmanager.secretAccessor` for `serviceAccount:docanswer-run@...`. You are the project's owner, so you can still manage the secrets.

**Never run `gcloud secrets versions access`.** It prints the secret, and a printed key ends up in a terminal log or a paste. If you put a wrong value in, add a new version from the same pipe with `gcloud secrets versions add <name> --data-file=-`.

## 10. The evidence to paste

| Heading in `evidence.md` | What |
|---|---|
| `## 2SV` | the date and the method, never a code |
| `## Budget` | `gcloud billing budgets list --billing-account=<id>` (your own, or the one your mentor sent) |
| `## APIs` | `gcloud services list --enabled`, with your four named |
| `## Secrets` | `gcloud secrets list` and `gcloud secrets get-iam-policy gemini-api-key` |
| `## Why` | one sentence each on 2SV, the budget first, the four APIs and the single role |

Replace the billing account id with `<billing account>` before you commit. It is not a secret, but it does not belong in a public repository.

## Check it again later

```bash
gcloud billing budgets list --billing-account="$BILLING"
gcloud services list --enabled
gcloud secrets list
```

Run these at the start of each cloud task. The budget must exist until the bill is final ([`teardown.md`](teardown.md)).

## Stuck?

- **`budgets create` says permission denied.** You need a billing role on the account (Billing Account Administrator or Billing Account Costs Manager). On the centre's account, your mentor creates the budget.
- **`budgets create` says the Cloud Billing Budget API is not enabled** for a project. Run `gcloud services enable billingbudgets.googleapis.com`, then run `budgets create` again with `--billing-project="$PROJECT"` added. Name this API under `## APIs`.
- **`budget amount` currency error.** The amount must use the billing account's currency (step 5).
- **No alert email.** Alerts come hours after the cost. Check that you are a billing administrator or user of the account (`gcloud billing accounts get-iam-policy "$BILLING"` on your own account).
- **`gcloud` asks a yes or no question.** Read it. Answer `y` only to enabling an API that this guide names.
- **`PERMISSION_DENIED` on `projects create` with a work or college Google account.** The organisation can block new projects. Use a personal Google account, or ask your mentor.
