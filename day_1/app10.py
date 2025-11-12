import streamlit as st

# Tabs
tab1, tab2, tab3 = st.tabs(["Tab 1", "Tab 2", "Tab 3"])

with tab1:
    st.write("Content in tab 1")

with tab2:
    st.write("Content in tab 2")

# Expander
with st.expander("Click to expand"):
    st.write("Hidden content here")