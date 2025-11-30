import streamlit as st
import requests
import matplotlib.pyplot as plt
import google.generativeai as genai

# ==============================
# Configure Gemini API Key
# ==============================
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
WEATHER_API_KEY = st.secrets.get("OPENWEATHER_API_KEY", "")

# ==============================
# Page Title
# ==============================
st.set_page_config(page_title="🌤 AI Weather Chatbot", page_icon="🤖")
st.title("🌤 AI Weather Chatbot")
st.write("Get current weather + AI-generated summaries and ask questions to our chatbot!")

# ==============================
# User Input: City
# ==============================
with st.container():
    st.subheader("Enter City")
    city = st.text_input("City name:", "Atlanta")
    st.write(f"📍 Selected city: **{city}**")

# ==============================
# Current Weather
# ==============================
with st.container():
    st.subheader("Current Weather")
    weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"
    weather_resp = requests.get(weather_url)

    if weather_resp.status_code != 200:
        st.error("❌ City not found or API error.")
        st.stop()

    weather_data = weather_resp.json()
    temp = weather_data['main']['temp']
    weather_desc = weather_data['weather'][0]['description'].title()

    col1, col2 = st.columns(2)
    col1.metric("🌡 Temperature (°C)", f"{temp}")
    col2.metric("☁ Weather", weather_desc)

# ==============================
# User Display Choice
# ==============================
with st.container():
    option = st.selectbox("Choose what to display:", ["Temperature", "Weather Description"])
    if option == "Temperature":
        st.write(f"🌡 Temperature in {city}: **{temp}°C**")
    else:
        st.write(f"☁ Weather in {city}: **{weather_desc}**")

# ==============================
# 5-Day Forecast + Chart
# ==============================
with st.container():
    st.subheader("5-Day Forecast")
    forecast_url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={WEATHER_API_KEY}&units=metric"
    forecast_resp = requests.get(forecast_url)

    if forecast_resp.status_code != 200:
        st.warning("⚠️ Could not fetch 5-day forecast.")
        st.stop()

    forecast_data = forecast_resp.json()
    dates, temps = [], []

    for item in forecast_data['list']:
        day = item['dt_txt'].split()[0]
        temp_val = item['main']['temp']
        if day not in dates:
            dates.append(day)
            temps.append(temp_val)
        else:
            i = dates.index(day)
            temps[i] = (temps[i] + temp_val) / 2

    plt.figure(figsize=(8, 4))
    plt.plot(dates, temps, marker='o')
    plt.title(f"5-Day Temperature Forecast for {city}")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(plt)

# ==============================
# AI Summary
# ==============================
with st.container():
    st.subheader("AI Weather Summary")
    summary_style = st.selectbox("Choose AI style:", ["Casual", "Professional", "Bullet Summary"])
    summary_focus = st.selectbox("AI Focus:", ["General weather", "Travel advice", "Outdoor activities"])

    prompt_summary = f"Write a {summary_style} weather summary focused on {summary_focus} for {city}:\n"
    for d, t in zip(dates, temps):
        prompt_summary += f"Date: {d}, Avg Temp: {t:.1f}°C\n"

    models_to_try = ["models/gemini-flash-latest", "models/gemini-pro-latest", "models/gemini-2.5-flash"]
    ai_response = None
    for model_name in models_to_try:
        try:
            model = genai.GenerativeModel(model_name)
            with st.spinner(f"🤖 Generating summary with {model_name}..."):
                ai_response = model.generate_content(prompt_summary)
            st.success(f"✅ Successfully used {model_name}")
            break
        except Exception as e:
            st.warning(f"Model {model_name} failed: {e}")

    if ai_response:
        st.write(ai_response.text)
    else:
        st.error("❌ All models failed. Check your API key.")

# ==============================
# Chatbot
# ==============================
with st.container():
    st.subheader("Weather Chatbot")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    user_message = st.text_input("Ask a question about the weather:")

    if user_message and user_message.strip() != "":
        weather_context = f"City: {city}\nTemperature: {temp}°C\nConditions: {weather_desc}"
        prompt_chat = f"You are a helpful weather assistant chatbot.\nWeather data:\n{weather_context}\nUser question:\n{user_message}"

        ai_reply = "⚠️ AI service unavailable."
        for model_name in models_to_try:
            try:
                model = genai.GenerativeModel(model_name)
                response_chat = model.generate_content(prompt_chat)
                ai_reply = response_chat.text
                break
            except Exception:
                continue

        st.session_state.chat_history.append({"user": user_message, "ai": ai_reply})

    # Display chat messages in columns for extra credit
    if st.session_state.chat_history:
        st.subheader("Chat History")
        for msg in st.session_state.chat_history:
            col_user, col_ai = st.columns([1, 3])
            with col_user:
                st.markdown("**You:**")
                st.write(msg["user"])
            with col_ai:
                st.markdown("**AI:**")
                st.write(msg["ai"])
            st.markdown("---")
