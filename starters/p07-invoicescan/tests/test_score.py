"""Tests for same() in score_fields.py (task 8, step 10). Write each test, then remove its skip."""

import pytest

from score_fields import same  # noqa: F401


@pytest.mark.skip(reason="TODO(task 8)")
def test_money_within_one_paisa_is_the_same():
    """same("total", 5134.18, 5134.185) is True; 5134.18 against 5143.18 is False."""
    raise NotImplementedError("TODO(task 8)")


@pytest.mark.skip(reason="TODO(task 8)")
def test_day_month_swap_is_wrong():
    """same("invoice_date", "2026-03-05", "2026-05-03") is False; the same date as a date object is True."""
    raise NotImplementedError("TODO(task 8)")


@pytest.mark.skip(reason="TODO(task 8)")
def test_none_against_a_value_is_wrong():
    """None against a value is False, in both directions; None against None is True."""
    raise NotImplementedError("TODO(task 8)")
