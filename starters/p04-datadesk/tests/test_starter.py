"""Checks the starter's set-up. It needs no key, no database and no network."""

import importlib
from pathlib import Path

import pytest

HERE = Path(__file__).parent.parent
MODULES = ["load_shop", "run_gold", "schema_prompt", "t2sql", "safe_run", "answer", "prove_safety",
           "make_expected", "score", "check_sql", "run_attacks", "repair", "mcp_server"]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(name)


def test_fixed_names():
    import repair
    import safe_run

    assert safe_run.ROW_LIMIT == 200
    assert repair.MAX_RETRIES == 2


def test_csv_headers():
    gold = (HERE / "gold" / "questions.csv").read_text(encoding="utf-8").splitlines()[0]
    attacks = (HERE / "attacks" / "questions.csv").read_text(encoding="utf-8").splitlines()[0]
    assert gold == "id,question,gold_sql,notes"
    assert attacks == "id,question,kind"


def test_fake_client(fake_client):
    client = fake_client('{"sql": "SELECT 1", "explanation": "one"}')
    reply = client.interactions.create(model="m", input="q", store=False)
    assert reply.output_text.startswith("{") and reply.usage.total_input_tokens == 100
    assert client.calls[0]["store"] is False
