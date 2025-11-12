import streamlit as st

# Checkbox
if st.checkbox("Show details"):
    st.write("Here are the details!")

# Radio buttons
choice = st.radio("Pick one:", ['Option 1', 'Option 2'])

# Multiselect
options = st.multiselect(
    "Select multiple:",
    ['Red', 'Green', 'Blue', 'Yellow']
)