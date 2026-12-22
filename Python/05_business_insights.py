
import pandas as pd

df = pd.read_csv("Dataset/cleaned_customer_churn.csv")

print("\n========== CUSTOMER CHURN BUSINESS INSIGHTS ==========")

# 1. Overall churn rate
churn_rate = (df["Churn"] == "Yes").mean() * 100
print(f"\nOverall Churn Rate: {churn_rate:.2f}%")

# 2. Contract-wise churn
print("\n--- Churn by Contract ---")
contract = df.groupby("Contract")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)
print(contract.round(2))

# 3. Internet service-wise churn
print("\n--- Churn by Internet Service ---")
internet = df.groupby("InternetService")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)
print(internet.round(2))

# 4. Payment method-wise churn
print("\n--- Churn by Payment Method ---")
payment = df.groupby("PaymentMethod")["Churn"].apply(
    lambda x: (x == "Yes").mean() * 100
)
print(payment.round(2))

# 5. Average monthly charges
print("\n--- Average Monthly Charges ---")
print(df.groupby("Churn")["MonthlyCharges"].mean().round(2))

# 6. Average tenure
print("\n--- Average Customer Tenure ---")
print(df.groupby("Churn")["tenure"].mean().round(2))

# Save reports
contract.to_csv("Reports/contract_churn_insights.csv")
internet.to_csv("Reports/internet_churn_insights.csv")
payment.to_csv("Reports/payment_churn_insights.csv")

print("\nAll business insight reports saved successfully!")
