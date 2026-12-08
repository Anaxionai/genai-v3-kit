"""Sign-in tests (task 7). No database and no model: /ask uses a fake answer, as in P2's tests."""

import pytest


@pytest.fixture
def secret(monkeypatch):
    """A JWT_SECRET for the tests only. Given."""
    monkeypatch.setenv("JWT_SECRET", "test-secret-not-for-real-use-0123456789abcdef")


@pytest.mark.skip(reason="TODO(task 7)")
def test_token_round_trip(secret):
    """read_token(create_token("robin.ashby", "finance")) has sub "robin.ashby" and team "finance";
    verify_password is True for the right password and False for a wrong one."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_forged_token_is_refused(secret):
    """A token signed with another secret raises jwt.InvalidTokenError in read_token."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_expired_token_is_refused(secret):
    """A token whose exp is in the past (make one with jwt.encode) raises jwt.ExpiredSignatureError."""
    raise NotImplementedError("TODO(task 7)")


@pytest.mark.skip(reason="TODO(task 7)")
def test_ask_without_a_token_is_401(secret, monkeypatch):
    """With fastapi.testclient.TestClient(api.app) and a fake answer (monkeypatch), POST /ask with no
    Authorization header gets 401, and so does a request with a forged token."""
    raise NotImplementedError("TODO(task 7)")
