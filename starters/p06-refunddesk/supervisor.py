"""RefundDesk with a supervisor: a model chooses which specialist works next, code guards the money (task 18).

    policy specialist:   lookup_order -> check_policy -> propose      (a small graph over RefundState)
    payments specialist: approve -> pay                               (a small graph over RefundState)
    START -> intake -> supervisor -> policy_specialist | payments_specialist | reply;
    specialists -> supervisor;  reply -> END

Reuse your node functions from graph.py; do not copy them.
"""

from typing import Literal

from pydantic import BaseModel, Field

from state import RefundState


class Route(BaseModel):
    """The supervisor's structured answer (given)."""

    next: Literal["policy_specialist", "payments_specialist", "reply"]
    reason: str = Field(description="one short sentence")


# TODO(task 18): the supervisor's system instruction: who the two specialists are and when the case
# is finished. Keep it short: the guard below holds the order in code.
SUPERVISOR_INSTRUCTION = "Write the supervisor's system instruction here."


def build_policy_team(client):
    """A compiled StateGraph(RefundState): lookup_order -> check_policy -> propose, stopping early
    (to END) when lookup or the policy ends the case. No checkpointer: the parent graph's is used."""
    raise NotImplementedError("TODO(task 18): the policy specialist graph")


def build_payments_team():
    """A compiled StateGraph(RefundState): approve -> pay, ending without pay on a deny. The interrupt
    in approve still pauses the parent graph."""
    raise NotImplementedError("TODO(task 18): the payments specialist graph")


def run_specialist(team, state: RefundState) -> dict:
    """Invoke `team` with the state minus "path"; return only the keys it changed, with "path" set to
    the nodes the team ran. Passing "path" in (or returning the parent's) lists every node twice."""
    raise NotImplementedError("TODO(task 18): run a team and return its changes")


def guard(route: Route, state: RefundState) -> str:
    """The step the case may take next, whatever the model chose, in code:
    no order looked up yet -> policy_specialist; an outcome set (paid or denied) -> reply;
    payments only after check_policy passed and before pay. Return route.next when it is allowed."""
    raise NotImplementedError("TODO(task 18): the money order, enforced in code")


def supervisor(state: RefundState, client):
    """ONE store=False call: a short summary of the state as input, response_format for Route.
    Then guard(); when the guard changes the choice, add 1 to "overrides". Return
    Command(goto=<next>, update={"path": ["supervisor"], "overrides": ...})."""
    raise NotImplementedError("TODO(task 18): ask, guard, Command(goto=...)")


def build_supervisor_graph(client, checkpointer=None, store=None):
    """Nodes intake and supervisor (functools.partial, client), policy_specialist and
    payments_specialist (each a small wrapper around run_specialist) and reply. START -> intake ->
    supervisor; add the supervisor with destinations=("policy_specialist", "payments_specialist",
    "reply"); both specialists go back to supervisor; reply -> END. Compile with checkpointer and store."""
    raise NotImplementedError("TODO(task 18): the supervisor graph")
