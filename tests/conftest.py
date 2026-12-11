import pytest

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
