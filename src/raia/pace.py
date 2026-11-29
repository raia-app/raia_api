"""Ritmo de nado."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Pace:
    """O ritmo de nado, em segundos a cada 100 metros."""

    seconds_per_100_meters: float

    @classmethod
    def from_swim(cls, duration_in_seconds, distance_in_meters):
        """Calcula o ritmo a partir do tempo e da distância nadados."""
        if distance_in_meters <= 0:
            raise ValueError("A distância precisa ser maior que zero.")
        return cls(duration_in_seconds / distance_in_meters * 100)

    @property
    def minutes_and_seconds(self):
        """Devolve o ritmo como um par (minutos, segundos)."""
        total_seconds = round(self.seconds_per_100_meters)
        return (total_seconds // 60, total_seconds % 60)
