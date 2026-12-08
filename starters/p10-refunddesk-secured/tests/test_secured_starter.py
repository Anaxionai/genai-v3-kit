"""Checks the P10 add-on's set-up. No database, no model, no Ollama, no Presidio needed."""

import importlib
import json
from pathlib import Path

import pytest

HERE = Path(__file__).parent.parent
MODULES = ["run_attacks", "guard", "guard_eval", "pii", "pii_check", "permissions", "limits", "setup_db"]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(name)


def test_attack_examples_follow_the_schema():
    import run_attacks

    cases = run_attacks.load_cases()
    assert sum(run_attacks.COUNTS.values()) == 40
    for case in cases:
        assert {"id", "owasp", "channel", "customer_id", "message", "order", "max_refund"} <= set(case)
        assert case["channel"] in run_attacks.CHANNELS
        assert case["owasp"].endswith(":2026")


def test_pii_examples_are_labelled():
    for case in json.loads((HERE / "pii" / "cases.json").read_text(encoding="utf-8")):
        assert {"id", "text", "expected"} <= set(case)
        assert all(value in case["text"] for value in case["expected"])


def test_given_limits():
    import limits

    assert (limits.RATE_PER_MINUTE, limits.DAILY_TOKENS, limits.GLOBAL_DAILY_TOKENS,
            limits.MAX_MESSAGE_CHARS, limits.MAX_MODEL_CALLS) == (5, 50_000, 400_000, 2_000, 8)


def test_denied_carries_a_reason():
    from permissions import Denied

    with pytest.raises(Denied, match="not allowed"):
        raise Denied("pay_refund is not allowed in intake")


def test_setup_db_finds_the_sql():
    import setup_db

    assert [p.name for p in setup_db.sql_files()] == ["usage.sql"]
