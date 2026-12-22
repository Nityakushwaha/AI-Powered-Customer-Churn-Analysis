
import pandas as pd
import sqlite3

# Load cleaned customer churn dataset
df = pd.read_csv("Dataset/cleaned_customer_churn.csv")

# Connect to SQLite database
conn = sqlite3.connect("Database/customer_churn.db")

# Import data into customers table
df.to_sql(
    "customers",
    conn,
    if_exists="replace",
    index=False
)

# Verify imported records
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM customers")
total_customers = cursor.fetchone()[0]

print("\n========== SQLITE DATA IMPORT ==========")
print("Total Customers Imported:", total_customers)

cursor.execute("SELECT * FROM customers LIMIT 5")

print("\nSample Customer Records:")
for row in cursor.fetchall():
    print(row)

conn.close()

print("\nData imported successfully!")
