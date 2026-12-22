
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
df = pd.read_csv("Dataset/cleaned_customer_churn.csv")
st.sidebar.title("Dashboard Filters")

# Contract Filter
contracts = st.sidebar.multiselect(
    "Select Contract",
    options=df["Contract"].unique(),
    default=df["Contract"].unique()
)

# Internet Service Filter
internet = st.sidebar.multiselect(
    "Select Internet Service",
    options=df["InternetService"].unique(),
    default=df["InternetService"].unique()
)

# Churn Filter
churn_status = st.sidebar.multiselect(
    "Select Churn Status",
    options=df["Churn"].unique(),
    default=df["Churn"].unique()
)

# Apply Filters
df = df[
    (df["Contract"].isin(contracts)) &
    (df["InternetService"].isin(internet)) &
    (df["Churn"].isin(churn_status))
]
# Dashboard title
st.title("AI-Powered Customer Churn & Retention Dashboard")
st.caption("Customer Analytics | Business Intelligence | ML Insights")

# KPI calculations
total = len(df)
churned = (df["Churn"] == "Yes").sum()
retained = (df["Churn"] == "No").sum()
churn_rate = churned / total * 100

# KPI cards
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Customers", f"{total:,}")
c2.metric("Churned Customers", f"{churned:,}")
c3.metric("Retained Customers", f"{retained:,}")
c4.metric("Churn Rate", f"{churn_rate:.2f}%")

st.divider()

# Contract analysis
st.subheader("Churn by Contract")

contract_data = (
    df.groupby("Contract")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Rate")
)

fig1 = px.bar(
    contract_data,
    x="Contract",
    y="Churn Rate",
    color="Contract",
    title="Contract-wise Churn Rate (%)"
)

st.plotly_chart(fig1, use_container_width=True)

# Internet analysis
st.subheader("Churn by Internet Service")

internet_data = (
    df.groupby("InternetService")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Rate")
)

fig2 = px.bar(
    internet_data,
    x="InternetService",
    y="Churn Rate",
    color="InternetService",
    title="Internet Service-wise Churn (%)"
)

st.plotly_chart(fig2, use_container_width=True)


st.divider()

st.subheader("🔮 AI Customer Churn Prediction")
st.write("Enter customer details to predict churn probability.")

with st.form("churn_prediction_form"):

    gender = st.selectbox("Gender", ["Male", "Female"])
    senior = st.selectbox("Senior Citizen", [0, 1])
    partner = st.selectbox("Partner", ["Yes", "No"])
    dependents = st.selectbox("Dependents", ["Yes", "No"])

    tenure = st.number_input(
        "Tenure (Months)", 0, 72, 12
    )

    phone = st.selectbox("Phone Service", ["Yes", "No"])
    multiple = st.selectbox(
        "Multiple Lines", ["Yes", "No", "No phone service"]
    )

    internet = st.selectbox(
        "Internet Service", ["DSL", "Fiber optic", "No"]
    )

    security = st.selectbox(
        "Online Security", ["Yes", "No", "No internet service"]
    )
    backup = st.selectbox(
        "Online Backup", ["Yes", "No", "No internet service"]
    )
    protection = st.selectbox(
        "Device Protection", ["Yes", "No", "No internet service"]
    )
    support = st.selectbox(
        "Tech Support", ["Yes", "No", "No internet service"]
    )
    tv = st.selectbox(
        "Streaming TV", ["Yes", "No", "No internet service"]
    )
    movies = st.selectbox(
        "Streaming Movies", ["Yes", "No", "No internet service"]
    )

    contract = st.selectbox(
        "Contract", ["Month-to-month", "One year", "Two year"]
    )

    paperless = st.selectbox("Paperless Billing", ["Yes", "No"])

    payment = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

    monthly = st.number_input(
        "Monthly Charges", min_value=0.0, value=70.0
    )

    total = st.number_input(
        "Total Charges", min_value=0.0, value=840.0
    )

    predict_button = st.form_submit_button("Predict Churn")

