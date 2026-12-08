"""Checks that pass from the start: the project's set-up is in place."""

import importlib

import pytest

import config
from score_fields import FIELDS


@pytest.mark.parametrize(
    "module", ["config", "schema", "extract", "backoff", "run_all", "score_fields", "crosscheck", "review_queue"]
)
def test_every_module_imports(module):
    importlib.import_module(module)


@pytest.mark.parametrize(
    ("module", "needs"), [("pages", "pypdfium2"), ("review_app", "gradio"), ("ocr_route", "rapidocr")]
)
def test_later_modules_import_once_their_libraries_are_added(module, needs):
    pytest.importorskip(needs, reason=f"added by `uv add` in a later task: {needs}")
    importlib.import_module(module)


def test_eleven_scored_fields():
    assert len(FIELDS) == 11
    assert FIELDS[-1] == "line_items"


def test_prompt_file_exists():
    assert (config.PROMPTS_DIR / "extract_v1.txt").is_file()


def test_env_example_holds_no_secret():
    lines = (config.BASE_DIR / ".env.example").read_text(encoding="utf-8").splitlines()
    for line in lines:
        if line and not line.startswith("#"):
            name, _, value = line.partition("=")
            assert value == "", f"{name} must have nothing after = in .env.example"
