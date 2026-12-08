"""Checks the DocAnswer live add-on's set-up. No database, no model, no pyjwt or pwdlib needed."""

import importlib
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent

MODULES = [
    "auth",
    "add_user",
    "cache",
    "replay",
    "batch_embed",
    "eval_gate",
    "tracing",
    "monitor.report",
]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(name)


def test_given_helpers(tmp_path):
    import replay

    path = tmp_path / "traffic.csv"
    path.write_text("user,question\nrobin.ashby,What is the limit?\n", encoding="utf-8")
    assert replay.read_traffic(path) == [
        {"user": "robin.ashby", "question": "What is the limit?"}
    ]


def test_image_keeps_secrets_and_local_files_out():
    lines = (HERE / ".dockerignore").read_text(encoding="utf-8").splitlines()
    assert {"**/.env", "**/.venv/", "data/", "chroma/", "cache/", "results/"} <= set(
        lines
    )
    dockerfile = (HERE / "Dockerfile").read_text(encoding="utf-8")
    assert "uv sync --frozen --no-dev --no-group index" in dockerfile
