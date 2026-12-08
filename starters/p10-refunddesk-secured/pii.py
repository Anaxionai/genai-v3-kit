"""Mask personal data before a model, the memory store, a trace or a log sees it (task 10).

Mask the message in run_case.initial_state(), before graph.invoke(...): LangGraph saves the input
state in the checkpoint tables before intake runs, so masking only inside intake leaves the raw text
in checkpoint_writes and checkpoint_blobs.

The kit's safety/README.md has the `uv add` lines (Presidio and the spaCy model wheel) and the four
lines that build an AnalyzerEngine on en_core_web_sm.
"""

# TODO(task 10): the entities you mask. Start with EMAIL_ADDRESS, PHONE_NUMBER, CREDIT_CARD, IBAN_CODE,
# IP_ADDRESS and PERSON; record your PERSON decision (keep, a higher score threshold, or drop) in
# results/pii_check.md with the numbers before and after.
ENTITIES: list[str] = []

# TODO(task 10): build the two engines ONCE, here at the top (when the module loads), not inside mask():
# the AnalyzerEngine on en_core_web_sm and the AnonymizerEngine.
ANALYZER = None
ANONYMIZER = None


def mask(text: str) -> str:
    """Return `text` with every find of ENTITIES replaced by its type, e.g. "<EMAIL_ADDRESS>".
    Order numbers ("Order 581234") stay as they are. Empty text returns empty text."""
    raise NotImplementedError("TODO(task 10): analyse and anonymise")
