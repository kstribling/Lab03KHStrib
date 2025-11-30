import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("Weather Display")

# Make sure a location exists in session state
if "location" not in st.session_state or st.session_state["location"] == "":
    st.error("No location saved yet. Please go to Page 1 and enter a city first.")
    st.stop()

# Show the saved location
st.subheader(f"Weather for: **{st.session_state['location']}**")

# --- Session State Setup ---
if "days" not in st.session_state:
    st.session_state["days"] = 7  # default forecast length

if "temp_scale" not in st.session_state:
    st.session_state["temp_scale"] = "Fahrenheit"

# --- User Controls ---
st.write("Adjust the settings to update the weather data dynamically.")

st.session_state["days"] = st.slider(
    "Number of days to display:",
    3, 14, st.session_state["days"]
)

st.session_state["temp_scale"] = st.selectbox(
    "Temperature scale:",
    ["Fahrenheit", "Celsius"],
    index=0 if st.session_state["temp_scale"] == "Fahrenheit" else 1
)

# --- Generate Fake Weather Data ---
np.random.seed(42)  # consistent results
days = np.arange(1, st.session_state["days"] + 1)

base_temp = 60 if st.session_state["temp_scale"] == "Fahrenheit" else 15
temps = base_temp + np.random.randint(-10, 10, size=len(days))

df = pd.DataFrame({
    "Day": days,
    "Temperature": temps
})

# --- Display Table ---
st.write("### Temperature Data")
st.dataframe(df)

# --- Plot Chart ---
plt.figure(figsize=(8, 4))
plt.plot(df["Day"], df["Temperature"])
plt.xlabel("Day")
plt.ylabel(f"Temperature ({'°F' if st.session_state['temp_scale'] == 'Fahrenheit' else '°C'})")
plt.title("Temperature Forecast")
st.pyplot(plt)
