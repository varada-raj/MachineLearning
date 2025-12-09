# to run the app: streamlit run app.py

import streamlit as st

st.title("Hello, Streamlit! 🚀")
st.write("This is a simple web app using Streamlit.")

# Add an interactive slider
number = st.slider("Pick a number", 0, 100)
st.write(f"You selected: {number}")
