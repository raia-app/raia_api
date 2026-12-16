from datetime import date, datetime

import pytest

from raia.enums import Effort, Stroke
from raia.pace import Pace
from raia.pool import PoolLength
from raia.workout import Workout, WorkoutSet


def make_workout(*sets):
    # Cria um treino de teste. Só as séries mudam entre os testes;
    # data, piscina e esforço ficam sempre iguais.
    return Workout(
        workout_date=date(2026, 12, 1),
        pool=PoolLength(25),
        effort=Effort.MODERATE,
        sets=sets,
    )


# Testes da série


def test_workout_set_keeps_stroke_distance_and_duration():
    workout_set = WorkoutSet(Stroke.FREESTYLE, 400, 420)

    assert workout_set.stroke == Stroke.FREESTYLE
    assert workout_set.distance_in_meters == 400
    assert workout_set.duration_in_seconds == 420


def test_workout_set_duration_is_optional():
    workout_set = WorkoutSet(Stroke.FREESTYLE, 400)

    assert workout_set.duration_in_seconds is None


def test_workout_set_with_zero_distance_is_rejected():
    with pytest.raises(ValueError):
        WorkoutSet(Stroke.FREESTYLE, 0)

@pytest.mark.parametrize("duration_in_seconds", [0, -300])
def test_workout_set_with_time_not_above_zero_is_rejected(
    duration_in_seconds,
):
    with pytest.raises(ValueError):
        WorkoutSet(Stroke.FREESTYLE, 400, duration_in_seconds)


# Testes do treino


def test_workout_total_distance_is_the_sum_of_its_sets():
    workout = make_workout(
        WorkoutSet(Stroke.FREESTYLE, 400),
        WorkoutSet(Stroke.BACKSTROKE, 200),
    )

    assert workout.total_distance_in_meters == 600


def test_workout_without_sets_is_rejected():
    with pytest.raises(ValueError):
        make_workout()


def test_workout_fits_pool_when_every_set_fits():
    workout = make_workout(
        WorkoutSet(Stroke.FREESTYLE, 400),
        WorkoutSet(Stroke.BACKSTROKE, 200),
    )

    assert workout.fits_pool is True


def test_workout_does_not_fit_pool_when_one_set_does_not_fit():
    workout = make_workout(
        WorkoutSet(Stroke.FREESTYLE, 400),
        WorkoutSet(Stroke.BACKSTROKE, 210),
    )

    assert workout.fits_pool is False


def test_workout_with_one_set_is_total_mode():
    workout = make_workout(WorkoutSet(Stroke.FREESTYLE, 1500, 1680))

    assert workout.is_total_mode is True


def test_workout_with_many_sets_is_not_total_mode():
    workout = make_workout(
        WorkoutSet(Stroke.FREESTYLE, 400),
        WorkoutSet(Stroke.BACKSTROKE, 200),
    )

    assert workout.is_total_mode is False

def test_workout_pace_uses_only_sets_with_time():
    workout = make_workout(
        WorkoutSet(Stroke.FREESTYLE, 400, 420),
        WorkoutSet(Stroke.BACKSTROKE, 200),
    )

    assert workout.pace == Pace(105.0)


def test_workout_without_any_time_has_no_pace():
    workout = make_workout(
        WorkoutSet(Stroke.FREESTYLE, 400),
        WorkoutSet(Stroke.BACKSTROKE, 200),
    )

    assert workout.pace is None

def test_pace_is_estimated_in_total_mode():
    workout = make_workout(WorkoutSet(Stroke.FREESTYLE, 1500, 1800))

    assert workout.is_pace_estimated is True


def test_pace_is_not_estimated_with_many_sets():
    workout = make_workout(
        WorkoutSet(Stroke.FREESTYLE, 400, 420),
        WorkoutSet(Stroke.BACKSTROKE, 200, 240),
    )

    assert workout.is_pace_estimated is False


def test_pace_is_not_estimated_when_there_is_no_pace():
    workout = make_workout(WorkoutSet(Stroke.FREESTYLE, 1500))

    assert workout.is_pace_estimated is False

def test_workout_date_with_time_is_rejected():
    with pytest.raises(TypeError):
        Workout(
            workout_date=datetime(2026, 12, 1, 7, 30),
            pool=PoolLength(25),
            effort=Effort.MODERATE,
            sets=(WorkoutSet(Stroke.FREESTYLE, 400),),
        )

def test_new_workout_has_no_id_yet():
    workout = make_workout(WorkoutSet(Stroke.FREESTYLE, 400))

    assert workout.workout_id is None
