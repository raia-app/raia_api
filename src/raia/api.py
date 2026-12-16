"""API da Raia: as rotas HTTP que o front usa."""

from flask_cors import CORS
from flask_openapi3 import Info, OpenAPI, Tag

from raia.clock import SystemClock
from raia.registration import check_not_in_future
from raia.repository import WorkoutNotFoundError
from raia.schemas import (
    MessageResponse,
    WorkoutBody,
    WorkoutListResponse,
    WorkoutPath,
    WorkoutResponse,
    to_json,
    to_workout,
)
from raia.sqlite_repository import SqliteWorkoutRepository

INFO = Info(title="Raia API", version="0.1.1")
HEALTH_TAG = Tag(name="Saúde", description="Se a API está no ar.")
WORKOUT_TAG = Tag(
    name="Treinos",
    description="Registrar, listar, buscar, editar e excluir treinos.",
)
DATABASE_PATH = "raia.sqlite3"
NOT_FOUND_MESSAGE = "Treino não encontrado."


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
    CORS(app)
    register_error_handlers(app)
    register_routes(app, repository, clock)
    return app


def register_error_handlers(app):
    """Traduz os erros do domínio em respostas HTTP."""

    @app.errorhandler(ValueError)
    def answer_invalid_workout(error):
        """Responde 400 quando uma regra do domínio recusa o treino."""
        return {"message": str(error)}, 400

    @app.errorhandler(WorkoutNotFoundError)
    def answer_workout_not_found(error):
        """Responde 404 quando o treino não existe."""
        return {"message": NOT_FOUND_MESSAGE}, 404


def register_routes(app, repository, clock):
    """Registra a rota de saúde e as rotas dos treinos."""

    @app.get("/health", tags=[HEALTH_TAG])
    def health():
        """Diz se a API está no ar."""
        return {"status": "ok"}

    @app.post(
        "/workouts",
        tags=[WORKOUT_TAG],
        responses={201: WorkoutResponse, 400: MessageResponse},
    )
    def create_workout(body: WorkoutBody):
        """Registra um treino novo."""
        check_not_in_future(body.workout_date, clock)
        stored_workout = repository.add(to_workout(body))
        return to_json(stored_workout), 201

    @app.get(
        "/workouts",
        tags=[WORKOUT_TAG],
        responses={200: WorkoutListResponse},
    )
    def list_workouts():
        """Lista todos os treinos."""
        workouts = [to_json(workout) for workout in repository.list_all()]
        return {"workouts": workouts}

    @app.get(
        "/workouts/<int:workout_id>",
        tags=[WORKOUT_TAG],
        responses={200: WorkoutResponse, 404: MessageResponse},
    )
    def get_workout(path: WorkoutPath):
        """Busca um treino pelo número."""
        workout = repository.get(path.workout_id)
        if workout is None:
            raise WorkoutNotFoundError(path.workout_id)
        return to_json(workout)

    @app.put(
        "/workouts/<int:workout_id>",
        tags=[WORKOUT_TAG],
        responses={
            200: WorkoutResponse,
            400: MessageResponse,
            404: MessageResponse,
        },
    )
    def update_workout(path: WorkoutPath, body: WorkoutBody):
        """Edita um treino."""
        check_not_in_future(body.workout_date, clock)
        workout = to_workout(body, workout_id=path.workout_id)
        repository.update(workout)
        return to_json(workout)

    @app.delete(
        "/workouts/<int:workout_id>",
        tags=[WORKOUT_TAG],
        responses={204: None, 404: MessageResponse},
    )
    def delete_workout(path: WorkoutPath):
        """Exclui um treino."""
        repository.delete(path.workout_id)
        return "", 204
