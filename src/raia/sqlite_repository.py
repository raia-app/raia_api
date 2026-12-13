"""Repositório de treinos guardados num banco SQLite."""

import sqlite3
from dataclasses import replace
from datetime import date

from raia.enums import Effort, Stroke
from raia.pool import PoolLength
from raia.repository import WorkoutNotFoundError
from raia.workout import Workout, WorkoutSet

SCHEMA = """
CREATE TABLE IF NOT EXISTS workouts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    workout_date TEXT NOT NULL,
    pool_length_in_meters INTEGER NOT NULL,
    effort TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS workout_sets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    workout_id INTEGER NOT NULL
        REFERENCES workouts (id) ON DELETE CASCADE,
    position INTEGER NOT NULL,
    stroke TEXT NOT NULL,
    distance_in_meters INTEGER NOT NULL,
    duration_in_seconds INTEGER
);
"""


class SqliteWorkoutRepository:
    """Guarda os treinos num banco SQLite."""

    def __init__(self, database_path=":memory:"):
        """Abre o banco e cria as tabelas, se ainda não existirem."""
        self._connection = sqlite3.connect(
            database_path, check_same_thread=False
        )
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.executescript(SCHEMA)

    def add(self, workout):
        """Guarda o treino e devolve uma cópia com o número dado a ele."""
        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO workouts"
                " (workout_date, pool_length_in_meters, effort)"
                " VALUES (?, ?, ?)",
                (
                    workout.workout_date.isoformat(),
                    workout.pool.meters,
                    workout.effort.value,
                ),
            )
            workout_id = cursor.lastrowid
            self._insert_sets(workout_id, workout.sets)
        return replace(workout, workout_id=workout_id)

    def _insert_sets(self, workout_id, sets):
        """Guarda as séries de um treino, na ordem em que vieram."""
        for position, workout_set in enumerate(sets, start=1):
            self._connection.execute(
                "INSERT INTO workout_sets"
                " (workout_id, position, stroke, distance_in_meters,"
                " duration_in_seconds)"
                " VALUES (?, ?, ?, ?, ?)",
                (
                    workout_id,
                    position,
                    workout_set.stroke.value,
                    workout_set.distance_in_meters,
                    workout_set.duration_in_seconds,
                ),
            )

    def get(self, workout_id):
        """Devolve o treino com esse número, ou None se não existir."""
        row = self._connection.execute(
            "SELECT id, workout_date, pool_length_in_meters, effort"
            " FROM workouts WHERE id = ?",
            (workout_id,),
        ).fetchone()
        if row is None:
            return None
        return self._build_workout(row)

    def list_all(self):
        """Devolve todos os treinos, na ordem em que foram guardados."""
        rows = self._connection.execute(
            "SELECT id, workout_date, pool_length_in_meters, effort"
            " FROM workouts ORDER BY id"
        ).fetchall()
        return [self._build_workout(row) for row in rows]

    def _build_workout(self, row):
        """Monta um treino a partir de uma linha e das suas séries."""
        workout_id, workout_date, pool_length_in_meters, effort = row
        set_rows = self._connection.execute(
            "SELECT stroke, distance_in_meters, duration_in_seconds"
            " FROM workout_sets WHERE workout_id = ? ORDER BY position",
            (workout_id,),
        ).fetchall()
        return Workout(
            workout_date=date.fromisoformat(workout_date),
            pool=PoolLength(pool_length_in_meters),
            effort=Effort(effort),
            sets=tuple(
                WorkoutSet(Stroke(stroke), distance, duration)
                for stroke, distance, duration in set_rows
            ),
            workout_id=workout_id,
        )

    def update(self, workout):
        """Troca o treino guardado pelo novo, mantendo o mesmo número."""
        with self._connection:
            cursor = self._connection.execute(
                "UPDATE workouts"
                " SET workout_date = ?, pool_length_in_meters = ?,"
                " effort = ?"
                " WHERE id = ?",
                (
                    workout.workout_date.isoformat(),
                    workout.pool.meters,
                    workout.effort.value,
                    workout.workout_id,
                ),
            )
            if cursor.rowcount == 0:
                raise WorkoutNotFoundError(workout.workout_id)
            self._connection.execute(
                "DELETE FROM workout_sets WHERE workout_id = ?",
                (workout.workout_id,),
            )
            self._insert_sets(workout.workout_id, workout.sets)

    def delete(self, workout_id):
        """Exclui o treino com esse número, e as séries dele junto."""
        with self._connection:
            cursor = self._connection.execute(
                "DELETE FROM workouts WHERE id = ?",
                (workout_id,),
            )
            if cursor.rowcount == 0:
                raise WorkoutNotFoundError(workout_id)

    def close(self):
        """Fecha a conexão com o banco."""
        self._connection.close()
