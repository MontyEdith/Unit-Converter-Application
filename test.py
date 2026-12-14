import streamlit as st

st.set_page_config(
    page_title="Unit_Converter",
    page_icon="🧠",
    layout="centered"
)

st.title("Unit Converter 🧮")

st.sidebar.title("Converter metric")
option = st.sidebar.selectbox("Please select the converter metric you want to check", ["Celcius to Fahrenheit", 
        "Kilometers to Miles", "Kilograms to Pounds", "Meters to Feet"])

st.write(f"Selected Metrics: {option}")

if option == "Celcius to Fahrenheit":
    temperature_celcius = st.number_input(
        "Enter temperature in Celcius",
        key="temperature",
        value=0.0,
        step=0.1,
        format="%.2f",
        min_value = -50.0,
        max_value = 200.0
        )
    temperature_fahrenheit = (temperature_celcius * (9/5)) + 32
    c1,c2 = st.columns(2)
    c1.metric("Temperature in celcius", temperature_celcius)
    c2.metric("Temperature in fahrenheit", temperature_fahrenheit)

elif option == "Kilometers to Miles":
    distance_kilometer = st.number_input(
        "Enter the value in kilometers",
        key="kilometers",
        value=0.0,
        step=0.1,
        format="%.2f",
        min_value = 0.0,
        max_value = 500.0
        )
    distance_miles = distance_kilometer * (0.621371)
    c1,c2 = st.columns(2)
    c1.metric("Distance in kilometers", distance_kilometer)
    c2.metric("Distance in miles", distance_miles)

elif option == "Kilograms to Pounds":
    weight_kg = st.number_input(
        "Enter the value in kilograms",
        key="kilograms",
        value=0.0,
        step=0.1,
        format="%.2f",
        min_value = 0.0,
        max_value = 100.0
        )
    weight_pounds = weight_kg * (2.204623)
    c1,c2 = st.columns(2)
    c1.metric("Weight in kilograms", weight_kg)
    c2.metric("Weight in pounds", weight_pounds)
    

elif option == "Meters to Feet":
    distance_metres = st.number_input(
        "Enter the value in meters",
        key="meters",
        value=0.0,
        step=0.1,
        format="%.2f",
        min_value = 0.0,
        max_value = 150.0
        )
    distance_feet = distance_metres * (3.28084)
    c1,c2 = st.columns(2)
    c1.metric("Distance in meters", distance_metres)
    c2.metric("Distance in feet", distance_feet)

