"""Tests for crosscheck.py (task 9, step 10), with hand-built Invoice objects. Write each test, then remove its
skip. Add one test per real edge case you kept from the chat AI (task 9, step 9), and log the rest in AI_LOG.md.
"""

from datetime import date

import pytest

from crosscheck import check_invoice  # noqa: F401
from schema import Invoice  # noqa: F401

TODAY = date(2026, 11, 1)  # a fixed "today", so the tests never depend on the real date


@pytest.mark.skip(reason="TODO(task 9)")
def test_a_correct_invoice_has_no_problem(invoice_dict):
    """The fixture invoice (tests/fixtures/invoice.json) adds up: check_invoice returns []."""
    raise NotImplementedError("TODO(task 9)")


@pytest.mark.skip(reason="TODO(task 9)")
def test_a_bad_total_is_flagged(invoice_dict):
    """Change total to 5143.18 (two digits swapped): one problem that names the total."""
    raise NotImplementedError("TODO(task 9)")


@pytest.mark.skip(reason="TODO(task 9)")
def test_a_bad_date_is_flagged(invoice_dict):
    """A due_date before invoice_date, or an invoice_date after TODAY, is a problem."""
    raise NotImplementedError("TODO(task 9)")


# TODO(task 9): one test per real edge case from the chat AI.
