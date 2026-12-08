# Two changed handbook documents (for P5 task 12)

This folder holds **exactly two PDFs**, with the same file names as two documents in `pdf/`. They are newer versions of those documents, for DocAnswer Pro's re-indexing task: copy them over the old ones in your `PDF_DIR` and your re-indexer should find exactly these two changed (a different file hash) and re-embed only their changed chunks.

The Markdown files in `docs/` stay at the old versions; only these PDFs change. A loop over `pdf/*.pdf` does not see this subfolder.

| File | Updated line | What changed | A question only the new version answers |
|---|---|---|---|
| `travel-hotels-and-meals.pdf` | `Updated: 2026-01-12` → `Updated: 2026-11-16` | **A number in a table**: in the hotel limits table on page 1, "Most cities in India" goes from **₹6,000** to **₹7,000** a night. Every other row and section is the same | "What is the hotel limit per night in most Indian cities?" Old answer ₹6,000; new answer **₹7,000** |
| `it-ai-tools.pdf` | `Updated: 2026-03-02` → `Updated: 2026-11-16` | **A new section**, `## AI note-takers in meetings`, before `## Reporting problems`: note-takers only in internal meetings and only Fernhill Assistant's meeting notes feature; say so at the start, anyone may ask to switch it off; never with a client, a candidate or a supplier, or in a meeting about one person's health, pay or performance; recordings deleted after 30 days; the meeting owner checks the summary before it is shared | "Can I use an AI note-taker in a meeting with a client?" Old version: no answer in the handbook; new answer: **no, only in internal meetings** |

So after the update, `travel-hotels-and-meals` has the same sections and only the hotel limits table changes (plus the `Updated:` line, if your chunks hold it), and `it-ai-tools` has one more section (9 instead of 8).

Both documents are team `all` in `teams.csv`. They were rendered by `../../make_pdfs.py` (its `UPDATES` list holds the exact changes), with the same layout as the other PDFs.
