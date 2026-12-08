"""Parse the handbook PDFs into sections that keep their heading, page, text and whole tables.

    uv run --env-file .env python parse_pdf.py      (about 10 minutes; the first run downloads docling's models)

Reads every *.pdf in PDF_DIR (not its updates/ subfolder) and writes <doc_id>.json to PARSED_DIR.
The docling imports are inside the functions, so the tests of group_sections() run without docling.
"""

import hashlib  # noqa: F401  (the file's sha256)
import os  # noqa: F401  (PDF_DIR, PARSED_DIR)
from pathlib import Path

HERE = Path(__file__).parent
REPORT = HERE / "results" / "parse_report.md"
MARKDOWN_DIR = Path("~/genai-kit/data/handbook/docs").expanduser()  # for md_sections


def make_converter():
    """One docling converter with OCR off: the handbook PDFs have a text layer. Given."""
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions
    from docling.document_converter import DocumentConverter, PdfFormatOption

    options = PdfPipelineOptions(do_ocr=False)
    return DocumentConverter(
        format_options={InputFormat.PDF: PdfFormatOption(pipeline_options=options)}
    )


def group_sections(items: list[tuple[str, str, int]]) -> list[dict]:
    """Group (kind, text, page) items into sections. Pure: no docling, no files.

    kind is "heading", "text" or "table". Each heading starts a new section
    {"heading", "page", "text", "tables"}: page is the heading's page, text joins the section's text
    items with new lines, tables is a list of {"page", "markdown"}, each table whole. Items before
    the first heading go to a section whose heading is "intro". No items gives [].
    """
    raise NotImplementedError("TODO(task 7): group the items into sections")


def parse_pdf(path: Path, converter) -> dict:
    """Convert one PDF and return {"doc_id", "title", "pages", "sha256", "sections"}.

    Walk doc.iterate_items() (from converter.convert(path).document). Check headings first:
    SectionHeaderItem or TitleItem is a heading, TableItem a table (item.export_to_markdown(doc=doc)),
    any other item with `text` is text. The page is item.prov[0].page_no. The first heading is the
    title. doc_id is the file stem; sha256 is the hash of the file's bytes (reindex.py hashes the same way).
    """
    from docling_core.types.doc import SectionHeaderItem, TableItem, TitleItem  # noqa: F401

    raise NotImplementedError(
        "TODO(task 7): turn the document's items into (kind, text, page) and group them"
    )


def main() -> None:
    """Make one converter, parse each *.pdf in PDF_DIR, time each, save <doc_id>.json in PARSED_DIR,
    and write results/parse_report.md: per PDF the pages, sections, tables, words, seconds and
    md_sections (the "## " lines of MARKDOWN_DIR/<doc_id>.md)."""
    raise NotImplementedError("TODO(task 7): parse every PDF and write the report")


if __name__ == "__main__":
    main()
