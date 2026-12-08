# The sample shop table for the map week

`shop.sql` creates one table, **`products`**, with **40 products** of a small made-up online shop, for your first SQL in the map week (MAP tasks 19 and 20). Every product, price and date is made up.

## Load it

The lab's PostgreSQL (the `db` profile, [`../../lab/README.md`](../../lab/README.md)) creates the empty database `map` the first time it starts. In Git Bash, with the lab running:

```bash
docker exec -i genai-lab-postgres-1 psql -U genai -d map < ~/genai-kit/data/map/shop.sql
```

`-i` sends the file from your laptop into the container. The output ends with:

```text
CREATE TABLE
INSERT 0 40
 products_loaded
-----------------
              40
(1 row)
```

The first time you also see `NOTICE: table "products" does not exist, skipping`: the file starts with `DROP TABLE IF EXISTS products;`, so running it again gives you a fresh copy of the table.

If `psql` says the database `map` does not exist (a lab volume made before the lab created it), make it once and load again:

```bash
docker exec genai-lab-postgres-1 psql -U genai -d postgres -c "CREATE DATABASE map;"
```

## The table

Seven columns (`\d products` in `psql` shows them):

| Column | What it holds |
|---|---|
| `sku` (text, primary key) | The stock code, unique, such as `KIT-001` (the letters show the category) |
| `name` (text) | The product name, such as `Steel Water Bottle 1L` |
| `category` (text) | One of 6 lower-case categories: `kitchen`, `electronics`, `books`, `clothing`, `garden`, `sports` |
| `price_rupees` (integer) | The price in whole rupees, from ₹99 to ₹49,999; half the products cost more than ₹1,000 |
| `stock` (integer) | How many are in the warehouse; several categories have products with fewer than 10, and one book has 0 |
| `rating` (numeric(2,1)) | The average customer rating, 3.6 to 4.8 |
| `added_on` (date) | The date the product was added to the shop, between 2019 and 2026 |

Words to try with `LIKE`: `Steel` (5 products), `Set`, `Pair`, `Jacket`.

## How it was made

Written for the kit by a short script; the file is plain SQL (UTF-8, LF line endings) that loads into any PostgreSQL with `psql -f` or from stdin. Checked by loading it twice into PostgreSQL 18 (`pgvector/pgvector:0.8.7-pg18-trixie`) on 26 November 2026.

## Licence

Made up by the kit and under the kit's MIT licence.
