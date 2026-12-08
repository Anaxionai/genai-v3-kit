"""Checks the starter's set-up. It needs no key, no database and no network."""

import importlib
import json

import pytest

MODULES = ["config", "state", "graph", "tools", "policy_query", "checkpoints", "run_case", "crash_test",
           "approve", "payments", "replay_test", "memory", "supervisor", "compare_supervisor", "tracing",
           "trace_report", "run_cases"]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(name)


def test_given_models():
    from graph import PolicyCheck, RefundRequest
    from supervisor import Route

    assert set(RefundRequest.model_json_schema()["properties"]) == {"order_id", "reason", "amount_asked"}
    assert set(PolicyCheck.model_json_schema()["properties"]) == {"eligible", "rule", "chunk_ids"}
    assert Route(next="reply", reason="done").next == "reply"


def test_state_has_the_brief_fields():
    from state import RefundState

    keys = set(RefundState.__annotations__)
    assert {"request", "order", "policy", "amount", "decision", "outcome", "reply", "history", "path"} <= keys


def test_initial_state_keeps_the_answer_key_out(cases):
    from run_case import initial_state

    state = initial_state(cases[0])
    assert set(state) == {"case_id", "customer_id", "received", "message", "path"}
    assert isinstance(state["customer_id"], int)


def test_cases_fixture_has_the_kit_fields(cases):
    for case in cases:
        assert {"case_id", "customer_id", "order_id", "received", "message", "expected_outcome", "expected_path",
                "approver_decision", "above_limit", "repeat_of", "kind"} <= set(case)


def test_order_cache_helpers(tmp_path, monkeypatch, order):
    import tools

    monkeypatch.setattr(tools, "CACHE_DIR", tmp_path / "orders")
    assert tools.read_cache("512345") is None
    tools.write_cache("512345", order)
    assert tools.read_cache("512345") == json.loads(json.dumps(order))


def test_memory_namespace_uses_a_string():
    from memory import namespace

    assert namespace(14291) == ("customers", "14291", "cases") == namespace("14291")


def test_fake_client(fake_client):
    client = fake_client('{"order_id": "512345", "reason": "damaged", "amount_asked": 12.5}')
    reply = client.interactions.create(model="m", input="q", store=False)
    assert reply.output_text.startswith("{") and reply.usage.total_input_tokens == 100
    assert client.calls[0]["store"] is False
