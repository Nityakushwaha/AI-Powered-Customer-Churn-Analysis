
import sqlite3

conn = sqlite3.connect("Database/customer_churn.db")
cursor = conn.cursor()

print("\n========== ADVANCED SQL ANALYSIS ==========")

# 1. Churn by Internet Service
print("\n1. Churn by Internet Service")

cursor.execute("""
SELECT
    InternetService,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS Churn_Rate
FROM customers
GROUP BY InternetService
ORDER BY Churn_Rate DESC;
""")

for row in cursor.fetchall():
    print(row)


# 2. Churn by Payment Method
print("\n2. Churn by Payment Method")

cursor.execute("""
SELECT
    PaymentMethod,
    COUNT(*) AS Total_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS Churn_Rate
FROM customers
GROUP BY PaymentMethod
ORDER BY Churn_Rate DESC;
""")

for row in cursor.fetchall():
    print(row)


# 3. Churn by Contract Type
print("\n3. Churn by Contract Type")

cursor.execute("""
SELECT
    Contract,
    COUNT(*) AS Total_Customers,
    ROUND(
        100.0 * SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS Churn_Rate
FROM customers
GROUP BY Contract
ORDER BY Churn_Rate DESC;
""")

for row in cursor.fetchall():
    print(row)


# 4. Average Monthly Charges by Churn
print("\n4. Average Monthly Charges")

cursor.execute("""
SELECT
    Churn,
    ROUND(AVG(MonthlyCharges), 2) AS Average_Monthly_Charges
FROM customers
GROUP BY Churn;
""")

for row in cursor.fetchall():
    print(row)

conn.close()

print("\nAdvanced SQL Analysis Completed!")
