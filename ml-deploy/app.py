import streamlit as st
import requests

API = "http://127.0.0.1:8000"

session = requests.Session()
session.trust_env = False

st.title("House Price Predictor")

area     = st.slider("Area (m²)", 50, 300, 120)
bedrooms = st.selectbox("Bedrooms", [1, 2, 3, 4, 5, 6], index=2)
age      = st.slider("Age of the house (years)", 0, 40, 10)

if st.button("Predict"):
    try:
        r = session.post(f"{API}/predict",
                         json={"area": area, "bedrooms": bedrooms, "age": age})
        st.success(f"Estimated price: {r.json()['price']:,.0f}")
    except requests.exceptions.ConnectionError:
        st.warning("API isn't running — start it with uvicorn first.")
