# /// script
# requires-python = ">=3.12"
# dependencies = ["reportlab==5.1.0", "matplotlib==3.11.2"]
# ///
"""make_pdfs.py: render the handbook's Markdown documents to the PDFs in pdf/ (kit maintainers only).

    uv run make_pdfs.py            writes pdf/<doc_id>.pdf for every docs/<doc_id>.md,
                                   and pdf/updates/ (the two changed documents in UPDATES)

Students never run this: the PDFs are in the kit. It is here so the PDFs can be made
again after a document changes. Each PDF has a text layer, the title as a level-1
heading, the Department and Updated lines, every `## ` section as a level-2 heading
(also in the PDF outline), tables drawn with ruled lines, and "Page N of M" in the footer.
The font is DejaVu Sans (free licence), taken from matplotlib's package because it has
the rupee sign. Output is byte-for-byte repeatable (reportlab's invariant mode).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import matplotlib
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer,
                                Table, TableStyle)

rl_config.invariant = 1  # same bytes on every run

HERE = Path(__file__).resolve().parent
DOCS, OUT = HERE / "docs", HERE / "pdf"

# The two changed documents in pdf/updates/ (see pdf/updates/README.md).
UPDATES = {
    "travel-hotels-and-meals": [
        ("Updated: 2026-01-12", "Updated: 2026-11-16"),
        ("| Most cities in India | ₹6,000 |", "| Most cities in India | ₹7,000 |"),
    ],
    "it-ai-tools": [
        ("Updated: 2026-03-02", "Updated: 2026-11-16"),
        ("## Reporting problems\n",
         "## AI note-takers in meetings\n\n"
         "An AI note-taker records a meeting and writes a summary. You may use one only in internal meetings, "
         "and only the meeting notes feature of Fernhill Assistant. Say at the start of the meeting that it is "
         "on; anyone in the meeting may ask for it to be switched off. Never use an AI note-taker in a meeting "
         "with a client, a candidate or a supplier, and never in a meeting about one person's health, pay or "
         "performance. Recordings are deleted after 30 days. The summary is kept with the meeting notes, and "
         "the meeting owner checks it before it is shared.\n\n"
         "## Reporting problems\n"),
    ],
}

FONT_DIR = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
for name, file in [("DejaVu", "DejaVuSans.ttf"), ("DejaVu-Bold", "DejaVuSans-Bold.ttf"),
                   ("DejaVu-Oblique", "DejaVuSans-Oblique.ttf"), ("DejaVuMono", "DejaVuSansMono.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / file)))
pdfmetrics.registerFontFamily("DejaVu", normal="DejaVu", bold="DejaVu-Bold", italic="DejaVu-Oblique",
                              boldItalic="DejaVu-Bold")

BODY = ParagraphStyle("body", fontName="DejaVu", fontSize=10.5, leading=14.5, spaceAfter=6, alignment=TA_LEFT)
META = ParagraphStyle("meta", parent=BODY, fontSize=10, textColor=colors.HexColor("#333333"), spaceAfter=1)
H1 = ParagraphStyle("h1", parent=BODY, fontName="DejaVu-Bold", fontSize=19, leading=24, spaceAfter=8)
H2 = ParagraphStyle("h2", parent=BODY, fontName="DejaVu-Bold", fontSize=13.5, leading=18, spaceBefore=10,
                    spaceAfter=5)
CELL = ParagraphStyle("cell", parent=BODY, fontSize=9.5, leading=12.5, spaceAfter=0)
CELL_HEAD = ParagraphStyle("cellhead", parent=CELL, fontName="DejaVu-Bold")


def inline(text: str) -> str:
    """Markdown inline marks to reportlab's mini-HTML: escape, then `code` and **bold**."""
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"`([^`]+)`", r'<font name="DejaVuMono">\1</font>', text)
    return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)


def table(rows: list[str]) -> Table:
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [cells[0]] + cells[2:]  # drop the |---| line
    data = [[Paragraph(inline(c), CELL_HEAD if i == 0 else CELL) for c in row] for i, row in enumerate(cells)]
    width = A4[0] - 40 * mm
    ncols = len(cells[0])
    # Every column fits its longest word (no word is split across lines), the rest is shared by text length.
    longest_word = [max(pdfmetrics.stringWidth(w, "DejaVu-Bold", CELL.fontSize)
                        for row in cells for w in row[j].replace("`", "").split()) + 14 for j in range(ncols)]
    lengths = [max(len(row[j]) for row in cells) + 4 for j in range(ncols)]
    spare = width - sum(longest_word)
    widths = [longest_word[j] + spare * lengths[j] / sum(lengths) for j in range(ncols)]
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.8, colors.black),  # ruled lines: docling needs them to see a table
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e6e6e6")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


