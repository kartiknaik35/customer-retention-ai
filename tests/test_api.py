from fastapi.testclient import TestClient
from app.main import app

client=TestClient(app)

def test_health():
    response=client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status":"ok"}

def test_predict():
    customer = {
        "gender": "Male",
        "SeniorCitizen": 0,
        "Partner": "No",
        "Dependents": "No",
        "tenure": 12,
        "PhoneService": "Yes",
        "MultipleLines": "No",
        "InternetService": "Fiber optic",
        "OnlineSecurity": "No",
        "OnlineBackup": "No",
        "DeviceProtection": "No",
        "TechSupport": "No",
        "StreamingTV": "Yes",
        "StreamingMovies": "Yes",
        "Contract": "Month-to-month",
        "PaperlessBilling": "Yes",
        "PaymentMethod": "Electronic check",
        "MonthlyCharges": 79.5,
        "TotalCharges": 954.0
    }

    response=client.post("/predict",json=customer)
    assert response.status_code==200
    result = response.json()
    assert "churn_prediction" in result
    assert "churn_probability" in result
    assert result["churn_prediction"] in [0,1]
    assert 0 <= result["churn_probability"] <= 1
