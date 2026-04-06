🌞 Solar Power Forecasting & Analysis Tool

An interactive data analytics and forecasting dashboard that predicts future solar power generation using time-series modeling.

⸻

🚀 Live Demo

👉 https://your-streamlit-link-here

⸻

📌 Project Overview

This project analyzes historical solar plant data and forecasts future power generation using a time-series forecasting model. It provides an interactive dashboard to explore trends, patterns, and predictions.

⸻

🎯 Key Features

	•	📊 Historical solar generation visualization
	•	🔮 Forecast future solar power (1–90 days)
	•	📉 Trend and seasonal pattern analysis
	•	🎛️ Interactive slider for dynamic forecasting
	•	📈 Key metrics (Average, Max, Min Power)
	•	💡 Insights based on data patterns

⸻

🧠 Tech Stack

	•	Python
	•	Pandas
	•	Matplotlib
	•	Prophet (Time Series Forecasting)
	•	Streamlit (Dashboard UI)

⚙️ How It Works

1️⃣ Data Cleaning

	•	Converted timestamp to datetime format
	•	Merged generation & weather datasets
	•	Removed duplicates and irrelevant columns
	•	Resampled data into daily format

2️⃣ Time Series Preparation

	•	Renamed columns to Prophet format:
	•	ds → Date
	•	y → Target (AC Power)

3️⃣ Forecasting Model

	•	Used Prophet to:
	•	Capture trends
	•	Detect seasonality
	•	Generate future predictions

4️⃣ Visualization

	•	Historical power generation chart
	•	Forecast plot with confidence intervals
	•	Interactive dashboard using Streamlit

⸻

📊 Dashboard Preview

🔹 Historical Data

Shows daily solar power generation trends.

🔹 Forecast Plot

Displays predicted values along with uncertainty intervals.

🔹 Key Metrics

	•	Average Power
	•	Maximum Power
	•	Minimum Power

⸻

📈 Insights

	•	Solar generation varies based on irradiance and temperature
	•	Forecast shows short-term fluctuations
	•	Slight downward trend observed in the dataset

⸻

▶️ Run Locally

1. Clone the repository
    git clone <repo-link>
    cd solar-energy-forecast
    
2. Install dependencies
    pip install -r requirements.txt

3. Run the app
    streamlit run forecast.py

📌 Dataset
• Solar plant generation data (sample dataset – 2020)
• Includes power output and weather sensor readings
 