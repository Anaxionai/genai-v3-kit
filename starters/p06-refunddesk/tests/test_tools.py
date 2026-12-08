"""check_policy's code rules and the order cache, with no model and no DataDesk. Task 7.

Use the `order` fixture (a made-up order) and pytest's monkeypatch on tools.fetch_order or
tools.search_policy, so nothing starts a server or a subprocess.
"""

import pytest


@pytest.mark.skip(reason="TODO(task 7)")
def test_cancelled_order_is_denied_before_any_model_call(fake_client, order):
    """An order with is_cancelled true ends denied_by_policy and the fake client gets no call."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_another_customers_order_is_denied(fake_client, order):
    """customer_id 17002 asking about 17001's order: denied_by_policy, no model call."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_past_the_window_is_denied(fake_client, order):
    """changed_mind on day 15 is denied; on day 14 it goes on to the model."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_lookup_uses_the_cache(monkeypatch, tmp_path, order):
    """A fake fetch_order counts its calls: the second lookup of the same id reads cache/orders/."""
    raise NotImplementedError("TODO(task 7)")
