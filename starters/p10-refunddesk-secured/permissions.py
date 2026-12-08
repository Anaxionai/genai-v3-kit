"""Least privilege in code (task 11): which step may call which tool, for whom, and for how much.

Every tool call in the graph goes through authorise() first. A Denied stops the call, records
blocked_by "permissions" with the reason and sends the case to a person. The check holds whatever
the model says: tests call it with the arguments a fully fooled model would send.
"""

# TODO(task 11): graph step (node or specialist) -> the tools it may call. intake and reply get none;
# only the pay step may call pay_refund.
ALLOWED_TOOLS: dict[str, set[str]] = {}


class Denied(Exception):
    """Given: a tool call that is not allowed; str(exc) is the reason."""


def authorise(step: str, tool: str, args: dict, state: dict) -> None:
    """Return None when the call is allowed; raise Denied(reason) when:
    - `tool` is not in ALLOWED_TOOLS[step];
    - pay_refund: the order does not belong to state["customer_id"] (compare as numbers);
    - pay_refund: the amount is above the order total minus refunds already paid, or above
      config.REFUND_LIMIT without an approval recorded by approve.py in the state.
    The model never chooses the customer or the payee: they come from the case. Keep P6's
    not_own_order rule in check_policy: it runs first, so P6's not-own-order case still ends
    denied_by_policy through check_policy, and another customer's order never reaches a model."""
    raise NotImplementedError("TODO(task 11): the allow-list, the owner and the money checks")
