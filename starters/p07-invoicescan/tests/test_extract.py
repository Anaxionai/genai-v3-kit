"""Tests for extract.py with the fake client from conftest.py (task 7, step 11). No test calls the real API.

Write each test, then remove its skip. The fixtures invoice_json, invoice_dict and fake_client are in conftest.py.
"""

import pytest

import extract  # noqa: F401
from schema import Invoice  # noqa: F401


@pytest.mark.skip(reason="TODO(task 7)")
def test_extract_returns_an_invoice(fake_client, invoice_json, tmp_path):
    """The fake client answers invoice_json: extract_invoice returns an Invoice (and the usage) with the
    fixture's total and dates as date values."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_pdf_gets_a_document_part():
    """part_for gives "document" with "application/pdf" for a .pdf, "image/png" for a .png, "image/jpeg" for a
    .jpg. No file needs to exist: part_for only looks at the suffix."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_call_sends_store_false_and_the_schema(fake_client, invoice_json, tmp_path):
    """The kwargs the fake recorded have store=False, a response_format with the Invoice schema, and no
    temperature, top_p or top_k."""
    raise NotImplementedError("TODO(task 7)")
