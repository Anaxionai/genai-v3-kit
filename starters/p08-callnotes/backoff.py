"""Retries with a growing pause, copied from your TicketSort label.py (task 9, step 6).

Turn the SDK's own retries off when you create the client (types.HttpOptions(retry_options=
types.HttpRetryOptions(attempts=1)), as in TicketSort), so this loop sees every error.
"""

from collections.abc import Callable
from typing import Any


def is_retryable(error: Exception) -> bool:
    """True for errors worth waiting for: 429 and 5xx (a status_code attribute), and lost connections.
    False for everything else, such as a 400 bad request or a bad key."""
    raise NotImplementedError("TODO(task 9): copy is_retryable from your TicketSort label.py")


def call_with_backoff(fn: Callable[[], Any], max_tries: int = 5) -> Any:
    """Call fn() and return its result. On a retryable error wait 2, 4, 8, 16 seconds (with some randomness)
    and try again, at most max_tries calls in all; raise the last error after that, and any other error at once."""
    raise NotImplementedError("TODO(task 9): copy call_with_backoff from your TicketSort label.py")
