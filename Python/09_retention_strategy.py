
import pandas as pd

# Load risk segmentation report
df = pd.read_csv("Reports/customer_churn_risk_segments.csv")

# Generate retention recommendations
def retention_strategy(row):

    if row["RiskLevel"] == "High Risk":
        return "Offer Discount + Personal Support"

    elif row["RiskLevel"] == "Medium Risk":
        return "Provide Loyalty Rewards"

    else:
        return "Maintain Regular Engagement"

df["RetentionStrategy"] = df.apply(
    retention_strategy, axis=1
)

# Display results
print("\n========== CUSTOMER RETENTION STRATEGY ==========")

print("\nStrategy Summary:")
print(df["RetentionStrategy"].value_counts())

print("\nSample Customer Recommendations:")
print(
    df[[
        "CustomerID",
        "ChurnProbability",
        "RiskLevel",
        "RetentionStrategy"
    ]].head(10)
)

# Save retention report
df.to_csv(
    "Reports/customer_retention_recommendations.csv",
    index=False
)

print("\nRetention recommendations saved successfully!")