if predict_button:

    import joblib

    model = joblib.load("Models/best_churn_model.joblib")

    input_data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "tenure": tenure,
        "PhoneService": phone,
        "MultipleLines": multiple,
        "InternetService": internet,
        "OnlineSecurity": security,
        "OnlineBackup": backup,
        "DeviceProtection": protection,
        "TechSupport": support,
        "StreamingTV": tv,
        "StreamingMovies": movies,
        "Contract": contract,
        "PaperlessBilling": paperless,
        "PaymentMethod": payment,
        "MonthlyCharges": monthly,
        "TotalCharges": total
    }])

    probability = model.predict_proba(input_data)[0][1] * 100
    prediction = model.predict(input_data)[0]

    st.metric("Churn Probability", f"{probability:.2f}%")

    if prediction == 1:
        st.error("High Churn Alert: Customer may leave.")
    else:
        st.success("Customer is predicted to stay.")
        
st.divider()

st.subheader("🎯 Customer Retention Recommendations")

recommendation_file = "Reports/customer_retention_recommendations.csv"

try:
    retention_df = pd.read_csv(recommendation_file)

    st.dataframe(
        retention_df.head(20),
        use_container_width=True
    )

except FileNotFoundError:
    st.warning(
        "Retention recommendation CSV not found. "
        "Please run 09_retention_strategy.py first."
    )
# Risk segmentation file
risk_df = pd.read_csv(
    "Reports/customer_churn_risk_segments.csv"
)

risk_counts = risk_df.groupby("RiskLevel").size().reset_index(name="Customers")

# Bar chart
fig4 = px.bar(
    risk_counts,
    x="RiskLevel",
    y="Customers",
    color="RiskLevel",
    title="Customers by Risk Level",
    text="Customers"
)

st.plotly_chart(fig4, use_container_width=True)

# Risk summary
st.subheader("Risk Summary")

st.dataframe(risk_counts, use_container_width=True)
st.divider()

st.subheader("🔮 Customer Churn Prediction")

st.write("Enter customer details to estimate churn probability.")

tenure = st.number_input(
    "Customer Tenure (Months)",
    min_value=0,
    max_value=72,
    value=12
)

monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=70.0
)

total_charges = st.number_input(
    "Total Charges",
    min_value=0.0,
    value=840.0
)

if st.button("Predict Churn"):
    st.info("Prediction form ready. Next, we will connect the trained ML model.")
st.divider()

st.subheader("🤖 Machine Learning Model Performance")

try:
    model_df = pd.read_csv("Reports/model_comparison.csv")

    st.dataframe(
        model_df,
        use_container_width=True
    )

except FileNotFoundError:
    st.warning("Model comparison report not found.")
st.divider()

st.subheader("📥 Download Project Reports")

col1, col2 = st.columns(2)

with col1:
    customer_csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Customer Data",
        data=customer_csv,
        file_name="customer_churn_data.csv",
        mime="text/csv"
    )

with col2:
    try:
        risk_df = pd.read_csv(
            "Reports/customer_churn_risk_segments.csv"
        )

        risk_csv = risk_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Risk Report",
            data=risk_csv,
            file_name="customer_risk_report.csv",
            mime="text/csv"
        )

    except FileNotFoundError:
        st.warning("Risk report not found.")
st.divider()

st.subheader("💡 Key Business Insights")

# Contract Analysis
contract_churn = (
    df.groupby("Contract")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

highest_contract = contract_churn.idxmax()
highest_contract_rate = contract_churn.max()

# Tenure Analysis
avg_tenure_churned = df.loc[
    df["Churn"] == "Yes", "tenure"
].mean()

avg_tenure_retained = df.loc[
    df["Churn"] == "No", "tenure"
].mean()

# Monthly Charges
avg_monthly_churned = df.loc[
    df["Churn"] == "Yes", "MonthlyCharges"
].mean()

avg_monthly_retained = df.loc[
    df["Churn"] == "No", "MonthlyCharges"
].mean()

st.write(
    f"1. **Highest Churn Contract:** {highest_contract} "
    f"with {highest_contract_rate:.2f}% churn rate."
)

st.write(
    f"2. **Average Tenure:** Churned customers: "
    f"{avg_tenure_churned:.1f} months; retained customers: "
    f"{avg_tenure_retained:.1f} months."
)

st.write(
    f"3. **Monthly Charges:** Churned customers: "
    f"${avg_monthly_churned:.2f}; retained customers: "
    f"${avg_monthly_retained:.2f}."
)
        