"""DocAnswer's prices, kept in one place with the date you read them (tasks 8, 9, 10).

If your docanswer/ already has a config.py, the copy kept yours: add these names to it.
Prices are Google's paid-tier prices in US dollars per million tokens, from the pricing page.
"""

# TODO(task 8): PRICE_IN and PRICE_OUT for CHAT_MODEL, and USD_TO_INR, each with the date you read it.
PRICE_IN: float | None = None
PRICE_OUT: float | None = None
USD_TO_INR: float | None = None

# TODO(task 9): EMBED_PRICE and EMBED_BATCH_PRICE for EMBED_MODEL (standard and batch), with the date.
EMBED_PRICE: float | None = None
EMBED_BATCH_PRICE: float | None = None

# TODO(task 10): SMALL_PRICE_IN and SMALL_PRICE_OUT for SMALL_MODEL, with the date. The router prices a
# SMALL_MODEL answer with these, not with CHAT_MODEL's prices; a local answer costs nothing.
SMALL_PRICE_IN: float | None = None
SMALL_PRICE_OUT: float | None = None
