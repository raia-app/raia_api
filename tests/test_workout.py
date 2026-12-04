import pytest

from raia.enums import Stroke
from raia.workout import WorkoutSet


def test_set_keeps_stroke_and_distance():
    workout_set = WorkoutSet(Stroke.FREESTYLE, 400)
    assert workout_set.stroke == Stroke.FREESTYLE
    assert workout_set.distance_in_meters == 400


def test_set_time_is_optional():
    workout_set = WorkoutSet(Stroke.FREESTYLE, 400)
    assert workout_set.duration_in_seconds is None


def test_set_with_zero_distance_is_rejected():
    with pytest.raises(ValueError):
        WorkoutSet(Stroke.FREESTYLE, 0)
