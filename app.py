import streamlit as st

st.set_page_config(page_title="Clinic Dashboard")

st.title("🏥 Clinic Dashboard")

st.metric("Total Appointments", 1250)
st.metric("Completed", 980)
st.metric("No-Shows", 120)

st.write("Welcome to the Clinic Operations Dashboard")
