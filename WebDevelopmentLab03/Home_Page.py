import streamlit as st

def Home_Page():
    # Title of App
    st.title("Web Development Lab03")

    # Assignment Data
    st.header("CS 1301")
    st.subheader("Team XX, Web Development - Section X")
    st.subheader("Team Member 1, Team Member 2, Team Member 3")

    # Introduction
    st.write("""
    Welcome to our Streamlit Web Development Lab03 app! Use the sidebar on the left to navigate between the pages.

    Below is a quick description of each page in this lab:

    1. **Home Page**: Overview of our project, team information, and navigation instructions.
    2. **Weather API Analysis Page**: Allows users to enter a city, fetch real-time weather data using an external API, and view dynamic charts and visualizations.
    3. **LLM Analysis Page**: Uses a Large Language Model (Gemini) to analyze weather patterns based on the API data we retrieve (Phase 3).
    4. **Chatbot Page**: An interactive chatbot powered by the Gemini API that can respond to weather-related questions using the data fetched on the previous pages (Phase 4).
    """)

