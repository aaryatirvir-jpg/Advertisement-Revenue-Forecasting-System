import streamlit as st
import numpy as np
import pickle

# -----------------------------
# Load Model and Scaler
# -----------------------------
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# -----------------------------
# App Title
# -----------------------------
st.set_page_config(page_title="Hospital Treatment Cost Estimation", layout="centered")

st.title("🏥 Hospital Treatment Cost Estimation System")
st.write("Enter patient details to estimate medical treatment cost.")

# -----------------------------
# User Inputs
# -----------------------------
age = st.slider("Age", 18, 100, 30)

sex = st.selectbox("Gender", ["Male", "Female"])

bmi = st.number_input(
    "BMI",
    min_value=10.0,
    max_value=60.0,
    value=25.0,
    step=0.1
)

children = st.slider("Number of Children", 0, 10, 0)

smoker = st.selectbox("Smoking Status", ["No", "Yes"])

region = st.selectbox(
    "Region",
    ["northeast", "northwest", "southeast", "southwest"]
)

# -----------------------------
# Encoding
# -----------------------------
sex = 1 if sex == "Male" else 0
smoker = 1 if smoker == "Yes" else 0

region_dict = {
    "northeast": 0,
    "northwest": 1,
    "southeast": 2,
    "southwest": 3
}

region = region_dict[region]

# -----------------------------
# Prediction
# -----------------------------
if st.button("Estimate Treatment Cost"):

    data = np.array([[age, sex, bmi, children, smoker, region]])

    data_scaled = scaler.transform(data)

    prediction = model.predict(data_scaled)

    st.success(f"Estimated Treatment Cost: ₹ {prediction[0]:,.2f}")