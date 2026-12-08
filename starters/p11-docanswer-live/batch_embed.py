"""Price a full re-embed both ways, then re-embed 20 chunks by the route your key allows (task 9).

Run: uv run --env-file .env python batch_embed.py      (lab running; at most 21 calls)

Read the "Batch on the free tier" line in the kit's models.md first: if it says No, run the
synchronous route (your P5 embed function) and price the batch route only.
"""

import math  # noqa: F401
import time  # noqa: F401

SAMPLE = 20
DIMENSIONS = 768


def read_chunks(conn) -> list[dict]:
    """Every chunk's id, title, text and stored embedding (a list of floats), ordered by id. Given."""
    with conn.cursor() as cur:
        cur.execute("SELECT id, title, text, embedding FROM chunks ORDER BY id")
        return [
            {"id": r[0], "title": r[1], "text": r[2], "embedding": r[3].to_list()}
            for r in cur.fetchall()
        ]


def estimate_tokens(texts: list[str]) -> int:
    """Characters divided by 4, summed over the texts (a rough estimate, as the brief says)."""
    raise NotImplementedError("TODO(task 9): estimate tokens from characters")


def price_inr(tokens: int, usd_per_million: float, usd_to_inr: float) -> float:
    """tokens / 1,000,000 x usd_per_million x usd_to_inr."""
    raise NotImplementedError("TODO(task 9): the price in rupees")


def build_requests(chunks: list[dict]) -> list:
    """One types.Content per chunk, with exactly the text your P5 index embedded (P2's
    embed_texts(..., "document") writes "title: none | text: {text}"): another text, another vector."""
    raise NotImplementedError("TODO(task 9): one Content per chunk")


def run_batch(client, contents: list) -> list[list[float]]:
    """client.batches.create_embeddings(model=EMBED_MODEL, src={"inlined_requests": {"contents":
    contents, "config": {"output_dimensionality": 768}}}), then client.batches.get(name=job.name)
    every 30 seconds, printing each new state with the time, until JOB_STATE_SUCCEEDED or another
    end state. Return the vectors from dest.inlined_embed_content_responses."""
    raise NotImplementedError("TODO(task 9): submit the batch job and poll it")


def run_sync(contents: list) -> list[list[float]]:
    """The same 20 texts through your P5 embed function (768 dimensions); print the seconds taken."""
    raise NotImplementedError("TODO(task 9): the synchronous route")


def cosine(a, b) -> float:
    """The cosine similarity of two vectors."""
    raise NotImplementedError("TODO(task 9): cosine similarity")


def main() -> None:
    """Read the chunks, price the full re-embed both ways (config.EMBED_PRICE, EMBED_BATCH_PRICE),
    build requests for the first SAMPLE, run the route models.md allows, print 3 cosine similarities
    of new against stored vectors and write results/batch.md."""
    raise NotImplementedError("TODO(task 9): price, run, check, report")


if __name__ == "__main__":
    main()
