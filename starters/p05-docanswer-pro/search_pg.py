"""Search the pgvector index: vector, keyword, hybrid and re-ranked, always filtered by team.

Every query uses %s parameters, never string formatting. Each passage is a dict with P2's keys
(chunk_id, doc_id, title, section, text, distance) plus page, team, found_by and rerank_score,
so P2's answer() works unchanged.
"""


def vector_search(conn, query_vec, k: int = 20) -> list[dict]:
    """The k chunks nearest to query_vec by cosine distance (`embedding <=> %s`), nearest first.

    Task 11 adds `teams` and `team = ANY(%s)` inside the WHERE, before ORDER BY and LIMIT.
    """
    raise NotImplementedError("TODO(task 8): order chunks by cosine distance")


def keyword_search(conn, question: str, k: int = 20) -> list[dict]:
    """Chunks whose tsv matches any word of the question, ranked by ts_rank_cd, highest first.

    plainto_tsquery needs every word, so build the OR query the task gives. Task 11 adds the team filter.
    """
    raise NotImplementedError("TODO(task 9): full-text search with the OR query")


def fuse(ranked_lists: list[list[str]], k: int = 60) -> list[tuple[str, float]]:
    """Reciprocal rank fusion. Pure.

    For each id add 1 / (k + rank) for every list it is in, ranks from 1. Return (id, score)
    pairs, best first. [["a", "b", "c"], ["c", "a", "d"]] gives a, c, b, d.
    """
    raise NotImplementedError("TODO(task 9): fuse the ranked lists")


def hybrid_search(conn, question: str, query_vec, k: int = 20) -> list[dict]:
    """Fuse vector_search and keyword_search ids, then read those rows (WHERE id = ANY(%s), with
    `embedding <=> %s AS distance`) in fused order. Each passage gets found_by: vector, keyword or both."""
    raise NotImplementedError("TODO(task 9): fuse both searches and read the rows")


def search(
    question: str, k: int = 3, query_vec=None, mode: str = "vector"
) -> list[dict]:
    """The one search DocAnswer calls. Embeds the question with P2's embed_texts unless query_vec is given.

    Task 8: mode "vector". Task 9: "keyword" and "hybrid". Task 10: "rerank" (hybrid's top 20, then
    rerank(question, passages, top=k)), the default mode. Task 11: the signature becomes
    search(question, k=3, *, teams, mode="rerank", query_vec=None) and an empty teams raises ValueError.
    """
    raise NotImplementedError("TODO(task 8): vector search for a question")
    # TODO(task 9): modes "keyword" and "hybrid".
    # TODO(task 10): mode "rerank", the default.
    # TODO(task 11): the required keyword-only teams.
