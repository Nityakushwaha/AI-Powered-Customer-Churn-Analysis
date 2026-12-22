
import pandas as pd
import joblib

# Load trained model
model = joblib.load("Models/best_churn_model.joblib")

# Sample customer details
customer = {
    "gender": "Male",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "tenure": 5,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "Fiber optic",
    "OnlineSecurity": "No",
    "OnlineBackup": "No",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "Yes",
    "StreamingMovies": "Yes",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 95.50,
    "TotalCharges": 477.50
}

# Convert into DataFrame
customer_df = pd.DataFrame([customer])

# Predict churn
prediction = model.predict(customer_df)[0]
probability = model.predict_proba(customer_df)[0][1] * 100

print("\n========== CUSTOMER CHURN PREDICTION ==========")

print("\nCustomer Churn Probability:", round(probability, 2), "%")

if prediction == 1:
    print("Prediction: Customer may leave the company.")
    print("Risk Level: HIGH")
else:
    print("Prediction: Customer is likely to stay.")
    print("Risk Level: LOW")

print("\nPrediction completed successfully!")
