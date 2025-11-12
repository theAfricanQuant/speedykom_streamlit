import streamlit as st

# Text input
name = st.text_input("Enter your name")
st.write(f"Hello, {name}!")

# Number input
age = st.number_input("Enter your age", min_value=0, max_value=120)

# Slider
value = st.slider("Select a value", 0, 100, 50)

# Selectbox
option = st.selectbox("Choose an option", ['A', 'B', 'C'])