"""Given: helpers for DocAnswer's tests, so no test calls a model, Chroma or the network.

The fakes follow P1's tests/conftest.py. Use them in your own tests, or write your own.
"""


class FakeRateLimit(Exception):
    """Stands in for the SDK's rate-limit error: only status_code matters (P1)."""

    status_code = 429


def passage(
    chunk_id: str,
    distance: float = 0.2,
    text: str = "Flights under six hours are economy.",
) -> dict:
    """One passage shaped like an item of top_passages(): chunk_id, doc_id, title, section,
    text and distance."""
    doc_id = chunk_id.split("#")[0]
    return {
        "chunk_id": chunk_id,
        "doc_id": doc_id,
        "title": doc_id.replace("-", " ").title(),
        "section": "intro",
        "text": text,
        "distance": distance,
    }
