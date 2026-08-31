import streamlit as st
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from predict import predict_customer

st.set_page_config(page_title="Customer Churn Predictor", page_icon="📊", layout="wide")
st.title("📊 Customer Churn Prediction")
st.caption("Scikit-Learn classification model for customer retention analysis")

with st.sidebar:
    st.header("Customer Profile")
    gender = st.selectbox("Gender", ["Female", "Male"])
    senior = st.selectbox("Senior Citizen", [0, 1], format_func=lambda x: "No" if x == 0 else "Yes")
    partner = st.selectbox("Partner", ["No", "Yes"])
    dependents = st.selectbox("Dependents", ["No", "Yes"])
    tenure = st.slider("Tenure (months)", 0, 72, 12)
    phone = st.selectbox("Phone Service", ["Yes", "No"])
    multiple = st.selectbox("Multiple Lines", ["No", "Yes", "No phone service"])
    internet = st.selectbox("Internet Service", ["Fiber optic", "DSL", "No"])
    online_security = st.selectbox("Online Security", ["No", "Yes", "No internet service"])
    online_backup = st.selectbox("Online Backup", ["No", "Yes", "No internet service"])
    device = st.selectbox("Device Protection", ["No", "Yes", "No internet service"])
    tech = st.selectbox("Tech Support", ["No", "Yes", "No internet service"])
    streaming_tv = st.selectbox("Streaming TV", ["No", "Yes", "No internet service"])
    streaming_movies = st.selectbox("Streaming Movies", ["No", "Yes", "No internet service"])
    contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
    paperless = st.selectbox("Paperless Billing", ["Yes", "No"])
    payment = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])
    monthly = st.number_input("Monthly Charges", min_value=18.0, max_value=130.0, value=85.0, step=0.5)
    total = st.number_input("Total Charges", min_value=0.0, max_value=10000.0, value=1020.0, step=10.0)

customer = {
    "gender": gender, "SeniorCitizen": senior, "Partner": partner, "Dependents": dependents,
    "tenure": tenure, "PhoneService": phone, "MultipleLines": multiple,
    "InternetService": internet, "OnlineSecurity": online_security, "OnlineBackup": online_backup,
    "DeviceProtection": device, "TechSupport": tech, "StreamingTV": streaming_tv,
    "StreamingMovies": streaming_movies, "Contract": contract, "PaperlessBilling": paperless,
    "PaymentMethod": payment, "MonthlyCharges": monthly, "TotalCharges": total,
}

if st.button("Predict Churn Risk", type="primary", use_container_width=True):
    result = predict_customer(customer)
    p = result["churn_probability"]
    c1, c2, c3 = st.columns(3)
    c1.metric("Churn Probability", f"{p:.1%}")
    c2.metric("Prediction", "Likely to Churn" if p >= 0.5 else "Likely to Stay")
    c3.metric("Risk Band", result["risk_band"])
    st.progress(p)
    st.subheader("Retention Recommendation")
    st.info(result["recommendation"])
else:
    st.info("Select the customer details in the sidebar and click **Predict Churn Risk**.")
