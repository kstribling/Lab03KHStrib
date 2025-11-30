import streamlit as st

st.title("Weather App Settings")

st.write("Use the controls below to customize how your weather app behaves.")

# --- Session State Defaults ---
if "line_style" not in st.session_state:
    st.session_state["line_style"] = "solid"

if "show_grid" not in st.session_state:
    st.session_state["show_grid"] = True

if "chart_title" not in st.session_state:
    st.session_state["chart_title"] = "Temperature Forecast"

# --- Customization Controls ---
st.subheader("Chart Appearance")

line_style = st.selectbox(
    "Line Style",
    ["solid", "dashed", "dotted"],
    index=["solid", "dashed", "dotted"].index(st.session_state["line_style"])
)

show_grid = st.checkbox(
    "Show Grid on Graph",
    value=st.session_state["show_grid"]
)

chart_title = st.text_input(
    "Chart Title",
    value=st.session_state["chart_title"]
)

# --- Save Updates to Session State ---
if st.button("Save Settings"):
    st.session_state["line_style"] = line_style
    st.session_state["show_grid"] = show_grid
    st.session_state["chart_title"] = chart_title

    st.success("Settings saved! Open the Weather Display page to see your changes.")
