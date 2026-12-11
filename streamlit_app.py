"""A simple Streamlit app for the Bengaluru house price model."""

import json
import pickle
from pathlib import Path

import pandas as pd
import streamlit as st


# Keep the app and model files together so the project can be moved easily.
project_folder = Path(__file__).parent
model_file = project_folder / "Bangalore_house_price_model.pkl"
columns_file = project_folder / "columns.json"

# Load the trained model and the names of the inputs it expects.
with open(model_file, "rb") as file:
    model = pickle.load(file)

with open(columns_file, "r", encoding="utf-8") as file:
    columns = json.load(file)["data_columns"]

# The first three inputs are measurements. The remaining columns are locations.
location_options = columns[3:]
model_columns = list(model.feature_names_in_)

st.set_page_config(page_title="Bengaluru house price prediction")
st.title("Bengaluru house price prediction")
st.write(
    "Enter a few details about a home to get an estimated price from the "
    "linear regression model."
)
st.caption("The estimate is shown in lakh rupees and is for learning purposes.")

# Collect the property details from the user.
total_sqft = st.number_input(
    "Total area (square feet)",
    min_value=100.0,
    max_value=50000.0,
    value=1000.0,
    step=50.0,
)
bhk = st.number_input("Bedrooms (BHK)", min_value=1, max_value=20, value=2)
bath = st.number_input("Bathrooms", min_value=1, max_value=20, value=2)
location = st.selectbox("Location", location_options)

if st.button("Predict house price"):
    # Start with zero for every model input, then fill in this home's details.
    input_data = pd.DataFrame(0.0, index=[0], columns=model_columns)
    input_data.loc[0, "total_sqft"] = total_sqft
    input_data.loc[0, "BHK"] = bhk
    input_data.loc[0, "bath"] = bath

    # The saved model uses one-hot encoded location columns.
    location_column = next(
        column for column in model_columns if column.lower() == location.lower()
    )
    input_data.loc[0, location_column] = 1.0

    # Predict returns a price in lakh rupees, the same unit as the training data.
    predicted_price = float(model.predict(input_data)[0])

    if predicted_price > 0:
        st.success(f"Estimated price: ₹{predicted_price:,.2f} lakh")
    else:
        st.warning(
            "The model returned a non-positive estimate. Try different property "
            "details that are closer to the training data."
        )

st.subheader("How the app works")
st.write(
    "1. The app loads the saved linear regression model.  "
    "2. It puts the entered values into the same feature columns used in training.  "
    "3. The model predicts a price in lakh rupees."
)
st.info(
    "This is a learning project. Its historical listings and simple model do "
    "not cover every property feature or current market conditions."
)
