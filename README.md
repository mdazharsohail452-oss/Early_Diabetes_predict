🩺 Early Disease Risk Prediction System
(Low-Cost ML-Based Healthcare Screening Tool)

📌 Overview
Early diagnosis is critical for preventing and managing chronic diseases. However, people in rural and underserved areas often lack access to timely medical screening due to limited healthcare infrastructure.
This project presents a Machine Learning–based Early Disease Risk Prediction System that uses basic medical indicators to estimate disease risk and assist in early medical intervention.
The application is deployed as a mobile-friendly Streamlit web app, making it accessible on low-end devices without specialized hardware.

🎯 Problem Statement
Late diagnosis of diseases leads to increased mortality and treatment costs
Rural and remote areas lack affordable screening tools
Overloaded hospitals face high patient inflow for preventable conditions
💡 Solution

A lightweight ML model that:

Accepts basic medical inputs
Predicts disease risk at an early stage
Provides a risk score to support clinical decisions
This system is not a replacement for doctors, but a screening and decision-support tool.

🌍 Social Impact

✔ Enables early health screening
✔ Reduces hospital burden
✔ Supports underserved communities
✔ Promotes preventive healthcare

🧠 Machine Learning Approach
Type: Binary Classification
Target Variable: Outcome (0 = No Disease, 1 = Disease Risk)
Models Used
Logistic Regression
Random Forest Classifier
Support Vector Machine (RBF)
Class Imbalance Handling
SMOTE (Synthetic Minority Oversampling Technique)

📊 Dataset
PIMA Indians Diabetes Dataset
Public medical dataset (Kaggle / UCI)
Features Used
Pregnancies
Glucose
Blood Pressure
Skin Thickness
Insulin
BMI
Diabetes Pedigree Function
Age
Engineered features (High BMI, High Insulin)

⚙️ Technology Stack
Component	Technology
Language	Python
ML	Scikit-learn
Data Processing	Pandas, NumPy
Imbalance Handling	imbalanced-learn
Model Storage	Joblib
Web App	Streamlit
Deployment	Streamlit Community Cloud

🚀 Application Features
Interactive medical input form
Real-time disease risk prediction
Probability-based risk scoring
Mobile-friendly UI
Cloud-hosted and publicly accessible

📈 Model Performance
Accuracy: ~75%
Optimized for recall to minimize missed disease cases
Suitable for screening purposes

In healthcare applications, recall is prioritized over raw accuracy to reduce false negatives.

🛠️ Project Structure
project/
│
├── app.py
├── model.pkl
├── scaler.pkl
├── requirements.txt
└── README.md
▶️ How to Run Locally
pip install -r requirements.txt
python -m streamlit run app.py
