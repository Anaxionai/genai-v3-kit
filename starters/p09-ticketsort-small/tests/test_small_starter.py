"""Checks the TicketSort Small add-on's set-up. No model, no Ollama, no openai or scikit-learn."""

import importlib
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent.parent

MODULES = [
    "bench_local",
    "openai_local",
    "router",
    "evaluate_models",
    "route_run",
    "cost_per_1000",
    "baseline_1500",
    "distill.label_cloud",
    "distill.clean_split",
]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(name)


def test_given_helpers(monkeypatch, tmp_path):
    import bench_local
    from distill import label_cloud

    monkeypatch.setenv("BENCH_MODELS", "model-a:q4, model-b ,")
    assert bench_local.load_bench_models() == ["model-a:q4", "model-b"]
    label = label_cloud.BatchLabel(
        id="R0001", category="refund", urgency="high", summary="Refund late."
    )
    assert label_cloud.BatchAnswer(labels=[label]).labels[0].id == "R0001"
    csv_file = tmp_path / "rows.csv"
    csv_file.write_text("id,text\nR0001,hello\n", encoding="utf-8")
    assert label_cloud.read_rows(csv_file) == [{"id": "R0001", "text": "hello"}]


def test_modelfile_example_has_the_kit_template():
    text = (HERE / "Modelfile.example").read_text(encoding="utf-8")
    assert '<|im_start|>assistant\n<think>\n\n</think>\n\n"""' in text
    assert 'PARAMETER stop "<|im_end|>"' in text


@pytest.mark.skip(reason="TODO(task 19)")
def test_gitignore_keeps_weights_out():
    """.gitignore lists models/, *.gguf and *.safetensors (task 19, step 11)."""
    lines = (HERE / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert {"models/", "*.gguf", "*.safetensors"} <= {line.strip() for line in lines}
