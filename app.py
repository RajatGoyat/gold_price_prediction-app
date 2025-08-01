import streamlit as st
import pickle
import numpy as np

# Load the trained model
model = pickle.load(open('saved_model/model.pkl', 'rb'))

st.title("Gold Price Prediction App")

st.write("Enter the input features below:")

# Assuming your model expects the same number of features as in your Flask app:
# For example, if it expected 4 features: Open, High, Low, Volume
# Adjust the labels based on your model's input features
feature1 = st.number_input("SPX", value=0.0)
feature2 = st.number_input("USO", value=0.0)
feature3 = st.number_input("SLV", value=0.0)
feature4 = st.number_input("EUR/USD", value=0.0)

# Predict button
if st.button("Predict"):
    try:
        features = np.array([[feature1, feature2, feature3, feature4]])
        prediction = model.predict(features)
        st.success(f"Predicted Gold Price: ${prediction[0]:.2f}")
    except Exception as e:
        st.error(f"Error: {str(e)}")
