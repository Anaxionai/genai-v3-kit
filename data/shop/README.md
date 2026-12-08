# The shop data for DataDesk (P4) and RefundDesk (P6)

DataDesk (P4) answers questions about two years of **real sales of a UK online gift shop** from a PostgreSQL database: five tables you build and load yourself, plus a returns table made for you. RefundDesk (P6) looks up the same orders through DataDesk's `get_order` tool, and its refund cases ([`../refunds/`](../refunds/README.md)) are built from them.

The sales data itself is never in the kit or in your repository: you download it.

| File | What it does |
|---|---|
| `get_retail.py` | Downloads the published workbook and saves it as one CSV file, `data/online_retail_II.csv` (from the DE course kit, unchanged apart from paths and messages). |
| `make_returns.py` | Writes **your own** returns table, `data/returns.csv` (2,000 rows). |
| `sample.sql` | A small copy of the five tables (204 orders, 100 returns) for the first cards and the practice task. |

## Source and licence

- **Dataset:** "Online Retail II", UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/502/online+retail+ii
- **DOI:** https://doi.org/10.24432/C5CG6D
- **Creator:** Daqing Chen. Donated to the repository on 20 September 2019.
- **What it is:** every sale of a UK-based online shop from 1 December 2009 to 9 December 2011. The shop sells gift-ware, and many of its customers are wholesalers. Customers are numbers only: there are no names, emails or addresses in it.
- **Licence:** Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/legalcode
  You may copy, change and share the data, also for paid work, if you credit the source, link the licence and say what you changed.
- **What the kit changes:** `get_retail.py` converts the workbook from Excel (`.xlsx`) to CSV, joins its two worksheets into one file and adds two columns, `Sheet` and `SheetRow`. It does not change any value. `make_returns.py` adds made-up returns (the shop published none). `sample.sql` is a small selection after the load rules below.

**Citation** (as the UCI page gives it). Copy it into your `datadesk/README.md` (task 26):

```text
Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D.
```

**Licence line** to copy with it:

```text
Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changed copy: converted from .xlsx to one CSV file with the course kit's ~/genai-kit/data/shop/get_retail.py (the two worksheets joined, the columns Sheet and SheetRow added), cleaned into five tables by the three load rules, with made-up returns from make_returns.py.
```

The UCI page is not connected with this course and does not endorse it.

## Get the data (task 8)

In your `datadesk/` folder in Git Bash:

```bash
uv run ~/genai-kit/data/shop/get_retail.py --out data
uv run ~/genai-kit/data/shop/make_returns.py --student <your student id>
```

The first lines of each script (between `# /// script` and `# ///`) tell uv what it needs: `get_retail.py` needs Python 3.12 or newer and `openpyxl` (reads Excel files); `make_returns.py` needs nothing but Python. uv builds a separate environment for each script, so your own project is not changed.

`get_retail.py` downloads `https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip` (45,622,418 bytes) and converts the workbook inside it. On the build laptop the conversion took about 2 minutes after the download (the whole run took 3 to 7 minutes, depending on the download). You see:

```text
Downloading https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip (about 45 MB) ...
  10 MB
  20 MB
  30 MB
  40 MB
Converting the workbook to CSV (about 2 minutes) ...
Sheet Year 2009-2010: 525,461 rows
Sheet Year 2010-2011: 541,910 rows
Wrote data/online_retail_II.csv: 1,067,371 rows, 10 columns
```

The result, `data/online_retail_II.csv`, is 116,441,405 bytes (about 111 MB). `make_returns.py` then takes 10 to 40 seconds and prints:

```text
Wrote data/returns.csv: 2000 rows (from 768,865 order lines that could be returned)
```

Git must not commit either file: your `.gitignore` holds `data/`.

- **Slow internet?** Download the zip once (a mentor can share it), then: `uv run ~/genai-kit/data/shop/get_retail.py --out data --zip <path to online+retail+ii.zip>`.
- **Stopped half-way?** Run the same command again. The script writes `online_retail_II.csv.part` first and renames it only at the end.
- **`WARNING: expected 1,067,371 rows`?** The publisher may have changed the file. Tell your mentor before you go on: the briefs' numbers come from this exact file.
- **`make_returns.py` says the CSV is not found?** Run it in the folder that holds `data/`, or pass `--data <folder>`.

## The CSV's ten columns

