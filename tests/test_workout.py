from datetime import date

import pytest

from raia.enums import Effort, Stroke
from raia.pool import PoolLength
from raia.workout import Workout, WorkoutSet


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

def test_workout_total_distance_adds_its_sets():
    workout = Workout(
        workout_date=date(2026, 12, 1),
        pool=PoolLength(25),
        effort=Effort.MODERATE,
        sets=(
            WorkoutSet(Stroke.FREESTYLE, 400),
            WorkoutSet(Stroke.BACKSTROKE, 200),
        ),
    )
    assert workout.total_distance_in_meters == 600


def test_workout_without_sets_is_rejected():
    with pytest.raises(ValueError):
        Workout(
            workout_date=date(2026, 12, 1),
            pool=PoolLength(25),
            effort=Effort.MODERATE,
            sets=(),
        )

def test_workout_fits_pool_when_every_set_fits():
    workout = Workout(
        workout_date=date(2026, 12, 1),
        pool=PoolLength(25),
        effort=Effort.MODERATE,
        sets=(
            WorkoutSet(Stroke.FREESTYLE, 400),
            WorkoutSet(Stroke.BACKSTROKE, 200),
        ),
    )

    assert workout.fits_pool is True


def test_workout_does_not_fit_pool_when_one_set_does_not_fit():
    workout = Workout(
        workout_date=date(2026, 12, 1),
        pool=PoolLength(25),
        effort=Effort.MODERATE,
        sets=(
            WorkoutSet(Stroke.FREESTYLE, 400),
            WorkoutSet(Stroke.BACKSTROKE, 210),
        ),
    )

    assert workout.fits_pool is False

def test_workout_with_one_set_is_total_mode():
    workout = Workout(
        workout_date=date(2026, 12, 1),
        pool=PoolLength(25),
        effort=Effort.MODERATE,
        sets=(WorkoutSet(Stroke.FREESTYLE, 1500, 1680),),
    )

    assert workout.is_total_mode is True


def test_workout_with_many_sets_is_not_total_mode():
    workout = Workout(
        workout_date=date(2026, 12, 1),
        pool=PoolLength(25),
        effort=Effort.MODERATE,
        sets=(
            WorkoutSet(Stroke.FREESTYLE, 400),
            WorkoutSet(Stroke.BACKSTROKE, 200),
        ),
    )

    assert workout.is_total_mode is False
