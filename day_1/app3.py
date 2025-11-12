import streamlit as st
import pandas as pd

# DataFrames
df = pd.DataFrame({
    'Column 1': [1, 2, 3, 4],
    'Column 2': [10, 20, 30, 40]
})

st.dataframe(df)  # Interactive table
st.table(df)      # Static table

# JSON
st.json({'name': 'Alice', 'age': 30})