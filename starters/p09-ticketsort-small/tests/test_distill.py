"""The distillation files without a model: the id check (task 12) and the clean split (task 13)."""

import pytest

from distill import clean_split, label_cloud  # noqa: F401


@pytest.mark.skip(reason="TODO(task 12)")
def test_label_batch_fails_when_an_id_is_missing():
    """A fake client (tests/test_router.py's FakeCloud) answers 19 labels for 20 tickets:
    label_batch raises ValueError. With all 20 ids it returns 20 BatchLabel objects, and the call
    had store=False and a response_format."""
    raise NotImplementedError("TODO(task 12)")


@pytest.mark.skip(reason="TODO(task 12)")
def test_check_sample_is_fixed():
    """pick_check_sample on the same 1,500 ids twice gives the same 100 ids, all different."""
    raise NotImplementedError("TODO(task 12)")


@pytest.mark.skip(reason="TODO(task 13)")
def test_normalise_and_jaccard():
    """normalise("Where is   my ORDER?!") == "where is my order"; jaccard of two equal word sets is
    1.0, of {"a", "b"} and {"b", "c"} is 1/3."""
    raise NotImplementedError("TODO(task 13)")


@pytest.mark.skip(reason="TODO(task 13)")
def test_near_copy_of_a_test_ticket_is_dropped():
    """A training row whose text differs from a test ticket only in capitals and punctuation is
    dropped by drop_leaks; an unrelated row is kept; the closest pair is listed first."""
    raise NotImplementedError("TODO(task 13)")


@pytest.mark.skip(reason="TODO(task 13)")
def test_split_is_per_category_and_fixed():
    """20 rows of one category and 10 of another: 2 and 1 go to validation, the same ones on a
    second run, and no row is in both parts."""
    raise NotImplementedError("TODO(task 13)")


@pytest.mark.skip(reason="TODO(task 13)")
def test_example_uses_compact_json():
    """to_example gives three messages (system, user, assistant) and the assistant content is
    '{"category":"refund","urgency":"high","summary":"..."}' with no spaces after : or ,."""
    raise NotImplementedError("TODO(task 13)")
