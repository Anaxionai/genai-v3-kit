"""DataDesk as an MCP server: TaskPilot (P4) and RefundDesk (P6) call its tools.

    uv run --env-file .env mcp dev mcp_server.py      (the Inspector; needs Node.js)

Never print() here: stdout carries the protocol. Log to stderr.
"""

from mcp.server import MCPServer

mcp = MCPServer("datadesk")


# TODO(task 25): decorate with @mcp.tool() and write a docstring for a model: when to use it, what comes back.
def ask_shop(question: str) -> str:
    raise NotImplementedError("TODO(task 25): call answer() and return the words, the SQL and at most 20 rows")


# TODO(task 25): decorate with @mcp.tool() and write a docstring for a model: when to use it, what comes back.
def get_order(invoice_no: str) -> str:
    raise NotImplementedError("TODO(task 25): one fixed query with a %s parameter, as the reader; "
                              "the order, its lines and its returns as JSON text")


if __name__ == "__main__":
    mcp.run()
