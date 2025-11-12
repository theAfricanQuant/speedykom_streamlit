import streamlit as st

# Headers
st.title("Title")
st.header("Header")
st.subheader("Subheader")

# Text
st.text("Fixed width text")
st.write("Markdown **bold** and *italic*")
st.markdown("## Markdown heading")

# Code
st.code("print('Hello')", language="python")