UTF-8, comma separated, one header line. A value with a comma in it is in double quotes, so read it with `csv` or `COPY`, never with `split(",")`. Empty means missing (`COPY ... CSV` reads it as `NULL`).

| # | Column | What it holds | Example |
|---|---|---|---|
| 1 | `Invoice` | The invoice number: 6 digits; starts with `C` for a cancellation, `A` for a bad-debt adjustment | `489434`, `C489449` |
| 2 | `StockCode` | The product code, usually 5 digits and an optional letter; some are services (`POST`) | `85123A` |
| 3 | `Description` | The product name | `WHITE HANGING HEART T-LIGHT HOLDER` |
| 4 | `Quantity` | Units on the line; negative on cancellations and stock adjustments | `12`, `-1` |
| 5 | `InvoiceDate` | `YYYY-MM-DD HH:MM:SS` | `2009-12-01 07:45:00` |
| 6 | `Price` | Unit price in **pounds sterling (£)**, up to 3 decimals | `6.95`, `0.001` |
| 7 | `Customer ID` | A 5-digit customer number; empty when unknown | `13085` |
| 8 | `Country` | The customer's country | `United Kingdom` |
| 9 | `Sheet` | `Year 2009-2010` or `Year 2010-2011` (added by the kit) | `Year 2009-2010` |
| 10 | `SheetRow` | The row in that worksheet; row 2 is the first data row (added by the kit) | `2` |

## The five tables (and the staging table)

`raw_sales` holds the CSV as text; the five tables are what DataDesk's model may read. These statements are the ones the course checked (PostgreSQL 18):

```sql
CREATE TABLE raw_sales (invoice text, stock_code text, description text, quantity text, invoice_date text,
                        price text, customer_id text, country text, sheet text, sheet_row text);
CREATE TABLE customers (customer_id integer PRIMARY KEY, country text NOT NULL);
CREATE TABLE products (stock_code text PRIMARY KEY, description text);
CREATE TABLE orders (invoice_no text PRIMARY KEY, customer_id integer REFERENCES customers (customer_id),
                     ordered_at timestamp NOT NULL, country text NOT NULL, is_cancelled boolean NOT NULL);
CREATE TABLE order_lines (line_id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                          invoice_no text NOT NULL REFERENCES orders (invoice_no),
                          stock_code text NOT NULL REFERENCES products (stock_code),
                          quantity integer NOT NULL, unit_price numeric(10, 3) NOT NULL);
CREATE TABLE returns (return_id integer PRIMARY KEY, invoice_no text NOT NULL REFERENCES orders (invoice_no),
                      stock_code text NOT NULL REFERENCES products (stock_code),
                      quantity integer NOT NULL CHECK (quantity > 0), returned_on date NOT NULL, reason text NOT NULL);
```

| Table | Key | Points to | Notes |
|---|---|---|---|
| `customers` | `customer_id` | | `country` is `MIN(country)` per customer (13 customers appear with two countries) |
| `products` | `stock_code` | | `upper(trim(StockCode))`; `description` is `MIN(description)` per code |
| `orders` | `invoice_no` | `customers` | one row per invoice; `customer_id` may be `NULL` (unknown customer); `is_cancelled` is `invoice LIKE 'C%'` |
| `order_lines` | `line_id` | `orders`, `products` | one row per CSV line kept; the same product can appear twice on one invoice |
| `returns` | `return_id` | `orders`, `products` | your `data/returns.csv` |

Indexes for joins and filters (task 8): `orders(customer_id)`, `orders(ordered_at)`, `order_lines(invoice_no)`, `order_lines(stock_code)`, `returns(invoice_no)`.

## The three load rules

`load.sql` runs one `DELETE` on `raw_sales`, then fills the tables in key order (customers and products, then orders, then lines):

1. **Drop the first sheet's rows dated from 2010-12-01.** 1 to 9 December 2010 is in both worksheets, row for row; the course keeps the second sheet's copy.
2. **Drop invoices starting with `A`** (bad-debt adjustments).
3. **Drop rows with price 0** (stock adjustments and free lines).

Then: stock codes become `upper(trim(StockCode))`; `customers` and `products` take `MIN()` as in the table above; `orders` takes `MIN()` of customer, date and country per invoice (83 invoices have more than one customer, date or country in the raw file: `MIN()` decides). After the rules no product has a `NULL` description, and every negative quantity is on a cancelled order.

**Revenue**, in every brief, is `sum(quantity * unit_price)` over the lines of orders that are not cancelled. **Money is in pounds sterling**, not rupees.

