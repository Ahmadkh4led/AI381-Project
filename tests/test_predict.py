
from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app

client = TestClient(app)

VALID_INPUT = {
    "studytime": 3,
    "failures": 0,
    "absences": 2,
    "Medu": 3,
    "Fedu": 3,
    "traveltime": 1,
    "goout": 2,
    "health": 4,
    "freetime": 3
}


def test_predict_valid():
    response = client.post("/predict", json=VALID_INPUT)
    assert response.status_code == 200
    assert "predicted_grade" in response.json()


def test_prediction_range():
    response = client.post("/predict", json=VALID_INPUT)
    grade = response.json()["predicted_grade"]
    assert 0 <= grade <= 20


def test_deterministic_prediction():
    first = client.post("/predict", json=VALID_INPUT)
    second = client.post("/predict", json=VALID_INPUT)
    assert first.json() == second.json()


def test_invalid_studytime():
    data = {**VALID_INPUT, "studytime": 10}
    assert client.post("/predict", json=data).status_code == 422


def test_negative_absences():
    data = {**VALID_INPUT, "absences": -1}
    assert client.post("/predict", json=data).status_code == 422


def test_invalid_failures():
    data = {**VALID_INPUT, "failures": 5}
    assert client.post("/predict", json=data).status_code == 422


def test_invalid_health():
    data = {**VALID_INPUT, "health": 6}
    assert client.post("/predict", json=data).status_code == 422


def test_missing_feature():
    data = VALID_INPUT.copy()
    del data["Medu"]
    assert client.post("/predict", json=data).status_code == 422


def test_empty_input():
    assert client.post("/predict", json={}).status_code == 422


# New input validation tests

def test_string_input():
    data = {**VALID_INPUT, "studytime": "3"}
    response = client.post("/predict", json=data)
    assert response.status_code == 422


def test_float_input():
    data = {**VALID_INPUT, "studytime": 3.5}
    response = client.post("/predict", json=data)
    assert response.status_code == 422


def test_extra_field():
    data = {**VALID_INPUT, "unknown_field": 10}
    response = client.post("/predict", json=data)
    assert response.status_code == 422


# Prediction error handling test

def test_prediction_failure(caplog):
    with caplog.at_level("ERROR"):
        with patch(
            "app.main.model.predict",
            side_effect=RuntimeError("Internal test error")
        ):
            response = client.post("/predict", json=VALID_INPUT)

    assert response.status_code == 500
    assert response.json() == {
        "detail": "Prediction failed. Please try again later."
    }
    assert "Internal test error" not in response.text
    assert "Prediction failed" in caplog.text
