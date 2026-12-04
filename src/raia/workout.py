"""Treino de natação e as suas séries."""

from dataclasses import dataclass

from raia.enums import Stroke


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
