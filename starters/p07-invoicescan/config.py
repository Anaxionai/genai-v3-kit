"""InvoiceScan's settings, kept in one place.

Every other file imports this one. Model names come from .env, never from code (the kit's models.md).
"""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()  # reads .env from this folder into the environment

BASE_DIR = Path(__file__).resolve().parent
PROMPTS_DIR = BASE_DIR / "prompts"  # prompts/extract_v1.txt
RESULTS_DIR = BASE_DIR / "results"  # extracted.json, logs, scores, queues (all committed)

# Your 100 invoices and truth.json, made once by the kit's make_invoices.py, outside this repository.
# .get() lets the tests import config.py without a .env; the brief's os.environ["INVOICES_DIR"] is fine
# too once your .env is in place. expanduser() turns ~ into your home folder.
INVOICES_DIR = Path(os.environ.get("INVOICES_DIR", "~/genai-data/invoices")).expanduser()
TRUTH_PATH = INVOICES_DIR / "truth.json"

# The vision model's name, from .env (value in the kit's models.md). Empty until your .env is in place.
VISION_MODEL = os.environ.get("VISION_MODEL", "")

# TODO(task 12): add LOCAL_MODEL from .env, and VISION_MODEL's prices (PRICE_IN, PRICE_OUT in US dollars
# per million tokens) and USD_TO_INR, with a comment giving the date you read them.
