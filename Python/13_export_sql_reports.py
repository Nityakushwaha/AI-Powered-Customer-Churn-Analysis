
import sqlite3
import pandas as pd
import os

# Connect database
conn = sqlite3.connect("Database/customer_churn.db")

# Create Reports folder
os.makedirs("Reports/SQL_Reports", exist_ok=True)

# Query 1: Overall churn summary
query1 = """
SELECT
    Churn,
    COUNT(*) AS Total_Customers
FROM customers
GROUP BY Churn;
"""

df1 = pd.read_sql_query(query1, conn)
df1.to_csv("Reports/SQL_Reports/churn_summary.csv", index=False)


# Query 2: Contract-wise churn
query2 = """
SELECT
    Contract,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS Churn_Rate
FROM customers
GROUP BY Contract;
"""

df2 = pd.read_sql_query(query2, conn)
df2.to_csv("Reports/SQL_Reports/contract_churn.csv", index=False)


# Query 3: Internet service churn
query3 = """
SELECT
    InternetService,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS Churn_Rate
FROM customers
GROUP BY InternetService;
"""

df3 = pd.read_sql_query(query3, conn)
df3.to_csv("Reports/SQL_Reports/internet_churn.csv", index=False)

conn.close()

print("\n========== SQL REPORT EXPORT ==========")
print("Churn Summary:", len(df1), "rows")
print("Contract Analysis:", len(df2), "rows")
print("Internet Analysis:", len(df3), "rows")

print("\nAll SQL reports exported successfully!")
