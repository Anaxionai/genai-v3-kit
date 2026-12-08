"""RefundState: what one refund case carries through the graph (given: task 6, step 4).

A node returns only the keys it changes plus its own name in `path`, for example
{"request": {...}, "path": ["intake"]}. LangGraph merges the change into the state; the reducer on
`path` appends the lists, so a node that returned the whole path would list every node twice.
"""

import operator
from typing import Annotated, TypedDict


class RefundState(TypedDict, total=False):
    # The case, from cases/cases.json. Only these four go in: never the answer key
    # (expected_outcome, expected_path, approver_decision, order_id and the rest).
    case_id: str          # "R01" ... "R30"
    customer_id: int      # an integer, as in DataDesk's orders.customer_id
    received: str         # the date the message arrived, "YYYY-MM-DD"
    message: str          # the customer's words

    # Filled in by the nodes.
    request: dict | None  # RefundRequest.model_dump() from intake
    order: dict | None    # the order from DataDesk's get_order, plus "total" computed in code; None if not found
    policy: dict | None   # PolicyCheck.model_dump() (eligible, rule, chunk_ids), or the code rule that decided
    amount: float | None  # the amount propose() offers: asked, capped at the order total
    decision: str | None  # the approver's answer: "approve", "deny" or "edit"
    outcome: str | None   # refund, refund_after_approval, denied_by_policy, denied_by_approver,
                          # already_refunded or order_not_found
    reply: str | None     # the fixed sentence sent to the customer
    history: dict | None  # the customer's running summary from memory (task 17)
    overrides: int        # how often the supervisor's code guard changed the model's choice (task 18)
    path: Annotated[list[str], operator.add]  # node names in the order they ran
