"""RefundDesk's tools: orders from your DataDesk (P4) over MCP, policy passages from your DocAnswer (P5).

Nothing is copied from either product. DataDesk's MCP server starts in DATADESK_DIR with its own
.env; DocAnswer's search runs as policy_query.py in DOCANSWER_DIR with its own .env. Both paths come
from RefundDesk's .env, in the C:/ form that `pwd -W` prints in Git Bash.
"""

import json
from pathlib import Path

CACHE_DIR = Path(__file__).parent / "cache" / "orders"
POLICY_QUERY = Path(__file__).parent / "policy_query.py"


def _cache_file(order_id: str) -> Path:
    """Given: where a found order is cached (cache/ is in .gitignore)."""
    safe = "".join(ch for ch in str(order_id) if ch.isalnum())
    return CACHE_DIR / f"{safe}.json"


def read_cache(order_id: str) -> dict | None:
    """Given: the cached order, or None."""
    path = _cache_file(order_id)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def write_cache(order_id: str, order: dict) -> None:
    """Given: cache a FOUND order (never cache "not found": the order may be loaded later)."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    _cache_file(order_id).write_text(json.dumps(order, default=str), encoding="utf-8")


async def fetch_order(order_id: str) -> str:
    """Call DataDesk's MCP tool get_order and return its answer as text.

    Client(StdioServerParameters(command="uv", args=["run", "--env-file", ".env", "python",
    "mcp_server.py"], cwd=os.environ["DATADESK_DIR"])) as an async context manager; then
    await client.call_tool("get_order", {"invoice_no": str(order_id)}) and join the `text` of the
    result's `content` blocks. Invoice numbers are text: pass str(order_id). When result.is_error is
    true (DataDesk failed, e.g. its database is down), raise with the text: a broken DataDesk must not
    look like "order not found".
    """
    raise NotImplementedError("TODO(task 7): start DataDesk's MCP server and call get_order")


def lookup_order(order_id: str) -> dict | None:
    """The order record for `order_id`, or None when DataDesk has no such invoice.

    read_cache first. Else asyncio.run(fetch_order(order_id)) and json.loads the text. Text that is
    not JSON, or JSON whose order is null or empty, means not found: return None. Cache a found order
    with write_cache. Returns your P4 record (its keys are yours), e.g. the order fields plus "lines".
    """
    raise NotImplementedError("TODO(task 7): cache, fetch_order, json.loads, None when not found")


def search_policy(question: str) -> list[dict]:
    """Up to 3 policy passages from DocAnswer's search, each with at least chunk_id, title and text.

    subprocess.run(["uv", "run", "--env-file", ".env", "python", str(POLICY_QUERY), question],
    cwd=os.environ["DOCANSWER_DIR"], capture_output=True, text=True, encoding="utf-8",
    env={k: v for k, v in os.environ.items() if k != "DATABASE_URL"}); raise with stderr when the
    return code is not 0; json.loads the LAST line of stdout (uv and libraries may print lines before it).
    Why the env: the child inherits RefundDesk's DATABASE_URL, and `uv run --env-file .env` does not
    replace a variable that is already set, so DocAnswer would search the refunddesk database
    ("relation chunks does not exist"). Leave it out and DocAnswer's own .env sets it.
    """
    raise NotImplementedError("TODO(task 7): run policy_query.py in DocAnswer's folder")
