"""Checks the DocAnswer Pro add-on's set-up. No database, no model, no docling or PyTorch."""

import importlib

import pytest

MODULES = [
    "parse_pdf",
    "pg",
    "index_pg",
    "search_pg",
    "eval_search",
    "rerank",
    "acl",
    "leak_test",
    "reindex",
]


@pytest.mark.parametrize("name", MODULES)
def test_module_imports(name):
    importlib.import_module(name)


def test_given_helpers(tmp_path):
    import eval_search
    import reindex

    assert eval_search.hits("leave-annual", ["travel-booking", "leave-annual"], 3)
    assert not eval_search.hits("leave-annual", ["travel-booking", "leave-annual"], 1)
    f = tmp_path / "a.pdf"
    f.write_bytes(b"same bytes")
    assert (
        reindex.file_sha256(f) == reindex.file_sha256(f)
        and len(reindex.file_sha256(f)) == 64
    )
