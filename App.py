import streamlit as st
import numpy as np
import joblib
st.set_page_config(
    page_title="Diabetes Risk Prediction",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
html, body, [class*="css"]  {
    font-size: 16px;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 1rem;
}

.stButton>button {
    width: 100%;
    padding: 0.75rem;
    font-size: 18px;
    border-radius: 10px;
}

.card {
    background-color: #f9fafb;
    padding: 1rem;
    border-radius: 12px;
    margin-top: 1rem;
}
</style>
""", unsafe_allow_html=True)

model = joblib.load("diabetes_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("🩺 Early Diabetes Risk Prediction")
st.write(
    "A **low-cost, ML-based screening tool** to help detect diabetes risk early, "
    "especially useful in rural and low-resource settings."
)

st.markdown("---")

st.markdown("### 🧍 Patient Details")
pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20, value=0)
age = st.slider("Age", min_value=10, max_value=100, value=30)

st.markdown("### 🧪 Clinical Measurements")
glucose = st.slider("Glucose Level", min_value=0, max_value=200, value=120)
bp = st.slider("Blood Pressure", min_value=0, max_value=140, value=70)
bmi = st.slider("BMI", min_value=0.0, max_value=70.0, value=25.0)

st.markdown("### 🧬 Additional Metrics")
skin = st.slider("Skin Thickness", min_value=0, max_value=100, value=20)
insulin = st.slider("Insulin Level", min_value=0, max_value=900, value=80)
dpf = st.slider("Diabetes Pedigree Function", min_value=0.0, max_value=2.5, value=0.5)

high_bmi = 1 if bmi >= 30 else 0
high_insulin = 1 if insulin >= 150 else 0

# Prepare input array
input_data = np.array([[
    pregnancies,
    glucose,
    bp,
    skin,
    insulin,
    bmi,
    dpf,
    age,
    high_bmi,
    high_insulin
]])

input_scaled = scaler.transform(input_data)

st.markdown("---")

# Prediction

if st.button("🔍 Predict Diabetes Risk"):
    prediction = model.predict(input_scaled)[0]
    probability = model.predict_proba(input_scaled)[0][1]

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🧪 Prediction Result")

    if prediction == 1:
        st.error(f"⚠️ **High Risk of Diabetes**\n\nProbability: **{probability*100:.1f}%**")
        st.write("👉 **Recommendation:** Please consult a doctor for further medical tests.")
    else:
        st.success(f"✅ **Low Risk of Diabetes**\n\nProbability: **{probability*100:.1f}%**")
        st.write("👍 **Advice:** Maintain a healthy diet, exercise regularly, and monitor glucose levels.")

    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.caption(
    "⚕️ **Disclaimer:** This application is a screening and decision-support tool only. "
    "It is not a substitute for professional medical diagnosis."
)