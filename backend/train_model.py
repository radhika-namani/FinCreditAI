import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ============================
# Load Dataset
# ============================

df = pd.read_csv("dataset/final/final_credit_risk.csv")

print("Dataset Loaded Successfully")
print(df.shape)

# ============================
# Features and Target
# ============================

X = df.drop("loan_status", axis=1)
y = df["loan_status"]

# ============================
# Train Test Split
# ============================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Samples :", X_train.shape[0])
print("Testing Samples  :", X_test.shape[0])

# ============================
# Models
# ============================

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
}

best_model = None
best_accuracy = 0

# ============================
# Train Models
# ============================

for name, model in models.items():

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    model.fit(X_train, y_train)

    prediction = model.predict(X_test)

    accuracy = accuracy_score(y_test, prediction)

    print("Accuracy :", round(accuracy * 100, 2), "%")

    print("\nConfusion Matrix")
    print(confusion_matrix(y_test, prediction))

    print("\nClassification Report")
    print(classification_report(y_test, prediction))

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model

# ============================
# Save Best Model
# ============================

os.makedirs("model", exist_ok=True)

joblib.dump(best_model, "model/credit_model.pkl")

print("\nBest Model Saved Successfully")

print("Accuracy :", round(best_accuracy * 100, 2), "%")