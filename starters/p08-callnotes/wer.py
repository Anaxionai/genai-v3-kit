"""Word error rate of both Whisper sizes against the true transcripts, and the time each takes.

Run: uv run python wer.py      (writes results/wer.md)
"""

import json  # noqa: F401
from pathlib import Path

import jiwer  # noqa: F401

import config

REPORT_PATH = config.RESULTS_DIR / "wer.md"


def normalise(text: str) -> str:
    """Lower case, punctuation removed (keep letters and digits), one space between words, no space at the ends.
    Use it on both sides of every comparison: "Order 47291, please!" -> "order 47291 please".
    Mind the thousands comma: "1,250 rupees" should stay one number."""
    raise NotImplementedError("TODO(task 8): normalise a text for WER")


def truth_text(call_id: str) -> str:
    """The "text" of every turn in CALLS_DIR/<call_id>.truth.json, joined with spaces, in turn order.
    Truth files may carry keys you do not use ("noise", "implied"): ignore them."""
    raise NotImplementedError("TODO(task 8): join the true turns")


def hyp_text(folder: Path, call_id: str) -> str:
    """The "text" of every segment in folder/<call_id>.json, joined with spaces."""
    raise NotImplementedError("TODO(task 8): join the transcript's segments")


def main() -> None:
    """For both settings on the same first 10 calls: one WER over all their words with
    jiwer.process_words(refs, hyps) on lists of normalised texts (not an average of per-call WERs), and the
    seconds taken per minute of audio from transcribe_times.csv. Also the WER of STT_MODEL over all 30, a row
    per call for the 10, and the 10 most common substitutions from jiwer.collect_error_counts(out)[0], each
    one that changes a number, a date or an amount marked. Write it all to REPORT_PATH."""
    raise NotImplementedError("TODO(task 8): compute the WERs and write wer.md")


if __name__ == "__main__":
    main()
