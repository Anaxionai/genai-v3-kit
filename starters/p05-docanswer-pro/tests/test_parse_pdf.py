"""Tests for group_sections() with hand-made items: no docling, no PDF. Task 7."""

import pytest

from parse_pdf import group_sections  # noqa: F401


@pytest.mark.skip(reason="TODO(task 7)")
def test_heading_starts_a_section():
    """[("heading", "Flights", 1), ("text", "Book economy.", 1), ("heading", "Hotels", 2)] gives two sections."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_table_stays_whole_with_its_page():
    """A table item lands in its section's tables as {"page", "markdown"}, unchanged."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_text_before_the_first_heading_is_intro():
    """Text before any heading goes to a section headed "intro"."""
    raise NotImplementedError("TODO(task 7)")
