"""Embed the chunks into a Chroma collection, several calls at once (task 10).

Run it from inside docanswer/:
    uv run --env-file .env python index.py --limit 100 --concurrency 1 --collection timing-c1
    uv run --env-file .env python index.py

Given: collection_name(), get_collection(), main() and the Chroma plumbing of
GeminiEmbedding (__init__, name, get_config, build_from_config, default_space).
You write: embed_texts(), embed_texts_async(), GeminiEmbedding.__call__(),
GeminiEmbedding.embed_query() and build_index().
Create the genai.Client() inside the functions that call the model, never at the top
of this file: the tests import it with no key.
"""

import argparse
import asyncio
import json
import os
import time
from pathlib import Path
from typing import Any

import chromadb
from chromadb import Documents, EmbeddingFunction, Embeddings

CHUNKS_FILE = Path("data/chunks.json")
BATCH_SIZE = 20  # texts per embedding call; the brief allows up to 20
VECTOR_SIZE = 768  # from the kit's models.md: pass output_dimensionality=768

# TODO(task 10): seconds to pause after each embedding call: 60 / your embedding RPM
# (models.md, "Free-tier limits"). 1.0 is models.md's starting value.
PAUSE = 1.0


def embed_texts(texts: list[str], kind: str) -> list[list[float]]:
    """Embed up to BATCH_SIZE texts with one call to EMBED_MODEL.

    Inputs:
        texts: 1 to 20 strings.
        kind: "document" for chunks, "question" for questions.
    Output:
        One vector of VECTOR_SIZE floats per text, in the same order.

    Must:
        - send each text as its own types.Content (the plain-list trap in models.md);
        - put each text in the document or the question format from models.md
          (no task_type);
        - read the model name from os.environ["EMBED_MODEL"], never type it;
        - raise an error unless the number of vectors equals the number of texts
          and every vector has VECTOR_SIZE numbers.
    Edge cases: more than 20 texts or an unknown kind is an error.
    """
    raise NotImplementedError("TODO(task 10): embed the texts, one Content per text")


async def embed_texts_async(
    texts: list[str], kind: str, sem: asyncio.Semaphore, concurrency: int = 1
) -> list[list[float]]:
    """The call of embed_texts() with the async client, inside the semaphore.

    Inside `async with sem:`, make the same call with client.aio.models.embed_content(...),
    check the vectors as embed_texts() does, then `await asyncio.sleep(PAUSE * concurrency)`
    before you leave the block: holding the slot for the pause keeps the calls per minute
    the same however many are in flight (card 6). concurrency is the semaphore's size.
    """
    raise NotImplementedError(
        "TODO(task 10): the async embedding call inside the semaphore, with the pause"
    )


class GeminiEmbedding(EmbeddingFunction[Documents]):
    """Chroma's embedding function for DocAnswer, built on embed_texts()."""

    def __init__(self) -> None:
        # Given: nothing to set up. Chroma warns when __init__ is missing.
        pass

    def __call__(self, input: Documents) -> Embeddings:
        """Embed chunk texts: Chroma calls this when it is given texts without embeddings.

        Input: any number of texts. Output: one vector per text, in order.
        Send them to embed_texts(..., "document") in groups of BATCH_SIZE.
        """
        raise NotImplementedError("TODO(task 10): embed documents in groups of 20")

    def embed_query(self, input: Documents) -> Embeddings:
        """Embed questions for Chroma's query(query_texts=[...]).

        Input: a list of questions. Output: one vector per question, in order.
        Use embed_texts(..., "question"), so questions get the question format.
        """
        raise NotImplementedError(
            "TODO(task 10): embed questions in the question format"
        )

    # Given: the plumbing Chroma 1.x asks every embedding function for.
    @staticmethod
    def name() -> str:
        return "docanswer-gemini"

    def get_config(self) -> dict[str, Any]:
        return {}

    @staticmethod
    def build_from_config(config: dict[str, Any]) -> "GeminiEmbedding":
        return GeminiEmbedding()

    def default_space(self) -> str:
        return "cosine"


def collection_name() -> str:
    """Given: the collection is named after the chunk settings, such as handbook-w120-o1."""
    max_words = os.environ.get("CHUNK_MAX_WORDS", "120")
    overlap = os.environ.get("CHUNK_OVERLAP", "1")
    return f"handbook-w{max_words}-o{overlap}"


def get_collection(name: str):
    """Given: open (or create) the persistent collection in CHROMA_DIR, with cosine distance.

    CHROMA_DIR is outside your task folders (~/genai-data/chroma), so copy-forward never
    copies the index and nothing is embedded twice.
    """
    path = Path(os.environ.get("CHROMA_DIR", "chroma")).expanduser()
    client = chromadb.PersistentClient(path=str(path))
    return client.get_or_create_collection(
        name=name,
        embedding_function=GeminiEmbedding(),
        configuration={"hnsw": {"space": "cosine"}},
    )


async def build_index(chunks: list[dict], collection, concurrency: int = 1) -> int:
    """Add the chunks that are not in the collection yet. Return how many were added.

    Input: the chunk dicts from data/chunks.json (chunk_id, doc_id, title,
    section, chunk_no, text, words), the collection, and the calls in flight.

    Must:
        - skip chunk ids stored already (collection.get(ids=[...])["ids"]), so a
          second run makes no embedding calls;
        - embed the rest in groups of BATCH_SIZE, together, with
          asyncio.gather(...) over embed_texts_async(group, "document", sem, concurrency)
          and sem = asyncio.Semaphore(concurrency);
        - add with ids = chunk_id, documents = text, embeddings = the vectors, and
          metadatas holding doc_id, title, section and chunk_no.
    Edge cases: an empty list adds nothing; a run stopped by HTTP 429 continues
    where it stopped when run again.
    """
    raise NotImplementedError(
        "TODO(task 10): embed the new chunks concurrently and add them"
    )


def main() -> None:
    """Given: index data/chunks.json (or its first --limit chunks) and print the time."""
    parser = argparse.ArgumentParser(
        description="Embed DocAnswer's chunks into Chroma."
    )
    parser.add_argument(
        "--limit", type=int, default=None, help="index only the first N chunks"
    )
    parser.add_argument(
        "--concurrency", type=int, default=1, help="embedding calls in flight (1 to 4)"
    )
    parser.add_argument(
        "--collection",
        default=None,
        help="collection name (default: from the chunk settings)",
    )
    args = parser.parse_args()

    chunks = json.loads(CHUNKS_FILE.read_text(encoding="utf-8"))
    if args.limit is not None:
        chunks = chunks[: args.limit]
    name = args.collection or collection_name()
    collection = get_collection(name)
    start = time.perf_counter()
    added = asyncio.run(build_index(chunks, collection, args.concurrency))
    seconds = time.perf_counter() - start
    print(
        f"{name}: added {added} in {seconds:.1f} s (concurrency {args.concurrency}), "
        f"collection has {collection.count()}, chunks in this run {len(chunks)}"
    )


if __name__ == "__main__":
    main()
