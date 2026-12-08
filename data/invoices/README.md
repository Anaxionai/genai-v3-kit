# Invoices and receipts for InvoiceScan (P7)

InvoiceScan (P7) reads **100 invoices and receipts** with a vision model and scores every field against the truth. They come as photos, scans and PDFs, some faded, tilted or several pages long, and a few contain the seller's own adding mistake.

**Everything is made up.** The sellers, buyers, addresses, GSTINs, invoice numbers and amounts are invented by `make_invoices.py` (seller names are made-up words such as "Velorami Stationers"; the only known name is the course's own invented company, Fernhill Software, as a buyer). Every GSTIN has the right format but a **wrong check character**, so it can never be a real registration. There are no people's names, phone numbers or real companies, so the files are safe to send to a free-tier model.

## Make your invoices

Make them **once, outside your repository**, in Git Bash:

```bash
uv run ~/genai-kit/data/invoices/make_invoices.py --student <your student id> --out ~/genai-data/invoices
```

Then set `INVOICES_DIR=~/genai-data/invoices` in InvoiceScan's `.env`. Git Bash expands the `~`; the script expands it too if it arrives unexpanded.

The lines at the top of the script (between `# /// script` and `# ///`) tell uv to install Pillow 13.0.0 (draws the pages) and matplotlib 3.11.2 (only for its DejaVu fonts, which have the rupee sign `₹`) in a separate environment, on Python 3.12 to 3.14. The first run downloads them (a few tens of MB, once); the build laptop then made the 100 files in about 90 seconds. You see:

```text
Writing to C:/Users/<you>/genai-data/invoices ...
  10 of 100
  ...
  100 of 100
wrote 100 invoices and truth.json
  60 invoices, 40 receipts; 25 jpg, 45 png, 30 pdf (12 with more than one page); 6 planted total_mismatch
```

The folder is about 20 MB. **The same student id always gives the same files and the same `truth.json`**, byte for byte, on any computer; capital letters and spaces around the id do not matter. Other ids get other documents with the same mix. Never commit the folder: make it again with the command.

- **Smart App Control blocks Pillow?** See [`../../setup/windows.md`](../../setup/windows.md) (turn it off or use the dev container).
- `--out` creates the folder; running again overwrites the files.

## The folder

```text
~/genai-data/invoices/
  inv-001.png  inv-002.jpg  inv-003.pdf  ...  inv-100.png
  truth.json
```

| Kind | Files | What it looks like |
|---|---|---|
| Photos | 25 `.jpg` (17 receipts, 8 invoices) | The page on a table, shot a little off-centre: perspective, shadow, uneven light, slight blur, JPEG compression; some also tilted or faded |
| Scans | 45 `.png` (18 receipts, 27 invoices), greyscale | Clean, or tilted 2-6.5 degrees on a grey scanner bed, or faded (low contrast, speckle), or both |
| PDFs | 30 `.pdf` (5 receipts, 25 invoices), **image PDFs with no text layer** | 18 one page, **12 with 2 or 3 pages**: the line items run over the pages and the totals are on the last page ("Continued on page 2", "Page 1 of 2") |

Invoices are A4 (1240 x 1754 pixels, 150 dpi) with a ruled table (`#`, Description, HSN/SAC, Qty, Rate, Amount); receipts are narrow till slips in a monospaced font.

## `truth.json`

```json
{
  "student": "stu001",
  "tax_rates": [0.0, 0.05, 0.18],
  "invoices": [
    {
      "id": "inv-001",
      "file": "inv-001.pdf",
      "pages": 1,
      "look": ["clean"],
      "planted": [],
      "fields": {
        "doc_type": "receipt",
        "seller_name": "Vorvor Caterers",
        "seller_gstin": "36JFGQW7484P6Z7",
        "invoice_number": "R052241",
        "invoice_date": "2026-10-07",
        "due_date": null,
        "buyer_name": null,
        "subtotal": 9644.2,
        "tax_total": 482.22,
        "total": 10126.42
      },
      "line_items": [
        {"description": "Working lunch, per plate", "quantity": 2, "unit_price": 241.0, "amount": 482.0},
        {"description": "Dinner buffet, per plate", "quantity": 1, "unit_price": 794.0, "amount": 794.0},
        {"description": "Coffee urn service", "quantity": 3, "unit_price": 1359.0, "amount": 4077.0},
        {"description": "Fruit platter", "quantity": 4, "unit_price": 987.8, "amount": 3951.2},
        {"description": "Sweet box, 500 g", "quantity": 1, "unit_price": 340.0, "amount": 340.0}
      ],
      "printed": {"date_format": "dd/mm/yyyy", "money": "indian", "currency": "₹", "amount_in_words": false}
    }
  ]
}
```

This is `inv-001` for the id `stu001`. The invoices are in id order, `inv-001` to `inv-100`.

**`fields`: exactly these 10 keys, the values printed on the page.** InvoiceScan scores them plus `line_items` (11 fields per invoice, 1,100 in all).

| Key | Value |
|---|---|
| `doc_type` | `"invoice"` (60) or `"receipt"` (40) |
| `seller_name` | As printed on an invoice. **Receipts print it in capitals** (`VORVOR CATERERS`); the truth is in normal case, so compare names without case |
| `seller_gstin` | 15 characters matching `\d{2}[A-Z]{5}\d{4}[A-Z][1-9A-Z]Z[0-9A-Z]`; `null` on 8 receipts from small shops with no GSTIN. Some invoices also print the **buyer's** GSTIN ("Buyer GSTIN: ..."): it is not `seller_gstin` |
| `invoice_number` | As printed (`INV-2026-0147`, `KE/25-26/0534`, `GST0457`); on receipts the bill number (`R052241`, `B-2231`, `4512`) |
| `invoice_date` | ISO `YYYY-MM-DD` |
| `due_date` | ISO, 0 to 120 days after the invoice date; `null` when none is printed (some invoices, every receipt) |
| `buyer_name` | The "Bill to" company on invoices; `null` on receipts |
| `subtotal`, `tax_total`, `total` | Rupees, numbers with at most 2 decimals. `tax_total` is CGST + SGST, or IGST. A receipt with no GST line has `tax_total` 0.0 and `subtotal` equal to `total` (put that rule in your prompt) |

**`line_items`**: 1 to 12 objects `{"description", "quantity", "unit_price", "amount"}`, in printed order; `amount` is `quantity * unit_price` rounded half up to 2 decimals; `quantity` is a whole number, or a decimal such as `1.5` on a few grocery and courier lines (kilograms). `subtotal` is the sum of the amounts.

**`look`**: tags from exactly `clean`, `photo`, `rotated`, `faded`, `multipage`. `clean` is never combined with another tag. Task 8 breaks accuracy down by tag; task 12 reports `rotated` and `faded`. For the id `stu001`: `clean` 31, `photo` 25, `rotated` 31, `faded` 24, `multipage` 12 (one file can have two tags).

**`planted`**: `[]`, or `["total_mismatch"]` on **6 invoices, 3 in `inv-001`-`inv-050` and 3 in `inv-051`-`inv-100`**: the printed total is not subtotal plus tax (two digits swapped, 9, 10 or 100 rupees out, or one of CGST/SGST left out). This is the seller's mistake on the paper, so `fields` holds the printed values and your cross-check should flag it. Every other document adds up exactly (within your 0.05 tolerance). `amount in words`, when printed, matches the printed total.

**`printed`** (extra, to explain your errors): the date format, the money style (`indian`, `western`, `plain`), the currency mark (`₹`, `Rs.` or none on a receipt) and whether the total is also written in words.

## `TAX_RATES` (task 9)

Copy this into `crosscheck.py`:

```python
TAX_RATES = [0.0, 0.05, 0.18]
```

Every document uses one GST rate: 5% (food, catering, cafés, groceries, medicines) or 18% (goods and services for offices), as after India's September 2025 GST change, so every invoice date is on or after 1 October 2025. `0.0` is only for the 8 receipts from small shops with no GSTIN and no GST line. Within a state the tax is split into CGST and SGST at half the rate each (`CGST @ 9%`, `SGST @ 9%`); between states it is IGST at the full rate (`IGST @ 18%`). The tax is rounded to paise once per line of tax, so `tax_total / subtotal` is well within 0.001 of the rate (task 9 allows 0.5 points).

## How things are printed (the traps)

- **Dates are day first**, in 5 formats: `05/03/2026`, `05-03-2026`, `5 Mar 2026`, `05.03.2026`, `05-Mar-2026`. About 4 in 10 have a day of 12 or less, so `05/03/2026` read month first gives a wrong but valid date (3 May). There is no American date anywhere.
- **Date range**: invoice dates fall between **2025-10-01 and 2026-10-31**, so none is in the future after 31 October 2026 and none is more than 3 years old before October 2028; task 9's `check_dates(inv, today)` passes on correct reads.
- **Money**: Indian grouping on about half (`1,23,456.50`), western on some (`123,456.50`), no commas on the rest (`123456.50`). The total carries `₹` or `Rs.`; the table headings say `Rate (₹)` or `Rate (Rs.)`. OCR models may not know `₹`. There is no round-off line.
- **Two GSTINs** on some invoices (seller at the top, buyer under "Bill to").
- **Receipts**: seller name in capitals, quantity and rate on the line under the item (`2 x 125.00`) with the amount at the right, a time beside the date, "Paid by Cash/UPI/Card".
- **Multi-page PDFs**: the totals are only on the last page; a model that reads page 1 alone misses them.
- **Tilted photos**: on a tilted receipt the amount at the right can look closer to the next item's line.
- **Faded pages** are readable by eye and by RapidOCR, but with lower confidence scores.

Checked on the build laptop for the id `stu001`: RapidOCR 3.10.0 (the course's local OCR) read the printed invoice number, date, subtotal, total, seller name, GSTIN and every line amount on 13 documents covering every look and file type, 131 of 133 values (the 2 misses on a faded 3-page PDF). The generator also checks its own truth before it writes `truth.json` (sums, rates, the GSTIN pattern, the date range, the tags, at least 5 planted) and stops with a message if one is wrong.

## `sample/`: three to look at first (cards 1-4)

| File | What it is | Truth |
|---|---|---|
| `sample/sample-1.jpg` | A photographed grocery receipt (`photo`) | adds up |
| `sample/sample-2.png` | A tilted, faded invoice scan (`rotated`, `faded`) | adds up |
| `sample/sample-3.pdf` | A two-page invoice PDF (`multipage`) | **`total_mismatch`**: its printed total does not equal subtotal plus tax |

`sample/truth.json` has the same format (3 entries, `"student": "sample"`). The samples were made with `uv run make_invoices.py --samples --out sample` (kit maintainers only).

## Licence

Synthetic, made by the kit, under the kit's MIT licence ([`../../LICENSE`](../../LICENSE)). The pages use the DejaVu fonts from matplotlib (Bitstream Vera licence, free to use and share).
