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

def test_missing_field():
    response = client.post("/predict", json={
        "studytime": 3,
        "failures": 0,
        "absences": 2,
        "G1": 15
    })
    assert response.status_code == 422


def test_negative_absences():
    response = client.post("/predict", json={
        "studytime": 3,
        "failures": 0,
        "absences": -5,
        "G1": 15,
        "G2": 16
    })
    assert response.status_code == 422


def test_invalid_g1():
    response = client.post("/predict", json={
        "studytime": 3,
        "failures": 0,
        "absences": 2,
        "G1": 25,
        "G2": 16
    })
    assert response.status_code == 422


def test_invalid_g2():
    response = client.post("/predict", json={
        "studytime": 3,
        "failures": 0,
        "absences": 2,
        "G1": 15,
        "G2": -1
    })
    assert response.status_code == 422


def test_invalid_data_type():
    response = client.post("/predict", json={
        "studytime": "abc",
        "failures": 0,
        "absences": 2,
        "G1": 15,
        "G2": 16
    })
    assert response.status_code == 422


def test_empty_input():
    response = client.post("/predict", json={})
    assert response.status_code == 422