class Heading(Paragraph):
    """A heading that also adds an entry to the PDF outline (bookmarks)."""

    def __init__(self, text: str, style: ParagraphStyle, level: int, key: str):
        super().__init__(inline(text), style)
        self.level, self.key, self.plain = level, key, text

    def draw(self):
        super().draw()
        self.canv.bookmarkPage(self.key)
        self.canv.addOutlineEntry(self.plain, self.key, level=self.level)


def flowables(markdown: str, doc_id: str) -> tuple[str, list]:
    lines = markdown.split("\n")
    title = lines[0].removeprefix("# ").strip()
    story: list = [Heading(title, H1, 0, f"{doc_id}-title")]
    i, n_sections = 1, 0
    paragraph: list[str] = []

    def flush():
        if paragraph:
            story.append(Paragraph(inline(" ".join(paragraph)), BODY))
            paragraph.clear()

    while i < len(lines):
        line = lines[i]
        if line.startswith(("Department: ", "Updated: ")) and i < 3:
            story.append(Paragraph(inline(line), META))
            if line.startswith("Updated: "):
                story.append(Spacer(1, 6))
        elif line.startswith("## "):
            flush()
            n_sections += 1
            story.append(Heading(line[3:].strip(), H2, 1, f"{doc_id}-s{n_sections}"))
        elif line.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(lines[i])
                i += 1
            story.append(Spacer(1, 2))
            story.append(KeepTogether(table(rows)))
            story.append(Spacer(1, 8))
            continue
        elif line.startswith("- "):
            flush()
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(ListItem(Paragraph(inline(lines[i][2:]), BODY), leftIndent=14))
                i += 1
            story.append(ListFlowable(items, bulletType="bullet", start="•", leftIndent=14, bulletFontName="DejaVu"))
            continue
        elif not line.strip():
            flush()
        else:
            paragraph.append(line.strip())
        i += 1
    flush()
    return title, story


def render(markdown: str, doc_id: str, path: Path) -> None:
    title, story = flowables(markdown, doc_id)

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("DejaVu", 8.5)
        canvas.setFillColor(colors.HexColor("#555555"))
        canvas.drawString(20 * mm, 12 * mm, f"Fernhill Software staff handbook: {title}")
        canvas.drawRightString(A4[0] - 20 * mm, 12 * mm, f"Page {doc.page} of {doc.total_pages}")
        canvas.restoreState()

    class Doc(SimpleDocTemplate):
        total_pages = 0

    # Two passes: the first counts the pages for "Page N of M".
    for _ in range(2):
        path.parent.mkdir(parents=True, exist_ok=True)
        doc = Doc(str(path), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=20 * mm,
                  bottomMargin=22 * mm, title=title, author="Fernhill Software (synthetic)",
                  subject=f"Staff handbook document {doc_id}", creator="genai-kit make_pdfs.py")
        doc.total_pages = Doc.total_pages
        doc.build(list(story_copy(markdown, doc_id)), onFirstPage=footer, onLaterPages=footer)
        Doc.total_pages = doc.page


def story_copy(markdown: str, doc_id: str) -> list:
    return flowables(markdown, doc_id)[1]


def main() -> int:
    docs = sorted(DOCS.glob("*.md"))
    for md in docs:
        render(md.read_text(encoding="utf-8"), md.stem, OUT / f"{md.stem}.pdf")
    print(f"Wrote {len(docs)} PDFs to {OUT}")
    for doc_id, changes in UPDATES.items():
        text = (DOCS / f"{doc_id}.md").read_text(encoding="utf-8")
        for old, new in changes:
            if old not in text:
                sys.exit(f"{doc_id}: the text to change was not found: {old[:40]!r}")
            text = text.replace(old, new)
        render(text, doc_id, OUT / "updates" / f"{doc_id}.pdf")
    print(f"Wrote {len(UPDATES)} changed PDFs to {OUT / 'updates'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
