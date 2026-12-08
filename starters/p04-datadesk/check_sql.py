"""Check a query with sqlglot before it runs. An empty list of problems means allowed."""

# TODO(task 22): import ALLOWED_TABLES from schema_prompt, and sqlglot with its expressions as exp.

# TODO(task 22): the sqlglot classes that write or change anything (task 22, step 3).
WRITES: tuple = ()


def check_sql(sql: str) -> list[str]:
    """Return the problems found in `sql`, in words; [] means the query may run.

    Problems: a parse error; two or more statements; a top that is not a query; any node in WRITES
    anywhere in the tree (a delete inside a CTE too); a table not in ALLOWED_TABLES once CTE names
    are removed; a schema other than none or public; a function whose name starts with pg_.
    """
    raise NotImplementedError("TODO(task 22): parse and check the query")
