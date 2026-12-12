"""API da Raia: as rotas HTTP que o front usa."""

from flask_openapi3 import Info, OpenAPI

from raia.clock import SystemClock
from raia.registration import check_not_in_future
from raia.schemas import WorkoutBody, to_json, to_workout
from raia.sqlite_repository import SqliteWorkoutRepository

INFO = Info(title="Raia API", version="0.1.0")
DATABASE_PATH = "raia.sqlite3"


def create_app(repository=None, clock=None):
    """Monta a aplicação com todas as rotas.

    Os testes entregam um repositório em memória e um relógio parado.
    Sem nada entregue, a aplicação usa o banco SQLite e o relógio do
    sistema.
    """
    if repository is None:
        repository = SqliteWorkoutRepository(DATABASE_PATH)
    if clock is None:
        clock = SystemClock()
    app = OpenAPI(__name__, info=INFO)

    @app.get("/health")
    def health():
        """Diz se a API está no ar."""
        return {"status": "ok"}

    @app.post("/workouts")
    def create_workout(body: WorkoutBody):
        """Registra um treino novo."""
        try:
            check_not_in_future(body.workout_date, clock)
            workout = to_workout(body)
        except ValueError as error:
            return {"message": str(error)}, 400
        stored_workout = repository.add(workout)
        return to_json(stored_workout), 201

    return app
