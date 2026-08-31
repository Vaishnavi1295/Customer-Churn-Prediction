@echo off
title Customer Churn Prediction App
cd /d "%~dp0"
python -m pip install -r requirements.txt
python -m streamlit run app.py
pause
