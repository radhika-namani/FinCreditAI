from pathlib import Path
import joblib
import pandas as pd

# Get project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model path
MODEL_PATH = BASE_DIR / "model" / "credit_model.pkl"

# Load trained model
model = joblib.load(MODEL_PATH)


def predict_loan(data):
    """
    Predict loan risk from input data.
    """

    input_df = pd.DataFrame([data])

    prediction = model.predict(input_df)

    return int(prediction[0])