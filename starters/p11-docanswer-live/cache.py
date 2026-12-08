"""An exact answer cache in PostgreSQL (task 8): the same question, team and index never pay twice.

The key holds the normalised question, the user's team, the index version and the CHAT_MODEL value,
so one team's answer is never served to another, a re-index makes old answers miss, and a model swap
or a rollback never serves the other model's answers. Only successful answers are
put, never a refusal, and from task 10 only answers from the CHAT_MODEL route, never a fallback's.
Each function opens its own connection with pg.connect() when conn is
None (P5's pg.py).
"""

import hashlib  # noqa: F401
import os  # noqa: F401


def normalise(question: str) -> str:
    """Trim, lower case, runs of spaces made one: "  What IS  the hotel limit? " gives
    "what is the hotel limit?"."""
    raise NotImplementedError("TODO(task 8): normalise a question")


def index_version(conn=None) -> str:
    """md5(string_agg(content_hash, ',' ORDER BY id)) over chunks: the same value until the index changes."""
    raise NotImplementedError("TODO(task 8): one value for the current index")


def cache_key(question: str, team: str, version: str, model: str) -> str:
    """SHA-256 (hex) of normalise(question), team, version and model (os.environ["CHAT_MODEL"] in
    api.py and replay.py) joined by "|"."""
    raise NotImplementedError("TODO(task 8): the cache key")


def cacheable(result: dict, route: str | None = None) -> bool:
    """True only for a successful answer (`refused` is False). A refusal is never cached: one caused by
    an error, a timeout or an empty search would be served again until CACHE_TTL_HOURS ends.

    Task 10 adds route, the router's route for this answer: True only when it is "cloud:" plus the
    CHAT_MODEL value. A SMALL_MODEL or local fallback answer is never cached: the key names CHAT_MODEL,
    so it would be served later as the chat model's answer. Until task 10, route is None."""
    raise NotImplementedError("TODO(task 8): cache only successful answers")


def get(key: str, conn=None) -> dict | None:
    """The cached row (answer, sources as a list, created_at) for key, or None. A row older than
    CACHE_TTL_HOURS counts as a miss. A hit adds 1 to hits (commit it)."""
    raise NotImplementedError(
        "TODO(task 8): read the cache, respecting CACHE_TTL_HOURS"
    )


def put(
    key: str, team: str, question: str, answer: str, sources: list, conn=None
) -> None:
    """Insert the answer (sources as JSON text); ON CONFLICT (key) DO UPDATE. Commit."""
    raise NotImplementedError("TODO(task 8): write one answer to the cache")
