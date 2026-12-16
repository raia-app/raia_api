"""Treino de natação e as suas séries."""

from dataclasses import dataclass
from datetime import date, datetime

from raia.enums import Effort, Stroke
from raia.pace import Pace
from raia.pool import PoolLength


@dataclass(frozen=True)
class WorkoutSet:
    """Uma série do treino: estilo, distância e, se houver, o tempo."""

    stroke: Stroke
    distance_in_meters: int
    duration_in_seconds: int | None = None

    def __post_init__(self):
        """Recusa séries com uma distância ou um tempo que não existem."""
        if self.distance_in_meters <= 0:
            raise ValueError(
                "A distância da série precisa ser maior que zero."
            )
        if (
            self.duration_in_seconds is not None
            and self.duration_in_seconds <= 0
        ):
            raise ValueError("O tempo da série precisa ser maior que zero.")

@dataclass(frozen=True)
class Workout:
    """Um treino: o dia, a piscina, o esforço e as séries nadadas."""

    workout_date: date
    pool: PoolLength
    effort: Effort
    sets: tuple[WorkoutSet, ...]
    workout_id: int | None = None

    def __post_init__(self):
        """Recusa treinos sem nenhuma série."""
        if isinstance(self.workout_date, datetime):
            raise TypeError("A data do treino não pode ter hora.")

        if not self.sets:
            raise ValueError("O treino precisa de pelo menos uma série.")

    @property
    def total_distance_in_meters(self):
        """Devolve a soma das distâncias de todas as séries."""
        return sum(
            workout_set.distance_in_meters for workout_set in self.sets
        )

    @property
    def fits_pool(self):
        """Diz se todas as séries fecham com o tamanho da piscina."""
        return all(
            self.pool.fits(workout_set.distance_in_meters)
            for workout_set in self.sets
        )

    @property
    def is_total_mode(self):
        """Diz se o treino foi registrado no modo total (uma série só)."""
        return len(self.sets) == 1

    @property
    def pace(self):
        """Devolve o ritmo do treino, usando só as séries com tempo.

        Se nenhuma série tem tempo, o treino não tem ritmo: devolve None.
        """
        timed_sets = [
            workout_set
            for workout_set in self.sets
            if workout_set.duration_in_seconds is not None
        ]
        if not timed_sets:
            return None
        return Pace.from_swim(
            sum(workout_set.duration_in_seconds for workout_set in timed_sets),
            sum(workout_set.distance_in_meters for workout_set in timed_sets),
        )

    @property
    def is_pace_estimated(self):
        """Diz se o ritmo é só uma estimativa.

        No modo total, o tempo inclui os descansos, então o ritmo
        calculado é aproximado.
        """
        return self.is_total_mode and self.pace is not None
