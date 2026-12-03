import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Clinic Dashboard", layout="wide")
st.title("Clinic Dashboard")

# Sample data (replace with real data later)
np.random.seed(1)
df = pd.DataFrame({
    "date": pd.date_range("2026-11-01", periods=30),
    "appointments": np.random.randint(20, 60, 30),
    "new_patients": np.random.randint(2, 15, 30),
})

c1, c2, c3 = st.columns(3)
c1.metric("Total appointments", int(df.appointments.sum()))
c2.metric("New patients", int(df.new_patients.sum()))
c3.metric("Avg per day", round(df.appointments.mean(), 1))

st.line_chart(df.set_index("date")[["appointments", "new_patients"]])
st.dataframe(df, use_container_width=True)
