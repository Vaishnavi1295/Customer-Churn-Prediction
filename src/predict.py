from pathlib import Path
import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "churn_model.joblib"

FEATURES = [
    "gender", "SeniorCitizen", "Partner", "Dependents", "tenure",
    "PhoneService", "MultipleLines", "InternetService", "OnlineSecurity",
    "OnlineBackup", "DeviceProtection", "TechSupport", "StreamingTV",
    "StreamingMovies", "Contract", "PaperlessBilling", "PaymentMethod",
    "MonthlyCharges", "TotalCharges"
]

def load_model():
    return joblib.load(MODEL_PATH)

def risk_band(probability: float) -> str:
    if probability >= 0.70:
        return "HIGH RISK"
    if probability >= 0.40:
        return "MEDIUM RISK"
    return "LOW RISK"

def retention_recommendation(customer: dict, probability: float) -> str:
    if probability >= 0.70:
        if customer.get("Contract") == "Month-to-month":
            return "Prioritize retention: offer a long-term contract incentive and proactive support."
        if customer.get("TechSupport") == "No":
            return "Prioritize retention: offer technical support and a personalized service check-in."
        if customer.get("PaymentMethod") == "Electronic check":
            return "Prioritize retention: review billing experience and offer an automatic-payment option."
        return "Prioritize retention: contact the customer with a personalized loyalty offer."
    if probability >= 0.40:
        return "Monitor closely and consider a targeted service or contract incentive."
    return "No immediate retention action; continue normal customer engagement."

def predict_customer(customer: dict):
    missing = [f for f in FEATURES if f not in customer]
    if missing:
        raise ValueError(f"Missing features: {missing}")
    row = pd.DataFrame([{f: customer[f] for f in FEATURES}])
    model = load_model()
    probability = float(model.predict_proba(row)[0, 1])
    prediction = "Yes — likely to churn" if probability >= 0.50 else "No — likely to stay"
    return {
        "prediction": prediction,
        "churn_probability": probability,
        "risk_band": risk_band(probability),
        "recommendation": retention_recommendation(customer, probability),
    }

if __name__ == "__main__":
    print("\nCUSTOMER CHURN PREDICTOR")
    print("-" * 60)
    print("Enter customer details. Press Enter to use the shown default.\n")
    def ask(prompt, default):
        value = input(f"{prompt} [{default}]: ").strip()
        return value if value else default

    customer = {
        "gender": ask("Gender (Female/Male)", "Female"),
        "SeniorCitizen": int(ask("SeniorCitizen (0/1)", "0")),
        "Partner": ask("Partner (Yes/No)", "No"),
        "Dependents": ask("Dependents (Yes/No)", "No"),
        "tenure": int(ask("Tenure in months (0-72)", "12")),
        "PhoneService": ask("PhoneService (Yes/No)", "Yes"),
        "MultipleLines": ask("MultipleLines (Yes/No/No phone service)", "No"),
        "InternetService": ask("InternetService (DSL/Fiber optic/No)", "Fiber optic"),
        "OnlineSecurity": ask("OnlineSecurity", "No"),
        "OnlineBackup": ask("OnlineBackup", "No"),
        "DeviceProtection": ask("DeviceProtection", "No"),
        "TechSupport": ask("TechSupport", "No"),
        "StreamingTV": ask("StreamingTV", "No"),
        "StreamingMovies": ask("StreamingMovies", "No"),
        "Contract": ask("Contract (Month-to-month/One year/Two year)", "Month-to-month"),
        "PaperlessBilling": ask("PaperlessBilling (Yes/No)", "Yes"),
        "PaymentMethod": ask("PaymentMethod", "Electronic check"),
        "MonthlyCharges": float(ask("MonthlyCharges", "85.0")),
        "TotalCharges": float(ask("TotalCharges", "1020.0")),
    }

    result = predict_customer(customer)
    print("\nRESULT")
    print("-" * 60)
    print(f"Prediction       : {result['prediction']}")
    print(f"Churn probability: {result['churn_probability']:.1%}")
    print(f"Risk band        : {result['risk_band']}")
    print(f"Recommendation   : {result['recommendation']}")
