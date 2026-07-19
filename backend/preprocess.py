import os
import pandas as pd

# ===========================
# Load Dataset
# ===========================

df = pd.read_csv("dataset/credit_risk_dataset.csv")

print("=" * 60)
print("First 5 Rows")
print("=" * 60)
print(df.head())

# ===========================
# Dataset Information
# ===========================

print("\n" + "=" * 60)
print("Dataset Information")
print("=" * 60)
print(df.info())

# ===========================
# Shape
# ===========================

print("\nDataset Shape:")
print(df.shape)

# ===========================
# Column Names
# ===========================

print("\nColumns:")
print(df.columns.tolist())

# ===========================
# Missing Values
# ===========================

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# ===========================
# Duplicate Records
# ===========================

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# ===========================
# Fill Missing Values
# ===========================

df["person_emp_length"] = df["person_emp_length"].fillna(
    df["person_emp_length"].median()
)

df["loan_int_rate"] = df["loan_int_rate"].fillna(
    df["loan_int_rate"].median()
)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# ===========================
# Target Variable Distribution
# ===========================

print("\nLoan Status Distribution:")
print(df["loan_status"].value_counts())

# ===========================
# Statistical Summary
# ===========================

print("\nStatistical Summary:")
print(df.describe())

# ===========================
# Save Clean Dataset
# ===========================

os.makedirs("dataset/processed", exist_ok=True)

df.to_csv(
    "dataset/processed/clean_credit_risk.csv",
    index=False
)

print("\nClean dataset saved successfully!")

print("\nLocation:")
print("dataset/processed/clean_credit_risk.csv")

print("\nPreprocessing Completed Successfully!")