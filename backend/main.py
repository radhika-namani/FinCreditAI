from fastapi import FastAPI

app = FastAPI(
    title="FinCredit AI API",
    description="Credit Risk Prediction API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to FinCredit AI API",
        "status": "Running Successfully"
    }