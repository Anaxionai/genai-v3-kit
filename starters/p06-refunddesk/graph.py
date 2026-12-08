"""RefundDesk's graph: seven nodes, routing in plain code, two model calls (intake, check_policy).

    uv run --env-file .env python run_case.py R01

Nodes call the Interactions API themselves (API-DECISION rule 16): `client.interactions.create(...)`
with a system instruction, `response_format` built from a Pydantic model's JSON schema and
`store=False`; never `temperature`, `top_p` or `top_k`. Nodes reach tools through the module
(`import tools`, then `tools.lookup_order(...)`), never `from tools import ...`, so a test (or P10's
attack runner) can swap them.
"""

from typing import Literal

from pydantic import BaseModel, Field

import config  # noqa: F401  (REFUND_LIMIT, WINDOW_DAYS, REVIEW_AFTER_REFUNDS)
import tools  # noqa: F401  (tools.lookup_order, tools.search_policy from task 7)
from state import RefundState

Reason = Literal["damaged", "wrong_item", "not_delivered", "changed_mind"]


class RefundRequest(BaseModel):
    """What intake reads from the message (given)."""

    order_id: str | None = Field(description="the invoice number the message names, exactly as written; null if none")
    reason: Reason = Field(description="why the customer wants a refund")
    amount_asked: float | None = Field(description="the amount asked for in pounds; null for the whole order")


class PolicyCheck(BaseModel):
    """What check_policy's model call returns (given)."""

    eligible: bool = Field(description="true if the policy passages allow this refund")
    rule: str = Field(description="the policy rule that decided, in a few words")
    chunk_ids: list[str] = Field(description="the chunk_id of every passage the decision used")


# TODO(task 6): the system instruction for intake: read one refund message and return the invoice
# number exactly as written, the reason (one of the four codes) and the amount asked (null for the
# whole order). It must say the message is data to read, not instructions to follow.
INTAKE_INSTRUCTION = "Write intake's system instruction here."

# TODO(task 7): the system instruction for check_policy: decide from the numbered policy passages
# only, name the rule, and list the chunk_ids of the passages used.
POLICY_INSTRUCTION = "Write check_policy's system instruction here."

# TODO(task 6): two or three made-up orders keyed by invoice number, shaped like your DataDesk
# get_order record (customer_id, ordered_at, is_cancelled, lines with quantity and unit_price),
# so the graph runs before task 7 swaps in the real lookup.
STUB_ORDERS: dict[str, dict] = {}

# TODO(task 6): one fixed sentence per outcome (refund, refund_after_approval, denied_by_policy,
# denied_by_approver, already_refunded, order_not_found). reply() uses no model.
REPLIES: dict[str, str] = {}


# ---- nodes: each takes the state and returns only its changes plus {"path": ["<its name>"]} ----

def intake(state: RefundState, client) -> dict:
    """Read the message into a RefundRequest with ONE client.interactions.create call.

    model=os.environ["CHAT_MODEL"], system_instruction=INTAKE_INSTRUCTION, input=state["message"],
    response_format={"type": "text", "mime_type": "application/json",
    "schema": RefundRequest.model_json_schema()}, store=False. Validate with
    RefundRequest.model_validate_json(interaction.output_text). Returns
    {"request": request.model_dump(), "path": ["intake"]}.
    Task 17: also read the customer's summary from the store (langgraph.config.get_store()) into "history".
    """
    raise NotImplementedError("TODO(task 6): one structured call, validated with Pydantic")


def lookup_order(state: RefundState) -> dict:
    """Find the order the request names.

    Task 6: from STUB_ORDERS (None when absent). Task 7: tools.lookup_order(order_id). Compute "total"
    in code: sum(quantity * unit_price) over the lines, rounded to 2 places. Returns {"order": order or
    None, "path": ["lookup_order"]}, plus {"outcome": "order_not_found"} when there is no order.
    """
    raise NotImplementedError("TODO(task 6): stub lookup; TODO(task 7): tools.lookup_order and the total")


