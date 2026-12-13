VALID_WORKOUT = {
    "workout_date": "2026-12-01",
    "pool_length_in_meters": 25,
    "effort": "moderate",
    "sets": [
        {
            "stroke": "freestyle",
            "distance_in_meters": 400,
            "duration_in_seconds": 420,
        },
        {"stroke": "backstroke", "distance_in_meters": 200},
    ],
}


def test_health_answers_ok(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_create_workout_answers_201_with_the_stored_workout(client):
    response = client.post("/workouts", json=VALID_WORKOUT)

    assert response.status_code == 201
    body = response.get_json()
    assert body["workout_id"] == 1
    assert body["total_distance_in_meters"] == 600
    assert body["pace_seconds_per_100_meters"] == 105.0
    assert body["is_pace_estimated"] is False


def test_create_workout_in_the_future_answers_400(client):
    workout = {**VALID_WORKOUT, "workout_date": "2026-12-07"}

    response = client.post("/workouts", json=workout)

    assert response.status_code == 400


def test_create_workout_with_zero_distance_answers_400(client):
    workout = {
        **VALID_WORKOUT,
        "sets": [{"stroke": "freestyle", "distance_in_meters": 0}],
    }

    response = client.post("/workouts", json=workout)

    assert response.status_code == 400


def test_create_workout_with_unknown_stroke_answers_422(client):
    workout = {
        **VALID_WORKOUT,
        "sets": [{"stroke": "doggy", "distance_in_meters": 100}],
    }

    response = client.post("/workouts", json=workout)

    assert response.status_code == 422

def test_list_workouts_is_empty_at_first(client):
    response = client.get("/workouts")

    assert response.status_code == 200
    assert response.get_json() == []


def test_list_workouts_returns_every_stored_workout(client):
    client.post("/workouts", json=VALID_WORKOUT)
    client.post("/workouts", json=VALID_WORKOUT)

    response = client.get("/workouts")

    workout_ids = [workout["workout_id"] for workout in response.get_json()]
    assert workout_ids == [1, 2]


def test_get_workout_returns_the_workout(client):
    client.post("/workouts", json=VALID_WORKOUT)

    response = client.get("/workouts/1")

    assert response.status_code == 200
    assert response.get_json()["workout_id"] == 1


def test_get_unknown_workout_answers_404(client):
    response = client.get("/workouts/99")

    assert response.status_code == 404

def test_update_workout_changes_the_stored_workout(client):
    client.post("/workouts", json=VALID_WORKOUT)
    changed_workout = {**VALID_WORKOUT, "effort": "hard"}

    response = client.put("/workouts/1", json=changed_workout)

    assert response.status_code == 200
    assert client.get("/workouts/1").get_json()["effort"] == "hard"


def test_update_unknown_workout_answers_404(client):
    response = client.put("/workouts/99", json=VALID_WORKOUT)

    assert response.status_code == 404


def test_update_workout_into_the_future_answers_400(client):
    client.post("/workouts", json=VALID_WORKOUT)
    changed_workout = {**VALID_WORKOUT, "workout_date": "2026-12-07"}

    response = client.put("/workouts/1", json=changed_workout)

    assert response.status_code == 400


def test_delete_workout_answers_204_and_removes_it(client):
    client.post("/workouts", json=VALID_WORKOUT)

    response = client.delete("/workouts/1")

    assert response.status_code == 204
    assert client.get("/workouts/1").status_code == 404


def test_delete_unknown_workout_answers_404(client):
    response = client.delete("/workouts/99")

    assert response.status_code == 404

def test_api_allows_requests_from_other_origins(client):
    response = client.get("/health", headers={"Origin": "null"})

    assert response.headers["Access-Control-Allow-Origin"] == "null"


def test_api_answers_the_browser_preflight(client):
    response = client.options(
        "/workouts/1",
        headers={
            "Origin": "null",
            "Access-Control-Request-Method": "DELETE",
        },
    )

    assert response.status_code == 200
    assert "DELETE" in response.headers["Access-Control-Allow-Methods"]
