"""Re-rank passages with a small cross-encoder on the CPU (RERANK_MODEL in .env).

uv run --env-file .env python rerank.py "How much is the hotel limit in Mumbai?"
"""

import functools
import os


@functools.cache
def load_model():
    """The cross-encoder named by RERANK_MODEL, on the CPU, loaded once. Given.

    The import is inside, so tests that pass their own `score` never load PyTorch.
    """
    from sentence_transformers import CrossEncoder

    return CrossEncoder(os.environ["RERANK_MODEL"], device="cpu")


def rerank(question: str, passages: list[dict], top: int = 3, score=None) -> list[dict]:
    """Score each (question, passage text) pair and return the best `top` passages, best first.

    `score` takes a list of (question, text) pairs and returns one number per pair; it defaults to
    load_model().predict. Store each passage's number as rerank_score. Fewer passages than `top`
    gives them all.
    """
    raise NotImplementedError("TODO(task 10): score the pairs and keep the best")


def main() -> None:
    """For the question in sys.argv[1], print hybrid search's 20 candidates with their hybrid rank,
    rerank score, doc_id and heading."""
    raise NotImplementedError(
        "TODO(task 10): show the 20 candidates before and after re-ranking"
    )
    # TODO(task 11): pass teams=ALL_TEAMS.


if __name__ == "__main__":
    main()
