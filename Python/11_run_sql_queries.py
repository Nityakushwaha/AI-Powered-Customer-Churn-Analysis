
import sqlite3

# Connect to customer churn database
conn = sqlite3.connect("Database/customer_churn.db")
cursor = conn.cursor()

print("\n========== CUSTOMER CHURN SQL ANALYSIS ==========")

# Query 1: Total Customers
print("\n1. Total Customers")

cursor.execute("""
SELECT COUNT(*)
FROM customers;
""")

print(cursor.fetchone()[0])


# Query 2: Churn Distribution
print("\n2. Churn Distribution")

cursor.execute("""
SELECT Churn, COUNT(*)
FROM customers
GROUP BY Churn;
""")

for row in cursor.fetchall():
    print(row)


# Query 3: Overall Churn Rate
print("\n3. Overall Churn Rate")

cursor.execute("""
SELECT ROUND(
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
    * 100.0 / COUNT(*), 2
)
FROM customers;
""")

print(cursor.fetchone()[0], "%")


# Query 4: Contract-wise Churn
print("\n4. Contract-wise Churn")

cursor.execute("""
SELECT
    Contract,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Churn_Rate
FROM customers
GROUP BY Contract
ORDER BY Churn_Rate DESC;
""")

for row in cursor.fetchall():
    print(row)

conn.close()

print("\nSQL Analysis Completed Successfully!")
