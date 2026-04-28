import streamlit as st
import pandas as pd
import numpy as np
import joblib 

# --- Load the model ---
try:
    model = joblib.load("model.pkl")  # Replace with your model file
except FileNotFoundError:
    st.error("Model file not found. Please make sure 'model.pkl' is in the same directory.")
    st.stop()

# --- Streamlit UI ---
st.title("House Price Prediction")

# --- Input Fields ---
st.sidebar.header("Enter Area of house")

area = st.sidebar.number_input("Area of house", min_value=0.0, step=500.0)

# --- Prediction ---
if st.sidebar.button("Predict Price"):
    try:
        # Create a DataFrame with the input data
        input_data = pd.DataFrame({
            'area': [area]
            
        })
         # Make the prediction
        prediction = model.predict(input_data)[0]
        st.success(f"Predicted House Price: Rs.{prediction:,.2f}")

    except Exception as e:
        st.error(f"An error occurred during prediction: {e}")
