import streamlit as st
import requests
import matplotlib.pyplot as plt
import google.generativeai as genai

# -----------------------
# API KEYS
# -----------------------

# Put your Gemini API key in Streamlit secrets:
# GEMINI_API_KEY = "YOUR_KEY_HERE"
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

WEATHER_API_KEY = "df2c02e8895f4513d3f2b7e4d807d347"

# -----------------------
# APP TITLE
# -----------------------

st.set_page_config(page_title="AI Weather App", page_icon="🌤")
st.title("🌤 AI Weather App")
st.write("Get real weather data + an AI-generated forecast summary!")

# -----------------------
# USER INPUT
# -----------------------

city = st.text_input("Enter a city:", "Atlanta")
st.write(f"📍 Selected city: **{city}**")

# -----------------------
# CURRENT WEATHER
# -----------------------

current_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
response = requests.get(current_url)

if response.status_code != 200:
    st.error("❌ City not found or API error.")
    st.stop()

data = response.json()
temp = data["main"]["temp"]
description = data["weather"][0]["description"].title()

col1, col2 = st.columns(2)
col1.metric("🌡 Temperature (°C)", f"{temp}")
col2.metric("☁ Weather", description)

# -----------------------
# USER DISPLAY OPTION
# -----------------------

option = st.selectbox("Choose what to show:", ["Temperature", "Weather Description"])
if option == "Temperature":
    st.write(f"🌡 The temperature in **{city}** is **{temp}°C**")
else:
    st.write(f"☁ The weather in **{city}** is **{description}**")

# -----------------------
# AI OPTIONS
# -----------------------

summary_style = st.selectbox("AI writing style:", ["Casual", "Professional", "Bullet Summary"])
summary_focus = st.selectbox("AI focus:", ["General weather", "Travel advice", "Outdoor activities"])

# -----------------------
# 5-DAY FORECAST + CHART
# -----------------------

forecast_url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={WEATHER_API_KEY}&units=metric"
forecast_response = requests.get(forecast_url)

if forecast_response.status_code != 200:
    st.warning("⚠️ Could not load 5-day forecast.")
    st.stop()

forecast_data = forecast_response.json()
dates, temps = [], []

for entry in forecast_data["list"]:
    day = entry["dt_txt"].split(" ")[0]
    temp_value = entry["main"]["temp"]
    if day not in dates:
        dates.append(day)
        temps.append(temp_value)
    else:
        i = dates.index(day)
        temps[i] = (temps[i] + temp_value) / 2

# -----------------------
# BUILD PROMPT
# -----------------------

prompt = f"Write a {summary_style} weather summary focused on {summary_focus} for {city}:\n"
for d, t in zip(dates, temps):
    prompt += f"Date: {d}, Avg Temp: {t:.1f}°C\n"

# -----------------------
# DISPLAY CHART
# -----------------------

plt.figure(figsize=(8, 4))
plt.plot(dates, temps, marker="o")
plt.title(f"5-Day Temperature Forecast for {city}")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(plt)

# -----------------------
# GEMINI AI SUMMARY (AUTOMATIC MODEL PICK)
# -----------------------

# List of candidate models to try (from your available models)
models_to_try = [
    "models/gemini-flash-latest",
    "models/gemini-pro-latest",
    "models/gemini-2.5-flash",
    "models/gemini-2.5-pro"
]

ai_response = None
for model_name in models_to_try:
    try:
        model = genai.GenerativeModel(model_name)
        with st.spinner(f"🤖 Generating AI weather summary with {model_name}..."):
            ai_response = model.generate_content(prompt)
        st.success(f"✅ Successfully used {model_name}")
        break
    except Exception as e:
        st.warning(f"Model {model_name} failed: {e}")

if ai_response:
    st.subheader("🤖 AI Weather Summary")
    st.write(ai_response.text)
else:
    st.error("❌ All models failed. Check your API key permissions.")
