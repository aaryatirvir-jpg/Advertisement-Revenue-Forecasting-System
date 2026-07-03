import streamlit as st
import pandas as pd
import pickle

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Advertisement Revenue Forecasting",
    page_icon="📈",
    layout="wide"
)

# -----------------------------
# Load Model
# -----------------------------
@st.cache_resource
def load_model():
    with open("Advertisement_RF.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# -----------------------------
# Title
# -----------------------------
st.title("📈 Advertisement Revenue Forecasting System")

st.write("Predict Advertisement Performance using Campaign Metrics.")

st.markdown("---")

# -----------------------------
# Sidebar Inputs
# -----------------------------
st.sidebar.header("Campaign Details")

campaign = st.sidebar.number_input(
    "Campaign ID",
    min_value=1,
    value=916
)

age = st.sidebar.selectbox(
    "Age Group",
    ["30-34", "35-39", "40-44", "45-49"]
)

gender = st.sidebar.selectbox(
    "Gender",
    ["M", "F"]
)

interest = st.sidebar.number_input(
    "Interest ID",
    min_value=1,
    value=15
)

impressions = st.sidebar.number_input(
    "Impressions",
    min_value=0,
    value=10000
)

clicks = st.sidebar.number_input(
    "Clicks",
    min_value=0,
    value=100
)

spent = st.sidebar.number_input(
    "Spent",
    min_value=0.0,
    value=50.0
)

total_conversion = st.sidebar.number_input(
    "Total Conversion",
    min_value=0,
    value=10
)

ctr = (clicks / impressions) * 100 if impressions > 0 else 0

st.sidebar.write(f"CTR : {ctr:.2f}%")

# -----------------------------
# Create Input Dictionary
# -----------------------------
data = {
    "xyz_campaign_id": campaign,
    "interest": interest,
    "Impressions": impressions,
    "Clicks": clicks,
    "Spent": spent,
    "Total_Conversion": total_conversion,
    "CTR": ctr
}

# One-Hot Encoding
for a in ["30-34", "35-39", "40-44", "45-49"]:
    data[f"age_{a}"] = 1 if age == a else 0

data["gender_M"] = 1 if gender == "M" else 0
data["gender_F"] = 1 if gender == "F" else 0

input_data = pd.DataFrame([data])

# -----------------------------
# Match Training Columns
# -----------------------------
if hasattr(model, "feature_names_in_"):
    input_data = input_data.reindex(
        columns=model.feature_names_in_,
        fill_value=0
    )

# -----------------------------
# Prediction
# -----------------------------
if st.button("Predict"):

    prediction = model.predict(input_data)[0]

    st.success(
        f"✅ Predicted Approved Conversion: {prediction:.2f}"
    )

# -----------------------------
# Display Inputs
# -----------------------------
st.markdown("---")

st.subheader("Campaign Summary")

st.dataframe(input_data)

st.markdown("---")

st.info("""
CTR = Clicks / Impressions × 100

Higher CTR generally indicates better campaign performance.
""")