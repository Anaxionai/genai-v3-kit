"""Create every table RefundDesk needs, on DATABASE_URL (task 12; CI runs it on an empty database).

    uv run --env-file .env python setup_db.py

Runs every sql/*.sql file in name order, then P6's checkpoints.setup_tables() (checkpoints, the
store and refunds). Safe to run again.
"""

from pathlib import Path

SQL_DIR = Path(__file__).parent / "sql"


def sql_files() -> list[Path]:
    """Given: the SQL files in name order."""
    return sorted(SQL_DIR.glob("*.sql"))


def main() -> None:
    # TODO(task 12): run each of sql_files() on DATABASE_URL (psycopg), then checkpoints.setup_tables();
    # print each file's name and "tables ready".
    raise NotImplementedError(f"TODO(task 12): run {len(sql_files())} SQL files, then setup_tables()")


if __name__ == "__main__":
    main()
