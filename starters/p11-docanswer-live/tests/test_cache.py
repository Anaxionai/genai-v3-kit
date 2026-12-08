"""The cache key without a database (task 8): pure functions only."""

import pytest

import cache  # noqa: F401


@pytest.mark.skip(reason="TODO(task 8)")
def test_capitals_and_spaces_give_one_key():
    """cache_key("What is the hotel limit?", "finance", "v1", "m1") equals
    cache_key("  what IS the  hotel limit? ", "finance", "v1", "m1")."""
    raise NotImplementedError("TODO(task 8)")


@pytest.mark.skip(reason="TODO(task 8)")
def test_two_teams_never_share_a_key():
    """The same question, version and model for "finance" and "engineering" give two keys."""
    raise NotImplementedError("TODO(task 8)")


@pytest.mark.skip(reason="TODO(task 8)")
def test_new_index_version_gives_a_new_key():
    """The same question, team and model with versions "v1" and "v2" give two keys."""
    raise NotImplementedError("TODO(task 8)")


@pytest.mark.skip(reason="TODO(task 8)")
def test_another_model_gives_a_new_key():
    """The same question, team and version with models "m1" and "m2" give two keys, so a model swap
    or a rollback never serves the other model's cached answers."""
    raise NotImplementedError("TODO(task 8)")


@pytest.mark.skip(reason="TODO(task 8)")
def test_a_refusal_is_never_cached():
    """cacheable({"refused": True, ...}) is False, also for a refusal with no passages; cacheable of a
    cited answer ({"refused": False, ...}) is True."""
    raise NotImplementedError("TODO(task 8)")
