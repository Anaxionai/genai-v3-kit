"""CallNotes' settings, kept in one place.

Model names come from .env, never from code (the kit's models.md): read them with os.environ["CHAT_MODEL"]
and the rest where you call the model.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()  # reads .env from this folder into the environment

BASE_DIR = Path(__file__).resolve().parent
PROMPTS_DIR = BASE_DIR / "prompts"  # notes_v1.txt, ticketsort.txt, calls_v2.txt
RESULTS_DIR = BASE_DIR / "results"  # times, WER, notes, checks, labels (all committed)
SPEECH_DIR = BASE_DIR / "data" / "speech"  # WAV files from speak.py (ignored by Git)

# The 30 calls (call-NN.mp3, call-NN.truth.json, labels.csv), downloaded once by the kit's get_calls.py,
# outside this repository. .get() lets the tests import config.py without a .env; the brief's
# os.environ["CALLS_DIR"] is fine too once your .env is in place. expanduser() turns ~ into your home folder.
CALLS_DIR = Path(os.environ.get("CALLS_DIR", "~/genai-data/calls")).expanduser()

# TODO(task 12): add the audio input price and the text prices of the models you use (US dollars per million
# tokens) and USD_TO_INR, with a comment giving the date you read them.
