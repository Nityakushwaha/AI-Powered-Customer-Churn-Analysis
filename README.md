# AI-Powered Customer Churn & Retention Analysis

## Project Overview
This project uses Python, Machine Learning, SQL, and Streamlit to analyze customer churn, identify high-risk customers, and support customer retention decisions.

## Business Problem
Customer churn reduces business revenue. This project analyzes customer behavior and predicts which customers are more likely to leave a telecom service.

## Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- Logistic Regression
- Random Forest
- SQL and SQLite
- Streamlit
- Plotly
- Matplotlib and Seaborn

## Dataset
IBM Telco Customer Churn Dataset:
- 7,043 customer records
- 21 original columns
- Target variable: Churn

## Project Features
1. Data inspection and cleaning
2. Exploratory Data Analysis (EDA)
3. Business insights and churn analysis
4. Machine Learning model training
5. Customer churn probability prediction
6. Customer risk segmentation
7. Retention recommendations
8. SQL-based analysis
9. Interactive Streamlit dashboard
10. Downloadable reports

## Machine Learning Results

| Metric | Logistic Regression | Random Forest |
|---|---:|---:|
| Accuracy | 73.81% | 77.93% |
| Precision | 50.43% | 57.63% |
| Recall | 78.34% | 63.64% |
| F1 Score | 61.36% | 60.48% |
| ROC AUC | 84.16% | 83.40% |

Logistic Regression was selected as the best model based on ROC AUC.

## Key Business Insights
- Overall customer churn rate: 26.54%.
- Month-to-month contract customers have a higher churn rate.
- Customers with shorter tenure are more likely to churn.
- Customers who churn have higher average monthly charges.

## How to Run the Project

Install dependencies:

```bash
pip install pandas numpy scikit-learn matplotlib seaborn plotly streamlit joblib
```

Run the dashboard from the project root:

```bash
python -m streamlit run Python/14_churn_dashboard.py
```

## Project Structure

```text
AI_Customer_Churn_Analysis/
├── Dataset/
├── Python/
├── SQL/
├── PowerBI/
├── Models/
├── Reports/
├── Database/
├── Documentation/
└── README.md
```

## Disclaimer
This project is developed for educational and portfolio purposes. Model predictions are estimates and should not be treated as guaranteed customer behavior.
