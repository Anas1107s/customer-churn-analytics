# 🚨 End-to-End Customer Churn Analytics Dashboard

A production-grade, data-driven machine learning application that predicts customer attrition (churn) risk in real-time. Built using Python, Scikit-Learn, and Streamlit, this project demonstrates a complete lifecycle pipeline: from raw data ingestion and exploratory data cleaning to predictive model optimization and cloud deployment.

## 🔗 Live Application Link
👉 **[View the Live Analytics Dashboard Here]([YOUR_STREAMLIT_CLOUD_LINK_HERE](https://customer-churn-analytics-zgyfssdlfreziujv5straf.streamlit.app/))**

---

## 📈 Business Impact & Value
Losing customers (churn) directly impacts a company's bottom line. Acquiring a new customer can cost up to 5x more than retaining an existing one. 
* **The Solution:** This application analyzes historical user engagement, billing patterns, and account metadata to assign a real-time risk probability to active users.
* **The ROI:** By highlighting "High Risk" accounts *before* they cancel, operational teams can launch automated retention campaigns, saving potentially thousands of dollars in lost Monthly Recurring Revenue (MRR).

---

## 🏗️ System Architecture & Data Flow

Raw CSV Ingestion ──> Data Cleaning (Pandas) ──> Feature Engineering ──> Model Training (Random Forest) ──> Serialization (Joblib) ──> Web Interface (Streamlit) ──> Cloud Hosting

1. **Ingestion & Processing:** Historical telecom customer profiles (7,000+ records) are cleaned and structured using `pandas`. Missing records are handles, and categorical variables are indexed.
2. **Predictive Modeling:** An ensemble Random Forest Classifier is trained on user features (tenure, monthly charges, total billing contracts) to map out non-linear indicators of customer dissatisfaction.
3. **Model Operationalization:** The trained AI brain is serialized into a compact `.pkl` format via `joblib`, allowing the web dashboard to instantly pull the file and make on-the-fly mathematical calculations.

---

## 🛠️ Tech Stack & Dependencies
* **Core Language:** Python 3
* **Data Processing & Analytics:** Pandas, NumPy
* **Machine Learning Pipelines:** Scikit-Learn (Random Forest Engine)
* **Model Serialization:** Joblib
* **Application Framework:** Streamlit (UI/UX Layer)
* **Version Control & CI/CD:** Git, GitHub, Streamlit Community Cloud

---

## 📂 Repository File Structure
```text
├── app.py                      # Main Streamlit web application source code
├── churn_model.pkl             # Serialized, pre-trained Random Forest AI model
├── Telco-Customer-Churn.csv    # Source data backend used for verification
└── requirements.txt            # Explicit software dependencies for cloud environment
