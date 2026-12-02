import pytest

from raia.enums import Effort, Stroke


def test_effort_has_three_levels():
    assert len(Effort) == 3


def test_effort_is_created_from_its_saved_text():
    assert Effort("moderate") == Effort.MODERATE


def test_unknown_effort_is_rejected():
    with pytest.raises(ValueError):
        Effort("levve")


def test_stroke_has_six_options():
    assert len(Stroke) == 6
