import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Load model
model = joblib.load("house_model.pkl")

st.title(" House Price Prediction App")
st.write("Predict the estimated house price based on basic features.")

# Sidebar inputs
st.sidebar.header("Input Features")

def user_input():
    area = st.sidebar.slider("Area (sq ft)", 500, 4000, 2000)
    bedrooms = st.sidebar.selectbox("Bedrooms", [1, 2, 3, 4])
    bathrooms = st.sidebar.selectbox("Bathrooms", [1, 2, 3])
    location_type = st.sidebar.selectbox("Location Type", ["urban", "suburban", "rural"])
    location_encoded = {"urban": 3, "suburban": 2, "rural": 1}[location_type]

    data = {
        "area": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "location_encoded": location_encoded
    }
    return pd.DataFrame(data, index=[0])

input_df = user_input()

st.subheader("User Input Parameters")
st.write(input_df)

# Prediction

def predict(model,data):
    prediction = model.predict(data)[0]
    return prediction

# Submit Button
st.subheader("Predicted House Price:")

if st.button("Predict"):
    prediction = predict(model, input_df)
    st.success(f'The predicted house: ${prediction:,.2f}')

# Optional - Explanation
st.markdown(
    """
    **Note:** This model is trained on synthetic data for demo purposes.
    For real-world applications, retrain with actual housing datasets (e.g., Kaggle).
    """
)

st.write("App made by ARATI")