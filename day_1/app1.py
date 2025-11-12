import streamlit as st
import pandas as pd  # Verify our 'uv add' worked

st.title("My First Streamlit App")
st.write("Hello, World! (from a `uv` environment)")

st.write(pd.DataFrame({
    'Column 1': [1, 2],
    'Column 2': [10, 20]
}))