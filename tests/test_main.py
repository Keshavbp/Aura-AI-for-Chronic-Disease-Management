import pytest
from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200

def test_unauthorized_admin_access():
    response = client.get("/admin/patients")
    assert response.status_code == 401

def test_predict_risk_valid():
    dummy_data = {
        "HighBP": 0.0,
        "HighChol": 0.0,
        "CholCheck": 1.0,
        "BMI": 22.0,
        "Smoker": 0.0,
        "Stroke": 0.0,
        "HeartDiseaseorAttack": 0.0,
        "PhysActivity": 1.0,
        "Fruits": 1.0,
        "Veggies": 1.0,
        "HvyAlcoholConsump": 0.0,
        "AnyHealthcare": 1.0,
        "NoDocbcCost": 0.0,
        "GenHlth": 1.0,
        "MentHlth": 0.0,
        "PhysHlth": 0.0,
        "DiffWalk": 0.0,
        "Sex": 0.0,
        "Age": 5.0,
        "Education": 6.0,
        "Income": 8.0
    }
    response = client.post("/predict", json=dummy_data)
    assert response.status_code == 200
    data = response.json()
    assert "risk_score" in data
    assert "status" in data
