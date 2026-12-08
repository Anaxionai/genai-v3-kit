# Tear it all down and read the bill

This guide is the end of P11 task 21 (and the CP4 cost and teardown task). You delete everything you made, prove that nothing is left with four empty listings, and record the real cost.

A budget alert does not stop spending ([`budget.md`](budget.md) step 6). **Deleting is the only thing that stops the bill.** Do it in the same week as you created the database. Do it after the drill and after you record your 2-minute demo.

Commands were checked on 26 Nov 2026 with the Google Cloud CLI's own `--help` (version 594.0.1). Run them in Git Bash.

## Before you start

```bash
PROJECT=docanswer-<your id>
REGION=asia-south1
SA=docanswer-run@$PROJECT.iam.gserviceaccount.com
gcloud config set project "$PROJECT"
```

Write down the hours first, for `deploy/cost.md`: they are gone once the instance is deleted.

```bash
gcloud sql instances describe docanswer-db --format="value(createTime)"
date -u +%Y-%m-%dT%H:%M:%SZ
gcloud run revisions list --service docanswer --region "$REGION"
```

## 1. Delete, in this order

`--quiet` answers the "Do you want to continue?" question with yes. Read each command before you run it: a deletion cannot be undone.

```bash
# The service first, so nothing uses the database or the secrets any more
gcloud run services delete docanswer --region "$REGION" --quiet

# The database: the hourly charge stops here
gcloud sql instances delete docanswer-db --quiet

# The images
gcloud artifacts repositories delete docanswer --location "$REGION" --quiet

# The three secrets
for s in gemini-api-key jwt-secret database-url; do
  gcloud secrets delete "$s" --quiet
done

# The service account's project role, then the service account
gcloud projects remove-iam-policy-binding "$PROJECT" --member="serviceAccount:$SA" --role=roles/cloudsql.client --condition=None
gcloud iam service-accounts delete "$SA" --quiet
```

- Deleting `docanswer-db` deletes its data. Your data is still in the lab on your laptop.
- Part 1 of [`cloud-run.md`](cloud-run.md) created the instance with `--no-final-backup`, so no backup is kept, and none is billed, after the deletion.
- If the drill left a second Cloud SQL instance or a second service, delete it the same way.

Free the disk space on your laptop too (the image takes 2 GB or more there):

```bash
docker rmi "$REGION-docker.pkg.dev/$PROJECT/docanswer/api:v1" "$REGION-docker.pkg.dev/$PROJECT/docanswer/api:v2"
```

## 2. The four listings that must be empty

```bash
gcloud run services list --region "$REGION"
gcloud sql instances list
gcloud artifacts repositories list --location "$REGION"
gcloud secrets list
```

Each one must list nothing. `gcloud` then prints `Listed 0 items.` (or no rows). Paste all four commands with their output under `## Teardown` in `evidence.md`.

One more check, for your own safety (paste it too):

```bash
gcloud iam service-accounts list
```

`docanswer-run` must be gone from the list. Google can create a default service account of its own in a new project: that one is not yours to delete.

A listing is not empty? Delete what it shows, then paste the listing again.

## 3. The bill

Costs reach Cloud Billing hours after you use them, and Cloud SQL's last hours can take a day. Read the report twice: today, and the next day.

1. In the console, open **Billing**, then **Reports** ([Cloud Billing reports](https://docs.cloud.google.com/billing/docs/how-to/reports)).
2. Choose your billing account. Under **Projects**, select only your project.
3. Set the time range to the current month, and **Group by** to **SKU**.
4. Copy the rows as text: the SKU (for example the Cloud SQL `db-f1-micro` line and the storage line), the usage and the cost. Write the date and time you read them.

"The cost is reported in the currency that your Cloud Billing account is charged in" (same page). On an INR account the figures are in rupees. On a Free Trial account, the report shows the cost and the same amount as credit: record the cost before credits.

On the centre's account you may not see the report. Your mentor reads your project's rows and sends them to you.

## 4. `deploy/cost.md`

Task 21 asks for these parts:

| Part | What to write |
|---|---|
| Hours | for each resource: Cloud SQL (from `createTime` to the deletion), Cloud Run (billable instance time from its Metrics tab), Artifact Registry (the days the image was stored) |
| Prices | the dated prices from [`README.md`](README.md): $0.0126 an hour for `db-f1-micro` in Mumbai, $0.000279452 per GiB hour for SSD storage, Cloud Run's free tier and Tier 1 prices; your rupee rate and its date |
| Estimate | hours × price for each line, and the total in dollars and rupees |
| 30 days | the same service left on for 30 days (720 hours). The database alone: 720 × $0.0154 = $11.08, about ₹1,035. Add your own Cloud Run and Artifact Registry lines |
| Real cost | the billing report's figure for your project, with **both** dates you read it |

Your estimate and the report may differ by more than a few rupees. Then write which line differs and why: late costs, the rupee rate, or something you forgot to delete.

## 5. Afterwards

- **Keep the budget** until the report has stopped changing, a few days after the teardown. It costs nothing, and it alerts you if something still runs.
- **Optional: shut the project down.** This is an extra safety net, after you have read the bill:

```bash
gcloud projects delete "$PROJECT"
```

Google stops billing and every resource in the project, and deletes it after 30 days. Until then `gcloud projects undelete "$PROJECT"` brings it back. A deleted project's id cannot be used again, so CP4 uses a new project anyway ([`README.md`](README.md), "CP4").

- If you used route B in [`cloud-run.md`](cloud-run.md) part 7, check that you ran `gcloud auth application-default revoke`.

## Stuck?

- **`instances delete` says deletion protection is on.** Turn it off, then delete: `gcloud sql instances patch docanswer-db --no-deletion-protection`.
- **`repositories delete` takes minutes.** It deletes every image inside. Let it finish, then list again.
- **`secrets delete` says not found.** It is already gone. The listing is the proof.
- **The billing report shows ₹0 today.** Costs arrive late. Read it again the next day and write both dates.
- **The report still shows Cloud SQL costs days after the teardown.** Run `gcloud sql instances list` again. If it is empty, the costs are for the hours before the deletion, reported late.
