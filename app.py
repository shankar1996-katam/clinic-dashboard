import streamlit as st

st.title("🏥 Clinic Operations Dashboard")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Appointments", 1250)

with col2:
    st.metric("Completed", 980)

with col3:
    st.metric("No-Shows", 120)

st.success("Clinic Dashboard Running Successfully")
