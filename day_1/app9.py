import streamlit as st

# Add widgets to sidebar
st.sidebar.header("Settings")
option = st.sidebar.selectbox(
    "Choose option:",
    ['Option 1', 'Option 2']
)

slider_value = st.sidebar.slider("Select value", 0, 100)

# Main content
st.title("Main Content")
st.write(f"Selected: {option}")
st.write(f"Value: {slider_value}")