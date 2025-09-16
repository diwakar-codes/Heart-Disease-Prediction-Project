import streamlit as st
import numpy as np
import joblib

# Load all trained models
models = {
    'Random Forest': joblib.load('RandomForestModel'),
    'SVM': joblib.load('SVM'),
    'KNN': joblib.load('KNN'),
    'XGBoost': joblib.load('xgb'),
    'Logistic Regression': joblib.load('LR')
}

st.title("❤️ Heart Disease Prediction App")
st.write("Enter the details below to predict the risk of heart disease.")

# Input fields
age = st.number_input("Age", 1, 120, 25)
sex = st.selectbox("Sex", ["Male", "Female"])
sex = 1 if sex == "Male" else 0
cp = st.selectbox("Chest Pain Type (cp)", [0, 1, 2, 3])
trestbps = st.number_input("Resting Blood Pressure (trestbps)", 80, 200, 120)
chol = st.number_input("Cholesterol (chol)", 100, 600, 200)
fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl (fbs)", [0, 1])
restecg = st.selectbox("Resting ECG (restecg)", [0, 1, 2])
thalach = st.number_input("Max Heart Rate Achieved (thalach)", 60, 220, 150)
exang = st.selectbox("Exercise Induced Angina (exang)", [0, 1])
oldpeak = st.number_input("ST depression induced (oldpeak)", 0.0, 10.0, 1.0, step=0.1)
slope = st.selectbox("Slope (slope)", [0, 1, 2])
ca = st.selectbox("Major vessels colored by fluoroscopy (ca)", [0, 1, 2, 3, 4])
thal = st.selectbox("Thalassemia (thal)", [0, 1, 2, 3])

# Model selection radio button
model_names = list(models.keys())
selected_model_name = st.radio("Select prediction model", model_names)
selected_model = models[selected_model_name]

# Prediction button
if st.button("🔍 Predict"):
    features = np.array([[age, sex, cp, trestbps, chol, fbs, restecg,
                          thalach, exang, oldpeak, slope, ca, thal]])
    prediction = selected_model.predict(features)[0]
    prob = None
    if hasattr(selected_model, "predict_proba"):
        prob = selected_model.predict_proba(features)[0][1]
    elif hasattr(selected_model, "decision_function"):
        # For models like SVM without predict_proba, convert decision_function to probability-like score
        decision_score = selected_model.decision_function(features)[0]
        prob = 1 / (1 + np.exp(-decision_score))  # Sigmoid conversion
    
    if prediction == 1:
        st.error(f"⚠️ [{selected_model_name}] Heart Disease risk detected!")
        if prob is not None:
            st.write(f"Prediction Probability of Heart Disease: {prob:.2f}")
    else:
        st.success(f"✅ [{selected_model_name}] No Heart Disease risk.")
        if prob is not None:
            st.write(f"Prediction Probability of Heart Disease: {prob:.2f}")
