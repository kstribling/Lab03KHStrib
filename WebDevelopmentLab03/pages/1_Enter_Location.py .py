import streamlit as st

# Title
st.title("Enter Your Location")

# Create a session state variable if it doesn't exist yet
if "location" not in st.session_state:
    st.session_state["location"] = ""

st.write("Please enter a city or location to get started with the weather app.")

# Text input for location
location_input = st.text_input("City Name:", st.session_state["location"])

# Store the location in session state
if location_input:
    st.session_state["location"] = location_input

# Button to confirm and move to the next page
if st.button("Save Location"):
    st.success(f"Location saved: {st.session_state['location']}")
    st.info("Now open Page 2 (Weather Display) from the sidebar.")
