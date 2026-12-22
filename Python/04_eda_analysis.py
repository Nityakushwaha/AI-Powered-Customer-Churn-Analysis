
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("Dataset/cleaned_customer_churn.csv")

# Create EDA output folder
import os
os.makedirs("Reports/EDA_Charts", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Churn Distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Churn")
plt.title("Customer Churn Distribution")
plt.savefig("Reports/EDA_Charts/churn_distribution.png")
plt.show()

# 2. Churn by Contract
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Contract", hue="Churn")
plt.title("Customer Churn by Contract Type")
plt.savefig("Reports/EDA_Charts/churn_by_contract.png")
plt.show()

# 3. Churn by Internet Service
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="InternetService", hue="Churn")
plt.title("Customer Churn by Internet Service")
plt.savefig("Reports/EDA_Charts/churn_by_internet.png")
plt.show()

# 4. Monthly Charges Analysis
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="MonthlyCharges")
plt.title("Monthly Charges vs Customer Churn")
plt.savefig("Reports/EDA_Charts/monthly_charges.png")
plt.show()

# 5. Tenure Analysis
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="tenure")
plt.title("Customer Tenure vs Churn")
plt.savefig("Reports/EDA_Charts/tenure_analysis.png")
plt.show()

print("EDA Analysis Completed!")
print("Charts saved in Reports/EDA_Charts")
