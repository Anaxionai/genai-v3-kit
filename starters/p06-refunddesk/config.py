"""RefundDesk's numbers, in one place. Every value comes from a document, never from memory.

The policy numbers come from the refund policy in the kit's handbook (its README names the file);
the prices come from the Gemini pricing page, with the date you read them.
"""

# TODO(task 6): the refund limit in pounds sterling, from the refund policy. A refund of MORE than
# this waits for a person; exactly the limit is paid without approval (route with `>`, not `>=`).
REFUND_LIMIT: float | None = None

# TODO(task 6): reason code -> window in calendar days, from the policy's "Time windows" table.
# The four codes are damaged, wrong_item, not_delivered and changed_mind.
WINDOW_DAYS: dict[str, int] = {}

# TODO(task 17): the repeat-customer rule from the policy: a customer with this many earlier PAID
# refunds (or more) goes to a person, whatever the amount.
REVIEW_AFTER_REFUNDS: int | None = None

# TODO(task 18): US dollars per 1,000,000 tokens for each model setting you use, read from the
# pricing page (write the date), keyed by the .env setting's name, never by a model name, e.g.
# {"CHAT_MODEL": {"input": ..., "output": ...}}. Tasks 18 and 20 multiply tokens by these.
PRICES: dict[str, dict[str, float]] = {}
PRICES_READ_ON = ""  # TODO(task 18): the date you read the pricing page, "YYYY-MM-DD"
