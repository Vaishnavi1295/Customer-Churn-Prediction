# Customer Churn Prediction

## 🚀 Live Demo

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-red?style=for-the-badge)](https://customer-churn-prediction-9gzwaxdvvvzqvnamzwtegs.streamlit.app/)

An end-to-end **Customer Churn Prediction** project built with **Python, Pandas, NumPy, Scikit-Learn, Matplotlib, Seaborn, and Jupyter Notebook**.

The project predicts whether a telecom customer is likely to churn and converts the probability into a simple **Low / Medium / High Risk** retention signal.

## 🚀 What this project demonstrates

- Data cleaning and validation
- Exploratory Data Analysis (EDA)
- Categorical feature encoding with `OneHotEncoder`
- Numerical feature scaling
- Missing-value handling with `SimpleImputer`
- Logistic Regression classification
- Random Forest comparison
- Accuracy, precision, recall, F1-score and ROC-AUC
- Confusion matrix and ROC curve
- Churn probability scoring
- Customer risk segmentation
- Retention recommendations
- Reusable Scikit-Learn pipeline
- Interactive Jupyter prediction
- Optional Streamlit prediction interface

## 🧠 Final Model

The saved production pipeline uses **Logistic Regression** because it provides a strong balance of predictive performance and interpretability for a retention-focused classification problem.

Validation ROC-AUC: **0.827**

## 📊 Dataset

The included `data/raw/demo_telco_churn.csv` is a **locally generated synthetic dataset** following the same 21-column structure and realistic value ranges as IBM's public Telco Customer Churn sample. It is included so this repository runs offline immediately.

For a reproduction using the original dataset, IBM's public Telco Customer Churn sample contains 7,043 customers and 21 columns, with `Churn` as the target.

Official IBM project reference:
https://github.com/IBM/telco-customer-churn-on-icp4d

Original dataset reference:
https://www.kaggle.com/datasets/blastchar/telco-customer-churn

If you have the original CSV, place it at:

`data/raw/WA_Fn-UseC_-Telco-Customer-Churn.csv`

and update the notebook's data path.

## 📁 Project structure

```text
Customer_Churn_Prediction/
├── app.py
├── requirements.txt
├── README.md
├── START_HERE.txt
├── run_predictor.bat
├── run_app.bat
├── LICENSE
├── data/
│   └── raw/
│       └── demo_telco_churn.csv
├── models/
│   ├── churn_model.joblib
│   └── metadata.json
├── notebooks/
│   └── Customer_Churn_Prediction.ipynb
└── src/
    └── predict.py
```

## ▶️ Easiest option — VS Code predictor

1. Extract the ZIP.
2. Open the extracted folder in **VS Code**.
3. Open a terminal in the project folder.
4. Run:

```bash
pip install -r requirements.txt
```

5. Then run:

```bash
python src/predict.py
```

The program asks for the customer details and immediately prints:
- Prediction
- Churn probability
- Risk band
- Retention recommendation

On Windows, you can also double-click `run_predictor.bat`.

## ▶️ Jupyter Notebook

1. Open `notebooks/Customer_Churn_Prediction.ipynb`.
2. Select a Python kernel.
3. Run the cells from top to bottom.
4. Go to **Interactive Prediction**.
5. Edit the values in `customer_input`.
6. Run that cell.

You do **not** need to write the machine-learning code yourself.

## ▶️ Interactive web app

After installing the requirements:

```bash
streamlit run app.py
```

A browser page opens with a customer input form and a **Predict Churn Risk** button.

On Windows, you can also double-click `run_app.bat`.

## 💼 Portfolio-ready project description

> Built an end-to-end customer churn prediction system using Python and Scikit-Learn, including data preprocessing, exploratory analysis, feature encoding, model comparison, classification evaluation, churn probability scoring, risk segmentation, and retention recommendations through an interactive prediction workflow.

## ⚠️ Important dataset note

The included CSV is synthetic so the project is self-contained and runnable offline. Do not describe the bundled CSV itself as the original IBM dataset. If your internship work used the original IBM dataset, replace the bundled CSV with the original file before presenting the repository as that version of the project.

Predictions are model outputs and should be treated as retention signals rather than guaranteed customer behavior.
