
import streamlit as st

st.title("About This App")

st.write("""
### Weather Web App – Overview

This Streamlit application was built to demonstrate:
- Use of **multiple pages**
- **Session State** to store user input and customization
- **Dynamic graphs** that update based on user controls
- Clean and organized UI across pages

---

### Page Summary

1. **Enter Location**  
   Users input a city, which is stored using Session State.

2. **Weather Display**  
   Generates dynamic weather data for the selected city.  
   The chart updates when the user changes settings like number of days or temperature scale.

3. **Settings**  
   Users customize the graph’s title, grid, and line style.  
   All preferences are saved with Session State.

4. **About Page**  
   You’re here! This page summarizes the app and lists contributors.

---

### Team Info
- **Course:** CS 1301 – Web Development  
- **Lab:** Streamlit Lab 03  
- **Team Members:**  
  - Member 1  
  - Member 2  

---

Thank you for using our weather app!
""")
