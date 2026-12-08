"""The review screen: pick a queued invoice, see its pages and why it is queued, fix the fields, save.

Run: uv run python review_app.py      then open http://localhost:7860
Run `uv add gradio pypdfium2` first (task 11, step 1), then import gradio as gr at the top of this file.
No model calls. The screen listens on this laptop only: never launch it with share=True.
"""

import json  # noqa: F401
import time  # noqa: F401
from pathlib import Path

import config

QUEUE_PATH = config.RESULTS_DIR / "review_queue.json"
EXTRACTED_PATH = config.RESULTS_DIR / "extracted.json"
REVIEWED_PATH = config.RESULTS_DIR / "reviewed.json"
MONEY_FIELDS = ["subtotal", "tax_total", "total"]


def show(invoice_id: str) -> tuple:
    """Everything the screen shows for one queued invoice, in this order:
    (the page images from pages.page_images, the reasons from review_queue.json as text,
     the extracted fields as rows [field, value] with "" for None (line items stay as extracted, not shown),
     time.time() as the start time for gr.State).
    """
    raise NotImplementedError("TODO(task 11): load the pages, reasons and fields of one invoice")


def save_review(invoice_id: str, rows: list[list], reviewer: str, started: float,
                out_path: Path = REVIEWED_PATH) -> str:
    """Save one review and return a short status line for the screen.

    Inputs: the id, the edited table as a list of [field, value] rows (gr.Dataframe type="array"), the
    reviewer's name, the start time from show(), and the file to write (tests pass a tmp_path file).
    A blank value becomes None; money fields become float. Add {"fields": ..., "reviewer": ..., "seconds": ...}
    under the id in out_path (keep the reviews already there), with seconds = time.time() - started.
    """
    raise NotImplementedError("TODO(task 11): save the corrected fields, the reviewer and the seconds")


def build_app():
    """Return the gr.Blocks screen (task 11, steps 5 and 6).

    In `with gr.Blocks(title="InvoiceScan review") as demo:` lay out a gr.Dropdown of the queued ids, a
    gr.Gallery of the pages, a gr.Textbox of the reasons, a gr.Dataframe(type="array", interactive=True)
    of the fields, a reviewer gr.Textbox, a gr.State for the start time, a Save button and a status textbox.
    Wire the dropdown's .change to show and the button's .click to save_review. Return demo.
    """
    raise NotImplementedError("TODO(task 11): lay out and wire the review screen")


def main() -> None:
    demo = build_app()
    demo.launch(server_name="127.0.0.1", server_port=7860)  # this laptop only: never share=True


if __name__ == "__main__":
    main()
