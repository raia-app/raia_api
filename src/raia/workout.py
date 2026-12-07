"""Treino de natação e as suas séries."""

from dataclasses import dataclass
from datetime import date

from raia.enums import Effort, Stroke
from raia.pool import PoolLength


@dataclass(frozen=True)
class WorkoutSet:
    """Uma série do treino: estilo, distância e, se houver, o tempo."""

    stroke: Stroke
    distance_in_meters: int
    duration_in_seconds: int | None = None

    def __post_init__(self):
        """Recusa séries com uma distância que não existe."""
        if self.distance_in_meters <= 0:
            raise ValueError(
                "A distância da série precisa ser maior que zero."
            )

@dataclass(frozen=True)
class Workout:
    """Um treino: o dia, a piscina, o esforço e as séries nadadas."""

    workout_date: date
    pool: PoolLength
    effort: Effort
    sets: tuple[WorkoutSet, ...]

    def __post_init__(self):
        """Recusa treinos sem nenhuma série."""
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
