from pathlib import Path
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal

app=FastAPI(
    title="Customer retention AI",
    description="API for predicting customer churn",
    version="1.0.0"
)

PROJECT_ROOT=Path(__file__).resolve().parents[1]
MODEL_PATH=PROJECT_ROOT/"models"/"customer_churn_pipeline.joblib"
model_pipeline=joblib.load(MODEL_PATH)

class CustomerData(BaseModel):
    gender: Literal["Female", "Male"]
    SeniorCitizen: Literal[0, 1]
    Partner: Literal["Yes", "No"]
    Dependents: Literal["Yes", "No"]
    tenure: int = Field(ge=0, le=72)

    PhoneService: Literal["Yes", "No"]
    MultipleLines: Literal["Yes", "No", "No phone service"]

    InternetService: Literal["DSL", "Fiber optic", "No"]

    OnlineSecurity: Literal[
        "Yes",
        "No",
        "No internet service"
    ]

    OnlineBackup: Literal[
        "Yes",
        "No",
        "No internet service"
    ]

    DeviceProtection: Literal[
        "Yes",
        "No",
        "No internet service"
    ]

    TechSupport: Literal[
        "Yes",
        "No",
        "No internet service"
    ]

    StreamingTV: Literal[
        "Yes",
        "No",
        "No internet service"
    ]

    StreamingMovies: Literal[
        "Yes",
        "No",
        "No internet service"
    ]

    Contract: Literal[
        "Month-to-month",
        "One year",
        "Two year"
    ]

    PaperlessBilling: Literal["Yes", "No"]

    PaymentMethod: Literal[
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]

    MonthlyCharges: float=Field(ge=0)
    TotalCharges: float=Field(ge=0)

class PredictionResponse(BaseModel):
    churn_prediction: int
    churn_probability: float

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/predict",response_model=PredictionResponse)
def predict(customer:CustomerData):
    customer_dict=customer.model_dump()
    input_data=pd.DataFrame([customer_dict])
    prediction=model_pipeline.predict(input_data)[0]
    probability=model_pipeline.predict_proba(input_data)[0,1]
    return {
        "churn_prediction":int(prediction),
        "churn_probability":float(probability)
    }