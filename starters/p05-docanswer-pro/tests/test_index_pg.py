"""Tests for make_chunks(): pure, no database, no model. Task 8."""

import pytest

from index_pg import make_chunks  # noqa: F401


@pytest.mark.skip(reason="TODO(task 8)")
def test_table_is_one_chunk():
    """A section with a table gives one chunk holding the heading and the whole table."""
    raise NotImplementedError("TODO(task 8)")


@pytest.mark.skip(reason="TODO(task 8)")
def test_ids_count_from_zero():
    """Ids are <doc_id>#0, <doc_id>#1, ... in order."""
    raise NotImplementedError("TODO(task 8)")


@pytest.mark.skip(reason="TODO(task 8)")
def test_changed_text_changes_the_hash():
    """The same text gives the same content_hash; a changed text a different one."""
    raise NotImplementedError("TODO(task 8)")
