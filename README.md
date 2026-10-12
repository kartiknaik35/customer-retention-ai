# Customer Retention AI

**An end-to-end machine learning application for predicting customer churn, deployed as a REST API using FastAPI, Docker, and Render.**

[Live API](https://customer-retention-ai-teia.onrender.com) · [Interactive API Documentation](https://customer-retention-ai-teia.onrender.com/docs) · [Health Check](https://customer-retention-ai-teia.onrender.com/health) · [GitHub Repository](https://github.com/kartiknaik35/customer-retention-ai)

## Overview

Customer Retention AI predicts whether a telecommunications customer is likely to discontinue their service.

The project demonstrates an end-to-end machine learning workflow, from exploratory data analysis and model evaluation to API development, containerization, and cloud deployment.

The application accepts customer information as JSON and returns a churn prediction along with the model's estimated churn probability.

## Key Features

* Exploratory data analysis of customer churn patterns.
* Data preprocessing using scikit-learn transformers.
* Comparison of Logistic Regression, Decision Tree, and Random Forest models.
* Hyperparameter tuning using cross-validation and RandomizedSearchCV.
* A saved preprocessing and prediction pipeline.
* A FastAPI REST API with request validation.
* Docker-based application packaging.
* Cloud deployment on Render.
* API tests using pytest.

## Architecture

```mermaid
flowchart TD
    A[Telco Customer Churn Dataset] --> B[Data Cleaning and EDA]
    B --> C[Train/Test Split]
    C --> D[Preprocessing Pipeline]
    D --> E[Model Training and Cross-Validation]
    E --> F[Model Evaluation]
    F --> G[Saved ML Pipeline]
    G --> H[FastAPI Application]
    H --> I[Docker Container]
    I --> J[Render Deployment]
    J --> K[Customer JSON Request]
    K --> L[Churn Prediction API]
    L --> M[Prediction and Probability]
```

## Technology Stack

| Component            | Technology          |
| -------------------- | ------------------- |
| Programming language | Python              |
| Data analysis        | pandas, NumPy       |
| Visualization        | Matplotlib, Seaborn |
| Machine learning     | scikit-learn        |
| Model persistence    | joblib              |
| API framework        | FastAPI             |
| API server           | Uvicorn             |
| Testing              | pytest              |
| Containerization     | Docker              |
| Version control      | Git and GitHub      |
| Deployment           | Render              |

## Model Evaluation

The final model is a tuned Random Forest classifier selected using cross-validation with F1-score as the selection metric.

Evaluation was performed on a held-out test set that was not used for model selection.

| Metric          |        Test Result |
| --------------- | -----------------: |
| Accuracy        |              77.4% |
| Churn precision |              55.3% |
| Churn recall    |              77.5% |
| Churn F1-score  | Approximately 0.65 |
| ROC-AUC         |              0.855 |

### Interpreting the results

The model identifies approximately 78% of customers who actually churned in the held-out test set.

Its churn precision is approximately 55%, meaning that some customers predicted to churn will not actually churn.

This represents a trade-off between identifying more potential churners and generating false-positive predictions. The appropriate balance depends on how a business intends to use the predictions.

These results describe performance on the available dataset and do not guarantee equivalent performance on future customers.

## Live API

**Base URL:**
https://customer-retention-ai-teia.onrender.com

### Health Check

`GET /health`

Checks whether the API is responding.

Example response:

```json
{
  "status": "ok"
}
```

### Predict Customer Churn

`POST /predict`

Accepts customer attributes and returns a churn prediction.

Example request:

```json
{
  "gender": "Male",
  "SeniorCitizen": 0,
  "Partner": "No",
  "Dependents": "No",
  "tenure": 5,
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
  "MonthlyCharges": 85.5,
  "TotalCharges": 427.5
}
```

Example response from the deployed model:

```json
{
  "churn_prediction": 1,
  "churn_probability": 0.8722139835191344
}
```

A `churn_prediction` of `1` indicates a predicted churner; `0` indicates a predicted non-churner. The probability is the model's estimate, not a guarantee of future behavior.

Visit the [interactive API documentation](https://customer-retention-ai-teia.onrender.com/docs) to try the endpoints.

## Run Locally

### Prerequisites

* Python 3.13
* Git
* Docker Desktop (for containerized execution)

### Set Up the Python Environment

Clone the repository:

```bash
git clone https://github.com/kartiknaik35/customer-retention-ai.git
cd customer-retention-ai
```

Create and activate a virtual environment in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the development dependencies:

```powershell
python -m pip install -r requirements.txt
```

Start the API:

```powershell
python -m fastapi dev app/main.py
```

The local API is available at `http://127.0.0.1:8000`.

Interactive documentation is available at `http://127.0.0.1:8000/docs`.

### Run Tests

```powershell
python -m pytest
```

### Run with Docker

Build the image:

```powershell
docker build -t customer-retention-ai:latest .
```

Start the container:

```powershell
docker run --name customer-retention-api -d -p 127.0.0.1:8000:8000 -e PORT=8000 customer-retention-ai:latest
```

Check the health endpoint:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
```

To stop the container:

```powershell
docker stop customer-retention-api
```

## Repository Structure

```text
customer-retention-ai/
├── app/
│   └── main.py
├── models/
│   └── customer_churn_pipeline.joblib
├── notebooks/
│   └── 01_data_understanding.ipynb
├── tests/
│   └── test_api.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── requirements-runtime.txt
├── requirements.txt
└── README.md
```

## Limitations

* The model learns patterns from historical data and may not generalize perfectly to future customers.
* Churn predictions include both false positives and false negatives.
* Probability estimates are model outputs and should not be interpreted as guaranteed outcomes.
* The deployed demo API does not implement authentication or rate limiting.
* The free hosting instance can spin down after inactivity, which may delay the first request.

## Future Improvements

* Compare alternative probability thresholds and their business trade-offs.
* Add monitoring for prediction quality and data drift.
* Improve automated test coverage and continuous integration.
* Evaluate model calibration and feature explanations.
* Add authentication and rate limiting if the API is opened to broader use.

## Project Status

The model has been trained and evaluated, the prediction API has been tested, and the Dockerized application has been deployed to Render.

The project demonstrates a complete workflow from exploratory analysis to a publicly accessible machine learning inference API.
