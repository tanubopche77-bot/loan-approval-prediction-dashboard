import streamlit as st
import pandas as pd
import joblib

# Page Config
st.set_page_config(
    page_title="Loan Approval Dashboard",
    page_icon="🏦",
    layout="wide"
)

# Load Model
model = joblib.load("loan_approval_prediction.pkl")

# Header
st.title("🏦 Loan Approval Prediction Dashboard")
st.markdown("### Predict whether a loan application will be Approved or Rejected")

# Sidebar
st.sidebar.header("Applicant Information")

# Input Fields
col1, col2 = st.columns(2)

with col1:
    no_of_dependents = st.number_input(
        "Number of Dependents", min_value=0, max_value=20, value=0
    )

    education = st.selectbox(
        "Education", ["Graduate", "Not Graduate"]
    )

    self_employed = st.selectbox(
        "Self Employed", ["Yes", "No"]
    )

    income_annum = st.number_input(
        "Annual Income", min_value=0
    )

    loan_amount = st.number_input(
        "Loan Amount", min_value=0
    )

with col2:
    loan_term = st.number_input(
        "Loan Term (Months)", min_value=1
    )

    cibil_score = st.number_input(
        "CIBIL Score", min_value=300, max_value=900
    )

    residential_assets_value = st.number_input(
        "Residential Assets Value", min_value=0
    )

    commercial_assets_value = st.number_input(
        "Commercial Assets Value", min_value=0
    )

    luxury_assets_value = st.number_input(
        "Luxury Assets Value", min_value=0
    )

    bank_asset_value = st.number_input(
        "Bank Asset Value", min_value=0
    )

# Encoding
education = 1 if education == "Graduate" else 0
self_employed = 1 if self_employed == "Yes" else 0

# Prediction Button
if st.button("🔍 Predict Loan Status", use_container_width=True):

    input_data = pd.DataFrame([[
        no_of_dependents,
        education,
        self_employed,
        income_annum,
        loan_amount,
        loan_term,
        cibil_score,
        residential_assets_value,
        commercial_assets_value,
        luxury_assets_value,
        bank_asset_value
    ]], columns=[
        "no_of_dependents",
        "education",
        "self_employed",
        "income_annum",
        "loan_amount",
        "loan_term",
        "cibil_score",
        "residential_assets_value",
        "commercial_assets_value",
        "luxury_assets_value",
        "bank_asset_value"
    ])

    prediction = model.predict(input_data)

    st.subheader("Prediction Result")

    if prediction[0] == 1:
        st.success("✅ Loan Approved")
        st.balloons()
    else:
        st.error("❌ Loan Rejected")

# Footer
st.markdown("---")
st.markdown(
    "<center>Made with ❤️ using Streamlit</center>",
    unsafe_allow_html=True
)