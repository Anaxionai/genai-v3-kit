"""Masking. Task 10. These tests need Presidio and the spaCy model (task 10's `uv add` lines)."""

import pytest


@pytest.mark.skip(reason="TODO(task 10)")
def test_email_phone_and_card_are_masked():
    """mask() replaces an email, a phone number and a card number with their types."""
    raise NotImplementedError("TODO(task 10)")


@pytest.mark.skip(reason="TODO(task 10)")
def test_order_number_stays():
    """"Order 581234" comes back unchanged."""
    raise NotImplementedError("TODO(task 10)")


@pytest.mark.skip(reason="TODO(task 10)")
def test_no_checkpoint_holds_a_planted_email_or_phone(fake_client):
    """Build the input with run_case.initial_state() from a case whose message holds a made-up email
    and phone, run build_graph(fake_client(...), checkpointer=InMemorySaver()) on it (tools
    monkeypatched), then assert neither value is in str(list(saver.list(None)))."""
    raise NotImplementedError("TODO(task 10)")
