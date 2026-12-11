import pytest

from raia.repository import InMemoryWorkoutRepository
from raia.sqlite_repository import SqliteWorkoutRepository


@pytest.fixture(params=[InMemoryWorkoutRepository, SqliteWorkoutRepository])
def repository(request):
    # Entrega a cada teste um repositório novo e vazio.
    return request.param()
