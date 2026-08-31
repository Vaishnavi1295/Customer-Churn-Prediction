@echo off
title Customer Churn Predictor
cd /d "%~dp0"
python -m pip install -r requirements.txt
python src\predict.py
pause
