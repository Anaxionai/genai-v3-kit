"""Re-index only the documents that changed, reusing stored embeddings.

uv run --env-file .env python reindex.py
"""

import hashlib
from pathlib import Path


def file_sha256(path: Path) -> str:
    """The SHA-256 of the file's bytes, as parse_pdf() stores it in file_hash. Given."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def plan(stored: dict, current: dict) -> tuple[list, list]:
    """Compare {doc_id: file hash} maps. Pure.

    Return (changed, removed): changed is every doc_id in `current` that is new or has a different
    hash; removed is every doc_id in `stored` that is no longer in `current`. Both sorted.
    """
    raise NotImplementedError("TODO(task 12): plan what to re-index")


def skip_unmapped(changed: list, teams: dict) -> tuple[list, list]:
    """Default deny: a document is indexed only with a team from teams.csv. Pure.

    `teams` is {doc_id: team} from teams.csv, as index_all() reads it (task 8). Return
    (ready, skipped): every doc_id in `changed` with a team, then every doc_id without one. A
    skipped document is never given "all" or any other default team.
    """
    raise NotImplementedError("TODO(task 12): skip the documents with no teams.csv row")


def reindex(conn) -> dict:
    """Read `stored` from documents, hash every PDF in PDF_DIR, plan(), print
    "checked <n>, changed <n>, removed <n>". skip_unmapped() the changed ids and print each skipped
    doc_id for a person (add a teams.csv row, then run again). For each ready document: parse_pdf, make_chunks, reuse
    the stored embedding of any chunk whose content_hash that document already has, embed only the
    rest, and replace its chunks and documents row inside `with conn.transaction():`. Delete removed
    documents (ON DELETE CASCADE removes their chunks). Return the counts, the skipped ids, embedded and reused."""
    raise NotImplementedError("TODO(task 12): re-index the changed documents")


if __name__ == "__main__":
    raise NotImplementedError("TODO(task 12): connect() and run reindex()")
