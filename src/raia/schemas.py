"""Formatos dos dados que entram e saem da API."""

from datetime import date

from pydantic import BaseModel

from raia.enums import Effort, Stroke
from raia.pool import PoolLength
from raia.workout import Workout, WorkoutSet


class WorkoutSetBody(BaseModel):
    """Uma série, como chega no pedido."""

    stroke: Stroke
    distance_in_meters: int
    duration_in_seconds: int | None = None


class WorkoutBody(BaseModel):
    """Um treino, como chega no pedido."""

    workout_date: date
    pool_length_in_meters: int
    effort: Effort
    sets: list[WorkoutSetBody]


def to_workout(body, workout_id=None):
    """Transforma o pedido num treino do domínio."""
    return Workout(
        workout_date=body.workout_date,
        pool=PoolLength(body.pool_length_in_meters),
        effort=body.effort,
        sets=tuple(
            WorkoutSet(
                workout_set.stroke,
                workout_set.distance_in_meters,
                workout_set.duration_in_seconds,
            )
            for workout_set in body.sets
        ),
        workout_id=workout_id,
    )


def to_json(workout):
    """Transforma um treino num dicionário pronto para virar JSON."""
    pace = workout.pace
    return {
        "workout_id": workout.workout_id,
        "workout_date": workout.workout_date.isoformat(),
        "pool_length_in_meters": workout.pool.meters,
        "effort": workout.effort.value,
        "sets": [
            {
                "stroke": workout_set.stroke.value,
                "distance_in_meters": workout_set.distance_in_meters,
                "duration_in_seconds": workout_set.duration_in_seconds,
            }
            for workout_set in workout.sets
        ],
        "total_distance_in_meters": workout.total_distance_in_meters,
        "fits_pool": workout.fits_pool,
        "pace_seconds_per_100_meters": (
            None if pace is None else pace.seconds_per_100_meters
        ),
        "is_pace_estimated": workout.is_pace_estimated,
    }


class WorkoutPath(BaseModel):
    """O número do treino, como chega no caminho do pedido."""

    workout_id: int

class WorkoutSetResponse(BaseModel):
    """Uma série, como sai na resposta."""

    stroke: Stroke
    distance_in_meters: int
    duration_in_seconds: int | None


class WorkoutResponse(BaseModel):
    """Um treino, como sai na resposta, com os valores calculados."""

    workout_id: int
    workout_date: date
    pool_length_in_meters: int
    effort: Effort
    sets: list[WorkoutSetResponse]
    total_distance_in_meters: int
    fits_pool: bool
    pace_seconds_per_100_meters: float | None
    is_pace_estimated: bool


class WorkoutListResponse(BaseModel):
    """A lista de treinos, dentro de um envelope."""

    workouts: list[WorkoutResponse]


class MessageResponse(BaseModel):
    """Uma mensagem de erro."""

    message: str
