"""Self-correction: send a failed query and its error back to the model, at most MAX_RETRIES times."""

from t2sql import SqlAnswer

MAX_RETRIES = 2


def repair(question: str, schema: str, sql: str, error: str, client=None) -> SqlAnswer:
    """Ask for a corrected query: the same call as to_sql, with the failed `sql` and the first line
    of `error` added to the input. Returns a validated SqlAnswer.

    ask() calls this only after a database error: never for a refused query or a timeout, and the
    new query goes through check_sql again.
    """
    raise NotImplementedError("TODO(task 23): ask the model to fix the query from its error")
