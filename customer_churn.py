import streamlit as st
import pandas as pd
import joblib

st.title("Customer churn analytics Dashboard")
st.write("Predict if a customer is about to leave your business.")

model = joblib.load('churn_model.pkl')

tenure = st.slider("How many moths have they been a customer?" ,1,72,12)
monthly_charges = st.slider("What is their monthly bill?",10,120,50)
total_charges = st.slider("What are their total charges ($)?", 10, 5000, 600)

if st.button("calculate churn risk with AI"):
    input_data = pd.DataFrame([{
        'tenure':tenure,
        'MonthlyCharges':monthly_charges,
        'TotalCharges':total_charges
    }])
    prediction = model.predict(input_data)

    prediction_probability = model.predict_proba(input_data)[0][1]
    
    st.markdown("---")

    if prediction[0] == 1:
        st.error(f"⚠️ HIGH RISK: The AI predicts a {prediction_probability * 100:.1f}% chance this customer will cancel!")
    else:
        st.success(f"✅ LOW RISK: The AI predicts a {(1 - prediction_probability) * 100:.1f}% chance this customer will stay loyal.")