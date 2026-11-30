from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_predict_pass():
    response = client.post("/predict", json={
        "studytime": 3,
        "failures": 0,
        "absences": 2,
        "G1": 15,
        "G2": 16
    })

    assert response.status_code == 200
    assert response.json()["prediction"] == 1
    assert response.json()["result"] == "Pass"


def test_predict_fail():
    response = client.post("/predict", json={
        "studytime": 1,
        "failures": 3,
        "absences": 20,
        "G1": 5,
        "G2": 6
    })

    assert response.status_code == 200
    assert response.json()["prediction"] == 0
    assert response.json()["result"] == "Fail"


def test_invalid_input():
    response = client.post("/predict", json={
        "studytime": 10,
        "failures": 0,
        "absences": 2,
        "G1": 15,
        "G2": 16
    })

    assert response.status_code == 422
