"""Build DataDesk's database from the shop CSV: schema, COPY, clean, returns, row counts.

Run it from datadesk/ after get_retail.py and make_returns.py (about 4 minutes):

    uv run --env-file .env python load_shop.py

Everything happens in one `with psycopg.connect(os.environ["DATABASE_URL"]) as conn:` block, so the
whole load is one transaction: if any step fails, nothing is half-loaded.
"""

from pathlib import Path

HERE = Path(__file__).parent
SALES_CSV = HERE / "data" / "online_retail_II.csv"
RETURNS_CSV = HERE / "data" / "returns.csv"
TABLES = ["customers", "products", "orders", "order_lines", "returns"]


def run_sql_file(cur, path: Path) -> None:
    """Run every statement in the SQL file at `path` with the cursor `cur`.

    Read the file as UTF-8 text and send it to PostgreSQL; nothing is returned.
    """
    raise NotImplementedError("TODO(task 8): run the SQL file with the cursor")


def copy_csv(cur, table: str, path: Path) -> None:
    """Load the CSV file at `path` (with a header line) into `table` with COPY ... FROM STDIN.

    Use `cur.copy(...)` with FORMAT csv and HEADER true, and write the file in blocks, never all
    111 MB at once. An empty CSV field arrives as NULL. "extra data after last expected column"
    means the table has fewer columns than the file.
    """
    raise NotImplementedError("TODO(task 8): COPY the CSV into the table in blocks")


def main() -> None:
    """Run schema.sql, COPY the sales CSV into raw_sales, run load.sql, COPY returns.csv into
    returns, then print each of TABLES with its row count (compare them with the kit README)."""
    raise NotImplementedError("TODO(task 8): the load in one connection block, then the row counts")


if __name__ == "__main__":
    main()
