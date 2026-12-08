"""The fully local route: RapidOCR on the laptop, then LOCAL_MODEL in Ollama reads the text into an Invoice.

Run: uv run python ocr_route.py      (every tenth invoice into results/ocr_extracted.json; no cloud call)
Run `uv add rapidocr onnxruntime ollama` first (task 12, step 1; versions in the kit's VERSIONS.md), start
Ollama, and add LOCAL_MODEL to .env. Then import RapidOCR (from rapidocr import RapidOCR) and ollama here.
"""

from pathlib import Path

import config
from schema import Invoice

LOCAL_IDS = [f"inv-{n:03d}" for n in range(10, 101, 10)]  # inv-010, inv-020 ... inv-100
OUT_PATH = config.RESULTS_DIR / "ocr_extracted.json"


def page_text(result) -> str:
    """Put one page's OCR boxes back into text lines.

    Input: RapidOCR's result for one image (result.boxes: four corner points per box, result.txts: the texts,
    result.scores: the confidence of each; all None when nothing was found).
    For each box take its middle height; sort by it; start a new row when the gap to the previous box is more
    than half the box's height; sort each row left to right; join a row's texts with spaces, rows with newlines.
    """
    raise NotImplementedError("TODO(task 12): group the boxes into rows")


def ocr_text(path: str | Path) -> tuple[str, float]:
    """Run RapidOCR() on every image from pages.page_images(path); return (the pages' page_text joined, the
    lowest box score on any page). Create the RapidOCR engine once, not once per page."""
    raise NotImplementedError("TODO(task 12): OCR every page and keep the lowest score")


def extract_local(text: str) -> Invoice:
    """Read the OCR text into an Invoice with ollama.chat: model=LOCAL_MODEL, prompts/extract_v1.txt as the
    system message, the text as the user message, format=Invoice.model_json_schema(),
    options={"temperature": 0} (allowed on a local model only) and think=False (a local model that thinks
    first answers far more slowly; the kit's models.md). Validate with
    Invoice.model_validate_json(response.message.content)."""
    raise NotImplementedError("TODO(task 12): extract the fields with the local model")


def main() -> None:
    """Run LOCAL_IDS through ocr_text and extract_local, timing the OCR and the model apart with
    time.perf_counter(), and write OUT_PATH ({id: {"fields": ..., "ocr_seconds", "model_seconds",
    "lowest_score"}}). The first model call loads the model: time from the second."""
    raise NotImplementedError("TODO(task 12): run the local route on every tenth invoice")


if __name__ == "__main__":
    main()
