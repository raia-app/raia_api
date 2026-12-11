from dataclasses import replace
from datetime import date

import pytest

from raia.enums import Effort, Stroke
from raia.pool import PoolLength
from raia.repository import InMemoryWorkoutRepository, WorkoutNotFoundError
from raia.workout import Workout, WorkoutSet


def make_workout():
    # Um treino qualquer, só para ter o que guardar.
    return Workout(
        workout_date=date(2026, 12, 1),
        pool=PoolLength(25),
        effort=Effort.MODERATE,
        sets=(WorkoutSet(Stroke.FREESTYLE, 400),),
    )


def test_add_gives_the_workout_an_id():
    repository = InMemoryWorkoutRepository()

    stored_workout = repository.add(make_workout())

    assert stored_workout.workout_id == 1


def test_each_workout_gets_a_new_id():
    repository = InMemoryWorkoutRepository()

    first = repository.add(make_workout())
    second = repository.add(make_workout())

    assert first.workout_id == 1
    assert second.workout_id == 2


def test_add_does_not_change_the_original_workout():
    repository = InMemoryWorkoutRepository()
    workout = make_workout()

    repository.add(workout)

    assert workout.workout_id is None


def test_get_returns_the_stored_workout():
    repository = InMemoryWorkoutRepository()
    stored_workout = repository.add(make_workout())

    assert repository.get(stored_workout.workout_id) == stored_workout


def test_get_returns_none_for_an_unknown_id():
    repository = InMemoryWorkoutRepository()

    assert repository.get(99) is None

def test_list_all_is_empty_at_first():
    repository = InMemoryWorkoutRepository()

    assert repository.list_all() == []


def test_list_all_returns_workouts_in_the_order_they_were_added():
    repository = InMemoryWorkoutRepository()
    first = repository.add(make_workout())
    second = repository.add(make_workout())

    assert repository.list_all() == [first, second]

def test_update_replaces_the_stored_workout():
    repository = InMemoryWorkoutRepository()
    stored_workout = repository.add(make_workout())
    changed_workout = replace(stored_workout, effort=Effort.HARD)

    repository.update(changed_workout)

    assert repository.list_all() == [changed_workout]


def test_update_of_an_unknown_workout_is_rejected():
    repository = InMemoryWorkoutRepository()
    unknown_workout = replace(make_workout(), workout_id=99)

    with pytest.raises(WorkoutNotFoundError):
        repository.update(unknown_workout)
