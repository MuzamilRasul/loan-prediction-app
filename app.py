import streamlit as st
import pandas as pd
import joblib

# Load model and features
model = joblib.load('loan_model.pkl')
feature_columns = joblib.load('features.pkl')

# App Title
st.title("🏦 Loan Approval Prediction App")

# Instructions
st.markdown("""
This app predicts whether a loan will be **Approved (0)** or **Rejected (1)** 
based on applicant details.
""")

# Sidebar Inputs
st.sidebar.header("Applicant Details")

no_of_dependents = st.sidebar.number_input("Number of Dependents", min_value=0, max_value=10, value=0)
income_annum = st.sidebar.number_input("Annual Income (PKR)", min_value=0, value=500000)
loan_amount = st.sidebar.number_input("Loan Amount (PKR)", min_value=0, value=100000)
loan_term = st.sidebar.number_input("Loan Term (Months)", min_value=0, value=12)
cibil_score = st.sidebar.number_input("CIBIL Score", min_value=300, max_value=900, value=650)
residential_assets_value = st.sidebar.number_input("Residential Assets Value", min_value=0, value=0)
commercial_assets_value = st.sidebar.number_input("Commercial Assets Value", min_value=0, value=0)
luxury_assets_value = st.sidebar.number_input("Luxury Assets Value", min_value=0, value=0)
bank_asset_value = st.sidebar.number_input("Bank Asset Value", min_value=0, value=0)

education = st.sidebar.selectbox("Education", ["Graduate", "Not Graduate"])
self_employed = st.sidebar.selectbox("Self Employed", ["Yes", "No"])

# Convert categorical features to encoded values (same as training)
education_1 = 1 if education == "Graduate" else 0
self_employed_1 = 1 if self_employed == "Yes" else 0

# Prepare input dataframe
input_data = pd.DataFrame([[no_of_dependents, income_annum, loan_amount, loan_term,
                            cibil_score, residential_assets_value, commercial_assets_value,
                            luxury_assets_value, bank_asset_value, education_1, self_employed_1]],
                          columns=feature_columns)

# Predict Button
if st.button("Predict Loan Status"):
    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][prediction]
    
    if prediction == 0:
        st.success(f"✅ Loan Approved! Confidence: {probability:.2f}")
    else:
        st.error(f"❌ Loan Rejected! Confidence: {probability:.2f}")