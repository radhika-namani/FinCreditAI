import os
import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load cleaned dataset
df = pd.read_csv("dataset/processed/clean_credit_risk.csv")

print("Before Encoding\n")
print(df.head())

# Columns to encode
categorical_columns = [
    "person_home_ownership",
    "loan_intent",
    "loan_grade",
    "cb_person_default_on_file"
]

# Dictionary to save encoders
label_encoders = {}

# Encode each categorical column
for column in categorical_columns:
    encoder = LabelEncoder()
    df[column] = encoder.fit_transform(df[column])

    label_encoders[column] = encoder

print("\nAfter Encoding\n")
print(df.head())

# Save encoded dataset
os.makedirs("dataset/final", exist_ok=True)

df.to_csv(
    "dataset/final/final_credit_risk.csv",
    index=False
)

print("\nFeature Engineering Completed Successfully!")
print("\nSaved at:")
print("dataset/final/final_credit_risk.csv")