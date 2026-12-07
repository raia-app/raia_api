"""Regras que dependem do momento em que o treino é registrado."""

from datetime import date

from raia.clock import Clock


def check_not_in_future(workout_date: date, clock: Clock):
    """Recusa treino com data depois de hoje.

    O relógio vem de fora: nos testes, um relógio parado; no app,
    o relógio do sistema.
    """
    if workout_date > clock.today():
        raise ValueError("Não dá para registrar treino em data futura.")
