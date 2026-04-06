import pandas as pd
import matplotlib.pyplot as plt
from prophet import Prophet
import streamlit as st
import numpy as np

st.title("Solar Power Forecasting & Analysis Tool")
st.markdown("Predicting future solar power generation using time-series forecasting")

# Step 1: Load cleaned data
df = pd.read_csv("cleaned_data.csv")

# Convert ds to datetime
df['ds'] = pd.to_datetime(df['ds'])

# Step 4: Train model
model = Prophet()
model.fit(df)

# Create future dataframe
days = st.slider("Select forecast days", 1, 90, 30)
future = model.make_future_dataframe(periods=days)
forecast = model.predict(future) 

# Metrics
st.subheader("Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Average Power", f"{np.mean(df['y']):.2f}")
col2.metric("Max Power", f"{np.max(df['y']):.2f}")
col3.metric("Min Power", f"{np.min(df['y']):.2f}")

# Historical chart
st.subheader("Historical Solar Generation")
st.line_chart(df.set_index('ds')['y'])

# Forecast plot
st.subheader("Forecast Plot")
fig = model.plot(forecast)
st.pyplot(fig) 

# Insights
st.subheader("Insights")
st.write("""
- Solar generation varies based on irradiance and temperature
- Forecast shows short-term fluctuations  
- Slight downward trend observed in given data
""")
st.caption("Note: Dataset used is sample solar plant data (2020)")
 