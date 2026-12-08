"""The schema text DataDesk sends with every question, built from the database itself."""

# TODO(task 13): the five tables the model may read (task 13, step 2). raw_sales is never one of them.
ALLOWED_TABLES: list[str] = []

# TODO(task 13): your business definitions from the text-to-SQL card, one per line: revenue,
# cancelled orders (negative quantities), unknown customers, pounds sterling, returned_on.
NOTES: str = ""


def schema_text(conn) -> str:
    """Return the schema of ALLOWED_TABLES as text, one line per table, such as
    `orders(invoice_no text, customer_id integer, ...)`.

    Read table_name, column_name and data_type from information_schema.columns where
    table_name = ANY(%s), passing ALLOWED_TABLES as the parameter (never formatted into the SQL),
    ordered by table and ordinal_position. Tables outside the list never appear.
    """
    raise NotImplementedError("TODO(task 13): build the schema text from information_schema.columns")
