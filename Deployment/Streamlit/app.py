import streamlit as st
from Prediction import predict


st.title("Weather Forecast Prediction")
st.write("This is a simple Streamlit app to demonstrate how to deploy a machine learning model")

name = st.text_input("Enter your name:")

# Precip Type encoded', 'Apparent Temperature (C)',
#        'Daily Summary encoded', 'Humidity', 'Wind Speed (km/h)',
#        'Visibility (km)', 'Wind Bearing (degrees)', 'Pressure (millibars)'],
#       dtype='object')

Precip_Type_encoded = st.number_input("Precip Type encoded", min_value=0, max_value=1, step=1)
Aparent_Temperature_C = st.number_input("Apparent Temperature (C)")
Daily_Summary_encoded = st.number_input("Daily Summary encoded", min_value=0, max_value=300, step=1)
Humidity = st.number_input("Humidity", min_value=0.0, max_value=1.0, step=0.01)
Wind_Speed_km_h = st.number_input("Wind Speed (km/h)")  
Visibility_km = st.number_input("Visibility (km)")
Wind_Bearing_degrees = st.number_input("Wind Bearing (degrees)", min_value=0, max_value=360, step=1)
Pressure_millibars = st.number_input("Pressure (millibars)") 
Year = st.number_input("Year", min_value=1900, max_value=2100, step=1)
Month = st.number_input("Month", min_value=1, max_value=12, step=1)
Day = st.number_input("Day", min_value=1, max_value=31, step=1)


if st.button("Predict"): 
    result = predict([[Precip_Type_encoded, Aparent_Temperature_C, Daily_Summary_encoded, Humidity, Wind_Speed_km_h, Visibility_km, Wind_Bearing_degrees, Pressure_millibars, Year, Month, Day]])  # pass the input data to the predict function    
    st.success(f"Hello {name}, the predicted temperature for tomorrow is {result[0]:.2f} degrees Celsius!")  