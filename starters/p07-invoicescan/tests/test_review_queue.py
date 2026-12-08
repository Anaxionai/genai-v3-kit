"""Tests for review_queue.py (task 10, step 9). Write each test, then remove its skip."""

import pytest

from review_queue import route, signals  # noqa: F401


@pytest.mark.skip(reason="TODO(task 10)")
def test_a_clean_invoice_is_accepted(invoice_dict):
    """No problems and no unsure field: route(signals(...)) is "accept"."""
    raise NotImplementedError("TODO(task 10)")


@pytest.mark.skip(reason="TODO(task 10)")
def test_a_failed_sum_goes_to_review(invoice_dict):
    """A cross-check problem such as "total 5143.18 != subtotal + tax 5134.18" sends it to review."""
    raise NotImplementedError("TODO(task 10)")


@pytest.mark.skip(reason="TODO(task 10)")
def test_a_null_total_goes_to_review(invoice_dict):
    """total None gives "missing:total" and review."""
    raise NotImplementedError("TODO(task 10)")


@pytest.mark.skip(reason="TODO(task 10)")
def test_an_unsure_field_goes_to_review(invoice_dict):
    """unsure_fields ["invoice_date"] gives "unsure:invoice_date" and review."""
    raise NotImplementedError("TODO(task 10)")
