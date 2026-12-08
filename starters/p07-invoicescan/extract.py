"""Read one invoice into a checked Invoice with the vision model.

Run: uv run --env-file .env python extract.py inv-001

Rules from the course (the kit's models.md):
- The client is passed in, never created inside extract_invoice, so the tests can pass a fake client.
  Create the real client inside main(): genai.Client() with no key raises an error at import time.
- Every call uses client.interactions.create with store=False and never sets temperature, top_p or top_k.
"""

import sys
from pathlib import Path
from typing import Any

from google import genai  # noqa: F401

import config
from schema import Invoice

PROMPT_PATH = config.PROMPTS_DIR / "extract_v1.txt"


def invoice_path(invoice_id: str) -> Path:
    """Return the file for an id such as "inv-001" in INVOICES_DIR (.jpg, .png or .pdf)."""
    matches = sorted(config.INVOICES_DIR.glob(f"{invoice_id}.*"))
    if not matches:
        raise FileNotFoundError(f"no file for {invoice_id} in {config.INVOICES_DIR}: check INVOICES_DIR in .env")
    return matches[0]


def part_for(path: str | Path) -> dict:
    """Return the input part for one invoice file.

    Input: the path of a .jpg, .png or .pdf file (the suffix decides, in any case: .PDF too).
    Output: a dict with "type", "data" (the Path itself: the SDK reads and encodes the file) and "mime_type":
    - .jpg (and .jpeg): an "image" part with "image/jpeg"
    - .png: an "image" part with "image/png"
    - .pdf: a "document" part with "application/pdf", the whole file in one part (every page)
    Any other suffix raises ValueError.
    """
    raise NotImplementedError("TODO(task 7): build the image or document part from the file's suffix")


def extract_invoice(client, path: str | Path) -> tuple[Invoice, Any]:
    """Send one invoice to VISION_MODEL and return (the validated Invoice, interaction.usage).

    Inputs: a client with client.interactions.create (a genai.Client, or the fake in tests/conftest.py)
    and the invoice's path.
    The call: model=config.VISION_MODEL, the text of PROMPT_PATH as system_instruction,
    input=[a short text part, part_for(path)], store=False, and
    response_format={"type": "text", "mime_type": "application/json", "schema": Invoice.model_json_schema()}.
    Validate with Invoice.model_validate_json(interaction.output_text): a ValidationError goes to the caller
    (run_all.py retries it once in task 8).
    """
    raise NotImplementedError("TODO(task 7): call the vision model with the schema and validate the answer")


def main() -> None:
    """Extract one document: the first argument is an id (default inv-001, found with invoice_path()) or the path
    of a file, such as a kit sample (step 9: ~/genai-kit/data/invoices/sample/sample-1.jpg).

    Create the client here, print the Invoice as JSON (model_dump_json(indent=2)) and the input tokens
    (usage.total_input_tokens).
    """
    invoice_id = sys.argv[1] if len(sys.argv) > 1 else "inv-001"
    raise NotImplementedError(f"TODO(task 7): create the client, extract {invoice_id}, print JSON and tokens")


if __name__ == "__main__":
    main()
