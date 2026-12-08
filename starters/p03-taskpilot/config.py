"""TaskPilot's prices, kept in one place (task 18).

Model names come from .env, never from code (the kit's models.md).
"""

# TODO(task 18): the paid-tier price per 1M tokens (US dollars) of each model you run, from
# the pricing page, keyed by the setting name, with the date you read them, for example
#     PRICES = {"CHAT_MODEL": {"input": 0.0, "output": 0.0}, "SMALL_MODEL": {...}}  # read on <date>
PRICES: dict[str, dict[str, float]] = {}