## The row counts

Measured on the build laptop (26 November 2026, `pgvector/pgvector:0.8.7-pg18-trixie`, loaded in about 3 minutes). Yours must match, except `returns`, which is 2,000 for everyone but different rows:

| Table | Rows |
|---|---|
| `customers` | 5,939 |
| `products` | 4,759 |
| `orders` | 48,368 (8,292 cancelled, 3,498 with no customer) |
| `order_lines` | 1,038,818 |
| `returns` | 2,000 |

Other numbers the briefs use: orders run from 2009-12-01 to 2011-12-09; customers live in 41 countries; an inner join of `orders` to `customers` keeps 44,870 of the 48,368 orders.

## Your returns table (`make_returns.py`)

Online Retail II has no returns, so the kit makes 2,000 for you. `data/returns.csv` has the header

```text
return_id,invoice_no,stock_code,quantity,returned_on,reason
```

| Column | Rule |
|---|---|
| `return_id` | 1 to 2000, in date order |
| `invoice_no`, `stock_code` | A real order line that could be returned: kept by the three load rules, invoice not cancelled, customer known, quantity above 0; the stock code in upper case without spaces; one candidate per (invoice, stock code), so a return names one product of one order (768,865 candidates) |
| `quantity` | 1 to the smaller of the line's quantity and 6 |
| `returned_on` | The invoice date plus 1 to 30 days, an ISO date such as `2010-03-14` |
| `reason` | `damaged` (weight 30), `wrong item` (20), `not as described` (20), `arrived late` (15), `changed mind` (15) |

The seed is `"datadesk-returns:" + <your id in lower case, without spaces at the ends>`, so the same id gives the same file on any computer, and your mentor can make yours again. Other ids give other rows. These reasons are the shop's return reasons; they are not the refund reason codes of RefundDesk's policy.

**The join trap (task 2).** Joining `returns` to `order_lines` on `invoice_no` alone multiplies rows: for the id `stu001` it gives 89,140 rows for 2,000 returns. On both keys (`invoice_no` and `stock_code`) it gives 2,058: still more than 2,000, because the same product can appear on two lines of one invoice. Your numbers differ a little, but the pattern is the same.

## The sample shop (`sample.sql`, task 1 and the practice task)

A small copy of the five tables to learn on before the full load. Load it into the lab's `datadesk` database:

```bash
docker exec -i genai-lab-postgres-1 psql -U genai -d datadesk < ~/genai-kit/data/shop/sample.sql
```

It starts with `DROP TABLE IF EXISTS returns, order_lines, orders, products, customers;`, so you can run it again; it never touches `raw_sales`. Task 8's full load replaces it. What is in it (106 KB):

| Table | Rows | How it was chosen (from the full load) |
|---|---|---|
| `orders` | 204 | Every order of 12 regular customers (6 to 9 orders each), of one small customer from each of 17 countries, 36 orders with no customer, 20 more cancelled orders, and an order with product `85123A` |
| `order_lines` | 1,485 | Every line of those orders |
| `customers`, `products` | 48, 850 | The ones those orders use, with the full load's values |
| `returns` | 100 | `make_returns.py`'s rules on the sample's lines, seed `sample` |

It covers both years (8 orders in 2009, 106 in 2010, 90 in 2011), 20 countries, 47 cancelled orders and 36 with no customer, and 12 customers with more than 5 orders. Every practice question of task 7 returns at least one row on it (checked). Joining `returns` to `order_lines` on both keys gives exactly 100 rows here; the full data shows the duplicate-line trap above.

## Known traps the briefs rely on

- **Cancelled orders** (`C…`) have negative quantities. Revenue leaves them out; a refund for one is refused (P6).
- **Unknown customers**: 3,498 orders have `customer_id IS NULL`. An inner join to `customers` drops them silently.
- **Repeated lines**: the same product can appear on more than one line of an invoice. Join `returns` on both keys and still expect a few extra rows.
- **Not-products**: codes such as `POST`, `DOT`, `M`, `C2`, `D`, `BANK CHARGES` are services or adjustments, not goods.
- **Country names**: `EIRE` (Ireland), `RSA` (South Africa), `USA`, `Unspecified`, `European Community`, `Channel Islands`.
- **Prices with 3 decimals** (`0.001`): `unit_price` is `numeric(10, 3)`; round money to 2 decimals only for display.
