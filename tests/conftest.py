import pytest

from raia.repository import InMemoryWorkoutRepository


@pytest.fixture(params=[InMemoryWorkoutRepository])
def repository(request):
    # Entrega a cada teste um repositório novo e vazio.
    return request.param()
