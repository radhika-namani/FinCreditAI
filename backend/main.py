from fastapi import FastAPI
from pydantic import BaseModel

from backend.predict import predict_loan
from backend.mappings import (
    HOME_OWNERSHIP,
    LOAN_INTENT,
    LOAN_GRADE,
    DEFAULT_HISTORY
)

app = FastAPI(
    title="FinCredit AI API",
    version="1.0"
)


# -------------------------
# Request Schema
# -------------------------

class LoanRequest(BaseModel):

    person_age: int
    person_income: float

    # Accept text instead of numbers
    person_home_ownership: str

    person_emp_length: float

    loan_intent: str

    loan_grade: str

    loan_amnt: float

    loan_int_rate: float

    loan_percent_income: float

    cb_person_default_on_file: str

    cb_person_cred_hist_length: int


# -------------------------
# Home Endpoint
# -------------------------

@app.get("/")
def home():
    return {
        "message": "FinCredit AI API Running Successfully"
    }


# -------------------------
# Prediction Endpoint
# -------------------------

@app.post("/predict")
def predict(request: LoanRequest):

    # Convert request to dictionary
    data = request.model_dump()

    # Convert text values into encoded numbers
    data["person_home_ownership"] = HOME_OWNERSHIP[
        data["person_home_ownership"].upper()
    ]

    data["loan_intent"] = LOAN_INTENT[
        data["loan_intent"].upper()
    ]

    data["loan_grade"] = LOAN_GRADE[
        data["loan_grade"].upper()
    ]

    data["cb_person_default_on_file"] = DEFAULT_HISTORY[
        data["cb_person_default_on_file"].upper()
    ]

    # Make prediction
    prediction = predict_loan(data)

    # Convert prediction into readable text
    if prediction == 1:
        risk = "High Risk"
        recommendation = "Loan Approval Not Recommended"
    else:
        risk = "Low Risk"
        recommendation = "Loan Can Be Approved"

    return {
        "prediction": prediction,
        "risk_category": risk,
        "recommendation": recommendation
    }