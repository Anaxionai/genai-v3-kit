"""Index the parsed handbook into PostgreSQL: documents, chunks and their embeddings.

uv run --env-file .env python index_pg.py      (about 20 embedding calls the first time, none after)
"""

import hashlib  # noqa: F401  (content_hash)
from pathlib import Path

HERE = Path(__file__).parent
TEAMS_CSV = HERE / "teams.csv"
BATCH = 20


def make_chunks(parsed: dict, team: str) -> list[dict]:
    """Cut one parsed document (from parse_pdf) into chunk rows. Pure: no database, no model.

    Each section's text goes through P2's split_text() (from chunk.py); each table is one chunk on
    its own: the section heading, then the table's Markdown. Ids are "<doc_id>#<n>", n from 0 in
    order. Each row: id, doc_id, team, title, heading, page, text, content_hash (the SHA-256 of
    the text). A changed text gives a changed content_hash.
    """
    raise NotImplementedError("TODO(task 8): chunks from sections, tables whole")


def index_all(conn, parsed_docs: list[dict], teams: dict[str, str]) -> int:
    """Insert every document (its team from `teams`) and its chunks; return how many chunks were embedded.

    Default deny: a document whose doc_id has no row in `teams` is skipped and printed for a person
    ("SKIPPED <doc_id>: no row in teams.csv"), never given "all", and never stops the run.

    Skip chunk ids already stored, so a second run embeds nothing. Embed the rest 20 at a time with
    P2's embed_texts(texts, "document"), pause after each call, insert with %s parameters.
    """
    raise NotImplementedError(
        "TODO(task 8): insert documents and the chunks not yet stored"
    )


def main() -> None:
    """Read PARSED_DIR/*.json and teams.csv, call index_all, print the chunks embedded and stored."""
    raise NotImplementedError("TODO(task 8): index the parsed handbook")


if __name__ == "__main__":
    main()
