
import pandas as pd
import joblib

# Load cleaned dataset and trained model
df = pd.read_csv("Dataset/cleaned_customer_churn.csv")
model = joblib.load("Models/best_churn_model.joblib")

# Prepare customer features
X = df.drop(columns=["Churn", "customerID"])

# Predict churn probability
probabilities = model.predict_proba(X)[:, 1] * 100

# Create result DataFrame
results = pd.DataFrame()

results["CustomerID"] = df["customerID"]
results["ActualChurn"] = df["Churn"]
results["ChurnProbability"] = probabilities.round(2)

# Assign risk categories
def assign_risk(probability):
    if probability >= 70:
        return "High Risk"
    elif probability >= 40:
        return "Medium Risk"
    else:
        return "Low Risk"

results["RiskLevel"] = results["ChurnProbability"].apply(assign_risk)

# Count customers in each category
print("\n========== CUSTOMER RISK SEGMENTATION ==========")

print("\nRisk Category Summary:")
print(results["RiskLevel"].value_counts())

print("\nAverage Churn Probability:")
print(results.groupby("RiskLevel")["ChurnProbability"].mean().round(2))

# Save report
results.to_csv(
    "Reports/customer_churn_risk_segments.csv",
    index=False
)

print("\nRisk segmentation report saved successfully!")
