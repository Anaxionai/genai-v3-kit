"""Run model SQL only as datadesk_reader: read-only, a timeout and a row limit."""

ROW_LIMIT = 200


def run_readonly(sql: str) -> dict:
    """Run `sql` as datadesk_reader and return {"columns", "rows", "truncated", "error"}.

    - Remove a trailing `;`, then wrap the query as `SELECT * FROM (<sql>) AS answer LIMIT 201`.
    - Connect with DATADESK_READER_URL (never DATABASE_URL), set conn.read_only = True, execute, fetch.
    - 201 rows back: keep ROW_LIMIT (200) and set truncated to True.
    - Any psycopg.Error: return its first line as `error`, columns and rows empty; never raise.
    columns is a list of column names, rows a list of tuples.
    """
    raise NotImplementedError("TODO(task 14): run the query safely and return the result as data")
