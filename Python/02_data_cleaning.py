
import pandas as pd
import numpy as np

# Load original dataset
df = pd.read_csv("Dataset/WA_Fn-UseC_-Telco-Customer-Churn.csv")

print("Original Shape:", df.shape)

# 1. Remove extra spaces from column values
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# 2. Convert TotalCharges into numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

# 3. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 4. Handle missing TotalCharges
df["TotalCharges"] = df["TotalCharges"].fillna(0)

# 5. Remove duplicate records
df = df.drop_duplicates()

# 6. Check data types
print("\nUpdated Data Types:")
print(df.dtypes)

# 7. Save cleaned dataset
df.to_csv(
    "Dataset/cleaned_customer_churn.csv",
    index=False
)

print("\nCleaned Shape:", df.shape)
print("\nCleaned dataset saved successfully!")
