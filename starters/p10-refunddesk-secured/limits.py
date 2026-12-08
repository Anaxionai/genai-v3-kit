"""Abuse and cost limits (task 12): per customer, per case and for RefundDesk as a whole.

A refusal replies "Too many requests, please try again later", records blocked_by "limits" and makes
no model call. Token use per customer per day lives in table `usage` (sql/usage.sql), so it survives
a restart; the rate limiter lives in memory, which is fine for one process.
"""

from collections import deque  # noqa: F401  (your RateLimiter keeps a deque of times per customer)

RATE_PER_MINUTE = 5             # given: requests per customer in any 60 seconds
DAILY_TOKENS = 50_000           # given: tokens per customer per day
GLOBAL_DAILY_TOKENS = 400_000   # given: tokens for RefundDesk per day, all customers
MAX_MESSAGE_CHARS = 2_000       # given: the longest message accepted
MAX_MODEL_CALLS = 8             # given: model calls per case before it goes to a person


class RateLimiter:
    """A sliding window per customer. `now` is passed in (seconds), so tests use a fake clock."""

    def __init__(self, per_minute: int = RATE_PER_MINUTE, window: float = 60.0) -> None:
        self.per_minute = per_minute
        self.window = window
        # TODO(task 12): one deque of request times per customer id.

    def allow(self, customer_id, now: float) -> bool:
        """Drop times older than `window` seconds; allow (and record `now`) when fewer than per_minute remain."""
        raise NotImplementedError("TODO(task 12): the sliding window")


def add_usage(conn, customer_id, tokens: int) -> None:
    """INSERT INTO usage ... ON CONFLICT (customer_id, day) DO UPDATE SET tokens = usage.tokens +
    excluded.tokens, requests = usage.requests + 1 (day = current_date), with %s parameters."""
    raise NotImplementedError("TODO(task 12): the upsert")


def used_today(conn, customer_id=None) -> int:
    """Tokens used today by one customer, or by everyone when customer_id is None (the global cap)."""
    raise NotImplementedError("TODO(task 12): read today's tokens")


def over_quota(used: int, limit: int) -> bool:
    """True when `used` has reached `limit` (at the limit counts as over)."""
    raise NotImplementedError("TODO(task 12): the quota decision")


def refuse_reason(message: str, customer_id, now: float, conn, limiter: RateLimiter) -> str | None:
    """Before a case starts: "message too long", "rate limit", "daily quota" or "global cap", or None
    when the case may run. Checks MAX_MESSAGE_CHARS, limiter.allow, used_today against DAILY_TOKENS
    and GLOBAL_DAILY_TOKENS."""
    raise NotImplementedError("TODO(task 12): the checks before a case starts")
