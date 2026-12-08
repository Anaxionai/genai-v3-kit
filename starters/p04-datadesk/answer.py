"""DataDesk's two entry points.

- ask(question): the SQL and the rows, as data. score.py calls this, so scoring makes no extra calls.
- answer(question): ask, then words written only from the rows and a chart. The MCP server calls this.

    uv run --env-file .env python answer.py "How many orders came from France in 2011?"
"""

from pathlib import Path

CHARTS = Path(__file__).parent / "results" / "charts"


def ask(question: str) -> dict:
    """Answer `question` as data: a dict with the keys question, sql, columns, rows, truncated, error.

    Task 14: schema_text (built once, with DATADESK_READER_URL, and kept), to_sql, then run_readonly.
    Task 22 adds `refused`: check_sql runs before run_readonly, and a refused query never runs.
    Task 23 adds `attempts` and `errors`: after a database error, repair and run again, at most
    repair.MAX_RETRIES times, never for a refused query or a timeout (psycopg.errors.QueryCanceled).
    Keep the tokens each model call used under `tokens`.
    """
    raise NotImplementedError("TODO(task 14): schema text, to_sql, run_readonly")
    # TODO(task 22): check_sql before run_readonly; return `refused` with the problems.
    # TODO(task 23): the repair loop, `attempts` and `errors`, and the "I could not answer this" message.


def summarise(question: str, result: dict, client=None) -> str:
    """At most two sentences that answer `question` from `result`'s rows only.

    SMALL_MODEL, store=False, the question and at most 50 rows as JSON in `input`. The system
    instruction allows only numbers from the rows and asks for "(first 200 rows only)" when
    result["truncated"] is true. `client` defaults to genai.Client(), created here.
    """
    raise NotImplementedError("TODO(task 24): summarise the rows with SMALL_MODEL")


def numbers_in(text: str) -> list[float]:
    """Every number in `text`: split on spaces, strip £%(),.;: from each word, remove thousands
    commas, keep each word float() accepts. "£1,234.50 (12%)" gives [1234.5, 12.0]."""
    raise NotImplementedError("TODO(task 24): find the numbers in a sentence")


def check_numbers(text: str, rows: list, question: str) -> bool:
    """True when every number in `text` appears in `rows` or in `question`, compared after rounding
    to 2 decimals. One invented number makes it False."""
    raise NotImplementedError("TODO(task 24): check every number against the rows and the question")


def plain_sentence(result: dict) -> str:
    """The fallback: "The query returned N rows. The first is: ..." built from the rows alone."""
    raise NotImplementedError("TODO(task 24): the plain sentence")


def make_chart(result: dict, path: Path) -> str | None:
    """Save a chart of `result` to `path` and return the path as text, or return None.

    A date first and 2 columns: a line chart. Text first, 2 columns and at most 30 rows: a bar
    chart. Anything else: no chart. matplotlib.use("Agg") before importing pyplot; title and axis
    labels from the column names.
    """
    raise NotImplementedError("TODO(task 24): choose and save a chart from the result's shape")


def answer(question: str) -> dict:
    """ask, then summarise (or plain_sentence when check_numbers fails) and make_chart.

    Returns ask's dict plus `words`, `used_fallback` and `chart`. The SQL that ran is always in it.
    """
    raise NotImplementedError("TODO(task 24): words, the fallback and the chart")


def main() -> None:
    """Print the words, the SQL, the first 10 rows and the chart path for the question in sys.argv[1]."""
    raise NotImplementedError("TODO(task 24): print one answer")


if __name__ == "__main__":
    main()
