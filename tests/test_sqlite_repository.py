from concurrent.futures import ThreadPoolExecutor

from raia.sqlite_repository import SqliteWorkoutRepository


def test_repository_can_be_used_from_another_thread():
    repository = SqliteWorkoutRepository()

    with ThreadPoolExecutor() as executor:
        workouts = executor.submit(repository.list_all).result()

    assert workouts == []
    repository.close()