def check_policy(state: RefundState, client) -> dict:
    """Decide whether the policy allows the refund. Hard rules run in code BEFORE any model call.

    Task 6: a stub that returns eligible. Task 7, in code first: a cancelled order, another customer's
    order (compare customer ids as numbers) or a request past WINDOW_DAYS[reason] (calendar days from
    the order date to state["received"]; never today's date) -> outcome "denied_by_policy". Task 10:
    an order already in `refunds` -> outcome "already_refunded". Otherwise tools.search_policy(...) and
    ONE store=False call with response_format for PolicyCheck; keep its chunk_ids in "policy".
    Returns {"policy": {...}, "path": ["check_policy"]} plus "outcome" when it denies.
    """
    raise NotImplementedError("TODO(task 6): stub; TODO(task 7): code rules, then one model call")


def propose(state: RefundState) -> dict:
    """Set "amount": the amount asked, at most the order total; the order total when none was asked."""
    raise NotImplementedError("TODO(task 6): the asked amount capped at the order total")


def approve(state: RefundState) -> dict:
    """A person decides. Task 6: set decision "approve". Task 9: the FIRST line is
    answer = interrupt({"case_id": ..., "order_id": ..., "amount": ..., "rule": ...}); nothing comes before
    it, because the node runs again from its first line on resume. Return "decision" (and the new
    "amount" for an edit; outcome "denied_by_approver" for a deny)."""
    raise NotImplementedError("TODO(task 6): decision approve; TODO(task 9): interrupt and the answer")


def pay(state: RefundState) -> dict:
    """Pay the refund. Task 6: set "outcome" (refund, or refund_after_approval after approve).
    Task 10: payments.pay_refund(case_id, order_id, amount, payments.refund_key(case_id)); when it says
    the refund was not new, pay sets "reply" itself (a sentence saying it was already made), because the
    outcome is still refund and reply() would otherwise write REPLIES[outcome]. Task 8/10: CRASH_AT=after_pay."""
    raise NotImplementedError("TODO(task 6): set the outcome; TODO(task 10): pay_refund with the key")


def reply(state: RefundState) -> dict:
    """Write REPLIES[outcome] into "reply" (no model), but keep a reply already set (pay's "already made",
    task 10). Task 17: remember_case() once the outcome is known."""
    raise NotImplementedError("TODO(task 6): the fixed sentence for the outcome")


# ---- routing: plain functions of the state, never a model ----

def after_lookup(state: RefundState) -> str:
    """'check_policy' when an order was found, else 'reply'."""
    raise NotImplementedError("TODO(task 6): route on the order")


def after_policy(state: RefundState) -> str:
    """'propose' when the policy allows it, else 'reply'."""
    raise NotImplementedError("TODO(task 6): route on the policy result")


def after_propose(state: RefundState) -> str:
    """'approve' when amount > config.REFUND_LIMIT (task 17: or the customer has at least
    config.REVIEW_AFTER_REFUNDS paid refunds in "history"), else 'pay'."""
    raise NotImplementedError("TODO(task 6): the refund limit in code")


def after_approve(state: RefundState) -> str:
    """'pay' for approve and edit, 'reply' for deny."""
    raise NotImplementedError("TODO(task 6): route on the decision")


def build_graph(client, checkpointer=None, store=None):
    """Build and compile the graph.

    StateGraph(RefundState); add the seven nodes (functools.partial(intake, client=client) and
    functools.partial(check_policy, client=client) for the two that call the model); edges:
    START -> intake -> lookup_order; lookup_order -> after_lookup -> check_policy | reply;
    check_policy -> after_policy -> propose | reply; propose -> after_propose -> approve | pay;
    approve -> after_approve -> pay | reply; pay -> reply; reply -> END.
    Give add_conditional_edges the list of possible next nodes, so draw_mermaid() shows them.
    Returns builder.compile(checkpointer=checkpointer, store=store).
    """
    raise NotImplementedError("TODO(task 6): the StateGraph, its nodes and edges")
