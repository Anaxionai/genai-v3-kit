"""Load the handbook and record where every document came from (task 8).

Run it from inside docanswer/:
    uv run --env-file .env python load.py

The handbook stays in the kit: HANDBOOK_DIR names its docs/ folder. Its header format
(# Title, Department: ..., Updated: YYYY-MM-DD, then ## sections) is in
~/genai-kit/data/handbook/README.md.
"""

import csv  # noqa: F401  (main: sources.csv with csv.DictWriter)
import hashlib  # noqa: F401  (read_document: hashlib.sha256 of the file's bytes)
import os  # noqa: F401  (main: os.environ["HANDBOOK_DIR"])
from pathlib import Path

SOURCES_FILE = Path("sources.csv")  # one row per document, no text column; committed


def read_document(path: Path) -> dict:
    """Read one handbook file and return its record.

    Input: the path of one Markdown file.
    Output: a dict with
        doc_id      the file name without .md, such as "travel-booking"
        file        the file name
        title       the text after the first "# " line
        department  from the "Department: " line
        updated     from the "Updated: " line (YYYY-MM-DD)
        text        the whole file as text
        words       the number of words in the text
        sha256      the SHA-256 hex digest of the file's bytes (hashlib.sha256)

    Edge cases the task checks:
        - a file with no "# " title line raises ValueError naming the file;
        - open the file with encoding="utf-8" (the rupee sign, ₹).
    """
    raise NotImplementedError("TODO(task 8): parse the header lines and hash the file")


def load_documents(folder: Path) -> list[dict]:
    """Read every *.md file in folder, in name order, with read_document().

    Output: one record per document (40 for the handbook).
    Edge case: a document with no title raises ValueError naming the file.
    """
    raise NotImplementedError("TODO(task 8): read every Markdown file in name order")


def main() -> None:
    """Load the folder HANDBOOK_DIR names, write SOURCES_FILE and print a summary.

    Read the folder with Path(os.environ["HANDBOOK_DIR"]).expanduser(): .env may hold a ~.
    SOURCES_FILE (sources.csv) has one row per document and no text column.
    Print the document count, the total words, and the shortest and the longest document.
    """
    raise NotImplementedError("TODO(task 8): write sources.csv and print the summary")


if __name__ == "__main__":
    main()
