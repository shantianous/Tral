# app.py
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Page config
st.set_page_config(page_title="EconoPsych Finance AI", layout="centered")

# Basic header to test app loads
st.title("EconoPsych Finance AI")
st.subheader("Test: Streamlit is working")

# Simulated data
np.random.seed(42)
num_days = 7
planned_spend = np.random.randint(10, 50, num_days)
actual_spend = planned_spend + np.random.randint(-5, 10, num_days)
data = pd.DataFrame({
    'Day': range(1, num_days+1),
    'Planned Spend': planned_spend,
    'Actual Spend': actual_spend
})

# Simple chart
st.subheader("Spending Chart")
fig, ax = plt.subplots()
ax.plot(data['Day'], data['Planned Spend'], label='Planned Spend', marker='o', color='red')
ax.plot(data['Day'], data['Actual Spend'], label='Actual Spend', marker='o', color='green')
ax.legend()
st.pyplot(fig)
