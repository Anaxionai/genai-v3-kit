"""Every page of an invoice file as a picture: for the review screen (task 11) and the local OCR route (task 12).

Run `uv add gradio pypdfium2` first (task 11, step 1; versions in the kit's VERSIONS.md): Pillow comes with them.
Import pypdfium2 and PIL's Image at the top of this file once they are installed.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # only for the type hint below; nothing is imported when the file runs
    from PIL import Image


def page_images(path: str | Path) -> list[Image.Image]:
    """Return one PIL image per page.

    - .pdf: open pypdfium2.PdfDocument(path) and render each page with pdf[i].render(scale=1.5).to_pil(),
      in page order (multi-page invoices have 2 or 3 pages; the totals are on the last).
    - .jpg, .png: [Image.open(path)].
    The path is the file in INVOICES_DIR (extract.invoice_path(id)), never just the id.
    """
    raise NotImplementedError("TODO(task 11): render the PDF pages, or open the image")
