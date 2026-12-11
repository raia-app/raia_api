"""Repositórios: onde os treinos são guardados."""

from dataclasses import replace


class WorkoutNotFoundError(Exception):
    """Não existe treino guardado com esse número."""


class InMemoryWorkoutRepository:
    """Guarda os treinos num dicionário, na memória.

    Serve para os testes: é rápido e começa vazio a cada teste.
    """

    def __init__(self):
        """Começa sem nenhum treino guardado."""
        self._workouts = {}
        self._next_id = 1

    def add(self, workout):
        """Guarda o treino e devolve uma cópia com o número dado a ele."""
        stored_workout = replace(workout, workout_id=self._next_id)
        self._workouts[stored_workout.workout_id] = stored_workout
        self._next_id += 1
        return stored_workout

    def get(self, workout_id):
        """Devolve o treino com esse número, ou None se não existir."""
        return self._workouts.get(workout_id)

    def list_all(self):
        """Devolve todos os treinos, na ordem em que foram guardados."""
        return list(self._workouts.values())

    def update(self, workout):
        """Troca o treino guardado pelo novo, mantendo o mesmo número."""
        if workout.workout_id not in self._workouts:
            raise WorkoutNotFoundError(workout.workout_id)
        self._workouts[workout.workout_id] = workout
