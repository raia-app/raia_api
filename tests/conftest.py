from datetime import date

import pytest

from raia.api import create_app
from raia.clock import FixedClock
from raia.repository import InMemoryWorkoutRepository
from raia.sqlite_repository import SqliteWorkoutRepository


@pytest.fixture(params=[InMemoryWorkoutRepository, SqliteWorkoutRepository])
def repository(request):
    # Entrega a cada teste um repositório novo e vazio, e o fecha
    # depois que o teste termina. Os testes que pedem "repository"
    # rodam uma vez para cada classe da lista params.
    new_repository = request.param()
    yield new_repository
    new_repository.close()


@pytest.fixture
def client():
    # Um cliente de teste da API, com repositório em memória e
    # "hoje" parado em 06/12/2026.
    app = create_app(
        repository=InMemoryWorkoutRepository(),
        clock=FixedClock(date(2026, 12, 6)),
    )
    return app.test_client()
